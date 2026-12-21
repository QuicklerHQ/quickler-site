// Every video on the site pauses when the visitor leaves it (Philip 21 Dec 2026, 22:20): the tab is hidden or the
// window minimised, or the video is scrolled out of view. When they come back, only a video that was playing when
// they left carries on, from the same second (nothing restarts). A video the visitor paused stays paused.
// Covers every <video> on every page, including ones added later (players, clips, lightboxes). A YouTube frame that
// has been opened is paused when the tab is hidden (its page is kept playing while scrolling, by design) and is not
// started again by this script. No controls are added.
(function () {
    "use strict";
    var ours = typeof WeakSet === "function" ? new WeakSet() : null;   // videos this script paused
    if (!ours || !("IntersectionObserver" in window)) return;
    var inView = typeof WeakMap === "function" ? new WeakMap() : null;
    var seen = [];

    function pip(v) { return document.pictureInPictureElement === v; }
    function wanted(v) { return pip(v) || (!document.hidden && inView.get(v) !== false); }

    function settle(v) {
        if (wanted(v)) {
            if (ours.has(v)) {
                ours.delete(v);
                var p = v.play();
                if (p && p.catch) p.catch(function () {});
            }
        } else if (!v.paused && !v.ended) {
            ours.add(v);
            v.pause();
        }
    }

    var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { inView.set(e.target, e.isIntersecting); settle(e.target); });
    }, { threshold: 0 });

    function watch(v) {
        if (seen.indexOf(v) !== -1) return;
        seen.push(v);
        io.observe(v);
    }
    function scan(root) {
        if (root.nodeType !== 1) return;
        if (root.tagName === "VIDEO") watch(root);
        [].forEach.call(root.querySelectorAll ? root.querySelectorAll("video") : [], watch);
    }
    scan(document.documentElement);
    try {
        new MutationObserver(function (ms) {
            ms.forEach(function (m) { [].forEach.call(m.addedNodes, scan); });
        }).observe(document.documentElement, { childList: true, subtree: true });
    } catch (e) {}

    // A play the visitor (or the page) starts is no longer "paused by us". One that starts while the tab is hidden
    // (a muted autoplay that began in a background tab) waits until the tab is shown.
    document.addEventListener("play", function (e) {
        var v = e.target;
        if (!v || v.tagName !== "VIDEO") return;
        ours.delete(v);
        if (document.hidden) settle(v);
    }, true);

    function youtube(cmd) {
        [].forEach.call(document.querySelectorAll('iframe[src*="youtube"][src*="enablejsapi"]'), function (f) {
            try { f.contentWindow.postMessage(JSON.stringify({ event: "command", func: cmd, args: [] }), "*"); } catch (e) {}
        });
    }
    function all() { seen.forEach(settle); }
    document.addEventListener("visibilitychange", function () {
        if (document.hidden) youtube("pauseVideo");
        all();
    });
    window.addEventListener("pagehide", function () { youtube("pauseVideo"); seen.forEach(function (v) { if (!v.paused && !v.ended) { ours.add(v); v.pause(); } }); });
    window.addEventListener("pageshow", function (e) { if (e.persisted) all(); });
})();
