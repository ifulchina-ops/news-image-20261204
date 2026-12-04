#!/usr/bin/env python3
"""News-04 front page v2: Friday 4 December 2026. Deterministic PIL, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 248, 243); INK = (18, 18, 20); RED = (178, 24, 24)
NAVY = (16, 42, 86); GREY = (90, 90, 95); LIGHT = (238, 234, 224); GREEN = (18, 110, 60)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(p, s): return ImageFont.truetype(p, s)
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)

def tw(t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2] - b[0]

def wrap(text, font, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, maxw, pitch, color=INK):
    lines = wrap(text, font, maxw)
    for i, ln in enumerate(lines):
        d.text((x, y + i * pitch), ln, font=font, fill=color)
    return y + len(lines) * pitch

def box(x0, y0, x1, y1, outline=INK, width=2, fill=None):
    d.rectangle([x0, y0, x1, y1], outline=outline, width=width, fill=fill)

# MASTHEAD
d.rectangle([0, 0, W, 62], fill=INK)
t = "FRIDAY  4  DECEMBER  2026"; f = F(SERIF_B, 33)
d.text(((W - tw(t, f)) / 2, 6), t, font=f, fill=(255, 255, 255))
t2 = "WORLD NEWS IN ONE IMAGE  •  33 STORIES  •  PICTURE EDITOR'S FRONT PAGE"; f2 = F(SANS_B, 13)
d.text(((W - tw(t2, f2)) / 2, 42), t2, font=f2, fill=(255, 210, 90))

# LEAD
LY0, LY1 = 68, 300
box(10, LY0, 1014, LY1, width=3)
d.rectangle([10, LY0, 1014, LY0 + 24], fill=RED)
d.text((18, LY0 + 4), "1  •  LEAD — BITCOIN / QUANTUM FEAR", font=F(SANS_B, 14), fill=(255, 255, 255))
d.text((1014 - tw("REUTERS · CNBC", F(SANS_B, 12)) - 10, LY0 + 5), "REUTERS · CNBC", font=F(SANS_B, 11), fill=(255, 255, 255))
block(18, LY0 + 29, "BITCOIN CRASHES 12% TO $51,911", F(SERIF_B, 31), 990, 35)
block(18, LY0 + 66, "Lowest since Aug 2024 after U.S. post-quantum warning", F(SERIF, 17), 660, 20, color=NAVY)
cx0, cy0, cx1, cy1 = 18, LY0 + 98, 470, LY1 - 10
box(cx0, cy0, cx1, cy1, width=2, fill=(255, 255, 255))
for i in range(1, 4):
    gy = cy0 + i * (cy1 - cy0) // 4
    d.line([(cx0 + 6, gy), (cx1 - 6, gy)], fill=(225, 225, 225), width=1)
pts = [(cx0+18, cy0+18), (cx0+90, cy0+26), (cx0+160, cy0+14), (cx0+230, cy0+40), (cx0+300, cy0+66), (cx0+370, cy0+88), (cx1-24, cy1-20)]
d.line(pts, fill=RED, width=5)
for p in pts: d.ellipse([p[0]-5, p[1]-5, p[0]+5, p[1]+5], fill=RED)
d.polygon([(cx1-14, cy1-14), (cx1-32, cy1-20), (cx1-20, cy1-32)], fill=RED)
d.text((cx0+12, cy0+5), "BTC intraday", font=F(SANS_B, 12), fill=GREY)
d.text((cx0+12, cy1-22), "low < $50,800", font=F(SANS_B, 13), fill=RED)
lx, ly = cx1 - 88, cy0 + 8
d.arc([lx, ly, lx+48, ly+40], start=200, end=340, fill=NAVY, width=6)
d.rectangle([lx-3, ly+24, lx+51, ly+58], fill=NAVY)
d.ellipse([lx+18, ly+34, lx+30, ly+46], fill=(255, 255, 255))
d.line([(lx+8, ly+26), (lx+24, ly+42), (lx+16, ly+56)], fill=(255, 210, 90), width=3)
d.text((lx-4, ly+61), "quantum fear", font=F(SANS_B, 10), fill=NAVY)
fx0 = 484
box(fx0, LY0 + 98, 1006, LY1 - 10, width=2, fill=LIGHT)
figs = [("$51,911", "BTC, -12%"), ("< $50,800", "intraday low"), ("$1.91T -8.2%", "crypto mkt cap"), ("> $2B", "longs liquidated")]
fy = LY0 + 102
for big, small in figs:
    d.text((fx0 + 12, fy), big, font=F(SANS_B, 19), fill=RED)
    d.text((fx0 + 200, fy + 3), small, font=F(SANS, 14), fill=INK)
    fy += 23
block(fx0 + 12, fy + 1, "Trigger: NSA/CISA/ONCD Dec 2 quantum warning + Big Tech alarm.", F(SANS, 14), 500, 17)

# CO-LEADS
CY0, CY1 = 306, 450
box(10, CY0, 508, CY1, width=2)
d.rectangle([10, CY0, 508, CY0 + 23], fill=NAVY)
d.text((16, CY0 + 4), "2  •  KYIV — DAY OF MOURNING FRI", font=F(SANS_B, 14), fill=(255, 255, 255))
sx0, sy0, sx1, sy1 = 16, CY0 + 28, 246, CY0 + 92
d.rectangle([sx0, sy0, sx1, sy1], fill=(30, 38, 60))
for bx, bw, bh in [(sx0+8, 32, 42), (sx0+46, 26, 54), (sx0+78, 38, 36), (sx0+122, 28, 50), (sx0+156, 34, 40), (sx0+196, 24, 46)]:
    d.rectangle([bx, sy1-bh, bx+bw, sy1], fill=(12, 16, 28))
    for wy in range(sy1-bh+5, sy1-7, 11):
        d.rectangle([bx+5, wy, bx+11, wy+5], fill=(255, 210, 90))
d.ellipse([sx0+140, sy0+4, sx0+186, sy0+24], fill=(120, 120, 130))
d.text((sx0+6, sy1-15), "KYIV", font=F(SANS_B, 11), fill=(255, 255, 255))
ky = block(254, CY0 + 28, "Strikes killed 13 in Kyiv in 2 days; 25+ Wed.", F(SANS_B, 14), 246, 17)
block(254, ky + 1, "Obolon Thu: 4 dead. Kharkiv station: 6 dead.", F(SANS, 13), 246, 16)
block(16, CY0 + 98, "Embassy + Opera damaged. Taneco + Druzhba hit. UNGA 91: return children. EU EUR90bn; Arrow first.", F(SANS, 13), 486, 16)

box(516, CY0, 1014, CY1, width=2)
d.rectangle([516, CY0, 1014, CY0 + 23], fill=GREEN)
d.text((522, CY0 + 4), "3  •  GAZA — STABILIZATION FORCE", font=F(SANS_B, 14), fill=(255, 255, 255))
gx0, gy0, gx1, gy1 = 522, CY0 + 28, 752, CY0 + 92
d.rectangle([gx0, gy0, gx1, gy1], fill=(200, 215, 225))
for tx in [gx0+10, gx0+66, gx0+122, gx0+174]:
    d.polygon([(tx, gy1-6), (tx+24, gy1-36), (tx+48, gy1-6)], fill=(240, 235, 220), outline=INK)
for rx in range(gx0+8, gx1-6, 17):
    d.line([(rx, gy0+5), (rx-5, gy0+20)], fill=NAVY, width=2)
d.rectangle([gx0+4, gy1-16, gx0+150, gy1-2], fill=(255, 255, 255))
d.text((gx0+7, gy1-15), "20,000+ tents flooded", font=F(SANS_B, 10), fill=NAVY)
gy = block(760, CY0 + 28, "Gen. Jeffers: up to 500 ISF troops to Rafah in 60 days.", F(SANS_B, 14), 246, 17)
block(760, gy + 1, "Morocco / Kosovo / Albania agreements.", F(SANS, 13), 246, 16)
block(522, CY0 + 96, "Gaza City ambulance generator shut — no diesel. Storm flooded 20,000+ tents; displaced families face winter rain.", F(SANS, 13), 486, 16)

# PICTURED
PY0, PY1 = 456, 572
d.text((10, PY0), "PICTURED TODAY", font=F(SANS_B, 13), fill=RED)
d.line([(140, PY0 + 8), (1014, PY0 + 8)], fill=RED, width=2)
cols = [(10, 340), (348, 678), (686, 1014)]
x0, x1 = cols[0]
box(x0, PY0 + 18, x1, PY1, width=2)
d.rectangle([x0, PY0+18, x1, PY0+39], fill=INK)
d.text((x0+8, PY0+22), "4  •  KIM IN CHINA", font=F(SANS_B, 13), fill=(255, 255, 255))
d.rectangle([x0+12, PY0+48, x0+82, PY0+76], fill=(200, 30, 40))
d.ellipse([x0+34, PY0+55, x0+58, PY0+69], fill=(255, 210, 90))
d.rectangle([x0+92, PY0+48, x0+162, PY0+76], fill=(200, 30, 40))
d.ellipse([x0+116, PY0+55, x0+138, PY0+69], fill=(255, 210, 90))
d.text((x0+174, PY0+54), "21-gun salute", font=F(SANS_B, 13), fill=RED)
block(x0+10, PY0+80, "Kim ends 1st NK state visit to China since 1982: tea with Xi, Tianjin tour.", F(SANS, 13), x1-x0-20, 16)
x0, x1 = cols[1]
box(x0, PY0 + 18, x1, PY1, width=2)
d.rectangle([x0, PY0+18, x1, PY0+39], fill=INK)
d.text((x0+8, PY0+22), "5  •  DUTERTE ON STAND TODAY", font=F(SANS_B, 13), fill=(255, 255, 255))
cx = x0 + 58
d.line([(cx, PY0+48), (cx, PY0+76)], fill=NAVY, width=4)
d.line([(cx-32, PY0+52), (cx+32, PY0+52)], fill=NAVY, width=3)
d.polygon([(cx-46, PY0+68), (cx-18, PY0+68), (cx-32, PY0+56)], outline=NAVY, fill=LIGHT)
d.polygon([(cx+18, PY0+68), (cx+46, PY0+68), (cx+32, PY0+56)], outline=NAVY, fill=LIGHT)
d.text((x0+120, PY0+54), "10:00 Senate", font=F(SANS_B, 13), fill=RED)
block(x0+10, PY0+80, "VP Sara Duterte testifies TODAY Dec 4, 10am, Senate impeachment trial.", F(SANS, 13), x1-x0-20, 16)
x0, x1 = cols[2]
box(x0, PY0 + 18, x1, PY1, width=2)
d.rectangle([x0, PY0+18, x1, PY0+39], fill=INK)
d.text((x0+8, PY0+22), "6  •  GAMBIA VOTES SAT", font=F(SANS_B, 13), fill=(255, 255, 255))
for i, ccol in enumerate([(200,30,40), (30,110,60), (30,70,160)]):
    mx = x0 + 14 + i * 50
    d.rectangle([mx, PY0+58, mx+38, PY0+78], outline=INK, width=2, fill=(255,255,255))
    d.ellipse([mx+12, PY0+45, mx+26, PY0+59], fill=ccol)
d.text((x0+172, PY0+54), "marble vote", font=F(SANS_B, 13), fill=RED)
block(x0+10, PY0+80, "Sat Dec 5: Barrow 3rd term vs Darboe, Bensouda. 1,146,474 voters, no runoff.", F(SANS, 13), x1-x0-20, 16)

# ALSO — two columns, 14px, pitch 16, max 2 lines/item (asserted)
AY0 = 578
d.text((10, AY0), "ALSO TODAY — THE REST OF THE WORLD", font=F(SANS_B, 13), fill=RED)
d.line([(330, AY0 + 8), (1014, AY0 + 8)], fill=RED, width=2)
left_items = [
    ("7 MIDDLE EAST", "Houthi missile debris wounds 4 in Riyadh."),
    ("8 HORMUZ", "Iran: tanker hit mine in the strait."),
    ("9 ISRAEL", "Eisenkot on track to oust Netanyahu."),
    ("10 EAST ASIA", "Japan alert: China combat patrols in East China Sea, H-6 + 2 Y-9."),
    ("11 PAPUA", "Amnesty Dec 4: 38+ dead Dec 2, 9,172 fled."),
    ("12 INDONESIA", "Prabowo claims $200bn rare-earth find."),
    ("13 NIGERIA", "NDI/Chissano mission; findings due Dec 5."),
    ("14 NVIDIA", "Huang grilled Thu over China chip diversion; NVDA -0.81%, semis +3.07%."),
    ("15 U.S.", "Trump secures 300th federal judge; Senate passes Epstein files bill unanimously."),
    ("16 U.S. TODAY", "Jobless claims at 57.5-year low; Nov payrolls due; Trump at TSMC Arizona."),
    ("17 FORD", "Recalls 704,152 vehicles."),
    ("18 RUSSIA-UK", "Moscow summons UK/French envoys."),
    ("19 PMI", "UK services 53.3; Germany 55.1."),
]
right_items = [
    ("20 INDIA TODAY", "RBI decision: 2nd hike expected +25bp to 5.75%; inflation 6.09%, GDP +7.9%."),
    ("21 MYANMAR", "UNICEF: 12 children reportedly killed in airstrike near school."),
    ("22 AUSTRALIA", "E-7A Wedgetail fully operational."),
    ("23 THAILAND", "Scraps Hanwha $494M frigate pick."),
    ("24 BRAZIL", "Airline aid up to R$3bn."),
    ("25 EL SALVADOR", "Bukele launches 3rd-term bid."),
    ("26 HAITI", "Operation kills 34+ gang members."),
    ("27 CALIFORNIA", "Record SoCal storm kills 2; 100+ rescued in Ventura County."),
    ("28 IRELAND", "Women host Poland Sat in World Cup decider; 45,000+ Aviva tickets."),
    ("29 FIFA", "Record 518,333 tickets in 24h (2027 WC)."),
    ("30 AMAZON", "Launches Ergo open-weight AI model."),
    ("31 EU", "Sexualized-deepfake ban takes effect."),
    ("32 WIRE", "More Dec 3-4 reports in sources below."),
]
def also_col(x, items, colw):
    y = AY0 + 20
    fb, fr = F(SANS_B, 14), F(SANS, 14)
    for head, body in items:
        hw = tw(head + " — ", fb)
        first_avail = colw - hw
        words = body.split()
        first, rest = [], []
        cur = ""
        overflowed = False
        for w_ in words:
            if overflowed:
                rest.append(w_); continue
            t = (cur + " " + w_).strip()
            if tw(t, fr) <= first_avail: cur = t
            else:
                overflowed = True
                rest.append(w_)
        first_line = cur
        rest_lines = wrap(" ".join(rest), fr, colw) if rest else []
        nlines = 1 + len(rest_lines)
        assert nlines <= 2, f"item >2 lines: {head} {body}"
        d.text((x, y), head + " —", font=fb, fill=NAVY)
        d.text((x + hw, y), first_line, font=fr, fill=INK)
        for i, ln in enumerate(rest_lines):
            d.text((x, y + (i + 1) * 16), ln, font=fr, fill=INK)
        y += nlines * 16 + 3
    return y
yL = also_col(12, left_items, 492)
d.line([(512, AY0 + 18), (512, 920)], fill=(200, 200, 200), width=1)
yR = also_col(522, right_items, 486)
assert yL <= 924 and yR <= 924, f"also overflow L={yL} R={yR}"
print(f"also ends L={yL} R={yR}")

# MARKETS
MY0, MY1 = 926, 968
d.rectangle([10, MY0, 1014, MY1], fill=INK)
d.text((16, MY0 + 3), "33  •  MARKETS (latest close)", font=F(SANS_B, 12), fill=(255, 210, 90))
d.text((16, MY0 + 21), "S&P 7,405.79 +0.06% · Nasdaq +0.35% · Dow -0.20% · Nikkei +1.61% · KOSPI +3.17% · Gold $3,770.70 +2.48% · WTI $84.22 -3.18% · 10y 5.084% · Fed Dec 8-9", font=F(SANS_B, 11), fill=(255, 255, 255))

# FOOTER
block(10, 974, "Sources: Reuters, CNBC, AP/AFP wires, UN, EU, RBI, UNICEF, FIFA. Window Dec 3-4: Dec 3 UTC developments fall on Dec 4 in APAC — date-tagged honestly. Sums up Friday 4 December 2026; figures as first reported.", F(SANS, 11), 1004, 14, color=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
