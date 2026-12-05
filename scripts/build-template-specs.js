// Builds src/_data/templateSpecs/*.json, the public template library's clean specs.
// Run by hand after a guide or a Check spec changes: node scripts/build-template-specs.js
//  1. Check specs from /home/claude/areas/website/country-notes/checks/*.json (questions as the Check asks them).
//  2. Guides listed in src/_data/guideChecks.json without a spec: the guide's own checklist panels
//     (the same ones the guide's HowTo schema reads) become the questions; type yes_no, help = the guide's line.
//  3. EXTRA: guides in es and it whose own "what the document contains" list becomes the template (type text).
const fs = require("fs");
const path = require("path");
const root = path.join(__dirname, "..");
const out = path.join(root, "src", "_data", "templateSpecs");
const SPECS = process.env.SPECS_DIR || "/home/claude/areas/website/country-notes/checks";
fs.mkdirSync(out, { recursive: true });

const plain = (s) => String(s || "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#0?39;|&rsquo;/g, "'").replace(/\s+/g, " ").trim();
const dash = (s) => String(s).replace(/\s*[—–]\s*/g, ", ");
const frontMatter = (f) => JSON.parse(fs.readFileSync(f, "utf8").match(/^---json\n([\s\S]*?)\n---\n/)[1]);

function stepsOf(html) {
  const steps = [];
  const cells = (row) => [...row.matchAll(/<t[dh][^>]*>([\s\S]*?)<\/t[dh]>/gi)].map((m) => plain(m[1])).filter(Boolean);
  const tb = (html.match(/<tbody[\s\S]*?<\/tbody>/i) || [""])[0];
  if (tb) {
    for (const r of tb.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/gi)) {
      const c = cells(r[1]);
      if (c.length) steps.push({ name: c[0], text: c.length > 1 ? c.slice(1).join(" ") : "" });
    }
    return steps;
  }
  for (const m of html.matchAll(/<li[^>]*>([\s\S]*?)<\/li>/gi)) { const t = plain(m[1]); if (t) steps.push({ name: t, text: "" }); }
  if (steps.length) return steps;
  for (const m of html.matchAll(/<p[^>]*>\s*<strong>([\s\S]*?)<\/strong>([\s\S]*?)<\/p>/gi)) {
    const n = plain(m[1]).replace(/[.:]+$/, ""), t = plain(m[2]);
    if (n && t) steps.push({ name: n, text: t });
  }
  return steps;
}

const LICENCE = "Free to copy and adapt with credit and a link to https://quickler.co";
const fixes = require("./template-spec-fixes.js");
const write = (spec) => fs.writeFileSync(path.join(out, spec.slug + ".json"), JSON.stringify(fixes(spec), null, 1) + "\n");
const urlsIn = (s) => (String(s).match(/https?:\/\/[^\s;,)]+/g) || []).map((u) => u.replace(/[.]+$/, ""));

// 1. Check specs
const done = new Set();
for (const f of fs.readdirSync(SPECS).filter((n) => n.endsWith(".json"))) {
  const d = JSON.parse(fs.readFileSync(path.join(SPECS, f), "utf8"));
  const law = typeof d.law === "string"
    ? { name: dash(d.law.replace(/https?:\/\/\S+/g, "").replace(/\s*;\s*/g, "; ").replace(/\s+/g, " ").replace(/[ ;]+$/, "").trim()), sources: urlsIn(d.law) }
    : { name: dash(d.law.name), sources: d.law.sources || [] };
  write({
    slug: d.slug, name: d.name, language: d.language, country: d.country, kind: "check", law, license: LICENCE,
    sections: d.sections.map((s) => ({ title: dash(s.title), questions: s.questions.map((q) => ({
      label: dash(q.text), type: q.type, options: q.options || [], help: "", source: "" })) })),
  });
  done.add(d.slug);
}

// 2. and 3. only with DERIVE=1. Not used for the public library: lines lifted from guide prose are statements
// and topic headings, not questions an inspector would ask (Philip 4 Dec 2026 23:10, quality first).
if (process.env.DERIVE !== "1") { console.log("written", fs.readdirSync(out).length, "(Check specs only)"); process.exit(0); }
// 2. Guides' own checklists
const gcs = JSON.parse(fs.readFileSync(path.join(root, "src/_data/guideChecks.json"), "utf8"));
const skipped = [];
for (const g of gcs) {
  if (done.has(g.slug)) continue;
  const fm = frontMatter(path.join(root, "src/pages", g.slug + ".njk"));
  const secs = [];
  for (const h of g.sections) {
    const p = (fm.articlePanels || []).find((x) => x && x.html && plain(x.heading || "") === plain(h));
    if (!p) continue;
    const st = stepsOf(p.html);
    if (st.length) secs.push({ title: dash(plain(h)), questions: st.map((s) => ({ label: dash(s.name), type: "yes_no", options: [], help: dash(s.text), source: "" })) });
  }
  const n = secs.reduce((a, s) => a + s.questions.length, 0);
  if (n < 4) { skipped.push(g.slug + " (" + n + ")"); continue; }
  write({ slug: g.slug, name: g.name, language: "en", country: "GB", kind: "guide-checklist", law: { name: "", sources: [] }, license: LICENCE, sections: secs });
}

// 3. es and it guides
const EXTRA = [
  { slug: "evaluacion-de-riesgos-laborales-prl", file: "src/es/evaluacion-de-riesgos-laborales-prl.njk", language: "es", country: "ES", name: "Evaluación de riesgos laborales (PRL)", heads: ["Qué contiene la evaluación, paso a paso", "Qué debe constar por escrito, sección a sección"] },
  { slug: "dvr-documento-valutazione-rischi", file: "src/it/dvr-documento-valutazione-rischi.njk", language: "it", country: "IT", name: "DVR, documento di valutazione dei rischi", heads: ["Cosa contiene il DVR, sezione per sezione"] },
];
for (const e of EXTRA) {
  const fm = frontMatter(path.join(root, e.file));
  const secs = [];
  for (const h of e.heads) {
    const p = fm.articlePanels.find((x) => x && x.html && plain(x.heading || "") === h);
    const st = p ? stepsOf(p.html) : [];
    if (st.length) secs.push({ title: h, questions: st.map((s) => ({ label: s.name, type: "text", options: [], help: s.text, source: "" })) });
  }
  if (secs.length) write({ slug: e.slug, name: e.name, language: e.language, country: e.country, kind: "guide-checklist", law: { name: "", sources: [] }, license: LICENCE, sections: secs });
  else skipped.push(e.slug);
}
console.log("written", fs.readdirSync(out).length, "skipped", skipped.join(", "));
