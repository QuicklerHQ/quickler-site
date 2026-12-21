// Home quotes as short silent clips (Philip 21 Dec 2026): each .hey-pq reveals its own words a few at a time
// as if spoken, then the name and role, holds long enough to read, fades and loops, only while on screen.
// The text stays in the page (search engines and screen readers read it); every word keeps its place, so
// nothing moves. With reduced motion, or no IntersectionObserver, the whole quote just shows.
(function () {
    "use strict";
    var figs = [].slice.call(document.querySelectorAll(".hey-pq"));
    if (!figs.length) return;
    if (!("IntersectionObserver" in window)) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var lang = document.documentElement.lang || "en";
    var seg = null;
    try { seg = new Intl.Segmenter(lang, { granularity: "word" }); } catch (e) {}

    function wrapNode(node, words) {
        var t = node.nodeValue, frag = document.createDocumentFragment(), parts;
        if (/\s/.test(t.trim())) parts = t.split(/(\s+)/);
        else if (seg) parts = [].slice.call(seg.segment(t), 0).map(function (s) { return s.segment; });
        else parts = [t];
        parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
            var prev = words[words.length - 1];
            if (/^[\p{P}\p{S}]+$/u.test(p) && prev && prev.nextSibling === null && prev.parentNode === frag) { prev.textContent += p; return; }
            var s = document.createElement("span");
            s.className = "qw"; s.textContent = p;
            frag.appendChild(s); words.push(s);
        });
        node.parentNode.replaceChild(frag, node);
    }
    function textNodes(el, out) {
        for (var n = el.firstChild; n; n = n.nextSibling) {
            if (n.nodeType === 3 && n.nodeValue.trim()) out.push(n);
            else if (n.nodeType === 1) textNodes(n, out);
        }
        return out;
    }

    function setup(fig) {
        var q = fig.querySelector(".hey-pq-quote");
        if (!q) return null;
        var words = [];
        textNodes(q, []).forEach(function (n) { wrapNode(n, words); });
        if (!words.length) return null;
        var later = [].slice.call(fig.querySelectorAll(".hey-pq-stat, .hey-pq-who"));
        fig.classList.add("qa");
        return { fig: fig, words: words, later: later, timers: [] };
    }
    function clear(c) { c.timers.forEach(clearTimeout); c.timers = []; }
    function at(c, ms, fn) { c.timers.push(setTimeout(fn, ms)); }
    function reset(c) {
        c.fig.classList.remove("qa-out", "qa-play");
        c.words.forEach(function (w) { w.classList.remove("qw-on"); });
        c.later.forEach(function (l) { l.classList.remove("qw-on"); });
    }
    function run(c) {
        clear(c); reset(c);
        var n = c.words.length, t = 500;
        c.fig.classList.add("qa-play");
        c.words.forEach(function (w, i) {
            at(c, t + Math.floor(i / 3) * 800 + (i % 3) * 150, function () { w.classList.add("qw-on"); });
        });
        t += Math.floor((n - 1) / 3) * 800 + 600 + 700;
        c.later.forEach(function (l, i) { at(c, t + i * 600, function () { l.classList.add("qw-on"); }); });
        t += c.later.length * 600 + 3200 + n * 70;
        at(c, t, function () { c.fig.classList.add("qa-out"); });
        at(c, t + 900, function () { if (active === c) run(c); });
    }

    // Only ONE quote animates at a time: the one whose middle is nearest the middle of the screen, and only while
    // that middle is inside the central band (35% to 65% of the height). Any other quote shows its full text still.
    var cs = [], active = null, queued = false;
    figs.forEach(function (f) { var c = setup(f); if (c) cs.push(c); });
    if (!cs.length) return;
    function pick() {
        queued = false;
        var vh = window.innerHeight, mid = vh / 2, best = null, bd = Infinity;
        cs.forEach(function (c) {
            var r = c.fig.getBoundingClientRect(), m = r.top + r.height / 2, d = Math.abs(m - mid);
            if (m > vh * 0.35 && m < vh * 0.65 && d < bd) { best = c; bd = d; }
        });
        if (best === active) return;
        if (active && !(best && active.fig === best.fig)) { clear(active); reset(active); }
        active = best;
        if (active) run(active);
    }
    function queue() { if (!queued) { queued = true; requestAnimationFrame(pick); } }
    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", queue);
    queue();
})();
