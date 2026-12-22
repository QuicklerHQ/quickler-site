// Feature clips on the home page (Philip 21 Dec 2026): each .fc-video is a muted loop that plays only
// while it is on screen and pauses when it is not. Its file loads when it first comes near the screen.
// With reduced motion switched on, or no IntersectionObserver, the poster picture stays and nothing plays.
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
    if (reduce || !("IntersectionObserver" in window)) return;
    // A short fade for each film card as it comes near the screen. Safe by design: only a card still BELOW the screen when the page opens is faded out, and it
    // comes back the moment it is at the bottom edge of the screen, already passed, or the page jumps to it (scroll, resize, anchor links, tab shown again).
    // Nothing is hidden if this script fails.
    var cards = [].slice.call(document.querySelectorAll(".hc-fig"));
    if (cards.length) {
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
    var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
            var v = e.target;
            if (e.isIntersecting) {
                if (!v.getAttribute("src")) v.setAttribute("src", v.getAttribute("data-src"));
                v.muted = true; v.defaultMuted = true;
                start(v);
            } else {
                v.pause();
            }
        });
    }, { rootMargin: "200px 0px", threshold: 0.15 });
    vids.forEach(function (v) { io.observe(v); });
})();
