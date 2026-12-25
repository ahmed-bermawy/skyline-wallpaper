"""Istanbul: Hagia Sophia, the Blue Mosque, Galata Tower and the Maiden's Tower on the Bosphorus."""
import random

NAME, LAT, LON, TZ = "Istanbul", 41.0082, 28.9784, "Europe/Istanbul"
NAME_AR, METHOD = "إسطنبول", "turkey"

STONE = (212, 212, 212)
LEAD = (134, 150, 172)
ROSE = (222, 160, 132)
ROOF = (196, 100, 74)
HOUSES = ((240, 222, 192), (232, 200, 166), (222, 176, 150), (244, 234, 214), (206, 190, 176))
SEA = (30, 102, 140)


def pencil(s, x, y, h, w, color, balconies):
    """Ottoman minaret: fluted shaft, carved balconies, a lead cone."""
    s.block(x - w * 0.9, w * 1.8, h * 0.16, y, color)
    s.solid(x, y + h * 0.16, [(w * 0.62, 0), (w * 0.56, h * 0.62)], color)
    s.solid(x, y + h * 0.78, [(w * 0.72, 0), (0, h * 0.24)], LEAD)
    for k in balconies:
        s.solid(x, y + h * k, [(w * 0.56, 0), (w * 1.05, h * 0.02), (w * 1.05, h * 0.034)], color)
        s.glow(x, y + h * k + 2, 0.9)
    s.line([(x, y + h), (x, y + h * 1.05)], 0.5, s.mat((226, 178, 74)))


def ribbed(s, x, y, r, h):
    s.dome(x, y, r, h, LEAD)
    s.ribs(x, y, r, h, (106, 122, 146))


def windows_row(s, x0, x1, y, n, w, h):
    for i in range(n):
        s.arch(x0 + (x1 - x0) * (i + 0.5) / n, y, w, h)


def blue_mosque(s, x, y):
    for dx, h, b in ((-92, 88, (0.42, 0.58)), (92, 88, (0.42, 0.58)), (-60, 104, (0.38, 0.52, 0.65)), (60, 104, (0.38, 0.52, 0.65))):
        pencil(s, x + dx, y, h, 5, STONE, b)
    s.block(x - 88, 176, 14, y, STONE, split=0.86)             # courtyard
    windows_row(s, x - 86, x + 86, y + 2, 20, 4.4, 9)
    for i in range(18):
        s.dome(x - 81 + i * 9.5, y + 14, 4, 3, LEAD, finial=False)
    s.block(x - 54, 108, 26, y, STONE, split=0.82)
    windows_row(s, x - 52, x + 52, y + 4, 11, 5, 9)
    windows_row(s, x - 52, x + 52, y + 16, 15, 3, 6)
    for dx in (-44, 44):
        s.block(x + dx - 8, 16, 5, y + 26, STONE)
        ribbed(s, x + dx, y + 31, 8.6, 7)
    s.block(x - 36, 72, 6, y + 26, STONE)
    s.dome(x - 24, y + 32, 15, 9, LEAD, finial=False)          # half domes falling away on each side
    s.dome(x + 24, y + 32, 15, 9, LEAD, finial=False)
    s.dome(x, y + 32, 27, 14, LEAD, finial=False)
    windows_row(s, x - 22, x + 22, y + 33, 9, 2.4, 4.4)
    for dx in (-23, 23):                                       # weight towers
        s.block(x + dx - 3, 6, 17, y + 30, STONE)
        s.dome(x + dx, y + 47, 3.4, 4, LEAD)
    s.block(x - 19, 38, 7, y + 43, STONE)
    windows_row(s, x - 18, x + 18, y + 44, 10, 2, 5)
    ribbed(s, x, y + 50, 19.5, 16)


def hagia_sophia(s, x, y):
    for dx, h, w, c in ((-68, 84, 6.4, (210, 130, 104)), (70, 86, 5.4, STONE), (-54, 80, 5.4, STONE), (56, 82, 5.4, STONE)):
        pencil(s, x + dx, y, h, w, c, (0.58,))
    s.block(x - 62, 124, 19, y, ROSE, split=0.84)
    windows_row(s, x - 60, x + 60, y + 3, 14, 4.4, 9)
    for dx in (-52, -38, 38, 52):
        s.dome(x + dx, y + 19, 6, 5, LEAD, finial=False)
    for dx in (-32, 18):                                       # the massive buttresses
        s.block(x + dx, 14, 37, y, ROSE)
        s.poly([(x + dx - 1, y + 37), (x + dx + 7, y + 41), (x + dx + 15, y + 37)], s.mat(LEAD))
    s.block(x - 28, 56, 30, y, ROSE, split=0.8)
    s.poly(s.curve(x, y + 14, 17, 24, 0, 180, 20), s.mat((206, 146, 120)))
    windows_row(s, x - 15, x + 15, y + 15, 6, 3, 7)
    windows_row(s, x - 11, x + 11, y + 25, 4, 3, 6)
    s.dome(x - 24, y + 28, 15, 10, LEAD, finial=False)
    s.dome(x + 24, y + 28, 15, 10, LEAD, finial=False)
    s.block(x - 22, 44, 9, y + 34, ROSE)
    windows_row(s, x - 21, x + 21, y + 36, 13, 1.8, 5.6)
    ribbed(s, x, y + 43, 22, 16)


def galata(s, x, y):
    """Galata Tower with its arcaded top and pointed cap."""
    c = (214, 190, 156)
    s.solid(x, y, [(13.6, 0), (12.6, 48)], c)
    line = s.mat((176, 150, 122))
    for j in range(1, 14):
        s.line([(x - 13, y + j * 3.5), (x + 13, y + j * 3.5)], 0.22, line)
    for b, n in ((12, 3), (25, 3), (38, 4)):
        windows_row(s, x - 10, x + 10, y + b, n, 2.6, 5.4)
    s.solid(x, y + 47, [(12.6, 0), (14.6, 3), (14.6, 4.6)], c)
    s.solid(x, y + 51.6, [(12.4, 0), (12.2, 12)], c)
    windows_row(s, x - 12, x + 12, y + 52.6, 7, 2.6, 8.6)
    s.solid(x, y + 63.6, [(14.2, 0), (14.2, 1.6), (10.6, 2)], c)
    for i in range(9):
        s.glow(x - 13 + i * 3.25, y + 64.6, 0.6)
    s.solid(x, y + 65.6, [(10.4, 0), (10, 5)], c)
    s.solid(x, y + 70.6, [(11.4, 0), (5, 14), (0, 30)], (118, 128, 146))
    s.line([(x, y + 100), (x, y + 108)], 0.6, s.mat((226, 178, 74)))


def hillside(s, hill, x0, x1, rows, seed):
    """Tiled roofs stepping down to the water."""
    rnd = random.Random(seed)
    for row in range(rows, -1, -1):
        x = x0
        while x < x1:
            w, h = rnd.uniform(9, 16), rnd.uniform(9, 16)
            y, c = max(0, hill(x + w / 2) * row / rows - 4), rnd.choice(HOUSES)
            s.block(x, w, h, y, c)
            for j in range(int(h / 4.6)):
                for i in range(int(w / 3.6)):
                    lit = s.night > 0 and rnd.random() < 0.45
                    s.rect(x + 1.2 + i * 3.6, y + 1.8 + j * 4.4, 1.5, 2.3, (255, 208, 132, int(220 * s.night * (1 - s.haze))) if lit else s.mat((124, 112, 116)))
            s.poly([(x - 0.8, y + h), (x + w * 0.2, y + h + 3.6), (x + w * 0.8, y + h + 3.6), (x + w + 0.8, y + h)], s.mat(ROOF))
            if rnd.random() < 0.2: s.tree(x + w, rnd.uniform(9, 14), y, seed=int(x))
            x += w + rnd.choice((0, 0, 1.4))


def maidens_tower(s, x, y):
    s.poly([(x - 34, y - 3), (x - 30, y + 3), (x + 30, y + 3), (x + 34, y - 3)], s.mat((196, 180, 158)))
    s.block(x - 25, 40, 9, y + 3, (238, 222, 194), split=0.8)
    windows_row(s, x - 24, x + 14, y + 4.4, 8, 2.2, 5)
    s.poly([(x - 27, y + 12), (x - 21, y + 16), (x + 11, y + 16), (x + 17, y + 12)], s.mat(ROOF))
    s.block(x - 7, 14, 27, y + 3, (238, 222, 194))
    for b in (17, 24):
        windows_row(s, x - 6, x + 6, y + b, 3, 2, 4)
    s.rect(x - 9, y + 30, 18, 1.4, s.mat((250, 244, 230)))
    s.block(x - 5.4, 10.8, 7, y + 31, (238, 222, 194))
    windows_row(s, x - 5, x + 5, y + 32, 4, 1.7, 4.6)
    s.solid(x, y + 38, [(7, 0), (5.6, 3.6), (2.4, 5.6), (2, 9), (0, 14)], LEAD)
    s.line([(x, y + 50), (x, y + 64)], 0.6)
    s.poly([(x, y + 63), (x + 8, y + 62), (x + 8, y + 57.6), (x, y + 58.4)], s.mat((206, 44, 48)))
    s.glow(x, y + 35, 1.6)
    s.solid(x + 27, y + 3, [(2, 0), (1.5, 8), (2.4, 8.6), (1.4, 12), (0, 14)], (246, 246, 242))


def ferry(s, x, y, k, flip=False):
    """White Bosphorus ferry with its yellow funnel."""
    f = -1 if flip else 1
    P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
    s.poly(P((-0.52, 0.06), (-0.46, -0.05), (0.46, -0.05), (0.58, 0.08)), s.mat((40, 62, 92)))
    s.poly(P((-0.5, 0.06), (-0.48, 0.15), (0.48, 0.15), (0.56, 0.08)), s.mat((250, 250, 246)))
    s.poly(P((-0.4, 0.15), (-0.4, 0.24), (0.34, 0.24), (0.4, 0.15)), s.mat((250, 250, 246)))
    s.poly(P((0.12, 0.24), (0.12, 0.31), (0.26, 0.31), (0.29, 0.24)), s.mat((250, 250, 246)))
    s.poly(P((-0.12, 0.24), (-0.13, 0.4), (0.0, 0.4), (0.01, 0.24)), s.mat((236, 180, 60)))
    s.poly(P((-0.13, 0.36), (-0.13, 0.4), (0.0, 0.4), (0.0, 0.36)), s.mat((40, 40, 50)))
    pane = (255, 214, 140) if s.night > 0.5 else s.mat((92, 122, 150))
    for i in range(12):
        s.poly(P((-0.42 + i * 0.07, 0.085), (-0.42 + i * 0.07, 0.125), (-0.38 + i * 0.07, 0.125), (-0.38 + i * 0.07, 0.085)), pane)
        if i < 9: s.poly(P((-0.35 + i * 0.07, 0.175), (-0.35 + i * 0.07, 0.215), (-0.31 + i * 0.07, 0.215), (-0.31 + i * 0.07, 0.175)), pane)
    s.line(P((-0.9, -0.05), (-0.5, -0.03)), 0.03 * k, s.mat((236, 246, 250)) + (150,))


def bosphorus_bridge(s, x0, x1, y):
    steel = s.mat((150, 158, 172))
    a, b = x0 + (x1 - x0) * 0.2, x0 + (x1 - x0) * 0.8
    s.line([(x0, y), (x1, y)], 1.1, steel)
    main = [(a + (b - a) * i / 24, y + 3 + 41 * (2 * i / 24 - 1) ** 2) for i in range(25)]
    s.line(main, 0.6, steel)
    s.line([(x0, y + 4), (a, y + 44)], 0.6, steel)
    s.line([(b, y + 44), (x1, y + 4)], 0.6, steel)
    for px, py in main[1:-1]:
        s.line([(px, py), (px, y)], 0.25, steel)
        s.glow(px, py, 0.55, (190, 150, 255))
    for t in (a, b):
        s.rect(t - 1.5, 0, 3, y + 45, steel)
        s.glow(t, y + 46, 0.8, (255, 90, 80))


def paint(s):
    s.depth(0.62)
    s.poly([(0, 0), (0, 26), (110, 34), (240, 26), (330, 12), (460, 8), (640, 10), (800, 26), (920, 34), (1000, 30), (1000, 0)], s.mat((128, 146, 116)))
    s.skyline(120, 330, 14, 44, seed=151)
    s.depth(0.48)
    bosphorus_bridge(s, 250, 470, 17)
    # Galata on the left, the old city on the right
    s.depth(0.12)
    left = lambda x: 50 * max(0.0, 1 - abs((x - 130) / 175) ** 2.2)
    s.poly([(0, 0)] + [(x, left(x)) for x in range(0, 301, 10)] + [(300, 0)], s.mat((150, 160, 120)))
    s.floodlight(0.7)
    galata(s, 132, 42)
    s.floodlight(0)
    hillside(s, left, -4, 292, 4, 7)
    old = lambda x: 26 * max(0.0, 1 - abs((x - 745) / 300) ** 4)
    s.poly([(440, 0)] + [(x, old(x)) for x in range(440, 1001, 10)] + [(1000, 0)], s.mat((128, 150, 104)))
    s.trees(470, 1000, 11, 18, 14, seed=3, gap=9)
    s.floodlight(0.7)
    s.depth(0.05)
    hagia_sophia(s, 590, 24)
    blue_mosque(s, 806, 24)
    s.floodlight(0)
    s.depth(0.03)
    hillside(s, lambda x: max(0, old(x) - 10), 452, 1000, 2, 11)
    s.trees(456, 1000, 7, 11, 0, seed=12, gap=13)
    s.rect(0, -7, 300, 8, s.mat((206, 190, 166)))
    s.rect(452, -7, 548, 8, s.mat((206, 190, 166)))
    s.rect(296, -7, 160, 7.6, s.mat((96, 150, 176)))
    for x in list(range(14, 296, 30)) + list(range(466, 1000, 30)):
        s.lamp(x, 8, 0.6, 0.6)
    s.river(-7, SEA)
    s.depth(0)
    s.surf(11)
    s.floodlight(0.6)
    maidens_tower(s, 380, -20)
    s.floodlight(0)
    for k in range(9):                                         # its reflection
        s.rect(372 + (k % 2) * 2 - k * 0.6, -26 - k * 2.6, 15, 0.9, s.mat((236, 222, 196)) + (80 - k * 8,))
    ferry(s, 640, -30, 58, flip=True)
    ferry(s, 214, -18, 30)
    if s.day > 0.2:
        for x, y, k in ((640, 4, 5), (680, -4, 5), (706, 8, 4), (410, 74, 4), (432, 82, 5)):
            s.gull(x, y, k)
    s.dim_bottom(-54, 0.55)
