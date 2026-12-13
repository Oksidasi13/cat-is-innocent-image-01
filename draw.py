#!/usr/bin/env python3
"""Draw 'The Plant Is a Hat Now': an original flat-shape illustration.

A very composed orange cat sits with its paws neatly together, eyes
politely elsewhere, wearing the entire houseplant as a hat.  The empty
terracotta pot lies on its side beside a trail of soil.  No caption:
the plant on the cat's head is the whole alibi failure.
Rendered at 2x and downscaled to 1024x1024 for clean edges.
"""
from PIL import Image, ImageDraw
import math

S = 2                      # supersample factor
W = H = 1024 * S
INK = (59, 42, 32)         # warm dark outline
WALL = (250, 231, 199)
FLOOR = (42, 157, 143)
RUG = (244, 114, 92)
RUG_IN = (250, 169, 120)
ORANGE = (245, 158, 61)
ORANGE_D = (214, 116, 36)
CREAM = (255, 243, 219)
PINK = (244, 143, 152)
SOIL = (101, 67, 43)
SOIL_D = (74, 47, 30)
TERRA = (199, 92, 58)
TERRA_D = (164, 68, 42)
GREENS = [(46, 139, 87), (62, 168, 102), (34, 116, 72), (88, 186, 112)]

img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=INK, width=7):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def line(pts, fill=INK, width=7):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")


def poly(pts, fill, outline=INK, width=7):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)
    if outline:
        line(pts + [pts[0]], fill=outline, width=width)


def arc(x0, y0, x1, y1, a0, a1, fill=INK, width=7):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def leaf(cx, cy, length, width, angle_deg, fill):
    """One pointed leaf, drawn on a padded tile and rotated into place.

    The tile is a square of side 2*length with the leaf base at its
    centre, so rotation never clips the tip or the leaf's shoulders.
    angle_deg is measured anticlockwise from pointing right, so
    90 points straight up.
    """
    half = length + width
    tile = Image.new("RGBA", (sc(half * 2), sc(half * 2)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    pts = []
    for t in range(0, 101, 4):
        u = t / 100
        x = length * u
        y = width * math.sin(math.pi * u) * (1 - 0.25 * u)
        pts.append((sc(half + x), sc(half - y)))
    for t in range(100, -1, -4):
        u = t / 100
        x = length * u
        y = width * math.sin(math.pi * u) * (1 - 0.25 * u)
        pts.append((sc(half + x), sc(half + y)))
    td.polygon(pts, fill=fill + (255,))
    td.line(pts + [pts[0]], fill=INK + (255,), width=sc(6), joint="curve")
    td.line([(sc(half + 10), sc(half)),
             (sc(half + length - 16), sc(half))],
            fill=INK + (150,), width=sc(4))
    tile = tile.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
    img.paste(tile, (int(sc(cx - half)), int(sc(cy - half))), tile)


# ---------------------------------------------------------------- room
d.rectangle(box(0, 742, 1024, 1024), fill=FLOOR)
line([(0, 742), (1024, 742)], width=8)
# skirting shadow + a big rug the crime scene sits on
ell(58, 806, 972, 1006, RUG, width=7)
ell(128, 838, 902, 976, RUG_IN, outline=None)
# faint wall dots so the cream does not look empty
for x in range(430, 1024, 118):
    for y in (86, 196):
        ell(x, y, x + 13, y + 13, (243, 214, 171), outline=None)

# window the plant used to live on: pale sky, one sun, empty saucer
d.rounded_rectangle(box(64, 64, 372, 392), radius=sc(26),
                    fill=(190, 226, 232), outline=INK, width=sc(8))
ell(104, 102, 188, 186, (250, 205, 92), width=6)
ell(226, 128, 336, 176, (255, 255, 255), outline=None)
ell(258, 106, 330, 158, (255, 255, 255), outline=None)
line([(218, 64), (218, 392)], width=8)
line([(64, 228), (372, 228)], width=8)
d.rounded_rectangle(box(44, 388, 392, 424), radius=sc(14),
                    fill=(255, 250, 238), outline=INK, width=sc(7))
ell(128, 386, 308, 420, TERRA)                    # empty saucer on sill
ell(160, 392, 276, 412, TERRA_D, outline=None)
for (x, y) in [(196, 402), (232, 398), (262, 404)]:
    ell(x - 8, y - 5, x + 8, y + 5, SOIL, outline=None)

# ------------------------------------------------- tipped pot + soil
# soil spill first, trailing from the pot mouth toward the cat
for (x, y, r) in [(330, 884, 52), (402, 904, 40), (462, 884, 27),
                  (512, 912, 20), (560, 892, 14), (382, 856, 22),
                  (446, 932, 24), (520, 946, 15)]:
    ell(x - r, y - r * 0.42, x + r, y + r * 0.42, SOIL, width=5)
for (x, y) in [(356, 878), (420, 902), (478, 886), (540, 908)]:
    ell(x - 7, y - 5, x + 7, y + 5, SOIL_D, outline=None)

# pot lying on its side: tapered body to the left, rim opening right
poly([(128, 758), (302, 724), (302, 902), (128, 866)], TERRA)
line([(170, 752), (170, 872)], fill=TERRA_D, width=10)
ell(96, 748, 168, 876, TERRA_D)                    # closed base
ell(268, 706, 356, 920, TERRA)                     # rim
ell(292, 734, 352, 892, SOIL_D)                    # dark mouth
ell(300, 764, 366, 862, SOIL, width=5)             # soil bulging out
arc(268, 706, 356, 920, 300, 55, width=7)

# ----------------------------------------------------------------- cat
# tail curling up the cat's left side, tip held high and casual
arc(742, 548, 962, 918, 292, 96, fill=INK, width=70)
arc(742, 548, 962, 918, 292, 96, fill=ORANGE, width=54)
for a in (330, 356, 22):
    x = 852 + 98 * math.cos(math.radians(a))
    y = 733 + 172 * math.sin(math.radians(a))
    line([(x - 10, y - 3), (x + 10, y + 4)], fill=ORANGE_D, width=11)

# pear-shaped sitting body
ell(452, 430, 864, 926, ORANGE)
ell(566, 560, 750, 910, CREAM, outline=None)       # chest bib
# body stripes peeking at the sides
for (x, y, dx) in [(492, 610, 44), (484, 686, 48), (824, 610, -44),
                    (832, 686, -48)]:
    line([(x, y), (x + dx, y + 16)], fill=ORANGE_D, width=15)

# hind feet splayed at the base, sitting-cat style
for x in (470, 742):
    ell(x, 856, x + 118, 934, ORANGE)
    line([(x + 40, 884), (x + 40, 912)], width=5)
    line([(x + 76, 884), (x + 76, 912)], width=5)

# front legs: perfectly parallel, paws together = innocence
for x in (588, 672):
    d.rounded_rectangle(box(x, 664, x + 62, 912), radius=sc(30),
                        fill=ORANGE, outline=INK, width=sc(7))
    ell(x - 12, 866, x + 74, 934, CREAM)           # paw
    line([(x + 16, 886), (x + 16, 916)], width=5)
    line([(x + 40, 886), (x + 40, 916)], width=5)
# one paw is muddy.  The other is spotless.  Both are presented proudly.
ell(660, 868, 746, 932, SOIL, width=6)
for (x, y) in [(684, 892), (708, 886), (728, 904)]:
    ell(x - 9, y - 7, x + 9, y + 7, SOIL_D, outline=None)
line([(688, 902), (688, 922)], fill=SOIL_D, width=5)
line([(716, 902), (716, 922)], fill=SOIL_D, width=5)

# head: big, round, chin up
ell(440, 232, 876, 606, ORANGE, width=8)
# ears drawn over the head's edge so their tips clear the plant hat
poly([(486, 348), (448, 168), (606, 268)], ORANGE)
poly([(830, 348), (868, 168), (710, 268)], ORANGE)
poly([(496, 318), (478, 212), (568, 276)], PINK, outline=None)
poly([(820, 318), (838, 212), (748, 276)], PINK, outline=None)
# forehead stripes
for x in (606, 658, 710):
    line([(x, 258), (x, 306)], fill=ORANGE_D, width=14)
# cheek stripes
for (x, y, dx) in [(470, 452, 46), (846, 452, -46)]:
    line([(x, y), (x + dx, y + 12)], fill=ORANGE_D, width=13)
# cream muzzle
ell(552, 438, 764, 586, CREAM, outline=None)

# eyes: huge, glossy, looking up and away from the pot.  Who, me?
for cx in (576, 740):
    ell(cx - 56, 356, cx + 56, 478, (255, 255, 255), width=7)
    ell(cx + 6, 384, cx + 54, 452, INK, outline=None)     # pupil, averted
    ell(cx + 34, 392, cx + 50, 410, (255, 255, 255), outline=None)
    ell(cx + 16, 424, cx + 28, 438, (255, 255, 255), outline=None)
# raised, blameless eyebrows
arc(512, 316, 640, 386, 205, 335, width=9)
arc(676, 316, 804, 386, 205, 335, width=9)

# nose, tiny whistling mouth, whiskers
poly([(636, 470), (680, 470), (658, 494)], PINK, width=5)
ell(676, 500, 706, 532, None, width=6)             # the whistle 'o'
arc(600, 486, 660, 540, 15, 150, width=6)
for (y0, y1) in [(468, 452), (492, 492), (516, 534)]:
    line([(548, y0), (428, y1)], width=5)
    line([(768, y0), (888, y1)], width=5)
# blush of pure innocence
ell(492, 452, 552, 488, PINK + (110,), outline=None)
ell(764, 452, 824, 488, PINK + (110,), outline=None)

# ------------------------------------------- the plant, worn as a hat
# soil mound balanced on the crown, between the ears
d.pieslice(box(532, 188, 784, 400), 180, 360, fill=SOIL,
           outline=INK, width=sc(7))
for (x, y) in [(590, 262), (652, 234), (714, 260), (622, 288),
               (688, 288), (746, 288)]:
    ell(x - 10, y - 7, x + 10, y + 7, SOIL_D, outline=None)
# scalloped lower edge so the mound reads as a clump of soil, not a hat band
for (x, r) in [(556, 24), (600, 30), (648, 26), (696, 30), (742, 24)]:
    ell(x - r, 294 - r, x + r, 294 + r, SOIL, outline=None)
arc(532, 188, 784, 400, 180, 360, width=7)
# one root strand dangling over the forehead like a stray curl
arc(606, 282, 664, 368, 300, 130, fill=SOIL_D, width=6)

# stems first, then leaves fanning out: the magnificent green wig
for (x, y) in [(588, 168), (632, 128), (684, 118), (732, 140),
               (764, 186)]:
    line([(658, 262), (x, y)], fill=GREENS[2], width=9)
leaf(596, 252, 212, 64, 142, GREENS[2])
leaf(624, 236, 238, 70, 112, GREENS[0])
leaf(660, 228, 252, 74, 84, GREENS[1])
leaf(700, 236, 238, 70, 52, GREENS[3])
leaf(730, 256, 212, 64, 20, GREENS[0])
leaf(640, 246, 176, 56, 128, GREENS[3])
leaf(692, 246, 176, 56, 34, GREENS[2])
# a single leaf has fallen by the soil trail.  Evidence, exhibit B.
leaf(398, 956, 88, 32, 196, GREENS[1])

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
