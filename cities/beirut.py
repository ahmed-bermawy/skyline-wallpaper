"""Beirut: the Pigeon Rocks of Raouche, Mohammad Al-Amin Mosque and Mount Lebanon under snow."""
import random

NAME, LAT, LON, TZ = "Beirut", 33.8938, 35.5018, "Asia/Beirut"
NAME_AR, METHOD = "بيروت", "egypt"

ROCK = (222, 192, 150)
AMBER = (232, 194, 132)
BLUE = (74, 140, 190)
SEA = (22, 112, 150)
FLATS = ((238, 222, 198), (226, 200, 170), (210, 186, 166), (244, 236, 220), (204, 212, 218))


def al_amin(s, x, y):
    """Amber stone, great blue dome, four 65-metre minarets."""
    for dx, h in ((-46, 92), (46, 92), (-62, 84), (62, 84)):
        s.block(x + dx - 3.4, 6.8, h * 0.44, y, AMBER)
        s.arch(x + dx, y + h * 0.24, 2.4, 9)
        s.solid(x + dx, y + h * 0.44, [(5, 0), (5, 1.8), (2.8, 2.2), (2.6, h * 0.2), (4.4, h * 0.22), (4.4, h * 0.24), (2.2, h * 0.25), (2, h * 0.38), (0, h * 0.56)], AMBER)
        s.glow(x + dx, y + h * 0.46, 1, (150, 255, 190))
        s.glow(x + dx, y + h * 0.68, 0.9, (150, 255, 190))
    s.block(x - 42, 84, 27, y, AMBER, split=0.8)
    for i in range(5):
        k = 1.4 if i == 2 else 1
        s.arch(x - 32 + i * 16, y, 8 * k, 16 * k)
        if i != 2: s.arch(x - 32 + i * 16, y + 18, 3.4, 6)
    s.battlement(x - 42, 84, 1.6, y + 27, 1.1, AMBER, split=0.8)
    for dx in (-28, 28):
        s.block(x + dx - 9, 18, 4, y + 28, AMBER)
        s.dome(x + dx, y + 32, 9, 8, BLUE)
    s.block(x - 21, 42, 11, y + 28, AMBER)
    for i in range(8):
        s.arch(x - 18 + i * 5.2, y + 30, 2.6, 7)
    s.dome(x, y + 39, 20.5, 20, BLUE)
    s.ribs(x, y + 39, 20.5, 20, (226, 178, 74), width=0.35)


def cathedral(s, x, y):
    """St George's Cathedral and its bell tower next door."""
    s.block(x, 34, 22, y, (240, 214, 168))
    s.poly([(x - 1, y + 22), (x + 17, y + 31), (x + 35, y + 22)], s.mat((202, 112, 84)))
    s.arch(x + 17, y, 7, 13)
    s.poly(s.curve(x + 17, y + 19, 3, 3, 0, 360, 12), s.mat((110, 90, 90)))
    s.block(x + 36, 10, 52, y, (240, 214, 168))
    for b in (16, 30, 42):
        s.arch(x + 41, y + b, 3.4, 7)
    s.poly([(x + 35, y + 52), (x + 41, y + 62), (x + 47, y + 52)], s.mat((202, 112, 84)))
    s.line([(x + 41, y + 61), (x + 41, y + 69)], 0.5)
    s.line([(x + 39, y + 66), (x + 43, y + 66)], 0.5)


def cliff(s, pts, y0, seed, green=True):
    """Layered limestone face down to the water."""
    s.poly(pts, s.mat(ROCK))
    rnd = random.Random(seed)
    xs = [p[0] for p in pts]
    top = lambda x: next((a[1] + (b[1] - a[1]) * (x - a[0]) / max(0.01, b[0] - a[0]) for a, b in zip(pts, pts[1:]) if a[0] <= x <= b[0]), y0)
    for _ in range(int((max(xs) - min(xs)) * 0.8)):            # strata and cracks
        x, w = rnd.uniform(min(xs) + 2, max(xs) - 14), rnd.uniform(4, 12)
        y = rnd.uniform(y0 + 1, max(y0 + 2, min(top(x), top(x + w)) - 2))
        if y < min(top(x), top(x + w)) - 1:
            s.line([(x, y), (x + w, y + rnd.uniform(-0.6, 0.6))], rnd.uniform(0.3, 0.8), s.mat(rnd.choice(((176, 142, 110), (196, 162, 124), (240, 216, 178)))))
    for x in range(int(min(xs)) + 6, int(max(xs)) - 6, 13):
        y = top(x)
        s.poly([(x, y), (x + 2, y * 0.45 + y0 * 0.55), (x + 4, y0 + 1), (x + 7, y0 + 1), (x + 5, y * 0.6 + y0 * 0.4), (x + 6, top(x + 6))], s.mat((168, 134, 108)) + (90,))
    if green:
        for x in range(int(min(xs)) + 4, int(max(xs)) - 4, 5):
            if rnd.random() < 0.7: s.tree(x, rnd.uniform(4, 7), top(x) - 2, seed=x)


def pigeon_rocks(s, x, y):
    left, right = s.faces(ROCK)
    arch = [(x + 17, y), (x + 16, y + 14), (x + 11, y + 26), (x + 2, y + 32), (x - 7, y + 28), (x - 12, y + 15), (x - 13, y)]
    s.poly([(x - 42, y), (x - 45, y + 12), (x - 42, y + 24), (x - 46, y + 36), (x - 41, y + 52), (x - 34, y + 61), (x - 20, y + 66), (x + 2, y + 67), (x + 2, y + 32)] + arch[4:], left)
    s.poly([(x + 2, y + 67), (x + 22, y + 65), (x + 36, y + 58), (x + 42, y + 44), (x + 39, y + 30), (x + 44, y + 16), (x + 42, y)] + arch[:4], right)
    s.poly([(x - 41, y + 52), (x - 34, y + 61), (x - 20, y + 66), (x + 2, y + 67), (x + 22, y + 65), (x + 36, y + 58), (x + 26, y + 60), (x + 4, y + 62), (x - 18, y + 61), (x - 32, y + 56)], s.land((150, 158, 104)))    # scrub on top
    p = x + 78                                                 # the slender rock
    s.poly([(p - 15, y), (p - 17, y + 12), (p - 13, y + 28), (p - 9, y + 42), (p - 3, y + 53), (p + 1, y + 55), (p + 2, y)], left)
    s.poly([(p + 1, y + 55), (p + 6, y + 50), (p + 11, y + 36), (p + 13, y + 20), (p + 17, y + 8), (p + 16, y), (p + 2, y)], right)
    rnd = random.Random(3)
    for lo, hi, a, b in ((4, 58, -40, -18), (36, 60, -36, 32), (4, 50, 20, 38), (4, 36, 66, 88)):    # weathered layers
        for _ in range(20):
            yy, xx, w = rnd.uniform(lo, hi), rnd.uniform(a, b - 6), rnd.uniform(4, 11)
            s.line([(x + xx, y + yy), (x + min(b, xx + w), y + yy + rnd.uniform(-0.8, 0.8))], rnd.uniform(0.3, 0.8), s.mat(rnd.choice(((172, 136, 106), (194, 158, 122), (242, 218, 180)))) + (170,))
    s.line(arch, 1.0, s.mat((170, 134, 106)))
    s.rocks(x - 52, x + 50, y, 8, 1.4, 3.4)
    s.rocks(p - 22, p + 22, y, 9, 1.4, 3)


def paint(s):
    s.depth(0.62)
    s.mountain(-120, 760, 112, seed=52, color=(140, 146, 160), peak=0.46, rough=0.35, snow=0.36)
    s.mountain(420, 1120, 84, seed=57, color=(140, 146, 160), peak=0.4, rough=0.35, snow=0.2)
    s.depth(0.44)
    s.poly([(0, 0), (0, 26), (200, 34), (420, 26), (640, 30), (820, 14), (1000, 6), (1000, 0)], s.land((132, 144, 112)))
    s.flats(0, 860, 20, 46, seed=53, colors=FLATS)
    s.rect(600, -9, 400, 10, s.mat((70, 146, 178)))           # open sea behind the rocks
    s.depth(0.2)
    s.flats(0, 120, 24, 60, seed=54, colors=FLATS, y=8)
    s.flats(318, 640, 26, 74, seed=55, colors=FLATS, y=8)
    for x, w, h in ((352, 18, 88), (470, 20, 98), (560, 17, 82)):
        s.glass(x, w, h, 6, (150, 178, 200))
    s.depth(0.06)
    s.trees(90, 340, 8, 14, 10, seed=4, gap=8)
    s.floodlight(0.65)
    cathedral(s, 262, 12)
    al_amin(s, 186, 12)
    s.floodlight(0)
    s.depth(0.02)
    s.trees(0, 330, 6, 10, 9, seed=6, gap=9)
    cliff(s, [(-6, -9), (-6, 12), (120, 13), (300, 12), (420, 15), (540, 18), (622, 17), (650, 11), (664, -9)], -9, 5)
    s.rect(0, 11, 330, 1.4, s.mat((244, 232, 208)))            # the corniche rail
    for x in range(14, 640, 30):
        s.lamp(x, 9, 13, 0.6)
    for i, x in enumerate(range(20, 330, 34)):
        s.date_palm(x + i * 7 % 9, 17 + i * 5 % 6, 11)
    s.floodlight(0.45)
    pigeon_rocks(s, 780, -9)
    s.floodlight(0)
    s.river(-9, SEA)
    s.depth(0)
    s.rocks(0, 664, -10, 3, 1.6, 4)
    s.surf(7)
    s.boat(700, -22, 20, (206, 70, 60))
    s.boat(420, -30, 30, (40, 112, 168), flip=True)
    s.boat(890, -40, 36, (246, 196, 82), flip=True)
    if s.day > 0.2:
        for x, y, k in ((700, 72, 5), (724, 80, 4), (838, 76, 5), (680, 60, 3)):
            s.gull(x, y, k)
    s.dim_bottom(-54, 0.55)
