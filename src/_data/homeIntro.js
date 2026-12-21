// The two lines typed on the home page before the film (Philip 21 Dec 2026, aye W-H-W-1).
// They are the first two lines of the film's own captions, in each language, so the typed words are
// exactly what Philip says and the translations already exist (src/captions/<lang>/how-quickler-works.vtt).
const fs = require("fs");
const dir = __dirname + "/../captions";
function cues(file) {
  let raw;
  try { raw = fs.readFileSync(file, "utf8"); } catch (e) { return null; }
  const out = [], tm = [];
  const sec = (x) => { const m = x.trim().match(/^(?:(\d+):)?(\d+):(\d+)[.,](\d+)$/); return m ? (+m[1] || 0) * 3600 + +m[2] * 60 + +m[3] + +("0." + m[4]) : 0; };
  raw.replace(/\r/g, "").split(/\n\n+/).forEach((b) => {
    const l = b.split("\n").filter(Boolean);
    const i = l.findIndex((x) => x.includes("-->"));
    if (i > -1) { out.push(l.slice(i + 1).join(" ").replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim()); tm.push(l[i].split("-->").map(sec)); }
  });
  // t1 = end of cue 1, t2s / t2e = start and end of cue 2 (seconds): the page-colour layer types line 1 by t1, line 2 from t2s, and lifts at t2e.
  return out.length >= 2 ? { l1: out[0], l2: out[1], t1: tm[0][1], t2s: tm[1][0], t2e: tm[1][1] } : null;
}
// Word-by-word timings of Philip's voice in the film (homeWords.json, from whisper on the audio track). Only the English audio has its own
// timings; every other language splits its caption cue evenly (done in /js/home-film.js when no list is given).
let words = {};
try { words = require("./homeWords.json"); } catch (e) {}
const res = { en: cues(dir + "/how-quickler-works.vtt") };
fs.readdirSync(dir, { withFileTypes: true }).filter((d) => d.isDirectory()).forEach((d) => {
  const c = cues(dir + "/" + d.name + "/how-quickler-works.vtt");
  if (c) res[d.name] = c;
});
Object.keys(res).forEach((k) => { const w = words[k]; if (w) { res[k].w1 = w.w1; res[k].w2 = w.w2; } });
module.exports = res;
