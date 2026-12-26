"""Riyadh: Kingdom Centre, Al Faisaliah, the KAFD towers, Masmak Fort and old Diriyah."""
import random

NAME, LAT, LON, TZ = "Riyadh", 24.7136, 46.6753, "Asia/Riyadh"
NAME_AR, METHOD = "الرياض", "makkah"

GLASS = (128, 170, 206)
STEEL = (184, 194, 206)
GOLD = (236, 180, 72)
MUD = (214, 158, 104)
SAND = (226, 188, 138)


def kingdom_centre(s, x):
    """The bottle-opener: a curved slab, its opening and the sky bridge."""
    left, right = s.faces(GLASS)
    out = [(21, 0), (22.5, 40), (22, 80), (19.5, 120), (17, 146)]
    notch = [(15 * (k / 12) ** 0.62, 100 + 41 * k / 12) for k in range(13)]                 # the parabola
    s.poly([(x - a, b) for a, b in out] + [(x - a, b) for a, b in reversed(notch)] + [(x, 0)], left)
    s.poly([(x + a, b) for a, b in out] + [(x + a, b) for a, b in reversed(notch)] + [(x, 0)], right)
    s.rect(x - 17.2, 140, 34.4, 6, s.mat(STEEL))
    s.rect(x - 15, 141.6, 30, 2.4, s.mat((70, 92, 124)))
    sheen = s.mat((210, 228, 240)) + (90,)
    for j in range(1, 28):
        s.line([(x - 21.4, j * 3.6), (x + 21.4, j * 3.6)], 0.3, sheen)
    s.panes(x - 20, 0, 40, 98, chance=0.35)
    if s.night:                                                # the opening is outlined in coloured light
        for a, b in notch:
            for side in (-1, 1):
                s.glow(x + side * a, b, 0.9, (130, 190, 255))
        s.glow(x, 143, 1.4, (190, 230, 255))
    s.block(x - 48, 96, 11, 0, (222, 206, 184))
    for i in range(14):
        s.arch(x - 44 + i * 6.8, 0, 3.6, 8)


def faisaliah(s, x):
    """Four corner beams meeting above a golden globe."""
    left, right = s.faces(STEEL)
    s.poly([(x - 18, 0), (x - 5.4, 92), (x, 92), (x, 0)], left)
    s.poly([(x + 18, 0), (x + 5.4, 92), (x, 92), (x, 0)], right)
    for j in range(1, 24):                                     # floors
        y = j * 3.8
        w = 18 - 12.6 * y / 92
        s.line([(x - w, y), (x + w, y)], 0.35, s.mat((112, 138, 170)))
    for y in (24, 48, 72):                                     # bracing between the levels
        w0, w1 = 18 - 12.6 * (y - 24) / 92, 18 - 12.6 * y / 92
        for a, b in ((-w0, w1), (w0, -w1)):
            s.line([(x + a, y - 24), (x + b, y)], 0.8, s.mat((232, 236, 240)))
    s.panes(x - 9, 0, 18, 70, chance=0.4)
    s.ball(x, 100, 8.2, GOLD)
    for a in (-0.5, 0, 0.5):
        s.line(s.curve(x, 100, 8.2 * abs(a) + 0.1, 8.2, 90, 270 if a < 0 else -90, 14), 0.3, s.mat((180, 124, 48)))
    s.glow(x, 100, 5, strength=0.7)
    for side in (-1, 1):
        s.line([(x + side * 18, 0), (x + side * 5.4, 92), (x + side * 8.6, 101), (x + side * 2.4, 114), (x, 134)], 1.5, s.mat((238, 240, 242)))
    s.solid(x, 112, [(2.4, 0), (1.2, 12), (0.3, 28)], STEEL)
    s.glow(x, 139, 0.9, (255, 90, 80))


def mud_wall(s, x, w, h, y=0):
    """Najdi mud wall: pointed crenels and triangular openings."""
    s.block(x, w, h, y, MUD, split=0.78)
    left, right = s.faces(MUD)
    n = max(2, int(w / 3.4))
    for i in range(n):
        cx = x + (i + 0.5) * w / n
        lit = (cx - x) / w < (0.78 if s.sun_left else 0.22)
        s.poly([(cx - 1.4, y + h), (cx - 0.9, y + h + 1.4), (cx, y + h + 2.8), (cx + 0.9, y + h + 1.4), (cx + 1.4, y + h)], left if lit else right)
    for i in range(int(w / 5)):
        cx = x + 3 + i * 5
        s.poly([(cx - 0.8, y + h * 0.72), (cx, y + h * 0.72 + 1.6), (cx + 0.8, y + h * 0.72)], s.mat((104, 70, 58)))


def round_tower(s, x, r, h, y=0):
    s.solid(x, y, [(r * 1.12, 0), (r, h * 0.55), (r * 0.9, h)], MUD)
    left, right = s.faces(MUD)
    for i in range(6):
        cx = x + (i - 2.5) * r * 0.32
        s.poly([(cx - r * 0.13, y + h), (cx, y + h + r * 0.42), (cx + r * 0.13, y + h)], left if (i < 3) else right)
    for k in (0.62, 0.8):
        for dx in (-0.4, 0, 0.4):
            s.poly([(x + dx * r - 0.7, y + h * k), (x + dx * r, y + h * k + 1.5), (x + dx * r + 0.7, y + h * k)], s.mat((104, 70, 58)))


def masmak(s, x, y):
    s.floodlight(0.7)
    mud_wall(s, x + 16, 128, 25, y)
    round_tower(s, x + 14, 11, 38, y)
    round_tower(s, x + 146, 11, 38, y)
    mud_wall(s, x + 66, 24, 32, y)
    s.rect(x + 73, y, 10, 14, s.mat((112, 72, 50)))            # the palm-wood gate
    for i in range(1, 4):
        s.line([(x + 73 + i * 2.5, y), (x + 73 + i * 2.5, y + 14)], 0.3, s.mat((74, 48, 40)))
    s.rect(x + 71, y + 14, 14, 1.2, s.mat((150, 100, 66)))
    for i in range(18):                                        # roof beam ends
        s.rect(x + 28 + i * 6.4, y + 11, 1, 1, s.mat((104, 70, 58)))
    s.floodlight(0)


def turaif(s):
    """The ruined palaces of At-Turaif on their hill, home of the first Saudi state."""
    s.poly([(-10, -4), (0, 13), (70, 18), (180, 15), (236, 6), (262, -4)], s.land(SAND))
    s.floodlight(0.6)
    rnd = random.Random(5)
    for x, w, h in ((-6, 34, 24), (40, 22, 34), (72, 40, 22), (120, 20, 30), (148, 36, 18), (190, 24, 12)):
        mud_wall(s, x, w, h, 15 if x < 150 else 10)
    round_tower(s, 62, 7, 38, 16)
    round_tower(s, 142, 6, 30, 14)
    for x, w, h in ((14, 30, 12), (56, 26, 15), (96, 34, 11), (150, 26, 10), (184, 26, 8)):
        mud_wall(s, x, w, h, 8 + rnd.uniform(-2, 2))
    s.floodlight(0)


def paint(s):
    s.depth(0.62)
    s.poly([(0, 0), (0, 22), (120, 26), (240, 22), (330, 26), (520, 20), (700, 24), (860, 18), (1000, 22), (1000, 0)], s.land((212, 172, 132)))
    s.flats(240, 1000, 8, 24, seed=41, colors=((232, 214, 184), (222, 200, 170), (240, 226, 204)))
    s.depth(0.36)                                              # King Abdullah Financial District
    for x, w, h, sl in ((300, 17, 60, 6), (321, 15, 78, -7), (340, 20, 112, 14), (364, 16, 84, 5), (384, 18, 66, -6), (406, 14, 50, 4)):
        s.glass(x, w, h, 0, (120, 156, 194), slant=sl)
    s.depth(0.3)
    s.skyline(440, 1000, 14, 44, seed=12)
    s.depth(0.1)
    faisaliah(s, 528)
    kingdom_centre(s, 700)
    s.depth(0.04)
    s.ground(1, s.bottom, (186, 142, 100), SAND)
    s.poly([(0, -16), (180, -12), (420, -20), (640, -14), (1000, -22), (1000, s.bottom), (0, s.bottom)], s.land((204, 160, 114)))
    s.poly([(0, -44), (260, -36), (560, -46), (1000, -34), (1000, s.bottom), (0, s.bottom)], s.land((184, 140, 100)))
    turaif(s)
    s.depth(0)
    for x in range(286, 800, 27):
        s.date_palm(x, 15 + x % 5, -3)
    masmak(s, 806, -5)
    for x, h, y in ((776, 26, -9), (832, 20, -12), (975, 28, -12), (240, 26, -8), (262, 21, -10), (20, 24, -8), (196, 20, -7)):
        s.date_palm(x, h, y)
    s.crowd(22, 800, 960, -10, -22, seed=3, colors=((248, 246, 240), (60, 58, 74)))
    s.dim_bottom(-30, 0.7)
