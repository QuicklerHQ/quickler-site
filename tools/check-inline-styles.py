#!/usr/bin/env python3
"""Stylelint cannot read .njk, .js or generator scripts. This scans them for the same three things it fails on in CSS:
a border-radius that is not one of the four tokens (or 0), a box-shadow that is not none/ring/token, and (warning only) raw hex.
Exempt on purpose: src/_data (a firm's own sample brand and templates are customer data), print/ (a firm's own template),
the drawn WhatsApp voice player (a picture of another app), the seasonal logo artwork, node_modules.
Run: python3 tools/check-inline-styles.py   Exit 1 on any error."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
EXEMPT = ("src/_data/", "src/css/", "src/_includes/partials/wa-voice-assets.njk", "js/holiday-logo.js", "js/vendor/")
GLOBS = ["src/**/*.njk", "js/*.js", "scripts/*.py", "tools/*.mjs"]
TOK = r"(0|var\(--radius-(box|micro|control|field)\))"
RAD = re.compile(r"border(?:-(?:top|bottom)-(?:left|right))?-radius\s*:\s*([^;\"'}\\]+)", re.I)
RADOK = re.compile(rf"^{TOK}(\s+{TOK}){{0,3}}(\s*!important)?$|^inherit$")
SH = re.compile(r"box-shadow\s*:\s*([^;\"'}\\]+)", re.I)
SHOK = re.compile(r"^(none|inherit|var\(--(ring|ring-strong|ring-accent|shadow-float|btn-secondary-edge)\))(\s*!important)?$")
HEX = re.compile(r"(?<![&\w/])#[0-9a-fA-F]{6}\b|(?<![&\w/])#[0-9a-fA-F]{3}\b(?![\w-])")
errors, warns = [], 0
for g in GLOBS:
    for p in sorted(root.glob(g)):
        rel = p.relative_to(root).as_posix()
        if rel.startswith(EXEMPT): continue
        for i, line in enumerate(p.read_text(errors="ignore").split("\n"), 1):
            for m in RAD.finditer(line):
                if not RADOK.match(m.group(1).strip()): errors.append(f"{rel}:{i}: border-radius {m.group(1).strip()[:40]}")
            for m in SH.finditer(line):
                if not SHOK.match(m.group(1).strip()): errors.append(f"{rel}:{i}: box-shadow {m.group(1).strip()[:40]}")
            if HEX.search(line): warns += 1
for e in errors: print("ERROR", e)
print(f"check-inline-styles: {len(errors)} errors, {warns} lines with a raw hex colour (warning only)")
sys.exit(1 if errors else 0)
