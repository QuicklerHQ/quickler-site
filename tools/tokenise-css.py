#!/usr/bin/env python3
"""Point the shared stylesheets at css/tokens.css (Philip 21 Dec 2026).

Safe to re-run any time (it is idempotent): after a merge that brings in new
literal colours, spaces or radii, run it again.

    python3 tools/tokenise-css.py            # rewrite the files in place
    python3 tools/tokenise-css.py --check    # list files that would change

What it rewrites, inside plain rule blocks only (never @font-face, @keyframes,
nav/header rules, the film player or home hero):
  * text, border and background colours that match the old palette -> var(--text-strong|text|text-muted|surface|line|line-strong)
  * the Space Grotesk font stacks -> var(--font)
  * border-radius px values -> --radius-sm|md|lg (999px pills stay)
  * font-style italic -> normal (Space Grotesk only, no italics)
  * font-weight 400/500/700/800 -> --fw-*, tight and wide letter-spacing -> --tracking-title|label,
    small uppercase font sizes -> --fs-label
  * padding / margin / gap px values -> the 4 8 12 16 24 32 48 64 scale (--space-1..7, 12 = --q-space-3)
Spacing and radius are snapped only in SPACE_FILES (the site's own css); the
app's Record css in appui/ keeps its geometry so it still matches the real app.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLOUR_FILES = ["css/styles.v2.css", "css/app-look.css", "css/appsite.css", "css/brand.css", "css/snap.css",
                "src/css/live-banner.css", "appui/base.css", "appui/dashboard.css", "appui/pages.css",
                "appui/record.css", "appui/groups.css", "appui/record_editor.css"]
SPACE_FILES = ["css/styles.v2.css", "css/app-look.css", "css/appsite.css", "css/brand.css", "css/snap.css",
               "src/css/live-banner.css"]
# Selectors other helpers own right now: header (.nav-*), film intro / hero.
SKIP_SEL = re.compile(r"\.nav-|\bnav\b|hamburger|burger|\.qp-|qplayer|home-hero|\.hero-film|\.film-|@font-face|@keyframes|\.aw-sb")

TEXT_STRONG = ["#141018", "#0c1734", "#0d1a3a", "#111318", "#0f172a", "#07122b"]
TEXT = ["#2a2530", "#213055", "#3f4d73", "#44506b", "#374151", "#1f2937"]
MUTED = ["#4a4552", "#5c6b90", "#6b7280", "#67789e", "#667781", "#4b5563"]
LINE = ["#dcd9d4", "#e3e6ef", "#e4e8f2", "#e6e9f1", "#e7e9f0", "#dfe3ea", "#d5d9e3", "#d7deeb", "#d7dce6", "#eceef3", "#dfe3f0", "#dde3f0", "#e2e6ef", "#e3e6ee", "#e5e7eb", "#eef0f4", "#e2e5ec"]
LINE_STRONG = ["#c9cfdc", "#aeb6ca", "#c7cede", "#cbd0db", "#d1d5db"]
HEX = lambda lst: re.compile(r"(?<![\w#-])(" + "|".join(re.escape(h) for h in lst) + r")(?![\w-])", re.I)
RE_TS, RE_T, RE_M, RE_L, RE_LS = HEX(TEXT_STRONG), HEX(TEXT), HEX(MUTED), HEX(LINE), HEX(LINE_STRONG)
TINT = ["#eef3ff", "#eef0f5", "#f3f5fa", "#f4f7fb", "#f6f9ff", "#e9edf6", "#edf2ff", "#eceef3", "#f0f2f8", "#f4f5fa", "#fbfcff", "#f4f5f7", "#f0f2f5", "#f3f4f6", "#f9f7f5", "#f6f4f1", "#f4f5fa"]
RE_TINT = HEX(TINT)
RE_BG = HEX(["#f7f6f4", "#f7f7f7"])
RE_WHITE = re.compile(r"(?<![\w#-])#(?:ffffff|fff)(?![\w-])", re.I)
RE_NAVY = re.compile(r"rgba\(\s*24\s*,\s*52\s*,\s*132\s*,\s*(0?\.\d+)\s*\)")

COLOUR_PROPS = re.compile(r"^(color|fill|stroke|border(?:-[a-z]+)*|outline(?:-color)?|text-decoration-color|caret-color|column-rule)$")
BG_PROPS = re.compile(r"^background(?:-color)?$")
SPACE_PROPS = re.compile(r"^(padding(?:-(?:top|right|bottom|left|inline|block)(?:-(?:start|end))?)?|margin(?:-(?:top|right|bottom|left|inline|block)(?:-(?:start|end))?)?|gap|row-gap|column-gap)$")
RADIUS_PROPS = re.compile(r"^border(?:-(?:top|bottom|start|end)-(?:left|right|start|end))?-radius$")


def snap_space(n):
    # Brand kit scale 4 8 12 16 24 32 48 64 (Philip 21 Dec 2026). 40 is gone.
    if n <= 3: return None
    if n <= 5: return 1
    if n <= 9: return 2
    if n <= 13: return "q3"
    if n <= 19: return 3
    if n <= 27: return 4
    if n <= 39: return 5
    if n <= 55: return 6
    if n <= 80: return 7
    return None


def snap_radius(n):
    # 6 chips, 12 buttons and inputs, 16 cards, 20 large panels
    if n <= 4: return None
    if n <= 8: return "sm"
    if n <= 13: return "md"
    if n <= 17: return "lg"
    if n <= 28: return "xl"
    return None


RE_SHADOW = re.compile(r"rgba\(\s*(?:12\s*,\s*23\s*,\s*52|18\s*,\s*41\s*,\s*111|17\s*,\s*19\s*,\s*24|24\s*,\s*52\s*,\s*132)\s*,")


def fix_colour(prop, val):
    if prop.startswith("--"):
        return val
    if prop in ("box-shadow", "text-shadow", "filter"):
        return RE_SHADOW.sub("rgba(20, 16, 24,", val)
    is_bg = BG_PROPS.match(prop)
    if not (COLOUR_PROPS.match(prop) or is_bg):
        return val
    v = val
    v = RE_TS.sub("var(--text-strong)", v)
    v = RE_T.sub("var(--text)", v)
    v = RE_M.sub("var(--text-muted)", v)
    v = RE_LS.sub("var(--line-strong)", v)
    if prop.startswith("border") or prop.startswith("outline") or prop == "column-rule":
        v = RE_L.sub("var(--line)", v)
        def navy(m):
            a = float(m.group(1))
            return "var(--line)" if a <= 0.18 else "var(--line-strong)"
        v = RE_NAVY.sub(navy, v)
    if is_bg:
        v = RE_TINT.sub("var(--surface-alt)", v)
    if is_bg and re.fullmatch(r"\s*#(?:ffffff|fff)\s*(!important)?\s*", v, re.I):
        v = re.sub(r"#(?:ffffff|fff)", "var(--surface)", v, flags=re.I)
    return v


def fix_family(prop, val):
    if prop != "font-family":
        return val
    if re.match(r"\s*(var\(--font\)|inherit)", val):
        return val
    if re.search(r"Space Grotesk(?! Fallback)", val) and "Fallback" not in val.split("Space Grotesk")[0]:
        imp = " !important" if "!important" in val else ""
        return "var(--font)" + imp
    return val


def fix_space(prop, val):
    if not SPACE_PROPS.match(prop):
        return val
    if "(" in val or re.search(r"(^|\s)-\d", val):
        return val  # functions and negative values are left alone
    imp = ""
    if "!important" in val:
        val = val.replace("!important", "").strip(); imp = " !important"
    out = []
    for tok in val.split():
        m = re.fullmatch(r"(\d+(?:\.\d+)?)px", tok)
        if m:
            k = snap_space(float(m.group(1)))
            tok = ("var(--q-space-3)" if k == "q3" else f"var(--space-{k})") if k else tok
        out.append(tok)
    return " ".join(out) + imp


def fix_radius(prop, val):
    if not RADIUS_PROPS.match(prop) or "(" in val or "/" in val or "%" in val:
        return val
    imp = ""
    if "!important" in val:
        val = val.replace("!important", "").strip(); imp = " !important"
    out = []
    for tok in val.split():
        m = re.fullmatch(r"(\d+(?:\.\d+)?)px", tok)
        if m:
            k = snap_radius(float(m.group(1)))
            tok = f"var(--radius-{k})" if k else tok
        out.append(tok)
    return " ".join(out) + imp


def fix_type(prop, val, upper):
    imp = " !important" if "!important" in val else ""
    v = val.replace("!important", "").strip()
    if prop == "font-weight" and v in ("400", "500", "700", "800", "900", "bold", "normal"):
        name = {"400": "regular", "normal": "regular", "500": "medium"}.get(v, "bold")
        return f"var(--fw-{name})" + imp
    if prop == "letter-spacing":
        m = re.fullmatch(r"(-?)0?(\.\d+)em", v)
        if m:
            x = float(m.group(1) + "0" + m.group(2))
            if -0.04 <= x <= -0.01:
                return "var(--tracking-title)" + imp
            if 0.06 <= x <= 0.14:
                return "var(--tracking-label)" + imp
    if prop == "font-size" and upper:
        m = re.fullmatch(r"(\d*\.?\d+)(rem|px)", v)
        if m:
            px = float(m.group(1)) * (16 if m.group(2) == "rem" else 1)
            if 11 <= px <= 13.8:
                return "var(--fs-label)" + imp
    return val


def transform_decls(body, space):
    upper = bool(re.search(r"text-transform\s*:\s*uppercase", body))
    def one(m):
        prop, val = m.group(1), m.group(2)
        nv = fix_family(prop, fix_colour(prop, val))
        if prop == "font-style" and re.search(r"italic|oblique", nv):
            nv = re.sub(r"italic|oblique", "normal", nv)
        if space:
            nv = fix_type(prop, fix_radius(prop, fix_space(prop, nv)), upper)
        return f"{m.group(0)[:m.start(2)-m.start(0)]}{nv}{m.group(0)[m.end(2)-m.start(0):]}"
    # declarations: prop: value ; (value may hold url(...;...) or strings; split safely)
    return re.sub(r"(?<![\w-])([a-z-]+|--[\w-]+)\s*:\s*((?:[^;{}\"']|\"[^\"]*\"|'[^']*'|url\([^)]*\))+?)(?=;|$)", one, body)


def process(text, space):
    out, i, n = [], 0, len(text)
    stack = []  # at-rule names
    buf_start = 0
    skip_depth = 0
    while i < n:
        c = text[i]
        if text.startswith("/*", i):
            j = text.index("*/", i) + 2
            i = j; continue
        if c == "{":
            sel = text[buf_start:i]
            sel_clean = re.sub(r"/\*.*?\*/", "", sel, flags=re.S).strip()
            if sel_clean.startswith("@"):
                at = sel_clean.split()[0]
                if at in ("@media", "@supports", "@layer", "@container"):
                    out.append(text[buf_start:i + 1]); i += 1; buf_start = i; stack.append("at"); continue
                # font-face / keyframes: copy verbatim to the matching brace
                depth, j = 1, i + 1
                while depth:
                    depth += (text[j] == "{") - (text[j] == "}"); j += 1
                out.append(text[buf_start:j]); i = j; buf_start = i; continue
            depth, j = 1, i + 1
            while depth:
                if text.startswith("/*", j):
                    j = text.index("*/", j) + 2; continue
                depth += (text[j] == "{") - (text[j] == "}"); j += 1
            body = text[i + 1:j - 1]
            if not SKIP_SEL.search(sel_clean):
                body = transform_decls(body, space)
            out.append(text[buf_start:i + 1] + body + "}")
            i = j; buf_start = i; continue
        if c == "}":
            out.append(text[buf_start:i + 1]); i += 1; buf_start = i
            if stack: stack.pop()
            continue
        i += 1
    out.append(text[buf_start:])
    return "".join(out)


def main():
    check = "--check" in sys.argv
    for rel in COLOUR_FILES:
        p = ROOT / rel
        if not p.exists():
            continue
        t = p.read_text()
        nt = process(t, rel in SPACE_FILES)
        if nt != t:
            print(("would change " if check else "rewrote ") + rel)
            if not check:
                p.write_text(nt)


if __name__ == "__main__":
    main()
