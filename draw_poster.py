#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024 PNG).

Flat vector-style front page, drawn only with Pillow. No network, no photos.
All facts come from the task brief; nothing is invented here.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, f, x, y, max_w, fill, leading=None, align="left"):
    lines = wrap(d, text, f, max_w)
    lh = leading or int(f.size * 1.22)
    for i, ln in enumerate(lines):
        if align == "center":
            lx = x + (max_w - d.textlength(ln, font=f)) / 2
        else:
            lx = x
        d.text((lx, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh


def rrect(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), "#F4EFE6")
d = ImageDraw.Draw(img)

NAVY = "#12233F"
GOLD = "#E8A90C"
INK = "#1B1B1B"
PAPER = "#F4EFE6"
RED = "#C0392B"
BLUE = "#1F618D"
TEAL = "#117A65"
GREEN = "#1E8449"

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 128], fill=NAVY)
d.rectangle([0, 128, W, 134], fill=GOLD)
f_date = font(BOLD, 58)
d.text((W / 2, 16), "THURSDAY 3 DECEMBER 2026", font=f_date,
       fill="white", anchor="ma")
f_sub = font(BOLD, 21)
d.text((W / 2, 84), "T H E   W O R L D ' S   N E W S   I N   O N E   I M A G E",
       font=f_sub, fill=GOLD, anchor="ma")

# ---------------------------------------------------------------- panels
M = 24           # outer margin
GAP = 12         # gap between panels
COLW = (W - 2 * M - GAP) // 2   # 476

PANEL_FILL = "white"
PANEL_EDGE = "#D8D2C4"


def panel(x0, y0, x1, y1):
    rrect(d, [x0, y0, x1, y1], 10, fill=PANEL_FILL, outline=PANEL_EDGE, width=2)
    return x0, y0, x1, y1


def tag(x, y, text, color):
    f = font(BOLD, 17)
    tw = d.textlength(text, font=f) + 20
    rrect(d, [x, y, x + tw, y + 28], 6, fill=color)
    d.text((x + 10, y + 4), text, font=f, fill="white")
    return tw


# ================================================================ 1. KYIV
x0, y0, x1, y1 = panel(M, 146, W - M, 392)
tag(x0 + 16, y0 + 14, "KYIV  ·  EUROPE", RED)
# --- skyline + explosion icon, left side
ix, iy = x0 + 18, y0 + 56
# buildings
d.rectangle([ix, iy + 70, ix + 52, iy + 150], fill="#2C3E50")
d.rectangle([ix + 60, iy + 40, ix + 108, iy + 150], fill="#34495E")
d.rectangle([ix + 116, iy + 85, ix + 160, iy + 150], fill="#2C3E50")
d.rectangle([ix + 168, iy + 55, ix + 208, iy + 150], fill="#34495E")
# lit windows
for bx in (ix + 8, ix + 68, ix + 124, ix + 176):
    for wy in (iy + 82, iy + 108, iy + 132):
        d.rectangle([bx, wy, bx + 12, wy + 10], fill="#F5C542")
# explosion starburst above skyline
cx, cy = ix + 112, iy + 30
pts = []
for i in range(16):
    ang = math.pi * i / 8
    r = 40 if i % 2 == 0 else 18
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
d.polygon(pts, fill="#F39C12")
d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill="#E74C3C")
# smoke
d.ellipse([ix + 162, iy + 2, ix + 198, iy + 34], fill="#B0B7BD")
d.ellipse([ix + 182, iy - 10, ix + 214, iy + 18], fill="#95A5A6")
# --- text, right of icon
tx = x0 + 258
f_h = font(BOLD, 42)
d.text((tx, y0 + 52), "Strikes hit Kyiv", font=f_h, fill=INK)
f_b = font(REG, 27)
draw_wrapped(d, "Russian drones and missiles struck central Kyiv in "
             "daylight; debris damaged the German embassy and hit "
             "the National Opera. At least 17 people killed "
             "across Ukraine.",
             f_b, tx, y0 + 108, x1 - tx - 20, "#333333", leading=34)

# ================================================================ 2. NVIDIA
x0, y0, x1, y1 = panel(M, 404, M + COLW, 640)
tag(x0 + 14, y0 + 12, "WASHINGTON  ·  USA", BLUE)
# chip icon, left
ix, iy = x0 + 16, y0 + 52
d.rectangle([ix - 6, iy + 18, ix + 118, iy + 30], fill=GOLD)   # pins row
for px in range(ix + 2, ix + 112, 18):
    d.rectangle([px, iy + 8, px + 8, iy + 18], fill=GOLD)
    d.rectangle([px, iy + 118, px + 8, iy + 128], fill=GOLD)
d.rectangle([ix, iy + 18, ix + 112, iy + 118], fill="#1A1A2E")
d.rectangle([ix + 22, iy + 40, ix + 90, iy + 96], fill="#0F9D58")
d.rectangle([ix + 38, iy + 56, ix + 74, iy + 80], fill="white")
# text
tx = x0 + 146
f_h = font(BOLD, 27)
draw_wrapped(d, "Nvidia chief grilled 12 hours", f_h, tx, y0 + 52,
             x1 - tx - 14, INK, leading=32)
f_b = font(REG, 21)
draw_wrapped(d, "Jensen Huang questioned by House committees over "
             "chip sales to China; accused of \u201cwillful blindness\u201d.",
             f_b, tx, y0 + 128, x1 - tx - 14, "#333333", leading=26)

# ================================================================ 3. HORMUZ
x0, y0, x1, y1 = panel(M + COLW + GAP, 404, W - M, 640)
tag(x0 + 14, y0 + 12, "STRAIT OF HORMUZ", TEAL)
# tanker icon, left
ix, iy = x0 + 16, y0 + 52
d.polygon([(ix, iy + 78), (ix + 112, iy + 78), (ix + 100, iy + 104),
           (ix + 12, iy + 104)], fill="#7B2D26")              # hull
d.rectangle([ix + 8, iy + 52, ix + 44, iy + 78], fill="#2E86C1")
d.rectangle([ix + 50, iy + 60, ix + 86, iy + 78], fill="#F39C12")
d.rectangle([ix + 88, iy + 44, ix + 104, iy + 78], fill="#EAF2F8")  # bridge
d.rectangle([ix + 92, iy + 36, ix + 96, iy + 44], fill="#C0392B")
# waves
for wy in (iy + 112, iy + 124):
    for wx in range(ix, ix + 112, 28):
        d.arc([wx, wy, wx + 28, wy + 14], 180, 360, fill="#2E86C1", width=4)
# mine (spiky circle) in the water
mx, my = ix + 92, iy + 118
for a in range(0, 360, 45):
    ang = math.radians(a)
    d.line([(mx + 8 * math.cos(ang), my + 8 * math.sin(ang)),
            (mx + 14 * math.cos(ang), my + 14 * math.sin(ang))],
           fill="#1B1B1B", width=3)
d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill="#1B1B1B")
# text
tx = x0 + 146
f_h = font(BOLD, 27)
draw_wrapped(d, "More tankers hit mines", f_h, tx, y0 + 52,
             x1 - tx - 14, INK, leading=32)
f_b = font(REG, 21)
draw_wrapped(d, "Iran says two more tankers struck mines near the "
             "strait; Brent crude closed at $93.01, up 0.4%.",
             f_b, tx, y0 + 128, x1 - tx - 14, "#333333", leading=26)

# ================================================================ 4. BEIJING
x0, y0, x1, y1 = panel(M, 652, M + COLW, 888)
tag(x0 + 14, y0 + 12, "BEIJING  ·  ASIA", RED)
# train + flags icon, left
ix, iy = x0 + 16, y0 + 52
# flag poles
d.line([(ix + 14, iy + 6), (ix + 14, iy + 46)], fill="#7B241C", width=4)
d.line([(ix + 98, iy + 6), (ix + 98, iy + 46)], fill="#7B241C", width=4)
d.polygon([(ix + 14, iy + 6), (ix + 52, iy + 14), (ix + 14, iy + 24)],
          fill="#C0392B")                                       # red flag
d.polygon([(ix + 98, iy + 6), (ix + 60, iy + 14), (ix + 98, iy + 24)],
          fill="#1F618D")                                       # blue flag
d.ellipse([ix + 24, iy + 12, ix + 30, iy + 18], fill=GOLD)      # star dot
# train front
d.rounded_rectangle([ix, iy + 48, ix + 112, iy + 122], radius=12, fill="#B03A2E")
d.rectangle([ix + 12, iy + 60, ix + 48, iy + 84], fill="#AED6F1")
d.rectangle([ix + 64, iy + 60, ix + 100, iy + 84], fill="#AED6F1")
d.ellipse([ix + 46, iy + 92, ix + 66, iy + 106], fill=GOLD)
d.rectangle([ix + 6, iy + 122, ix + 106, iy + 130], fill="#1B1B1B")
# text
tx = x0 + 146
f_h = font(BOLD, 27)
draw_wrapped(d, "Kim's first state visit to China ends", f_h, tx, y0 + 52,
             x1 - tx - 14, INK, leading=32)
f_b = font(REG, 21)
draw_wrapped(d, "Kim Jong Un received by Xi Jinping; the visit ran "
             "1\u20133 December and he heads home Thursday.",
             f_b, tx, y0 + 128, x1 - tx - 14, "#333333", leading=26)

# ================================================================ 5. CONGO
x0, y0, x1, y1 = panel(M + COLW + GAP, 652, W - M, 888)
tag(x0 + 14, y0 + 12, "CONGO  ·  AFRICA", GREEN)
# syringe + vial icon, left
ix, iy = x0 + 16, y0 + 52
# vial
d.rounded_rectangle([ix + 8, iy + 78, ix + 44, iy + 126], radius=6, fill="#AED6F1",
                    outline="#1F618D", width=3)
d.rectangle([ix + 16, iy + 70, ix + 36, iy + 80], fill="#1F618D")
d.rectangle([ix + 13, iy + 100, ix + 39, iy + 122], fill="#2E86C1")
# syringe (diagonal)
d.line([(ix + 62, iy + 118), (ix + 88, iy + 92)], fill="#7F8C8D", width=4)
d.line([(ix + 88, iy + 92), (ix + 108, iy + 72)], fill="#B0B7BD", width=3)
d.polygon([(ix + 56, iy + 104), (ix + 72, iy + 88), (ix + 88, iy + 104),
           (ix + 72, iy + 120)], fill="#EAF2F8", outline="#1B1B1B")
d.line([(ix + 44, iy + 116), (ix + 58, iy + 102)], fill="#1B1B1B", width=4)
d.line([(ix + 108, iy + 72), (ix + 118, iy + 62)], fill="#1B1B1B", width=2)
# text
tx = x0 + 146
f_h = font(BOLD, 27)
draw_wrapped(d, "First Ebola vaccine trial doses", f_h, tx, y0 + 52,
             x1 - tx - 14, INK, leading=32)
f_b = font(REG, 21)
draw_wrapped(d, "Doses given in Bunia, Congo, against the Bundibugyo "
             "strain; the outbreak has killed 6,000+ people.",
             f_b, tx, y0 + 128, x1 - tx - 14, "#333333", leading=26)

# ================================================================ brief strip
d.rectangle([0, 900, W, H], fill=NAVY)
d.rectangle([0, 900, W, 906], fill=GOLD)
f_also = font(BOLD, 19)
d.text((M, 916), "ALSO TODAY", font=f_also, fill=GOLD)
f_br = font(REG, 21)
briefs = [
    "Trump: US needs no deal with Iran to end war",
    "UN rights chief urges action on Lebanon war-crimes report",
    "Yen slips past 160 to the dollar",
]
by = 916
for b in briefs:
    d.text((M + 150, by), "\u2022  " + b, font=f_br, fill="white")
    by += 32

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
