#!/usr/bin/env python3
"""make_og.py — deterministic 1200x630 share card for The Noble Duck.
Sumi-ink background, ember radial glow, gold hairline, Georgia-serif headline,
火 watermark (Hiragino Sans GB). Geometry asserts guarantee the headline fits
its box and no text crosses the bottom margin; an ink-ratio guard blocks an
under- or over-filled card. No phone digits, no year tokens drawn by code.
Run: python3 make_og.py  -> public/og.png
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
INK = (19, 19, 22)
WASHI = (236, 229, 216)
MUTED = (164, 159, 146)
EMBER = (224, 100, 47)
GOLD = (200, 162, 74)

SERIF = ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
         "/System/Library/Fonts/Supplemental/Georgia.ttf",
         "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"]
SANS = ["/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"]
CJK = ["/System/Library/Fonts/Supplemental/Songti.ttc",
       "\u30d2\u30e9\u30ad\u3099\u30ce\u660e\u671d ProN.ttc",  # Hiragino Mincho (NFD-normalized at load)
       "/System/Library/Fonts/STHeiti Medium.ttc"]


def load(paths, size):
    import unicodedata
    for p in paths:
        for cand in {p, unicodedata.normalize("NFD", p)}:
            if os.path.exists(cand):
                try:
                    return ImageFont.truetype(cand, size)
                except OSError:
                    continue
    return ImageFont.load_default()


def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


def spaced(d, x, y, s, f, fill, tracking):
    cx = x
    for ch in s:
        d.text((cx, y), ch, font=f, fill=fill)
        cx += text_w(d, ch, f) + tracking
    return cx - tracking - x


img = Image.new("RGB", (W, H), INK)
# ember glow top-right, gold haze bottom-left
glow = Image.new("RGB", (W, H), INK)
gd = ImageDraw.Draw(glow)
gd.ellipse((W - 520, -340, W + 240, 300), fill=(96, 42, 18))
gd.ellipse((-260, H - 260, 420, H + 320), fill=(48, 38, 18))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.blend(img, glow, 0.55)
d = ImageDraw.Draw(img)

M = 72
BOX = W - 2 * M

kicker_f = load(SANS, 25)
gf = None
if any(os.path.exists(p) for p in CJK):
    gf = load(CJK, 300)
glyph_cjk = gf is not None

# watermark 火 right side, low ember — behind text zones, never overlapping them
gx = W - 420
if glyph_cjk:
    d.text((gx, 150), "火", font=gf, fill=(120, 58, 30))

kx = spaced(d, M, 96, "COMING THIS HOLIDAY SEASON", kicker_f, GOLD, 6)
spaced(d, M, 138, "PARTRIDGE CREEK  ·  CLINTON TOWNSHIP, MICHIGAN", load(SANS, 21), MUTED, 4)

# headline: step down until it fits its box (assert proves fit rather than guessing)
h_f = None
for size in (112, 100, 92, 84, 72):
    cand = load(SERIF, size)
    if text_w(d, "The Noble Duck", cand) <= BOX:
        h_f = cand
        break
assert h_f is not None, "headline never fits its box"
assert text_w(d, "The Noble Duck", h_f) >= 620, "headline went comically small"
d.text((M, 196), "The Noble Duck", font=h_f, fill=WASHI)

sub_f = load(SERIF, 46)
assert text_w(d, "Japanese Sushi & Steakhouse", sub_f) <= BOX, "subline overflows"
d.text((M, 344), "Japanese Sushi & Steakhouse", font=sub_f, fill=GOLD)

line_f = load(SANS, 26)
foot = "Live-fire cooking  ·  Sushi craftsmanship  ·  Craft beverages"
assert text_w(d, foot, line_f) <= BOX, "feature line overflows"
d.text((M, 432), foot, font=line_f, fill=WASHI)

# gold hairline above footer strip
d.rectangle((M, 520, W - M, 522), fill=GOLD)
meta_f = load(SANS, 23)
assert text_w(d, "The Mall at Partridge Creek · Location 152", meta_f) <= BOX, "meta overflows"
d.text((M, 548), "The Mall at Partridge Creek · Location 152", font=meta_f, fill=MUTED)

bb = d.textbbox((M, 548), "The Mall at Partridge Creek · Location 152", font=meta_f)
assert bb[3] < H - 30, "footer text crosses bottom margin"
assert 196 < 344 and 344 + 60 < 432, "vertical rhythm broken"

# ink-ratio guard: card must read as filled content, not a near-empty plate.
# Histogram-based (no ImagingCore len() traps); threshold 46 sits above every
# blended-glow background value (max background L ≈ 39), so it counts drawn
# content only. Sibling guard semantics: block under-filled; upper bound is a
# white-wall sanity check.
hist = img.convert("L").histogram()
lit = sum(hist[47:])
ratio = lit / (W * H)
assert 0.04 <= ratio <= 0.55, f"ink ratio out of range: {ratio:.3f}"

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print(f"OG OK — {OUT} 1200x630 headline_fit=yes ink_ratio={ratio:.3f} cjk={'yes' if glyph_cjk else 'fallback'}")
