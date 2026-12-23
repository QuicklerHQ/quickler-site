// Real-visit counter (Philip 9 Dec 2026: "a real visit is someone who spends time on the site and scrolls or
// interacts with something"). Cookie-free: nothing is stored on the device (session flag removed 23 Dec 2026), and no
// IP is kept. When a page has been VISIBLE for 10 seconds AND the person has scrolled, clicked, tapped or typed
// (a real, trusted event), one tiny message goes to the existing click log at t.quickler.co (term "visit",
// content "<language folder>.<1 or n>", path). ".1" = a real page reached from outside this site, which is what
// counts as a visit; ".n" = a real page reached from another page of this site. Skipped: bots (webdriver, headless, crawler names), staff
// (q_staff cookie), and any browser that opened https://quickler.co/?notrack=1 (q_notrack in localStorage).
(function () {
  try {
    if (!navigator.sendBeacon || !/^(www\.)?quickler\.co$/.test(location.hostname)) return;
    if (navigator.webdriver || /bot|crawl|spider|headless|lighthouse|pagespeed|gtmetrix|preview|monitor|curl|python|node-fetch/i.test(navigator.userAgent)) return;
    if (/(?:^|;\s*)q_staff=1(?:;|$)/.test(document.cookie || "")) return;
    try { if (localStorage.getItem("q_notrack") === "1") return; } catch (e) {}
    var q = new URLSearchParams(location.search);
    if (q.get("notrack")) return;
    var seg = location.pathname.split("/")[1] || "";
    var lang = /^[a-z]{2}$/.test(seg) ? seg : "en";
    var visibleMs = 0, last = performance.now(), touched = false, sent = false;
    function tick() {
      var t = performance.now();
      if (document.visibilityState === "visible") visibleMs += t - last;
      last = t;
    }
    function check() {
      if (sent) return;
      tick();
      if (!touched || visibleMs < 10000) return;
      sent = true;
      // Came from another page of this site = a further page, not a new visit. Read from the browser, nothing stored.
      var first = /^https:\/\/(www\.)?quickler\.co\//.test(document.referrer) ? "n" : "1";
      navigator.sendBeacon("https://t.quickler.co/c", new Blob([JSON.stringify({
        t: "visit", c: lang + "." + first, p: location.pathname
      })], { type: "text/plain" }));
    }
    function touch(e) {
      if (e && e.isTrusted === false) return;
      touched = true;
      check();
    }
    ["scroll", "pointerdown", "keydown", "touchstart", "wheel"].forEach(function (n) {
      window.addEventListener(n, touch, { capture: true, passive: true });
    });
    document.addEventListener("visibilitychange", tick);
    setInterval(check, 1000);
  } catch (e) {}
})();
