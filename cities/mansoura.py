"""Mansoura: the old Talkha railway bridge over the Nile, Al-Nasr Mosque and the House of Ibn Luqman."""
import math, random

NAME, LAT, LON, TZ = "Mansoura", 31.0409, 31.3785, "Africa/Cairo"
NAME_AR, METHOD = "المنصورة", "egypt"
ALIASES = ("el mansoura", "al mansurah", "mansourah")

WHITE = (248, 242, 228)
STONE = (226, 198, 154)
IRON = (168, 112, 78)
TOWERS = ((232, 210, 178), (214, 186, 156), (240, 226, 204), (206, 176, 150), (222, 200, 176))


def nasr_mosque(s, x, y):
    """White mosque with two very tall minarets."""
    for side in (-1, 1):
        mx = x + side * 40
        s.block(mx - 6.4, 12.8, 34, y, WHITE)
        s.arch(mx, y + 8, 5, 16)
        s.solid(mx, y + 34, [(4.8, 0), (4.4, 26), (7.6, 30), (7.6, 32.6), (3.8, 33.2), (3.4, 54), (6, 57), (6, 59.4), (2.6, 60), (2.4, 68), (4, 70), (4, 71.6), (2, 72), (2.8, 76), (2, 79), (0, 83)], WHITE)
        for b in (38, 44, 50, 70, 76, 82):                     # bands carved on the shafts
            s.line([(mx - 4, y + b), (mx + 4, y + b)], 0.45, s.mat((214, 190, 150)))
        s.line([(mx, y + 116), (mx, y + 123)], 0.6, s.mat((226, 178, 74)))
        for b in (66, 93, 105):
            s.glow(mx, y + b, 1.4, (130, 255, 160))
    s.block(x - 66, 132, 27, y, WHITE, split=0.86)
    for i in range(12):
        s.arch(x - 60 + i * 10.9, y + 3, 5, 13)
        s.arch(x - 60 + i * 10.9, y + 19, 2.6, 5)
    s.battlement(x - 66, 132, 1.6, y + 27, 1.7, WHITE, split=0.86)
    s.block(x - 17, 34, 37, y, WHITE)
    s.arch(x, y, 15, 29, s.mat((226, 204, 168)))
    s.arch(x, y, 10, 22)
    for dx in (-30, 30):
        s.block(x + dx - 8, 16, 5, y + 28, WHITE)
        s.dome(x + dx, y + 33, 8, 10, WHITE, pointed=True)
    s.block(x - 20, 40, 10, y + 31, WHITE)
    for i in range(8):
        s.arch(x - 16.8 + i * 4.8, y + 33, 2.4, 6)
    s.dome(x, y + 41, 20, 25, WHITE, pointed=True)
    s.ribs(x, y + 41, 19, 24, (212, 192, 158))


def truss_bridge(s, x0, x1, y, spans):
    """Iron railway bridge: camel-back trusses on round stone piers."""
    iron, light = s.mat(IRON), s.mat((206, 182, 156))
    w = (x1 - x0) / spans
    for i in range(spans + 1):
        px = x0 + i * w
        s.solid(px, y - 14, [(5.4, 0), (5, 11), (6.4, 12), (6.4, 14)], (206, 180, 148))
    s.rect(x0 - 8, y, x1 - x0 + 16, 3, iron)
    s.rect(x0 - 8, y + 2.6, x1 - x0 + 16, 0.7, light)
    for i in range(spans):
        a, n = x0 + i * w + 1.4, 8
        step = (w - 2.8) / n
        top = [0] + [19 + 11 * math.sin(math.pi * k / n) for k in range(1, n)] + [0]
        s.line([(a + k * step, y + 3 + top[k]) for k in range(n + 1)], 1.8, iron)
        for k in range(1, n):
            px = a + k * step
            s.line([(px, y + 3), (px, y + 3 + top[k])], 0.9, iron)
            to = k + 1 if k < n / 2 else k - 1
            s.line([(px, y + 3 + top[k]), (a + to * step, y + 3)], 0.6, iron)
        s.line([(a + k * step, y + 3.7 + top[k]) for k in range(1, n)], 0.4, light)
        s.glow(a + w / 2, y + 34, 0.8)


def train(s, x, y):
    for i in range(4):
        a = x + i * 25
        s.rect(a, y, 24, 7, s.mat((54, 104, 148) if i else (190, 66, 56)))
        s.rect(a, y + 6.4, 24, 1.2, s.mat((226, 224, 216)))
        for j in range(6):
            s.rect(a + 2 + j * 3.7, y + 3, 2.4, 2.4, (255, 216, 140) if s.night > 0.5 else s.mat((206, 224, 232)))


def water_tower(s, x):
    """The round water tower above the riverside gardens."""
    for a in (-7.5, -2.6, 2.6, 7.5):
        s.line([(x + a * 1.1, 0), (x + a, 46)], 1.7, s.mat((206, 180, 150)))
    for b in (14, 30):
        s.rect(x - 8.4, b, 16.8, 1.3, s.mat((206, 180, 150)))
    s.solid(x, 45, [(8, 0), (13, 5), (13, 21), (11, 22), (4, 27), (0, 28)], (232, 212, 182))
    for i in range(7):
        s.rect(x - 11.6 + i * 3.6, 52, 1.3, 11, s.mat((190, 162, 134)))
    s.glow(x, 74, 0.9, (255, 90, 80))


def luqman_house(s, x, y):
    """The Ayyubid house where Louis IX was held in 1250."""
    s.block(x, 66, 27, y, STONE, split=0.88)
    rnd = random.Random(3)
    for j in range(1, 8):
        for _ in range(9):
            s.rect(x + rnd.uniform(0, 60), y + j * 3.2, rnd.uniform(3, 6), 0.4, s.mat((184, 150, 112)))
    s.battlement(x, 66, 1.4, y + 27, 2.0, STONE, split=0.88)
    s.arch(x + 14, y, 14, 20, s.mat((250, 230, 190)))
    s.arch(x + 14, y, 9.6, 15.6, s.mat((96, 62, 50)))
    for i in range(4):
        s.line([(x + 11 + i * 2, y), (x + 11 + i * 2, y + 11)], 0.3, s.mat((150, 106, 78)))
    wood = s.mat((132, 84, 58))
    s.rect(x + 28, y + 13, 20, 11, wood)                       # latticed wooden window
    s.poly([(x + 28, y + 13), (x + 31, y + 9.6), (x + 45, y + 9.6), (x + 48, y + 13)], wood)
    for i in range(7):
        s.line([(x + 29 + i * 3, y + 14), (x + 29 + i * 3, y + 23)], 0.4, (255, 200, 120) if s.night > 0.5 else s.mat((190, 138, 96)))
    for j in range(3):
        s.line([(x + 28, y + 15.6 + j * 3), (x + 48, y + 15.6 + j * 3)], 0.4, s.mat((190, 138, 96)))
    s.arch(x + 57, y + 12, 4.4, 9)
    s.arch(x + 38, y, 7, 8)


def riverside(s, x0, x1, seed, lo, hi):
    """Tall apartment blocks along the Corniche, balconies towards the river."""
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w, h = min(rnd.uniform(18, 28), x1 - x), rnd.uniform(lo, hi)
        if w < 10: break
        c = rnd.choice(TOWERS)
        s.block(x, w, h, 0, c, windows=True, split=0.74)
        for j in range(1, int(h / 5.4)):
            for a in (0.06, 0.6):
                s.rect(x + w * a, j * 5.4, w * 0.32, 1.4, s.mat((250, 240, 220)))
        s.rect(x - 0.6, h, w + 1.2, 1.4, s.mat((250, 240, 220)))
        s.rect(x + w * 0.3, h + 1.4, w * 0.3, 4, s.mat((196, 168, 142)))
        x += w + rnd.choice((0, 1, 3))


def rowing_boat(s, x, y, k, color):
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    s.poly(P((-0.5, 0.12), (-0.36, -0.05), (0.36, -0.05), (0.52, 0.13), (0.34, 0.06), (-0.34, 0.06)), s.mat(color))
    s.line(P((-0.5, 0.12), (-0.34, 0.06), (0.34, 0.06), (0.52, 0.13)), 0.5, s.mat((250, 244, 230)))
    s.line(P((0.0, 0.2), (0.3, -0.08)), 0.5, s.mat((170, 126, 88)))
    s.person(x - 0.06 * k, y + 0.05 * k, 0.36 * k, (240, 236, 224))
    s.person(x + 0.2 * k, y + 0.05 * k, 0.3 * k, (52, 92, 150))


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 16, 38, seed=61)
    s.depth(0.42)
    s.flats(0, 1000, 12, 30, seed=62)
    s.trees(0, 330, 8, 14, 0, seed=8, gap=6)
    s.depth(0.2)
    riverside(s, 380, 514, 12, 44, 82)
    riverside(s, 716, 1000, 14, 42, 86)
    s.depth(0.1)
    water_tower(s, 532)
    s.trees(340, 1000, 9, 15, 0, seed=4, gap=9)
    s.depth(0.05)
    s.floodlight(0.7)
    nasr_mosque(s, 616, 1)
    luqman_house(s, 790, 0)
    s.floodlight(0)
    s.depth(0.02)
    s.rect(0, -8, 1000, 8.6, s.land((188, 170, 134)))
    s.poly([(0, -8), (0, 0)] + [(x, 1 + math.sin(x / 19)) for x in range(0, 331, 10)] + [(336, -8)], s.land((112, 142, 76)))
    s.rect(336, -8, 664, 8.6, s.land((206, 184, 152)))
    s.rect(336, 0.2, 664, 0.9, s.land((244, 230, 204)))
    for i in range(66):                                        # Corniche railing
        s.line([(340 + i * 10, 1), (340 + i * 10, 3.6)], 0.35, s.mat((250, 240, 220)))
    s.line([(336, 3.6), (1000, 3.6)], 0.4, s.mat((250, 240, 220)))
    rnd = random.Random(6)
    for x in (12, 40, 66, 172, 198, 230, 300, 322, 356, 384, 424, 466, 506, 700, 724, 770, 872, 896, 922, 948, 980):
        s.date_palm(x, rnd.uniform(16, 26), -1, rnd.uniform(-0.05, 0.05))
    for x in range(348, 1000, 27):
        s.lamp(x, 9, 0, 0.7)
    s.river(-8, (70, 116, 128))
    s.depth(0)
    s.floodlight(0.35)
    train(s, 196, 11)
    truss_bridge(s, -36, 372, 8, 4)
    s.floodlight(0)
    rowing_boat(s, 452, -28, 34, (206, 58, 52))
    s.felucca(560, -20, 27)
    s.felucca(700, -36, 42, flip=True)
    rowing_boat(s, 250, -38, 38, (52, 122, 168))
    s.dim_bottom(-48, 0.58)
