#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world
news of Thursday 26 November 2026. Everything is drawn from scratch with
PIL shapes and DejaVu fonts. No photos, no copied artwork.

Run: python3 draw_entry.py  (writes entry.png next to this script)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (246, 241, 231)
CARD = (255, 253, 246)
INK = (25, 25, 25)
RED = (179, 38, 30)
BLUE = (31, 78, 121)
GREY = (110, 110, 105)
ORANGE = (224, 110, 20)
YELLOW = (240, 180, 20)
GREEN = (46, 125, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = font("DejaVuSerif-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 40)
F_SUB = font("DejaVuSans.ttf", 24)
F_KICK = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_FACT = font("DejaVuSans.ttf", 21)
F_FOOT = font("DejaVuSans.ttf", 19)
F_BIG = font("DejaVuSans-Bold.ttf", 44)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r1, r2, points, fill):
    import math
    pts = []
    for i in range(points * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def flame(d, cx, base, w, h):
    """A simple flame: outer orange teardrop, inner yellow flame."""
    d.polygon(
        [
            (cx, base - h),
            (cx + w * 0.42, base - h * 0.55),
            (cx + w * 0.5, base - h * 0.15),
            (cx + w * 0.28, base),
            (cx - w * 0.28, base),
            (cx - w * 0.5, base - h * 0.15),
            (cx - w * 0.42, base - h * 0.55),
        ],
        fill=ORANGE,
    )
    d.polygon(
        [
            (cx, base - h * 0.62),
            (cx + w * 0.22, base - h * 0.3),
            (cx + w * 0.16, base),
            (cx - w * 0.16, base),
            (cx - w * 0.22, base - h * 0.3),
        ],
        fill=YELLOW,
    )


def draw_pic(d, kind, x, y, w, h):
    """Draw the pictogram for one story inside box (x, y, w, h)."""
    cx = x + w // 2
    mid = y + h // 2
    if kind == "tariffs":
        base = y + h - 18
        bars = [(BLUE, 52), (RED, 86), (GREY, 122)]
        bw, gap = 26, 10
        bx = cx - (3 * bw + 2 * gap) // 2
        for i, (col, bh) in enumerate(bars):
            d.rectangle(
                [bx + i * (bw + gap), base - bh, bx + i * (bw + gap) + bw, base],
                fill=col,
            )
        d.text((cx, y + 8), "%", font=F_BIG, fill=INK, anchor="ma")
        d.line([bx - 6, base, bx + 3 * bw + 2 * gap + 6, base], fill=INK, width=3)
    elif kind == "cairo":
        # smoke puffs
        for sx, sy, sr in [(cx - 26, y + 26, 14), (cx + 8, y + 14, 17), (cx + 30, y + 30, 12)]:
            d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=GREY)
        flame(d, cx, y + h - 46, 64, 92)
        # tanker truck silhouette
        ty = y + h - 44
        d.rectangle([x + 8, ty, x + w - 8, ty + 26], fill=INK)
        d.rectangle([x + w - 34, ty - 14, x + w - 8, ty + 26], fill=INK)
        for wx in (x + 26, x + w - 22):
            d.ellipse([wx - 8, ty + 18, wx + 8, ty + 34], fill=INK)
    elif kind == "kyiv":
        base = y + h - 16
        d.rectangle([x + 10, base - 118, x + 48, base], fill=(120, 120, 118))
        d.rectangle([x + 54, base - 88, x + 92, base], fill=(150, 150, 148))
        d.rectangle([x + 98, base - 140, x + 128, base], fill=(90, 90, 88))
        for bx in (x + 18, x + 34):
            for by in range(base - 108, base - 8, 22):
                d.rectangle([bx, by, bx + 8, by + 10], fill=YELLOW)
        starburst(d, x + 106, base - 128, 30, 14, 8, YELLOW)
        starburst(d, x + 106, base - 128, 16, 8, 8, ORANGE)
    elif kind == "bogor":
        # mine shaft: brown trapezoid going down
        d.polygon(
            [(x + 18, y + 10), (x + w - 18, y + 10), (x + w - 34, y + h - 30), (x + 34, y + h - 30)],
            fill=(122, 84, 52),
        )
        d.polygon(
            [(x + 34, y + 10), (x + w - 34, y + 10), (x + w - 44, y + h - 30), (x + 44, y + h - 30)],
            fill=(60, 40, 26),
        )
        # water waves
        for wy in (y + h - 66, y + h - 48):
            for k in range(3):
                wx = x + 22 + k * 32
                d.arc([wx, wy, wx + 30, wy + 18], 0, 180, fill=(30, 120, 200), width=4)
        # miner helmet
        d.pieslice([cx - 26, mid - 46, cx + 26, mid + 6], 180, 360, fill=YELLOW)
        d.rectangle([cx - 32, mid - 2, cx + 32, mid + 4], fill=YELLOW)
    elif kind == "uk":
        ox, oy = x + 14, y + h - 30
        d.line([ox, y + 16, ox, oy], fill=INK, width=3)
        d.line([ox, oy, x + w - 10, oy], fill=INK, width=3)
        pts = [(ox + 6, y + 26), (ox + 34, y + 52), (ox + 62, y + 66), (ox + 92, y + 104)]
        d.line(pts, fill=RED, width=5, joint="curve")
        d.polygon(
            [(ox + 92, y + 104), (ox + 74, y + 96), (ox + 78, y + 116)],
            fill=RED,
        )
        d.text((cx, y + h - 26), "77,000", font=font("DejaVuSans-Bold.ttf", 24),
               fill=INK, anchor="ma")
    elif kind == "macys":
        # balloon
        d.ellipse([cx - 34, y + 12, cx + 34, y + 92], fill=(70, 130, 200))
        d.polygon([(cx - 10, y + 92), (cx + 10, y + 92), (cx, y + 106)], fill=(70, 130, 200))
        d.line([cx, y + 106, cx, y + 128], fill=INK, width=2)
        # rain cloud
        for sx, sy, sr in [(x + 22, y + h - 52, 16), (x + 44, y + h - 62, 20), (x + 68, y + h - 52, 16)]:
            d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=GREY)
        d.rectangle([x + 22, y + h - 52, x + 84, y + h - 40], fill=GREY)
        for dx in (x + 30, x + 52, x + 74):
            d.line([dx, y + h - 32, dx - 4, y + h - 16], fill=BLUE, width=4)


STORIES = [
    ("TRADE — UNITED STATES", "US proposes tariffs on 14 partners",
     "China faces up to 20% under a deal, 40% without; Vietnam up to 35%. Hearing 25 Jan.",
     "tariffs"),
    ("EGYPT — DISASTER", "Fuel tanker fire kills 31 in Cairo",
     "Tanker overturned on the Ring Road overnight; 21 hurt, 27 vehicles charred.",
     "cairo"),
    ("UKRAINE — WAR", "Missiles hit Kyiv mall; 7 hurt",
     "Overnight ballistic strikes hit a shopping centre in Desnianskyi; two seriously hurt.",
     "kyiv"),
    ("INDONESIA — DISASTER", "13 dead, 13 missing in Bogor mine flood",
     "Rain flooded an illegal gold mine 100 m deep; more rain halted the rescue.",
     "bogor"),
    ("BRITAIN — MIGRATION", "UK net migration falls to 77,000",
     "Lowest since 1997 outside Covid; down from 204,000 a year earlier. (ONS)",
     "uk"),
    ("UNITED STATES — WEATHER", "Macy's parade postponed by storm",
     "100th parade moved to Sat 28 Nov — the first weather postponement in its history.",
     "macys"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=F_SERIF, fill=INK, anchor="ma")
    d.text((W // 2, 96), "THURSDAY 26 NOVEMBER 2026", font=F_DATE, fill=RED, anchor="ma")
    d.text((W // 2, 152), "Six stories that defined the day — as reported",
           font=F_SUB, fill=INK, anchor="ma")
    d.line([24, 192, W - 24, 192], fill=INK, width=4)
    d.line([24, 198, W - 24, 198], fill=INK, width=1)

    # Story grid: 2 columns x 3 rows
    px, py = 24, 208
    pw, ph = 480, 236
    gx, gy = 16, 12
    for i, (kicker, head, fact, kind) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = px + col * (pw + gx)
        y0 = py + row * (ph + gy)
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=CARD, outline=INK, width=2)
        draw_pic(d, kind, x0 + 10, y0 + 12, 128, ph - 24)
        tx = x0 + 150
        tw = pw - 162
        d.text((tx, y0 + 16), kicker, font=F_KICK, fill=RED)
        lines = wrap(d, head, F_HEAD, tw)[:2]
        yy = y0 + 44
        for ln in lines:
            d.text((tx, yy), ln, font=F_HEAD, fill=INK)
            yy += 32
        flines = wrap(d, fact, F_FACT, tw)[:3]
        yy += 6
        for ln in flines:
            d.text((tx, yy), ln, font=F_FACT, fill=(50, 50, 48))
            yy += 26

    # Footer
    d.line([24, 952, W - 24, 952], fill=INK, width=2)
    d.text((W // 2, 962),
           "Sources: Reuters, USTR, ONS, BBC — full list in stories.md",
           font=F_FOOT, fill=INK, anchor="ma")
    d.text((W // 2, 986), "Drawn for the make.fun bounty news-image-20261126",
           font=F_FOOT, fill=GREY, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
