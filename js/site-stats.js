// Site statistics (aye W-V-A-1, Philip 22 Dec 2026). No cookies. No IP, no user agent, no form contents, no email
// addresses or phone numbers. Sends batched events to t.quickler.co/s.
// Without "Yes" on the cookie box (No, or not answered) nothing is stored on the device: the random visit id lives in
// memory for this page only, and no email link code or email version is sent. With Yes the id is kept in
// sessionStorage (q_t) so the pages of one visit join up, and the link code is sent. A change to No clears it.
// The privacy pages (24 languages) list exactly what is recorded: change them BEFORE recording anything more.
// Only quickler.co and www.quickler.co count (not lab, not localhost). Skipped: ?notrack=1 or q_notrack
// (window.__qNo), staff (q_staff cookie), bots.
(function () {
  try {
    var H = location.hostname;
    if (window.__qNo || !navigator.sendBeacon || (H !== "quickler.co" && H !== "www.quickler.co")) return;
    if (navigator.webdriver || /bot|crawl|spider|headless|lighthouse|pagespeed|gtmetrix|preview|monitor|curl|python|node-fetch/i.test(navigator.userAgent)) return;
    if (/(?:^|;\s*)q_staff=1(?:;|$)/.test(document.cookie || "")) return;
    try { if (localStorage.getItem("q_notrack") === "1") return; } catch (e) {}
    if (/[?&]notrack=1(?:&|$)/.test(location.search)) return;

    var Q = [], W = window, D = document;
    // The cookie box answer, read the same way js/cookie-consent.js reads it, and read again every time.
    var KEY = "quickler_cookie_consent_v1";
    function yes() {
      try { var s = localStorage.getItem(KEY); if (s) return s === "granted"; } catch (e) {}
      try { var m = D.cookie.match(new RegExp("(?:^|; )" + KEY + "=([^;]*)")); return !!m && decodeURIComponent(m[1]) === "granted"; } catch (e) { return false; }
    }
    function newId() { return Math.random().toString(36).slice(2, 10); }
    var tab = newId(), had = false;
    function sync() {
      var y = yes();
      // Yes taken back: the id that was stored is not used again.
      if (had && !y) tab = newId();
      try {
        if (!y) sessionStorage.removeItem("q_t");
        else {
          var kept = had ? "" : sessionStorage.getItem("q_t");
          if (kept) tab = kept; else sessionStorage.setItem("q_t", tab);
        }
      } catch (e) {}
      had = y;
    }
    sync();
    // The cookie box answers on a click; look once the click has been handled.
    D.addEventListener("click", function () { setTimeout(sync, 0); }, true);
    var seg = location.pathname.split("/")[1] || "", lang = /^[a-z]{2}$/.test(seg) ? seg : "en";
    // Anything that looks like an email address or a phone number is dropped, never cut down.
    function clean(s) { return /@|%40|\+?\d(?:[\s().\/-]*\d){6,}/.test(s || "") ? "" : s || ""; }
    function cleanPath(s) { return /@|%40|\d{9,}/.test(s || "") ? "" : s || ""; }
    function add(e, a, b, c, n) {
      Q.push([e, a || "", b || "", c || "", n || 0]);
      if (Q.length >= 20) flush();
    }
    function flush() {
      sync();
      if (!Q.length) return;
      // The link code is filled in only as the event leaves, and only with Yes at that moment.
      Q.forEach(function (ev) { if (ev === view && had) { ev[2] = linkCode; ev[3] = linkVersion; } });
      var body = { t: tab, p: cleanPath(location.pathname).slice(0, 120), l: lang, d: W.innerWidth < 768 ? "m" : "d", v: Q.splice(0, 40) };
      try { navigator.sendBeacon("https://t.quickler.co/s", new Blob([JSON.stringify(body)], { type: "text/plain" })); } catch (e) {}
    }
    function code(s) { return clean(s).toLowerCase().replace(/[^a-z0-9_-]/g, "").slice(0, 24); }

    var q = new URLSearchParams(location.search), ref = "";
    try { ref = new URL(D.referrer).hostname.replace(/^www\./, ""); } catch (e) {}
    if (ref === "quickler.co") ref = "";
    var linkCode = code(q.get("utm_term") || q.get("s") || q.get("ref") || q.get("utm_source"));
    var linkVersion = code(q.get("utm_content"));
    var view = ["pv", ref.slice(0, 60), code(q.get("utm_source")), "", 0];
    Q.push(view);

    // "shown" is the state BEFORE the change: at visibilitychange the page already reads as hidden.
    var vis = 0, last = performance.now(), maxS = 0, shown = D.visibilityState === "visible", hiddenStart = !shown;
    function tick() { var t = performance.now(); if (shown) vis += t - last; last = t; shown = D.visibilityState === "visible"; }
    function scroll() {
      var h = D.documentElement.scrollHeight;
      var p = h > W.innerHeight ? Math.min(100, Math.round(((W.scrollY + W.innerHeight) / h) * 100)) : 100;
      if (p > maxS) maxS = p;
    }
    W.addEventListener("scroll", scroll, { passive: true });
    scroll();

    var lcp = 0, lcpSent = false;
    try { new PerformanceObserver(function (l) { var e = l.getEntries().pop(); if (e) lcp = e.startTime; }).observe({ type: "largest-contentful-paint", buffered: true }); } catch (e) {}

    D.addEventListener("click", function (ev) {
      var el = ev.target && ev.target.closest ? ev.target.closest("a,button,[role=button]") : null;
      if (!el) return;
      var label = (el.getAttribute("data-cta") || el.getAttribute("aria-label") || el.textContent || "").trim().replace(/\s+/g, " ");
      var kind = "btn", to = "";
      if (el.tagName === "A" && el.href) {
        try {
          var u = new URL(el.href);
          // Email and phone links: only the kind (and a data-cta name), never the words or the address.
          if (u.protocol === "mailto:" || u.protocol === "tel:") { kind = u.protocol.slice(0, -1); label = el.getAttribute("data-cta") || ""; }
          else {
            kind = u.hostname === H ? "in" : "out";
            to = (kind === "in" ? "" : u.hostname.replace(/^www\./, "")) + cleanPath(u.pathname).slice(0, 80);
            if (u.searchParams.get("cta")) label = u.searchParams.get("cta");
          }
        } catch (e) {}
      }
      add("click", kind, to, clean(label).slice(0, 40));
    }, true);

    // getAttribute, not f.id: a field named "id" would shadow it.
    function fid(f) { return code(f.getAttribute("id") || f.getAttribute("name") || f.getAttribute("data-async-form") || "form"); }
    var started = {};
    D.addEventListener("focusin", function (ev) {
      var f = ev.target && ev.target.form;
      if (f && !started[fid(f)]) { started[fid(f)] = 1; add("fstart", fid(f)); }
    }, true);
    D.addEventListener("submit", function (ev) {
      var f = ev.target, id = fid(f), n = 0;
      add("fsubmit", id);
      var iv = setInterval(function () {
        n++;
        // Only this form's own signals: contact forms set data-form-state, register-interest unhides register-error.
        var err = D.getElementById(id.replace(/-form$/, "") + "-error");
        if (f.hidden || f.dataset.formState === "success") { add("fok", id); clearInterval(iv); }
        else if (f.dataset.formState === "error" || (err && !err.hidden)) { add("ferr", id); clearInterval(iv); }
        else if (n > 40) clearInterval(iv);
      }, 500);
    }, true);

    var S = new WeakMap();
    // File name only. Clips that load late keep it in data-src or a <source> until then.
    function vname(v) {
      var c = v.querySelector("source");
      var u = v.currentSrc || v.getAttribute("src") || v.getAttribute("data-src") || (c && c.getAttribute("src")) || "";
      return /^(blob|data):/.test(u) ? "" : u.split("?")[0].split("#")[0].split("/").pop().slice(0, 80);
    }
    function vget(v) {
      var s = S.get(v), nm = vname(v);
      // A player that swaps its file starts a fresh count.
      if (!s || (nm && s.nm && nm !== s.nm)) { s = { nm: nm, au: v.autoplay && v.muted ? "a" : "", sent: {}, pl: 0, fl: 0, ls: null, lap: 0, mu: v.muted }; S.set(v, s); }
      if (!s.nm) s.nm = nm;
      return s;
    }
    function once(s, e) { if (!s.sent[e]) { s.sent[e] = 1; add("v_" + e, s.nm, s.au); } }
    function acc(v, s) { if (s.ls != null) s.pl += Math.max(0, Math.min(5, (performance.now() - s.ls) / 1000)); s.ls = v.paused || v.ended ? null : performance.now(); }
    function vflush() {
      D.querySelectorAll("video").forEach(function (v) {
        var s = S.get(v); if (!s) return;
        acc(v, s);
        if (s.pl - s.fl >= 1) { add("v_secs", s.nm, s.au, "", Math.round(s.pl - s.fl)); s.fl = s.pl; }
      });
    }
    function on(type, fn) { D.addEventListener(type, function (ev) { var v = ev.target; if (v && v.tagName === "VIDEO") fn(v, vget(v)); }, true); }
    // "playing", not "play": a clip the browser refuses or cannot decode fires "play" and never shows a frame.
    on("playing", function (v, s) { s.ls = performance.now(); once(s, "play"); });
    on("waiting", function (v, s) { acc(v, s); s.ls = null; });
    on("pause", acc);
    on("timeupdate", function (v, s) {
      acc(v, s);
      if (s.lap || !v.duration || !isFinite(v.duration)) return;
      var f = v.currentTime / v.duration;
      if (f >= 0.25) once(s, "25"); if (f >= 0.5) once(s, "50"); if (f >= 0.75) once(s, "75"); if (f >= 0.97) once(s, "100");
    });
    on("ended", function (v, s) { once(s, "100"); s.lap = 1; acc(v, s); });
    on("volumechange", function (v, s) { if (s.mu && !v.muted && v.volume > 0) once(s, "unmute"); s.mu = v.muted; });
    var io = "IntersectionObserver" in W ? new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { once(vget(e.target), "seen"); io.unobserve(e.target); } });
    }, { threshold: 0.5 }) : null;
    function scan() {
      D.querySelectorAll("video").forEach(function (v) {
        if (S.has(v)) return;
        var s = vget(v);
        if (io) io.observe(v);
        if (!v.paused && v.readyState > 2) { s.ls = performance.now(); once(s, "play"); }  // already playing before this script ran
      });
    }
    scan();
    if (W.MutationObserver) new MutationObserver(scan).observe(D.documentElement, { childList: true, subtree: true });

    function leave() {
      tick(); scroll(); vflush();
      if (vis >= 500) add("pt", String(Math.round(maxS / 10) * 10), "", "", Math.round(vis / 1000));
      vis = 0;
      if (lcp && !lcpSent && !hiddenStart) { add("lcp", "", "", "", Math.round(lcp)); lcpSent = true; }
      flush();
    }
    D.addEventListener("visibilitychange", function () { if (D.visibilityState === "hidden") leave(); else tick(); });
    W.addEventListener("pagehide", leave);
    setInterval(flush, 15000);
  } catch (e) {}
})();
