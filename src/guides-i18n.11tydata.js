const chrome = require("./_data/chrome.json");
const hubExtras = require("./_data/guideHubExtras.json");
const locale = { es: "es_ES", it: "it_IT", pt: "pt_PT", fr: "fr_FR", de: "de_DE", nl: "nl_NL", pl: "pl_PL", ro: "ro_RO", cs: "cs_CZ", sv: "sv_SE", el: "el_GR", hu: "hu_HU", da: "da_DK", fi: "fi_FI", sk: "sk_SK", bg: "bg_BG", hr: "hr_HR", lt: "lt_LT", lv: "lv_LV", sl: "sl_SI", et: "et_EE", mt: "mt_MT", ga: "ga_IE" };
const word = (g) => chrome[g.lang]["Guides"];
module.exports = {
  eleventyComputed: {
    permalink: (d) => "/" + d.g.lang + "/" + d.g.slug + "/index.html",
    hero: (d) => ({ eyebrow: "Quickler", heading: word(d.g), lede: "" }),
    blocks: (d) => [{ type: "cards", heading: word(d.g), items: d.g.items.map((i) => ({ title: i.title, text: i.text, href: i.href })) }, ...(hubExtras[d.g.lang] || [])],
    seo: (d) => ({ title: word(d.g) + " | Quickler", description: d.g.items.map((i) => i.title).join(". ").slice(0, 300), canonical: "https://quickler.co/" + d.g.lang + "/" + d.g.slug + "/", lang: d.g.lang, ogLocale: locale[d.g.lang], keywords: "", hasAuthor: true, hasTwitter: true, hasOg: true, jsonld: "" }),
  },
};
