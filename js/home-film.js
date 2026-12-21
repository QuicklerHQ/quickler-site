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
    // The sound button (Philip 21 Dec 2026, 20:17: "a big obvious symbol that gets you to click to unmute"): a speaker with a cross in the
    // middle of the film while it is muted and the pointer is over it (always, in a corner, on touch screens); a small plain speaker when unmuted.
    var ICON_OFF = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor"/><path d="m16 9 5 6M21 9l-5 6"/></svg>';
    var ICON_ON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor"/><path d="M15.5 9a4.2 4.2 0 0 1 0 6M18.3 6.5a8 8 0 0 1 0 11"/></svg>';
    var snd = document.createElement("button"); snd.type = "button"; snd.className = "fi-snd";
    stage.appendChild(snd);
    function sndSync() {
        var m = v.muted;
        stage.classList.toggle("fi-muted", m);
        snd.innerHTML = m ? ICON_OFF : ICON_ON;
        snd.setAttribute("aria-label", m ? "Turn sound on" : "Turn sound off");
    }
    snd.addEventListener("click", function (e) {
        e.stopPropagation();
        stage.dispatchEvent(new CustomEvent("qp-sound", { detail: { on: v.muted } }));
        sndSync();
    });
    v.addEventListener("volumechange", sndSync); sndSync();
    // On a tall screen section the film is taller than the window under the header (full width, 16:9). Keep the captions and
    // the player bar inside what is on screen: they ride up by however much of the film is below the fold.
    var rafO = 0;
    function over() {
        rafO = 0;
        var r = stage.getBoundingClientRect(), vh = window.innerHeight || document.documentElement.clientHeight;
        var o = Math.max(0, Math.min(r.bottom - vh, r.height * 0.6));
        var c = Math.min(r.height * 0.7, Math.max(64, r.bottom - (vh - 150)));   // captions stay clear of the bottom 150px (cookie card)
        // html is zoomed on very wide screens (brand.css); vw and vh are then too big for the page, so measure the zoom and divide by it.
        fi.style.setProperty("--fi-z", "1");
        var k = fi.getBoundingClientRect().width / (window.innerWidth || 1); if (!(k > 0.5 && k < 3)) k = 1; if (Math.abs(k - 1) < 0.01) k = 1;
        fi.style.setProperty("--fi-z", String(k));
        var nav = document.querySelector("nav.nav-primary"), nh = nav ? nav.offsetHeight : 64;
        fi.style.setProperty("--fi-h", Math.max(240, Math.round(vh / k - nh)) + "px");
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

    // seconds, from the film's own first two captions in this page's language (data-t1, data-t2s, data-t2e on #fi): line 1 types by the end of
    // cue 1, line 2 types under it during cue 2, and only at the end of cue 2 does line 1 move up and the white layer dissolve into the picture.
    var T1 = parseFloat(fi.getAttribute("data-t1")) || 2.76, T2S = parseFloat(fi.getAttribute("data-t2s")) || T1, T2E = parseFloat(fi.getAttribute("data-t2e")) || 8.02;
    if (T2E < T2S + 1) T2E = T2S + 1;
    var T_UP = T2E, T_CLEAR = T2E, T_OFF = T2E + 1.2, WALL_MAX = T2E + 3;
    stage.setAttribute("data-qp-nocap", String(T1 - 0.01));   // the first line is on screen as the corner heading, so it gets no caption
    fi.classList.add("fi-anim");
    v.muted = true; v.preload = "auto"; v.loop = true; v.setAttribute("loop", "");   // the home film loops; the cover runs on the first play only

    function words(el, text) {
        el.textContent = "";
        var chars = [];
        text.split(" ").forEach(function (w, i, all) {
            var s = document.createElement("span"); s.className = "fi-w";
            for (var k = 0; k < w.length; k++) { var c = document.createElement("span"); c.className = "fi-c"; c.textContent = w.charAt(k); c.wn = i; s.appendChild(c); chars.push(c); }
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
    var p2 = document.getElementById("fi-p");
    var big2 = document.createElement("div"); big2.className = "fi-big2"; big2.setAttribute("aria-hidden", "true");
    var c2 = words(big2, p2 ? p2.textContent.trim() : "");
    stage.insertBefore(big2, stage.querySelector(".qp-bar") || null);

    // The two sizes of line 1 and the places it moves between, measured from the real band.
    function measure() {
        if (fi.classList.contains("fi-gone")) return;
        var sr = stage.getBoundingClientRect(), hr = h1.getBoundingClientRect();
        var cs = getComputedStyle(h1);
        fi.style.setProperty("--fi-small-top", Math.round(hr.top - sr.top) + "px");
        fi.style.setProperty("--fi-small-fs", cs.fontSize);
        fi.style.setProperty("--fi-big-top", Math.round(sr.height * (sr.width < 600 ? 0.1 : 0.2)) + "px");
        fi.style.setProperty("--fi-big-fs", "clamp(1.7rem, 6.2vw, 5rem)");
        // Line 2 sits under line 1 at its big size: measure line 1 there (without its move-up transition), then put it back.
        var wasUp = big.classList.contains("fi-up"), tr = big.style.transition;
        big.style.transition = "none"; big.classList.remove("fi-up");
        var bt = Math.round(sr.height * (sr.width < 600 ? 0.1 : 0.2)), bh = big.offsetHeight;
        if (wasUp) big.classList.add("fi-up");
        void big.offsetHeight; big.style.transition = tr;
        fi.style.setProperty("--fi-big2-top", (bt + bh + Math.round(sr.height * 0.04)) + "px");
    }
    // The custom properties live on #fi, so the clone inherits them.
    measure();
    window.addEventListener("resize", measure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);

    // Each word appears when Philip says it: ws[i] is the second word i starts in the film's audio (data-w1, data-w2 on #fi,
    // from word timings; languages without their own timings split the caption cue evenly, see src/_data/homeIntro.js).
    function times(attr, n, from, to) {
        var a = (fi.getAttribute(attr) || "").split(",").map(parseFloat).filter(function (x) { return !isNaN(x); });
        if (a.length === n) return a;
        a = []; for (var i = 0; i < n; i++) a.push(from + (to - from) * i / n);
        return a;
    }
    var nw1 = h1.textContent.trim().split(" ").length, nw2 = p2 ? p2.textContent.trim().split(" ").length : 0;
    var ws1 = times("data-w1", nw1, 0.05, T1 - 0.3), ws2 = times("data-w2", nw2, T2S + 0.05, T2E - 0.6);
    function show(chars, ws, T, all) {
        for (var i = 0; i < chars.length; i++) chars[i].classList.toggle("fi-on", all || T >= ws[chars[i].wn] - 0.03);
    }
    var t0 = performance.now(), played = false, failed = false, done1 = false;
    function clock() {
        if (failed && v.paused && v.currentTime < 0.05) return T2E + 10;            // autoplay refused: show the settled page
        if (played) return v.currentTime;
        return 0;                                                            // film not started yet: the cover waits, blank, for his voice
    }

    // The home film's own captions (Philip 21 Dec 2026): the word being spoken is fuchsia, the rest of the line white. The player's native caption
    // line is switched off for this film (css). Word times: the English audio has its own (/js/home-film-words.json, from whisper on the audio);
    // every other language splits each cue evenly across its words. The first cue is the corner heading on screen, so it has no caption.
    var capEl = document.createElement("div"); capEl.className = "fi-cap"; capEl.setAttribute("aria-hidden", "true");
    stage.insertBefore(capEl, stage.querySelector(".qp-bar") || null);
    var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase(), wlist = null, cueCache = {}, lastCue = null, lastIdx = -2;
    if (lang === "en") { try { var xr = new XMLHttpRequest(); xr.open("GET", "/js/home-film-words.json?v=" + (fi.getAttribute("data-v") || "1")); xr.onload = function () { try { wlist = JSON.parse(xr.responseText); } catch (e) {} cueCache = {}; }; xr.send(); } catch (e) {} }
    function cueList() {
        var tts = v.textTracks, best = null;
        for (var i = 0; i < tts.length; i++) { if (tts[i].mode !== "disabled" && tts[i].cues && tts[i].cues.length && (!best || tts[i].mode === "hidden" || tts[i].mode === "showing")) best = tts[i]; }
        return best && best.cues;
    }
    function cueWords(c) {
        var key = c.startTime + "|" + c.text;
        if (cueCache[key]) return cueCache[key];
        var txt = c.text.replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim(), ws = txt.split(" "), st = null;
        if (wlist) { var cand = wlist.filter(function (w) { return w[0] >= c.startTime - 0.03 && w[0] < c.endTime; }); if (cand.length === ws.length) st = cand.map(function (w) { return w[0]; }); }
        if (!st) { var tot = ws.reduce(function (a, w) { return a + w.length + 1; }, 0), acc = 0, span = Math.max(0.3, c.endTime - c.startTime - 0.1); st = ws.map(function (w) { var t = c.startTime + span * acc / tot; acc += w.length + 1; return t; }); }
        return (cueCache[key] = { ws: ws, st: st });
    }
    function renderCap(T) {
        var cues = played && (done1 || T >= T_UP) ? cueList() : null, cur = null;   // no caption while the cover shows the words as typed text
        if (cues) for (var i = 0; i < cues.length; i++) { if (T >= cues[i].startTime && T < cues[i].endTime && cues[i].startTime >= T1 - 0.01) { cur = cues[i]; break; } }
        if (!cur) { if (lastCue) { capEl.textContent = ""; capEl.style.display = "none"; lastCue = null; } return; }
        var cw = cueWords(cur), idx = 0;
        for (var k = 0; k < cw.st.length; k++) if (T >= cw.st[k] - 0.02) idx = k;
        if (cur !== lastCue) {
            capEl.textContent = ""; capEl.style.display = "block";
            var box = document.createElement("span"); box.className = "fi-cap-t";
            cw.ws.forEach(function (w, j) { var sp = document.createElement("span"); sp.textContent = w; box.appendChild(sp); if (j < cw.ws.length - 1) box.appendChild(document.createTextNode(" ")); });
            capEl.appendChild(box); lastCue = cur; lastIdx = -2;
        }
        if (idx !== lastIdx) { var sp2 = capEl.firstChild.children; for (var m = 0; m < sp2.length; m++) sp2[m].className = m === idx ? "fi-cap-on" : ""; lastIdx = idx; }
    }
    var lastT = -1;
    function apply() {
        var T = clock();
        // The picture must never stay hidden: once the film is paused, or the page has waited WALL_MAX seconds, the layer clears.
        if (T >= T_OFF) done1 = true;                                   // the cover has done its job: later loops and seeks never bring it back
        var Tl = done1 ? Math.max(T, T_OFF) : (played && v.paused) || (!played && (performance.now() - t0) / 1000 > WALL_MAX) ? Math.max(T, T_OFF) : T;
        lastT = T;
        renderCap(v.currentTime);
        var covered = !done1 && T < T_UP;
        show(c1, ws1, T, !covered); show(c2, ws2, T, !covered);
        big2.classList.toggle("fi-hide2", Tl >= T_UP);
        var up = Tl >= T_UP;
        big.classList.toggle("fi-hide", up);      // line 1 dissolves with the layer; no band above the film, so nothing moves the picture down
        h1.classList.toggle("fi-show", false);
        white.classList.toggle("fi-clear", Tl >= T_CLEAR);
        white.classList.toggle("fi-off", Tl >= T_OFF);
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
