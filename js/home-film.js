// The home page film intro (Philip 21 Dec 2026, 16:30, aye W-H-W-1). Markup: story.njk (#fi), look:
// /css/home-film.css, player: qplayer.js. The film starts at once, muted (browsers block sound autoplay; a tap on
// the picture turns the sound on). A page-colour layer types the film's first line in time with the words; at 2.4 s
// the line moves up into the slim heading band above the film (never over it) and the layer dissolves into the
// picture, so the film is visible from about 3 s with its captions (which carry the second line). The band stays
// for 30 seconds, then folds away. The layer also clears whenever the film is paused or the page has waited 7
// seconds, so the picture is never hidden. Everything is a function of the film's own clock (apply(T)), so
// pausing, seeking and replaying always show the right state. Reduced motion or no JS: both lines stay as plain
// text above the film and nothing autoplays.
(function () {
    var fi = document.getElementById("fi"), stage = document.getElementById("fi-stage"), h1 = document.getElementById("fi-h1");
    if (!fi || !stage || !h1) return;
    var v = stage.querySelector("video");
    if (!v) return;
    // On a tall screen section the film is taller than the window under the header (full width, 16:9). Keep the captions and
    // the player bar inside what is on screen: they ride up by however much of the film is below the fold.
    var rafO = 0;
    function over() {
        rafO = 0;
        var r = stage.getBoundingClientRect(), vh = window.innerHeight || document.documentElement.clientHeight;
        var o = Math.max(0, Math.min(r.bottom - vh, r.height * 0.6));
        var c = Math.min(r.height * 0.7, Math.max(64, r.bottom - (vh - 150)));   // captions stay clear of the bottom 150px (cookie card)
        stage.classList.toggle("fi-over", o > 4 || c > 64);
        stage.style.setProperty("--fi-bar", Math.round(o) + "px");
        stage.style.setProperty("--fi-cap", Math.round(c) + "px");
    }
    function overSoon() { if (!rafO) rafO = requestAnimationFrame(over); }
    var bandEl = fi.querySelector(".fi-band"); if (bandEl) bandEl.addEventListener("transitionend", overSoon);
    window.addEventListener("scroll", overSoon, { passive: true }); window.addEventListener("resize", overSoon); over();
    var reduce = false;
    try { reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
    if (reduce) return;

    var T_UP = 2.2, T_CLEAR = 2.2, T_OFF = 3.4, T_GONE = 30, WALL_MAX = 7;   // seconds: line 1 typed by 2.2, then it moves up and the white layer dissolves into the picture; captions carry line 2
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
    var big = document.createElement("div"); big.className = "fi-big"; big.setAttribute("aria-hidden", "true");
    var c1 = words(big, h1.textContent.trim());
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
    var t0 = performance.now(), played = false, failed = false, hold1 = 0;
    function clock() {
        if (failed && v.paused && v.currentTime < 0.05) return 12;            // autoplay refused: show the settled page
        if (played) return v.currentTime;
        return Math.min((performance.now() - t0) / 1000, 2.2);               // film not started yet: line 1 begins typing at once
    }
    var lastT = -1;
    function apply() {
        var T = clock(), n1;
        // The picture must never stay hidden: once the film is paused, or the page has waited WALL_MAX seconds, the layer clears.
        var Tl = (played && v.paused) || (performance.now() - t0) / 1000 > WALL_MAX ? Math.max(T, T_OFF) : T;
        if (T < lastT - 1) { hold1 = 0; }                           // a seek back replays the typing
        lastT = T;
        n1 = Math.round(c1.length * Math.min(1, Math.max(0, (T - 0.1) / 1.9)));
        if (T < T_UP) { hold1 = Math.max(hold1, n1); n1 = hold1; }            // never un-type while the film is still loading
        else n1 = c1.length;
        show(c1, n1, T < T_UP);
        var up = Tl >= T_UP;
        big.classList.toggle("fi-up", up);
        var settled = Tl >= T_UP + 0.9;
        big.classList.toggle("fi-hide", settled);
        h1.classList.toggle("fi-show", settled);
        white.classList.toggle("fi-clear", Tl >= T_CLEAR);
        white.classList.toggle("fi-off", Tl >= T_OFF);
        fi.classList.toggle("fi-gone", T >= T_GONE);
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
    // The floating "Chat with us" button stays off the film while the film is on screen (Philip 21 Dec 2026, 17:41); it is only hidden, never removed.
    try {
        new IntersectionObserver(function (es) {
            es.forEach(function (en) { document.documentElement.classList.toggle("fi-film-on", en.isIntersecting); });
        }, { threshold: 0.05 }).observe(fi);
    } catch (e) {}
})();
