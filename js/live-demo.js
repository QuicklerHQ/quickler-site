/* Quickler live demo: next date, computed in UK time (30 Nov 2026).
   Every Thursday 12:30 to 12:50 UK time from Thu 3 Dec 2026; no demo on 24 or 31 Dec.
   Used in the browser (banner and /live-demo/ page) and at build time (src/_data/liveDemo.js). */
(function (root) {
  var FIRST = Date.UTC(2026, 11, 3), END_MIN = 12 * 60 + 50, DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function ukNow(d) {
    var p = {};
    new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/London", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", hourCycle: "h23" })
      .formatToParts(d || new Date()).forEach(function (x) { p[x.type] = +x.value; });
    return { ms: Date.UTC(p.year, p.month - 1, p.day), min: p.hour * 60 + p.minute };
  }
  function skipped(dt) { var m = dt.getUTCMonth(), d = dt.getUTCDate(); return m === 11 && (d === 24 || d === 31); }
  function nextDemo(now) {
    var u = ukNow(now), ms = Math.max(u.ms, FIRST);
    var dt = new Date(ms);
    if (ms === u.ms && u.min >= END_MIN && dt.getUTCDay() === 4) dt = new Date(ms + 864e5);
    for (var i = 0; i < 400; i++) {
      if (dt.getUTCDay() === 4 && dt.getTime() >= FIRST && !skipped(dt)) break;
      dt = new Date(dt.getTime() + 864e5);
    }
    var d = dt.getUTCDate(), m = dt.getUTCMonth();
    return { y: dt.getUTCFullYear(), m: m, d: d, short: "Thu " + d + " " + MONTHS[m].slice(0, 3), day: d + " " + MONTHS[m].slice(0, 3), long: "Thursday " + d + " " + MONTHS[m] + " " + dt.getUTCFullYear() };
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { nextDemo: nextDemo };
  root.quicklerNextDemo = nextDemo;
  if (typeof document === "undefined") return;
  // 12:30 UK on that date, shown in the visitor's own time zone (browser Intl, no lookups). Empty when it is also 12:30 for them.
  function yourTime(n) {
    try {
      var utc = Date.UTC(n.y, n.m, n.d, 12, 30), p = {};
      new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/London", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", hourCycle: "h23" })
        .formatToParts(new Date(utc)).forEach(function (x) { p[x.type] = +x.value; });
      var off = Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - utc;
      var t = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(utc - off));
      return t === "12:30" ? "" : " (" + t + " your time)";
    } catch (e) { return ""; }
  }
  function paint() {
    var n = nextDemo();
    [].forEach.call(document.querySelectorAll("[data-demo-yours]"), function (e) { e.textContent = yourTime(n); });
    [].forEach.call(document.querySelectorAll("[data-demo-short]"), function (e) { e.textContent = n.short; });
    [].forEach.call(document.querySelectorAll("[data-demo-long]"), function (e) { e.textContent = n.long; });
    [].forEach.call(document.querySelectorAll("[data-demo-day]"), function (e) { e.textContent = n.day; });
  }
  function go() { paint(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  setInterval(paint, 600000);
})(typeof window !== "undefined" ? window : this);
