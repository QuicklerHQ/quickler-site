// Feature clips on the home page (Philip 21 Dec 2026): each .fc-video is a muted loop that plays only
// while it is on screen and pauses when it is not. Its file loads when it first comes near the screen.
// With reduced motion switched on, or no IntersectionObserver, the poster picture stays and nothing plays.
(function () {
    "use strict";
    var vids = [].slice.call(document.querySelectorAll(".fc-video"));
    if (!vids.length) return;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return;
    // Gentle reveal of each film card as its group scrolls in (nothing is hidden without this script, or with reduced motion).
    var cards = [].slice.call(document.querySelectorAll(".hc-fig"));
    if (cards.length) {
        document.documentElement.classList.add("hc-js");
        var rv = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("hc-in"); rv.unobserve(e.target); } });
        }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
        cards.forEach(function (c) { rv.observe(c); });
    }
    var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
            var v = e.target;
            if (e.isIntersecting) {
                if (!v.getAttribute("src")) v.setAttribute("src", v.getAttribute("data-src"));
                var p = v.play();
                if (p && p.catch) p.catch(function () {});
            } else {
                v.pause();
            }
        });
    }, { rootMargin: "200px 0px", threshold: 0.15 });
    vids.forEach(function (v) { io.observe(v); });
})();
