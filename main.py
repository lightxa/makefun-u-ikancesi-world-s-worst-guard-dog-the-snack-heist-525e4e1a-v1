#!/usr/bin/env python3
"""Wordless cartoon: a proud guard dog boosting a raccoon onto a snack counter.
Deterministic PIL drawing, supersampled then downscaled to 1024x1024."""
import os, math
from PIL import Image, ImageDraw

S = 3
W = 1024
INK = (58, 36, 28)
img = Image.new("RGB", (W * S, W * S), (255, 227, 179))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(b): return [sc(x) for x in b]
def pts(p): return [(sc(x), sc(y)) for x, y in p]
def ell(b, fill, outline=INK, w=7):
    d.ellipse(box(b), fill=fill, outline=outline, width=sc(w) if outline else 1)
def rrect(b, r, fill, outline=INK, w=7):
    d.rounded_rectangle(box(b), radius=sc(r), fill=fill, outline=outline, width=sc(w) if outline else 1)
def poly(p, fill, outline=INK, w=7):
    d.polygon(pts(p), fill=fill)
    if outline:
        d.line(pts(p + [p[0]]), fill=outline, width=sc(w), joint="curve")
def line(p, fill=INK, w=8):
    d.line(pts(p), fill=fill, width=sc(w), joint="curve")
    for x, y in (p[0], p[-1]):
        r = w / 2
        d.ellipse(box([x - r, y - r, x + r, y + r]), fill=fill)
def arc(b, a0, a1, fill=INK, w=8):
    d.arc(box(b), a0, a1, fill=fill, width=sc(w))
def pieslice(b, a0, a1, fill, outline=INK, w=6):
    d.pieslice(box(b), a0, a1, fill=fill, outline=outline, width=sc(w))

# ---------- kitchen ----------
d.rectangle(box([0, 0, 1024, 1024]), fill=(255, 227, 179))
# wall tiles
for x in range(0, 1025, 128):
    line([(x, 0), (x, 600)], (243, 199, 143), 4)
for y in range(0, 601, 128):
    line([(0, y), (1024, y)], (243, 199, 143), 4)
# window with moon (night raid)
rrect([742, 52, 972, 282], 26, (43, 62, 110), w=9)
line([(857, 52), (857, 282)], INK, 8); line([(742, 167), (972, 167)], INK, 8)
ell([888, 82, 942, 136], (255, 240, 170), outline=None)
ell([906, 76, 950, 128], (43, 62, 110), outline=None)
for x, y in [(782, 92), (812, 210), (920, 220), (776, 240)]:
    ell([x, y, x + 10, y + 10], (255, 255, 230), outline=None)
# hanging pans
for cx, col in [(560, (214, 90, 70)), (652, (90, 160, 170))]:
    line([(cx, 0), (cx, 66)], INK, 7)
    ell([cx - 42, 66, cx + 42, 150], col, w=8)
    ell([cx - 24, 84, cx + 24, 132], (255, 240, 210), w=5)
# floor
d.rectangle(box([0, 918, 1024, 1024]), fill=(196, 128, 84))
for x in range(-100, 1100, 170):
    line([(x, 1024), (x + 90, 918)], (170, 104, 64), 5)
line([(0, 918), (1024, 918)], INK, 8)

# counter (right half)
rrect([438, 596, 1024, 656], 18, (146, 90, 56), w=9)
d.rectangle(box([462, 656, 1024, 918]), fill=(94, 150, 140))
d.rectangle(box([462, 656, 1024, 918]), outline=INK, width=sc(8))
for x in (640, 820):
    rrect([x, 700, x + 140, 860], 16, (110, 168, 156), w=6)
    ell([x + 58, 768, x + 82, 792], (255, 210, 90), w=5)

# ---------- dog tail (behind body) ----------
line([(150, 800), (66, 760), (52, 668)], (222, 164, 92), 52)
line([(150, 800), (66, 760), (52, 668)], INK, 58)  # will be overdrawn below
line([(150, 800), (66, 760), (52, 668)], (222, 164, 92), 44)
ell([28, 624, 82, 688], (255, 246, 226), w=6)

# ---------- dog body ----------
ell([128, 452, 492, 916], (222, 164, 92), w=10)          # body
ell([212, 560, 428, 896], (255, 240, 214), w=6)          # belly
# feet
ell([120, 884, 300, 952], (222, 164, 92), w=9)
ell([330, 884, 512, 952], (222, 164, 92), w=9)
for x in (196, 238, 406, 448):
    line([(x, 902), (x, 934)], INK, 6)
# guard badge on chest
star = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    r = 52 if i % 2 == 0 else 23
    star.append((320 + r * math.cos(ang), 620 + r * math.sin(ang)))
poly(star, (255, 205, 60), w=7)
ell([306, 606, 334, 634], (255, 240, 170), w=4)

# left arm: big thumbs-up of pride
line([(180, 580), (92, 500), (88, 420)], (222, 164, 92), 62)
line([(180, 580), (92, 500), (88, 420)], INK, 70)
line([(180, 580), (92, 500), (88, 420)], (222, 164, 92), 54)
ell([52, 372, 142, 462], (255, 240, 214), w=8)           # paw
rrect([78, 286, 124, 392], 22, (255, 240, 214), w=8)     # thumb up
line([(66, 420), (128, 420)], INK, 6)


# ---------- dog head ----------
# floppy ears
ell([108, 196, 232, 470], (150, 96, 52), w=9)
ell([404, 196, 528, 470], (150, 96, 52), w=9)
ell([318 - 178, 150, 318 + 178, 512], (232, 178, 106), w=10)  # head
# muzzle
ell([214, 348, 422, 492], (255, 240, 214), w=7)
ell([272, 344, 364, 414], (58, 36, 28), outline=None)    # nose
ell([292, 356, 322, 378], (255, 255, 255), outline=None)
# dopey proud grin + tongue
arc([232, 386, 404, 500], 15, 165, INK, 9)
pieslice([282, 428, 354, 540], 0, 180, (244, 120, 140), w=7)  # tongue
line([(318, 452), (318, 512)], (200, 80, 100), 6)
# blissful half-closed eyes looking up at raccoon
arc([196, 252, 282, 330], 180, 350, INK, 11)
arc([356, 252, 442, 330], 190, 360, INK, 11)
ell([238, 282, 262, 306], INK, outline=None)
ell([398, 282, 422, 306], INK, outline=None)
# raised proud brows
arc([196, 214, 284, 286], 200, 335, INK, 10)
arc([354, 214, 442, 286], 205, 340, INK, 10)
# rosy cheeks
ell([176, 360, 236, 404], (248, 160, 130, 170), outline=None)
ell([400, 360, 460, 404], (248, 160, 130, 170), outline=None)
# guard cap, tilted
poly([(196, 196), (240, 96), (420, 84), (452, 196)], (52, 84, 140), w=9)
poly([(168, 196), (480, 196), (500, 232), (148, 232)], (38, 62, 108), w=8)
ell([300, 118, 348, 166], (255, 205, 60), w=6)
# red collar
arc([196, 452, 440, 560], 20, 160, (214, 64, 64), 26)

# ---------- raccoon on the counter ----------
# striped tail curling right
for i, (cx, cy, r) in enumerate([(872, 560, 56), (918, 516, 50), (944, 456, 44), (946, 398, 38)]):
    ell([cx - r, cy - r, cx + r, cy + r], (120, 124, 134) if i % 2 == 0 else (66, 68, 80), w=7)
# body leaning over loot
ell([612, 404, 884, 640], (150, 154, 166), w=10)
ell([676, 472, 828, 628], (226, 228, 234), w=6)
# feet on counter
ell([632, 596, 724, 648], (90, 92, 104), w=7)
ell([792, 596, 884, 648], (90, 92, 104), w=7)
# ears
poly([(664, 330), (676, 252), (734, 300)], (120, 124, 134), w=8)
poly([(824, 300), (884, 252), (892, 334)], (120, 124, 134), w=8)
poly([(682, 312), (690, 278), (716, 302)], (244, 170, 180), outline=None)
poly([(842, 302), (868, 278), (876, 314)], (244, 170, 180), outline=None)
# head
ell([640, 262, 916, 500], (168, 172, 184), w=10)
# mask
poly([(648, 348), (720, 318), (778, 344), (838, 318), (908, 348),
      (896, 414), (830, 440), (778, 420), (724, 440), (660, 414)], (52, 54, 68), w=6)
# muzzle
ell([716, 398, 840, 490], (240, 240, 244), w=6)
ell([756, 402, 800, 440], (40, 34, 40), outline=None)
# sly pleased grin, one fang
arc([724, 416, 832, 492], 20, 160, INK, 8)
poly([(800, 452), (820, 452), (810, 482)], (255, 255, 255), w=4)
# eyes: smug sideways glance at viewer
ell([692, 352, 740, 404], (255, 255, 255), outline=None)
ell([816, 352, 864, 404], (255, 255, 255), outline=None)
ell([712, 366, 736, 396], INK, outline=None)
ell([836, 366, 860, 396], INK, outline=None)
ell([720, 370, 730, 382], (255, 255, 255), outline=None)
ell([844, 370, 854, 382], (255, 255, 255), outline=None)
arc([688, 330, 744, 372], 200, 330, INK, 8)   # smug lids
arc([812, 330, 868, 372], 210, 340, INK, 8)
pieslice([690, 350, 742, 402], 180, 360, (52, 54, 68), outline=None)
pieslice([814, 350, 866, 402], 180, 360, (52, 54, 68), outline=None)
ell([664, 420, 716, 456], (248, 160, 150, 160), outline=None)
ell([842, 420, 894, 456], (248, 160, 150, 160), outline=None)

# loot sack dragged in front, overflowing
ell([478, 462, 702, 652], (178, 132, 84), w=9)
poly([(520, 470), (660, 470), (688, 560), (492, 560)], (190, 144, 92), outline=None)
arc([520, 430, 660, 530], 180, 360, INK, 8)
line([(520, 512), (660, 512)], (140, 98, 58), 10)
# cookies + cheese + sausage poking out of sack
for cx, cy in [(548, 452), (606, 434), (640, 472)]:
    ell([cx - 34, cy - 34, cx + 34, cy + 34], (222, 164, 92), w=7)
    for dx, dy in [(-14, -8), (10, 6), (-2, 16), (16, -14)]:
        ell([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6], (96, 58, 36), outline=None)
poly([(600, 560), (676, 516), (676, 584)], (255, 205, 70), w=7)
for cx, cy, r in [(634, 552, 9), (654, 540, 7)]:
    ell([cx - r, cy - r, cx + r, cy + r], (232, 168, 40), outline=None)
# raccoon arm hugging the sack, other paw waving thanks
line([(660, 500), (596, 540), (566, 590)], INK, 52)
line([(660, 500), (596, 540), (566, 590)], (150, 154, 166), 40)
ell([532, 562, 600, 622], (90, 92, 104), w=7)
line([(852, 470), (934, 404), (952, 330)], INK, 52)
line([(852, 470), (934, 404), (952, 330)], (150, 154, 166), 40)
ell([916, 288, 984, 356], (90, 92, 104), w=7)
for dx in (-18, 0, 18):
    line([(950 + dx, 300), (950 + dx * 1.6, 262)], INK, 7)

# tipped cookie jar + spilled cookies on counter
rrect([872, 520, 986, 612], 20, (190, 226, 232), w=8)
ell([856, 516, 900, 616], (150, 200, 210), w=7)
for cx, cy in [(838, 624), (782, 636), (908, 636), (700, 642)]:
    ell([cx - 26, cy - 16, cx + 26, cy + 16], (222, 164, 92), w=6)
    ell([cx - 6, cy - 5, cx + 6, cy + 7], (96, 58, 36), outline=None)
# dog paw in FRONT, visibly cupping the raccoon up onto the counter
line([(452, 640), (560, 648), (646, 620)], INK, 72)
line([(452, 640), (560, 648), (646, 620)], (222, 164, 92), 58)
ell([600, 584, 706, 656], (255, 240, 214), w=8)
for x in (632, 662):
    line([(x, 602), (x, 638)], INK, 6)
# sausage string the dog is proudly handing over
for i, (cx, cy) in enumerate([(520, 560), (556, 528), (596, 504)]):
    ell([cx - 30, cy - 18, cx + 30, cy + 18], (196, 84, 72), w=6)
line([(500, 578), (520, 560), (556, 528), (596, 504), (622, 486)], INK, 5)
# crumbs trail toward dog
for cx, cy, r in [(470, 660, 8), (430, 700, 7), (486, 720, 6), (404, 752, 8), (520, 690, 6)]:
    ell([cx - r, cy - r, cx + r, cy + r], (200, 140, 80), outline=None)
# sparkle hearts of pure pride
for cx, cy, s in [(548, 262, 34), (612, 176, 26), (486, 150, 20)]:
    poly([(cx, cy + s), (cx - s, cy - s * 0.2), (cx - s * 0.45, cy - s),
          (cx, cy - s * 0.35), (cx + s * 0.45, cy - s), (cx + s, cy - s * 0.2)],
         (244, 110, 140), w=5)

out = img.resize((W, W), Image.LANCZOS)
os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
out.save(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png"), optimize=True)
print("wrote entry.png 1024x1024")
