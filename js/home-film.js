// The home page film (Philip 21 Dec 2026, aye W-H-W-1; words baked into the video 21 Dec 2026 20:19, aye W-V-3). Markup: story.njk (#fi), look:
// /css/home-film.css, player: qplayer.js. The film (quickler-tour-10.mp4) carries its own opening words in its pictures, so this file draws
// nothing over it. It starts at once, muted (a tap on the picture turns the sound on), loops, shows a thin progress line, its own captions
// (not for the opening words) and, while he is on camera (8 to 15.37 s), the heading on the right. Reduced motion or no JS: both lines stay as plain text above the
// film and nothing autoplays.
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
    // The heading and the sound button sit against the picture the viewer really sees, not the stage box: the video's intrinsic size, the stage size
    // and object-fit (cover fills and crops, contain letterboxes) give the picture rectangle; --pic-* (px, stage coordinates) feed home-film.css.
    function pic() {
        var W = stage.clientWidth, H = stage.clientHeight; if (!W || !H) return;
        var iw = v.videoWidth || 16, ih = v.videoHeight || 9, fit = "cover";
        try { fit = getComputedStyle(v).objectFit || "cover"; } catch (e) {}
        var s = fit === "contain" ? Math.min(W / iw, H / ih) : fit === "fill" ? 0 : Math.max(W / iw, H / ih);
        var w = s ? iw * s : W, h = s ? ih * s : H;
        // the picture rectangle clipped to the stage: cover crops, so only the visible part counts
        var pw = Math.min(W, w), ph = Math.min(H, h), px = (W - pw) / 2, py = (H - ph) / 2;
        // and clipped to what the window shows (a page wider than the window, or a zoomed page, must never push the corner button off the edge)
        var r = stage.getBoundingClientRect(), k = r.width / W; if (!(k > 0.2 && k < 5)) k = 1;
        var vw = document.documentElement.clientWidth || window.innerWidth;
        var visR = Math.min(W, (vw - r.left) / k), visL = Math.max(0, -r.left / k);
        var x0 = Math.max(px, visL), x1 = Math.min(px + pw, visR);
        if (x1 - x0 > 120) { px = x0; pw = x1 - x0; }
        var st = stage.style;
        st.setProperty("--pic-x", px.toFixed(1) + "px"); st.setProperty("--pic-y", py.toFixed(1) + "px");
        st.setProperty("--pic-w", pw.toFixed(1) + "px"); st.setProperty("--pic-h", ph.toFixed(1) + "px");
    }
    ["loadedmetadata", "loadeddata", "resize"].forEach(function (ev) { v.addEventListener(ev, pic); });
    window.addEventListener("resize", pic); pic();
    if (window.ResizeObserver) { try { new ResizeObserver(pic).observe(stage); } catch (e) {} }
    function over() {
        rafO = 0; pic();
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

    // The film's opening words (0 to 7.76 s) are in the picture itself (quickler-tour-10.mp4), so the page draws nothing over the film:
    // no cover, no typed words, no timing that hides it. The page only controls playback: sound, loop, the thin line, captions, and the
    // corner heading, which waits until the baked words have gone (BAKED seconds) so the two never double up.
    var BAKED = 7.8, H1_ON = 8.0, H1_OFF = 15.37;   // the heading shows while he is on camera only
    (function () {   // the last two words in brand pink (the words stay the same text for search and screen readers)
        var w = h1.textContent.trim().split(" ");
        if (w.length > 3) { h1.textContent = w.slice(0, -2).join(" ") + " "; var sp = document.createElement("span"); sp.className = "fi-h1-pink"; sp.textContent = w.slice(-2).join(" "); h1.appendChild(sp); }
    })();
    fi.classList.add("fi-anim");
    v.muted = true; v.loop = true; v.setAttribute("loop", "");   // the home film loops

    var played = false, failed = false;
    function clock() { return played || v.currentTime > 0 ? v.currentTime : 0; }

    // The home film's own captions (Philip 21 Dec 2026): the word being spoken is fuchsia, the rest of the line white. The player's native caption
    // line is switched off for this film (css). Word times: the English audio has its own (/js/home-film-words.json, from whisper on the audio);
    // every other language splits each cue evenly across its words. Cues that start before BAKED are the words already in the picture, so they get no caption.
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
        var cues = played ? cueList() : null, cur = null;
        if (cues) for (var i = 0; i < cues.length; i++) { if (T >= cues[i].startTime && T < cues[i].endTime && cues[i].startTime >= BAKED) { cur = cues[i]; break; } }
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
    function apply() {
        var T = clock();
        renderCap(v.currentTime);
        h1.classList.toggle("fi-show", T >= H1_ON && T < H1_OFF);   // hidden while the baked words show, in the app scenes, on a seek back and on the loop seam
    }
    var raf = 0;
    function loop() { apply(); raf = (!v.paused || !played) ? requestAnimationFrame(loop) : 0; }
    function kick() { if (!raf) raf = requestAnimationFrame(loop); }
    ["playing", "play", "seeked", "seeking", "pause", "timeupdate", "ended", "loadeddata"].forEach(function (ev) { v.addEventListener(ev, function () { if (ev === "playing") played = true; if (ev === "play") failed = false; apply(); kick(); }); });

    // Start at once. The player starts with its bar hidden; a mouse move or a tap brings it, leaving hides it.
    stage.classList.add("qp-idle");
    var firstPlay = true;
    v.addEventListener("playing", function () { if (firstPlay && !stage.matches(":hover")) stage.classList.add("qp-idle"); firstPlay = false; });
    function refused() { failed = true; stage.classList.remove("qp-idle"); apply(); }
    // The film is fetched only once the rest of the page has loaded, so it does not slow the poster and words on a phone (23 Dec 2026).
    function start() {
        if (played || !v.paused) return;   // the visitor already started it
        v.preload = "auto";
        var p;
        try { p = v.play(); } catch (e) {}
        if (p && p.catch) p.catch(refused);
        // A slow connection or a refused autoplay: the poster (the opening words) stays and the player bar shows.
        setTimeout(function () { if (!played && v.paused) refused(); }, 12000);
    }
    // Start when the film is on screen: a visitor who scrolled past while the page loaded gets it on the way back.
    function whenSeen() {
        if (!("IntersectionObserver" in window)) return start();
        var io = new IntersectionObserver(function (es) {
            if (es.some(function (en) { return en.isIntersecting; })) { io.disconnect(); start(); }
        });
        io.observe(stage);
    }
    if (document.readyState === "complete") whenSeen(); else window.addEventListener("load", whenSeen, { once: true });
    apply(); kick();
    // The floating "Chat with us" button stays off the film while the film is on screen (Philip 21 Dec 2026, 17:41); it is only hidden, never removed.
    try {
        new IntersectionObserver(function (es) {
            es.forEach(function (en) { document.documentElement.classList.toggle("fi-film-on", en.isIntersecting); });
        }, { threshold: 0.05 }).observe(fi);
    } catch (e) {}
})();
