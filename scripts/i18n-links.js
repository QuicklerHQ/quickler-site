/* Language sites are self-contained (Philip 4 Dec 2026 22:48). Every internal page link on a page in /<lang>/ goes to the
 * page's version in that language (src/_data/pagemap.json), or else to that language's home, never to English.
 * The language picker in the footer is the only way out. */
const map = require("../src/_data/pagemap.json");
const chrome = require("../src/_data/chrome.json");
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
function transform(content, outputPath) {
  const m = /^\/(\w\w)\//.exec(this.page && this.page.url || "");
  if (!m || !has(m[1]) || !(outputPath || "").endsWith(".html")) return content;
  const l = m[1];
  return content.replace(/(<a\b[^>]*?\bhref=")(\/[^"]*)(")/g, (all, a, h, z) => a + lurl(h, l) + z);
}
module.exports = { lurl, hreflangs, transform };
