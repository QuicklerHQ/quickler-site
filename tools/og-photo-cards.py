"""Draw the six photo link pictures (1200x630) in the brand kit look.

White wordmark and Space Grotesk words on the photo, with an Ink 900 shade behind
the words (the older set used a fallback font and navy).
Run from the repo root: python3 tools/og-photo-cards.py FONT_DIR OUT_SUFFIX
FONT_DIR holds SpaceGrotesk-Bold.ttf and SpaceGrotesk-Medium.ttf.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONTS, SUFFIX = sys.argv[1], sys.argv[2]
W, H, LEFT, INK = 1200, 630, 64, (0x14, 0x10, 0x18)
CARDS = {
    "construction": ("hard-hats", 0.5, "Site safety on record", "Inspections without paperwork"),
    "electrical": ("circuit-board", 0.5, "EICRs without the rewrite", "Electrical reports from site"),
    "fleet": ("van-cab", 0.5, "Van checks, done daily", "DVSA walkarounds by WhatsApp"),
    "gas": ("plant-room", 0.5, "Gas safety, sorted", "CP12 records from WhatsApp"),
    "hvac": ("heat-pump", 0.5, "Commissioning, captured", "HVAC records from site"),
    "safety": ("fire-call-point", 0.5, "Compliance that holds up", "Audit-ready field reports"),
}


def cover(im, top):
    """Scale and crop to fill the card; top is where the crop sits (0 top, 1 bottom)."""
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, round((im.height - H) * top)
    return im.crop((x, y, x + W, y + H))


def shade():
    """Light shade over the photo, deeper behind the wordmark (top) and the words (bottom)."""
    m = Image.new("L", (1, H))
    for y in range(H):
        t = max(0, (y - 230) / (H - 230))
        top = 0.22 * max(0, 1 - y / 200)
        m.putpixel((0, y), round(255 * (0.34 + top + 0.52 * min(1, t * 1.5))))
    return m.resize((W, H))


bold = ImageFont.truetype(f"{FONTS}/SpaceGrotesk-Bold.ttf", 68)
medium = ImageFont.truetype(f"{FONTS}/SpaceGrotesk-Medium.ttf", 34)
logo = Image.open("assets/brand-v2-2026-12-21/quickler-wordmark-white-1200.png").convert("RGBA")
logo = logo.crop(logo.getchannel("A").getbbox())
logo = logo.resize((230, round(230 * logo.height / logo.width)), Image.LANCZOS)
for name, (photo, top, head, line) in CARDS.items():
    im = cover(Image.open(f"assets/photos/{photo}.webp").convert("RGB"), top)
    im.paste(Image.new("RGB", (W, H), INK), (0, 0), shade())
    im.paste(logo, (LEFT, 56), logo)
    d = ImageDraw.Draw(im)
    d.text((LEFT, 520), head, font=bold, fill="white", anchor="ls")
    d.text((LEFT + 2, 574), line, font=medium, fill="white", anchor="ls")
    out = f"assets/og/og-{name}-{SUFFIX}.jpg"
    im.save(out, quality=86, optimize=True, progressive=True)
    print(out)
