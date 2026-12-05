#!/usr/bin/env python3
"""Render the News-04 rebuilt front page (1024x1024 PNG) with Pillow.

Method follows the audited top-of-board pattern: dated stories across six
continents, a numbers strip, pictured lead panels with per-story sources
and verification badges, a pin map, an also-list, and a date-check footer.
All headlines and summaries are written for this entry; every drawing is
made in code.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (16, 32, 54)
NAVY2 = (24, 48, 80)
RED = (178, 34, 34)
CREAM = (250, 247, 240)
INK = (25, 25, 28)
GREY = (90, 92, 98)
GREEN = (22, 122, 62)
AMBER = (176, 116, 16)
GOLD = (212, 164, 32)
SKY = (188, 216, 238)
SAND = (238, 226, 196)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, width, fill=INK, leading=None, max_lines=None):
    leading = leading or int(font.size * 1.18)
    lines = wrap(text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def badge(x, y, label):
    colors = {"OFFICIAL": NAVY2, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED}
    f = F(SANS_B, 10)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 3, fill=colors[label])
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def pin(x, y, n, fill=RED):
    d.ellipse([x, y, x + 20, y + 20], fill=fill)
    f = F(SANS_B, 12)
    t = str(n)
    d.text((x + 10 - d.textlength(t, font=f) / 2, y + 3), t, font=f, fill=(255, 255, 255))


# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((18, 8), "T H E   W O R L D   I N   O N E   D A Y", font=F(SANS_B, 13), fill=GOLD)
d.text((16, 26), "Friday 4 December 2026", font=F(SERIF_B, 46), fill=(255, 255, 255))
d.text((18, 84), "Kyiv mourns 13, missiles kill 2 more · AI-stock rout Seoul to Wall Street · F-16 downed over Hormuz, pilot rescued",
       font=F(SANS_B, 14), fill=(255, 214, 120))
d.text((W - 18, 10), "36 stories", font=F(SERIF_B, 30), fill=(255, 255, 255), anchor="ra")
d.text((W - 18, 46), "6 CONTINENTS · 13 PICTURED", font=F(SANS_B, 12), fill=GOLD, anchor="ra")
d.text((W - 18, 64), "ALL DATED 4 DEC · TIMES UTC", font=F(SANS_B, 12), fill=GOLD, anchor="ra")

# ---------- numbers strip ----------
stats = [("62", "Papua riot dead,\npolice toll"), ("13", "mourned in Kyiv\n+2 Fri evening"),
         ("-5.0%", "Seoul's KOSPI,\none day"), ("-6,000", "US jobs in\nNovember"),
         ("6.00%", "India repo rate,\n+0.5 pt"), ("23", "dead off Tunisia\nmigrant boat")]
y0 = 126
d.rectangle([10, y0, 118, y0 + 52], fill=RED)
d.text((20, y0 + 8), "FRIDAY IN", font=F(SANS_B, 14), fill=(255, 255, 255))
d.text((20, y0 + 27), "NUMBERS", font=F(SANS_B, 14), fill=(255, 255, 255))
x = 126
for big, small in stats:
    d.text((x, y0 + 2), big, font=F(SERIF_B, 26), fill=INK)
    for i, ln in enumerate(small.split("\n")):
        d.text((x, y0 + 32 + i * 11), ln, font=F(SANS, 10), fill=GREY)
    x += 148
d.line([10, y0 + 58, W - 10, y0 + 58], fill=INK, width=2)

# ---------- lead panels ----------
leads = [
    dict(n=1, tag="UKRAINE · WAR", head="Kyiv mourns its dead,\nthen missiles kill 2 more",
         body="Flags at half-mast Friday for the 13 killed in this week's strikes; ballistic missiles hit the capital again Friday evening, killing 2 more.",
         src="Fri 4 Dec · Kyiv city admin · Reuters", b="CONFIRMED", scene="kyiv"),
    dict(n=2, tag="MARKETS · TECH", head="AI-stock rout: KOSPI -5%,\nNasdaq -2.4%, Nvidia -7%",
         body="A WSJ report that OpenAI's sales trail its target hit chip stocks on three continents; Nikkei closed under 60,000.",
         src="Fri 4 Dec · Korea Exchange · Reuters · WSJ", b="CONFIRMED", scene="charts"),
    dict(n=3, tag="IRAN WAR · STRAIT OF HORMUZ", head="US F-16 downed over\nHormuz; pilot rescued",
         body="The pilot was picked up by an uncrewed drone boat. Trump said the jet 'may have been hit'; cause not yet confirmed. Most-covered story of the day.",
         src="Fri 4 Dec · CBS · AP · Reuters", b="REPORTED", scene="jet"),
]
ly = 196
pw = (W - 20 - 16) // 3
for i, L in enumerate(leads):
    x = 10 + i * (pw + 8)
    sx, sy, sw, sh = x, ly, pw, 86
    if L["scene"] == "kyiv":
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(14, 24, 48))
        d.rectangle([sx + 14, sy + 12, sx + 64, sy + 30], fill=(60, 120, 200))
        d.rectangle([sx + 14, sy + 30, sx + 64, sy + 48], fill=(240, 200, 40))
        for k in range(13):
            cx = sx + 80 + k * 17
            d.rectangle([cx, sy + 56, cx + 7, sy + 76], fill=(235, 230, 215))
            d.ellipse([cx + 1, sy + 47, cx + 6, sy + 56], fill=(255, 190, 60))
        d.rectangle([sx + sw - 118, sy + 6, sx + sw - 6, sy + 24], fill=RED)
        d.text((sx + sw - 112, sy + 9), "DAY OF MOURNING", font=F(SANS_B, 11), fill=(255, 255, 255))
    elif L["scene"] == "charts":
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(20, 26, 38))
        for j, (lab, drop) in enumerate([("KOSPI -5.0%", 46), ("NASDAQ -2.4%", 30), ("NIKKEI -2.7%", 34)]):
            cx = sx + 30 + j * 98
            d.text((cx, sy + 8), lab, font=F(SANS_B, 10), fill=(255, 120, 110))
            pts = [(cx, sy + 30), (cx + 20, sy + 26), (cx + 40, sy + 38), (cx + 60, sy + 30 + drop // 2), (cx + 80, sy + 30 + drop)]
            d.line(pts, fill=(255, 90, 80), width=3)
    else:
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(240, 200, 150))
        d.ellipse([sx + sw - 84, sy + 34, sx + sw - 26, sy + 92], fill=(250, 230, 190))
        # jet silhouette with wing + tail, nose down toward the sea
        d.polygon([(sx + 30, sy + 22), (sx + 96, sy + 14), (sx + 132, sy + 24), (sx + 104, sy + 30),
                   (sx + 118, sy + 40), (sx + 92, sy + 34), (sx + 52, sy + 34), (sx + 40, sy + 44), (sx + 34, sy + 32)], fill=(52, 58, 72))
        d.ellipse([sx + 100, sy + 17, sx + 118, sy + 24], fill=(150, 190, 220))
        # parachute + pilot descending to the drone boat
        d.arc([sx + 150, sy + 26, sx + 186, sy + 52], 180, 360, fill=(180, 40, 40), width=3)
        d.line([sx + 152, sy + 40, sx + 168, sy + 56], fill=(90, 60, 40), width=2)
        d.line([sx + 184, sy + 40, sx + 168, sy + 56], fill=(90, 60, 40), width=2)
        d.ellipse([sx + 164, sy + 54, sx + 172, sy + 62], fill=(52, 58, 72))
        d.rectangle([sx + 24, sy + 72, sx + 210, sy + 80], fill=(40, 90, 140))
        d.polygon([(sx + 150, sy + 72), (sx + 196, sy + 72), (sx + 186, sy + 64), (sx + 160, sy + 64)], fill=(240, 240, 240), outline=(52, 58, 72))
        d.text((sx + 28, sy + 82), "IRAN", font=F(SANS_B, 9), fill=(120, 70, 30))
        d.rectangle([sx + sw - 112, sy + 6, sx + sw - 6, sy + 24], fill=RED)
        d.text((sx + sw - 104, sy + 9), "PILOT RESCUED", font=F(SANS_B, 11), fill=(255, 255, 255))
    pin(sx + 6, sy + 6, L["n"])
    yy = sy + sh + 6
    d.text((x, yy), L["tag"], font=F(SANS_B, 11), fill=RED)
    yy += 16
    for ln in L["head"].split("\n"):
        d.text((x, yy), ln, font=F(SERIF_B, 19), fill=INK)
        yy += 23
    yy = text_block(x, yy + 2, L["body"], F(SANS, 11.5), pw - 4, leading=15)
    d.text((x, yy + 2), L["src"], font=F(SANS, 9.5), fill=GREY)
    badge(x + pw - 96, yy, L["b"])

# ---------- mini panels ----------
minis = [
    (4, "USA · JOBS", "US payrolls shrink by 6,000", "Employers cut jobs in November; jobless rate dipped to 4.0%.", "BLS · Reuters", "OFFICIAL", "-6,000", "bars"),
    (5, "INDIA · ECONOMY", "RBI lifts key rate to 6.00%", "Surprise half-point hike from 5.50% as inflation runs above target.", "RBI · Reuters", "OFFICIAL", "6.00%", "bank"),
    (6, "RUSSIA · NUCLEAR", "Accident at Sarov institute", "Five killed at the weapons research centre; officials report no radiation leak.", "NBC · Reuters", "REPORTED", "5 KILLED", "plant"),
    (7, "RUSSIA · KAMCHATKA", "Shiveluch volcano erupts", "Ash column 10 km high after months of seismic unrest.", "KVERT", "CONFIRMED", "10 KM ASH", "volcano"),
    (8, "S. KOREA · COURTS", "Yoon's sentence cut 30 to 23", "Seoul High Court: drone flights to N. Korea do not justify martial law.", "AFP · Yonhap", "OFFICIAL", "30 → 23", "scale"),
    (9, "USA · JUSTICE", "Bolton gets 6 months", "Trump's ex-security adviser sentenced for leaking classified notes; fined $2.25m.", "AFP · CNN", "CONFIRMED", "6 MONTHS", "bars2"),
    (10, "TUNISIA · MIGRATION", "Migrant boat sinks: 23 dead", "At least 23 African migrants dead on the route to Italy; 14 rescued.", "AFP · LBC", "CONFIRMED", "23 DEAD", "boat"),
    (11, "CUBA · BLOCKADE", "Plane drops leaflets on Havana", "Calls for free elections; Cuba calls it an airspace violation, scrambles jets.", "AP", "REPORTED", "LEAFLETS", "plane"),
    (12, "ITALY · LABOUR", "24-hour strike halts Italy", "General strike cancelled regional trains; air and motorway staff called out.", "ENAC · Reuters", "CONFIRMED", "24H STRIKE", "train"),
    (13, "AUSTRALIA · WEATHER", "Sydney swelters at 41.7°C", "First big heatwave of summer; total fire bans declared.", "BoM · Reuters", "CONFIRMED", "41.7°C", "sun"),
]
my = 438
mw = (W - 20 - 32) // 5
for idx, (n, tag, head, body, src, b, chip, scene) in enumerate(minis):
    row, col = divmod(idx, 5)
    x = 10 + col * (mw + 8)
    y = my + row * 156
    d.rectangle([x, y, x + mw, y + 44], fill=SKY if scene not in ("volcano", "sun") else (250, 220, 170))
    if scene == "bars":
        for k in range(6):
            hgt = 30 - k * 4
            d.rectangle([x + 14 + k * 16, y + 40 - hgt, x + 24 + k * 16, y + 40], fill=GREEN if k < 4 else RED)
    elif scene == "bank":
        d.polygon([(x + 20, y + 18), (x + 70, y + 6), (x + 120, y + 18)], fill=NAVY2)
        for k in range(4):
            d.rectangle([x + 26 + k * 24, y + 20, x + 34 + k * 24, y + 38], fill=NAVY2)
        d.rectangle([x + 18, y + 38, x + 122, y + 42], fill=NAVY2)
    elif scene == "plant":
        d.rectangle([x + 24, y + 22, x + 90, y + 42], fill=(120, 128, 140))
        d.rectangle([x + 96, y + 10, x + 106, y + 42], fill=(120, 128, 140))
        d.ellipse([x + 92, y + 2, x + 112, y + 14], fill=(200, 205, 215))
    elif scene == "volcano":
        d.polygon([(x + 20, y + 42), (x + 70, y + 14), (x + 120, y + 42)], fill=(90, 80, 70))
        d.ellipse([x + 56, y + 2, x + 86, y + 16], fill=(150, 150, 155))
        d.polygon([(x + 66, y + 14), (x + 74, y + 14), (x + 70, y + 30)], fill=RED)
    elif scene == "scale":
        d.line([x + 70, y + 8, x + 70, y + 34], fill=NAVY2, width=3)
        d.line([x + 34, y + 14, x + 106, y + 14], fill=NAVY2, width=3)
        d.polygon([(x + 34, y + 14), (x + 22, y + 28), (x + 46, y + 28)], fill=NAVY2)
        d.polygon([(x + 106, y + 14), (x + 94, y + 28), (x + 118, y + 28)], fill=NAVY2)
        d.rectangle([x + 54, y + 34, x + 86, y + 40], fill=NAVY2)
    elif scene == "bars2":
        d.rectangle([x + 16, y + 6, x + 124, y + 40], fill=(240, 240, 245))
        for k in range(6):
            d.rectangle([x + 22 + k * 17, y + 6, x + 28 + k * 17, y + 40], fill=(40, 40, 48))
    elif scene == "boat":
        d.rectangle([x, y + 30, x + mw, y + 44], fill=(40, 90, 140))
        d.polygon([(x + 30, y + 32), (x + 110, y + 32), (x + 96, y + 22), (x + 44, y + 22)], fill=(240, 240, 240), outline=INK)
        d.ellipse([x + 120, y + 8, x + 134, y + 22], fill=(255, 220, 120))
    elif scene == "plane":
        d.polygon([(x + 30, y + 16), (x + 100, y + 10), (x + 120, y + 18), (x + 60, y + 24)], fill=(70, 76, 90))
        for k in range(5):
            d.rectangle([x + 46 + k * 14, y + 28 + (k % 2) * 5, x + 54 + k * 14, y + 34 + (k % 2) * 5], fill=(255, 255, 255), outline=GREY)
    elif scene == "train":
        d.rectangle([x + 18, y + 16, x + 122, y + 36], fill=(180, 40, 40))
        for k in range(4):
            d.rectangle([x + 26 + k * 24, y + 20, x + 42 + k * 24, y + 28], fill=(220, 235, 250))
        d.line([x + 12, y + 40, x + 128, y + 40], fill=INK, width=2)
    elif scene == "sun":
        d.ellipse([x + 46, y + 8, x + 84, y + 40], fill=(250, 180, 40))
        for ang in range(0, 360, 45):
            import math
            cx, cy = x + 65, y + 24
            d.line([cx + 22 * math.cos(math.radians(ang)), cy + 16 * math.sin(math.radians(ang)),
                    cx + 30 * math.cos(math.radians(ang)), cy + 22 * math.sin(math.radians(ang))], fill=(250, 150, 30), width=3)
    pin(x + 4, y + 4, n)
    cf = F(SANS_B, 10)
    cw = int(d.textlength(chip, font=cf)) + 10
    d.rectangle([x + mw - cw - 4, y + 4, x + mw - 4, y + 20], fill=RED)
    d.text((x + mw - cw + 1, y + 7), chip, font=cf, fill=(255, 255, 255))
    yy = y + 48
    d.text((x, yy), tag, font=F(SANS_B, 9.5), fill=RED)
    yy = text_block(x, yy + 13, head, F(SERIF_B, 13.5), mw - 2, leading=16, max_lines=2)
    yy = text_block(x, yy + 1, body, F(SANS, 9.8), mw - 2, leading=12.5, max_lines=4)
    d.text((x, y + 134), src, font=F(SANS, 8.5), fill=GREY)
    badge(x + mw - 84, y + 132, b)

# ---------- map + also list ----------
by = 756
d.rectangle([10, by, 330, by + 186], fill=(235, 240, 244), outline=GREY)
d.text((16, by + 4), "WHERE IT HAPPENED · PINS 1–13", font=F(SANS_B, 10), fill=RED)
# simplified continents as soft polygons
NA = [(30, 30), (70, 22), (95, 32), (88, 52), (70, 58), (58, 48), (40, 52), (30, 42)]
SA = [(62, 66), (80, 62), (86, 76), (76, 96), (66, 92), (60, 78)]
EU = [(150, 26), (178, 22), (190, 34), (172, 44), (152, 40)]
AF = [(148, 52), (182, 48), (192, 66), (178, 92), (160, 88), (148, 68)]
AS = [(190, 24), (250, 20), (285, 34), (270, 56), (240, 52), (250, 66), (230, 60), (205, 44), (192, 36)]
AU = [(252, 78), (282, 74), (288, 88), (262, 94), (250, 86)]
for poly in (NA, SA, EU, AF, AS, AU):
    d.polygon([(10 + px * 1.05, by + 16 + py * 1.62) for px, py in poly], fill=(205, 190, 150), outline=(170, 155, 120))
pins = {1: (196, 38), 2: (262, 40), 3: (222, 52), 4: (56, 44), 5: (238, 58), 6: (216, 30),
        7: (276, 28), 8: (268, 44), 9: (62, 48), 10: (168, 54), 11: (46, 58), 12: (162, 40), 13: (270, 84)}
for n, (px, py) in pins.items():
    cx, cy = 10 + px * 1.05, by + 16 + py * 1.62
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED if n <= 3 else NAVY2)
    d.text((cx, cy), str(n), font=F(SANS_B, 8.5), fill=(255, 255, 255), anchor="mm")
d.text((16, by + 172), "red = the three lead stories", font=F(SANS, 8.5), fill=GREY)

also = [
    (14, "Austria lengthens conscription 6 → 9 months", "REUTERS"), (15, "Uzbekistan: president's daughter leads ruling party", "AFP"),
    (16, "Paris: 40 nations target Russia's shadow fleet", "GOV.UK"), (17, "Beirut: Hezbollah 'day of rage', 13 arrested", "AFP"),
    (18, "Gaza hospitals run out of oxygen, fuel short", "QNA"), (19, "Myanmar monks march over ICJ Rohingya ruling", "AP"),
    (20, "Hong Kong: life terms for 3 in Abby Choi murder", "AP"), (21, "Japan Kobe court recognises same-sex marriage", "AP"),
    (22, "Okinawa: US forces get curfew after murder case", "AP"), (23, "FBI: China-linked hackers used AI on CIA", "FBI"),
    (24, "US judge bars detaining legal-status refugees", "AP"), (25, "Supreme Court rejects Maine father's appeal", "AP"),
    (26, "Energy sec.: Nvidia's Huang lost clearance", "AP"), (27, "Trump signs permitting law, Keystone XL revival", "AP"),
    (28, "Texas gunman hurts 4 deputies; child dies", "AP"), (29, "Madagascar: arrest order for Rajoelina", "AP"),
    (30, "Senegal town waits for shipwreck survivors", "AP"), (31, "DR Congo fighting a year after peace deal", "AP"),
    (32, "Milei takes Mercosur chair in Montevideo", "REUTERS"), (33, "Manila: Sara Duterte testifies at trial", "AP"),
    (34, "France arrests Swedish writer Andreas Malm", "AP"), (35, "Bitcoin plunges to $42,000 late Friday", "COINDESK"),
    (36, "Chess game 9 drawn; Sindarov leads 5½–3½", "FIDE"),
]
ax = 344
d.rectangle([ax, by, W - 10, by + 186], fill=NAVY)
d.text((ax + 10, by + 6), "ALSO ON FRIDAY 4 DECEMBER · 14–36", font=F(SANS_B, 11.5), fill=GOLD)
col_w = (W - 10 - ax - 20) // 2
for i, (n, t, out) in enumerate(also):
    col, row = divmod(i, 12)
    xx = ax + 10 + col * col_w
    yy = by + 28 + row * 13.2
    d.text((xx, yy), f"{n}", font=F(SANS_B, 9.5), fill=(255, 214, 120))
    d.text((xx + 22, yy), t, font=F(SANS, 9.3), fill=(255, 255, 255))
    d.text((xx + col_w - 4, yy + 1), out, font=F(SANS_B, 7.5), fill=(160, 180, 205), anchor="ra")

# ---------- footer ----------
fy = by + 192
d.rectangle([10, fy, W - 10, fy + 26], fill=(252, 238, 238), outline=(220, 170, 170))
d.text((16, fy + 6), "DATE CHECK · NOT 4 DECEMBER, SO LEFT OUT:  Kim Jong Un's train home from China (3 Dec UTC) · Kyiv strikes themselves (2–3 Dec; only Friday's mourning is shown) · Reagan Forum speech (5 Dec)",
       font=F(SANS, 9.3), fill=(120, 40, 40))
ly2 = fy + 30
lx = 10
for lab, desc in [("OFFICIAL", "authority's own word"), ("CONFIRMED", "2+ outlets"), ("REPORTED", "one source's account"), ("CLAIM", "one side, unverified")]:
    w = badge(lx, ly2, lab)
    d.text((lx + w + 5, ly2 + 2), desc, font=F(SANS, 9.5), fill=GREY)
    lx += w + 5 + int(d.textlength(desc, font=F(SANS, 9.5))) + 16
d.text((W - 10, ly2 + 2), "Drawings are illustrations made in code, not photos · sources as labelled", font=F(SANS, 9), fill=GREY, anchor="ra")

img.save("/home/hatch/workspace/makefun-kit/news04-r2-entry/entry.png", optimize=True)
print("saved")
