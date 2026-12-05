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
// Rates: src/_data/fxrates.json (ECB reference rates, committed; refreshed by
// tools/update-fx.py). The build never uses the network.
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
};
// Round the local monthly price to this step (a clean marketing number).
const STEP = { GBP: 1, EUR: 1, SEK: 10, DKK: 5, PLN: 5, RON: 5, CZK: 10, HUF: 100,
  CHF: 1, NOK: 10, ISK: 100, TRY: 50, USD: 1, CAD: 1, AUD: 1, NZD: 1, SGD: 1, JPY: 100, INR: 50, ZAR: 10,
  ILS: 5, BRL: 5, MXN: 10, AED: 5, SAR: 5 };
// Pegged currencies: units per 1 USD (fixed by the central banks), so they follow the ECB USD rate.
const PEG_USD = { AED: 3.6725, SAR: 3.75 };
// Decimals shown on derived (per-report) figures that are not whole.
const DECIMALS = { CZK: 0, HUF: 0, JPY: 0, ISK: 0, INR: 0 };

const langOf = (lg) => (LANGS[lg] ? lg : "en");
const currencyOf = (lg) => LANGS[langOf(lg)][0];

function rate(cur) {
  if (PEG_USD[cur]) return rate("USD") * PEG_USD[cur] / 1; // per EUR: (USD per EUR) x (cur per USD)
  const r = fx.rates[cur];
  if (!(r > 0)) throw new Error("price: no rate for " + cur);
  return r;
}
// Monthly price in `cur`: GBP as set, others converted via the euro and rounded to the step.
function monthIn(cur) {
  if (cur === "GBP") return setting.gbp_month;
  const raw = (setting.gbp_month / rate("GBP")) * rate(cur);
  const step = STEP[cur] || 1;
  return Math.round(raw / step) * step;
}
function baseIn(cur, which) {
  if (which === "month") return monthIn(cur);
  return cur === "GBP" ? setting.gbp_year : monthIn(cur) * 10; // 2 months free stays true
}
const r2 = (v) => Math.round((v + Number.EPSILON) * 100) / 100;

// Numeric value of an expression like month, year/12/20, month*5 in `cur`.
function value(cur, which, ops) {
  let v = baseIn(cur, which);
  for (const m of (ops || "").matchAll(/([*/])([0-9.]+)/g)) v = m[1] === "*" ? v * Number(m[2]) : v / Number(m[2]);
  return v;
}
function shown(cur, which, ops) {
  const v = value(cur, which, ops);
  if (Number.isInteger(v)) return v;
  return DECIMALS[cur] === 0 ? Math.round(v) : r2(v);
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
// Countries whose currency we can price from the ECB rates (or a USD peg).
// ARS, CLP, COP and PEN are not ECB currencies; Argentina, Chile, Colombia, Peru
// (and Uruguay, Paraguay, Bolivia) are shown in US dollars instead.
const COUNTRY_CUR = {};
const put = (cur, list) => list.split(" ").forEach((c) => (COUNTRY_CUR[c] = cur));
put("EUR", "AT BE HR CY EE FI FR DE GR IE IT LV LT LU MT NL PT SK SI ES BG AD MC SM VA ME XK");
put("GBP", "GB GG JE IM"); put("SEK", "SE"); put("DKK", "DK"); put("PLN", "PL"); put("CZK", "CZ");
put("HUF", "HU"); put("RON", "RO"); put("CHF", "CH LI"); put("NOK", "NO"); put("ISK", "IS");
put("TRY", "TR"); put("USD", "US PR EC PA SV AR CL CO PE UY PY BO"); put("CAD", "CA"); put("AUD", "AU");
put("NZD", "NZ"); put("SGD", "SG"); put("JPY", "JP"); put("INR", "IN"); put("ZAR", "ZA");
put("ILS", "IL"); put("BRL", "BR"); put("MXN", "MX"); put("AED", "AE"); put("SAR", "SA");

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
  const all = {};
  for (const lg of Object.keys(LANGS)) {
    const exprs = [...(USED[lg] || [])].sort();
    if (!exprs.length) continue;
    const defCur = currencyOf(lg), d = {}, s = {}, z = {};
    exprs.forEach((e) => (d[e] = price(e, lg)));
    const curs = new Set(Object.values(COUNTRY_CUR));
    for (const cur of curs) {
      if (cur === defCur) continue;
      s[cur] = {}; exprs.forEach((e) => (s[cur][e] = priceIn(e, lg, cur)));
    }
    for (const [zone, c] of Object.entries(zc)) {
      const cur = COUNTRY_CUR[c];
      if (cur && cur !== defCur) z[zone] = cur;
    }
    // Two expressions with the same default text must also read the same in every other currency.
    for (const e1 of exprs) for (const e2 of exprs) if (e1 < e2 && d[e1] === d[e2])
      for (const cur of Object.keys(s)) if (s[cur][e1] !== s[cur][e2]) throw new Error(`price: ${lg} "${d[e1]}" is both ${e1} and ${e2}, which differ in ${cur}`);
    all[lg] = { d, s, z };
    const js = "(function(d,s,z){var t;try{t=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){return}var c=z[t];if(!c)return;var m=s[c],k=Object.keys(d).filter(function(e){return d[e]}).sort(function(a,b){return d[b].length-d[a].length}),r=new RegExp('(^|[^\\\\d.,])('+k.map(function(e){return d[e].replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')}).join('|')+')(?!\\\\d)','g'),inv={};k.forEach(function(e){inv[d[e]]=e});function f(x){return x.replace(r,function(_,a,b){return a+m[inv[b]]})}function go(){var w=document.createTreeWalker(document.body,4,{acceptNode:function(n){var p=n.parentNode.nodeName;return p=='SCRIPT'||p=='STYLE'||p=='TEXTAREA'?2:1}}),n,v;while(n=w.nextNode()){v=f(n.nodeValue);if(v!==n.nodeValue)n.nodeValue=v}document.title=f(document.title)}document.readyState=='loading'?document.addEventListener('DOMContentLoaded',go):go()})(" + JSON.stringify(d) + "," + JSON.stringify(s) + "," + JSON.stringify(z) + ");\n";
    require("fs").mkdirSync(outDir, { recursive: true });
    require("fs").writeFileSync(require("path").join(outDir, "price-" + lg + ".js"), js);
  }
  return all;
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

// Language of an output URL: /de/... -> de, anything else -> en.
function langFromUrl(url) {
  const m = /^\/([a-z]{2})(\/|$)/.exec(url || "");
  return m && LANGS[m[1]] ? m[1] : "en";
}

if (Math.abs(setting.gbp_year - setting.gbp_month * 10) > 1e-9) {
  console.warn("[price] WARNING: gbp_year is not gbp_month x 10, so '2 months free' is not true in GBP");
}

module.exports = { COUNTRY_CUR, zoneCountries, writeGeoScripts, priceIn, PEG_USD, setting, fx, LANGS, price, priceNum, priceWords, resolve, langFromUrl, currencyOf, monthIn, baseIn };
