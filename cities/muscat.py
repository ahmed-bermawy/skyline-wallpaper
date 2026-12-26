"""Muscat: Al Alam Palace, the Sultan Qaboos Mosque and Al Jalali Fort under the Hajar mountains."""
import math

NAME, LAT, LON, TZ = "Muscat", 23.588, 58.3829, "Asia/Muscat"
NAME_AR, METHOD = "مسقط", "makkah"
ALIASES = ("masqat", "oman")

WHITE = (248, 242, 228)
SAND = (232, 212, 178)
FORT = (222, 188, 140)
GOLD = (228, 178, 70)
BLUE = (46, 128, 172)
ROCK = (150, 112, 90)
SEA = (30, 122, 142)


def grand_mosque(s, x):
    """Sultan Qaboos Grand Mosque: the tall central minaret, four lower ones, the gold lattice dome."""
    for dx in (-94, -52, 66, 94):
        minaret(s, x + dx, 62, 3)
    s.block(x - 100, 200, 15, 0, SAND, split=0.88)
    for i in range(20):
        s.arch(x - 95 + i * 10, 0.6, 6, 12)
    s.battlement(x - 100, 200, 1.4, 15, 1.1, SAND, split=0.88)
    s.block(x - 34, 74, 29, 0, SAND, split=0.8)                # the prayer hall
    for i in range(7):
        s.arch(x - 28 + i * 10.4, 2, 5, 16)
        s.arch(x - 28 + i * 10.4, 21, 2.6, 6)
    s.battlement(x - 34, 74, 1.8, 29, 1.1, SAND, split=0.8)
    s.block(x - 12, 30, 8, 30, SAND)
    for i in range(6):
        s.arch(x - 9.5 + i * 5, 31, 2.4, 6)
    prof = [(15 * math.cos(math.radians(a)), 19 * math.sin(math.radians(a))) for a in range(0, 90, 6)] + [(0, 21)]
    s.solid(x + 3, 38, prof, SAND)
    net = s.mat(GOLD)
    for k in range(-6, 7):                                     # pierced gold tracery
        s.line([(x + 3 + 15 * math.cos(math.radians(t)) * math.sin(math.radians(k * 13 + t * 0.7)), 38 + 19 * math.sin(math.radians(t))) for t in range(0, 88, 8)], 0.4, net)
        s.line([(x + 3 + 15 * math.cos(math.radians(t)) * math.sin(math.radians(k * 13 - t * 0.7)), 38 + 19 * math.sin(math.radians(t))) for t in range(0, 88, 8)], 0.4, net)
    s.line([(x + 3, 58), (x + 3, 65)], 0.7, net)
    minaret(s, x - 72, 104, 4.4)


def minaret(s, x, h, w):
    s.block(x - w, 2 * w, h * 0.4, 0, SAND)
    s.arch(x, h * 0.14, w * 0.6, h * 0.12)
    s.solid(x, h * 0.4, [(w * 1.25, 0), (w * 1.25, 2), (w * 0.8, 2.3), (w * 0.74, h * 0.26), (w * 1.15, h * 0.28), (w * 1.15, h * 0.3),
                         (w * 0.56, h * 0.31), (w * 0.54, h * 0.43), (w * 0.72, h * 0.45), (0, h * 0.56)], SAND)
    s.arch(x, h * 0.48, w * 0.5, h * 0.1)
    s.line([(x, h * 0.95), (x, h * 1.02)], 0.5, s.mat(GOLD))
    s.glow(x, h * 0.42, 0.9)
    s.glow(x, h * 0.7, 0.9)


def al_alam(s, x, y):
    """The palace: a flat roof on flaring gold and blue columns."""
    for side in (-1, 1):                                       # side wings
        a = x + 34 if side > 0 else x - 96
        s.block(a, 62, 17, y, WHITE, split=0.85)
        for i in range(7):
            s.arch(a + 5 + i * 8.7, y + 2, 5, 11.5)
        s.battlement(a, 62, 1.4, y + 17, 1.1, WHITE, split=0.85)
    s.block(x - 31, 62, 26, y, WHITE, split=0.9)
    for dx in (-15.5, 15.5):
        for b in (3, 14):
            for k in (-3.6, 0, 3.6):
                s.arch(x + dx + k, y + b, 2.6, 8)
    s.arch(x, y, 9, 21)
    gold, blue = s.mat(GOLD), s.mat(BLUE)
    for dx, c in ((-28, blue), (-7.5, gold), (7.5, gold), (28, blue)):    # columns open like trumpets
        s.poly([(x + dx - 1.8, y), (x + dx - 2, y + 15), (x + dx - 4, y + 23), (x + dx - 8.4, y + 29), (x + dx + 8.4, y + 29), (x + dx + 4, y + 23), (x + dx + 2, y + 15), (x + dx + 1.8, y)], c)
        s.poly([(x + dx, y), (x + dx, y + 16), (x + dx + 2, y + 24), (x + dx + 4.6, y + 29), (x + dx + 8.4, y + 29), (x + dx + 4, y + 23), (x + dx + 2, y + 15), (x + dx + 1.8, y)], (20, 26, 60, 60))
    s.rect(x - 41, y + 29, 82, 3.4, s.mat(WHITE))
    for i in range(27):
        s.rect(x - 40 + i * 3, y + 29.8, 1.4, 1.6, s.mat((198, 150, 86)))
    s.rect(x - 41, y + 32.4, 82, 0.8, s.mat((255, 252, 244)))
    s.flag(x, y + 33, 22, ((248, 248, 244), (206, 44, 48), (0, 128, 72)), hoist=(206, 44, 48), w=11)
    for dx in (-26, -9, 9, 26):
        s.glow(x + dx, y + 27, 1.2, strength=0.8)


def crag(s, pts, color=ROCK):
    """Jagged bare rock with vertical cracks."""
    s.poly(pts, s.land(color, 0.6))
    dark = s.mat(tuple(int(c * 0.66) for c in color)) + (130,)
    side = 1 if s.sun_left else -1
    low = min(p[1] for p in pts)
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if (ya - yb) * side > 0:
            m = low + (max(ya, yb) - low) * 0.3
            s.poly([(xa, ya), (xb, yb), (xb - side * 2, max(low, m - 3)), ((xa + xb) / 2, max(low, m + 4)), (xa + side, max(low, m))], dark)


def jalali(s, x, y):
    """Al Jalali Fort on its rock above the harbour."""
    crag(s, [(x - 104, y - 5), (x - 92, y + 9), (x - 80, y + 14), (x - 70, y + 27), (x - 56, y + 33), (x - 44, y + 39), (x + 40, y + 41),
             (x + 54, y + 34), (x + 64, y + 31), (x + 74, y + 17), (x + 90, y + 10), (x + 102, y - 5)])
    b = y + 38
    s.battlement(x - 44, 88, 17, b, 1.4, FORT, split=0.85)
    for cx, r, h in ((x - 46, 12, 28), (x + 46, 13, 25), (x + 6, 9, 30)):
        s.block(cx - r, 2 * r, h, b - 4, FORT)
        s.rect(cx - r, b + h - 9, 2 * r, 1, s.mat((190, 152, 110)))
        s.battlement(cx - r * 1.06, r * 2.12, 2, b + h - 4, 1.3, FORT, split=0.6)
        for dx in (-0.4, 0.4):
            s.arch(cx + dx * r, b + h * 0.35, 2, 4)
    for i in range(5):
        s.arch(x - 28 + i * 6.4, b + 6, 2.2, 4)
    s.flag(x - 46, b + 25, 18, ((248, 248, 244), (206, 44, 48), (0, 128, 72)), hoist=(206, 44, 48), w=10)
    s.line([(x - 60, y - 2), (x - 50, y + 10), (x - 62, y + 18), (x - 46, y + 28), (x - 40, y + 38)], 1.1, s.mat((226, 204, 170)))


def paint(s):
    s.depth(0.58)
    s.mountain(-80, 640, 112, seed=123, color=ROCK, peak=0.45, rough=0.6)
    s.mountain(420, 1090, 92, seed=127, color=ROCK, peak=0.55, rough=0.6)
    s.depth(0.36)
    s.mountain(-60, 420, 58, seed=131, color=ROCK, peak=0.4, rough=0.7)
    s.mountain(300, 860, 66, seed=137, color=ROCK, peak=0.5, rough=0.7)
    s.depth(0.2)
    s.flats(0, 780, 7, 17, seed=122, colors=(WHITE, (240, 232, 214), (232, 216, 188)))
    s.depth(0.08)
    s.trees(0, 760, 6, 10, 0, seed=5, gap=8)
    s.floodlight(0.65)
    grand_mosque(s, 182)
    al_alam(s, 508, 0)
    s.floodlight(0)
    s.depth(0.02)
    s.rect(0, -7, 1000, 7.4, s.land((222, 200, 168)))
    s.rect(0, 0.2, 1000, 0.9, s.land((246, 236, 214)))
    for i, x in enumerate((20, 44, 298, 322, 348, 372, 396, 620, 644, 668, 692)):
        s.date_palm(x, 17 + i * 5 % 8, -1)
    for x in range(24, 730, 30):
        s.lamp(x, 9, 0, 0.6)
    s.floodlight(0.6)
    jalali(s, 846, -5)
    s.floodlight(0)
    s.river(-7, SEA)
    s.depth(0)
    s.rocks(728, 960, -8, 4, 2, 5)
    s.surf(8)
    s.dhow(360, -24, 32)
    s.dhow(650, -32, 42, flip=True)
    s.dhow(204, -40, 34)
    s.dim_bottom(-52, 0.55)
