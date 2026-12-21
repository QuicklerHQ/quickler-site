// One video player for the whole site (Philip 9 and 11 Nov 2026): play/pause,
// seek and fullscreen only, on a bar that fades through the Quickler logo's
// colours (css/qplayer.css). No volume control; volume is always at full,
// never muted. Markup: src/_includes/partials/video-player.njk. Every
// [data-qp] wrapper on the page is set up on load; the home video calls
// qPlayer() itself when its still is swapped for the video.
(function () {
    var SVG = {
        play: '<svg width="14" height="16" viewBox="0 0 14 16" aria-hidden="true"><path d="M1 0l13 8-13 8z" fill="currentColor"/></svg>',
        pause: '<svg width="14" height="16" viewBox="0 0 14 16" aria-hidden="true"><path d="M1 0h4v16H1zM9 0h4v16H9z" fill="currentColor"/></svg>',
        full: '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M1 6V1h5M10 1h5v5M15 10v5h-5M6 15H1v-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
    };
    function el(tag, cls, html) {
        var e = document.createElement(tag);
        if (cls) e.className = cls;
        if (html) e.innerHTML = html;
        return e;
    }
    window.qPlayer = function (wrap) {
        var v = wrap && wrap.querySelector("video");
        if (!v || wrap.querySelector(".qp-bar")) return;
        v.controls = false;
        var bar = el("div", "qp-bar");
        var pp = el("button", "qp-btn", SVG.pause);
        pp.type = "button"; pp.setAttribute("aria-label", "Pause");
        var seek = el("input", "qp-seek");
        seek.type = "range"; seek.min = 0; seek.max = 1000; seek.value = 0; seek.step = 1;
        seek.setAttribute("aria-label", "Seek");
        var fs = el("button", "qp-btn", SVG.full);
        fs.type = "button"; fs.setAttribute("aria-label", "Fullscreen");
        bar.appendChild(pp); bar.appendChild(seek);
        // Captions control (Philip 23 Nov 2026): CC button on and off, the active cue shown
        // in a band just below the video; the native track stays in the video (hidden mode)
        // for assistive technology. Choice is remembered; on unless the viewer turned it off.
        var track = v.querySelector("track");
        if (track) {
            var cc = el("button", "qp-btn qp-cc", "CC");
            cc.type = "button"; cc.setAttribute("aria-label", "Captions");
            var band = el("div", "qp-cap"); band.setAttribute("aria-hidden", "true");
            var line = el("span", "qp-cap-text"); band.appendChild(line);
            wrap.appendChild(band);
            var tt = track.track;
            var capOn = false;
            var saved = null;
            try { saved = localStorage.getItem("qp-captions"); } catch (e) {}
            var wantOn = wrap.hasAttribute("data-qp-muted") || saved !== "off"; // the home film (data-qp-muted) has no CC button, so its captions are always on // on by default (Philip 5 Dec 2026: subtitles automatically on); a viewer's CC off is remembered
            var paintCue = function () {
                var c = tt && tt.activeCues && tt.activeCues[0], s = "";
                if (c) { var a = tt.activeCues; var skip = parseFloat(wrap.getAttribute("data-qp-nocap")) || 0; for (var i = 0; i < a.length; i++) if (a[i].startTime >= skip) s += (s ? " " : "") + a[i].text.replace(/<[^>]+>/g, ""); }   // data-qp-nocap (home film): cues starting before that second are already on screen as text, so no caption for them
                line.textContent = s;
            };
            var setCap = function (on, remember) {
                capOn = on;
                cc.setAttribute("aria-pressed", on ? "true" : "false");
                wrap.classList.toggle("qp-cc-on", on);
                if (remember) { try { localStorage.setItem("qp-captions", on ? "on" : "off"); } catch (e) {} }
                paintCue();
            };
            if (tt) { tt.mode = "hidden"; tt.addEventListener("cuechange", paintCue); }
            // Subtitles in the viewer's language on every video (Philip 5 Dec 2026): the page's own
            // language first, else the browser's languages, from the list of translations that exist
            // (/captions/langs.json, written at build). No new control: CC still turns them on and off.
            var enSrc = null, tracks = v.querySelectorAll("track");
            for (var ti = 0; ti < tracks.length; ti++) if (tracks[ti].getAttribute("srclang") === "en") enSrc = tracks[ti].getAttribute("src");
            var slugM = enSrc && enSrc.match(/^\/captions\/([a-z0-9-]+)\.vtt$/);
            var hasLang = function (l) { for (var i = 0; i < tracks.length; i++) if (tracks[i].getAttribute("srclang") === l) return tracks[i]; return null; };
            if (slugM && (track.getAttribute("srclang") || "en") === "en") {
                langsList(function (map) {
                    var have = map[slugM[1]] || [], want = [], pl = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
                    if (pl !== "en") want.push(pl);
                    var nl = navigator.languages || [navigator.language || ""];
                    for (var i = 0; i < nl.length; i++) want.push(String(nl[i]).slice(0, 2).toLowerCase());
                    var pick = null;
                    for (var j = 0; j < want.length; j++) { if (want[j] === "en") break; if (have.indexOf(want[j]) > -1) { pick = want[j]; break; } }
                    if (!pick) return;
                    var t = hasLang(pick);
                    if (!t) {
                        t = document.createElement("track");
                        t.kind = "captions"; t.srclang = pick; t.label = pick;
                        t.src = "/captions/" + pick + "/" + slugM[1] + ".vtt";
                        v.appendChild(t);
                    }
                    if (tt) { tt.removeEventListener("cuechange", paintCue); tt.mode = "disabled"; }
                    tt = t.track; tt.mode = "hidden"; tt.addEventListener("cuechange", paintCue); paintCue();
                });
            }
            cc.addEventListener("click", function () { setCap(!capOn, true); });
            bar.appendChild(cc);
            setCap(wantOn, false);
        }
        bar.appendChild(fs);
        wrap.appendChild(bar);

        // data-qp-muted (home film, 21 Dec 2026): the page starts the film muted because browsers block
        // sound autoplay; one tap or click on the picture, or Play after a pause, turns the sound on.
        var mutedStart = wrap.hasAttribute("data-qp-muted");
        var userMuted = false;   // the home film's own sound button can turn sound off again
        function full() { if (mutedStart || userMuted) return; v.muted = false; v.volume = 1; }
        function paint() {
            seek.style.setProperty("--p", (seek.value / 10) + "%");
        }
        function sync() {
            var p = v.paused;
            pp.innerHTML = p ? SVG.play : SVG.pause;
            pp.setAttribute("aria-label", p ? "Play" : "Pause");
        }
        function toggle() { if (v.paused) { mutedStart = false; userMuted = false; full(); v.play(); } else { v.pause(); } }
        full();
        v.addEventListener("play", function () { full(); sync(); });
        v.addEventListener("pause", sync);
        v.addEventListener("ended", sync);
        v.addEventListener("volumechange", function () { if (v.muted || v.volume !== 1) full(); });
        v.addEventListener("timeupdate", function () {
            if (v.duration && !seeking) { seek.value = Math.round(v.currentTime / v.duration * 1000); paint(); }
        });
        var seeking = false;
        seek.addEventListener("input", function () {
            seeking = true;
            if (v.duration) v.currentTime = seek.value / 1000 * v.duration;
            paint();
        });
        seek.addEventListener("change", function () { seeking = false; });
        pp.addEventListener("click", toggle);
        v.addEventListener("click", function () {
            if ((mutedStart || userMuted) && !v.paused) { // a tap only turns the sound on; the film carries on from where it is (Philip 21 Dec 2026, 20:19)
                revealTap = false; mutedStart = false; userMuted = false; full();
                return;
            }
            if (revealTap) { revealTap = false; return; } // this tap only brought the bar back
            toggle();
        });
        // qp-sound (home film): the film's sound button asks for sound on or off. Never moves the film.
        wrap.addEventListener("qp-sound", function (e) {
            if (e.detail && e.detail.on) { mutedStart = false; userMuted = false; full(); }
            else { userMuted = true; v.muted = true; }
        });
        fs.addEventListener("click", function () {
            var d = document;
            if (d.fullscreenElement || d.webkitFullscreenElement) {
                (d.exitFullscreen || d.webkitExitFullscreen).call(d);
            } else if (wrap.requestFullscreen) { wrap.requestFullscreen(); }
            else if (wrap.webkitRequestFullscreen) { wrap.webkitRequestFullscreen(); }
            else if (v.webkitEnterFullscreen) { v.webkitEnterFullscreen(); }
        });
        // Space or K plays and pauses when the player itself has focus.
        wrap.addEventListener("keydown", function (e) {
            if (e.target === wrap && (e.key === " " || e.key === "k")) { e.preventDefault(); toggle(); }
        });
        // The bar hides while playing after 3 seconds without a mouse move, tap or key press
        // (Philip 21 Dec 2026, W-V-W-1; was 5 s), like YouTube. It stays while paused, while the
        // pointer is over the bar, while the seek handle is held or a bar control has keyboard
        // focus, and at the end. Any move, tap, key or focus brings it back. A tap that only
        // reveals the hidden bar does not also pause.
        var idleT = null, overBar = false, revealTap = false, lastTouch = 0;
        function kbdFocus() { try { return !!bar.querySelector(":focus-visible"); } catch (e) { return false; } }
        function hide() { if (!v.paused && !seeking && !overBar && !kbdFocus()) wrap.classList.add("qp-idle"); }
        function show() {
            wrap.classList.remove("qp-idle");
            clearTimeout(idleT);
            if (!v.paused) idleT = setTimeout(hide, 3000);
        }
        wrap.addEventListener("touchstart", function () { revealTap = wrap.classList.contains("qp-idle"); }, { passive: true, capture: true });
        wrap.addEventListener("mousemove", show);
        wrap.addEventListener("touchstart", function () { lastTouch = Date.now(); show(); }, { passive: true });
        wrap.addEventListener("focusin", show);
        wrap.addEventListener("keydown", show);
        bar.addEventListener("mouseenter", function () { overBar = true; show(); });
        bar.addEventListener("mouseleave", function () { overBar = false; show(); });
        wrap.addEventListener("mouseleave", function () {
            overBar = false;
            if (Date.now() - lastTouch < 1000) return; // the mouseleave a tap emulates is not the pointer leaving
            clearTimeout(idleT); hide();
        });
        seek.addEventListener("change", show);
        v.addEventListener("play", show);
        v.addEventListener("pause", function () { clearTimeout(idleT); wrap.classList.remove("qp-idle"); });
        v.addEventListener("ended", function () { clearTimeout(idleT); wrap.classList.remove("qp-idle"); });
        sync(); paint();
    };
    var langsCb = null, langsMap = null;
    function langsList(cb) {
        if (langsMap) return cb(langsMap);
        if (langsCb) return langsCb.push(cb);
        langsCb = [cb];
        try {
            fetch("/captions/langs.json", { credentials: "omit" }).then(function (r) { return r.ok ? r.json() : {}; })
                .then(function (m) { langsMap = m || {}; var c = langsCb; langsCb = null; c.forEach(function (f) { f(langsMap); }); })
                .catch(function () { langsMap = {}; });
        } catch (e) { langsMap = {}; }
    }
    // Only one video plays at a time.
    document.addEventListener("play", function (e) {
        // Only a video the viewer started pauses the others: not audio (the app windows' voice notes), not a muted autoplay (the home film).
        if (!e.target || e.target.tagName !== "VIDEO" || e.target.muted) return;
        var vids = document.querySelectorAll(".qp-wrap video");
        for (var i = 0; i < vids.length; i++) if (vids[i] !== e.target && !vids[i].paused) vids[i].pause();
    }, true);
    function boot() {
        var ws = document.querySelectorAll("[data-qp]");
        for (var i = 0; i < ws.length; i++) window.qPlayer(ws[i]);
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
