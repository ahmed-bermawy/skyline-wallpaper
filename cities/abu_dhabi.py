"""Abu Dhabi: Sheikh Zayed Grand Mosque, Etihad Towers, Qasr Al Watan and the Louvre dome."""
import math, random

NAME, LAT, LON, TZ = "Abu Dhabi", 24.4539, 54.3773, "Asia/Dubai"
NAME_AR, METHOD = "أبوظبي", "dubai"

WHITE = (250, 248, 242)
GOLD = (226, 178, 74)
GLASS = (106, 146, 188)
WATER = (62, 142, 164)


def minaret(s, x, h):
    """Square, then octagonal, then round, under a gold lantern."""
    s.block(x - 5, 10, h * 0.36, 0, WHITE)
    for k in (0.06, 0.2):
        s.arch(x, h * k, 3.4, 8)
    s.solid(x, h * 0.36, [(6, 0), (6, 1.8), (4, 2), (3.8, h * 0.24)], WHITE)
    s.arch(x, h * 0.42, 2, 9)
    s.solid(x, h * 0.6, [(3.8, 0), (5.6, 2), (5.6, 3.4), (2.8, 3.6), (2.6, h * 0.18)], WHITE)
    s.solid(x, h * 0.78, [(2.6, 0), (4.2, 1.8), (4.2, 3), (1.8, 3.2), (1.8, h * 0.08)], WHITE)
    s.solid(x, h * 0.86, [(2, 0), (2.3, h * 0.03), (1.2, h * 0.07), (0, h * 0.1)], GOLD)
    s.line([(x, h * 0.95), (x, h * 1.03)], 0.6, s.mat(GOLD))
    for k in (0.38, 0.63, 0.8):
        s.glow(x, h * k, 1.0, (190, 214, 255))


def pearl_dome(s, x, y, r):
    """Marble onion dome on a windowed drum, with its gold finial."""
    s.block(x - r * 0.86, r * 1.72, r * 0.42, y, WHITE)
    n = max(3, int(r / 2))
    for i in range(n):
        s.arch(x - r * 0.86 + (i + 0.5) * 1.72 * r / n, y + r * 0.04, r * 0.16, r * 0.34)
    prof = [(0.86, 0), (0.98, 0.14), (1.0, 0.34), (0.95, 0.56), (0.82, 0.8), (0.6, 1.02), (0.34, 1.19), (0.13, 1.32), (0.0, 1.46)]
    s.solid(x, y + r * 0.42, [(a * r, b * r) for a, b in prof], WHITE)
    s.line([(x, y + r * 1.85), (x, y + r * 2.24)], max(0.5, r * 0.06), s.mat(GOLD))
    s.poly(s.curve(x, y + r * 2.02, r * 0.07, r * 0.07, 0, 360, 10), s.mat(GOLD))


def mosque(s, x):
    s.rect(x - 212, -1, 424, 3, s.mat((232, 226, 214)))
    for dx in (-196, 196):
        minaret(s, x + dx, 112)
    for dx in (-118, 118):
        minaret(s, x + dx, 106)
    s.block(x - 206, 412, 18, 2, WHITE, split=0.9)             # the arcade on its gold-capped columns
    for i in range(34):
        cx = x - 200 + i * 12.1
        s.arch(cx, 2, 7.4, 14)
        s.rect(cx + 5, 2, 0.9, 9, s.mat((240, 236, 228)))
        s.rect(cx + 4.7, 10.4, 1.5, 1.6, s.mat(GOLD))
    s.rect(x - 207, 20, 414, 1.4, s.mat((228, 222, 212)))
    for i in range(26):
        cx = x - 196 + i * 15.7
        if abs(cx - x) > 88: pearl_dome(s, cx, 21, 4.6)
    s.block(x - 88, 176, 32, 2, WHITE, split=0.8)              # prayer hall
    s.rect(x - 89, 34, 178, 1.4, s.mat((228, 222, 212)))
    for i in range(12):
        if i not in (5, 6): s.arch(x - 77 + i * 14, 2, 8.4, 22)
    for dx, r in ((-74, 7), (74, 7)):
        pearl_dome(s, x + dx, 35, r)
    for dx in (-46, 46):
        s.block(x + dx - 15, 30, 5, 34, WHITE)
        pearl_dome(s, x + dx, 39, 14.5)
    s.block(x - 25, 50, 44, 2, WHITE)                          # the great portal
    s.arch(x, 2, 22, 36)
    s.line(s.curve(x, 23, 13.4, 19, 0, 180, 20), 1.1, s.mat(GOLD))
    s.block(x - 22, 44, 5, 46, WHITE)
    pearl_dome(s, x, 51, 21.5)


def etihad_towers(s, x):
    """Five tapering towers with sliced tops."""
    for dx, w, h, slant in ((0, 17, 76, 14), (21, 19, 112, -20), (44, 17, 92, 16), (66, 20, 128, 22), (91, 15, 66, -12)):
        s.glass(x + dx, w, h, 0, GLASS, slant=slant, split=0.7)
        s.line([(x + dx + w * 0.5, 0), (x + dx + w * 0.5, h)], 0.8, s.mat((172, 200, 224)))


def watan(s, x):
    """Qasr Al Watan, the palace: a white dome between lower ones."""
    s.block(x - 58, 116, 17, 0, WHITE, split=0.85)
    for i in range(15):
        s.arch(x - 53 + i * 7.6, 1, 3.8, 11)
    s.block(x - 20, 40, 25, 0, WHITE)
    s.arch(x, 0, 13, 20)
    for dx, r in ((-45, 6), (45, 6), (-28, 7), (28, 7)):
        pearl_dome(s, x + dx, 17, r)
    pearl_dome(s, x, 25, 15)


def louvre(s, x, y):
    """The floating lattice dome over its white galleries."""
    for dx, w, h in ((-66, 26, 6), (-36, 22, 8), (-10, 30, 6), (24, 18, 9), (46, 24, 6)):
        s.block(x + dx, w, h, y, WHITE)
        s.rect(x + dx + 2, y + 1.4, w * 0.5, 2.2, s.mat((104, 136, 156)))
    left, right = s.faces((190, 194, 202))
    cap = s.curve(x, y + 8, 74, 17, 0, 180, 40)
    s.poly(cap, left if s.sun_left else right)
    s.poly(s.curve(x, y + 8, 74, 17, 0, 90, 20) + [(x, y + 8)], right if s.sun_left else left)
    mesh = s.mat((122, 128, 142))
    for i in range(-9, 10):                                    # the star lattice
        a, b = x + i * 8, x + i * 8 + 10
        for p, q in ((a, b), (b, a)):
            top = lambda px: y + 8 + 17 * math.sqrt(max(0, 1 - ((px - x) / 74) ** 2))
            s.line([(p, y + 8.6), ((p + q) / 2, (y + 8 + top((p + q) / 2)) / 2), (q, top(q))], 0.35, mesh)
    s.rect(x - 75, y + 7, 150, 1.8, s.mat((226, 228, 232)))
    rnd = random.Random(3)
    for _ in range(40):                                        # the rain of light
        a = rnd.uniform(0.1, 3.04)
        s.glow(x + 74 * rnd.uniform(0.1, 0.94) * math.cos(a), y + 9 + 15 * rnd.uniform(0.1, 0.9) * math.sin(a), 0.4)


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 12, 44, seed=101)
    s.depth(0.34)
    s.skyline(620, 1000, 20, 62, seed=107)
    s.depth(0.14)
    etihad_towers(s, 652)
    s.floodlight(0.55)
    s.depth(0.2)
    watan(s, 846)
    s.depth(0.05)
    s.floodlight(0.7)
    s.trees(0, 620, 6, 10, 0, seed=5, gap=8)
    mosque(s, 330)
    s.floodlight(0)
    s.depth(0.02)
    s.rect(0, -6, 1000, 6, s.land((224, 208, 180)))
    s.rect(0, -0.6, 1000, 0.9, s.land((244, 236, 220)))
    for i, x in enumerate((14, 40, 66, 92, 560, 584, 610, 640, 764, 780, 916, 940, 964, 986)):
        s.date_palm(x, 19 + i * 5 % 8, -2)
    s.floodlight(0.4)
    louvre(s, 800, -9)
    s.floodlight(0)
    s.river(-7, WATER)
    s.depth(0)
    s.surf(12)
    s.dhow(560, -26, 30)
    s.dhow(206, -40, 38, flip=True)
    s.dim_bottom(-50, 0.55)
