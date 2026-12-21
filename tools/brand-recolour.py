#!/usr/bin/env python3
"""Brand kit recolour (Philip 21 Dec 2026 17:41): old blue/violet/pink gradient
look -> flat fuchsia tokens. Safe to re-run (idempotent).

    python3 tools/brand-recolour.py [--check] [files...]

* rgba() of the old blue, indigo, violet, pink -> the same alpha of fuchsia 600
* old blue/violet/pink hex -> var(--q-fuchsia-600) (hover blues -> 700)
* any linear-gradient made only of old brand colours -> flat var(--q-fuchsia-600)
* gradient TEXT (background-clip: text) -> plain Ink 900 text, no fill
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["css/styles.v2.css", "css/app-look.css", "css/appsite.css", "css/brand.css", "css/snap.css",
         "css/qplayer.css", "appui/base.css", "appui/dashboard.css", "appui/pages.css", "appui/record.css",
         "appui/groups.css", "appui/record_editor.css",
         "src/_includes/layouts/story.njk", "src/_includes/partials/wa-voice-assets.njk"]
RGB = r"(?:47\s*,\s*107\s*,\s*255|45\s*,\s*105\s*,\s*251|244\s*,\s*63\s*,\s*140|124\s*,\s*58\s*,\s*237|90\s*,\s*79\s*,\s*207|59\s*,\s*91\s*,\s*219|236\s*,\s*72\s*,\s*153|146\s*,\s*85\s*,\s*198|26\s*,\s*82\s*,\s*208|59\s*,\s*43\s*,\s*214|90\s*,\s*31\s*,\s*224)"
RE_RGBA = re.compile(r"rgba\(\s*" + RGB + r"\s*,\s*([\d.]+)\s*\)", re.I)
MAIN = ["#2f6bff", "#2d69fb", "#7c3aed", "#f43f8c", "#5a4fcf", "#3b5bdb", "#ec4899", "#2f6fed", "#2563eb",
        "#3b2bd6", "#5a1fe0", "#6d28d9", "#8b5cf6", "#4f46e5", "#6366f1"]
DARK = ["#1a52d0", "#1a57f0", "#1f54e0", "#1d4ed8", "#1d4fd8", "#1e40af"]
HEX = lambda lst: re.compile(r"(?<![\w#-])(" + "|".join(lst) + r")(?![\w-])", re.I)
RE_MAIN, RE_DARK = HEX(MAIN), HEX(DARK)
FU = "var(--q-fuchsia-600)"

def flat_gradients(t):
    # linear-gradient(...) whose colour stops are all fuchsia now -> flat colour
    out, i = [], 0
    for m in re.finditer(r"(?:-webkit-)?linear-gradient\(", t):
        pass
    res = ""; pos = 0
    pat = re.compile(r"(?:-webkit-)?linear-gradient\(")
    while True:
        m = pat.search(t, pos)
        if not m: res += t[pos:]; break
        depth, j = 1, m.end()
        while j < len(t) and depth:
            depth += {"(": 1, ")": -1}.get(t[j], 0); j += 1
        body = t[m.end():j - 1]
        stops = re.sub(r"\b\d+(\.\d+)?%|\b\d+deg|to (right|left|bottom|top)( (right|left|bottom|top))?|\bvar\(--q-fuchsia-600\)", "", body)
        stops = re.sub(r"[\s,]", "", stops)
        if FU in body and stops == "":
            res += t[pos:m.start()] + FU
        else:
            res += t[pos:j]
        pos = j
    return res

def clip_text(t):
    # rule blocks with background-clip:text -> ink text, no painted background
    def blk(m):
        b = m.group(0)
        if not re.search(r"background-clip\s*:\s*text", b): return b
        b = re.sub(r"(?<![\w-])(-webkit-)?background-clip\s*:\s*text", r"\1background-clip: border-box", b)
        b = re.sub(r"(?<![\w-])(background(?:-image)?)\s*:\s*[^;{}]*(gradient|var\(--q-fuchsia-600\)|var\(--brand-gradient\)|var\(--gradient\))[^;{}]*", r"\1: none", b)
        b = re.sub(r"-webkit-text-fill-color\s*:\s*transparent", "-webkit-text-fill-color: currentColor", b)
        b = re.sub(r"(?<![\w-])color\s*:\s*transparent", "color: var(--q-ink-900)", b)
        return b
    return re.sub(r"\{[^{}]*\}", blk, t)

def run(t):
    t = RE_RGBA.sub(lambda m: f"rgba(208, 22, 120, {m.group(1)})", t)
    t = RE_DARK.sub("var(--q-fuchsia-700)", t)
    t = RE_MAIN.sub(FU, t)
    t = t.replace("var(--accent, var(--q-fuchsia-600))", "var(--accent)").replace("var(--accent,var(--q-fuchsia-600))", "var(--accent)")
    t = flat_gradients(t)
    t = clip_text(t)
    return t

check = "--check" in sys.argv
files = [a for a in sys.argv[1:] if not a.startswith("--")] or FILES
for f in files:
    p = ROOT / f
    if not p.exists(): continue
    a = p.read_text(); b = run(a)
    if a != b:
        print(("would change " if check else "changed ") + f)
        if not check: p.write_text(b)
