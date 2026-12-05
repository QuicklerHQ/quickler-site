// Browser side of the visitor-country price swap. tools/price.js fills the DATA object
// and writes it as /js/price-XX.js. No network. Not loaded by the build itself.
// D: page-default text per expression; M: monthly local price per currency;
// Z: time zone -> currency; L: number locale; G: [gbp month, gbp year, show GBP bracket].
(function (DATA, win) {
  var D = DATA.d, M = DATA.m, Z = DATA.z, L = DATA.l, G = DATA.g;
  var tz;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { return; }
  var cur = Z[tz];
  if (!cur || !M[cur]) return;
  function money(n, c, loc) {
    var dec = n % 1 === 0 ? 0 : 2;
    return new Intl.NumberFormat(loc, { style: "currency", currency: c, minimumFractionDigits: dec, maximumFractionDigits: dec }).format(n);
  }
  function show(expr) {
    var p = /^(month|year)((?:[*\/][0-9.]+)*)$/.exec(expr), v, g, ops = p[2];
    v = p[1] === "month" ? M[cur] : cur === "GBP" ? G[1] : M[cur] * 10;
    g = p[1] === "month" ? G[0] : G[1];
    ops.replace(/([*\/])([0-9.]+)/g, function (_, o, n) { v = o === "*" ? v * n : v / n; g = o === "*" ? g * n : g / n; return ""; });
    if (v % 1 !== 0) v = M[cur] >= 500 ? Math.round(v) : Math.round((v + 1e-9) * 100) / 100;
    var out = money(v, cur, L);
    if (G[2] && cur !== "GBP" && !ops) out += " (" + money(g, "GBP", "en-GB") + ")";
    return out;
  }
  var keys = Object.keys(D).sort(function (a, b) { return D[b].length - D[a].length; });
  var re = new RegExp("(^|[^\\d.,])(" + keys.map(function (e) { return D[e].replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|") + ")(?!\\d)", "g");
  var inv = {};
  keys.forEach(function (e) { inv[D[e]] = e; });
  function swap(x) { return x.replace(re, function (_, a, b) { return a + show(inv[b]); }); }
  win.__qpShow = show;
  function go() {
    var w = document.createTreeWalker(document.body, 4, { acceptNode: function (n) { var p = n.parentNode.nodeName; return p == "SCRIPT" || p == "STYLE" || p == "TEXTAREA" ? 2 : 1; } }), n, v;
    while ((n = w.nextNode())) { v = swap(n.nodeValue); if (v !== n.nodeValue) n.nodeValue = v; }
    document.title = swap(document.title);
  }
  document.readyState == "loading" ? document.addEventListener("DOMContentLoaded", go) : go();
})
