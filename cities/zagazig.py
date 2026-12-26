"""Zagazig: Al-Fath Mosque on the Muweis canal, the university clock, Orabi on his horse and Tell Basta."""
import math, random

NAME, LAT, LON, TZ = "Zagazig", 30.5877, 31.5020, "Africa/Cairo"
NAME_AR, METHOD = "الزقازيق", "egypt"
ALIASES = ("zaqaziq", "az-zaqaziq", "al-zaqaziq", "bubastis", "sharqia")

STONE = (228, 196, 146)
PALE = (242, 220, 180)
CREAM = (236, 222, 190)
BRONZE = (96, 88, 78)
GRANITE = (190, 128, 104)
FLATS = ((226, 204, 170), (204, 158, 128), (236, 222, 196), (190, 146, 122), (214, 190, 160))


def mamluk_minaret(s, x, h, w, y=0):
    """Square foot, two eight-sided shafts with stalactite balconies, a colonnade and a bulb."""
    s.block(x - w, 2 * w, h * 0.34, y, STONE, split=0.62)
    s.arch(x, y + h * 0.2, w * 0.7, h * 0.1)
    for k in (0.1, 0.33):
        s.rect(x - w * 1.08, y + h * k, 2.16 * w, 0.9, s.mat(PALE))
    s.solid(x, y + h * 0.34, [(w * 0.8, 0), (w * 0.74, h * 0.2)], STONE)
    for k in (-0.45, 0.05, 0.5):
        s.arch(x + k * w, y + h * 0.38, w * 0.26, h * 0.1)
    s.solid(x, y + h * 0.53, [(w * 0.76, 0), (w * 1.24, h * 0.03), (w * 1.24, h * 0.045)], PALE)
    s.solid(x, y + h * 0.575, [(w * 0.62, 0), (w * 0.56, h * 0.17)], STONE)
    for j in range(5):                                         # zigzag bands on the round shaft
        s.line([(x + (i - 2) * w * 0.26, y + h * (0.595 + j * 0.028) + (i % 2) * 1.2) for i in range(5)], 0.35, s.mat((196, 160, 112)))
    s.solid(x, y + h * 0.735, [(w * 0.58, 0), (w * 0.98, h * 0.025), (w * 0.98, h * 0.038)], PALE)
    for k in (-0.42, -0.14, 0.14, 0.42):
        s.rect(x + k * w - 0.45, y + h * 0.77, 0.9, h * 0.085, s.mat(PALE))
    s.solid(x, y + h * 0.855, [(w * 0.66, 0), (w * 0.66, h * 0.014), (w * 0.34, h * 0.022), (w * 0.5, h * 0.05), (w * 0.3, h * 0.085), (0, h * 0.11)], PALE)
    s.line([(x, y + h * 0.96), (x, y + h * 1.03)], 0.5, s.mat((226, 178, 74)))
    for k in (0.57, 0.77):
        s.glow(x, y + h * k, 1.5, (150, 255, 180))


def al_fath(s, x, y):
    mamluk_minaret(s, x - 41, 134, 7.4, y)
    mamluk_minaret(s, x + 41, 134, 7.4, y)
    s.block(x - 64, 128, 25, y, STONE, split=0.86)
    for i in range(13):
        s.arch(x - 57 + i * 9.5, y + 4, 4.6, 14)
    s.battlement(x - 64, 128, 2, y + 25, 1.7, PALE, split=0.86)
    s.block(x - 25, 50, 32, y, STONE, split=0.8)               # the arcaded porch
    for dx in (-15.5, 0, 15.5):
        s.arch(x + dx, y, 11, 21)
        s.line(s.curve(x + dx, y + 12, 6.6, 9.6, 0, 180, 12), 0.7, s.mat(PALE))
    s.battlement(x - 25, 50, 2, y + 32, 1.7, PALE, split=0.8)
    for dx in (-48, 48):
        s.block(x + dx - 6, 12, 4, y + 26, STONE)
        s.dome(x + dx, y + 30, 6.4, 7.4, PALE, pointed=True)
    s.block(x - 21, 42, 11, y + 33, STONE)
    for i in range(8):
        s.arch(x - 17.6 + i * 5, y + 35, 2.5, 6.6)
    s.dome(x, y + 44, 20.5, 23, PALE, pointed=True)
    s.ribs(x, y + 44, 20.5, 20, (208, 178, 134))


def clock_tower(s, x, y):
    """The university clock: a slim tower wrapped in a concrete lattice."""
    s.block(x - 9, 18, 92, y, CREAM, split=0.6)
    dark, pale = s.mat((140, 122, 104)), s.mat((250, 240, 214))
    for j in range(20):
        for i in range(5):
            s.rect(x - 7.6 + i * 3.2, y + 6 + j * 3.7, 2, 2.4, dark)
    for i in range(6):
        s.rect(x - 9 + i * 3.4, y + 4, 0.8, 76, pale)
    s.block(x - 10.4, 20.8, 13, y + 81, CREAM, split=0.6)
    for cx, k in ((x - 4, 1.0), (x + 6.6, 0.62)):
        s.poly(s.curve(cx, y + 87.4, 4.7 * k, 4.7, 0, 360, 24), (255, 244, 204) if s.night > 0.4 else s.mat((252, 250, 242)))
        s.line([(cx, y + 87.4), (cx, y + 91)], 0.55, (52, 50, 60))
        s.line([(cx, y + 87.4), (cx + 2.4 * k, y + 86.2)], 0.55, (52, 50, 60))
    s.glow(x - 4, y + 87.4, 3.4, (255, 236, 170), 0.35)
    s.rect(x - 11.4, y + 94, 22.8, 1.8, pale)


def orabi(s, x, y):
    """Ahmed Orabi on horseback, on a tall stone pedestal."""
    s.rect(x - 22, y, 44, 2.6, s.mat((206, 196, 178)))
    s.rect(x - 17, y + 2.6, 34, 2.6, s.mat((222, 212, 194)))
    s.block(x - 12, 24, 17, y + 5, (214, 200, 176), split=0.7)
    s.rect(x - 13.4, y + 22, 26.8, 1.8, s.mat((238, 228, 208)))
    s.rect(x - 6, y + 10, 10, 6, s.mat((150, 128, 96)))
    b = y + 23.8
    P = lambda *pts: [(x + a * 1.12, b + c * 1.12) for a, c in pts]
    dark, lit = s.mat(BRONZE), s.mat((134, 122, 104))
    for leg in (((-8.4, 9), (-9.6, 4.4), (-8.6, 0), (-7.2, 0), (-7.6, 4.4), (-5.4, 8.4)), ((-6, 9), (-5.4, 4.6), (-6.2, 0), (-4.8, 0), (-3.4, 5), (-3.4, 9)),
                ((4.4, 9), (5, 4.4), (4.4, 0), (5.8, 0), (6.8, 5), (7.2, 9)), ((6.4, 10), (10.6, 8.6), (10.6, 4.4), (11.8, 4.4), (12.2, 9.6), (7.6, 12.4))):
        s.poly(P(*leg), dark)
    s.poly(P((-9.6, 9), (-10, 13), (-7, 15), (0, 13.8), (5, 15), (8.6, 21), (11, 23.4), (11.8, 21.8), (14.4, 18.2), (13.4, 17), (10.6, 18), (9, 13), (7.6, 8.6), (0, 7.6)), dark)
    s.poly(P((-9.4, 13.4), (-12.4, 12), (-13, 5), (-11.6, 5.4), (-10.4, 10)), dark)       # tail
    s.line(P((-7, 14.6), (0, 13.4), (5, 14.8), (8.4, 20.4)), 0.7, lit)
    s.poly(P((-2.6, 13), (-2.8, 21), (-1.4, 23.4), (1.8, 23.4), (2.8, 20.4), (2.4, 13)), dark)
    s.poly(P((-0.6, 14.4), (2.2, 14.6), (2.8, 8), (1.2, 6.6), (-0.4, 7.4)), dark)
    s.poly(P((1.6, 22), (6.6, 25.4), (7.2, 24.2), (2.6, 19.4)), dark)                     # the raised arm
    s.poly([(px, py) for px, py in s.curve(x + 0.3, b + 28.4, 2, 2.4, 0, 360, 12)], dark)
    s.poly(P((-1.4, 26.4), (-1.1, 30), (1.6, 30), (1.9, 26.4)), s.mat((150, 60, 52)))     # his tarboosh
    s.line(P((-2.8, 21), (-1.4, 23.4), (1.8, 23.4)), 0.6, lit)


def obelisk(s, x, y):
    s.rect(x - 14, y, 28, 2.4, s.mat((190, 178, 160)))
    s.block(x - 8, 16, 7, y + 2.4, (150, 128, 116))
    left, right = s.faces((228, 210, 178))
    s.poly([(x - 5, y + 9.4), (x - 3.4, y + 66), (x + 0.8, y + 66), (x + 1.4, y + 9.4)], left)
    s.poly([(x + 5, y + 9.4), (x + 3.4, y + 66), (x + 0.8, y + 66), (x + 1.4, y + 9.4)], right)
    s.poly([(x - 3.4, y + 66), (x + 0.4, y + 73), (x + 3.4, y + 66)], s.mat((240, 214, 140)))
    for j in range(13):                                        # carved signs
        s.rect(x - 2.6, y + 14 + j * 3.9, 1.8 + (j % 3) * 0.5, 1.5, s.mat((176, 152, 120)))


def meritamun(s, x, y):
    """The red granite queen of Tell Basta."""
    P = lambda *pts: [(x + a, y + b) for a, b in pts]
    s.block(x - 9, 18, 5, y, (176, 160, 140))
    left, right = s.faces(GRANITE)
    s.poly(P((-5.4, 5), (-5.6, 22), (-7, 34), (-6.6, 41), (-3, 43), (3, 43), (6.6, 41), (7, 34), (5.6, 22), (5.4, 5)), left if s.sun_left else right)
    s.poly(P((0.6, 5), (1, 43), (3, 43), (6.6, 41), (7, 34), (5.6, 22), (5.4, 5)), right if s.sun_left else left)
    s.poly(P((-4.8, 40), (-5.2, 50), (-3.4, 55), (3.4, 55), (5.2, 50), (4.8, 40), (2.4, 38), (-2.4, 38)), s.mat((150, 96, 82)))   # wig
    s.poly(s.curve(x, y + 48.6, 2.7, 4, 0, 360, 18), s.mat((214, 152, 126)))
    s.solid(x, y + 55, [(3.4, 0), (4, 5), (4, 5.6)], GRANITE)
    s.line(P((-6.4, 34), (-1, 30), (4.6, 33)), 0.8, s.mat((150, 96, 82)))
    for a in (-2.4, 0.2, 2.8):
        s.line(P((a, 6), (a * 0.9, 27)), 0.35, s.mat((150, 96, 82)))


def bastet(s, x, y):
    """The seated cat of the goddess Bastet."""
    P = lambda *pts: [(x + a, y + b) for a, b in pts]
    s.block(x - 9, 18, 6, y, (206, 180, 140))
    dark, lit = s.mat((58, 66, 70)), s.mat((104, 118, 120))
    s.poly(P((-6.4, 6), (-7.6, 11), (-6.4, 17), (-2.6, 23), (-1.2, 27), (4, 27), (4.4, 21), (4.6, 14), (5, 8), (6.8, 6)), dark)
    s.poly(P((-1.8, 26), (-2.4, 30), (-1.8, 36), (-0.2, 33), (2.4, 33), (4, 36), (4.6, 30), (5.8, 28), (4.4, 25.4)), dark)
    s.line(P((4.4, 22), (4.6, 14), (5, 8)), 0.8, lit)
    s.line(P((-6, 6.6), (-10, 7.6), (-11, 11)), 1.2, dark)
    s.line(P((-1.4, 26), (1.4, 24.4), (4.2, 25)), 1, s.mat((232, 186, 84)))


def tell_basta(s, x0, y):
    """Fallen granite of the temple among the reeds."""
    rnd = random.Random(12)
    s.poly([(x0 - 20, y), (x0 + 30, y + 7), (x0 + 120, y + 9), (x0 + 250, y + 8), (x0 + 250, y)], s.mat((206, 178, 130)))
    for dx, h, cap in ((22, 34, True), (39, 27, False), (150, 31, True), (166, 18, False), (184, 25, False)):
        s.solid(x0 + dx, y + 5, [(4.2, 0), (4.2, 1.6), (3.1, 2), (2.8, h)], GRANITE)
        if cap:                                                # palm capital
            s.solid(x0 + dx, y + 5 + h, [(2.8, 0), (3.4, 4), (5.4, 8.4), (5.4, 9.4)], (206, 146, 118))
            for a in (-2.6, 0, 2.6): s.line([(x0 + dx + a * 0.6, y + 5 + h), (x0 + dx + a * 1.4, y + 13 + h)], 0.4, s.mat((150, 96, 82)))
    for _ in range(22):
        x, w, h = x0 + rnd.uniform(0, 215), rnd.uniform(6, 13), rnd.uniform(3, 7)
        s.block(x, w, h, y + rnd.uniform(1, 5), rnd.choice((GRANITE, (206, 184, 148), (184, 160, 132))), split=0.7)


def rowing_boat(s, x, y, k, color):
    s.poly([(x - k, y + 0.26 * k), (x - 0.72 * k, y - 0.08 * k), (x + 0.7 * k, y - 0.08 * k), (x + k, y + 0.3 * k), (x + 0.6 * k, y + 0.12 * k), (x - 0.6 * k, y + 0.12 * k)], s.mat(color))
    s.line([(x - k, y + 0.26 * k), (x - 0.6 * k, y + 0.13 * k), (x + 0.6 * k, y + 0.13 * k), (x + k, y + 0.3 * k)], 0.07 * k, s.mat((246, 242, 230)))
    s.rect(x - 0.3 * k, y + 0.06 * k, 0.12 * k, 0.12 * k, s.mat((170, 126, 86)))
    s.rect(x + 0.2 * k, y + 0.06 * k, 0.12 * k, 0.12 * k, s.mat((170, 126, 86)))


def paint(s):
    s.depth(0.58)
    s.flats(0, 1000, 14, 38, seed=131, colors=FLATS)
    s.depth(0.36)
    s.flats(0, 420, 26, 58, seed=132, colors=FLATS)
    s.flats(585, 780, 24, 52, seed=133, colors=FLATS)
    s.flats(780, 1000, 14, 30, seed=134, colors=FLATS)
    s.depth(0.18)
    s.flats(0, 92, 40, 66, seed=135, colors=FLATS)
    s.flats(196, 268, 36, 56, seed=136, colors=FLATS)
    s.floodlight(0.5)
    clock_tower(s, 146, 0)
    s.floodlight(0)
    s.depth(0.1)
    s.trees(0, 420, 13, 22, 0, seed=6, gap=9)
    s.trees(580, 790, 12, 20, 0, seed=7, gap=9)
    s.depth(0.05)
    s.floodlight(0.75)
    al_fath(s, 500, 1)
    s.floodlight(0.6)
    s.depth(0.03)
    s.rect(0, -7, 1000, 8, s.land((196, 180, 152)))
    s.rect(0, 0.6, 1000, 0.9, s.land((236, 224, 198)))
    tell_basta(s, 782, 0)
    meritamun(s, 868, 6)
    bastet(s, 842, 6)
    obelisk(s, 700, 1)
    orabi(s, 316, 1)
    s.floodlight(0)
    for x, h in ((392, 30), (410, 24), (596, 25), (614, 31), (764, 30), (976, 32), (992, 26), (24, 30), (250, 29)):
        s.date_palm(x, h, 0)
    s.trees(420, 442, 7, 9, 0, seed=9, gap=5)
    s.trees(560, 584, 7, 9, 0, seed=10, gap=5)
    for x in range(8, 780, 27):                                # the railing and lamps of the corniche
        s.lamp(x, 9, 1, 0.6)
    s.line([(0, 4), (780, 4)], 0.35, s.mat((92, 110, 96)))
    for x in range(0, 780, 5): s.line([(x, 1), (x, 4)], 0.25, s.mat((92, 110, 96)))
    s.poly([(0, -7), (0, -2), (240, -4), (360, -7)], s.land((96, 128, 72)))                 # grassy banks
    s.poly([(1000, -7), (1000, -1), (800, -3), (640, -7)], s.land((96, 128, 72)))
    s.river(-7, (84, 116, 104))
    s.depth(0)
    rnd = random.Random(8)
    for x0, x1 in ((0, 80), (160, 230), (770, 880), (955, 1000)):    # reeds
        for _ in range(int((x1 - x0) * 0.8)):
            x, h = rnd.uniform(x0, x1), rnd.uniform(3, 8)
            s.line([(x, -9), (x + rnd.uniform(-1.5, 1.5), -9 + h)], 0.35, s.mat((92, 126, 66)))
    rowing_boat(s, 262, -22, 13, (64, 120, 168))
    rowing_boat(s, 610, -27, 16, (196, 78, 62))
    rowing_boat(s, 646, -24, 14, (70, 142, 116))
    rowing_boat(s, 420, -40, 19, (70, 120, 160))
    s.person(414, -38, 9, (236, 230, 220))
    s.dim_bottom(-46, 0.6)
