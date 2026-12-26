"""Tehran: the Azadi Tower, Milad Tower and Tabiat Bridge beneath the snowy Alborz."""
import math

NAME, LAT, LON, TZ = "Tehran", 35.6892, 51.389, "Asia/Tehran"
NAME_AR, METHOD = "طهران", "tehran"

MARBLE = (246, 240, 228)
TURQUOISE = (70, 176, 190)
STEEL = (196, 200, 206)
FLATS = ((232, 218, 196), (214, 196, 172), (238, 230, 214), (200, 188, 176))


def azadi(s, x, y):
    """Four flared legs sweeping up into a square tower, with ribs of white marble."""
    H = 78
    leg = [(66 - 48 * (t / 20) ** 0.42, H * 0.66 * t / 20) for t in range(21)]
    arch = [(23 * (1 - (t / 14) ** 2) ** 0.5 if t < 14 else 0, 43 * t / 14) for t in range(15)]
    left, right = s.faces(MARBLE)
    for side, fill in ((-1, left), (1, right)):
        s.poly([(x + side * a, y + b) for a, b in leg] + [(x + side * 17, y + H), (x, y + H)] + [(x + side * a, y + b) for a, b in reversed(arch)], fill)
    seam = s.mat((206, 196, 182))
    for side in (-1, 1):                                       # ribs fanning down the legs
        for k in (0.12, 0.26, 0.4, 0.54, 0.68, 0.82):
            pts = []
            for i in range(0, 21, 2):
                a, b = leg[i]
                inner = 23 * max(0, 1 - (b / 43) ** 2) ** 0.5
                pts.append((x + side * (inner + (a - inner) * k), y + b))
            s.line(pts + [(x + side * (17 * k), y + H * 0.8)], 0.4, seam)
            s.line([(px + side * 0.5, py) for px, py in pts], 0.25, s.mat(TURQUOISE))
    vault = s.mat((176, 168, 166))                             # the ribbed vault inside the arch
    in2 = [(a * 0.78, b * 0.86) for a, b in arch]
    for side in (-1, 1):
        s.poly([(x + side * a, y + b) for a, b in arch] + [(x + side * a, y + b) for a, b in reversed(in2)], vault)
        for i in range(2, 14, 2):
            s.line([(x + side * arch[i][0], y + arch[i][1]), (x + side * in2[min(14, i + 1)][0], y + in2[min(14, i + 1)][1])], 0.4, s.mat(TURQUOISE))
    s.line([(x - a, y + b) for a, b in arch] + [(x + a, y + b) for a, b in reversed(arch)], 0.9, s.mat((252, 248, 240)))
    s.arch(x, y + 47, 13, 12, s.mat((226, 214, 198)))          # the pointed Persian arch above
    s.arch(x, y + 47, 9, 9.6, s.mat(TURQUOISE))
    for i in range(6):                                         # windows of the crown
        s.arch(x - 12.4 + i * 5, y + 63.5, 2.6, 9)
    s.rect(x - 18, y + 74.6, 36, 3.6, left)
    for i in range(9):
        s.rect(x - 17.4 + i * 4, y + 78, 2.6, 2.6, s.mat(MARBLE))
    s.glow(x, y + 8, 5, strength=0.6)


def milad(s, x):
    s.solid(x, 0, [(10, 0), (5, 9), (4.2, 26), (3.4, 104)], (214, 208, 202))
    for a in (-1.6, 1.6):
        s.line([(x + a, 10), (x + a * 0.8, 103)], 0.3, s.mat((166, 160, 160)))
    s.solid(x, 100, [(3.4, 0), (7, 3), (13.6, 9), (15.6, 13), (15.6, 18), (13, 21), (8, 24), (5, 26)], (222, 222, 222))
    for y, w in ((109.6, 13.8), (114, 15.6), (118, 15.4)):
        s.rect(x - w, y, 2 * w, 1.5, (255, 214, 140) if s.night > 0.5 else s.mat((84, 118, 150)))
    s.solid(x, 126, [(2.4, 0), (1.9, 12), (1.2, 13), (1, 25), (0.4, 26), (0.3, 42)], STEEL)
    for y in (138, 151, 167):
        s.glow(x, y, 0.8, (255, 90, 80))


def tabiat(s, x0, x1, y):
    """The curving steel footbridge on its tree-like columns."""
    deck = lambda t: y + 5 * math.sin(math.pi * t * 0.9 + 0.2)
    at = lambda t: x0 + (x1 - x0) * t
    steel, dark = s.mat((206, 206, 202)), s.mat((126, 124, 128))
    for t in (0.27, 0.72):                                     # branching supports
        bx = at(t)
        for a in (-26, -13, 0, 13, 26):
            s.line([(bx + a * 0.14, -4), (bx + a * 0.42, y * 0.45), (bx + a, deck(t + a / (x1 - x0)) - 6)], 1.5, dark)
    for lift, w in ((0, 1.5), (-6.4, 1.2), (6, 0.9)):
        s.line([(at(i / 30), deck(i / 30) + lift * (1 if lift < 0 else math.sin(math.pi * i / 30) * 0.9 + 0.2)) for i in range(31)], w, steel)
    for i in range(30):                                        # truss
        a, b = i / 30, (i + 1) / 30
        s.line([(at(a), deck(a)), (at((a + b) / 2), deck(a) - 6.4), (at(b), deck(b))], 0.5, dark)
        if i % 2 == 0: s.glow(at(a), deck(a) + 1.6, 0.6)
    for i in range(16):
        t = 0.04 + i * 0.06
        s.person(at(t), deck(t) + 0.6, 4, ((66, 68, 98), (196, 70, 62), (126, 152, 176), (236, 230, 220))[i % 4])


def paint(s):
    s.depth(0.6)
    s.mountain(-160, 700, 132, seed=164, color=(136, 140, 156), peak=0.5, rough=0.4, snow=0.46)
    s.depth(0.54)
    s.mountain(380, 1160, 118, seed=171, color=(136, 140, 156), peak=0.44, rough=0.4, snow=0.4)
    s.depth(0.44)
    s.flats(0, 1000, 14, 36, seed=162, colors=FLATS)
    s.depth(0.28)
    s.flats(0, 330, 20, 50, seed=163, colors=FLATS)
    s.flats(640, 1000, 20, 52, seed=165, colors=FLATS)
    s.skyline(700, 1000, 30, 62, seed=166)
    s.depth(0.12)
    s.floodlight(0.5)
    milad(s, 742)
    s.floodlight(0)
    s.depth(0.08)
    for seed, y, lo, hi in ((3, 0, 13, 22), (5, -3, 10, 16)):
        s.trees(0, 320, lo, hi, y, seed=seed, gap=8)
        s.trees(610, 1000, lo, hi, y, seed=seed + 1, gap=8)
    s.depth(0.03)
    tabiat(s, -20, 316, 32)
    s.trees(0, 300, 9, 15, -5, seed=8, gap=17)
    s.depth(0)
    s.ground(0.4, s.bottom, (98, 116, 72), (148, 168, 98))     # lawns of Azadi Square
    s.poly([(290, 0.4), (610, 0.4), (610 - 1.9 * s.bottom, s.bottom), (290 + 1.9 * s.bottom, s.bottom)], s.land((222, 210, 190)))
    for i in range(-9, 10):                                    # patterned paving, after the inside of a Persian dome
        s.line([(450 + i * 17, 0.4), (450 + i * (17 - 0.22 * s.bottom), s.bottom)], 0.4, s.mat((184, 170, 154)))
    for r in range(1, 7):
        s.line(s.curve(450, -2, 40 + r * 40, 5 * r ** 1.35, 180, 360, 30), 0.4, s.mat((184, 170, 154)))
    s.poly([(434, -14), (466, -14), (480, -40), (420, -40)], s.mat((96, 158, 178)))        # the long pool
    s.line([(434, -14), (466, -14), (480, -40), (420, -40), (434, -14)], 0.9, s.mat((246, 240, 228)))
    for i in range(4):
        y = -17 - i * 6
        for k in (-2, -1, 0, 1, 2):
            s.line([(450, y), (450 + k, y + 8 - abs(k)), (450 + k * 2.4, y)], 0.4, s.mat((240, 248, 252)) + (170,))
    s.floodlight(0.7)
    azadi(s, 450, -1)
    s.floodlight(0)
    for x, h, y in ((278, 20, -8), (622, 20, -8), (240, 24, -13), (662, 24, -13), (180, 27, -20), (724, 27, -20), (850, 24, -14), (940, 28, -18), (60, 26, -16)):
        s.cypress_tree(x, h, y)
    for i in range(14):                                        # flower beds
        for side in (-1, 1):
            x, y = 450 + side * (190 + i * 24), -10 - (i % 3) * 6
            s.poly(s.curve(x, y, 9, 1.6, 0, 360, 16), s.mat(((206, 70, 76), (240, 190, 80), (232, 232, 226))[i % 3]))
    s.crowd(46, 330, 570, -4, -36, seed=9)
    s.dim_bottom(-30, 0.7)
