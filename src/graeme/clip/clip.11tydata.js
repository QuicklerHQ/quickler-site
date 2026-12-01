/* One page per Graeme clip (Philip 28 Nov 2026): the clip's own player markup
 * from /graeme/, its words from /graeme/transcript/, and a link preview made
 * from the clip's quote and poster. Drawn from graemeClips, so a new clip on
 * /graeme/ gets a page by itself. */
const fs = require("fs");
const path = require("path");

const transcriptPage = () => {
  const raw = fs.readFileSync(path.join(__dirname, "../transcript/index.njk"), "utf8");
  return JSON.parse(raw.replace(/^---json\s*/, "").replace(/\n---\s*$/, "")).blocks;
};
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/* Search titles stay within about 60 characters (Ahrefs, 1 Dec 2026): when the
 * quote title is too long, lead with the clip's own name (from its slug). */
const clipTitle = (c, title) => {
  const full = title + " | Quickler";
  if (full.length <= 60) return full;
  const name = c.slug.replace(/-/g, " ").replace(/\bwhatsapp\b/g, "WhatsApp").replace(/\bcoshh\b/g, "COSHH");
  return name.charAt(0).toUpperCase() + name.slice(1) + " | Graeme Clark, Ethos Safety";
};

module.exports = {
  eleventyComputed: {
    hero: (d) => ({
      eyebrow: "Customer story",
      heading: "Graeme Clark, Ethos Safety: " + d.c.heading,
      lede: d.c.description,
      actions: [],
    }),
    blocks: (d) => {
      const c = d.c;
      const tb = transcriptPage().find((b) => b.heading === c.heading && b.html);
      const words = tb ? tb.html : (c.transcript ? "<p>" + esc(c.transcript) + "</p>" : "");
      const out = [];
      if (words) out.push({ type: "raw", heading: "", open: true, html: '<div class="site-words">' + words + "</div>" });
      return out;
    },
    headExtra: (d) => {
      const c = d.c;
      const ld = {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        name: "Graeme Clark, Ethos Safety: " + c.heading,
        description: c.description,
        thumbnailUrl: [c.poster],
        uploadDate: c.uploadDate,
        duration: c.duration,
        contentUrl: c.contentUrl,
        embedUrl: "https://quickler.co/graeme/" + c.slug + "/",
        inLanguage: "en-GB",
        publisher: { "@type": "Organization", name: "Quickler", url: "https://quickler.co/" },
      };
      if (c.transcript) ld.transcript = c.transcript;
      return '<link rel="preconnect" href="https://videos.quickler.co"><script type="application/ld+json">' +
        JSON.stringify(ld).replace(/</g, "\\u003c") + "</script>";
    },
    seo: (d) => {
      const c = d.c;
      const title = "Graeme Clark, Ethos Safety: " + c.heading;
      const desc = c.quote ? "“" + c.quote + "” " + c.description : c.description;
      return {
        title: clipTitle(c, title),
        description: desc,
        canonical: "https://quickler.co/graeme/" + c.slug + "/",
        hasMetaTitle: true,
        hasOg: true,
        ogType: "video.other",
        ogTitle: title,
        ogDescription: desc,
        ogImage: c.poster,
        ogImageWidth: c.isFilm ? 1280 : 720,
        ogImageHeight: c.isFilm ? 720 : 1280,
        ogImageAlt: title,
      };
    },
  },
};
