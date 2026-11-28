/* Every Graeme Clark clip on /graeme/, read from that page's own front matter,
 * so a clip added there gets its own page at /graeme/<slug>/ with no second list
 * (Philip 28 Nov 2026). The slug is the clip's video file name without the
 * "graeme-" start and the "-720" / "-v3" ends. */
const fs = require("fs");
const path = require("path");

module.exports = () => {
  const raw = fs.readFileSync(path.join(__dirname, "../graeme/index.njk"), "utf8");
  const page = JSON.parse(raw.replace(/^---json\s*/, "").replace(/\n---\s*$/, ""));
  const ld = JSON.parse(page.headExtra.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1])["@graph"];
  const strip = (s) => s.replace(/<[^>]+>/g, "");
  return page.blocks
    .filter((b) => b.type === "raw" && /<video /.test(b.html || ""))
    .map((b) => {
      const video = b.html.match(/<video src="([^"]+)"/)[1];
      const poster = b.html.match(/poster="([^"]+)"/)[1];
      const base = video.split("/").pop().replace(/\.mp4$/, "");
      const slug = base.replace(/^graeme-/, "").replace(/-720$/, "").replace(/-v\d+$/, "");
      const meta = ld.find((o) => o.thumbnailUrl && o.thumbnailUrl[0] === poster) || {};
      const quoted = b.heading.startsWith("“");
      return {
        slug,
        heading: b.heading,
        quote: quoted ? b.heading.replace(/^“|”$/g, "") : "",
        html: b.html,
        poster,
        video,
        isFilm: !quoted,
        description: meta.description || "",
        transcript: meta.transcript || "",
        duration: meta.duration || "",
        uploadDate: meta.uploadDate || "",
        contentUrl: meta.contentUrl || video,
      };
    });
};
