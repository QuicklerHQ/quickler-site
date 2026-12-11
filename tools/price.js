// Local prices from ONE setting. The only place the price is SET is `setting`
// in src/_data/pricing.js (gbp_month, gbp_year). Everything here is computed.
//
// Tokens written in templates, data and generators (resolved at build time by
// the "prices" transform in .eleventy.js, for the language of the page):
//   [[price:month]]            89 €  /  £75           monthly price
//   [[price:year]]             890 € /  £750          yearly price (local month x 10)
//   [[price:month/10]]         8,90 € / £7.50         any chain of *N and /N after month|year
//   [[price:year/12/20]]       "
//   [[priceNum:month]]         90 (plain number, dot decimal, for schema.org)
//   [[priceCur]]               EUR / GBP (ISO code, for schema.org)
//   [[priceWords:month]]       "Seventy-five pounds" (English/GBP), else same as price
//
// Rates: src/_data/fxrates.json (units per 1 GBP, committed; refreshed by
// tools/update-fx.py from a CC0 daily source, cross-checked). The build never uses the network.
const path = require("path");
const fs = require("fs");

const pricing = require(path.join(__dirname, "..", "src", "_data", "pricing.js"));
const setting = pricing.setting;
const fx = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "src", "_data", "fxrates.json"), "utf8"));

// Language -> currency and number-format locale. No entry means English / GBP.
const EUR = "EUR";
const LANGS = {
  en: ["GBP", "en-GB"],
  de: [EUR, "de-DE"], nl: [EUR, "nl-NL"], it: [EUR, "it-IT"], es: [EUR, "es-ES"], pt: [EUR, "pt-PT"],
  fr: [EUR, "fr-FR"], el: [EUR, "el-GR"], fi: [EUR, "fi-FI"], et: [EUR, "et-EE"], lv: [EUR, "lv-LV"],
  lt: [EUR, "lt-LT"], sk: [EUR, "sk-SK"], sl: [EUR, "sl-SI"], hr: [EUR, "hr-HR"], mt: [EUR, "mt-MT"],
  ga: [EUR, "ga-IE"], bg: [EUR, "bg-BG"], // Bulgaria joined the euro on 1 Jan 2026
  sv: ["SEK", "sv-SE"], da: ["DKK", "da-DK"], pl: ["PLN", "pl-PL"], cs: ["CZK", "cs-CZ"],
  hu: ["HUF", "hu-HU"], ro: ["RON", "ro-RO"],
  // English pages written for another country (Philip 11 Dec 2026, aye W-T-44): same English text,
  // the price in that country's currency with the pound figure in brackets, from the same rates and rounding.
  "en-us": ["USD", "en-US"], "en-au": ["AUD", "en-AU"], "en-nz": ["NZD", "en-NZ"],
  "en-ca": ["CAD", "en-CA"], "en-ie": [EUR, "en-IE"],
};
// English page slug -> country set. Northern Ireland stays in pounds. UK and all other English pages stay in pounds.
// field-compliance-software-australia-nz names both countries; it follows Australia (first named).
const REGION_PAGES = [
  [/-(us|united-states)\.html$/, "en-us"],
  [/-(au|australia|australia-nz)\.html$/, "en-au"],
  [/-(nz|new-zealand)\.html$/, "en-nz"],
  [/-(ca|canada)\.html$/, "en-ca"],
  [/(?<!northern)-(ie|ireland)\.html$/, "en-ie"],
];
// The local monthly price is rounded to a clean step: the largest of 1, 5, 10, 50, 100, 500, 1000,
// 5000, 10000, 50000 that is at most 1.5% of the price (EUR 90, SEK 1 010, HUF 33 200, IDR 1 500 000).
const STEPS = [1, 5, 10, 50, 100, 500, 1000, 5000, 10000, 50000];
const stepFor = (raw) => STEPS.filter((x) => x <= raw * 0.015).pop() || 1;
// Derived (per-report) figures that are not whole show 2 decimals, or none when the monthly price is 500+.
const BIG = 500;

const langOf = (lg) => (LANGS[lg] ? lg : "en");
const currencyOf = (lg) => LANGS[langOf(lg)][0];

// Monthly price in `cur`: GBP as set, others converted at the committed rate and rounded to a step.
// null when there is no rate for it (its countries then show US dollars).
function monthIn(cur) {
  if (cur === "GBP") return setting.gbp_month;
  const r = fx.rates[cur];
  if (!(r > 0)) return null;
  const raw = setting.gbp_month * r;
  const step = stepFor(raw);
  return Math.round(raw / step) * step;
}
function baseIn(cur, which) {
  if (which === "month") return monthIn(cur);
  return cur === "GBP" ? setting.gbp_year : monthIn(cur) * 10; // 2 months free stays true
}
const r2 = (v) => Math.round((v + 1e-9) * 100) / 100; // half up; the browser script uses the same

// Numeric value of an expression like month, year/12/20, month*5 in `cur`.
function value(cur, which, ops) {
  let v = baseIn(cur, which);
  for (const m of (ops || "").matchAll(/([*/])([0-9.]+)/g)) v = m[1] === "*" ? v * Number(m[2]) : v / Number(m[2]);
  return v;
}
function shown(cur, which, ops) {
  const v = value(cur, which, ops);
  if (Number.isInteger(v)) return v;
  return monthIn(cur) >= BIG ? Math.round(v) : r2(v);
}
function fmt(n, cur, lg) {
  const dec = Number.isInteger(n) ? 0 : 2;
  return new Intl.NumberFormat(LANGS[langOf(lg)][1], { style: "currency", currency: cur, minimumFractionDigits: dec, maximumFractionDigits: dec }).format(n);
}

const ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(" ");
const TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split(" ");
function words(n) {
  if (n < 20) return ONES[n];
  if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? "-" + ONES[n % 10] : "");
  if (n < 1000) return ONES[Math.floor(n / 100)] + " hundred" + (n % 100 ? " and " + words(n % 100) : "");
  return words(Math.floor(n / 1000)) + " thousand" + (n % 1000 ? (n % 1000 < 100 ? " and " : " ") + words(n % 1000) : "");
}

// Formatted price text for a page language, e.g. price("month", "de") -> "90 €".
function price(expr, lg) {
  const m = /^(month|year)((?:[*/][0-9.]+)*)$/.exec(expr);
  if (!m) throw new Error("price: bad expression " + expr);
  const cur = currencyOf(lg);
  let out = fmt(shown(cur, m[1], m[2]), cur, lg);
  if (setting.show_gbp_note && cur !== "GBP" && !m[2])  /* headline month/year only, not per-report figures */ out += " (" + fmt(shown("GBP", m[1], m[2]), "GBP", "en") + ")";
  return out;
}
function priceIn(expr, lg, cur) {
  const m = /^(month|year)((?:[*/][0-9.]+)*)$/.exec(expr);
  let out = fmt(shown(cur, m[1], m[2]), cur, lg);
  if (setting.show_gbp_note && cur !== "GBP" && !m[2]) out += " (" + fmt(shown("GBP", m[1], m[2]), "GBP", "en") + ")";
  return out;
}
function priceNum(expr, lg) {
  const m = /^(month|year)((?:[*/][0-9.]+)*)$/.exec(expr);
  return String(shown(currencyOf(lg), m[1], m[2]));
}
function priceWords(expr, lg) {
  const m = /^(month|year)$/.exec(expr);
  if (m && currencyOf(lg) === "GBP") {
    const w = words(shown("GBP", m[1], "")) + " pounds";
    return w[0].toUpperCase() + w.slice(1);
  }
  return price(expr, lg);
}

const EXPR = /^(month|year)((?:[*/][0-9.]+)*)$/;

// ---- Visitor country -> currency (used by the browser script, no network) ----
// Every country in tools/countries.json gets its own currency; one with no trusted rate shows US dollars.
const COUNTRIES = JSON.parse(fs.readFileSync(path.join(__dirname, "countries.json"), "utf8"));
const COUNTRY_CUR = {};
for (const [c, v] of Object.entries(COUNTRIES)) COUNTRY_CUR[c] = monthIn(v.cur) == null ? "USD" : v.cur;

// IANA time zone -> country, from the system tz database (zone.tab + aliases).
function zoneCountries() {
  const dir = "/usr/share/zoneinfo/";
  const tab = fs.readFileSync(dir + "zone.tab", "utf8");
  const z = {};
  tab.split("\n").forEach((l) => { if (l && l[0] !== "#") { const f = l.split("\t"); z[f[2]] = f[0]; } });
  fs.readFileSync(dir + "tzdata.zi", "utf8").split("\n").forEach((l) => {
    const f = l.split(" ");
    if (f[0] === "L" && z[f[1]]) z[f[2]] = z[f[1]];
  });
  return z;
}

// Every expression a page of language `lg` used (filled while the transform runs).
const USED = {};
function note(lg, e) { (USED[lg] = USED[lg] || new Set()).add(e); }

// Write _site/js/price-XX.js for every language: the page's default strings, the
// visitor-currency strings, and the time zones that differ from the default.
function writeGeoScripts(outDir) {
  const zc = zoneCountries();
  const runtime = fs.readFileSync(path.join(__dirname, "price-runtime.js"), "utf8")
    .replace(/^\s*\/\/.*$/gm, "").replace(/\n\s*/g, " ").trim();
  const M = {};
  for (const cur of new Set(Object.values(COUNTRY_CUR))) M[cur] = monthIn(cur);
  fs.mkdirSync(outDir, { recursive: true });
  for (const lg of Object.keys(LANGS)) {
    const exprs = [...(USED[lg] || [])].sort();
    if (!exprs.length) continue;
    const defCur = currencyOf(lg), d = {}, z = {};
    exprs.forEach((e) => (d[e] = price(e, lg)));
    for (const [zone, c] of Object.entries(zc)) {
      const cur = COUNTRY_CUR[c];
      if (cur && cur !== defCur) z[zone] = cur;
    }
    // Two expressions with the same default text must also read the same in every other currency.
    for (const e1 of exprs) for (const e2 of exprs) if (e1 < e2 && d[e1] === d[e2])
      for (const cur of Object.keys(M)) if (priceIn(e1, lg, cur) !== priceIn(e2, lg, cur)) throw new Error(`price: ${lg} "${d[e1]}" is both ${e1} and ${e2}, which differ in ${cur}`);
    const data = { l: LANGS[lg][1], g: [setting.gbp_month, setting.gbp_year, !!setting.show_gbp_note], d, m: M, z };
    fs.writeFileSync(path.join(outDir, "price-" + lg + ".js"), "(" + runtime + ")(" + JSON.stringify(data) + ",window);\n");
  }
}

// Replace every token in `text` for page language `lg`.
function resolve(text, lg) {
  if (typeof text !== "string" || text.indexOf("[[price") < 0) return text;
  if (text.indexOf("[[priceLang]]") >= 0) note(lg, "month"); // every page with the script has a file
  return text
    .replace(/\[\[price:([^\]]+)\]\]/g, (m, e) => (EXPR.test(e) ? (note(lg, e), price(e, lg)) : m)) // other tokens ([[price:bundles]]) are left alone
    .replace(/\[\[priceNum:([^\]]+)\]\]/g, (m, e) => (EXPR.test(e) ? priceNum(e, lg) : m))
    .replace(/\[\[priceWords:([^\]]+)\]\]/g, (m, e) => (EXPR.test(e) ? priceWords(e, lg) : m))
    .replace(/\[\[priceCur\]\]/g, currencyOf(lg))
    .replace(/\[\[priceLang\]\]/g, langOf(lg));
}

// Language of an output URL: /de/... -> de; an English page for another country -> en-us, en-au, ...; anything else -> en.
function langFromUrl(url) {
  for (const [re, key] of REGION_PAGES) if (re.test(url || "")) return key;
  const m = /^\/([a-z]{2})(\/|$)/.exec(url || "");
  return m && LANGS[m[1]] ? m[1] : "en";
}

if (Math.abs(setting.gbp_year - setting.gbp_month * 10) > 1e-9) {
  console.warn("[price] WARNING: gbp_year is not gbp_month x 10, so '2 months free' is not true in GBP");
}

module.exports = { COUNTRY_CUR, zoneCountries, writeGeoScripts, priceIn, setting, fx, LANGS, price, priceNum, priceWords, resolve, langFromUrl, currencyOf, monthIn, baseIn };
