/* Language sites are self-contained (Philip 4 Dec 2026 22:48). Every internal page link on a page in /<lang>/ goes to the
 * page's version in that language (src/_data/pagemap.json), or else to that language's home, never to English.
 * The language picker in the footer is the only way out. */
const map = require("../src/_data/pagemap.json");
const chrome = require("../src/_data/chrome.json");
const fs = require("fs"), path = require("path");
// Per-language guides index (the footer's "Guides" link, Philip 4 Dec 2026): a language gets one as soon as it has a local guide,
// i.e. a page under src/<lang>/ with articlePanels that is not one of the core pages in the map. Found by scanning front matter,
// so a new guide appears in its language's index with no other edit.
const GUIDES_SLUG = { es: "guias", it: "guide", pt: "guias", fr: "guides", de: "leitfaeden", nl: "gidsen", pl: "poradniki", ro: "ghiduri", cs: "pruvodci", sv: "guider", el: "odigoi", hu: "utmutatok", da: "guider", fi: "oppaat", sk: "sprievodcovia", bg: "rakovodstva", hr: "vodici", lt: "vadovai", lv: "celvedi", sl: "vodniki", et: "juhendid", mt: "gwidi", ga: "treoracha" };
const coreUrls = new Set(); for (const v of Object.values(map)) for (const u of Object.values(v)) coreUrls.add(u);
function localGuides() {
  const out = [];
  for (const l of Object.keys(GUIDES_SLUG)) {
    const dir = path.join(__dirname, "..", "src", l); if (!fs.existsSync(dir)) continue;
    const items = [], files = [];
    for (const f of fs.readdirSync(dir).filter((n) => n.endsWith(".njk")).sort()) {
      let fm; try { const raw = fs.readFileSync(path.join(dir, f), "utf8"); fm = JSON.parse(raw.split("\n---\n")[0].replace(/^---json\n/, "")); } catch (e) { continue; }
      if (!fm.articlePanels || fm.indexHidden || !fm.permalink) continue;
      const url = fm.permalink.replace(/index\.html$/, "");
      if (coreUrls.has(url) || url === "/" + l + "/" + GUIDES_SLUG[l] + "/") continue;
      const seo = fm.seo || {};
      files.push("src/" + l + "/" + f);
      items.push({ href: url, title: String(seo.title || (fm.hero && fm.hero.heading) || f).split(" | ")[0], text: seo.description || "" });
    }
    if (items.length) out.push({ lang: l, slug: GUIDES_SLUG[l], items, files });
  }
  return out;
}
const guideIdx = localGuides();
if (!map.guides) map.guides = { en: "/pages/guides.html" };
for (const g of guideIdx) map.guides[g.lang] = "/" + g.lang + "/" + g.slug + "/";
// Home pages: English "/" and each language home (they were an explicit list in each home's front matter; now one set, same as every other page).
if (!map.home) { map.home = { en: "/" }; for (const l of Object.keys(chrome)) if (l !== "en") map.home[l] = "/" + l + "/"; }
// Health and safety news: the index and each story that has local versions join the page map, so hreflang, the sitemap and
// the footer's "Health and safety news" link all follow (9 Dec 2026).
{
  const hs = require("../src/_data/hsnews.json");
  map.hsnews = { en: "/news/health-and-safety/" };
  for (const n of hs) {
    const ls = Object.keys(n.versions || {}); if (!ls.length) continue;
    map["hsnews:" + n.id] = { en: "/news/health-and-safety/" + n.id + "/" };
    for (const l of ls) { map.hsnews[l] = "/" + l + "/news/health-and-safety/"; map["hsnews:" + n.id][l] = "/" + l + "/news/health-and-safety/" + n.id + "/"; }
  }
}
const rev = {}; // any url -> key
for (const [key, v] of Object.entries(map)) for (const u of Object.values(v)) rev[u] = key;
const ASSET = /^\/(assets|css|js|appui|print|twiml|captions|videos-files)\//;
const FILE = /\.(png|jpe?g|svg|webp|gif|css|js|json|xml|txt|pdf|docx?|xlsx?|csv|vtt|mp4|webm|woff2?|ico|webmanifest)$/i;
const code = (l) => String(l || "en").slice(0, 2).toLowerCase();
const has = (l) => !!chrome[code(l)];
function lurl(href, lang) {
  const l = code(lang);
  if (l === "en" || !has(l) || typeof href !== "string" || href[0] !== "/" || href[1] === "/") return href;
  const m = /^([^?#]*)([?#].*)?$/.exec(href); const p = m[1], rest = m[2] || "";
  if (p.startsWith("/" + l + "/") || p === "/" + l) return href;
  if (ASSET.test(p) || FILE.test(p)) return href;
  if (p === "/" || p === "/index.html") return "/" + l + "/";
  const key = rev[p] || rev[p.replace(/index\.html$/, "")];
  const t = key && map[key][l];
  return t ? t + (t === "/" + l + "/" ? "" : rest) : "/" + l + "/";
}
function hreflangs(url) {
  const key = rev[url]; if (!key) return [];
  const v = map[key]; const out = [{ lang: "en-GB", href: "https://quickler.co" + v.en }];
  for (const [l, u] of Object.entries(v)) if (l !== "en") out.push({ lang: l, href: "https://quickler.co" + u });
  out.push({ lang: "x-default", href: "https://quickler.co" + v.en });
  return out;
}
// Same set for a full URL (sitemap.xml xhtml:link alternates). Empty when the page has no translations.
function altsFor(loc) {
  const u = String(loc || "").replace("https://quickler.co", "") || "/";
  const a = hreflangs(u);
  return a.length > 1 ? a : [];
}
// Footer links in a language that have no page in that language used to fall back to that language's home (Philip 21 Dec 2026 23:14).
// Those links are now left out of the footer columns, and a column left with no link goes with them. Nothing else on the page changes.
function pruneFooter(html, l) {
  const a = html.indexOf('<div class="site-foot-cols">'); if (a < 0) return html;
  const b = html.indexOf('<div class="site-foot-social"', a); if (b < 0) return html;
  const keep = (h) => h[0] !== "/" || h[1] === "/" || lurl(h, l) !== "/" + l + "/" || h === "/" + l + "/" || h === "/" + l;
  let cols = html.slice(a, b).replace(/<a\b[^>]*?\bhref="([^"]*)"[^>]*>[\s\S]*?<\/a>/g, (all, h) => (keep(h) ? all : ""));
  cols = cols.replace(/<div class="site-foot-col">\s*<div class="site-foot-head">[^<]*<\/div>((?:(?!<\/div>)[\s\S])*)<\/div>/g, (all, inner) => (/<a\b/.test(inner) ? all : ""));
  return html.slice(0, a) + cols + html.slice(b);
}
function transform(content, outputPath) {
  const m = /^\/(\w\w)\//.exec(this.page && this.page.url || "");
  if (!m || !has(m[1]) || !(outputPath || "").endsWith(".html")) return content;
  const l = m[1];
  // Sign-up links carry the page's language (lang=xx) so the app opens in it; any existing query (?check=slug) is kept.
  // src and cta are added in the browser by js/signup-src.js, same as on English pages.
  const tag = (h) => /[?&]lang=/.test(h) ? h : h + (h.includes("?") ? "&" : "?") + "lang=" + l;
  return pruneFooter(content, l)
    .replace(/(<a\b[^>]*?\bhref=")(\/[^"]*)(")/g, (all, a, h, z) => a + lurl(h, l) + z)
    .replace(/(<a\b[^>]*?\bhref=")(https:\/\/app\.quickler\.co\/signup[^"#]*)(#[^"]*)?(")/g, (all, a, h, f, z) => a + tag(h) + (f || "") + z);
}
module.exports = { lurl, hreflangs, altsFor, transform, guideIdx };
