#!/usr/bin/env python3
"""NEWS-04 R2 front page: Friday 4 December 2026 world news in one image.

Audit-driven rebuild (4 Dec 19:45 audit): winners lead with Kyiv's Day of
Mourning, Kim's dawn return and the Hormuz mine claim, carry a numbers strip
plus a day-in-UTC timeline, 13 drawn scenes, a pinned map and a date-check
strip, ~30 stories every one dated Friday. Our R1 led with Thursday's Bitcoin
crash and pictured only 6 stories; this rebuild fixes the dating, the leads
and the pictured count. Composition (wide lead + stacked secondaries) differs
from the top entries' symmetric three-lead grid.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
NAVY = (13, 32, 54)
NAVY2 = (20, 44, 72)
CREAM = (248, 243, 231)
PAPER = (255, 253, 247)
INK = (26, 26, 26)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
RULE = (190, 180, 158)

FDIR = "/usr/share/fonts/truetype"
def F(name, size):
    return ImageFont.truetype(f"{FDIR}/{name}", size)

SERIF_B = "liberation/LiberationSerif-Bold.ttf"
SERIF_I = "liberation/LiberationSerif-Italic.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SANS_I = "liberation/LiberationSans-Italic.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def chip(x, y, label, kind):
    colors = {
        "CONFIRMED": (22, 122, 63), "OFFICIAL": (31, 95, 160),
        "REPORTED": (199, 110, 20), "CLAIM": (178, 34, 34),
        "TODAY": (107, 63, 160), "FORECAST": (15, 118, 110),
    }
    f = F(SANS_B, 9)
    w_ = d.textlength(label, font=f) + 12
    c = colors.get(kind, GREY)
    d.rounded_rectangle([x, y, x + w_, y + 15], 7, fill=c)
    d.text((x + w_ / 2, y + 7.5), label, font=f, fill=(255, 255, 255), anchor="mm")
    return w_

def pin(x, y, n):
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x, y), str(n), font=F(SANS_B, 10), fill=(255, 255, 255), anchor="mm")

# ---------------------------------------------------------------- scenes
def scene_kyiv(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(30, 40, 66))
    d.ellipse([x + w_ * 0.76, y + h_ * 0.06, x + w_ * 0.90, y + h_ * 0.34], fill=(240, 200, 110))
    # skyline
    for bx, bh, bw in [(0.03, 0.42, 0.09), (0.14, 0.58, 0.10), (0.26, 0.38, 0.08), (0.36, 0.64, 0.11),
                       (0.50, 0.44, 0.09), (0.61, 0.56, 0.10), (0.74, 0.40, 0.08), (0.85, 0.50, 0.10)]:
        d.rectangle([x + w_ * bx, y + h_ * (0.80 - bh), x + w_ * bx + w_ * bw, y + h_ * 0.80], fill=(16, 22, 40))
        for wy in range(3):
            for wx in range(2):
                if (wy + wx + int(bx * 100)) % 3:
                    d.rectangle([x + w_ * bx + 5 + wx * 12, y + h_ * (0.80 - bh) + 6 + wy * 13,
                                 x + w_ * bx + 10 + wx * 12, y + h_ * (0.80 - bh) + 11 + wy * 13], fill=(240, 205, 110))
    # damaged block with smoke
    d.ellipse([x + w_ * 0.40, y + h_ * 0.02, x + w_ * 0.52, y + h_ * 0.20], fill=(80, 80, 88))
    d.ellipse([x + w_ * 0.46, y + h_ * 0.10, x + w_ * 0.56, y + h_ * 0.24], fill=(100, 100, 108))
    # flag at half-mast
    fx = x + w_ * 0.665
    d.line([fx, y + h_ * 0.14, fx, y + h_ * 0.80], fill=(200, 200, 205), width=3)
    d.rectangle([fx, y + h_ * 0.34, fx + w_ * 0.07, y + h_ * 0.44], fill=(60, 120, 190))
    d.rectangle([fx, y + h_ * 0.44, fx + w_ * 0.07, y + h_ * 0.54], fill=(240, 200, 60))
    # candles row
    d.rectangle([x, y + h_ * 0.80, x + w_, y + h_], fill=(22, 26, 38))
    for i in range(14):
        cx = x + w_ * 0.05 + i * w_ * 0.066
        d.rectangle([cx, y + h_ * 0.88, cx + 4, y + h_ * 0.97], fill=(235, 230, 215))
        d.ellipse([cx - 1, y + h_ * 0.845, cx + 5, y + h_ * 0.885], fill=(250, 190, 70))

def scene_train_dawn(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(244, 196, 140))
    d.ellipse([x + w_ * 0.78, y + h_ * 0.10, x + w_ * 0.94, y + h_ * 0.44], fill=(250, 205, 90))
    d.polygon([(x, y + h_ * 0.64), (x + w_ * 0.32, y + h_ * 0.32), (x + w_ * 0.58, y + h_ * 0.64)], fill=(96, 130, 84))
    d.polygon([(x + w_ * 0.48, y + h_ * 0.64), (x + w_ * 0.78, y + h_ * 0.36), (x + w_, y + h_ * 0.64)], fill=(80, 115, 72))
    d.rectangle([x, y + h_ * 0.64, x + w_, y + h_], fill=(88, 84, 76))
    ty = y + h_ * 0.46
    d.rectangle([x + w_ * 0.06, ty, x + w_ * 0.94, ty + h_ * 0.22], fill=(96, 32, 36))
    d.rectangle([x + w_ * 0.06, ty, x + w_ * 0.94, ty + 4], fill=(210, 170, 90))
    for i in range(7):
        wx = x + w_ * 0.10 + i * w_ * 0.12
        d.rectangle([wx, ty + 5, wx + w_ * 0.075, ty + max(9, h_ * 0.13)], fill=(240, 222, 160))
    text(x + w_ * 0.50, y + h_ * 0.10, "DAWN RETURN", F(SANS_B, 10), (120, 60, 30), "ma")

def scene_tanker(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(240, 190, 130))
    d.rectangle([x, y + h_ * 0.58, x + w_, y + h_], fill=(40, 92, 128))
    for i in range(4):
        wy = y + h_ * (0.66 + i * 0.09)
        d.arc([x + w_ * 0.04 + i * 10, wy - 7, x + w_ * 0.26 + i * 10, wy + 7], 0, 180, fill=(150, 195, 220), width=2)
        d.arc([x + w_ * 0.66 + i * 10, wy - 7, x + w_ * 0.88 + i * 10, wy + 7], 0, 180, fill=(150, 195, 220), width=2)
    bx, by = x + w_ * 0.14, y + h_ * 0.40
    d.polygon([(bx, by), (bx + w_ * 0.62, by), (bx + w_ * 0.55, by + h_ * 0.17), (bx + w_ * 0.08, by + h_ * 0.17)], fill=(34, 40, 54))
    d.rectangle([bx + w_ * 0.08, by - h_ * 0.13, bx + w_ * 0.22, by], fill=(190, 60, 40))
    d.rectangle([bx + w_ * 0.26, by - h_ * 0.10, bx + w_ * 0.40, by], fill=(50, 110, 70))
    d.rectangle([bx + w_ * 0.44, by - h_ * 0.13, bx + w_ * 0.56, by], fill=(190, 60, 40))
    d.rectangle([bx + w_ * 0.56, by - h_ * 0.22, bx + w_ * 0.62, by], fill=(220, 220, 225))
    # mine
    mx, my = x + w_ * 0.86, y + h_ * 0.72
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(24, 24, 28))
    for a in range(0, 360, 45):
        d.line([mx, my, mx + 15 * math.cos(math.radians(a)), my + 15 * math.sin(math.radians(a))], fill=(24, 24, 28), width=3)
    d.ellipse([x + w_ * 0.04, y + h_ * 0.06, x + w_ * 0.16, y + h_ * 0.30], fill=(250, 190, 70))

def scene_jobs(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(22, 34, 56))
    vals = [0.30, 0.42, 0.38, 0.52, 0.60, 0.72, 0.84]
    bw = w_ * 0.085
    for i, v in enumerate(vals):
        bx = x + w_ * 0.07 + i * (bw + 4)
        bh = h_ * 0.68 * v
        d.rectangle([bx, y + h_ * 0.84 - bh, bx + bw, y + h_ * 0.84], fill=(90, 160, 100) if i < 6 else (240, 180, 60))
    cx, cy, r = x + w_ * 0.86, y + h_ * 0.36, h_ * 0.24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 245, 245))
    d.line([cx, cy, cx, cy - r * 0.7], fill=INK, width=3)
    d.line([cx, cy, cx + r * 0.55, cy + r * 0.3], fill=INK, width=3)
    text(x + w_ * 0.86, y + h_ * 0.72, "13:30", F(SANS_B, 12), (255, 255, 255), "ma")

def scene_strike(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 236, 228))
    d.rectangle([x, y, x + w_ * 0.33, y + h_ * 0.30], fill=(50, 140, 80))
    d.rectangle([x + w_ * 0.33, y, x + w_ * 0.66, y + h_ * 0.30], fill=(245, 245, 245))
    d.rectangle([x + w_ * 0.66, y, x + w_, y + h_ * 0.30], fill=(200, 50, 45))
    ty = y + h_ * 0.48
    d.rectangle([x + w_ * 0.10, ty, x + w_ * 0.90, ty + h_ * 0.26], fill=(200, 50, 45))
    d.rectangle([x + w_ * 0.10, ty + h_ * 0.10, x + w_ * 0.90, ty + h_ * 0.16], fill=(245, 245, 245))
    for i in range(4):
        wx = x + w_ * 0.15 + i * w_ * 0.19
        d.rectangle([wx, ty + 4, wx + w_ * 0.11, ty + max(8, h_ * 0.08)], fill=(40, 50, 70))
    d.line([x + w_ * 0.06, y + h_ * 0.92, x + w_ * 0.94, y + h_ * 0.92], fill=(90, 90, 90), width=3)
    cx, cy, r = x + w_ * 0.86, y + h_ * 0.52, h_ * 0.17
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 50, 45), width=4)
    d.line([cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7], fill=(200, 50, 45), width=4)

def scene_sale(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(236, 230, 212))
    # courthouse pediment
    d.polygon([(x + w_ * 0.08, y + h_ * 0.30), (x + w_ * 0.34, y + h_ * 0.10), (x + w_ * 0.60, y + h_ * 0.30)], fill=(196, 176, 140))
    for i in range(4):
        cx = x + w_ * 0.13 + i * w_ * 0.13
        d.rectangle([cx, y + h_ * 0.32, cx + w_ * 0.06, y + h_ * 0.78], fill=(214, 198, 164))
    d.rectangle([x + w_ * 0.08, y + h_ * 0.78, x + w_ * 0.60, y + h_ * 0.86], fill=(170, 148, 110))
    # sale tag
    tx, ty = x + w_ * 0.66, y + h_ * 0.18
    d.polygon([(tx, ty), (tx + w_ * 0.28, ty), (tx + w_ * 0.28, ty + h_ * 0.44), (tx + w_ * 0.14, ty + h_ * 0.56), (tx, ty + h_ * 0.44)], fill=(200, 50, 45))
    text(tx + w_ * 0.14, ty + h_ * 0.10, "SALE", F(SANS_B, 15), (255, 255, 255), "ma")
    text(tx + w_ * 0.14, ty + h_ * 0.30, "0%", F(SANS_B, 12), (255, 230, 160), "ma")
    d.line([tx + 6, ty + h_ * 0.62, tx + w_ * 0.28 - 6, ty + h_ * 0.44], fill=INK, width=3)

def scene_weather(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(30, 52, 84))
    d.ellipse([x + w_ * 0.13, y + h_ * 0.08, x + w_ * 0.29, y + h_ * 0.38], fill=(250, 190, 70))
    for i in range(18):
        rx = x + w_ * 0.30 + (i * 23) % int(w_ * 0.62)
        ry = y + 6 + (i * 17) % int(h_ * 0.42)
        d.line([rx, ry, rx - 5, ry + 12], fill=(170, 205, 240), width=2)
    vals = [0.35, 0.50, 0.62, 0.78, 0.95]
    bw = w_ * 0.11
    for i, v in enumerate(vals):
        bx = x + w_ * 0.08 + i * (bw + 5)
        bh = h_ * 0.44 * v
        d.rectangle([bx, y + h_ * 0.92 - bh, bx + bw, y + h_ * 0.92], fill=(240, 165, 40) if i < 4 else (220, 70, 40))
    text(x + w_ * 0.94, y + h_ * 0.52, "€112bn", F(SANS_B, 15), (255, 255, 255), "rm")

def scene_flu(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 242, 246))
    hx, hy = x + w_ * 0.10, y + h_ * 0.22
    d.rectangle([hx, hy, hx + w_ * 0.34, hy + h_ * 0.62], fill=(245, 245, 248), outline=(150, 160, 175), width=2)
    cx, cy = hx + w_ * 0.17, hy + h_ * 0.28
    d.rectangle([cx - 5, cy - 14, cx + 5, cy + 14], fill=(200, 50, 45))
    d.rectangle([cx - 14, cy - 5, cx + 14, cy + 5], fill=(200, 50, 45))
    for i in range(3):
        d.rectangle([hx + 8 + i * w_ * 0.10, hy + h_ * 0.44, hx + 8 + i * w_ * 0.10 + w_ * 0.06, hy + h_ * 0.56], fill=(140, 175, 205))
    pts = [(x + w_ * (0.52 + i * 0.09), y + h_ * (0.78 - i * i * 0.018)) for i in range(6)]
    d.line(pts, fill=RED, width=4)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    text(x + w_ * 0.95, y + h_ * 0.10, "3,834", F(SANS_B, 15), RED, "ra")

def scene_heat(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(244, 170, 90))
    d.ellipse([x + w_ * 0.66, y + h_ * 0.04, x + w_ * 0.88, y + h_ * 0.40], fill=(250, 215, 90))
    for bx, bh, bw in [(0.04, 0.40, 0.10), (0.16, 0.56, 0.11), (0.30, 0.36, 0.09), (0.42, 0.62, 0.12), (0.58, 0.44, 0.10), (0.72, 0.52, 0.11)]:
        d.rectangle([x + w_ * bx, y + h_ * (0.92 - bh), x + w_ * bx + w_ * bw, y + h_ * 0.92], fill=(70, 40, 30))
    tx = x + w_ * 0.92
    d.rounded_rectangle([tx - 5, y + h_ * 0.14, tx + 5, y + h_ * 0.72], 5, outline=(255, 255, 255), width=2)
    d.rectangle([tx - 3, y + h_ * 0.20, tx + 3, y + h_ * 0.72], fill=(220, 50, 40))
    d.ellipse([tx - 9, y + h_ * 0.68, tx + 9, y + h_ * 0.88], fill=(220, 50, 40), outline=(255, 255, 255), width=2)
    text(x + w_ * 0.17, y + h_ * 0.06, "40-41°C", F(SANS_B, 13), (140, 40, 20))

def scene_court(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(240, 236, 224))
    d.polygon([(x + w_ * 0.10, y + h_ * 0.28), (x + w_ * 0.50, y + h_ * 0.08), (x + w_ * 0.90, y + h_ * 0.28)], fill=(196, 176, 140))
    for i in range(5):
        cx = x + w_ * 0.16 + i * w_ * 0.16
        d.rectangle([cx, y + h_ * 0.30, cx + w_ * 0.07, y + h_ * 0.76], fill=(214, 198, 164))
    d.rectangle([x + w_ * 0.10, y + h_ * 0.76, x + w_ * 0.90, y + h_ * 0.84], fill=(170, 148, 110))
    d.rectangle([x + w_ * 0.62, y + h_ * 0.44, x + w_ * 0.88, y + h_ * 0.62], fill=(90, 90, 96))
    text(x + w_ * 0.75, y + h_ * 0.50, "SECRET", F(SANS_B, 11), (255, 255, 255), "ma")

def scene_aid(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(242, 226, 190))
    hx, hy = x + w_ * 0.28, y + h_ * 0.42
    d.polygon([(hx - 6, hy), (hx + w_ * 0.20, hy - h_ * 0.24), (hx + w_ * 0.40 + 6, hy)], fill=(170, 70, 50))
    d.rectangle([hx, hy, hx + w_ * 0.40, hy + h_ * 0.42], fill=(248, 244, 232))
    cx, cy = hx + w_ * 0.20, hy + h_ * 0.20
    d.rectangle([cx - 4, cy - 12, cx + 4, cy + 12], fill=(200, 50, 45))
    d.rectangle([cx - 12, cy - 4, cx + 12, cy + 4], fill=(200, 50, 45))
    d.rectangle([hx + w_ * 0.16, hy + h_ * 0.30, hx + w_ * 0.24, hy + h_ * 0.42], fill=(110, 80, 55))
    dx, dy = x + w_ * 0.82, y + h_ * 0.16
    d.rectangle([dx - 11, dy - 3, dx + 11, dy + 3], fill=(30, 30, 34))
    d.line([dx - 15, dy - 8, dx + 15, dy - 8], fill=(30, 30, 34), width=3)
    for t in range(5):
        px = dx - t * (dx - (hx + w_ * 0.30)) / 5
        py = dy + 8 + t * (hy - dy) / 5
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(90, 90, 90))

def scene_plane(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(190, 215, 235))
    for cx, cy in [(0.18, 0.24), (0.78, 0.18), (0.58, 0.70)]:
        d.ellipse([x + w_ * cx - 22, y + h_ * cy - 8, x + w_ * cx + 22, y + h_ * cy + 8], fill=(255, 255, 255))
    cx, cy = x + w_ * 0.50, y + h_ * 0.46
    d.polygon([(cx - w_ * 0.34, cy + 6), (cx + w_ * 0.30, cy - 4), (cx + w_ * 0.38, cy + 2), (cx - w_ * 0.26, cy + 12)], fill=(240, 242, 246))
    d.polygon([(cx - w_ * 0.04, cy), (cx + w_ * 0.06, cy - h_ * 0.26), (cx + w_ * 0.13, cy - h_ * 0.26), (cx + w_ * 0.08, cy + 2)], fill=(200, 60, 50))
    d.polygon([(cx - w_ * 0.30, cy + 4), (cx - w_ * 0.38, cy - h_ * 0.18), (cx - w_ * 0.31, cy - h_ * 0.18), (cx - w_ * 0.24, cy + 6)], fill=(200, 60, 50))
    for i in range(5):
        d.ellipse([cx - w_ * 0.18 + i * w_ * 0.09, cy - 1, cx - w_ * 0.18 + i * w_ * 0.09 + 6, cy + 5], fill=(90, 140, 190))
    text(x + w_ * 0.06, y + h_ * 0.84, "EXILE ENDS", F(SANS_B, 10), (30, 70, 120))

def scene_chess(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 232, 218))
    bx, by, s = x + w_ * 0.08, y + h_ * 0.12, h_ * 0.16
    for r in range(4):
        for c in range(4):
            d.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s, by + (r + 1) * s],
                        fill=(240, 238, 230) if (r + c) % 2 == 0 else (70, 70, 78))
    # pawn + king silhouettes
    for px, tall in [(bx + s * 1.5, 0.30), (bx + s * 2.5, 0.42)]:
        d.ellipse([px - 7, by + s * 3.1 - h_ * tall, px + 7, by + s * 3.1 - h_ * tall + 14], fill=(30, 30, 34))
        d.polygon([(px - 9, by + s * 3.9), (px - 4, by + s * 3.1 - h_ * tall + 12), (px + 4, by + s * 3.1 - h_ * tall + 12), (px + 9, by + s * 3.9)], fill=(30, 30, 34))
    text(x + w_ * 0.94, y + h_ * 0.16, "5-3", F(SANS_B, 18), RED, "ra")
    text(x + w_ * 0.94, y + h_ * 0.46, "GAME 9", F(SANS_B, 10), INK, "ra")

# ---------------------------------------------------------------- layout
M = 14
d.rectangle([0, 0, W, 118], fill=NAVY)
text(M, 10, "THE WORLD IN ONE DAY", F(SANS_B, 13), GOLD)
text(W - M, 10, "30 SOURCED STORIES · 13 DRAWN SCENES · ALL TIMES UTC", F(SANS_B, 11), (200, 212, 228), "ra")
text(M, 26, "Friday 4 December 2026", F(SERIF_B, 52), (255, 255, 255))
text(M, 88, "Kyiv holds Day of Mourning · Kim returns home at dawn · Hormuz mine claim · US jobs due · Italy strike", F(SERIF_I, 16), (225, 215, 190))

d.rectangle([0, 118, W, 172], fill=NAVY2)
nums = [("13+", "dead in Kyiv;\nmourning day"), ("13:30", "UTC: US November\njobs report due"),
        ("€112bn", "Europe's 2026\nextreme-weather cost"), ("3,834", "daily flu patients\nin England, record"),
        ("40-41°C", "western Sydney\nheat peak"), ("5-3", "Sindarov leads\nGukesh, Game 9")]
nw = W / 6
for i, (big, small) in enumerate(nums):
    x = i * nw
    if i:
        d.line([x, 126, x, 164], fill=(70, 95, 130), width=1)
    text(x + 12, 124, big, F(SERIF_B, 25), (255, 255, 255))
    for j, ln in enumerate(small.split("\n")):
        text(x + 12, 152 + j * 10, ln, F(SANS, 9.5), (185, 200, 220))

# day timeline strip
d.rectangle([0, 172, W, 196], fill=(240, 230, 205))
text(M, 178, "THE DAY IN UTC", F(SANS_B, 10), RED)
text(M + 118, 178, "DAWN Kim crosses home  ·  MORNING Italy strike halts trains  ·  13:30 US jobs report  ·  14:30 Bolton sentencing  ·  TONIGHT Falcon 9 window", F(SANS_B, 11), INK)

def card(x, y, w_, h_, scene, kicker, head, dek, src, kind, n, head_size=14.5, dek_size=9.5, scene_h=46, dek_lines=2):
    d.rectangle([x, y, x + w_, y + h_], fill=PAPER, outline=RULE, width=1)
    scene(x + 1, y + 1, w_ - 2, scene_h)
    pin(x + 14, y + 14, n)
    ty = y + scene_h + 5
    text(x + 8, ty, kicker, F(SANS_B, 8.5), RED)
    ty += 12
    for ln in wrap(head, F(SERIF_B, head_size), w_ - 16)[:2]:
        text(x + 8, ty, ln, F(SERIF_B, head_size), INK)
        ty += head_size + 2
    ty += 1
    for ln in wrap(dek, F(SANS, dek_size), w_ - 16)[:dek_lines]:
        text(x + 8, ty, ln, F(SANS, dek_size), (55, 55, 55))
        ty += dek_size + 2.5
    text(x + 8, y + h_ - 15, src, F(SANS_B, 7.5), GREY)
    chip(x + w_ - 8 - (d.textlength(kind, font=F(SANS_B, 9)) + 12), y + h_ - 19, kind, kind)

LY = 204
LH = 248
d.rectangle([M, LY, M + 648, LY + LH], fill=PAPER, outline=RULE, width=1)
scene_kyiv(M + 1, LY + 1, 646, 104)
pin(M + 16, LY + 16, 1)
text(M + 630, LY + 82, "DAY OF MOURNING", F(SANS_B, 12), (255, 255, 255), "ra")
text(M + 10, LY + 112, "UKRAINE · WAR", F(SANS_B, 10), RED)
for i, ln in enumerate(wrap("Kyiv holds Day of Mourning as Zelenskyy seeks interceptors", F(SERIF_B, 23), 624)[:2]):
    text(M + 10, LY + 127 + i * 26, ln, F(SERIF_B, 23), INK)
ty = LY + 180
for ln in wrap("Kyiv observes mourning Friday after three days of Russian strikes killed 13+ in the capital, including four at an Obolon mall. Zelenskyy presses allies for air defences.", F(SANS, 12), 624)[:2]:
    text(M + 10, ty, ln, F(SANS, 12), (55, 55, 55))
    ty += 15
text(M + 10, ty + 3, "WHY IT MATTERS — Air-defence shortages leave cities exposed into winter.", F(SANS_B, 10.5), INK)
text(M + 10, LY + LH - 16, "BBC · AL JAZEERA · GUARDIAN", F(SANS_B, 9), GREY)
chip(M + 648 - 8 - (d.textlength("CONFIRMED", font=F(SANS_B, 9)) + 12), LY + LH - 20, "CONFIRMED", "CONFIRMED")

SX = M + 660
card(SX, LY, 336, 122, scene_train_dawn, "EAST ASIA · DIPLOMACY", "Kim Jong Un returns home after China state visit",
     "KCNA confirms Friday he crossed home by armored train at dawn after Xi talks.", "KCNA · YONHAP", "OFFICIAL", 2, head_size=14, scene_h=30, dek_lines=2)
card(SX, LY + 126, 336, 122, scene_tanker, "IRAN · STRAIT OF HORMUZ", "Tehran claims more tankers hit sea mines in Hormuz",
     "IRGC says a tanker caught fire on a mine during a covert exit; monitors have not verified it.", "AL JAZEERA · REUTERS", "CLAIM", 3, head_size=14, scene_h=30, dek_lines=2)

CY = LY + LH + 8
CW = (W - 2 * M - 4 * 8) / 5
row1 = [
    (scene_jobs, "UNITED STATES · ECONOMY", "Markets await US Nov jobs report ahead of Fed", "Forecasts see ~90k payrolls, 4.1% jobless; last labour read before the Fed call.", "BLS · CNBC", "TODAY"),
    (scene_strike, "ITALY · LABOUR", "General strike halts rail, transit & schools", "Grassroots unions stage a nationwide Friday walkout; skeleton service only.", "US EMBASSY · REUTERS", "CONFIRMED"),
    (scene_sale, "AUSTRALIA · COURTS", "Court rules Woolworths ran illusory discounts", "Judge finds the grocer hiked prices briefly before 'Prices Dropped' promos.", "ABC · GUARDIAN", "OFFICIAL"),
    (scene_weather, "EUROPE · CLIMATE", "Extreme weather to cost Europe €112bn in 2026", "ECB-linked study says heatwaves and floods cut output; €304bn by 2030.", "GUARDIAN · ST", "OFFICIAL"),
    (scene_flu, "UNITED KINGDOM · HEALTH", "England hits record early-Dec flu admissions", "Daily flu patients average 3,834 — double last year; NHS strained.", "GUARDIAN · NHS", "OFFICIAL"),
]
row2 = [
    (scene_heat, "AUSTRALIA · WEATHER", "Extreme heatwave bakes western Sydney past 40°C", "BoM issues extreme heat and fire danger alerts across NSW, Victoria, SA, WA.", "BOM · GUARDIAN", "OFFICIAL"),
    (scene_court, "UNITED STATES · JUSTICE", "Ex-NSA chief John Bolton faces sentencing today", "Faces up to 5 years in Maryland court after Espionage Act plea.", "DOJ · AL JAZEERA", "TODAY"),
    (scene_aid, "SUDAN · AFRICA / UN", "UN condemns Darfur drone strike on aid house", "Guterres demands accountability after a drone struck CARE International's Nyala site.", "UN · AL JAZEERA", "CONFIRMED"),
    (scene_plane, "VENEZUELA · AMERICAS", "Opposition leader González returns from exile", "2024 vote winner returns to Caracas after two years in Spain, despite arrest warrant.", "AP · AL JAZEERA", "CONFIRMED"),
    (scene_chess, "SWITZERLAND · CHESS", "Gukesh trails Sindarov 3-5 entering Game 9", "Uzbek challenger holds White and a two-point lead in Geneva's World Chess final.", "FIDE · BNN", "TODAY"),
]
for r, row in enumerate([row1, row2]):
    for i, (sc, k, hd, dk, sr, kd) in enumerate(row):
        card(M + i * (CW + 8), CY + r * 148, CW, 140, sc, k, hd, dk, sr, kd, 4 + r * 5 + i)

MY = CY + 2 * 148 + 8
d.rectangle([M, MY, M + 392, MY + 180], fill=(238, 242, 236), outline=RULE, width=1)
text(M + 8, MY + 6, "WHERE IT HAPPENED", F(SANS_B, 11), RED)
text(M + 384, MY + 6, "PINS 1–13", F(SANS_B, 9), GREY, "ra")
conts = [
    [(30, 30), (80, 18), (120, 26), (128, 48), (108, 66), (92, 60), (78, 78), (60, 74), (44, 56), (28, 46)],
    [(92, 84), (112, 82), (120, 100), (108, 128), (96, 140), (88, 112)],
    [(176, 26), (206, 20), (224, 30), (216, 46), (196, 52), (180, 44)],
    [(182, 58), (214, 54), (232, 68), (226, 100), (206, 122), (190, 104), (180, 80)],
    [(224, 24), (290, 14), (348, 24), (360, 44), (330, 58), (300, 52), (286, 74), (262, 66), (240, 48)],
    [(300, 96), (338, 92), (352, 108), (336, 124), (306, 120)],
]
for poly in conts:
    d.polygon([(M + 8 + px, MY + 24 + py) for px, py in poly], fill=(168, 190, 150), outline=(120, 145, 105))
pins = {1: (228, 40), 2: (322, 52), 3: (246, 60), 4: (86, 44), 5: (202, 52), 6: (338, 112), 7: (196, 30),
        8: (182, 34), 9: (336, 104), 10: (96, 52), 11: (214, 84), 12: (104, 96), 13: (214, 44)}
for n, (px, py) in pins.items():
    d.ellipse([M + 8 + px - 8, MY + 24 + py - 8, M + 8 + px + 8, MY + 24 + py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((M + 8 + px, MY + 24 + py), str(n), font=F(SANS_B, 8), fill=(255, 255, 255), anchor="mm")
text(M + 8, MY + 166, "All 6 continents mapped. Pins match stories 1–13.", F(SANS_I, 9), GREY)

BX = M + 404
text(BX, MY + 6, "ALSO ON FRIDAY 4 DECEMBER", F(SANS_B, 11), RED)
text(W - M, MY + 6, "17 MORE STORIES · ALL SOURCED", F(SANS_B, 9), GREY, "ra")
briefs = [
    ("GAMBIA", "Silent campaign-free day; votes Saturday with marbles", "IEC · AP"),
    ("PHILIPPINES", "VP Sara Duterte takes the stand in impeachment trial", "REUTERS"),
    ("INDIA", "RBI rate call due; second straight hike expected", "BLOOMBERG"),
    ("SPACE", "Two Falcon 9 flights set for Friday windows", "SPACEX · AP"),
    ("US · CHIPS", "Trump breaks ground at TSMC Arizona fab", "AP · REUTERS"),
    ("CRYPTO", "Bitcoin steadies near $52,600 after Thu plunge", "COINDESK"),
    ("NIGERIA", "Boko Haram attack kills nine travellers", "REUTERS"),
    ("AUSTRALIA", "Monash IVF hacked; patient data stolen", "ABC"),
    ("GLOBAL", "UNDP warns human progress stalled to new low", "UNDP"),
    ("S. ASIA", "Bangladesh urges India to start Ganga talks", "HINDU"),
    ("LANGUAGE", "Māori word 'kaitiakitanga' wins beauty vote", "RNZ"),
    ("FOOTBALL", "Japan faces Colombia in U-17 World Cup last 16", "FIFA"),
    ("WEST BANK", "Israel razes six settler outposts", "REUTERS"),
    ("AVIATION", "South Korea fines 15 foreign airlines", "YONHAP"),
    ("CULTURE", "Hanukkah begins at sundown Friday", "AP · RNS"),
    ("DIPLOMACY", "E3 advisers meet Rubio in Washington Friday", "REUTERS"),
    ("EUROPE", "EU widens checks on ~670 Russian shadow ships", "FR DIPL"),
]
bw_ = (W - M - BX - 12) / 2
for i, (k, t, s) in enumerate(briefs):
    x = BX + (i % 2) * (bw_ + 12)
    y = MY + 24 + (i // 2) * 17
    text(x, y, k, F(SANS_B, 9), RED)
    kw = d.textlength(k + " ", font=F(SANS_B, 9))
    lines = wrap(t, F(SANS, 9.5), bw_ - kw - 46)
    text(x + kw, y, lines[0] if lines else "", F(SANS, 9.5), INK)
    if len(lines) > 1:
        text(x + kw, y + 10, lines[1], F(SANS, 9.5), INK)
    text(x + bw_, y, s, F(SANS_B, 7), GREY, "ra")

DY = MY + 188
d.rectangle([M, DY, W - M, DY + 34], fill=(250, 238, 232), outline=(210, 160, 140), width=1)
text(M + 8, DY + 5, "DATE CHECK — NOT 4 DECEMBER, LEFT OUT:", F(SANS_B, 10), RED)
text(M + 8, DY + 19, "Huang Senate hearing (3 Dec) · India 850-seat vote (3 Dec) · Nepal 3,915 declared dead (3 Dec) · Kyiv mall strike itself (3 Dec, mourned Fri) · Bitcoin plunge (3 Dec) · Europa Clipper flyby (3 Dec)", F(SANS, 9.5), INK)
text(M, DY + 42, "Every story above happened or was first reported on Friday 4 December 2026 (any time zone). Scenes are drawn editorial artwork, not photographs.", F(SANS_I, 9.5), GREY)
text(M, DY + 56, "CONFIRMED = 2+ outlets · OFFICIAL = court/agency record · CLAIM = one side, unverified · TODAY = scheduled Friday.", F(SANS_I, 9.5), GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
