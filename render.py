#!/usr/bin/env python3
"""Render art.png (1024x1024) for 'World's Worst Alarm Clock: Wake the Cat'.

Build-time only (Pillow). The submitted entrypoint main.py is stdlib-only and
copies the pre-rendered art.png to /output/entry.png.

Scene, no text anywhere: a frantic red twin-bell alarm clock screams through a
megaphone and crashes cymbals at a huge orange cat; every sound wave flattens
against the cat's translucent sleep bubble. The cat, wearing earplugs, sleeps
blissfully on a cushion amid a graveyard of defeated alarm clocks, a crowing
rooster, and fire-truck lights strobing through the window.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

random.seed(20261217)
U = 2                      # supersample factor; design space is 1024x1024
W = 1024 * U
img = Image.new("RGB", (W, W), (38, 44, 84))
d = ImageDraw.Draw(img, "RGBA")


def B(x0, y0, x1, y1):
    return [x0 * U, y0 * U, x1 * U, y1 * U]


def P(pts):
    return [(x * U, y * U) for x, y in pts]


def ell(x0, y0, x1, y1, **kw):
    if "width" in kw:
        kw["width"] = max(1, int(kw["width"] * U))
    d.ellipse(B(x0, y0, x1, y1), **kw)


def rect(x0, y0, x1, y1, **kw):
    if "width" in kw:
        kw["width"] = max(1, int(kw["width"] * U))
    d.rectangle(B(x0, y0, x1, y1), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    if "width" in kw:
        kw["width"] = max(1, int(kw["width"] * U))
    d.rounded_rectangle(B(x0, y0, x1, y1), radius=r * U, **kw)


def line(pts, fill, width=3):
    d.line(P(pts), fill=fill, width=max(1, int(width * U)), joint="curve")


def poly(pts, **kw):
    d.polygon(P(pts), **kw)


def arc(x0, y0, x1, y1, a0, a1, fill, width=4):
    d.arc(B(x0, y0, x1, y1), a0, a1, fill=fill, width=max(1, int(width * U)))


def pieslice(x0, y0, x1, y1, a0, a1, **kw):
    d.pieslice(B(x0, y0, x1, y1), a0, a1, **kw)


INK = (43, 32, 52, 255)
CREAM = (255, 243, 214, 255)

# ---------------------------------------------------------------- wall
for y in range(0, 760):
    t = y / 760
    r = int(34 + 58 * t)
    g = int(42 + 44 * t)
    b = int(88 + 30 * t)
    rect(0, y, 1024, y + 1, fill=(r, g, b, 255))
# wallpaper: diamond lattice + dots + tiny crescents
for gy in range(28, 750, 56):
    for gx in range(28, 1024, 56):
        off = 28 if (gy // 56) % 2 else 0
        x = gx + off
        if x > 1010:
            continue
        poly([(x, gy - 9), (x + 9, gy), (x, gy + 9), (x - 9, gy)],
             outline=(120, 130, 190, 90), width=2)
        ell(x - 2.5, gy - 2.5, x + 2.5, gy + 2.5, fill=(255, 205, 130, 110))
for _ in range(90):  # faint stars on the wall
    x, y = random.uniform(10, 1014), random.uniform(10, 720)
    s = random.uniform(2, 5)
    line([(x - s, y), (x + s, y)], (255, 240, 200, 70), 1.6)
    line([(x, y - s), (x, y + s)], (255, 240, 200, 70), 1.6)

# fire-truck strobe glow through the right side of the wall
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(B(700, -160, 1180, 330), fill=(255, 60, 60, 66))
gd.ellipse(B(560, -200, 980, 260), fill=(70, 120, 255, 58))
glow = glow.filter(ImageFilter.GaussianBlur(60 * U // 2))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---------------------------------------------------------------- window (top-left) + dawn + rooster sill
rect(56, 52, 356, 334, fill=(24, 30, 66, 255), outline=(150, 104, 64, 255), width=10)
for y in range(62, 324):  # dawn gradient inside window
    t = (y - 62) / 262
    rect(66, y, 346, y + 1, fill=(int(52 + 203 * t), int(70 + 120 * t),
                                  int(140 - 40 * t), 255))
ell(96, 196, 226, 326, fill=(255, 214, 120, 255))            # rising sun
ell(96, 196, 226, 326, outline=(255, 170, 80, 255), width=5)
for i in range(12):                                          # sun rays
    a = i * math.pi / 6 + 0.2
    line([(161 + 78 * math.cos(a), 261 + 78 * math.sin(a)),
          (161 + 100 * math.cos(a), 261 + 100 * math.sin(a))],
         (255, 190, 90, 200), 6)
for cx, cy, s in [(250, 120, 1.0), (120, 150, 0.8), (300, 210, 0.7)]:  # clouds
    for dx, dy, r in [(-34, 6, 26), (0, -8, 34), (36, 6, 26), (0, 12, 30)]:
        ell(cx + (dx - r) * s, cy + (dy - r * 0.62) * s,
            cx + (dx + r) * s, cy + (dy + r * 0.62) * s,
            fill=(255, 226, 205, 235))
line([(206, 56), (206, 330)], (150, 104, 64, 255), 9)        # mullions
line([(60, 196), (352, 196)], (150, 104, 64, 255), 9)
# distant rooftops silhouette
poly([(66, 324), (66, 292), (120, 292), (120, 272), (168, 292), (220, 292),
      (220, 282), (282, 282), (282, 300), (346, 300), (346, 324)],
     fill=(58, 52, 96, 255))
for wx in range(84, 340, 26):                                # lit windows
    for wy in (298, 310):
        if random.random() < 0.75:
            rect(wx, wy, wx + 11, wy + 14, fill=(255, 205, 110, 255))
rect(40, 330, 372, 352, fill=(170, 118, 72, 255), outline=INK, width=4)  # sill
line([(40, 341), (372, 341)], (120, 80, 46, 255), 3)

# rooster crowing on the sill, leaning toward the cat
rx, ry = 298, 330
poly([(rx - 52, ry - 66), (rx - 96, ry - 128), (rx - 66, ry - 60),
      (rx - 104, ry - 92), (rx - 58, ry - 44)], fill=(38, 120, 110, 255),
     outline=INK, width=4)                                   # tail feathers
poly([(rx - 46, ry - 58), (rx - 78, ry - 140), (rx - 44, ry - 66)],
     fill=(64, 170, 140, 255), outline=INK, width=4)
ell(rx - 58, ry - 92, rx + 34, ry - 8, fill=(245, 240, 228, 255),
    outline=INK, width=5)                                    # body
arc(rx - 44, ry - 84, rx + 6, ry - 24, 300, 130, (210, 190, 160, 255), 5)
for i in range(4):                                           # wing stripes
    arc(rx - 46 + i * 4, ry - 78 + i * 3, rx - 2, ry - 30, 320, 120,
        (196, 170, 140, 255), 4)
ell(rx + 8, ry - 140, rx + 62, ry - 86, fill=(245, 240, 228, 255),
    outline=INK, width=5)                                    # head
for dx, dy, r in [(14, -146, 13), (32, -156, 15), (50, -146, 12)]:  # comb
    ell(rx + dx - r, ry + dy - r, rx + dx + r, ry + dy + r,
        fill=(228, 52, 62, 255), outline=INK, width=4)
poly([(rx + 58, ry - 122), (rx + 96, ry - 108), (rx + 58, ry - 98)],
     fill=(250, 176, 44, 255), outline=INK, width=4)         # open beak top
poly([(rx + 58, ry - 100), (rx + 88, ry - 84), (rx + 54, ry - 88)],
     fill=(240, 150, 36, 255), outline=INK, width=4)         # beak bottom
ell(rx + 40, ry - 96, rx + 56, ry - 66, fill=(228, 52, 62, 255),
    outline=INK, width=4)                                    # wattle
ell(rx + 30, ry - 126, rx + 44, ry - 112, fill=INK)          # squeezed eye
line([(rx + 26, ry - 132), (rx + 48, ry - 124)], INK, 5)
for lx in (rx - 26, rx + 6):                                 # legs + feet
    line([(lx, ry - 12), (lx, ry + 2)], (250, 176, 44, 255), 6)
    for toe in (-12, 0, 12):
        line([(lx, ry + 2), (lx + toe, ry + 8)], (250, 176, 44, 255), 4)
for i, rr in enumerate((34, 58, 82)):                        # crow arcs
    arc(rx + 78 - rr, ry - 108 - rr, rx + 78 + rr, ry - 108 + rr,
        -52, 40, (255, 220, 130, 220 - i * 55), 7 - i)

# wall details: fish portrait, swinging lamp, shelf of trophies
rrect(420, 70, 560, 196, 8, fill=(250, 238, 210, 255), outline=(150, 104, 64, 255), width=8)
poly([(452, 133), (500, 104), (536, 133), (500, 162)], fill=(96, 178, 220, 255),
     outline=INK, width=4)
poly([(452, 133), (430, 112), (430, 154)], fill=(70, 140, 190, 255), outline=INK, width=4)
ell(512, 124, 524, 136, fill=INK)
arc(516, 130, 540, 148, 300, 80, INK, 4)
for bx, by in [(446, 96), (466, 84), (528, 92)]:
    ell(bx, by, bx + 12, by + 12, outline=(120, 190, 230, 255), width=3)
line([(648, 0), (668, 108)], INK, 5)                         # lamp cord (swinging)
poly([(622, 158), (714, 158), (692, 106), (644, 106)], fill=(240, 120, 90, 255),
     outline=INK, width=5)
ell(652, 146, 684, 178, fill=(255, 226, 140, 255), outline=INK, width=4)
for i in range(7):
    a = math.radians(20 + i * 23)
    line([(668 + 46 * math.cos(a), 162 + 40 * math.sin(a)),
          (668 + 62 * math.cos(a), 162 + 54 * math.sin(a))],
         (255, 220, 130, 190), 5)
rect(806, 96, 992, 114, fill=(150, 104, 64, 255), outline=INK, width=4)  # shelf
for i, (tx, tc) in enumerate([(836, (250, 196, 60)), (896, (200, 205, 215)),
                              (950, (220, 140, 80))]):       # trophies
    poly([(tx - 20, 96), (tx + 20, 96), (tx + 14, 58), (tx - 14, 58)],
         fill=tc + (255,), outline=INK, width=4)
    rect(tx - 4, 44, tx + 4, 58, fill=tc + (255,), outline=INK, width=3)
    rect(tx - 14, 36, tx + 14, 46, fill=tc + (255,), outline=INK, width=3)
    arc(tx - 34, 58, tx - 6, 92, 90, 270, tc + (255,), 6)
    arc(tx + 6, 58, tx + 34, 92, 270, 90, tc + (255,), 6)

# ---------------------------------------------------------------- floor + rug
for y in range(752, 1024):
    t = (y - 752) / 272
    rect(0, y, 1024, y + 1, fill=(int(122 + 40 * t), int(82 + 26 * t),
                                  int(54 + 16 * t), 255))
rect(0, 744, 1024, 758, fill=(96, 62, 40, 255))              # skirting
for i, fy in enumerate(range(786, 1024, 40)):                # plank seams + grain
    line([(0, fy), (1024, fy)], (88, 56, 34, 255), 4)
    for _ in range(26):
        gx = random.uniform(0, 980)
        gl = random.uniform(24, 90)
        gy = fy + random.uniform(6, 32)
        arc(gx, gy - 5, gx + gl, gy + 5, 180, 360, (104, 68, 42, 160), 2)
    for jx in range((i * 173) % 340, 1024, 340):             # plank joints
        line([(jx, fy), (jx, fy + 40)], (88, 56, 34, 255), 4)
ell(372, 806, 1010, 1006, fill=(146, 58, 84, 255), outline=INK, width=5)  # rug
ell(404, 828, 978, 984, outline=(240, 190, 120, 255), width=6)
ell(440, 850, 942, 962, outline=(240, 190, 120, 170), width=4)
for i in range(28):                                          # rug diamonds
    a = i * math.pi / 14
    x, y = 691 + 262 * math.cos(a), 906 + 66 * math.sin(a)
    poly([(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)],
         fill=(240, 190, 120, 255))
ell(30, 856, 470, 986, fill=(52, 96, 110, 255), outline=INK, width=5)     # left mat
ell(56, 874, 444, 968, outline=(150, 220, 205, 200), width=5)
for i in range(16):
    a = i * math.pi / 8
    x, y = 250 + 178 * math.cos(a), 921 + 40 * math.sin(a)
    ell(x - 6, y - 6, x + 6, y + 6, fill=(150, 220, 205, 220))

# ---------------------------------------------------------------- cat cushion + huge sleepy orange cat
ell(452, 742, 996, 936, fill=(88, 140, 168, 255), outline=INK, width=6)  # cushion
ell(452, 742, 996, 936, outline=(60, 104, 130, 255), width=16)
for i in range(22):                                          # cushion stitching
    a = i * math.pi / 11
    x, y = 724 + 248 * math.cos(a), 839 + 82 * math.sin(a)
    ell(x - 5, y - 5, x + 5, y + 5, fill=(255, 226, 170, 255))
for tx in range(500, 980, 44):                               # cushion tassels
    line([(tx, 918), (tx - 6, 948)], (240, 190, 90, 255), 5)
    ell(tx - 11, 944, tx + 1, 958, fill=(240, 190, 90, 255), outline=INK, width=3)

CAT = (244, 146, 52, 255)
CAT_D = (214, 106, 34, 255)
CAT_L = (255, 196, 120, 255)
# tail wrapped around the front, striped
arc(470, 668, 990, 920, 8, 178, CAT, 58)
arc(470, 668, 990, 920, 8, 178, INK, 4)
for i in range(9):                                           # tail stripes
    a = math.radians(24 + i * 16)
    x, y = 730 + 258 * math.cos(a), 794 + 124 * math.sin(a)
    line([(x - 16 * math.sin(a), y - 24), (x + 16 * math.sin(a), y + 24)],
         CAT_D, 13)
ell(936, 742, 992, 798, fill=CAT_L, outline=INK, width=5)    # tail tip
# body: one enormous curled loaf
ell(516, 470, 986, 856, fill=CAT, outline=INK, width=7)
ell(580, 640, 920, 850, fill=CAT_L)                          # belly glow
for i in range(7):                                           # back stripes
    x = 648 + i * 46
    arc(x - 30, 470 + (i % 2) * 16, x + 30, 590, 215, 325, CAT_D, 16)
for i in range(5):                                           # flank stripes
    arc(896, 566 + i * 44, 1004, 656 + i * 44, 255, 55, CAT_D, 11)
# hind paw sticking out, toes up
ell(856, 796, 972, 876, fill=CAT, outline=INK, width=6)
for i in range(4):
    ell(884 + i * 24, 782, 906 + i * 24, 816, fill=CAT_L, outline=INK, width=4)
ell(892, 824, 940, 862, fill=(250, 160, 170, 255))           # paw pad
# head resting on front paws, facing viewer-left
ell(486, 520, 772, 788, fill=CAT, outline=INK, width=7)
poly([(516, 566), (492, 452), (592, 516)], fill=CAT, outline=INK, width=6)   # ear L
poly([(522, 548), (508, 478), (568, 520)], fill=(250, 170, 180, 255))
poly([(676, 522), (748, 428), (766, 552)], fill=CAT, outline=INK, width=6)  # ear R
poly([(692, 520), (736, 460), (748, 536)], fill=(250, 170, 180, 255))
for i in range(5):                                           # forehead stripes
    x = 574 + i * 30
    line([(x, 528), (x - 4, 574)], CAT_D, 12)
ell(540, 640, 726, 786, fill=CAT_L)                          # muzzle patch
# blissfully closed eyes (happy downward arcs) + brows
arc(528, 596, 606, 656, 15, 165, INK, 11)
arc(656, 596, 734, 656, 15, 165, INK, 11)
arc(532, 572, 602, 612, 200, 330, CAT_D, 8)
arc(660, 572, 730, 612, 210, 340, CAT_D, 8)
poly([(612, 668), (650, 668), (631, 692)], fill=(238, 110, 130, 255),
     outline=INK, width=4)                                   # nose
arc(584, 676, 632, 722, 10, 150, INK, 8)                     # contented smile
arc(630, 676, 678, 722, 30, 170, INK, 8)
ell(628, 700, 660, 730, fill=(250, 140, 155, 255), outline=INK, width=4)  # tongue tip
for sx, sy in [(512, 700), (748, 700)]:                      # blush
    for i in range(4):
        line([(sx + i * 9, sy), (sx + i * 9 - 8, sy + 16)],
             (248, 140, 120, 200), 5)
for side in (-1, 1):                                         # whiskers
    for i, dy in enumerate((-14, 4, 22)):
        x0 = 631 + side * 52
        line([(x0, 688 + dy), (x0 + side * (96 + i * 10), 676 + dy * 2)],
             (255, 250, 240, 235), 5)
# earplugs with a cord — the punchline
for ex, ey in [(512, 560), (748, 548)]:
    ell(ex - 22, ey - 22, ex + 22, ey + 22, fill=(40, 190, 180, 255),
        outline=INK, width=5)
    ell(ex - 9, ey - 9, ex + 9, ey + 9, fill=(170, 240, 232, 255))
arc(512, 520, 748, 800, 18, 162, (40, 190, 180, 255), 6)     # plug cord under chin
# front paws tucked under chin
ell(520, 736, 656, 812, fill=CAT, outline=INK, width=6)
ell(630, 736, 766, 812, fill=CAT, outline=INK, width=6)
for px in (556, 592, 666, 702):
    line([(px, 748), (px, 782)], CAT_D, 7)
# sleep bubbles + crescent moons rising (no letters, ever)
for bx, by, br in [(560, 452, 17), (520, 398, 24), (548, 330, 33), (506, 252, 44)]:
    ell(bx - br, by - br, bx + br, by + br, fill=(190, 225, 255, 90),
        outline=(220, 242, 255, 230), width=5)
    arc(bx - br * 0.62, by - br * 0.62, bx + br * 0.3, by + br * 0.3,
        120, 260, (255, 255, 255, 240), 6)
for mx, my, ms in [(648, 420, 26), (706, 344, 34), (786, 282, 26), (860, 356, 20)]:
    pieslice(mx - ms, my - ms, mx + ms, my + ms, 65, 295, fill=(255, 220, 120, 255))
    ell(mx - ms * 0.1, my - ms * 0.82, mx + ms * 1.15, my + ms * 0.82,
        fill=(52, 58, 104, 255))

# translucent sleep bubble shielding the cat (drawn over cat, under waves)
shield = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(shield)
sd.ellipse(B(448, 396, 1010, 930), fill=(170, 220, 255, 46),
           outline=(215, 245, 255, 215), width=6 * U)
sd.arc(B(500, 430, 760, 700), 110, 215, fill=(255, 255, 255, 200), width=10 * U)
img.paste(Image.alpha_composite(img.convert("RGBA"), shield).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---------------------------------------------------------------- graveyard of defeated clocks (bottom-left)
def mini_clock(cx, cy, r, body, tilt=0, dead=True):
    ell(cx - r, cy - r, cx + r, cy + r, fill=body, outline=INK, width=5)
    ell(cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78,
        fill=CREAM, outline=INK, width=4)
    for i in range(12):
        a = i * math.pi / 6 + tilt
        line([(cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)),
              (cx + r * 0.72 * math.cos(a), cy + r * 0.72 * math.sin(a))], INK, 4)
    for a, ln in [(tilt - 1.9, 0.42), (tilt + 0.6, 0.6)]:
        line([(cx, cy), (cx + r * ln * math.cos(a), cy + r * ln * math.sin(a))],
             INK, 6)
    ell(cx - 6, cy - 6, cx + 6, cy + 6, fill=INK)
    for s in (-1, 1):                                        # bells
        bx, by = cx + s * r * 0.72, cy - r * 0.86
        pieslice(bx - r * 0.42, by - r * 0.42, bx + r * 0.42, by + r * 0.42,
                 180, 360, fill=(250, 196, 60, 255), outline=INK, width=4)
    if dead:                                                 # X eyes + crack
        for ex in (cx - r * 0.34, cx + r * 0.34):
            line([(ex - 9, cy - r * 0.42), (ex + 9, cy - r * 0.42 + 18)], INK, 6)
            line([(ex - 9, cy - r * 0.42 + 18), (ex + 9, cy - r * 0.42)], INK, 6)
        line([(cx - r * 0.5, cy - r * 0.7), (cx - r * 0.2, cy - r * 0.3),
              (cx - r * 0.42, cy + r * 0.1), (cx - r * 0.12, cy + r * 0.55)],
             (90, 80, 90, 255), 4)


mini_clock(96, 908, 62, (90, 160, 200, 255), 0.4)
mini_clock(216, 932, 54, (120, 190, 120, 255), -0.7)
mini_clock(330, 916, 58, (200, 130, 200, 255), 1.2)
mini_clock(150, 836, 46, (240, 170, 70, 255), 2.1)
mini_clock(286, 844, 42, (110, 200, 190, 255), -1.4)
mini_clock(60, 800, 38, (230, 120, 140, 255), 0.9)
# escaped springs + gears among the fallen
for sx, sy in [(180, 872), (372, 872), (96, 968), (300, 968)]:
    pts = [(sx + (14 if i % 2 else -14), sy + i * 9) for i in range(6)]
    line(pts, (200, 205, 220, 255), 6)
for gx, gy, gr in [(404, 952, 26), (238, 884, 20), (44, 876, 18), (356, 796, 16)]:
    for i in range(8):
        a = i * math.pi / 4
        line([(gx + gr * 0.8 * math.cos(a), gy + gr * 0.8 * math.sin(a)),
              (gx + gr * 1.25 * math.cos(a), gy + gr * 1.25 * math.sin(a))],
             (190, 160, 90, 255), 9)
    ell(gx - gr, gy - gr, gx + gr, gy + gr, fill=(220, 185, 105, 255),
        outline=INK, width=4)
    ell(gx - gr * 0.38, gy - gr * 0.38, gx + gr * 0.38, gy + gr * 0.38,
        fill=(120, 84, 56, 255), outline=INK, width=3)

# ---------------------------------------------------------------- hero alarm clock (left, frantic)
hx, hy, hr = 252, 560, 168
# braced legs + shoes (one foot planted on the fallen)
line([(hx - 74, hy + 138), (hx - 118, hy + 238)], INK, 26)
line([(hx + 78, hy + 134), (hx + 140, hy + 216)], INK, 26)
ell(hx - 168, hy + 228, hx - 66, hy + 272, fill=(52, 52, 72, 255), outline=INK, width=5)
ell(hx + 96, hy + 204, hx + 202, hy + 248, fill=(52, 52, 72, 255), outline=INK, width=5)
for sx in (hx - 150, hx - 118):                              # shoe stripes
    line([(sx, hy + 238), (sx + 8, hy + 262)], (255, 240, 220, 255), 7)
for sx in (hx + 122, hx + 156):
    line([(sx, hy + 214), (sx + 8, hy + 238)], (255, 240, 220, 255), 7)
# shake / motion arcs around the whole clock
for i, rr in enumerate((196, 226, 256)):
    arc(hx - rr, hy - rr, hx + rr, hy + rr, 128, 232,
        (255, 214, 120, 200 - i * 55), 9 - i * 2)
    arc(hx - rr, hy - rr, hx + rr, hy + rr, 308, 52,
        (255, 214, 120, 200 - i * 55), 9 - i * 2)
# bells + hammer (one bell cracked, flying off its stem)
for s, lift in [(-1, 0), (1, -26)]:
    bx, by = hx + s * 118, hy - 158 + lift
    line([(hx + s * 62, hy - 118), (bx, by + 26)], INK, 14)
    pieslice(bx - 74, by - 74, bx + 74, by + 74, 180, 360,
             fill=(252, 198, 62, 255), outline=INK, width=6)
    arc(bx - 52, by - 56, bx + 30, by + 30, 190, 300, (255, 240, 180, 255), 10)
    ell(bx - 12, by - 84, bx + 12, by - 60, fill=(228, 70, 60, 255), outline=INK, width=4)
line([(hx - 150, hy - 196), (hx - 118, hy - 158), (hx - 142, hy - 128)],
     (120, 84, 20, 255), 5)                                  # crack in left bell
line([(hx, hy - 150), (hx - 34, hy - 216)], INK, 12)         # hammer stem
ell(hx - 58, hy - 244, hx - 10, hy - 196, fill=(228, 70, 60, 255), outline=INK, width=5)
for i in range(5):                                           # ringing sparks
    a = math.radians(200 + i * 36)
    x, y = hx - 34 + 66 * math.cos(a), hy - 220 + 66 * math.sin(a)
    line([(x, y), (x + 26 * math.cos(a), y + 26 * math.sin(a))],
         (255, 220, 110, 255), 7)
# body + face
ell(hx - hr, hy - hr, hx + hr, hy + hr, fill=(224, 58, 54, 255), outline=INK, width=8)
ell(hx - hr, hy - hr, hx + hr, hy + hr, outline=(255, 150, 130, 160), width=18)
ell(hx - 138, hy - 138, hx + 138, hy + 138, fill=CREAM, outline=INK, width=6)
for i in range(60):                                          # minute ticks
    a = i * math.pi / 30
    ln = 0.86 if i % 5 == 0 else 0.92
    line([(hx + 128 * ln * math.cos(a), hy + 128 * ln * math.sin(a)),
          (hx + 128 * math.cos(a), hy + 128 * math.sin(a))],
         INK, 7 if i % 5 == 0 else 3)
# hands at seven o'clock, straining
line([(hx, hy), (hx - 44, hy + 76)], INK, 15)
line([(hx, hy), (hx + 6, hy - 104)], INK, 11)
ell(hx - 13, hy - 13, hx + 13, hy + 13, fill=(224, 58, 54, 255), outline=INK, width=4)
# frantic eyes glancing at the cat, raised brows
for ex in (hx - 56, hx + 56):
    ell(ex - 30, hy - 84, ex + 30, hy - 24, fill=(255, 255, 255, 255),
        outline=INK, width=5)
    ell(ex + 6, hy - 66, ex + 28, hy - 44, fill=INK)
    ell(ex + 18, hy - 62, ex + 26, hy - 54, fill=(255, 255, 255, 255))
arc(hx - 92, hy - 122, hx - 24, hy - 76, 205, 330, INK, 9)
arc(hx + 24, hy - 122, hx + 92, hy - 76, 210, 335, INK, 9)
# screaming open mouth
ell(hx - 52, hy + 34, hx + 52, hy + 124, fill=(120, 30, 40, 255), outline=INK, width=6)
ell(hx - 34, hy + 82, hx + 34, hy + 122, fill=(240, 120, 140, 255))
rect(hx - 46, hy + 36, hx + 46, hy + 56, fill=(255, 255, 255, 255))
for tx in range(hx - 46, hx + 47, 16):
    line([(tx, hy + 36), (tx, hy + 56)], (190, 190, 200, 255), 3)
for sx, sy in [(hx - 118, hy + 40), (hx + 118, hy + 40)]:    # strained cheeks
    for i in range(3):
        line([(sx - 14 + i * 13, sy), (sx - 20 + i * 13, sy + 18)],
             (248, 140, 120, 220), 6)
# sweat drops flying
for sx, sy, sr in [(hx - 196, hy - 96, 17), (hx - 222, hy - 18, 13),
                   (hx + 196, hy - 120, 15), (hx + 214, hy - 30, 11),
                   (hx - 176, hy - 176, 12)]:
    poly([(sx, sy - sr * 1.7), (sx - sr, sy + sr * 0.5), (sx + sr, sy + sr * 0.5)],
         fill=(140, 210, 255, 255), outline=INK, width=4)
    ell(sx - sr, sy - sr * 0.4, sx + sr, sy + sr * 1.3,
        fill=(140, 210, 255, 255), outline=INK, width=4)
    ell(sx - sr * 0.45, sy - sr * 0.1, sx - sr * 0.05, sy + sr * 0.5,
        fill=(235, 250, 255, 255))
# left arm crashing a cymbal, right arm holding megaphone to the cat
line([(hx - 148, hy + 30), (hx - 196, hy - 40)], INK, 24)
ell(hx - 248, hy - 122, hx - 124, hy - 56, fill=(252, 198, 62, 255), outline=INK, width=6)
ell(hx - 222, hy - 108, hx - 150, hy - 70, outline=(190, 140, 40, 255), width=5)
ell(hx - 198, hy - 100, hx - 174, hy - 78, fill=(190, 140, 40, 255), outline=INK, width=4)
for i in range(6):                                           # cymbal crash stars
    a = math.radians(150 + i * 34)
    x, y = hx - 186 + 80 * math.cos(a), hy - 89 + 54 * math.sin(a)
    line([(x - 13, y), (x + 13, y)], (255, 226, 120, 255), 6)
    line([(x, y - 13), (x, y + 13)], (255, 226, 120, 255), 6)
line([(hx + 148, hy + 36), (hx + 216, hy + 6)], INK, 24)
poly([(hx + 186, hy - 30), (hx + 282, hy - 80), (hx + 282, hy + 40),
      (hx + 186, hy + 24)], fill=(240, 240, 245, 255), outline=INK, width=6)  # megaphone
ell(hx + 258, hy - 80, hx + 306, hy + 40, fill=(224, 58, 54, 255), outline=INK, width=6)
ell(hx + 268, hy - 62, hx + 298, hy + 22, fill=(150, 34, 40, 255))
poly([(hx + 212, hy - 40), (hx + 244, hy - 52), (hx + 244, hy + 30),
      (hx + 212, hy + 18)], fill=(224, 58, 54, 255))
ell(hx + 196, hy - 16, hx + 232, hy + 20, fill=CREAM, outline=INK, width=5)   # hand
# sound waves from megaphone + bells, flattening on the sleep bubble
for i, (wx, wy, wr) in enumerate([(548, 540, 66), (556, 540, 44), (562, 540, 24)]):
    arc(wx - wr, wy - wr, wx + wr, wy + wr, -62, 62,
        (255, 120, 90, 240 - i * 60), 13 - i * 4)
for i, (wx, wy, wr) in enumerate([(430, 330, 40), (458, 322, 68), (486, 314, 96)]):
    arc(wx - wr, wy - wr, wx + wr, wy + wr, -54, 54,
        (255, 196, 80, 225 - i * 45), 11 - i * 3)
for sx, sy in [(520, 452), (500, 560), (512, 640)]:          # impact splats on bubble
    for i in range(8):
        a = i * math.pi / 4 + 0.4
        line([(sx + 8 * math.cos(a), sy + 8 * math.sin(a)),
              (sx + 26 * math.cos(a), sy + 26 * math.sin(a))],
             (255, 240, 190, 255), 7)
    ell(sx - 9, sy - 9, sx + 9, sy + 9, fill=(255, 220, 120, 255), outline=INK, width=3)

arc(448, 396, 1010, 930, 96, 268, (215, 245, 255, 235), 7)   # bubble edge over megaphone
arc(500, 430, 760, 700, 110, 215, (255, 255, 255, 190), 9)

# scattered feathers, spilled coffee, knocked plant, yarn ball
for fx, fy, fa in [(416, 768, 0.6), (452, 806, -0.4), (386, 730, 1.1), (150, 742, 0.2)]:
    pts = [(fx + 34 * math.cos(fa + t), fy + 13 * math.sin(fa + t))
           for t in [i * math.pi / 8 for i in range(17)]]
    poly(pts, fill=(250, 246, 236, 255), outline=INK, width=3)
    line([(fx - 30 * math.cos(fa), fy - 30 * math.sin(fa)),
          (fx + 30 * math.cos(fa), fy + 30 * math.sin(fa))], (200, 190, 170, 255), 3)
ell(404, 884, 500, 922, fill=(96, 58, 36, 255))               # coffee spill
ell(428, 892, 478, 914, fill=(130, 84, 50, 255))
rrect(462, 838, 514, 884, 8, fill=(240, 240, 245, 255), outline=INK, width=5)
arc(500, 846, 538, 878, 270, 90, INK, 6)
poly([(60, 700), (118, 700), (108, 756), (70, 756)], fill=(200, 110, 70, 255),
     outline=INK, width=5)                                   # knocked plant pot
for i in range(7):
    a = math.radians(-160 + i * 26)
    line([(89, 702), (89 + 58 * math.cos(a), 702 + 58 * math.sin(a))],
         (70, 170, 100, 255), 9)
    ell(89 + 58 * math.cos(a) - 11, 702 + 58 * math.sin(a) - 11,
        89 + 58 * math.cos(a) + 11, 702 + 58 * math.sin(a) + 11,
        fill=(90, 200, 120, 255), outline=INK, width=3)
ell(952, 896, 1012, 956, fill=(220, 90, 130, 255), outline=INK, width=5)  # yarn
for i in range(5):
    arc(952, 896 + i * 6, 1012, 956 - i * 4, 180, 360, (170, 60, 100, 255), 4)
line([(958, 944), (900, 972), (852, 958)], (220, 90, 130, 255), 6)

# vignette + paper grain (rich texture, keeps PNG at winner byte scale)
vig = Image.new("RGBA", (W, W), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(B(-260, -260, 1284, 1284), outline=(16, 14, 36, 120), width=180 * U)
vig = vig.filter(ImageFilter.GaussianBlur(90 * U // 2))
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

img = img.resize((1024, 1024), Image.LANCZOS)
grain = Image.effect_noise((1024, 1024), 32).convert("L")
img = Image.blend(img, Image.merge("RGB", (grain, grain, grain)), 0.085)
# adaptive palette + dither keeps the rich texture at winner byte scale
img = img.quantize(256, Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save("art.png", optimize=True)
print("art.png written")
