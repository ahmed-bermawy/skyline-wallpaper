"""Tanta: the Mosque of Ahmad al-Badawi and its square, dressed for the Mawlid."""
import random

NAME, LAT, LON, TZ = "Tanta", 30.7865, 31.0004, "Africa/Cairo"
NAME_AR, METHOD = "طنطا", "egypt"

STONE = (236, 214, 178)
TRIM = (190, 146, 116)
DOME = (214, 196, 168)
BULBS = ((255, 96, 84), (255, 206, 92), (110, 226, 140), (112, 176, 255), (255, 140, 214))


def minaret(s, x):
    """Mamluk style: square shaft, octagon, open pavilion, bulb."""
    s.block(x - 5, 10, 46, 0, STONE)
    for y in (10, 22, 34):
        s.arch(x, y, 2.6, 7)
    for y, w in ((45, 13), (68, 10.5), (84, 8)):               # balconies on corbels
        s.poly([(x - w / 2 + 1.8, y - 2.6), (x - w / 2, y), (x + w / 2, y), (x + w / 2 - 1.8, y - 2.6)], s.mat(TRIM))
        s.rect(x - w / 2, y, w, 1.6, s.mat(STONE))
        s.glow(x - w / 2 + 1, y + 2, 0.55, (140, 255, 170))
        s.glow(x + w / 2 - 1, y + 2, 0.55, (140, 255, 170))
    s.block(x - 3.6, 7.2, 20, 47, STONE)
    s.arch(x, 51, 2, 9)
    s.block(x - 2.5, 5, 13, 70, STONE)
    for dx in (-1.6, 0, 1.6):                                  # pavilion columns
        s.rect(x + dx - 0.35, 86, 0.7, 6)
    s.block(x - 2.6, 5.2, 1.4, 92, STONE)
    s.dome(x, 93.4, 2.8, 5.6, DOME, pointed=True)


def mosque(s, x):
    s.block(x - 25, 50, 41, 0, STONE)                          # prayer hall behind the front
    for dx, r in ((-47, 13), (47, 13)):
        s.block(x + dx - r, 2 * r, 8, 30, STONE)
        for i in range(6):
            s.arch(x + dx - r + 2.2 + i * 4.3, 32, 1.8, 4.6)
        s.dome(x + dx, 38, r - 0.6, 15, DOME, pointed=True)
    s.block(x - 20, 40, 11, 41, STONE)
    for i in range(9):
        s.arch(x - 16.8 + i * 4.2, 43, 2, 6.4)
    s.rect(x - 20.8, 52, 41.6, 1.2, s.mat(TRIM))
    s.dome(x, 53.2, 19.4, 24, DOME, pointed=True)
    rib = s.mat((186, 162, 138))
    for k in (-0.75, -0.42, 0.42, 0.75):                       # carved ribs on the great dome
        s.line([(x + 19.4 * k * c, 53.2 + 24 * h) for c, h in ((1, 0.02), (0.93, 0.36), (0.72, 0.68), (0.38, 0.92))], 0.35, rib)
    s.block(x - 74, 148, 30, 0, STONE, split=1)                # the arcaded front
    for y in (8, 15, 22):                                      # ablaq: bands of darker stone
        s.rect(x - 74, y, 148, 1.1, s.mat((222, 188, 152)))
    for ax in [x + side * (20.5 + i * 13.2) for side in (-1, 1) for i in range(4)]:
        s.arch(ax, 0, 9.4, 22.5, s.mat(TRIM))
        s.arch(ax, 0, 7.4, 20.5)
        s.rect(ax - 0.3, 0, 0.6, 15, s.mat(TRIM))
    s.block(x - 13, 26, 37, 0, STONE, split=1)                 # the portal
    s.arch(x, 0, 19, 33, s.mat(TRIM))
    s.arch(x, 0, 15.5, 30)
    s.rect(x - 4, 0, 8, 12, s.mat((96, 62, 48)))
    for a, w, y in ((x - 74, 61, 30), (x + 13, 61, 30), (x - 13, 26, 37)):
        s.rect(a, y, w, 1, s.mat(TRIM))
        n = int(w / 3)
        for i in range(n):                                     # leaf-shaped crenellations
            cx = a + w * (i + 0.5) / n
            s.poly([(cx - 1, y + 1), (cx - 1.1, y + 2.4), (cx, y + 4), (cx + 1.1, y + 2.4), (cx + 1, y + 1)], s.mat(STONE))
    for side in (-1, 1):
        minaret(s, x + side * 82)


def stall(s, x, y, k, color):
    """Sweet stall of the kind that lines the square: striped awning, trays, a lamp."""
    s.rect(x, y, 22 * k, 11 * k, s.mat((126, 88, 72)))
    s.rect(x + 1.2 * k, y + 4.4 * k, 19.6 * k, 6 * k, tuple(int(a + (b - a) * 0.8 * s.night) for a, b in zip(s.mat((86, 62, 58)), (255, 204, 128))))
    for i in range(6):
        for j in range(3):                                     # pyramids of sweets and chickpeas
            s.poly(s.curve(x + (3 + i * 3.2 + (j % 2) * 0.8) * k, y + (4.9 + j * 0.9) * k, 0.8 * k, 0.7 * k, 0, 360, 8),
                   s.mat(((244, 206, 120), (238, 150, 150), (250, 238, 214))[(i + j) % 3]))
    for i in range(8):
        a = x + (i * 3 - 1) * k
        s.poly([(a + 0.5 * k, y + 14 * k), (a + 3.4 * k, y + 14 * k), (a + 3 * k, y + 9.4 * k), (a, y + 9.4 * k)],
               s.mat(color if i % 2 else (248, 240, 226)))


def garland(s, x0, x1, y, sag, seed):
    """String of coloured Mawlid bulbs and pennants between two poles."""
    n = int(abs(x1 - x0) / 5)
    pts = [(x0 + (x1 - x0) * i / n, y - sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
    s.line(pts, 0.25, s.mat((84, 72, 80)))
    for i, (x, yy) in enumerate(pts[1:-1]):
        c = BULBS[(i + seed) % len(BULBS)]
        if s.night > 0: s.glow(x, yy - 0.8, 0.75, c)
        else: s.poly([(x - 1.1, yy), (x + 1.1, yy), (x, yy - 2.6)], s.mat(c))


def paint(s):
    s.depth(0.62)
    s.flats(0, 1000, 14, 38, seed=51)
    s.depth(0.36)
    s.flats(0, 420, 12, 32, seed=52)
    s.flats(690, 1000, 12, 32, seed=53)
    s.depth(0.2)
    s.trees(0, 455, 8, 14, 0, seed=6, gap=9)
    s.trees(668, 1000, 8, 14, 0, seed=7, gap=9)
    s.depth(0.06)
    s.floodlight(0.55)
    mosque(s, 560)
    s.floodlight(0)
    # the square: pale paving with joints that run towards the horizon
    s.depth(0)
    s.ground(0.4, s.bottom, (166, 142, 124), (222, 196, 164))
    joint = s.mat((150, 124, 108))
    for i in range(-24, 25):
        s.line([(560 + i * 34, 0), (560 + i * (34 - 0.62 * s.bottom), s.bottom)], 0.3, joint)
    y = 1.0
    while y < -s.bottom:
        s.line([(0, -y), (1000, -y)], 0.25 + y / 260, joint)
        y *= 1.42
    s.poly([(546, 0), (574, 0), (574 - 0.235 * s.bottom, s.bottom), (546 + 0.235 * s.bottom, s.bottom)], s.land((196, 160, 132)))   # the way to the portal
    for x, k, c in ((383, 1.25, (196, 70, 62)), (419, 0.85, (62, 118, 146)), (662, 0.8, (222, 150, 62)),
                    (688, 1.05, (92, 138, 88)), (724, 1.4, (176, 72, 96)), (842, 1.0, (62, 118, 146))):
        stall(s, x, -2, k, c)
    for x, h in ((330, 27), (352, 22), (772, 24), (800, 29), (912, 25), (62, 26), (150, 23), (225, 28)):
        s.date_palm(x, h, -3, 0.03 if x % 4 else -0.03)
    rnd = random.Random(12)
    robes = ((66, 68, 98), (236, 230, 220), (126, 152, 176), (58, 52, 62), (150, 92, 84), (112, 122, 92))
    crowd = sorted(((rnd.uniform(3, 42), rnd.gauss(560, 190)) for _ in range(62)), key=lambda p: p[0])
    for y, x in crowd:                                         # far people first, near ones bigger
        s.person(x, -y, 4.2 + y * 0.075, rnd.choice(robes))
    poles = (300, 430, 560, 690, 820)
    for x in poles:
        if x != 560: s.rect(x - 0.4, -14, 0.8, 58, s.mat((92, 78, 84)))
    garland(s, 300, 430, 43, 9, 0)
    garland(s, 690, 820, 43, 9, 2)
    garland(s, 170, 300, 43, 9, 3)
    garland(s, 820, 950, 43, 9, 4)
    for x in (170, 950):
        s.rect(x - 0.4, -14, 0.8, 58, s.mat((92, 78, 84)))
    s.dim_bottom(-24, 0.66)
