// The home page film intro (Philip 21 Dec 2026, 16:30, aye W-H-W-1). Markup: story.njk (#fi), look:
// /css/home-film.css, player: qplayer.js. The film starts at once, muted (browsers block sound autoplay; a tap on
// the picture turns the sound on). Over its first 8 seconds a white layer types the film's first two lines in
// time with the words: line 1 then shrinks up into the slim heading band above the film, line 2 dissolves with the
// white layer into Philip speaking. The band stays for 30 seconds, then folds away. Everything is a pure function of
// the film's own clock (apply(T)), so pausing, seeking and replaying always show the right state. Reduced motion
// or no JS: both lines stay as plain text above the film and nothing autoplays.
(function () {
    var fi = document.getElementById("fi"), stage = document.getElementById("fi-stage"), h1 = document.getElementById("fi-h1");
    if (!fi || !stage || !h1) return;
    var v = stage.querySelector("video");
    if (!v) return;
    var reduce = false;
    try { reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
    if (reduce) return;

    var T_UP = 2.76, T_L2_START = 3.0, T_L2_END = 6.9, T_CLEAR = 7.3, T_OFF = 8.8, T_GONE = 30;
    fi.classList.add("fi-anim");
    v.muted = true; v.preload = "auto";

    function words(el, text) {
        el.textContent = "";
        var chars = [];
        text.split(" ").forEach(function (w, i, all) {
            var s = document.createElement("span"); s.className = "fi-w";
            for (var k = 0; k < w.length; k++) { var c = document.createElement("span"); c.className = "fi-c"; c.textContent = w.charAt(k); s.appendChild(c); chars.push(c); }
            el.appendChild(s);
            if (i < all.length - 1) el.appendChild(document.createTextNode(" "));
        });
        return chars;
    }
    var white = document.createElement("div"); white.className = "fi-white"; white.setAttribute("aria-hidden", "true");
    var l2 = document.createElement("p"); l2.className = "fi-l2"; white.appendChild(l2);
    var big = document.createElement("div"); big.className = "fi-big"; big.setAttribute("aria-hidden", "true");
    var c1 = words(big, h1.textContent.trim());
    var c2 = words(l2, document.getElementById("fi-p").textContent.trim());
    stage.insertBefore(white, stage.querySelector(".qp-bar") || null);
    stage.insertBefore(big, stage.querySelector(".qp-bar") || null);

    // The two sizes of line 1 and the places it moves between, measured from the real band.
    function measure() {
        if (fi.classList.contains("fi-gone")) return;
        var sr = stage.getBoundingClientRect(), hr = h1.getBoundingClientRect();
        var cs = getComputedStyle(h1);
        fi.style.setProperty("--fi-small-top", Math.round(hr.top - sr.top) + "px");
        fi.style.setProperty("--fi-small-fs", cs.fontSize);
        fi.style.setProperty("--fi-big-top", Math.round(sr.height * (sr.width < 600 ? 0.1 : 0.2)) + "px");
        fi.style.setProperty("--fi-big-fs", "clamp(1.7rem, 6.2vw, 5rem)");
        l2.style.top = sr.width < 600 ? "52%" : "55%";
    }
    // The custom properties live on #fi, so the clone inherits them.
    measure();
    window.addEventListener("resize", measure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);

    function show(chars, n, caretOn) {
        for (var i = 0; i < chars.length; i++) {
            chars[i].classList.toggle("fi-on", i < n);
            chars[i].classList.toggle("fi-caret", caretOn && n > 0 && i === n - 1 && n < chars.length);
        }
    }
    var t0 = performance.now(), played = false, failed = false, hold1 = 0, hold2 = 0;
    function clock() {
        if (failed && v.paused && v.currentTime < 0.05) return 12;            // autoplay refused: show the settled page
        if (played) return v.currentTime;
        return Math.min((performance.now() - t0) / 1000, 2.2);               // film not started yet: line 1 begins typing at once
    }
    var lastT = -1;
    function apply() {
        var T = clock(), n1, n2;
        if (T < lastT - 1) { hold1 = 0; hold2 = 0; }                           // a seek back replays the typing
        lastT = T;
        n1 = Math.round(c1.length * Math.min(1, Math.max(0, (T - 0.1) / 2.3)));
        n2 = Math.round(c2.length * Math.min(1, Math.max(0, (T - T_L2_START) / (T_L2_END - T_L2_START))));
        if (T < T_UP) { hold1 = Math.max(hold1, n1); n1 = hold1; }            // never un-type while the film is still loading
        else n1 = c1.length;
        if (T < T_L2_END) { hold2 = Math.max(hold2, n2); n2 = hold2; } else n2 = c2.length;
        show(c1, n1, T < T_UP); show(c2, n2, T >= T_L2_START && T < T_L2_END + 0.3);
        var up = T >= T_UP;
        big.classList.toggle("fi-up", up);
        var settled = T >= T_UP + 1.1;
        big.classList.toggle("fi-hide", settled);
        h1.classList.toggle("fi-show", settled);
        white.classList.toggle("fi-clear", T >= T_CLEAR);
        white.classList.toggle("fi-off", T >= T_OFF);
        fi.classList.toggle("fi-gone", T >= T_GONE);
        stage.classList.toggle("fi-intro", T < T_OFF);
    }
    var raf = 0;
    function loop() { apply(); raf = (!v.paused || !played) ? requestAnimationFrame(loop) : 0; }
    function kick() { if (!raf) raf = requestAnimationFrame(loop); }
    ["playing", "play", "seeked", "seeking", "pause", "timeupdate", "ended", "loadeddata"].forEach(function (ev) { v.addEventListener(ev, function () { if (ev === "playing") played = true; if (ev === "play") failed = false; apply(); kick(); }); });

    // Start at once. The player starts with its bar hidden; a mouse move or a tap brings it, leaving hides it.
    stage.classList.add("qp-idle");
    var firstPlay = true;
    v.addEventListener("playing", function () { if (firstPlay && !stage.matches(":hover")) stage.classList.add("qp-idle"); firstPlay = false; });
    var p;
    try { p = v.play(); } catch (e) {}
    function refused() { failed = true; stage.classList.remove("qp-idle"); apply(); }
    if (p && p.catch) p.catch(refused);
    // A slow connection: if the film has not started after 12 seconds, settle the page rather than wait on white.
    setTimeout(function () { if (!played && v.paused) refused(); }, 12000);
    apply(); kick();
})();
