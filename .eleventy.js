/* Eleventy config - Quickler module-based site build.
 *
 * Output goes to _site/. During the staged migration, _site/ is NOT yet
 * what GitHub Pages serves - the live site is still the hand-written HTML
 * at the repo root. We build into _site/ and SEO-diff it against the
 * current live pages until a stage is proven, then cut over.
 *
 * Permalinks are pinned per template so generated files land at the exact
 * same paths as the current site (no URL changes, no redirects).
 */
module.exports = function (eleventyConfig) {
  // The videos that have their own feature page (/features/<slug>/), and the
  // rest, which keep a plain watch page at /videos/<slug>/ (11 Nov 2026).
  const _videos = () => JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/videos.json", "utf8"));
  eleventyConfig.addGlobalData("featureVideos", () => _videos().filter((v) => v.feature && v.page));
  // Videos that have a caption file in src/captions/<slug>.vtt get the CC control (23 Nov 2026).
  eleventyConfig.addGlobalData("captioned", () => require("fs").readdirSync(__dirname + "/src/captions").filter((n) => n.endsWith(".vtt")).map((n) => n.slice(0, -4)));
  // Translated captions live in src/captions/<lang>/<slug>.vtt (5 Dec 2026). captionLangs maps a slug to the
  // languages that really have a file, so a page only makes its own language the default when the file exists.
  eleventyConfig.addGlobalData("captionLangs", () => {
    const fs = require("fs"), dir = __dirname + "/src/captions", out = {};
    fs.readdirSync(dir, { withFileTypes: true }).filter((d) => d.isDirectory()).forEach((d) => {
      fs.readdirSync(dir + "/" + d.name).filter((n) => n.endsWith(".vtt")).forEach((n) => { (out[n.slice(0, -4)] = out[n.slice(0, -4)] || []).push(d.name); });
    });
    return out;
  });
  eleventyConfig.addGlobalData("captionLangNames", () => ({ bg: "Български", cs: "Čeština", da: "Dansk", de: "Deutsch", el: "Ελληνικά", es: "Español", et: "Eesti", fi: "Suomi", fr: "Français", ga: "Gaeilge", hr: "Hrvatski", hu: "Magyar", it: "Italiano", lt: "Lietuvių", lv: "Latviešu", mt: "Malti", nl: "Nederlands", pl: "Polski", pt: "Português", ro: "Română", sk: "Slovenčina", sl: "Slovenščina", sv: "Svenska" }));
  // Every distinct video gets its own watch page at /videos/<slug>/ (9 Dec 2026, Search Console "Video isn't on a watch page").
  eleventyConfig.addGlobalData("watchVideos", () => _videos());
  // The Videos page lists the watch page of every video that also has a feature
  // page (its card goes there), under the video's "group" (23 Dec 2026, aye W-T-22).
  eleventyConfig.addGlobalData("videoGroups", () => {
    const groups = new Map();
    for (const v of _videos().filter((v) => v.page)) {
      const name = v.group || "More videos";
      if (!groups.has(name)) groups.set(name, []);
      // The row drops the "Quickler: " every title starts with (it repeated 41 times down the page).
      const t = v.title.replace(/^Quickler: /, "");
      groups.get(name).push({ slug: v.slug, poster: v.poster, label: t[0].toUpperCase() + t.slice(1) });
    }
    return [...groups].map(([name, items]) => ({ name, items }))
      .sort((a, b) => (a.name === "More videos") - (b.name === "More videos"));
  });
  // First n sentences of a text, for a 2 to 3 sentence watch page description.
  // A text as its list of sentences (the home page call to action blocks reuse a language's own end-card sentences).
  eleventyConfig.addFilter("sentenceList", (t) => (String(t).match(/[^.!?]+[.!?]+(\s|$)/g) || [String(t)]).map((x) => x.trim()));
  eleventyConfig.addFilter("sentences", (t, n) => (String(t).match(/[^.!?]+[.!?]+(\s|$)/g) || [String(t)]).slice(0, n).join("").trim());
  // Complete index of every content page (reel pages under /pages/), so the
  // guides/all-articles page can list ALL articles and none get orphaned.
  // Excludes utility pages (demo, redirects) and the index pages themselves.
  // The guides alone (pages drawn as a Record, with articlePanels), for the
  // guides.quickler.co home (Philip 5 Nov 2026 13:40).
  eleventyConfig.addCollection("guidesOnly", (api) => {
    return api.getAll()
      .filter((p) => (p.url || "").startsWith("/pages/") && p.data.articlePanels && p.data.articlePanels.length && !p.data.indexHidden)
      .map((p) => {
        const t = ((p.data.seo && p.data.seo.title) || (p.data.hero && p.data.hero.heading) || p.fileSlug).split(" | ")[0].replace(/<[^>]+>/g, "");
        return { url: p.url, title: t, blurb: (p.data.seo && p.data.seo.description) || "" };
      })
      .sort((a, b) => a.title.localeCompare(b.title));
  });

  eleventyConfig.addCollection("allArticles", (api) => {
    const skip = /\/(demo|guides|all|sitemap|404|legal|dpa)\.html$/;
    return api.getAll()
      .filter((p) => {
        const url = p.url || "";
        return url.startsWith("/pages/") && url.endsWith(".html") && !skip.test(url) && !p.data.indexHidden;
      })
      .map((p) => ({
        url: p.url,
        title: (p.data.seo && p.data.seo.title) || (p.data.hero && p.data.hero.heading) || p.fileSlug,
      }))
      .sort((a, b) => a.title.localeCompare(b.title));
  });

  // Every indexable page, for the auto-generated sitemap. Excludes noindexed
  // pages (robots contains "noindex"), utility/redirect pages, and the legal
  // pages we do not want crawled as priorities. Keeps the sitemap from ever
  // going stale: it is rebuilt from the live page set on every deploy.
  eleventyConfig.addCollection("sitemapPages", (api) => {
    const skipUrl = /\/(404|sitemap)\.html$/;
    // Utility / thin / internal pages that should not be in the sitemap even
    // though they are not formally noindexed.
    const skipSlug = new Set([
      "demo", "custom", "process", "process-detail", "products", "about-detail",
      "about-old",
    ]);
    return api.getAll()
      .filter((p) => {
        const url = p.url || "";
        // Folder pages (/, /features/x/, /new/ ...) count too (9 Nov 2026: home was missing).
        if (!url.endsWith(".html") && !url.endsWith("/")) return false;
        if (skipUrl.test(url)) return false;
        const robots = (p.data.seo && p.data.seo.robots) || p.data.robots || "";
        if (/noindex/i.test(robots)) return false;
        if (skipSlug.has(p.fileSlug)) return false;
        // Pagination-generated pages (country-hub, continent) are emitted
        // explicitly in the sitemap template from their data, because getAll()
        // collapses each paginated template to a single entry. Skip them here.
        if (/\/pages\/(country-hub|continent)-/.test(url)) return false;
        // News item pages are emitted from src/_data/news.json in sitemap.njk (pagination collapses them here).
        if (/^\/news\/\d{4}-/.test(url)) return false;
        // Health and safety news, every language: emitted from the data in sitemap.njk with alternates.
        if (/^(\/[a-z]{2})?\/news\/health-and-safety\//.test(url)) return false;
        return true;
      })
      .map((p) => {
        const url = p.url === "/" ? "https://quickler.co/" : "https://quickler.co" + p.url;
        // Home + core menu pages rank highest; guides next; everything else default.
        const slug = p.fileSlug;
        let priority = "0.6";
        if (p.url === "/") priority = "1.0";
        else if (["services", "pricing", "about", "guides", "help"].includes(slug)) priority = "0.9";
        else if (/-uk$|^eicr|^cp12|^van|^dvsa|^fire|^near-miss|^risk|^coshh|^lone|^site-safety|^construction|^plumbing|^hvac|^facilities|^property|^inspection|^field-/.test(slug)) priority = "0.8";
        // Guide pages carry their git last-modified date (src/pages/pages.11tydata.json),
        // so IndexNow sees a lastmod change when a page is edited (18 Nov 2026).
        const lastmod = _gitDate(p.inputPath, false);
        return { loc: url, priority, lastmod, indexHidden: !!p.data.indexHidden, lang: /^\/[a-z]{2}\//.test(p.url) };
      })
      .sort((a, b) => a.loc.localeCompare(b.loc));
  });

  // News (3 Dec 2026): newest first, with a url and month groups for the index; JSON-LD and RSS helpers.
  const _NEWS_MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];
  const _newsAll = () => JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/news.json", "utf8"))
    .map((n) => { const [y, m, d] = n.date.split("-").map(Number); return Object.assign({}, n, { url: "/news/" + n.id + "/", dateText: d + " " + _NEWS_MONTHS[m - 1] + " " + y, monthLabel: _NEWS_MONTHS[m - 1] + " " + y }); })
    .sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id));
  eleventyConfig.addGlobalData("newsAll", _newsAll);
  // Health and safety news (9 Dec 2026): sourced UK items, newest first, own data file.
  eleventyConfig.addGlobalData("hsNewsAll", () => JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/hsnews.json", "utf8"))
    .map((n) => { const [y, m, d] = n.date.split("-").map(Number); return Object.assign({}, n, { url: "/news/health-and-safety/" + n.id + "/", dateText: d + " " + _NEWS_MONTHS[m - 1] + " " + y }); })
    .sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id)));
  // Per-language versions of the same stories (9 Dec 2026): an entry in hsnews.json may carry versions {de:{title,summary,body}, ...};
  // each becomes /<lang>/news/health-and-safety/<id>/ with hreflang to the other versions (scripts/i18n-links.js).
  const _hsl = () => require("./src/_data/hsnewslang.json");
  eleventyConfig.addGlobalData("hsNewsLangAll", () => {
    const L = _hsl(), out = [];
    for (const n of JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/hsnews.json", "utf8"))) {
      for (const [lang, v] of Object.entries(n.versions || {})) {
        const [y, m, d] = n.date.split("-").map(Number);
        out.push({ id: n.id, date: n.date, modified: n.modified, kind: L[lang].kind, lang, title: v.title, summary: v.summary, body: v.body,
          dateText: L[lang].dateFmt.replace("{d}", d).replace("{m}", L[lang].months[m - 1]).replace("{y}", y),
          url: "/" + lang + "/news/health-and-safety/" + n.id + "/", crumb: L[lang].crumb, crumbUrl: "/" + lang + "/news/health-and-safety/" });
      }
    }
    return out.sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id));
  });
  eleventyConfig.addGlobalData("hsNewsLangIdx", () => {
    const L = _hsl();
    const items = JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/hsnews.json", "utf8"));
    return Object.keys(L).filter((lang) => items.some((n) => n.versions && n.versions[lang])).map((lang) => Object.assign({ lang }, L[lang]));
  });
  eleventyConfig.addGlobalData("newsMonths", () => {
    const groups = [];
    for (const n of _newsAll()) { let g = groups[groups.length - 1]; if (!g || g.label !== n.monthLabel) { g = { label: n.monthLabel, items: [] }; groups.push(g); } g.items.push(n); }
    return groups;
  });
  eleventyConfig.addFilter("newsJsonLd", (n) => {
    const org = { "@type": "Organization", name: "Quickler", url: "https://quickler.co/" };
    const url = "https://quickler.co" + n.url;
    const text = n.body.join(" ").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&");
    return JSON.stringify({ "@context": "https://schema.org", "@graph": [
      { "@type": "NewsArticle", headline: n.title, description: n.summary, datePublished: n.date, dateModified: n.modified || n.date,
        author: org, publisher: Object.assign({}, org, { logo: { "@type": "ImageObject", url: "https://quickler.co/assets/icons/apple-touch-icon.png" } }),
        mainEntityOfPage: { "@type": "WebPage", "@id": url }, image: "https://quickler.co/assets/og/default-v2.png", inLanguage: n.lang || "en-GB", articleSection: n.kind, wordCount: text.split(/\s+/).length },
      { "@type": "BreadcrumbList", itemListElement: [
        { "@type": "ListItem", position: 1, name: "Quickler", item: "https://quickler.co/" },
        { "@type": "ListItem", position: 2, name: n.crumb || "News", item: n.crumbUrl ? "https://quickler.co" + n.crumbUrl : "https://quickler.co/news/" },
        { "@type": "ListItem", position: 3, name: n.title, item: url } ] } ] }, null, 1).replace(/<\//g, "<\\/");
  });
  // Shared header/footer words by page language (4 Dec 2026). English and unknown languages return the string as written.
  const chromeWords = require("./src/_data/chrome.json");
  const chromeLang = (l) => String(l || "en").slice(0, 2).toLowerCase();
  eleventyConfig.addFilter("tr", (s, lang) => ((chromeWords[chromeLang(lang)] || {})[s]) || s);
  // The <li> items of a takeaways list, as To do list lines (4 Dec 2026).
  eleventyConfig.addFilter("liItems", (html) => { const out = []; String(html || "").replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, (m, h) => { out.push({ html: h.trim() }); return m; }); return out; });
  eleventyConfig.addFilter("homeOf", (lang) => (chromeWords[chromeLang(lang)] ? "/" + chromeLang(lang) + "/" : "/"));
  eleventyConfig.addFilter("rfc822", (iso) => new Date(iso + "T09:00:00Z").toUTCString());
  eleventyConfig.addFilter("xmlEsc", (s) => String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"));

  // ISO date (YYYY-MM-DD) for sitemap <lastmod>.
  eleventyConfig.addFilter("ukTime", (secs) => new Date(secs * 1000).toLocaleString("en-GB", { timeZone: "Europe/London", day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit" }).replace(" at ", ", "));
  eleventyConfig.addFilter("isoDate", (d) => {
    const dt = d instanceof Date ? d : new Date();
    return dt.toISOString().slice(0, 10);
  });

  // ---- Pricing render helpers (single source of truth: src/_data/pricing.js) ----
  // {% pricingCards %} renders the plan/bundle grid straight from pricing.plans,
  // so a pricing change in the data file restyles every page that uses it. No
  // hardcoded prices in markup.
  const _pricing = require("./src/_data/pricing.js");
  eleventyConfig.addShortcode("pricingCards", () => {
    const cards = _pricing.plans
      .map(
        (p) =>
          `<div class="price-card"><div class="price-name">${p.name}</div>` +
          `<div class="price-figure"><span>${_pricing.currency}</span>${p.price}<span>${p.priceSuffix || "/mo"}</span></div>` +
          `<div class="price-unit">${p.quantity ? p.quantity + " " : ""}${p.quantityLabel.replace(/^[0-9]+\s*/, "")}</div>` +
          (p.note ? `<div class="price-note">${p.note}</div>` : "") +
          `</div>`
      )
      .join("");
    const n = _pricing.plans.length;
    // Cap the grid width for a small plan set so two cards centre instead of
    // stretching across the full page. --n drives the column count from data.
    const style = n <= 2 ? ` style="--n:${n};max-width:620px"` : ` style="--n:${n}"`;
    return `<div id="plans" class="story-prices"${style}>${cards}</div>`;
  });

  // {% pricingTags %} renders the "every plan includes" items as tag chips.
  eleventyConfig.addShortcode("pricingTags", () => {
    return _pricing.included
      .map((i) => `<span class="story-tag">${i}</span>`)
      .join("");
  });

  // ---- Local prices from the ONE setting (tools/price.js, src/_data/pricing.js) ----
  // Templates and data carry [[price:month]], [[price:year]], [[price:month/10]]
  // and so on; the transform below fills them for the language of each output
  // (English in pounds, every other site in its local currency from the committed
  // ECB rates). Also usable by hand: {{ "month" | price(_lg) }} or
  // {% price "year", _lg %}. Never touches the network.
  const _price = require("./tools/price.js");
  eleventyConfig.addFilter("price", (expr, lg) => _price.price(expr, lg || "en"));
  eleventyConfig.addShortcode("price", (expr, lg) => _price.price(expr, lg || "en"));
  // Heading ids (slugify) keep the digits they always had, so anchors and links do not move:
  // the price tokens are read as pounds before slugging.
  const _slugBase = eleventyConfig.getFilter("slugify");
  // Headings reworded on 24 Dec 2026 keep their old ids: new words -> old words.
  const _kept = require("./tools/anchors-kept.json");
  eleventyConfig.addFilter("slugify", (s, ...r) => {
    const t = String(s == null ? "" : s);
    return _slugBase(_price.resolve(_kept[t.trim()] || t, "en"), ...r);
  });
  eleventyConfig.addTransform("prices", function (content) {
    return _price.resolve(content, _price.langFromUrl((this.page && this.page.url) || ""));
  });

  // {{ someString | priceTokens }} resolves [[price:KEY]] placeholders against
  // the pricing data file. This is the ONLY way to keep pricing single-sourced
  // inside JSON front-matter (seoBody, block text, articlePanels HTML), because
  // Nunjucks does NOT re-evaluate {{ pricing.* }} written inside a front-matter
  // string - by the time the layout renders it, it is a literal. So guide prose
  // carries stable [[price:...]] tokens; this filter fills them at build time.
  // Add a new token by adding a key here that maps to a pricing.js value.
  const _PRICE_TOKENS = {
    bundles: _pricing.bundleList,        // "[[price:month]] a month for each phone number on the account, after a 14-day free trial..."
    sentence: _pricing.sentence,         // full dense pricing sentence
    short: _pricing.shortSentence,       // tight one-liner
    trial: _pricing.trialLine,           // "" (no trial; free tier replaces it)
    free: _pricing.freeTier.line,        // "14-day free trial. Everything is unlocked. No card needed to start."
    freeShort: _pricing.freeTier.shortLine, // "14-day free trial. No card needed to start."
    fairUse: _pricing.fairUse,           // fair-use clause backing every "unlimited" promise
    minimum: _pricing.minimumLine,       // "There is a [[price:month]] minimum each month..."
    minimumShort: _pricing.minimumShort, // "[[price:month]] a month minimum, then [[price:month]] per phone number above that."
    perReport: _pricing.perReportLine,   // "[[price:month]] per phone number per month"
    overflow: _pricing.overflowLine,     // "Big team? Talk to us."
  };
  eleventyConfig.addFilter("priceTokens", (str) =>
    String(str || "").replace(/\[\[price:([a-zA-Z]+)\]\]/g, (m, key) =>
      key in _PRICE_TOKENS ? _PRICE_TOKENS[key] : m
    )
  );

  // [[stat:records]] and [[stat:messages]] in page words come from src/_data/stats.json,
  // refreshed nightly by areas/website/tools/site-stats.py (Philip 27 Nov 2026).
  eleventyConfig.addFilter("statTokens", (str) => {
    let st = {};
    try { st = JSON.parse(require("fs").readFileSync(__dirname + "/src/_data/stats.json", "utf8")); } catch (e) {}
    const vals = { records: st.records, messages: st.messagesRounded };
    return String(str || "").replace(/\[\[stat:([a-z]+)\]\]/g, (m, k) =>
      vals[k] != null ? Number(vals[k]).toLocaleString("en-GB") : m);
  });

  // ---- Structured data (JSON-LD) generated from content already on the page ----
  // Strip tags + decode the handful of entities our content uses, to plain text.
  const _plain = (html) =>
    String(html || "")
      .replace(/<[^>]+>/g, " ")
      .replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">")
      .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&nbsp;/g, " ")
      .replace(/\s+/g, " ")
      .trim();

  // Build a schema.org FAQPage object from any articlePanels whose kind is
  // "faq". The FAQ HTML is authored as repeated <h3>question</h3><p>answer</p>
  // pairs, so we parse those into mainEntity Q/A nodes. Returns "" when there is
  // no FAQ panel, so the template emits nothing. Gives Google FAQ rich results
  // and feeds AI search engines clean Q/A pairs.
  // A guide's words cut into the question rows a Record shows: every <h3>
  // becomes a question, the words under it its answer; words before the
  // first <h3> are one row with no question (Philip 5 Nov 2026: the site is
  // drawn as the app's Record).
  // Share-mode answers: the Record's text style keeps line breaks, so drop the whitespace around
  // block tags and turn the remaining newlines into spaces (no words change).
  eleventyConfig.addFilter("tightHtml", (html) => {
    const B = "(?:p|ul|ol|li|div|h[1-6]|table|thead|tbody|tr|td|th|blockquote|details|summary|section)";
    return String(html == null ? "" : html)
      .replace(new RegExp("\\s+(</?" + B + "\\b[^>]*>)", "gi"), "$1")
      .replace(new RegExp("(</?" + B + "\\b[^>]*>)\\s+", "gi"), "$1")
      .replace(/\s*\n\s*/g, " ").trim();
  });
  eleventyConfig.addFilter("tightRows", (groups) => groups.map((g) => Object.assign({}, g, { rows: g.rows.map((r) => Object.assign({}, r, { a: r.a == null ? r.a : eleventyConfig.getFilter("tightHtml")(r.a), note: r.note ? eleventyConfig.getFilter("tightHtml")(r.note) : r.note })) })));
  // Links a "Related guides" body row has that the cards do not are added to the cards, so dropping the row loses no link (W-D-S-1).
  eleventyConfig.addFilter("relatedUnion", (related, groups, label) => {
    const out = (related || []).slice(), seen = new Set(out.map((r) => r.href)), lab = String(label || "").trim().toLowerCase();
    (groups || []).forEach((g) => g.rows.forEach((r) => {
      if (String(r.q || "").replace(/<[^>]*>/g, "").trim().toLowerCase() !== lab) return;
      [...String(r.a || "").matchAll(/<a\s[^>]*href="([^"]+)"[^>]*>(.*?)<\/a>/gs)].forEach((m) => { if (!seen.has(m[1])) { seen.add(m[1]); out.push({ href: m[1], label: m[2].replace(/<[^>]*>/g, "") }); } });
    }));
    return out;
  });
  // A row that only repeats the "Related guides" cards (same label, every link already in the cards) is dropped from the article body, so the heading shows once (Philip 21 Dec 2026, W-D-S-1). A row with any other link or a different heading stays.
  eleventyConfig.addFilter("dropRelatedRow", (groups, related, label) => {
    const hrefs = new Set((related || []).map((r) => r.href)), lab = String(label || "").trim().toLowerCase();
    if (!hrefs.size) return groups;
    return groups.map((g) => Object.assign({}, g, { _n: g.rows.length, rows: g.rows.filter((r) => {
      if (String(r.q || "").replace(/<[^>]*>/g, "").trim().toLowerCase() !== lab) return true;
      const found = [...String(r.a || "").matchAll(/<a\s[^>]*href="([^"]+)"/g)].map((m) => m[1]);
      return !(found.length && found.every((h) => hrefs.has(h)));
    }) })).filter((g) => g.rows.length || !g._n);
  });
  eleventyConfig.addFilter("qaRows", (html) => {
    const s = String(html || "");
    // <h3 data-short="..."> carries the blunt answer shown small at the right
    // of the tile (Philip 5 Nov 2026 13:48).
    const parts = s.split(/<h3([^>]*)>/i);
    const rows = [];
    if (parts[0].replace(/<[^>]+>/g, "").trim()) rows.push({ q: "", a: parts[0] });
    for (let k = 1; k < parts.length; k += 2) {
      const attrs = parts[k] || "", part = parts[k + 1] || "";
      const sm = attrs.match(/data-short="([^"]*)"/i);
      const i = part.search(/<\/h3>/i);
      if (i < 0) { rows.push({ q: "", a: part }); continue; }
      rows.push({ q: part.slice(0, i), a: part.slice(i + 5), short: sm ? sm[1] : "" });
    }
    return rows;
  });

  eleventyConfig.addFilter("faqSchema", (panels) => {
    if (!Array.isArray(panels)) return "";
    const faq = panels.find((p) => p && p.kind === "faq" && p.html);
    if (!faq) return "";
    const qa = [];
    const re = /<h3[^>]*>([\s\S]*?)<\/h3>\s*((?:(?!<h3)[\s\S])*)/gi;
    let m;
    while ((m = re.exec(faq.html)) !== null) {
      const q = _plain(m[1]);
      const a = _plain(m[2]);
      // A block that is only a list of links ("Related pages" in any language)
      // is navigation, not an answer: leave it out of the FAQPage data.
      const linkless = _plain(m[2].replace(/<a\b[^>]*>[\s\S]*?<\/a>/gi, ""));
      if (!linkless.replace(/[\s.,;:·|-]+/g, "")) continue;
      if (q && a) qa.push({
        "@type": "Question",
        name: q,
        acceptedAnswer: { "@type": "Answer", text: a },
      });
    }
    if (!qa.length) return "";
    return JSON.stringify({
      "@context": "https://schema.org",
      "@type": "FAQPage",
      mainEntity: qa,
    });
  });

  // Build a schema.org Article object for a guide page from its own SEO fields.
  // Marks the page as editorial content authored by Quickler, which helps it
  // qualify for Article rich results and signals authorship to AI crawlers.
  // Honest freshness: the date of the last commit that touched the page's
  // source file (git log; the deploy checks out full history). Before 3 Dec
  // 2026 dateModified was the build date, so every deploy "refreshed" every
  // page, which Google's guidance says not to do (Philip 3 Dec 2026 19:34).
  // One git log pass at start-up: path -> [first commit date, last commit date].
  let _gitMap = null;
  const _gitDate = (inputPath, first) => {
    if (!inputPath) return "";
    if (!_gitMap) {
      _gitMap = new Map();
      try {
        const out = require("child_process").execFileSync("git", ["log", "--format=@%cs", "--name-only", "--", "src"], { cwd: __dirname, encoding: "utf8", maxBuffer: 256 * 1024 * 1024, stdio: ["ignore", "pipe", "ignore"] });
        let d = "";
        for (const line of out.split("\n")) {
          if (line.startsWith("@")) { d = line.slice(1); continue; }
          if (!line) continue;
          const e = _gitMap.get(line);
          if (e) e[0] = d; else _gitMap.set(line, [d, d]); // log is newest first
        }
      } catch (e) {}
    }
    const e = _gitMap.get(inputPath.replace(/^\.\//, ""));
    return e ? (first ? e[0] : e[1]) : "";
  };

  // Sitemap lastmod: newest last-commit date among the source files a URL is built from
  // (same single git log pass as articleSchema). "" when git knows none.
  eleventyConfig.addFilter("lastmodOf", (paths) => {
    let best = "";
    for (const p of [].concat(paths)) { const d = _gitDate(p, false); if (d > best) best = d; }
    return best;
  });

  eleventyConfig.addFilter("templateSlug", (u) => String(u).replace(/\/$/, "").split("/").pop());

  eleventyConfig.addFilter("articleSchema", (seo, inputPath) => {
    if (!seo || !seo.canonical || !seo.title) return "";
    // Freshness signals. datePublished from the page (seo.datePublished) when
    // set, else the date the source file was first committed; dateModified
    // from the page when set, else the last commit to the source file. The
    // build date is only a last resort (no git history available).
    const buildDate = new Date().toISOString().slice(0, 10);
    const lastCommit = _gitDate(inputPath, false);
    const firstCommit = _gitDate(inputPath, true);
    const modified = seo.dateModified || lastCommit || buildDate;
    const published = seo.datePublished || firstCommit || modified;
    // One Organization entity across the site: author and publisher point at
    // the Organization node every page carries (@id .../#organization).
    // Authors are credited to Quickler, not a person (Philip 3 Dec 2026 19:33).
    const org = { "@type": "Organization", "@id": "https://quickler.co/#organization", name: "Quickler", url: "https://quickler.co/" };
    return JSON.stringify({
      "@context": "https://schema.org",
      "@type": "Article",
      headline: _plain(seo.title).slice(0, 110),
      description: _plain(seo.description),
      datePublished: published > modified ? modified : published,
      dateModified: modified,
      mainEntityOfPage: { "@type": "WebPage", "@id": seo.canonical },
      url: seo.canonical,
      author: org,
      publisher: {
        ...org,
        logo: { "@type": "ImageObject", url: "https://quickler.co/assets/icons/apple-touch-icon.png" },
      },
      isPartOf: { "@id": "https://quickler.co/#website" },
      inLanguage: "en-GB",
    });
  });

  // BreadcrumbList fallback for guide pages whose own seo.jsonld lacks one
  // (Home > this page). Name is the page title up to its first colon.
  eleventyConfig.addFilter("breadcrumbSchema", (seo) => {
    if (!seo || !seo.canonical || !seo.title) return "";
    const name = _plain(seo.title).split(":")[0].trim();
    if (!name) return "";
    return JSON.stringify({
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      itemListElement: [
        { "@type": "ListItem", position: 1, name: "Home", item: "https://quickler.co/" },
        { "@type": "ListItem", position: 2, name, item: seo.canonical },
      ],
    });
  });

  // HowTo schema for the guides that have a Check (src/_data/guideChecks.json).
  // Steps come only from the page's own checklist panels: table rows, list items,
  // or "<strong>Lead.</strong> text" paragraphs. No totalTime: pages do not state one.
  eleventyConfig.addFilter("howToSchema", (panels, check) => {
    if (!Array.isArray(panels) || !check || !Array.isArray(check.sections)) return "";
    const cells = (row) => [...row.matchAll(/<t[dh][^>]*>([\s\S]*?)<\/t[dh]>/gi)].map((m) => _plain(m[1])).filter((c) => c);
    const stepsOf = (html) => {
      const steps = [];
      const tb = (html.match(/<tbody[\s\S]*?<\/tbody>/i) || [""])[0];
      if (tb) {
        for (const r of tb.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/gi)) {
          const c = cells(r[1]);
          if (c.length) steps.push({ "@type": "HowToStep", name: c[0], text: c.length > 1 ? c.slice(1).join(" ") : c[0] });
        }
        return steps;
      }
      for (const m of html.matchAll(/<li[^>]*>([\s\S]*?)<\/li>/gi)) {
        const t = _plain(m[1]);
        if (t) steps.push({ "@type": "HowToStep", name: t, text: t });
      }
      if (steps.length) return steps;
      for (const m of html.matchAll(/<p[^>]*>\s*<strong>([\s\S]*?)<\/strong>([\s\S]*?)<\/p>/gi)) {
        const n = _plain(m[1]).replace(/[.:]+$/, ""), t = _plain(m[2]);
        if (n && t) steps.push({ "@type": "HowToStep", name: n, text: t });
      }
      return steps;
    };
    const secs = [];
    for (const h of check.sections) {
      const p = panels.find((x) => x && x.html && _plain(x.heading || "") === _plain(h));
      if (!p) continue;
      const st = stepsOf(p.html);
      if (st.length) secs.push({ name: _plain(h), steps: st });
    }
    if (!secs.length) return "";
    const step = secs.length === 1
      ? secs[0].steps
      : secs.map((x) => ({ "@type": "HowToSection", name: x.name, itemListElement: x.steps }));
    return JSON.stringify({ "@context": "https://schema.org", "@type": "HowTo", name: check.name, step });
  });

  // Pass static assets straight through, unchanged.
  eleventyConfig.addPassthroughCopy({ "assets": "assets" });
  eleventyConfig.addPassthroughCopy({ "css": "css" });
  // The web app's own stylesheets and fonts (Philip 5 Nov 2026: the site copies the app).
  eleventyConfig.addPassthroughCopy({ "appui": "appui" });
  eleventyConfig.addPassthroughCopy({ "js": "js" });
  eleventyConfig.addPassthroughCopy({ "src/css": "css" });
  eleventyConfig.addPassthroughCopy({ "src/captions": "captions" });

  // Speed: minify the built CSS in-place after the build. Zero dependency,
  // strips comments and collapses whitespace. The authored CSS stays readable;
  // only the deployed _site/css/*.css is minified. Safe, conservative regex.
  // llms.txt and llms-full.txt: hand-written intros plus every sitemap page,
  // generated from the built HTML so new pages are covered automatically.
  eleventyConfig.on("eleventy.after", async () => {
    require("./scripts/generate-llms.js")(require("path").resolve("_site"), require("path").resolve("scripts"));
  });

  // site.json is copied as-is; its prices and the [[price:..]] tokens in its text
  // are filled from the one setting (tools/price.js), in pounds.
  // Visitor-currency scripts (/js/price-XX.js): the swap for visitors whose time zone
  // is in another country. Static HTML keeps the language's own currency.
  eleventyConfig.on("eleventy.after", async () => {
    _price.writeGeoScripts(require("path").join(__dirname, "_site", "js"));
  });

  eleventyConfig.on("eleventy.after", async () => {
    const fs = require("fs");
    const out = require("path").join(__dirname, "_site", "site.json");
    if (!fs.existsSync(out)) return;
    const j = JSON.parse(_price.resolve(fs.readFileSync(out, "utf8"), "en"));
    if (j.pricing) {
      j.pricing.monthly_per_phone_number = _price.setting.gbp_month;
      j.pricing.annual_per_phone_number = _price.setting.gbp_year;
    }
    fs.writeFileSync(out, JSON.stringify(j, null, 2) + "\n");
  });

  eleventyConfig.on("eleventy.after", async () => {
    const fs = require("fs");
    const path = require("path");
    const dir = path.join(__dirname, "_site", "css");
    if (!fs.existsSync(dir)) return;
    for (const file of fs.readdirSync(dir)) {
      if (!file.endsWith(".css")) continue;
      const p = path.join(dir, file);
      let css = fs.readFileSync(p, "utf8");
      const before = css.length;
      css = css
        .replace(/\/\*[\s\S]*?\*\//g, "")      // comments
        .replace(/\s*([{};,>])\s*/g, "$1")     // space around separators
        .replace(/:\s+/g, ":")                  // after a colon only: "table :is(td)" needs the space before it
        .replace(/;}/g, "}")                    // trailing semicolons
        .replace(/\s+/g, " ")                   // collapse whitespace
        .trim();
      fs.writeFileSync(p, css);
      console.log(`[minify-css] ${file}: ${before} -> ${css.length} bytes`);
    }
  });

  // Root-level SEO/static files copied verbatim.
  ["robots.txt", "sitemap.xml", "CNAME",
   "site.json", "site.webmanifest", "favicon.ico", "favicon.svg",
   "privacy.html", "736d1ddfd55e83d9a251ced5e4d3f12d.txt"].forEach(f =>
    eleventyConfig.addPassthroughCopy(f));

  // Static directories served verbatim (not module pages).
  // RFC 9116 security contact; dot-folders are skipped by default, so copy it explicitly.
  eleventyConfig.addPassthroughCopy(".well-known");
  eleventyConfig.addPassthroughCopy("print");
  eleventyConfig.addPassthroughCopy("docs");
  eleventyConfig.addPassthroughCopy("twiml");

  // Redirect stub pages (meta-refresh, no nav/footer) - copy verbatim.
  eleventyConfig.addPassthroughCopy("pages/contact.html");
  eleventyConfig.addPassthroughCopy("pages/custom.html");
  eleventyConfig.addPassthroughCopy("pages/dpa.html");

  // Video structured data hygiene (30 Nov 2026, Search Console "No video indexed"):
  // Google wants uploadDate as full ISO 8601 with a timezone, so a bare YYYY-MM-DD
  // is completed here for every page. The /graeme/ list and transcript pages hold
  // many films and no watch page of their own; their VideoObjects are dropped so
  // each film is described once, on its own /graeme/<slug>/ page.
  eleventyConfig.addTransform("videoLdHygiene", function (content) {
    const out = this.page && this.page.outputPath;
    if (!out || !out.endsWith(".html")) return content;
    let c = content.replace(/("uploadDate"\s*:\s*")(\d{4}-\d\d-\d\d)(")/g, "$1$2T09:00:00+00:00$3");
    if (/_site\/graeme\/(index|transcript\/index)\.html$/.test(out)) {
      c = c.replace(/<script type="application\/ld\+json">[^<]*"VideoObject"[^<]*<\/script>/g, "");
    }
    return c;
  });
  // One Quickler entity (Philip 3 Dec 2026 19:34, AI search): any author,
  // publisher or creator in a page's own JSON-LD that is the Organization
  // "Quickler" or "Quickler Ltd" gets the site-wide @id, so search engines and
  // AI crawlers join every guide to the same Organization node. Markup only;
  // nothing visible changes. A block that does not parse is left as it was.
  const _ORG_ID = "https://quickler.co/#organization";
  const _linkOrg = (v) => {
    if (Array.isArray(v)) return v.map(_linkOrg);
    if (!v || typeof v !== "object") return v;
    for (const k of Object.keys(v)) {
      const x = v[k];
      if (["author", "publisher", "creator", "provider"].includes(k) && x && typeof x === "object" && !Array.isArray(x)
        && x["@type"] === "Organization" && /^Quickler( Ltd)?$/.test(x.name || "") && !x["@id"]) {
        v[k] = { "@id": _ORG_ID, ...x };
      } else v[k] = _linkOrg(x);
    }
    return v;
  };
  // The visible "Updated D Mon YYYY" line on a guide is the date readers see;
  // the Article's dateModified follows it, so markup and page never disagree
  // (Google asks for the two to match). Pages without that line keep theirs.
  const _MONTHS = { Jan: "01", Feb: "02", Mar: "03", Apr: "04", May: "05", Jun: "06", Jul: "07", Aug: "08", Sep: "09", Oct: "10", Nov: "11", Dec: "12" };
  const _setDates = (v, iso) => {
    if (Array.isArray(v)) return v.forEach((x) => _setDates(x, iso));
    if (!v || typeof v !== "object") return;
    if (["Article", "TechArticle", "BlogPosting"].includes(v["@type"])) {
      v.dateModified = iso;
      if (v.datePublished && v.datePublished > iso) v.datePublished = iso;
    }
    if (v["@graph"]) _setDates(v["@graph"], iso);
  };
  eleventyConfig.addTransform("orgLdLink", function (content) {
    const out = this.page && this.page.outputPath;
    if (!out || !out.endsWith(".html") || !content.includes("Quickler")) return content;
    const vm = /class="sh-w-day">Updated (\d{1,2}) ([A-Z][a-z]{2})[a-z]* (\d{4})</.exec(content);
    const iso = vm && _MONTHS[vm[2]] ? `${vm[3]}-${_MONTHS[vm[2]]}-${vm[1].padStart(2, "0")}` : "";
    return content.replace(/(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>)/g, (m, a, body, z) => {
      const hasOrg = /"(author|publisher|creator|provider)"/.test(body);
      const hasArt = iso && /"(Article|TechArticle|BlogPosting)"/.test(body);
      if (!hasOrg && !hasArt) return m;
      try {
        const d = _linkOrg(JSON.parse(body));
        if (hasArt) _setDates(d, iso);
        return a + "\n" + JSON.stringify(d) + "\n" + z;
      } catch (e) { return m; }
    });
  });
  eleventyConfig.addFilter("isoSeconds", (d) => {
    const m = /^PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?$/.exec(d || "");
    return m ? Math.round((+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + (+m[3] || 0)) : 0;
  });
  eleventyConfig.addFilter("clip", (t, n) => (t.length > n ? t.slice(0, n - 1).trimEnd() + "\u2026" : t));

  // Language sites (Philip 4 Dec 2026): lurl, hreflang alternates from the page map, no link from a language page to English.
  const i18nLinks = require("./scripts/i18n-links.js");
  eleventyConfig.addFilter("lurl", i18nLinks.lurl);
  eleventyConfig.addFilter("hreflangs", i18nLinks.hreflangs);
  eleventyConfig.addFilter("altsFor", i18nLinks.altsFor);
  eleventyConfig.addTransform("langLinks", i18nLinks.transform);

  return {
    dir: {
      input: "src",
      includes: "_includes",
      data: "_data",
      output: "_site",
    },
    // We author templates in Nunjucks + Markdown; output plain HTML.
    htmlTemplateEngine: "njk",
    markdownTemplateEngine: "njk",
    templateFormats: ["njk", "md", "html", "11ty.js"],
  };
};
