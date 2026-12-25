"""Luxor: Luxor Temple and its obelisk, Hatshepsut's temple under the Theban cliffs, and the Colossi of Memnon."""
import math, random

NAME, LAT, LON, TZ = "Luxor", 25.6872, 32.6396, "Africa/Cairo"
NAME_AR, METHOD = "الأقصر", "egypt"
ALIASES = ("al uqsur", "thebes")

STONE = (222, 178, 122)
PALE = (240, 206, 152)
GRANITE = (212, 142, 112)
CLIFF = (216, 164, 112)


def cliffs(s):
    """The Theban hills: a sheer, fluted rock face above banks of scree."""
    top = [(-10, 74), (40, 92), (96, 88), (150, 104), (214, 122), (262, 114), (330, 120), (396, 98), (450, 84), (520, 62), (610, 50), (720, 36), (850, 26), (1010, 16)]
    s.poly([(-10, 0)] + top + [(1010, 0)], s.land(CLIFF))
    rnd = random.Random(4)
    dark, lit = s.mat((160, 108, 84)) + (120,), s.mat((246, 204, 150)) + (130,)
    side = 1 if s.sun_left else -1
    for (xa, ya), (xb, yb) in zip(top, top[1:]):
        x = xa
        while x < xb:                                          # buttresses and gullies
            h = ya + (yb - ya) * (x - xa) / (xb - xa)
            w, foot = rnd.uniform(4, 9), h * rnd.uniform(0.42, 0.58)
            s.poly([(x, h), (x + w, h - 1), (x + w * 0.8 + side * 2, foot), (x + side * 2, foot * 0.94)], dark if rnd.random() < 0.5 else lit)
            x += w * rnd.uniform(1, 1.7)
    s.line([(x, h * 0.72) for x, h in top], 0.5, dark)
    s.poly([(-10, 0)] + [(x, h * 0.44 + 3 * math.sin(x / 23)) for x, h in top] + [(1010, 0)], s.land((230, 186, 132)))


def hatshepsut(s, x, y):
    """Three colonnaded terraces joined by ramps."""
    dark = s.mat((128, 88, 74))
    for w, b, h in ((104, 22, 11), (138, 10, 11), (164, 0, 10)):
        s.rect(x - w / 2, y + b, w, h, dark)
        s.rect(x - w / 2, y + b + h - 2, w, 2.4, s.mat(PALE))
        n = int(w / 4.6)
        for i in range(n + 1):
            s.rect(x - w / 2 + i * w / n - 0.9, y + b, 1.8, h, s.mat(PALE))
        s.rect(x - w / 2 - 3, y + b - 0.8, w + 6, 1.2, s.mat((250, 222, 172)))
    for b, h, w0, w1 in ((-3, 13, 13, 9), (10, 12, 9, 7)):
        s.poly([(x - w0, y + b), (x - w1, y + b + h), (x + w1, y + b + h), (x + w0, y + b)], s.mat((250, 222, 172)))
        s.poly([(x - w0 * 0.6, y + b), (x - w1 * 0.6, y + b + h), (x + w1 * 0.6, y + b + h), (x + w0 * 0.6, y + b)], s.mat((226, 186, 134)))


def seated(s, x, y, k, flip=False, color=PALE):
    """A pharaoh enthroned, hands on his knees; k is the height."""
    f = -1 if flip else 1
    P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
    stone, dark = s.mat(color), s.mat((168, 122, 88))
    s.poly(P((-0.26, 0), (-0.26, 0.5), (0.02, 0.5), (0.02, 0.09), (0.32, 0.09), (0.32, 0)), dark)
    s.poly(P((-0.2, 0.42), (-0.17, 0.72), (-0.1, 0.78), (0.03, 0.76), (0.07, 0.6), (0.06, 0.52), (0.22, 0.5), (0.24, 0.42), (0.23, 0.1), (0.31, 0.07), (0.1, 0.07), (0.11, 0.38)), stone)
    s.poly(P((-0.15, 0.7), (-0.13, 0.94), (-0.05, 1.0), (0.04, 0.99), (0.07, 0.9), (0.05, 0.8), (0.03, 0.74)), stone)    # nemes and face
    s.line(P((-0.1, 0.74), (-0.02, 0.86), (-0.02, 0.98)), 0.025 * k, dark)


def obelisk(s, x, y, h):
    s.block(x - h * 0.062, h * 0.124, h * 0.06, y, GRANITE)
    left, right = s.faces(GRANITE)
    a, b = h * 0.042, h * 0.028
    s.poly([(x - a, y + h * 0.06), (x - b, y + h * 0.93), (x, y + h), (x, y + h * 0.06)], left)
    s.poly([(x + a, y + h * 0.06), (x + b, y + h * 0.93), (x, y + h), (x, y + h * 0.06)], right)
    rnd = random.Random(2)
    for i in range(26):                                        # carved signs in one column on each face
        yy = y + h * (0.11 + i * 0.031)
        for c in (-0.45, 0.45):
            s.rect(x + c * a - 0.8, yy, rnd.uniform(0.8, 1.8), rnd.uniform(0.7, 2), s.mat((150, 88, 74)))


def pylon(s, x, y):
    """The front of Luxor Temple."""
    line, dark = s.mat((178, 132, 90)), s.mat((112, 76, 64))
    s.block(x - 17, 34, 40, y, (204, 158, 108))
    s.poly([(x - 9, y), (x - 9, y + 32), (x + 9, y + 32), (x + 9, y)], dark)
    for side, face in zip((-1, 1), s.faces(STONE)):
        P = lambda *pts: [(x + side * a, y + b) for a, b in pts]
        jag = ((22, 76), (44, 78), (50, 75), (70, 78), (88, 76), (98, 71)) if side < 0 else ((22, 68), (30, 74), (52, 73), (66, 77), (92, 77), (98, 74))
        s.poly(P((13, 0), (22, jag[0][1]), *jag, (108, 0)), face)
        for j in range(1, 20):                                 # courses of stone
            b = j * 3.7
            s.line(P((13 + b * 0.12, b), (107.6 - b * 0.13, b)), 0.22, line)
        s.line(P((108, 0), (98, 72)), 1.3, s.mat(PALE))        # torus moulding at the corner
        for a in (36, 70):                                     # niches of the flagstaffs, and their windows
            s.poly(P((a, 0), (a + 1, 42), (a + 7, 42), (a + 8, 0)), s.mat((182, 136, 94)))
            s.poly(P((a + 2, 54), (a + 2, 60), (a + 6, 60), (a + 6, 54)), dark)
        rnd = random.Random(8 + side)
        for _ in range(30):                                    # the battle of Kadesh, worn relief
            a, b = rnd.uniform(27, 92), rnd.uniform(20, 66)
            s.line(P((a, b), (a + rnd.uniform(1, 4), b + rnd.uniform(-1, 3))), 0.4, line)
    for side in (-1, 1):
        seated(s, x + side * 26, y - 1, 37, flip=side < 0)
    for a in (52, 88):                                         # standing colossi on the right
        s.solid(x + a, y - 1, [(4.6, 0), (4.6, 2.4), (2.8, 3), (3.4, 16), (4.4, 24), (1.8, 27), (2.8, 30), (2.4, 34), (1.2, 40), (0, 41)], PALE)
    obelisk(s, x - 58, y - 2, 96)


def colonnade(s, x, y):
    """The colonnade of Amenhotep III: seven papyrus columns that still carry their beams."""
    for i in range(7):
        cx = x + i * 17
        s.solid(cx, y, [(4.4, 0), (4.4, 1.6), (3.2, 2), (3.9, 12), (3.2, 36), (3, 38), (5.6, 47), (5.8, 49), (3, 49.4), (3, 51)], STONE)
        for b in (34, 36, 38):
            s.line([(cx - 3.2, y + b), (cx + 3.2, y + b)], 0.35, s.mat((168, 120, 84)))
    s.block(x - 5, 112, 6, y + 51, PALE, split=0.9)


def abu_haggag(s, x, y):
    """The old mosque that stands inside the temple."""
    s.block(x - 20, 40, 22, y, (246, 234, 210))
    for i in range(4):
        s.arch(x - 14 + i * 9.4, y + 6, 4, 10)
    s.battlement(x - 20, 40, 1.4, y + 22, 1.2, (246, 234, 210))
    s.block(x + 9, 11, 26, y + 22, (236, 214, 178))
    s.solid(x + 14.5, y + 48, [(4.6, 0), (3.8, 14), (4.6, 15), (4.6, 16.4), (3, 17), (2.8, 22), (0, 27)], (236, 214, 178))
    s.glow(x + 14.5, y + 66, 1.3, (150, 255, 180))


def balloon(s, x, y, r, colors):
    """Hot-air balloon over the West Bank."""
    out = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(-62, 91, 8)]
    prof = [(0.2, -1.36)] + [(c, v) for c, v in out] + [(0, 1.02)]
    for i in range(6):                                         # gores of the envelope
        a, b = -1 + i / 3, -1 + (i + 1) / 3
        s.poly([(x + r * w * a, y + r * h) for w, h in prof] + [(x + r * w * b, y + r * h) for w, h in reversed(prof)], s.mat(colors[i % len(colors)]))
    away = 1 if s.sun_left else -1
    s.poly([(x + away * r * w * 0.5, y + r * h) for w, h in prof] + [(x + away * r * w, y + r * h) for w, h in reversed(prof)], (24, 26, 62, 60))
    for a in (-0.16, 0.16):
        s.line([(x + a * r, y - r * 1.34), (x + a * r * 0.8, y - r * 1.7)], 0.25, s.mat((92, 72, 66)))
    s.rect(x - r * 0.17, y - r * 1.95, r * 0.34, r * 0.27, s.mat((136, 88, 60)))
    s.glow(x, y - r * 1.2, r * 0.3, (255, 180, 90))


def paint(s):
    s.depth(0.36)
    cliffs(s)
    s.floodlight(0.5)
    s.depth(0.24)
    hatshepsut(s, 350, 18)
    s.floodlight(0)
    if s.day > 0.05:                                           # they fly from dawn, never at night
        s.depth(0.2)
        balloon(s, 414, 176, 13, ((206, 62, 56), (244, 190, 76)))
        s.depth(0.34)
        balloon(s, 352, 156, 8, ((62, 122, 168), (246, 240, 224)))
        balloon(s, 476, 146, 6.4, ((226, 128, 52), (98, 72, 132), (240, 212, 110)))
    s.depth(0.2)
    s.flats(0, 420, 5, 12, seed=44, colors=((222, 184, 136), (236, 212, 172), (204, 160, 118), (166, 190, 200)))
    s.trees(0, 1000, 6, 10, 0, seed=2, gap=8)
    s.flats(860, 1000, 12, 30, seed=45)
    s.depth(0.1)
    s.floodlight(0.7)
    colonnade(s, 744, 2)
    abu_haggag(s, 738, 2)
    s.depth(0.04)
    pylon(s, 610, 1)
    s.depth(0.03)
    for x in (180, 226):                                       # the Colossi of Memnon
        s.block(x - 12, 27, 6, -2, STONE)
        seated(s, x, 4, 43, color=STONE)
    s.floodlight(0)
    s.depth(0)
    s.rect(0, -8, 1000, 8.4, s.land((204, 164, 116)))
    s.poly([(0, -1), (90, 1), (330, 1), (480, 0), (1000, 0), (1000, -3), (0, -3)], s.land((150, 160, 86)))
    s.floodlight(0.6)
    for i in range(11):                                        # the Avenue of Sphinxes
        x = 392 + i * 13 if i < 7 else 860 + (i - 7) * 13
        s.block(x - 5, 11, 3, -5, STONE)
        s.poly([(x - 4.6, -2), (x - 4, 1), (x + 0.6, 1.4), (x + 1, 4.8), (x + 2.6, 6), (x + 4, 4.6), (x + 3.4, 1), (x + 5, -2)], s.mat(PALE))
    s.floodlight(0)
    rnd = random.Random(9)
    for x in (12, 30, 56, 74, 128, 146, 274, 296, 318, 346, 372, 878, 902, 930, 956, 984):
        s.date_palm(x, rnd.uniform(19, 31), -3, rnd.uniform(-0.05, 0.05))
    for x in range(14, 1000, 34):
        s.lamp(x, 7, -3, 0.6)
    s.crowd(22, 480, 760, -3, -7, seed=5)
    s.river(-8, (62, 116, 140))
    s.depth(0)
    s.felucca(300, -20, 30)
    s.felucca(560, -15, 18, flip=True)
    s.felucca(716, -36, 44, flip=True)
    s.dim_bottom(-46, 0.6)
