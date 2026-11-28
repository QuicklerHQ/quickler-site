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
      const out = [{ type: "raw", heading: "Watch", open: true, html: c.html }];
      if (words) out.push({ type: "raw", heading: "What he says", open: true, html: '<div class="site-words">' + words + "</div>" });
      out.push({ type: "cta", heading: "All of Graeme's videos", text: "", open: true, actions: [{ label: "All of Graeme's videos", href: "/graeme/" }] });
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
        title: title + " | Quickler",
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
