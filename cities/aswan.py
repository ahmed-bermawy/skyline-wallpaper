"""Aswan: Philae Temple, the Aga Khan Mausoleum, the Tombs of the Nobles and a Nubian village on the Nile."""
import math, random

NAME, LAT, LON, TZ = "Aswan", 24.0889, 32.8998, "Africa/Cairo"
NAME_AR, METHOD = "أسوان", "egypt"
ALIASES = ("assuan", "nubia")

SAND = (236, 184, 112)
STONE = (222, 180, 128)
PALE = (242, 210, 162)
ROSE = (216, 160, 126)


def dune(s, pts, foot, seed):
    """A hill of golden sand with a shaded flank and wind lines."""
    s.poly([(pts[0][0], foot)] + pts + [(pts[-1][0], foot)], s.land(SAND))
    peak = max(range(len(pts)), key=lambda i: pts[i][1])
    flank = pts[peak:] if s.sun_left else pts[:peak + 1][::-1]
    s.poly(flank + [(flank[-1][0], foot), (flank[0][0] + (flank[-1][0] - flank[0][0]) * 0.34, foot)], s.land((206, 146, 88), 0.75))
    rnd = random.Random(seed)
    x0, x1 = pts[0][0], pts[-1][0]
    for _ in range(16):
        x = rnd.uniform(x0 + 20, x1 - 50)
        h = min(b for a, b in pts if abs(a - x) < 60) * rnd.uniform(0.1, 0.8)
        s.line([(x, h), (x + 16, h + 1.4), (x + 34, h - 0.6)], 0.35, s.land((250, 210, 144)) + (150,))
    s.line(pts, 0.7, s.land((254, 220, 158)))


def smooth(points, step=8):
    """Rounded outline through the given points."""
    out = []
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        for i in range(step):
            t = i / step
            out.append((xa + (xb - xa) * t, ya + (yb - ya) * (t * t * (3 - 2 * t))))
    return out + [points[-1]]


def aga_khan(s, x, y):
    """The Fatimid-style tomb on its hilltop."""
    s.battlement(x - 44, 88, 24, y, 2.2, ROSE, split=0.62)
    for j in range(1, 6):
        s.line([(x - 44, y + j * 4), (x + 44, y + j * 4)], 0.25, s.mat((184, 128, 102)))
    s.block(x - 15, 30, 27, y, ROSE, split=0.62)
    s.arch(x - 4, y, 7, 15)
    for i in range(4):
        s.arch(x - 34 + i * 5, y + 9, 1.7, 6)
        s.arch(x + 20 + i * 5, y + 9, 1.7, 6)
    for dx in (-41, -18, 18, 41):                              # corner turrets with little domes
        s.block(x + dx - 4, 8, 31, y, ROSE)
        s.arch(x + dx, y + 25, 3, 4.6)
        s.dome(x + dx, y + 31, 4, 4.6, PALE, finial=False)
    s.block(x - 12, 24, 8, y + 25, ROSE)
    for i in range(5):
        s.arch(x - 9 + i * 4.5, y + 26, 2.2, 5.4)
    s.solid(x, y + 33, [(11, 0), (12, 4), (11.6, 9), (8.6, 14.6), (4, 17.6), (0, 19)], PALE)
    s.line([(x, y + 51), (x, y + 56)], 0.6, s.mat((226, 178, 74)))


def nobles_tombs(s, x, hill):
    """Rock-cut tombs in a row, their causeways, and the domed tomb on the summit."""
    dark = s.mat((112, 74, 60))
    for i in range(9):
        cx = x - 74 + i * 17
        y = hill(cx) * 0.55
        s.poly([(cx - 7, y - 2), (cx - 6, y + 10), (cx + 6, y + 10), (cx + 7, y - 2)], s.mat((206, 152, 100)))
        for a in (-3.4, 0.8) if i % 2 else (-1.6,):
            s.rect(cx + a, y - 1, 2.8, 7, dark)
        s.glow(cx, y + 3, 1.2)
    for a in (-26, 28):                                        # steep stairways from the river
        s.poly([(x + a - 4, 0), (x + a + 12, hill(x + a) * 0.55), (x + a + 17, hill(x + a) * 0.55), (x + a + 3, 0)], s.mat((250, 214, 152)))
        for t in range(1, 12):
            k = t / 12
            s.line([(x + a - 4 + 16 * k, hill(x + a) * 0.55 * k), (x + a + 3 + 14 * k, hill(x + a) * 0.55 * k)], 0.3, s.mat((190, 138, 90)))
    top = hill(x) - 1
    s.block(x - 7, 14, 9, top, STONE)
    for d in (-3.4, 3.4):
        s.arch(x + d, top, 3.6, 7)
    s.dome(x, top + 9, 6, 7, STONE, finial=False)


def nubian_house(s, x, y, w, h, wall, trim, kind):
    """Painted Nubian house: a vault or dome, a tall gate and bands of pattern."""
    s.block(x, w, h, y, wall, split=0.8)
    c = s.mat(trim)
    s.rect(x, y, w, 2.2, c)
    for i in range(int(w / 2.6)):                              # zigzag along the parapet
        s.poly([(x + i * 2.6, y + h), (x + 1.3 + i * 2.6, y + h + 1.8), (x + 2.6 + i * 2.6, y + h)], c)
    if kind == 0: s.dome(x + w * 0.3, y + h, w * 0.24, h * 0.42, wall, finial=False)
    elif kind == 1: s.poly(s.curve(x + w * 0.34, y + h, w * 0.3, h * 0.46, 0, 180, 14), s.mat(wall))
    gx = x + w * 0.68
    s.block(gx - 4.6, 9.2, h * 1.24, y, wall)
    s.poly(s.curve(gx, y + h * 1.24, 4.6, 3.4, 0, 180, 10), c)
    s.arch(gx, y, 5, h * 0.8, c)
    s.arch(gx, y, 3.4, h * 0.68)
    for i in range(2):
        s.rect(x + w * (0.12 + 0.22 * i), y + h * 0.4, 2.4, 3.4, c)
        s.rect(x + w * (0.12 + 0.22 * i) + 0.5, y + h * 0.4 + 0.5, 1.4, 2.4, (255, 208, 132) if s.night > 0.5 else s.mat((92, 74, 72)))
    s.poly([(gx - 1.2, y + h * 1.02), (gx, y + h * 1.12), (gx + 1.2, y + h * 1.02), (gx, y + h * 0.92)], s.mat((244, 200, 86)))


def philae(s, x, y):
    """The Temple of Isis on its island: two pylons, the long colonnade and Trajan's Kiosk."""
    line, dark = s.mat((180, 136, 94)), s.mat((116, 80, 66))
    def pylon(cx, k, color):
        s.block(cx - 6 * k, 12 * k, 27 * k, y, color)
        s.rect(cx - 3 * k, y, 6 * k, 20 * k, dark)
        s.rect(cx - 7 * k, y + 27 * k, 14 * k, 2 * k, s.mat(PALE))
        for side, fill in zip((-1, 1), s.faces(color)):
            P = lambda *pts: [(cx + side * a * k, y + b * k) for a, b in pts]
            s.poly(P((5, 0), (9, 44), (35, 44), (39, 0)), fill)
            s.poly(P((8.4, 44), (7.6, 47.6), (36.4, 47.6), (35.6, 44)), s.mat(PALE))
            for a in (13, 20, 27):                             # tall carved gods and the niches
                s.poly(P((a, 5), (a + 0.6, 21), (a + 1.6, 25), (a + 2.8, 21), (a + 3.4, 5)), line)
            for a in (13, 24):
                s.poly(P((a, 32), (a, 36), (a + 2, 36), (a + 2, 32)), dark)
            s.line(P((6, 27), (37, 27)), 0.35, line)
    pylon(x + 66, 0.78, (212, 168, 118))
    s.block(x + 28, 42, 23, y, STONE)
    pylon(x, 1.0, STONE)
    s.rect(x - 112, y, 74, 17, dark)                           # the outer colonnade
    for i in range(12):
        s.solid(x - 110 + i * 6.4, y, [(1.5, 0), (1.3, 13), (2.3, 15), (2.3, 17)], PALE)
    s.block(x - 114, 76, 4.4, y + 17, PALE, split=0.9)
    kx = x + 142                                               # Trajan's Kiosk
    s.rect(kx - 25, y + 6, 50, 27, s.sky)
    for i in range(5):
        cx = kx - 22 + i * 11
        s.solid(cx, y + 4, [(2.4, 0), (2.1, 21), (3.8, 24), (3.8, 26), (2.4, 26.4), (2.4, 31)], PALE)
    s.rect(kx - 24, y, 48, 13, s.mat(STONE))
    s.rect(kx - 5, y, 10, 13, dark)
    s.line([(kx - 24, y + 13), (kx + 24, y + 13)], 0.7, s.mat(PALE))
    s.block(kx - 27, 54, 5, y + 35, STONE, split=0.7)
    s.poly([(kx - 27, y + 40), (kx - 29, y + 43), (kx + 29, y + 43), (kx + 27, y + 40)], s.mat(PALE))


def boulders(s, x0, x1, y, seed, lo, hi):
    """Smooth granite rocks of the First Cataract."""
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w, h = rnd.uniform(9, 20), rnd.uniform(lo, hi)
        s.poly(s.curve(x + w / 2, y, w * 0.6, h, 0, 180, 14), s.mat((132, 108, 100)))
        side = -1 if s.sun_left else 1
        s.poly(s.curve(x + w / 2 + side * w * 0.12, y + h * 0.16, w * 0.36, h * 0.7, 0, 180, 12), s.mat((178, 146, 128)))
        x += w * rnd.uniform(0.7, 1.2)


def paint(s):
    s.depth(0.6)
    s.poly([(0, 0)] + smooth([(0, 40), (120, 52), (260, 40), (420, 50), (560, 34), (720, 44), (860, 34), (1000, 46)]) + [(1000, 0)], s.land((222, 172, 116)))
    s.depth(0.5)                                               # the lotus tower of the High Dam
    for a, top in ((-7, 4), (-3.4, 0), (3.4, 0), (7, 4)):
        s.poly([(560 + a * 0.7 - 1.6, 34), (560 + a - 1, 88 - top), (560 + a + 1.4, 90 - top), (560 + a * 0.7 + 1.6, 34)], s.mat((240, 232, 216)))
    s.rect(553, 80, 14, 1.8, s.mat((240, 232, 216)))
    s.depth(0.24)
    right = smooth([(330, 0), (380, 28), (440, 70), (486, 82), (530, 66), (600, 30), (680, 6), (720, 0)])
    dune(s, right, 0, 3)
    at = lambda px: next(b for a, b in right if a >= px)
    s.floodlight(0.55)
    nobles_tombs(s, 484, at)
    s.floodlight(0)
    s.depth(0.16)
    dune(s, smooth([(-60, 30), (30, 48), (110, 66), (190, 78), (250, 70), (310, 34), (370, 8), (420, 0)]), 0, 5)
    s.floodlight(0.65)
    aga_khan(s, 196, 74)
    s.floodlight(0)
    s.depth(0.08)
    s.trees(0, 1000, 7, 12, 0, seed=6, gap=9)
    colors = (((92, 164, 206), (246, 244, 236)), ((246, 240, 226), (52, 128, 186)), ((242, 196, 96), (198, 84, 62)), ((66, 138, 192), (248, 214, 110)), ((232, 142, 112), (250, 240, 220)), ((240, 234, 218), (66, 154, 150)))
    x, rnd = 296, random.Random(10)
    s.floodlight(0.35)
    for i in range(11):                                        # the village at the foot of the hills
        w, h = rnd.uniform(24, 32), rnd.uniform(12, 18)
        nubian_house(s, x, rnd.uniform(0, 3), w, h, *colors[i % 6], i % 3)
        x += w + rnd.uniform(1, 5)
    s.floodlight(0)
    s.depth(0.02)
    s.rect(0, -7, 1000, 8, s.land((206, 164, 108)))
    s.poly([(0, -2)] + [(x, 1.4 + 1.2 * math.sin(x / 31)) for x in range(0, 661, 10)] + [(660, -4), (0, -4)], s.land((116, 146, 82)))
    for x in (10, 34, 52, 74, 158, 178, 204, 248, 270, 286, 404, 508, 598, 636):
        s.date_palm(x, rnd.uniform(16, 27), -3, rnd.uniform(-0.06, 0.06))
    s.poly([(648, -7), (664, 4), (700, 6), (990, 6), (1010, 4), (1010, -7)], s.land((196, 154, 110)))
    s.floodlight(0.75)
    philae(s, 800, 5)
    s.floodlight(0)
    for x, h in ((676, 25), (878, 22), (892, 27), (984, 28)):
        s.date_palm(x, h, 3)
    s.river(-7, (38, 108, 146))
    s.depth(0)
    boulders(s, 640, 1010, -9, 4, 4, 10)
    boulders(s, 176, 300, -9, 6, 3, 7)
    boulders(s, 330, 392, -19, 8, 4, 9)
    s.felucca(500, -18, 34)
    s.felucca(250, -26, 46, flip=True)
    s.felucca(610, -34, 54)
    s.dim_bottom(-48, 0.58)
