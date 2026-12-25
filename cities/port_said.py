"""Port Said: the Suez Canal Authority domes, the old lighthouse, Port Fouad's great mosque and ships in the canal."""
import random

NAME, LAT, LON, TZ = "Port Said", 31.2653, 32.3019, "Africa/Cairo"
NAME_AR, METHOD = "بورسعيد", "egypt"
ALIASES = ("bur said", "portsaid")

WHITE = (248, 246, 238)
GREEN = (84, 160, 138)
SAND = (232, 208, 164)
TIMBER = (150, 104, 76)
SEA = (32, 108, 142)


def green_dome(s, x, y, r, h):
    """Drum with small arches under a green dome."""
    s.block(x - r, 2 * r, r * 0.8, y, WHITE)
    n = 5
    for i in range(n):
        s.arch(x - r * 0.8 + i * r * 1.6 / (n - 1), y + r * 0.1, r * 0.24, r * 0.6)
    s.rect(x - r * 1.12, y + r * 0.8, r * 2.24, 1, s.mat((255, 252, 244)))
    s.dome(x, y + r * 0.8 + 1, r, h, GREEN)
    s.ribs(x, y + r * 0.8 + 1, r, h, (56, 122, 108))


def canal_house(s, x, y):
    """The Suez Canal Authority: white arcades on the water and three green domes."""
    def arcade(x0, w, b, h, n):
        for i in range(n):
            cx = x0 + (i + 0.5) * w / n
            s.arch(cx, b, w / n * 0.68, h, s.mat((96, 116, 124)))
            s.line(s.curve(cx, b + h * 0.62, w / n * 0.4, h * 0.4, 0, 180, 10), 0.45, s.mat((206, 200, 186)))
    s.rect(x - 128, y - 4, 256, 5, s.mat((214, 200, 176)))
    s.block(x - 118, 236, 33, y, WHITE, split=0.92)
    arcade(x - 116, 232, y + 1, 13, 26)
    arcade(x - 116, 232, y + 18, 12, 26)
    for b in (15.6, 32.4):
        s.rect(x - 120, y + b, 240, 1.4, s.mat((255, 253, 246)))
    for side in (-1, 1):                                       # projecting wings
        s.block(x + side * 88 - 20, 40, 38, y, WHITE, split=0.8)
        arcade(x + side * 88 - 18, 36, y + 1, 14, 4)
        arcade(x + side * 88 - 18, 36, y + 19, 13, 4)
        s.rect(x + side * 88 - 22, y + 38, 44, 1.6, s.mat((255, 253, 246)))
        green_dome(s, x + side * 88, y + 39, 13.5, 14)
    s.block(x - 30, 60, 45, y, WHITE, split=0.8)
    arcade(x - 28, 56, y + 1, 15, 5)
    arcade(x - 28, 56, y + 20, 14, 5)
    for i in range(9):
        s.arch(x - 25.6 + i * 6.4, y + 37, 3, 5.4)
    s.rect(x - 32, y + 45, 64, 1.8, s.mat((255, 253, 246)))
    s.block(x - 21, 42, 9, y + 46, WHITE)
    for i in range(7):
        s.arch(x - 17 + i * 5.6, y + 47, 3, 6)
    green_dome(s, x, y + 55, 17, 20)
    s.flag(x, y + 88, 20, ((206, 44, 48), (250, 248, 242), (36, 36, 42)), w=13)
    for i in range(20):
        s.glow(x - 114 + i * 12, y + 16, 0.7)


def lighthouse(s, x, y):
    """The octagonal concrete lighthouse of 1869."""
    s.block(x - 17, 34, 14, y, SAND)
    for i in range(4):
        s.arch(x - 12 + i * 8, y + 2, 3.6, 8)
    s.rect(x - 18.4, y + 14, 36.8, 1.4, s.mat(WHITE))
    a, b, h = 9, 6.4, 88
    left, right = s.faces(SAND)
    for lo, hi, c in ((-1, -0.42, left), (-0.42, 0.42, s.mat(SAND)), (0.42, 1, right)):    # three sides of the octagon
        s.poly([(x + a * lo, y + 15), (x + b * lo, y + h), (x + b * hi, y + h), (x + a * hi, y + 15)], c)
    for side in (-0.42, 0.42):
        s.line([(x + a * side, y + 15), (x + b * side, y + h)], 0.5, s.mat((250, 232, 196)))
    for i in range(5):
        s.arch(x, y + 24 + i * 13, 2.2, 4.4)
    s.solid(x, y + h, [(6.4, 0), (9.4, 3), (9.4, 5.6), (6, 6)], WHITE)
    s.rect(x - 4, y + h + 6, 8, 8, (255, 240, 180) if s.night > 0.4 else s.mat((128, 164, 176)))
    for d in (-4, -1.4, 1.4, 4):
        s.line([(x + d, y + h + 6), (x + d, y + h + 14)], 0.5, s.mat((92, 100, 104)))
    s.dome(x, y + h + 14, 5, 5, (92, 116, 112))
    if s.night > 0.3:
        s.beam([(x, y + h + 10), (1000, y + h + 70), (1000, y + h + 108)], (255, 244, 190, int(26 * s.night)))
    s.glow(x, y + h + 10, 4, (255, 238, 170))


def port_fouad_mosque(s, x, y):
    """Twin Mamluk minarets over a carved white dome."""
    for side in (-1, 1):
        mx = x + side * 27
        s.block(mx - 6, 12, 40, y, SAND)
        for b in (8, 24):
            s.arch(mx, y + b, 5, 11)
        s.solid(mx, y + 40, [(4.4, 0), (4.2, 20), (7, 24), (7, 26.4), (3.4, 27), (3.2, 42), (5.6, 45), (5.6, 47), (2, 47.6)], SAND)
        for d in (-1.6, 1.6):
            s.line([(mx + d, y + 43), (mx + d, y + 61)], 0.4, s.mat((190, 158, 116)))
        for d in (-2, 2):
            s.rect(mx + d - 0.4, y + 87, 0.8, 7, s.mat(SAND))
        s.solid(mx, y + 94, [(3.4, 0), (3.4, 1.4), (2, 2), (3, 5.4), (2.2, 8), (0, 11)], SAND)
        s.line([(mx, y + 104), (mx, y + 110)], 0.5, s.mat((226, 178, 74)))
        for b in (67, 88):
            s.glow(mx, y + b, 1.5, (130, 255, 160))
    s.block(x - 46, 92, 24, y, SAND, split=0.84)
    for i in range(8):
        s.arch(x - 40 + i * 11.4, y + 3, 5.4, 15)
    s.battlement(x - 46, 92, 1.4, y + 24, 1.6, SAND, split=0.84)
    s.block(x - 13, 26, 34, y, SAND)
    s.arch(x, y, 12, 26)
    s.block(x - 15, 30, 9, y + 28, SAND)
    for i in range(6):
        s.arch(x - 12 + i * 4.8, y + 30, 2.2, 5.6)
    s.dome(x, y + 37, 15.4, 19, WHITE, pointed=True)
    s.ribs(x, y + 37, 14.4, 18, (206, 184, 146))


def balcony_houses(s, x0, x1, seed):
    """The old quarter: four storeys of timber verandas over street arcades."""
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w, n = min(rnd.uniform(24, 34), x1 - x), rnd.choice((3, 3, 4))
        if w < 14: break
        c = rnd.choice(((226, 190, 140), (240, 220, 184), (206, 170, 140), (186, 200, 190)))
        h = n * 9 + 4
        s.block(x, w, h, 0, c, split=0.86)
        k = int(w / 5)
        for i in range(k):
            s.arch(x + (i + 0.5) * w / k, 0, 3.4, 7)
        for j in range(1, n):
            b = j * 9 + 1
            s.rect(x + 1, b, w - 2, 6.4, s.mat((112, 84, 74)))
            for i in range(k):
                if s.night and rnd.random() < 0.5: s.rect(x + 2.2 + i * (w - 2) / k, b + 1, 2, 4.4, (255, 208, 132, int(220 * s.night)))
            for i in range(k + 1):
                s.rect(x + 1 + i * (w - 2.8) / k, b, 0.8, 6.4, s.mat(TIMBER))
            s.rect(x + 0.4, b, w - 0.8, 2.2, s.mat((172, 124, 90)))
            s.rect(x, b - 1, w, 1, s.mat(WHITE))
        s.poly([(x - 1, h), (x + 1.6, h + 4), (x + w - 1.6, h + 4), (x + w + 1, h)], s.mat((176, 92, 70)))
        x += w + 1


def container_ship(s, x, y, k):
    """A container ship passing through; k is its length, bow to the left."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    s.poly(P((-0.5, -0.02), (0.5, -0.02), (0.48, -0.05), (-0.46, -0.05)), (10, 24, 52, 80))
    s.poly(P((-0.52, 0.1), (-0.47, -0.012), (0.47, -0.012), (0.5, 0.075), (-0.42, 0.075)), s.mat((36, 76, 116)))
    s.poly(P((-0.475, 0.0), (-0.47, -0.016), (0.47, -0.016), (0.475, 0.0)), s.mat((168, 54, 50)))
    s.line(P((-0.52, 0.1), (-0.42, 0.075), (0.5, 0.075)), 0.6, s.mat(WHITE))
    rnd = random.Random(7)
    colors = ((206, 74, 60), (62, 124, 172), (236, 168, 66), (88, 146, 112), (222, 220, 212), (176, 92, 62), (52, 84, 126))
    for i in range(17):
        if i == 12: continue
        for j in range(rnd.choice((4, 5, 5, 6)) - (2 if i < 2 else 0)):
            a, b = -0.4 + i * 0.052, 0.077 + j * 0.022
            s.poly(P((a, b), (a, b + 0.02), (a + 0.049, b + 0.02), (a + 0.049, b)), s.mat(rnd.choice(colors)))
            for t in (0.016, 0.033):
                s.line(P((a + t, b + 0.002), (a + t, b + 0.018)), 0.2, (20, 24, 48, 70))
    s.poly(P((0.222, 0.075), (0.222, 0.245), (0.272, 0.245), (0.272, 0.075)), s.mat(WHITE))
    s.poly(P((0.21, 0.225), (0.21, 0.24), (0.284, 0.24), (0.284, 0.225)), (255, 226, 160) if s.night > 0.5 else s.mat((74, 100, 126)))
    for j in range(5):
        for i in range(3):
            q = P((0.23 + i * 0.014, 0.095 + j * 0.024))[0]
            s.rect(*q, 0.006 * k, 0.008 * k, (255, 220, 150) if s.night > 0.5 else s.mat((92, 116, 138)))
    s.line(P((0.247, 0.245), (0.247, 0.285)), 0.5)
    s.glow(*P((0.247, 0.285))[0], 1, (255, 90, 80))
    s.glow(*P((-0.5, 0.11))[0], 1)


def ferry(s, x, y, k):
    """The free ferry between Port Said and Port Fouad."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    s.poly(P((-0.56, 0.1), (-0.46, -0.06), (0.46, -0.06), (0.56, 0.1)), s.mat((42, 118, 88)))
    s.poly(P((-0.56, 0.1), (-0.55, 0.13), (0.55, 0.13), (0.56, 0.1)), s.mat(WHITE))
    for a in (-0.42, 0.24):
        s.poly(P((a, 0.13), (a, 0.32), (a + 0.18, 0.32), (a + 0.18, 0.13)), s.mat(WHITE))
        for i in range(3):
            s.rect(*P((a + 0.02 + i * 0.054, 0.21))[0], 0.036 * k, 0.06 * k, (255, 220, 150) if s.night > 0.5 else s.mat((86, 116, 140)))
    s.poly(P((-0.46, 0.32), (-0.46, 0.36), (0.46, 0.36), (0.46, 0.32)), s.mat((236, 188, 72)))
    s.poly(P((-0.08, 0.36), (-0.06, 0.5), (0.06, 0.5), (0.08, 0.36)), s.mat(WHITE))
    s.rect(*P((-0.05, 0.42))[0], 0.1 * k, 0.05 * k, (255, 220, 150) if s.night > 0.5 else s.mat((86, 116, 140)))
    for i in range(6):
        s.person(x + (-0.18 + i * 0.07) * k, y + 0.13 * k, 0.13 * k, ((66, 68, 98), (206, 74, 60), (236, 230, 220))[i % 3])


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 12, 34, seed=51)
    s.depth(0.42)
    for x in (560, 584, 968, 990):                             # harbour cranes
        c = s.mat((198, 96, 72))
        s.line([(x, 0), (x, 58)], 1.2, c)
        s.line([(x + 9, 0), (x + 9, 46)], 1.2, c)
        s.line([(x - 16, 44), (x + 18, 44)], 1.4, c)
        s.line([(x - 16, 44), (x, 58), (x + 18, 44)], 0.5, c)
        s.glow(x, 58, 0.8, (255, 90, 80))
    s.depth(0.28)
    s.flats(0, 420, 24, 48, seed=52)
    s.flats(640, 1000, 14, 32, seed=53)
    s.depth(0.14)
    balcony_houses(s, 0, 268, 4)
    s.floodlight(0.5)
    lighthouse(s, 196, 0)
    s.floodlight(0)
    s.depth(0.1)
    for x, h in ((312, 84), (572, 78)):                        # lattice masts beside the building
        c = s.mat((150, 116, 104))
        s.line([(x - 4, 0), (x - 0.6, h)], 0.6, c)
        s.line([(x + 4, 0), (x + 0.6, h)], 0.6, c)
        for j in range(12):
            a, b = 4 - 3.4 * j / 12, 4 - 3.4 * (j + 1) / 12
            s.line([(x - a, h * j / 12), (x + b, h * (j + 1) / 12)], 0.35, c)
            s.line([(x + a, h * j / 12), (x - b, h * (j + 1) / 12)], 0.35, c)
        s.glow(x, h, 0.9, (255, 90, 80))
    s.trees(0, 300, 7, 11, 0, seed=3, gap=10)
    s.trees(620, 1000, 8, 13, 0, seed=5, gap=9)
    s.floodlight(0.65)
    port_fouad_mosque(s, 806, 1)
    s.floodlight(0)
    s.depth(0.03)
    s.rect(0, -8, 1000, 8.8, s.land((198, 180, 152)))
    s.rect(0, 0.4, 1000, 0.9, s.land((238, 226, 202)))
    s.rect(586, -8, 42, 9.6, s.mat((74, 134, 158)))            # the canal mouth between the two cities
    s.floodlight(0.65)
    canal_house(s, 442, -2)
    s.floodlight(0)
    for x, h in ((20, 22), (62, 26), (108, 20), (246, 25), (270, 21), (292, 26), (644, 22), (668, 26), (700, 21), (728, 25), (884, 24), (912, 20), (948, 26), (980, 22)):
        s.date_palm(x, h, -1)
    for x in list(range(12, 300, 26)) + list(range(640, 1000, 26)):
        s.lamp(x, 8, 0, 0.7)
    s.river(-8, SEA)
    s.depth(0)
    s.rocks(0, 300, -9, 5, 1.6, 3.6)
    s.rocks(634, 1000, -9, 7, 1.6, 3.6)
    s.surf(16)
    container_ship(s, 678, -26, 212)
    ferry(s, 330, -26, 40)
    s.boat(236, -38, 32, (40, 112, 168))
    s.boat(452, -44, 34, (214, 78, 60), flip=True)
    if s.day > 0.2:
        for x, y, k in ((290, 104, 5), (330, 116, 4), (640, 96, 5), (690, 110, 4), (150, 122, 4)):
            s.gull(x, y, k)
    s.dim_bottom(-54, 0.55)
