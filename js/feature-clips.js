// Feature clips on the home page (Philip 21 Dec 2026): each .fc-video is a muted loop that plays only
// while it is on screen and pauses when it is not. Its file loads when it first comes near the screen.
// Reduced motion does NOT stop them (Philip 22 Dec 2026: phones with "remove animations" or battery saver switched it on and the clips never played);
// they are slow, gentle app demos. A tap on a clip starts it if the browser blocked autoplay. Only the card fade below respects reduced motion.
(function () {
    "use strict";
    // Every clip card the same size (Philip 22 Dec 2026): the words box of every card takes the height of the tallest, whatever the language or screen width.
    var caps = [].slice.call(document.querySelectorAll(".hc-cap"));
    if (caps.length) {
        var even = function () {
            caps.forEach(function (c) { c.style.minHeight = ""; });
            var m = 0;
            caps.forEach(function (c) { m = Math.max(m, c.getBoundingClientRect().height); });
            if (m) caps.forEach(function (c) { c.style.minHeight = Math.ceil(m) + "px"; });
        };
        even();
        window.addEventListener("resize", even);
        window.addEventListener("load", even);
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(even);
    }
    var vids = [].slice.call(document.querySelectorAll(".fc-video"));
    if (!vids.length) return;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var hasIO = "IntersectionObserver" in window;
    // A short fade for each film card as it comes near the screen. Safe by design: only a card still BELOW the screen when the page opens is faded out, and it
    // comes back the moment it is at the bottom edge of the screen, already passed, or the page jumps to it (scroll, resize, anchor links, tab shown again).
    // Nothing is hidden if this script fails.
    var cards = [].slice.call(document.querySelectorAll(".hc-fig"));
    if (cards.length && !reduce && hasIO) {
        document.documentElement.classList.add("hc-js");
        var hidden = cards.filter(function (c) { return c.getBoundingClientRect().top > window.innerHeight; });
        hidden.forEach(function (c) { c.classList.add("hc-pre"); });
        var check = function () {
            hidden = hidden.filter(function (c) {
                if (c.getBoundingClientRect().top < window.innerHeight * 1.05) { c.classList.remove("hc-pre"); return false; }
                return true;
            });
            if (!hidden.length) {
                window.removeEventListener("scroll", check); window.removeEventListener("resize", check);
                window.removeEventListener("hashchange", check); document.removeEventListener("visibilitychange", check);
            }
        };
        window.addEventListener("scroll", check, { passive: true });
        window.addEventListener("resize", check);
        window.addEventListener("hashchange", check);
        document.addEventListener("visibilitychange", check);
    }
    // Play, and if the browser says no (Firefox can refuse a play() made before the file has loaded) try again when the file is ready and on the next touch or scroll, while the clip is still on screen.
    var onScreen = function (v) { var r = v.getBoundingClientRect(); return r.bottom > 0 && r.top < window.innerHeight && r.right > 0 && r.left < window.innerWidth; };
    var start = function (v) {
        var p = v.play();
        if (p && p.catch) p.catch(function () {
            var again = function () { if (v.paused && onScreen(v)) { var q = v.play(); if (q && q.catch) q.catch(function () {}); } };
            v.addEventListener("canplay", again, { once: true });
            window.addEventListener("scroll", again, { once: true, passive: true });
            window.addEventListener("touchstart", again, { once: true, passive: true });
        });
    };
    // Still pictures: a row on screen as the page opens gets them at once, every other row once the page has loaded (23 Dec 2026: six of them up front slowed a
    // phone's first screen). The whole row is watched, not each clip: on a phone the row is swiped sideways, and a clip off to the side needs its picture too.
    var picture = function (v) { if (v.getAttribute("data-poster") && !v.getAttribute("poster")) v.setAttribute("poster", v.getAttribute("data-poster")); };
    var row = function (v) { return v.closest(".hc-group") || v; };
    var pictures = function () { vids.forEach(picture); };
    if (!hasIO) pictures();
    else {
        var near = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) {
                if (!e.isIntersecting) return;
                near.unobserve(e.target);
                vids.forEach(function (v) { if (row(v) === e.target) picture(v); });
            });
        }, { rootMargin: "100px 0px" });
        vids.forEach(function (v) { near.observe(row(v)); });
        if (document.readyState === "complete") pictures(); else window.addEventListener("load", pictures, { once: true });
    }
    // A tap or click on the clip itself starts it if autoplay was blocked.
    vids.forEach(function (v) {
        v.addEventListener("click", function () { if (!v.paused) return; picture(v); if (!v.getAttribute("src")) v.setAttribute("src", v.getAttribute("data-src")); v.muted = true; start(v); });
    });
    // Pause everything when the page is hidden; clips still on screen start again when it is shown.
    document.addEventListener("visibilitychange", function () {
        vids.forEach(function (v) { if (document.hidden) v.pause(); else if (v.getAttribute("src") && onScreen(v)) start(v); });
    });
    // Without IntersectionObserver every clip loads and plays at once.
    if (!hasIO) {
        vids.forEach(function (v) { v.setAttribute("src", v.getAttribute("data-src")); v.muted = true; v.defaultMuted = true; start(v); });
        return;
    }
    var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
            var v = e.target;
            if (e.isIntersecting) {
                picture(v);
                if (!v.getAttribute("src")) v.setAttribute("src", v.getAttribute("data-src"));
                v.muted = true; v.defaultMuted = true;
                start(v);
            } else {
                v.pause();
            }
        });
    }, { rootMargin: "200px 0px", threshold: 0.15 });
    // Clip files are fetched only once the rest of the page has loaded (their still pictures show until then), even for a clip already on screen (23 Dec 2026).
    var watch = function () { vids.forEach(function (v) { io.observe(v); }); };
    if (document.readyState === "complete") watch(); else window.addEventListener("load", watch, { once: true });
})();
