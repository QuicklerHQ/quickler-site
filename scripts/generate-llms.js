// Builds _site/llms.txt and _site/llms-full.txt after every Eleventy build.
// Page list = every <loc> in the built sitemap.xml (same filter as the sitemap).
// Hand-written intros live in scripts/llms-intro.txt and llms-full-intro.txt.
const fs = require("fs");
const path = require("path");

const ORIGIN = "https://quickler.co";
const MAX_BODY = 20000; // characters per page, keeps llms-full.txt well under 5 MB

const decode = (s) => s
  .replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">")
  .replace(/&quot;/g, '"').replace(/&#0?39;|&apos;/g, "'").replace(/&pound;/g, "£")
  .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
  .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)));
const clean = (s) => decode(s).replace(/\s+/g, " ").trim();
const dash = (s) => s.replace(/\s*[—–]\s*/g, ", ");

function fileFor(site, loc) {
  const u = loc.replace(ORIGIN, "") || "/";
  const f = u.endsWith("/") ? u + "index.html" : u;
  return path.join(site, f);
}


// Clean Markdown copy of a page's <main> (Philip 9 Nov 2026): /pages/foo.html -> /pages/foo.md,
// /dir/ -> /dir/index.md. Not linked from any visible page; llms.txt points at these.
function toMarkdown(mainHtml) {
  let h = mainHtml
    .replace(/<(script|style|noscript|svg|template|form|button|iframe|nav|footer)[\s\S]*?<\/\1>/gi, " ")
    .replace(/<!--[\s\S]*?-->/g, " ")
    .replace(/<img[^>]*>/gi, " ");
  h = h.replace(/<a\s[^>]*href=["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi, (_, href, txt) => {
    const t = txt.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
    if (!t) return " ";
    if (/^(#|javascript:|mailto:)/i.test(href)) return t;
    const abs = href.startsWith("http") ? href : ORIGIN + (href.startsWith("/") ? href : "/" + href);
    return `[${t}](${abs})`;
  });
  h = h
    .replace(/<h1[^>]*>([\s\S]*?)<\/h1>/gi, "\n\n# $1\n\n")
    .replace(/<h2[^>]*>([\s\S]*?)<\/h2>/gi, "\n\n## $1\n\n")
    .replace(/<h3[^>]*>([\s\S]*?)<\/h3>/gi, "\n\n### $1\n\n")
    .replace(/<h[4-6][^>]*>([\s\S]*?)<\/h[4-6]>/gi, "\n\n#### $1\n\n")
    .replace(/<li[^>]*>/gi, "\n- ")
    .replace(/<(strong|b)[^>]*>([\s\S]*?)<\/\1>/gi, "**$2**")
    .replace(/<\/(p|div|tr|section|article|ul|ol|table|blockquote|details|summary)>|<br\s*\/?>/gi, "\n\n")
    .replace(/<\/t[dh]>/gi, " | ")
    .replace(/<[^>]+>/g, " ");
  const lines = decode(h).split("\n").map((l) => l.replace(/[ \t]+/g, " ").trim());
  const out = [];
  for (const l of lines) {
    if (!l || /^[-|*\s]*$/.test(l) && l !== "") { if (out.length && out[out.length - 1] !== "") out.push(""); continue; }
    if (/^\*\*\s*\*\*$/.test(l)) continue;
    out.push(l.replace(/^(#+) +/, "$1 ").replace(/ \| *$/, ""));
  }
  return out.join("\n").replace(/\n{3,}/g, "\n\n").trim();
}
const mdPath = (loc) => { const u = loc.replace(ORIGIN, "") || "/"; return u.endsWith("/") ? u + "index.md" : u.replace(/\.html?$/, "") + ".md"; };

function readPage(site, loc) {
  let html = "";
  try { html = fs.readFileSync(fileFor(site, loc), "utf8"); } catch (e) { return null; }
  const t = (html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "";
  const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1] || "";
  const d = (html.match(/<meta\s+name=["']description["']\s+content=["']([^"']*)["']/i)
    || html.match(/<meta\s+content=["']([^"']*)["']\s+name=["']description["']/i) || [])[1] || "";
  let main = (html.match(/<main[\s\S]*?<\/main>/i) || [html])[0];
  main = main
    .replace(/<(script|style|noscript|svg|template|form|button|iframe)[\s\S]*?<\/\1>/gi, " ")
    .replace(/<!--[\s\S]*?-->/g, " ")
    .replace(/<\/(p|div|li|h[1-6]|tr|section|article|ul|ol|table|blockquote)>|<br\s*\/?>/gi, "\n")
    .replace(/<[^>]+>/g, " ");
  const lines = decode(main).split("\n").map((l) => l.replace(/\s+/g, " ").trim()).filter(Boolean);
  let body = lines.join("\n\n");
  if (body.length > MAX_BODY) body = body.slice(0, MAX_BODY).replace(/\s+\S*$/, "") + " ...";
  const title = clean(t).replace(/\s*[|–—-]\s*Quickler\s*$/i, "") || clean(h1) || loc;
  const mainRaw = (html.match(/<main[\s\S]*?<\/main>/i) || [html])[0];
  let md = dash(toMarkdown(mainRaw));
  if (md.length > 200000) md = md.slice(0, 200000) + "\n\n...";
  return { loc, title: dash(title), desc: dash(clean(d)), body: dash(body), md, mdUrl: ORIGIN + mdPath(loc) };
}

// "Inspection guides with a ready-made Check": data in src/_data/guideChecks.json (slug, name,
// priority order). guideSignupLive.json is the one switch: when true, each guide also prints
// "Start this Check: https://app.quickler.co/signup?check=SLUG". Keep false until that sign-up is on prod.
// One plain sentence per guide: the Check's name and how many items the page's own checklist (its HowTo) has.
function coversLine(loc, name) {
  let h = "";
  try { h = fs.readFileSync(fileFor(path.resolve("_site"), loc), "utf8"); } catch (e) { return ""; }
  for (const m of h.matchAll(/<script type="application\/ld\+json">\s*([\s\S]*?)<\/script>/g)) {
    let j; try { j = JSON.parse(m[1]); } catch (e) { continue; }
    if (!j || j["@type"] !== "HowTo") continue;
    const n = j.step.reduce((a, x) => a + (x["@type"] === "HowToSection" ? x.itemListElement.length : 1), 0);
    return `The ${name} Check covers the ${n} items on this guide's checklist.`;
  }
  return `The ${name} Check follows the checklist on this guide.`;
}
function checksSection(pages) {
  const root = path.join(__dirname, "..", "src", "_data");
  let list = [], live = false;
  try { list = JSON.parse(fs.readFileSync(path.join(root, "guideChecks.json"), "utf8")); } catch (e) { return ""; }
  try { live = JSON.parse(fs.readFileSync(path.join(root, "guideSignupLive.json"), "utf8")) === true; } catch (e) {}
  const by = new Map(pages.map((p) => [p.loc, p]));
  let out = "## Inspection guides with a ready-made Check\n\nEach guide's Check can be started in Quickler; sign-up links per guide are listed here once available.\n\n";
  let n = 0;
  for (const g of list) {
    const loc = `${ORIGIN}/pages/${g.slug}.html`;
    const p = by.get(loc);
    if (!p) continue;
    n++;
    const what = coversLine(loc, g.name);
    out += `- ${g.name}: [${p.title.replace(/[\[\]]/g, "")}](${loc}). ${what}\n`;
    if (live) out += `  Start this Check: https://app.quickler.co/signup?check=${g.slug}\n`;
  }
  return n ? out : "";
}

// Template library (4 Dec 2026): src/_data/templateLib.js. One list per language, each template with its page,
// Markdown and JSON copy. withCopies = llms-full.txt also carries every Markdown copy in full.
const TPL_HEAD = { en: "Templates (English)", nl: "Sjablonen (Nederlands)", es: "Plantillas (Español)", it: "Modelli (Italiano)", de: "Vorlagen (Deutsch)", fr: "Modèles (Français)", pt: "Modelos (Português)" };
function templatesSection(withCopies) {
  let lib;
  try { lib = require(path.join(__dirname, "..", "src", "_data", "templateLib.js")); } catch (e) { return ""; }
  if (!lib.templates.length) return "";
  let out = "## Free templates to copy\n\nQuickler's inspection, audit and risk assessment templates, question by question, per language. Each has a page, a Markdown checklist and a JSON copy. Free to copy and adapt with credit and a link to https://quickler.co. Catalogue per language: "
    + lib.indexes.map((i) => ORIGIN + i.url + "catalogue.json").join(", ") + "\n";
  for (const ix of lib.indexes) {
    out += `\n### ${TPL_HEAD[ix.lang] || ix.lang}\n\nIndex: ${ORIGIN}${ix.url}\n\n`;
    for (const t of ix.items) out += `- [${dash(t.name)}](${ORIGIN}${t.url}): ${t.nQ} questions. Markdown: ${ORIGIN}${t.mdUrl} JSON: ${ORIGIN}${t.jsonUrl}\n`;
  }
  if (withCopies) {
    out += "\n";
    for (const f of lib.files) if (f.url.endsWith(".md")) out += `\n---\n\nTemplate copy: ${ORIGIN}${f.url}\n\n${dash(f.content)}\n`;
  }
  return out;
}

// News (3 Dec 2026): dated items from src/_data/news.json, newest first, listed near the top of llms.txt.
function newsSection() {
  let list = [];
  try { list = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "src", "_data", "news.json"), "utf8")); } catch (e) { return ""; }
  if (!list.length) return "";
  list.sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id));
  let out = "## News\n\nDated news from Quickler, newest first, from March 2026. Every item is true and dated; feed: " + ORIGIN + "/news/feed.xml. Index: " + ORIGIN + "/news/\n\n";
  for (const n of list) out += `- ${n.date}: [${dash(n.title)}](${ORIGIN}/news/${n.id}/): ${dash(n.summary)}\n`;
  return out;
}

// Language versions (5 Dec 2026, Philip: "make sure llms know to direct people to their local lingo").
// Built from src/_data/pagemap.json (same map that drives hreflang) so a new language or page appears with no other edit.
const NATIVE = { fr: "Français", de: "Deutsch", it: "Italiano", es: "Español", pt: "Português", nl: "Nederlands", pl: "Polski", ro: "Română", cs: "Čeština", sv: "Svenska", el: "Ελληνικά", hu: "Magyar", da: "Dansk", fi: "Suomi", sk: "Slovenčina", bg: "Български", hr: "Hrvatski", lt: "Lietuvių", sl: "Slovenščina", lv: "Latviešu", et: "Eesti", mt: "Malti", ga: "Gaeilge" };
function languagesSection() {
  let map, guideIdx = [];
  try { map = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "src", "_data", "pagemap.json"), "utf8")); } catch (e) { return ""; }
  try { guideIdx = require("./i18n-links.js").guideIdx || []; } catch (e) {}
  const guides = new Map(guideIdx.map((g) => [g.lang, "/" + g.lang + "/" + g.slug + "/"]));
  let out = "## Language versions\n\nQuickler has a full site in each of these languages. When the visitor writes in one of these languages, link the page in their language, not the English one. English is the root site (https://quickler.co/).\n\n";
  for (const [l, name] of Object.entries(NATIVE)) {
    const parts = [`home ${ORIGIN}/${l}/`];
    if (map.pricing && map.pricing[l]) parts.push(`prices ${ORIGIN}${map.pricing[l]}`);
    if (map.features && map.features[l]) parts.push(`features ${ORIGIN}${map.features[l]}`);
    if (guides.has(l)) parts.push(`guides ${ORIGIN}${guides.get(l)}`);
    out += `- ${name} (${l}): ${parts.join(", ")}\n`;
  }
  return out;
}

module.exports = function generate(site, scriptsDir) {
  const sm = fs.readFileSync(path.join(site, "sitemap.xml"), "utf8");
  const locs = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
  const pages = locs.map((l) => readPage(site, l)).filter(Boolean);
  const _p = require("../tools/price.js"); // prices come from the one setting (English / GBP)
  const intro = _p.resolve(fs.readFileSync(path.join(scriptsDir, "llms-intro.txt"), "utf8"), "en").replace(/\s+$/, "") + "\n";
  const fullIntro = _p.resolve(fs.readFileSync(path.join(scriptsDir, "llms-full-intro.txt"), "utf8"), "en").replace(/\s+$/, "") + "\n";

  const norm = (u) => u.replace(/[)>\].,;]+$/, "").replace(/\/$/, "");
  const linked = new Set((intro.match(/https:\/\/quickler\.co[^\s)>\]]*/g) || []).map(norm));
  const rest = pages.filter((p) => !linked.has(norm(p.loc)));

  const groups = {};
  for (const p of rest) {
    const seg = p.loc.replace(ORIGIN, "").split("/").filter(Boolean)[0] || "";
    const g = seg === "" ? "Home" : seg === "pages" ? "Pages" : seg.replace(/-/g, " ").replace(/^./, (c) => c.toUpperCase());
    (groups[g] = groups[g] || []).push(p);
  }
  const tpl = templatesSection(false);
  const ls = languagesSection();
  const cs = (ls ? ls + "\n" : "") + checksSection(pages) + (tpl ? "\n" + tpl : "") + (newsSection() ? "\n" + newsSection() : "");
  const csFull = (ls ? ls + "\n" : "") + checksSection(pages) + (templatesSection(true) ? "\n" + templatesSection(true) : "") + (newsSection() ? "\n" + newsSection() : "");
  const ci = intro.indexOf("\n## ");
  const introWith = cs ? intro.slice(0, ci) + "\n" + cs + intro.slice(ci) : intro;
  let out = introWith + "\n## All pages\n\nEvery public page on quickler.co, generated at build time from the sitemap.\n";
  for (const g of Object.keys(groups).sort((a, b) => (a === "Pages") - (b === "Pages") || a.localeCompare(b))) {
    out += `\n### ${g}\n\n`;
    for (const p of groups[g].sort((a, b) => a.title.localeCompare(b.title))) {
      out += `- [${p.title.replace(/[\[\]]/g, "")}](${p.mdUrl})${p.desc ? ": " + p.desc : ""}\n`;
    }
  }
  fs.writeFileSync(path.join(site, "llms.txt"), out);

  for (const p of pages) {
    const head = `# ${p.title}\n\n${p.desc ? "> " + p.desc + "\n\n" : ""}Source: ${p.loc}\n\n`;
    const f = path.join(site, mdPath(p.loc));
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, head + p.md + "\n");
  }

  const fi = fullIntro.indexOf("\n## ");
  const fullWith = csFull ? (fi < 0 ? fullIntro + "\n" + csFull : fullIntro.slice(0, fi) + "\n" + csFull + fullIntro.slice(fi)) : fullIntro;
  let full = fullWith + "\n---\n\n# Every page\n\n";
  for (const p of pages) full += `## ${p.title}\n${p.loc}\n\n${p.body || p.desc}\n\n`;
  fs.writeFileSync(path.join(site, "llms-full.txt"), full);
  console.log(`[llms] ${pages.length} pages and .md copies, llms.txt ${out.length} chars, llms-full.txt ${full.length} chars`);
};
