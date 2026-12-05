#!/usr/bin/env python3
"""Render the make.fun news-image-20261204 entry: a one-day newspaper front page.

Friday 4 December 2026. Flat illustration drawn with Pillow primitives only,
system fonts only, fully deterministic (no random, no time, fixed order).
Output: entry.png, 1024x1024, PNG, <= 1 MiB.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---------- palette ----------
NAVY = (20, 33, 61)
NAVY2 = (28, 46, 84)
CREAM = (247, 241, 227)
PAPER = (250, 246, 236)
RED = (192, 57, 43)
RED_DK = (160, 44, 32)
GOLD = (201, 162, 39)
GOLD_LT = (226, 190, 90)
INK = (26, 26, 26)
GREY = (110, 110, 104)
SKY = (168, 205, 225)
SEA = (64, 120, 165)
SEA_DK = (44, 92, 132)
GREEN = (46, 125, 70)
ORANGE = (224, 122, 42)
SAND = (226, 214, 178)

# ---------- fonts (system only) ----------
FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"


def F(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = lambda s: F(FD + "DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F(FD + "DejaVuSerif.ttf", s)
SANS_B = lambda s: F(FD + "DejaVuSans-Bold.ttf", s)
SANS = lambda s: F(FD + "DejaVuSans.ttf", s)
SANS_I = lambda s: F(FL + "LiberationSans-Italic.ttf", s)
LSERIF_B = lambda s: F(FL + "LiberationSerif-Bold.ttf", s)


# ---------- text helpers ----------
def wrap(font, text, width):
    """Greedy wrap by measured width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            if font.getlength(cur + " " + w) <= width:
                cur += " " + w
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, font, text, width, fill, leading=None, max_lines=None):
    lines = wrap(font, text, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = leading or int(font.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def fit_size(path_fn, text, width, start, minimum=9):
    """Largest font size (<= start) whose text fits width."""
    s = start
    while s > minimum and path_fn(s).getlength(text) > width:
        s -= 1
    return path_fn(s)


def badge(d, x, y, text, fill=RED):
    """Small rounded status badge; returns width used."""
    f = SANS_B(10)
    tw = f.getlength(text)
    w = int(tw) + 12
    h = 15
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    d.text((x + 6, y + 2), text, font=f, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, n, r=13, fill=RED):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = SANS_B(15)
    t = str(n)
    d.text((x - f.getlength(t) / 2, y - 8), t, font=f, fill=(255, 255, 255))


def rule(d, x, y, w, fill=INK, width=1):
    d.line([(x, y), (x + w, y)], fill=fill, width=width)


# ---------- canvas ----------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)

# ================= HEADER =================
d.rectangle([2, 2, W - 3, 142], fill=NAVY)
d.rectangle([2, 142, W - 3, 145], fill=GOLD)
ribbon = "T H E   W O R L D   I N   O N E   D A Y"
rf = SANS_B(15)
d.text(((W - rf.getlength(ribbon)) / 2, 10), ribbon, font=rf, fill=GOLD_LT)
mf = SERIF_B(54)
title = "Friday 4 December 2026"
d.text(((W - mf.getlength(title)) / 2, 30), title, font=mf, fill=(255, 255, 255))
sf = SERIF(16)
summary = "Kyiv hit again, five dead at Sarov, and US jobs fall \u2014 the world in one day."
d.text(((W - sf.getlength(summary)) / 2, 94), summary, font=sf, fill=(214, 222, 235))
d.line([(24, 118), (W - 24, 118)], fill=GOLD, width=1)
df = SANS(11)
dateline = "ONE DAY  \u00b7  30 STORIES  \u00b7  THIRTEEN MAIN  \u00b7  SEVENTEEN MORE INSIDE  \u00b7  ALL VERIFIED"
d.text(((W - df.getlength(dateline)) / 2, 124), dateline, font=df, fill=(170, 182, 200))

# ================= NUMBERS STRIP =================
NY, NH = 148, 62
d.rectangle([16, NY, W - 17, NY + NH], fill=(255, 252, 244), outline=NAVY, width=2)
nf = SANS_B(11)
d.text((28, NY + 5), "FRIDAY IN NUMBERS", font=nf, fill=RED)
numbers = [
    ("62", "killed in Papua unrest"),
    ("\u22126,000", "US jobs in November"),
    ("5", "killed in Sarov blast"),
    ("\u22122.37%", "Nasdaq on Friday"),
    ("27", "months Gonz\u00e1lez in exile"),
    ("3", "tankers hit in Hormuz*"),
]
cell_w = (W - 32) / 6
for i, (num, cap) in enumerate(numbers):
    cx = 16 + i * cell_w
    nfont = fit_size(SERIF_B, num, cell_w - 16, 26)
    d.text((cx + (cell_w - nfont.getlength(num)) / 2, NY + 20), num, font=nfont, fill=NAVY)
    cfont = SANS(10)
    for j, ln in enumerate(wrap(cfont, cap, cell_w - 14)):
        d.text((cx + (cell_w - cfont.getlength(ln)) / 2, NY + 46 + j * 12), ln, font=cfont, fill=INK)
    if i:
        d.line([(cx, NY + 22), (cx, NY + NH - 6)], fill=(200, 190, 170), width=1)

# ================= STORY SCENES =================
# Each scene function draws inside box (x, y, w, h) on the draw object.
SCENE_H = 80


def scene_kyiv(dr, x, y, w, h):
    # Night sky over Kyiv: dark blue, missile trails, explosions, rooftops.
    dr.rectangle([x, y, x + w, y + h], fill=(16, 26, 52))
    for sx, sy in [(18, 12), (60, 22), (120, 8), (200, 18), (260, 10), (300, 26)]:
        dr.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    dr.line([(x + 40, y + 70), (x + 130, y + 14)], fill=(255, 200, 90), width=3)
    dr.line([(x + 210, y + 72), (x + 270, y + 20)], fill=(255, 200, 90), width=3)
    for cx, cy, r in [(132, 16, 12), (272, 22, 10)]:
        dr.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=ORANGE)
        dr.ellipse([x + cx - r // 2, y + cy - r // 2, x + cx + r // 2, y + cy + r // 2], fill=(255, 220, 120))
    for bx, bw, bh in [(10, 46, 34), (66, 38, 26), (150, 52, 40), (220, 44, 30), (276, 40, 24)]:
        dr.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(38, 52, 86))
        for wy in range(y + h - bh + 5, y + h - 4, 9):
            dr.rectangle([x + bx + 6, wy, x + bx + 12, wy + 5], fill=(255, 210, 110))
    dr.rectangle([x, y + h - 4, x + w, y + h], fill=(10, 16, 34))


def scene_sarov(dr, x, y, w, h):
    # Industrial hall, blast cloud, fence, warning triangle.
    dr.rectangle([x, y, x + w, y + h], fill=SKY)
    dr.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 118, 105))
    dr.rectangle([x + 20, y + 34, x + 150, y + h - 26], fill=(150, 148, 138))
    dr.rectangle([x + 20, y + 28, x + 150, y + 34], fill=(90, 88, 80))
    for wx in range(34, 146, 22):
        dr.rectangle([x + wx, y + 44, x + wx + 12, y + 56], fill=(40, 60, 90))
    dr.rectangle([x + 168, y + 48, x + 180, y + h - 26], fill=(110, 108, 98))
    dr.rectangle([x + 168, y + 40, x + 180, y + 48], fill=(160, 44, 32))
    for cx, cy, r, col in [(205, 30, 20, ORANGE), (232, 18, 15, (255, 220, 120)), (255, 34, 12, (90, 90, 90))]:
        dr.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=col)
    dr.polygon([(x + 268, y + 12), (x + 292, y + 52), (x + 244, y + 52)], fill=(255, 210, 60), outline=INK)
    dr.text((x + 264, y + 30), "!", font=SANS_B(20), fill=INK)


def scene_saudi(dr, x, y, w, h):
    # Desert naval base at dusk: sand, sea strip, mast, tents, blast.
    dr.rectangle([x, y, x + w, y + h], fill=(235, 205, 150))
    dr.rectangle([x, y + 52, x + w, y + h], fill=SEA)
    dr.rectangle([x, y + 48, x + w, y + 52], fill=(210, 180, 120))
    dr.polygon([(x + 30, y + 50), (x + 60, y + 18), (x + 90, y + 50)], fill=(245, 240, 225))
    dr.polygon([(x + 110, y + 50), (x + 140, y + 22), (x + 170, y + 50)], fill=(235, 228, 205))
    dr.rectangle([x + 196, y + 14, x + 200, y + 52], fill=(70, 70, 70))
    dr.polygon([(x + 200, y + 14), (x + 224, y + 20), (x + 200, y + 27)], fill=GREEN)
    for cx, cy, r in [(252, 26, 16), (272, 14, 11)]:
        dr.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=ORANGE)
    dr.ellipse([x + 246, y + 20, x + 258, y + 32], fill=(255, 220, 120))
    dr.rectangle([x + 238, y + 44, x + 268, y + 52], fill=(60, 60, 60))


def scene_papua(dr, x, y, w, h):
    # Highland town: green hills, houses, smoke columns.
    dr.rectangle([x, y, x + w, y + h], fill=(190, 215, 235))
    dr.polygon([(x, y + h), (x + 90, y + 28), (x + 180, y + h)], fill=(70, 130, 80))
    dr.polygon([(x + 140, y + h), (x + 240, y + 34), (x + w, y + h)], fill=(56, 110, 70))
    for hx, hw in [(30, 44), (100, 40), (180, 46), (250, 40)]:
        dr.rectangle([x + hx, y + h - 26, x + hx + hw, y + h - 12], fill=(150, 90, 60))
        dr.polygon([(x + hx - 3, y + h - 26), (x + hx + hw // 2, y + h - 38), (x + hx + hw + 3, y + h - 26)], fill=RED_DK)
    for sx, sy, r in [(70, 22, 12), (150, 14, 15), (230, 20, 11)]:
        dr.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(120, 120, 120))
        dr.ellipse([x + sx - r // 2, y + sy - r - 6, x + sx + r // 2, y + sy + r - 6], fill=(150, 150, 150))


def scene_jobs(dr, x, y, w, h):
    # Jobs chart: bars falling below the zero line, red arrow down.
    dr.rectangle([x, y, x + w, y + h], fill=(255, 252, 244))
    dr.line([(x + 16, y + 34), (x + w - 16, y + 34)], fill=INK, width=2)
    bars = [(30, 14, GREEN), (70, 20, GREEN), (110, 10, GREEN), (150, 26, RED), (190, 30, RED), (230, 24, RED), (268, 34, RED)]
    for bx, bh, col in bars:
        dr.rectangle([x + bx, y + 34, x + bx + 26, y + 34 + bh], fill=col)
    dr.line([(x + 20, y + 10), (x + w - 20, y + 62)], fill=RED, width=4)
    dr.polygon([(x + w - 20, y + 62), (x + w - 34, y + 54), (x + w - 30, y + 70)], fill=RED)
    dr.text((x + 16, y + 66), "-6,000", font=SANS_B(13), fill=RED)


def scene_markets(dr, x, y, w, h):
    # Falling candlesticks and a chip.
    dr.rectangle([x, y, x + w, y + h], fill=NAVY)
    sticks = [(26, 18, 30, RED), (62, 26, 34, RED), (98, 34, 30, RED), (134, 44, 32, RED), (170, 52, 28, RED)]
    for sx, top, bh, col in sticks:
        dr.rectangle([x + sx, y + top, x + sx + 22, y + top + bh], fill=col)
        dr.line([(x + sx + 11, y + top - 8), (x + sx + 11, y + top + bh + 8)], fill=col, width=2)
    dr.rectangle([x + 210, y + 18, x + 262, y + 54], fill=(30, 30, 34), outline=GOLD, width=2)
    for px in range(222, 256, 10):
        dr.line([(x + px, y + 26), (x + px, y + 46)], fill=GOLD, width=2)
    dr.text((x + 212, y + 60), "NVDA -6.4%", font=SANS_B(12), fill=(255, 255, 255))


def scene_poland(dr, x, y, w, h):
    # Jets scramble: sky, two jets, drone dot, radar arcs.
    dr.rectangle([x, y, x + w, y + h], fill=SKY)
    for cx, cy in [(60, 60), (150, 66), (240, 58)]:
        dr.ellipse([x + cx - 26, y + cy - 8, x + cx + 26, y + cy + 8], fill=(255, 255, 255))
    for jx, jy in [(90, 26), (170, 18)]:
        dr.polygon([(x + jx, y + jy), (x + jx + 26, y + jy + 7), (x + jx, y + jy + 14)], fill=NAVY2)
        dr.polygon([(x + jx + 8, y + jy + 7), (x + jx + 16, y + jy - 6), (x + jx + 20, y + jy + 7)], fill=NAVY2)
    dr.ellipse([x + 258, y + 30, x + 264, y + 36], fill=INK)
    dr.line([(x + 246, y + 33), (x + 264, y + 33)], fill=INK, width=1)
    for r in (18, 30, 42):
        dr.arc([x + 268 - r, y + 40 - r, x + 268 + r, y + 40 + r], 200, 340, fill=RED, width=2)
    dr.rectangle([x, y + h - 6, x + w, y + h], fill=(70, 130, 80))


def scene_gonzalez(dr, x, y, w, h):
    # Plane landing, Venezuelan tricolour, crowd waving.
    dr.rectangle([x, y, x + w, y + h], fill=(200, 222, 240))
    dr.rectangle([x, y + 56, x + w, y + h], fill=(110, 110, 105))
    dr.line([(x, y + 62), (x + w, y + 62)], fill=(255, 255, 255), width=2)
    dr.ellipse([x + 60, y + 22, x + 210, y + 52], fill=(240, 240, 235))
    dr.polygon([(x + 200, y + 26), (x + 246, y + 30), (x + 200, y + 40)], fill=(240, 240, 235))
    dr.polygon([(x + 110, y + 22), (x + 130, y + 6), (x + 140, y + 22)], fill=(240, 240, 235))
    for wx in range(76, 196, 16):
        dr.rectangle([x + wx, y + 30, x + wx + 8, y + 36], fill=NAVY2)
    dr.rectangle([x + 250, y + 10, x + 296, y + 18], fill=(255, 204, 0))
    dr.rectangle([x + 250, y + 18, x + 296, y + 26], fill=(0, 56, 147))
    dr.rectangle([x + 250, y + 26, x + 296, y + 34], fill=(207, 20, 43))
    dr.rectangle([x + 294, y + 10, x + 296, y + 52], fill=(90, 70, 40))
    for px, py in [(30, 68), (48, 66), (270, 68), (288, 66)]:
        dr.ellipse([x + px, y + py, x + px + 7, y + py + 7], fill=(180, 120, 80))
        dr.rectangle([x + px, y + py + 7, x + px + 7, y + h], fill=NAVY)


def scene_hormuz(dr, x, y, w, h):
    # Strait of Hormuz: sea, three tankers, mine, fire on one.
    dr.rectangle([x, y, x + w, y + h], fill=SEA)
    dr.rectangle([x, y, x + w, y + 16], fill=(235, 220, 180))
    for tx, tw, onfire in [(20, 78, False), (120, 84, True), (228, 70, False)]:
        dr.rectangle([x + tx, y + 34, x + tx + tw, y + 56], fill=(120, 40, 40))
        dr.rectangle([x + tx + 8, y + 24, x + tx + 22, y + 34], fill=(200, 200, 190))
        dr.rectangle([x + tx + tw - 22, y + 26, x + tx + tw - 8, y + 34], fill=(200, 200, 190))
        if onfire:
            dr.ellipse([x + tx + 24, y + 2, x + tx + 52, y + 26], fill=ORANGE)
            dr.ellipse([x + tx + 32, y + 10, x + tx + 48, y + 26], fill=(255, 220, 120))
    dr.ellipse([x + 288, y + 60, x + 300, y + 72], fill=INK)
    for dx, dy in [(292, 54), (286, 62), (298, 62), (292, 70)]:
        dr.line([(x + 294, y + 66), (x + dx, y + dy)], fill=INK, width=2)
    for wx in range(0, w, 26):
        dr.arc([x + wx, y + 58, x + wx + 22, y + 70], 0, 180, fill=(255, 255, 255), width=2)


def scene_transcript(dr, x, y, w, h):
    # Two phones with a fake call transcript, big red FAKE stamp.
    dr.rectangle([x, y, x + w, y + h], fill=(238, 238, 232))
    for px in (30, 150):
        dr.rectangle([x + px, y + 10, x + px + 110, y + h - 12], fill=(255, 255, 255), outline=INK, width=2)
        dr.rectangle([x + px, y + 10, x + px + 110, y + 26], fill=NAVY)
        for ly in range(34, 62, 8):
            dr.line([(x + px + 8, y + ly), (x + px + 102, y + ly)], fill=(180, 180, 170), width=2)
    dr.text((x + 96, y + 30), "\u2194", font=SANS_B(22), fill=RED)
    dr.rectangle([x + 66, y + 46, x + 244, y + 68], outline=RED, width=3)
    dr.text((x + 88, y + 50), "FAKE", font=SANS_B(16), fill=RED)


def scene_manila(dr, x, y, w, h):
    # Court building with columns, gavel, flag.
    dr.rectangle([x, y, x + w, y + h], fill=SKY)
    dr.polygon([(x + 60, y + 12), (x + 250, y + 12), (x + 280, y + 30), (x + 30, y + 30)], fill=(240, 238, 230))
    for cx in (70, 120, 170, 220):
        dr.rectangle([x + cx, y + 30, x + cx + 14, y + h - 14], fill=(250, 248, 240))
    dr.rectangle([x + 30, y + h - 14, x + 280, y + h], fill=(200, 195, 185))
    dr.rectangle([x + 262, y + 40, x + 292, y + 52], fill=(40, 90, 160))
    dr.rectangle([x + 290, y + 40, x + 292, y + h - 14], fill=(90, 70, 40))
    dr.rectangle([x + 8, y + 52, x + 48, y + 60], fill=(120, 80, 40))
    dr.rectangle([x + 24, y + 60, x + 32, y + 70], fill=(120, 80, 40))


def scene_beirut(dr, x, y, w, h):
    # Blocked road: barricade, flags, crowd, city behind.
    dr.rectangle([x, y, x + w, y + h], fill=(205, 220, 235))
    for bx, bw, bh in [(20, 40, 30), (90, 46, 36), (180, 40, 28), (250, 44, 32)]:
        dr.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(120, 120, 115))
        for wy in range(y + h - bh + 4, y + h - 3, 8):
            dr.rectangle([x + bx + 5, wy, x + bx + 10, wy + 4], fill=(255, 210, 110))
    dr.rectangle([x + 130, y + 30, x + 138, y + h - 36], fill=(90, 70, 40))
    dr.rectangle([x + 138, y + 30, x + 172, y + 46], fill=RED)
    dr.rectangle([x + 138, y + 46, x + 172, y + 52], fill=(255, 255, 255))
    dr.rectangle([x, y + h - 8, x + w, y + h], fill=(70, 70, 70))
    dr.line([(x, y + h - 8), (x + w, y + h - 8)], fill=(255, 255, 255), width=2)


def scene_storm(dr, x, y, w, h):
    # Storm: dark clouds, rain, flooded road, stranded car.
    dr.rectangle([x, y, x + w, y + h], fill=(90, 105, 125))
    for cx, cy, r in [(70, 18, 22), (150, 12, 26), (230, 18, 22)]:
        dr.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(60, 70, 85))
    for rx in range(10, w, 24):
        dr.line([(x + rx, y + 44), (x + rx - 6, y + 56)], fill=(200, 215, 235), width=2)
    dr.rectangle([x, y + 56, x + w, y + h], fill=(70, 110, 140))
    dr.rectangle([x + 100, y + 58, x + 200, y + 70], fill=(180, 60, 50))
    dr.rectangle([x + 120, y + 48, x + 180, y + 58], fill=(200, 80, 60))
    dr.ellipse([x + 116, y + 68, x + 130, y + 78], fill=INK)
    dr.ellipse([x + 174, y + 68, x + 188, y + 78], fill=INK)
    for wx in range(0, w, 30):
        dr.arc([x + wx, y + 70, x + wx + 24, y + 80], 0, 180, fill=(255, 255, 255), width=2)


SCENES = {
    1: scene_kyiv, 2: scene_sarov, 3: scene_saudi, 4: scene_papua,
    5: scene_jobs, 6: scene_markets, 7: scene_poland, 8: scene_gonzalez,
    9: scene_hormuz, 10: scene_transcript, 11: scene_manila, 12: scene_beirut,
    13: scene_storm,
}


def draw_scene(n, x, y, w, h):
    """Render scene n into a temp image at SCENE_H and paste scaled to (w, h)."""
    tmp = Image.new("RGB", (w, SCENE_H))
    tdr = ImageDraw.Draw(tmp)
    SCENES[n](tdr, 0, 0, w, SCENE_H)
    if h != SCENE_H:
        tmp = tmp.resize((w, h), Image.LANCZOS)
    img.paste(tmp, (x, y))

# ================= STORY DATA =================
# (label, headline, body, why, source, badge)
STORIES = {
    1: ("UKRAINE \u00b7 WAR", "Kyiv hit again as missiles fall on Friday night",
        "Russian ballistic missiles hit Kyiv on Friday evening, killing 2 and "
        "wounding 12. It was the third straight day of strikes on the capital.",
        "France seeks an emergency UN Security Council session after the Austrian "
        "and Dutch embassies were damaged.",
        "Reuters / UATV", "CONFIRMED"),
    2: ("RUSSIA \u00b7 DISASTER", "Blast kills 5 at nuclear arms centre",
        "An explosion and fire at Russia's main nuclear weapons research centre "
        "in Sarov killed five people. Officials say it was a conventional-weapons "
        "shop and no radiation was released.",
        "The closed city of Sarov has built nuclear arms since 1946.",
        "AP / Reuters", "REPORTED"),
    3: ("MIDDLE EAST \u00b7 WAR", "Syria's navy chief killed at Saudi base",
        "Four Syrian officers, including navy commander Mohammad al-Saud, were "
        "killed on Thursday at a Saudi naval base. Riyadh and Damascus call it a "
        "training accident; officials tell AP it was a Houthi strike.",
        "First confirmation of Syrian troops stationed in Saudi Arabia.",
        "AP", "REPORTED"),
    4: ("INDONESIA \u00b7 UNREST", "Papua unrest toll rises to 62",
        "Police: 62 killed, 69 hurt, 11,111 displaced in Papua unrest. "
        "Wamena worst: 39 dead.",
        "Kendari hoax blamed for the violence.",
        "AP / police", "CONFIRMED"),
    5: ("USA \u00b7 JOBS", "US sheds 6,000 jobs in November",
        "Payrolls fell 6,000 vs 90,000 expected; jobless rate 4.0% as "
        "178,000 left the workforce.",
        "Weak data a week before the Fed meets.",
        "BLS / Reuters", "OFFICIAL"),
    6: ("USA \u00b7 MARKETS", "Stocks slide as Nvidia delays filing",
        "S&P \u22121.47%, Nasdaq \u22122.37% Friday; chips \u22126.4% after Nvidia "
        "delayed its filing.",
        "The Dow lost 0.77% to 50,761.",
        "Reuters", "REPORTED"),
    7: ("EUROPE \u00b7 SECURITY", "Russian drone enters Polish airspace",
        "Polish and Swedish jets scrambled as a Russian drone briefly entered "
        "Polish airspace. It was not shot down.",
        "NATO debates intercepting missiles.",
        "Defence24 / TVP", "REPORTED"),
    8: ("VENEZUELA \u00b7 POLITICS", "Gonz\u00e1lez returns after 27 months in exile",
        "Seen as the winner of Venezuela's last election, he returned after "
        "27 months in Spain, pressing for a vote date.",
        "First time home since fleeing arrest.",
        "NPR", "REPORTED"),
    9: ("IRAN \u00b7 ENERGY", "Iran says 3 tankers hit mines in Hormuz",
        "IRGC Navy: three tankers caught fire on mines in the Strait of Hormuz. "
        "Tehran hosted a summit to defy the US blockade.",
        "A vital oil artery under strain.",
        "AP", "REPORTED"),
    10: ("EUROPE \u00b7 DIPLOMACY", "Kremlin reads out 'fake' Macron\u2013Burnham call",
        "Moscow pushed a bogus Burnham\u2013Macron call transcript \u2014 London and "
        "Paris call it fake. Russia summoned both envoys.",
        "Bogus plot to blockade Kaliningrad.",
        "AP / Just Security", "REPORTED"),
    11: ("PHILIPPINES \u00b7 POLITICS", "Vice president testifies at impeachment trial",
        "Philippine Vice President Sara Duterte testified in her impeachment trial "
        "on a charge of having unexplained wealth.",
        "A sitting VP on the stand.",
        "AP", "REPORTED"),
    12: ("LEBANON \u00b7 UNREST", "Hezbollah supporters block Beirut roads",
        "Hezbollah supporters blocked roads in Beirut as tensions rose over a "
        "weapons case.",
        "Street pressure over disarmament.",
        "AP", "REPORTED"),
    13: ("USA \u00b7 WEATHER", "Storm kills 3 in California and Mexico",
        "A storm that drenched Southern California and battered Tijuana killed at "
        "least 3 people, stranded cars in floodwater and closed a border crossing.",
        "Mud, rescues and a closed crossing.",
        "AP", "CONFIRMED"),
}

# ================= BIG STORIES 1-3 =================
BIG_Y = 218
BIG_H = 244
BIG_W = 318
GAP = 10
for idx, n in enumerate((1, 2, 3)):
    x = 16 + idx * (BIG_W + GAP)
    label, headline, body, why, source, bdg = STORIES[n]
    # scene
    draw_scene(n, x, BIG_Y, BIG_W, 80)
    d.rectangle([x, BIG_Y, x + BIG_W - 1, BIG_Y + 79], outline=INK, width=1)
    num_badge(d, x + 16, BIG_Y + 16, n)
    y = BIG_Y + 88
    d.text((x, y), label, font=SANS_B(11), fill=RED)
    y += 14
    y = draw_wrapped(d, x, y, LSERIF_B(19), headline, BIG_W, INK, leading=21, max_lines=2)
    y += 3
    y = draw_wrapped(d, x, y, SANS(12), body, BIG_W, (50, 50, 48), leading=13, max_lines=4)
    y += 3
    d.text((x, y), "WHY IT MATTERS", font=SANS_B(10), fill=(140, 110, 20))
    y += 13
    y = draw_wrapped(d, x, y, SANS_I(11), why, BIG_W, (70, 70, 66), leading=12, max_lines=2)
    # source + badge pinned at bottom of block
    sy = BIG_Y + BIG_H - 15
    d.text((x, sy), "Source: " + source, font=SANS(10), fill=GREY)
    badge(d, x + BIG_W - 86, sy - 2, bdg)
    if idx < 2:
        d.line([(x + BIG_W + 5, BIG_Y), (x + BIG_W + 5, BIG_Y + BIG_H)], fill=(200, 190, 170), width=1)

# ================= GRID STORIES 4-13 =================
GRID_Y = 470
GRID_W = 186
GRID_H = 142
GRID_GAP = 9
for row in range(2):
    for col in range(5):
        n = 4 + row * 5 + col
        x = 16 + col * (GRID_W + GRID_GAP)
        y0 = GRID_Y + row * (GRID_H + 8)
        label, headline, body, why, source, bdg = STORIES[n]
        draw_scene(n, x, y0, GRID_W, 38)
        d.rectangle([x, y0, x + GRID_W - 1, y0 + 37], outline=INK, width=1)
        num_badge(d, x + 13, y0 + 14, n, r=11)
        y = y0 + 43
        d.text((x, y), label, font=SANS_B(9), fill=RED)
        y += 11
        y = draw_wrapped(d, x, y, LSERIF_B(13), headline, GRID_W, INK, leading=13, max_lines=2)
        y += 1
        y = draw_wrapped(d, x, y, SANS(11), body, GRID_W, (50, 50, 48), leading=11, max_lines=3)
        y += 2
        why_txt = "WHY: " + why
        wf = fit_size(SANS_I, why_txt, GRID_W, 10, 8)
        while wf.getlength(why_txt) > GRID_W and len(why_txt) > 4:
            why_txt = why_txt[:-4] + "\u2026"
        d.text((x, y), why_txt, font=wf, fill=(70, 70, 66))
        sy = y0 + GRID_H - 11
        d.text((x, sy), "Source: " + source, font=SANS(9), fill=GREY)
        badge(d, x + GRID_W - 62, sy - 2, bdg)

# ================= MAP + LEGEND =================
MAP_Y = 770
MAP_H = 96
d.rectangle([16, MAP_Y, W - 17, MAP_Y + MAP_H], fill=(255, 252, 244), outline=NAVY, width=2)
d.text((28, MAP_Y + 5), "WHERE IT HAPPENED", font=SANS_B(12), fill=NAVY)
d.text((648, MAP_Y + 5), "PINS 1\u201313 \u2014 THE MAIN STORIES", font=SANS_B(11), fill=NAVY)

# --- world map: simplified coastlines (equirectangular, lon -170..190, lat -56..82) ---
MX, MY, MW, MH = 28, MAP_Y + 20, 600, 70


def proj(lon, lat):
    px = MX + (lon + 170) / 360.0 * MW
    py = MY + (82 - lat) / 138.0 * MH
    return (px, py)


d.rectangle([MX, MY, MX + MW, MY + MH], fill=(196, 222, 238))
CONTINENTS = [
    # North America
    [(-168, 66), (-156, 58), (-145, 60), (-132, 56), (-125, 48), (-122, 37),
     (-114, 30), (-106, 22), (-97, 17), (-90, 14), (-83, 9), (-79, 8),
     (-85, 12), (-90, 17), (-95, 19), (-97, 25), (-92, 29), (-85, 30),
     (-81, 26), (-80, 32), (-75, 37), (-71, 41), (-67, 44), (-60, 46),
     (-53, 48), (-56, 52), (-62, 56), (-68, 60), (-78, 62), (-88, 65),
     (-100, 68), (-112, 69), (-126, 70), (-140, 70), (-154, 71), (-166, 68)],
    # South America
    [(-79, 9), (-75, 10), (-70, 11), (-62, 9), (-54, 6), (-50, 0),
     (-42, -4), (-36, -8), (-39, -16), (-42, -23), (-49, -28), (-56, -36),
     (-62, -41), (-67, -49), (-70, -53), (-74, -50), (-73, -40), (-72, -30),
     (-70, -20), (-76, -14), (-80, -5), (-80, 2), (-79, 6)],
    # Africa
    [(-17, 16), (-15, 23), (-9, 30), (-2, 35), (7, 37), (13, 33),
     (22, 32), (30, 31), (35, 27), (39, 17), (44, 11), (51, 11),
     (48, 1), (41, -4), (39, -13), (35, -22), (29, -31), (20, -35),
     (16, -30), (13, -21), (12, -12), (9, -2), (4, 5), (-5, 5),
     (-11, 8), (-15, 11)],
    # Eurasia
    [(-10, 37), (-9, 43), (-2, 47), (1, 50), (6, 54), (9, 58),
     (13, 56), (19, 55), (23, 58), (18, 62), (11, 64), (17, 69),
     (26, 71), (35, 68), (45, 68), (56, 69), (66, 70), (75, 73),
     (86, 74), (97, 74), (108, 74), (120, 73), (132, 72), (144, 72),
     (156, 70), (167, 67), (178, 65), (170, 61), (160, 56), (155, 50),
     (142, 47), (138, 39), (131, 33), (126, 37), (122, 39), (120, 31),
     (114, 22), (108, 17), (104, 8), (99, 9), (94, 16), (90, 22),
     (86, 20), (81, 14), (77, 8), (74, 15), (70, 22), (64, 25),
     (58, 25), (55, 17), (50, 14), (44, 13), (40, 18), (37, 24),
     (35, 30), (34, 36), (29, 36), (24, 39), (20, 41), (14, 44),
     (8, 44), (3, 43), (-1, 39), (-6, 36), (-9, 37)],
    # Australia
    [(114, -22), (120, -19), (125, -14), (132, -12), (140, -11), (146, -16),
     (150, -22), (153, -27), (152, -33), (148, -38), (141, -38), (134, -33),
     (129, -32), (124, -33), (118, -35), (113, -25), (113, -22)],
]
ISLANDS = [
    # Greenland
    [(-55, 61), (-51, 66), (-56, 72), (-52, 78), (-42, 81), (-31, 82),
     (-22, 77), (-24, 70), (-32, 66), (-44, 62)],
    # Madagascar
    [(44, -16), (48, -15), (50, -18), (48, -23), (44, -25), (43, -20)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 54), (1, 51)],
    # Iceland
    [(-22, 64), (-17, 63), (-14, 65), (-18, 66), (-21, 66)],
    # Japan
    [(130, 31), (134, 34), (138, 36), (141, 40), (144, 43), (142, 41),
     (139, 37), (134, 34), (131, 32)],
    # Sumatra, Borneo, New Guinea, Java
    [(95, 5), (100, 2), (104, -2), (106, -6), (102, -4), (97, 0)],
    [(109, 1), (114, 4), (118, 1), (116, -3), (111, -3), (109, 0)],
    [(131, -1), (137, -2), (142, -5), (147, -8), (143, -8), (136, -4), (132, -2)],
    [(105, -6), (110, -7), (114, -8), (110, -6)],
    # New Zealand
    [(167, -45), (171, -42), (175, -39), (177, -38), (174, -41), (169, -45)],
]
for poly in CONTINENTS + ISLANDS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=SAND, outline=(150, 140, 115))

PINS = [
    (1, 30.5, 50.4, 0, -22), (2, 43.3, 54.9, 0, -13), (3, 43, 17, 22, -16),
    (4, 138.9, -4.1, 0, -13), (5, -77, 38.9, -16, -8), (6, -74, 40.7, 16, -10),
    (7, 22, 50, 0, -13), (8, -66.9, 10.5, 0, 10), (9, 56.5, 26.5, 22, 14),
    (10, 2, 49, -26, -6), (11, 121, 14.6, 0, -13), (12, 35.5, 33.9, -26, 4),
    (13, -117.2, 32.7, 14, -9),
]
for n, lon, lat, dx, dy in PINS:
    px, py = proj(lon, lat)
    num_badge(d, px + dx, py + dy, n, r=9)

# pin legend, two columns
LEGEND = [
    "1 Kyiv, Ukraine", "2 Sarov, Russia", "3 Saudi base, S. Arabia", "4 Papua, Indonesia",
    "5 Washington DC", "6 New York", "7 Poland",
    "8 Caracas, Venezuela", "9 Strait of Hormuz", "10 London\u2013Paris", "11 Manila",
    "12 Beirut, Lebanon", "13 S. California",
]
lf = SANS(10)
for i, item in enumerate(LEGEND):
    lx = 648 + (i // 7) * 180
    ly = MAP_Y + 22 + (i % 7) * 10
    d.text((lx, ly), item, font=lf, fill=INK)

# ================= ALSO ON FRIDAY \u2014 17 MORE =================
ALSO_Y = 874
d.text((16, ALSO_Y), "ALSO ON FRIDAY \u2014 17 MORE", font=SANS_B(12), fill=RED)
ALSO = [
    "EU said to release \u20ac1.79bn for Ukraine defence",
    "Ukraine strikes Kalekino oil station in Tatarstan",
    "Nobel Peace Prize committee head denied 2nd term (AP)",
    "Italy hit by nationwide strike",
    "Congo rebel violence rages a year after Trump said he ended it (AP)",
    "Six who died in Paris 'human zoo' head home after 134 years (AP)",
    "El Salvador's economy takes off after gang crackdown; many left behind (AP)",
    "Trump\u2013Putin diesel deal dead as tanker turns back to Europe (Reuters)",
    "TikTok removes migration posts at Senegal police request (Reuters)",
    "Poverty in France hits record: 5.6m people (AP)",
    "Mexico's tech exports surge (Semafor)",
    "Cubans scavenge goods from sunken Halima cargo ship (AP)",
    "In Nazareth, Christians prepare for Christmas, hope for a new government (AP)",
    "Volunteering in US hits 24-year high: 31% of Americans (AmeriCorps)",
    "Rubio: Russia not serious about a Ukraine peace deal (WSJ)",
    "OSCE ministerial ends amid divisions",
    "Coalition partners urge an energy truce for Ukraine in Berlin",
]
af = SANS(10)
COLS = [ALSO[0:8], ALSO[8:13], ALSO[13:17]]
for ci, col in enumerate(COLS):
    cx = 16 + ci * 332
    cy = ALSO_Y + 18
    for item in col:
        cy = draw_wrapped(d, cx, cy, af, "\u2022  " + item, 304, INK, leading=11)
        cy += 0

# ================= FOOTER =================
FY = 997
d.rectangle([16, FY, W - 17, FY + 20], fill=RED)
ff = fit_size(SANS_B, "NOT 4 DECEMBER, LEFT OUT: Nepal flood dead declared 3 Dec \u00b7 "
                      "Epstein files bill passed US Senate 3 Dec \u00b7 Kim's China visit ended 3 Dec \u00b7 "
                      "Europa Clipper Earth flyby 3 Dec", W - 48, 11, 9)
leftout = ("NOT 4 DECEMBER, LEFT OUT: Nepal flood dead declared 3 Dec \u00b7 "
           "Epstein files bill passed US Senate 3 Dec \u00b7 Kim's China visit ended 3 Dec \u00b7 "
           "Europa Clipper Earth flyby 3 Dec")
d.text(((W - ff.getlength(leftout)) / 2, FY + 1), leftout, font=ff, fill=(255, 255, 255))
fn = SANS(9)
foot = ("Every story above happened or was first reported on Friday 4 December 2026. "
        "Scenes are illustrations drawn for this page, not photographs. *Hormuz tankers: IRGC claim. Sources named on each story.")
d.text(((W - fn.getlength(foot)) / 2, FY + 11), foot, font=fn, fill=(235, 225, 215))

img.save(OUT, format="PNG", optimize=False)
print("saved", OUT, img.size)
