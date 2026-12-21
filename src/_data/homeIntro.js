// The two lines typed on the home page before the film (Philip 21 Dec 2026, aye W-H-W-1).
// They are the first two lines of the film's own captions, in each language, so the typed words are
// exactly what Philip says and the translations already exist (src/captions/<lang>/how-quickler-works.vtt).
const fs = require("fs");
const dir = __dirname + "/../captions";
function cues(file) {
  let raw;
  try { raw = fs.readFileSync(file, "utf8"); } catch (e) { return null; }
  const out = [];
  raw.replace(/\r/g, "").split(/\n\n+/).forEach((b) => {
    const l = b.split("\n").filter(Boolean);
    const i = l.findIndex((x) => x.includes("-->"));
    if (i > -1) out.push(l.slice(i + 1).join(" ").replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim());
  });
  return out.length >= 2 ? { l1: out[0], l2: out[1] } : null;
}
const res = { en: cues(dir + "/how-quickler-works.vtt") };
fs.readdirSync(dir, { withFileTypes: true }).filter((d) => d.isDirectory()).forEach((d) => {
  const c = cues(dir + "/" + d.name + "/how-quickler-works.vtt");
  if (c) res[d.name] = c;
});
module.exports = res;
