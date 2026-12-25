"""Hamburg: the Elbphilharmonie, the warehouses of the Speicherstadt, St Michael's and the port on the Elbe."""
import math, random

NAME, LAT, LON, TZ = "Hamburg", 53.5511, 9.9937, "Europe/Berlin"
NAME_AR, METHOD = "هامبورج", "mwl"
ALIASES = ("hamburgo", "هامبورغ")

BRICK = (178, 88, 66)
DEEP = (150, 72, 58)
COPPER = (112, 180, 156)
STONE = (222, 206, 176)
GLASS = (142, 184, 210)
PALE = (240, 228, 206)
CRANE = (52, 104, 168)
FLATS = ((236, 226, 206), (214, 190, 164), (206, 128, 102), (228, 208, 180), (190, 110, 88))


def speicherstadt(s, x0, x1, y):
    """Seven storeys of red brick, gables, hoists and copper roofs."""
    rnd = random.Random(5)
    x = x0
    while x < x1 - 8:
        w = min(rnd.uniform(40, 50), x1 - x)
        h, c = rnd.uniform(56, 64), rnd.choice((BRICK, DEEP, (190, 100, 74)))
        s.block(x, w, h, y, c, split=0.88)
        s.poly([(x - 0.5, y + h), (x + 4, y + h + 10), (x + w - 4, y + h + 10), (x + w + 0.5, y + h)], s.mat(COPPER))
        n = int(w / 6)
        for j in range(6):
            s.rect(x, y + 8.6 + j * 8.6, w, 0.6, s.mat((216, 140, 108)))
            for i in range(n):
                cx = x + w * (i + 0.5) / n
                if abs(cx - x - w / 2) > 4.6: s.arch(cx, y + 2 + j * 8.6, 2.9, 5.6)
        m = x + w / 2                                          # the gable with its loading doors and hoist
        s.block(m - 6.4, 12.8, h + 8, y, c)
        s.poly([(m - 7, y + h + 8), (m - 4, y + h + 13), (m - 4, y + h + 16), (m, y + h + 21), (m + 4, y + h + 16), (m + 4, y + h + 13), (m + 7, y + h + 8)], s.mat(c))
        for j in range(7): s.rect(m - 2.4, y + 2 + j * 8.6, 4.8, 6, (255, 200, 118) if s.night > 0.4 and rnd.random() < 0.7 else s.mat((92, 122, 112)))
        s.line([(m, y + h + 13), (m + 5, y + h + 13)], 0.8)
        s.line([(m + 5, y + h + 13), (m + 5, y + h * 0.5)], 0.25)
        if rnd.random() < 0.6:                                 # corner turret
            s.solid(x + 3, y + h - 6, [(3, 0), (3, 12), (3.8, 12.6), (0, 27)], COPPER)
        s.glow(m, y + 3, 1.6, (255, 190, 100))
        x += w


def st_michael(s, x, y):
    """The Michel: a baroque copper tower, seen from every ship on the Elbe."""
    s.block(x + 6, 62, 30, y, BRICK, split=0.85)
    for i in range(5): s.arch(x + 17 + i * 11, y + 5, 5, 19)
    s.poly([(x + 4, y + 30), (x + 14, y + 46), (x + 60, y + 46), (x + 70, y + 30)], s.mat(COPPER))
    s.block(x - 13, 26, 60, y, BRICK)
    for b in (5, 25): s.arch(x, y + b, 8, 15)
    s.rect(x - 14, y + 44, 28, 1.6, s.mat(PALE))
    s.rect(x - 14.4, y + 59, 28.8, 2, s.mat(PALE))
    s.poly(s.curve(x, y + 52, 6, 6, 0, 360, 24), (255, 240, 200) if s.night > 0.4 else s.mat((60, 74, 84)))
    s.line([(x, y + 52), (x, y + 56.4)], 0.7, s.mat((232, 186, 84)))
    s.line([(x, y + 52), (x + 3, y + 50.4)], 0.7, s.mat((232, 186, 84)))
    s.solid(x, y + 61, [(12, 0), (11, 6), (8.4, 10)], (86, 130, 120))
    for a in (-7.4, -3.7, 0, 3.7, 7.4): s.rect(x + a - 0.8, y + 70, 1.6, 15, s.mat(COPPER))         # open colonnade
    s.solid(x, y + 85, [(9.6, 0), (9.6, 2), (8.6, 7), (5, 13), (2.6, 16), (2.4, 21), (3.4, 22), (2, 27), (0, 36)], (86, 130, 120))
    s.line([(x, y + 120), (x, y + 127)], 0.6, s.mat((232, 186, 84)))
    s.glow(x, y + 77, 3, (255, 214, 140), 0.7)


def rathaus(s, x, y):
    s.block(x - 62, 124, 28, y, STONE, split=0.9)
    for i in range(15):
        cx = x - 56 + i * 8
        if abs(cx - x) < 11: continue
        s.arch(cx, y + 3, 4, 9)
        s.arch(cx, y + 15, 4, 10)
    s.poly([(x - 63, y + 28), (x - 57, y + 41), (x + 57, y + 41), (x + 63, y + 28)], s.mat(COPPER))
    for i in range(12): s.poly([(x - 52 + i * 9 - 1.8, y + 31), (x - 52 + i * 9, y + 36), (x - 52 + i * 9 + 1.8, y + 31)], s.mat((206, 222, 202)))
    s.block(x - 11, 22, 66, y, STONE)
    s.arch(x, y, 9, 15)
    for b in (20, 36): s.arch(x, y + b, 7, 11)
    s.poly(s.curve(x, y + 57, 5.4, 5.4, 0, 360, 22), (255, 244, 206) if s.night > 0.4 else s.mat((250, 246, 234)))
    s.line([(x, y + 57), (x - 2.4, y + 60)], 0.6, (50, 52, 62))
    s.line([(x, y + 57), (x + 3.4, y + 57.6)], 0.6, (50, 52, 62))
    s.rect(x - 12.4, y + 66, 24.8, 1.8, s.mat(PALE))
    for a in (-10.4, 10.4): s.solid(x + a, y + 66, [(2, 0), (2, 5), (0, 13)], COPPER)
    s.solid(x, y + 68, [(9, 0), (8, 8), (5, 14), (4.6, 20), (5.6, 21), (3, 27), (0, 48)], COPPER)
    s.line([(x, y + 114), (x, y + 121)], 0.6, s.mat((232, 186, 84)))


def elbphilharmonie(s, x, y):
    """A wave of glass on top of an old brick warehouse."""
    w = 134
    s.block(x, w, 36, y, BRICK, split=0.8)
    for j in range(5):
        for i in range(21): s.rect(x + 3.4 + i * 6.2, y + 3.4 + j * 6.4, 2.4, 2.4, s.mat((98, 56, 52)))
    s.rect(x, y + 36, w, 3.6, (255, 220, 150) if s.night > 0.4 else s.mat((60, 76, 92)))   # the open plaza
    top = [(0, 88), (6, 90), (14, 83), (24, 76), (34, 72), (46, 74), (58, 80), (66, 82.4), (74, 77), (84, 70), (94, 66), (104, 67), (116, 73), (126, 80), (134, 87)]
    f = 0.8 * w
    left, right = s.faces(GLASS)
    s.poly([(x, y + 39.6)] + [(x + a, y + b) for a, b in top] + [(x + w, y + 39.6)], left)
    cut = [(x + a, y + b) for a, b in top if a >= f - 3.2]
    s.poly([(x + f, y + 39.6), (x + f, y + 67.4)] + cut[1:] + [(x + w, y + 39.6)], right)
    def roof(a):
        for (p, q), (r, t) in zip(top, top[1:]):
            if p <= a <= r: return q + (t - q) * (a - p) / (r - p)
        return 66
    rnd = random.Random(3)
    seam = s.mat((206, 228, 240))
    for i in range(1, 27): s.line([(x + i * 5, y + 39.6), (x + i * 5, y + roof(i * 5))], 0.25, seam)
    for j in range(11):
        for i in range(27):
            a, b = i * 5 + 0.6, 41 + j * 4.3
            if b + 4 > roof(min(w, a + 2)): continue
            if s.night > 0.4 and rnd.random() < 0.45: s.rect(x + a, y + b, 3.6, 3.2, (255, 220, 150, int(rnd.uniform(110, 220) * s.night)))
            elif rnd.random() < 0.34:                          # bent panes that catch the light
                s.poly(s.curve(x + a + 1.9, y + b + 1.7, 1.9, 1.5, 0, 360, 10), s.mat(rnd.choice(((222, 240, 248), (92, 136, 172), (190, 220, 236)))))
    s.line([(x + a, y + b) for a, b in top], 1.1, s.mat((248, 250, 252)))


def gantry(s, x, y, k, flip=False, up=False):
    """Container crane, its boom out over the ship or raised."""
    f = -1 if flip else 1
    c = s.mat(CRANE)
    P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
    for a in (0, 17): s.line(P((a, 0), (a, 47)), 1.7 * k, c)
    s.line(P((0, 18), (17, 18)), 1.3 * k, c)
    s.line(P((0, 2), (17, 18), (0, 34), (17, 46)), 0.6 * k, c)
    s.line(P((-14, 47), (17, 47)), 2 * k, c)
    s.line(P((14, 47), (12, 70), (0, 47)), 1.1 * k, c)
    tip = (31, 84) if up else (52, 48)
    s.line(P((17, 47), tip), 1.7 * k, c)
    s.line(P((12, 70), ((17 + tip[0]) / 2, (47 + tip[1]) / 2)), 0.5 * k, c)
    s.line(P((12, 70), tip), 0.5 * k, c)
    s.line(P((12, 70), (-14, 48)), 0.5 * k, c)
    s.poly(P((3, 48), (3, 54), (10, 54), (10, 48)), s.mat((236, 236, 232)))
    if not up:
        s.line(P((36, 47), (36, 31)), 0.3 * k, c)
        s.poly(P((32, 26), (32, 31), (41, 31), (41, 26)), s.mat((222, 112, 48)))
    s.glow(x + 12 * k * f, y + 70 * k, 0.9, (255, 90, 80))
    s.glow(x + 8 * k * f, y + 45 * k, 1.6, (255, 230, 170))


def container_ship(s, x, y, w):
    rnd = random.Random(9)
    colors = ((206, 72, 54), (56, 116, 168), (232, 156, 60), (74, 144, 108), (226, 226, 220), (150, 70, 80), (62, 78, 120))
    i, a = 0, x + w * 0.05
    while a < x + w * 0.76:
        for j in range(rnd.choice((3, 4, 5, 5))): s.block(a, 11.4, 4.6, y + 11 + j * 4.8, rnd.choice(colors), split=0.9)
        a += 12
    s.poly([(x - 4, y + 13), (x + 5, y - 5), (x + w * 0.97, y - 5), (x + w, y + 12)], s.mat((40, 62, 104)))
    s.poly([(x + 3.4, y - 2), (x + 5, y - 5), (x + w * 0.97, y - 5), (x + w * 0.975, y - 2)], s.mat((176, 62, 52)))
    s.line([(x - 4, y + 13), (x + 6, y + 11), (x + w, y + 11.6)], 0.8, s.mat((236, 238, 240)))
    b = x + w * 0.8
    s.block(b, w * 0.1, 34, y + 11, (246, 246, 242))
    s.rect(b - 5, y + 41, w * 0.1 + 10, 4.4, s.mat((246, 246, 242)))
    s.rect(b - 4, y + 42, w * 0.1 + 8, 2, (255, 226, 160) if s.night > 0.4 else s.mat((66, 88, 112)))
    for j in range(5): s.panes(b, y + 12 + j * 5, w * 0.1, 4, step=4, chance=0.7)
    s.block(b + w * 0.11, 8, 24, y + 11, (214, 82, 60))


def windjammer(s, x, y, k):
    """The Rickmer Rickmers: green hull, three masts, sails furled."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    s.poly(P((-1.02, 0.14), (-0.9, -0.05), (0.84, -0.05), (0.98, 0.16), (0.7, 0.09), (-0.8, 0.08)), s.mat((52, 128, 96)))
    s.poly(P((-0.91, -0.02), (-0.9, -0.05), (0.84, -0.05), (0.86, -0.02)), s.mat((176, 62, 52)))
    s.line(P((-1.02, 0.14), (-0.8, 0.085), (0.7, 0.095), (0.98, 0.16)), 0.018 * k, s.mat(PALE))
    mast = s.mat((206, 158, 96))
    s.line(P((0.9, 0.13), (1.3, 0.3)), 0.022 * k, mast)
    for m, h in ((-0.56, 0.86), (0.04, 1.08), (0.56, 1.0)):
        s.line(P((m, 0.08), (m, h)), 0.026 * k, mast)
        for j, w in ((0.36, 0.25), (0.56, 0.2), (0.74, 0.15), (0.9, 0.1)):
            if m < 0 and j < 0.5: continue
            s.line(P((m - w, h * j), (m + w, h * j)), 0.02 * k, mast)
            s.line(P((m - w * 0.9, h * j + 0.014), (m + w * 0.9, h * j + 0.014)), 0.022 * k, s.mat(PALE))
        for a in (-0.27, 0.27): s.line(P((m, h * 0.96), (m + a, 0.1)), 0.006 * k)
    s.line(P((1.3, 0.3), (0.56, 0.98), (0.04, 1.06), (-0.56, 0.84), (-0.98, 0.14)), 0.006 * k)
    for i in range(12): s.glow(x + (-0.8 + i * 0.13) * k, y + 0.12 * k, 0.8)


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 12, 30, seed=151, colors=FLATS)
    s.depth(0.42)
    s.flats(180, 740, 16, 34, seed=152, colors=FLATS)
    s.solid(566, 0, [(4, 0), (2.4, 96)], (206, 208, 210))      # the television tower
    s.solid(566, 90, [(2.4, 0), (10, 4), (10, 7), (5, 9), (8, 14), (8, 16), (2, 18), (0.5, 50)], (206, 208, 210))
    s.glow(566, 138, 0.8, (255, 90, 80))
    s.depth(0.28)
    for x in (884, 940): gantry(s, x, 0, 0.8, up=x == 940)
    s.solid(300, 0, [(8, 0), (8, 54)], (92, 88, 92))           # St Nicholas, a blackened spire
    s.solid(300, 54, [(9, 0), (3.6, 34), (0, 72)], (92, 88, 92))
    s.depth(0.16)
    s.floodlight(0.65)
    rathaus(s, 480, 2)
    s.floodlight(0)
    s.flats(236, 420, 20, 34, seed=153, colors=FLATS)
    s.trees(236, 590, 9, 16, 0, seed=4, gap=9)
    s.depth(0.08)
    s.floodlight(0.65)
    st_michael(s, 346, 2)
    s.depth(0.04)
    speicherstadt(s, -8, 252, 1)
    elbphilharmonie(s, 588, 1)
    s.floodlight(0)
    s.depth(0.03)
    s.trees(262, 330, 8, 13, 0, seed=6, gap=9)
    s.trees(414, 580, 8, 13, 0, seed=7, gap=10)
    s.rect(0, -7, 1000, 8, s.mat((150, 128, 112)))
    s.rect(0, 0.6, 1000, 1, s.mat((206, 192, 172)))
    for x in range(4, 730, 14): s.rect(x, -7, 1, 7, s.mat((112, 94, 86)))
    for x in range(12, 730, 28): s.lamp(x, 8, 0.6, 0.6)
    gantry(s, 760, 1, 1.0)
    gantry(s, 846, 1, 1.0, up=True)
    gantry(s, 906, 1, 1.0)
    s.depth(0)
    container_ship(s, 748, -9, 262)
    s.river(-7, (84, 112, 122))
    container_ship(s, 748, -9, 262)
    s.surf(9)
    windjammer(s, 440, -16, 52)
    x, y, k = 232, -24, 46                                     # harbour ferry
    s.poly([(x - k * 0.5, y + 3), (x - k * 0.46, y - 2.6), (x + k * 0.44, y - 2.6), (x + k * 0.54, y + 4)], s.mat((248, 248, 244)))
    s.rect(x - k * 0.48, y - 0.6, k * 0.98, 1.6, s.mat((206, 52, 52)))
    s.block(x - k * 0.38, k * 0.68, 6.4, y + 3, (248, 248, 244), split=0.95)
    for i in range(9): s.rect(x - k * 0.35 + i * k * 0.07, y + 4.6, k * 0.05, 3, (255, 214, 140) if s.night > 0.5 else s.mat((70, 100, 130)))
    s.block(x + k * 0.1, k * 0.16, 4.6, y + 9.4, (248, 248, 244))
    if s.day > 0.2:
        for x, y, k in ((518, 126, 5), (534, 120, 4), (700, 104, 5), (270, 92, 4)): s.gull(x, y, k)
    s.dim_bottom(-50, 0.58)
