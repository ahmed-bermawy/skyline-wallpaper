"""Paris: the Eiffel Tower, Notre-Dame, the Arc de Triomphe and Sacre-Coeur along the Seine."""
import math, random

NAME, LAT, LON, TZ = "Paris", 48.8566, 2.3522, "Europe/Paris"
NAME_AR, METHOD = "باريس", "france"

IRON = (150, 112, 86)
STONE = (238, 222, 192)
ZINC = (126, 140, 160)
WHITE = (250, 248, 240)
GOLD = (230, 182, 78)


def eiffel(s, x, y):
    """Lattice legs curving up through three platforms."""
    half = lambda h: 1.4 + 43 * (1 - h / 150) ** 3.1 + 3.2 * (1 - h / 150)                  # outer edge
    left, right = s.faces(IRON)
    pale, dark = s.mat((198, 154, 118)), s.mat((112, 82, 70))
    legs = lambda h: 15.5 * (1 - h / 190) if h < 62 else half(h)
    hs = [i * 2 for i in range(0, 32)]
    for side, fill in ((-1, left), (1, right)):
        s.poly([(x + side * half(h), y + h) for h in hs] + [(x + side * max(0, half(h) - legs(h)), y + h) for h in reversed(hs)], fill)
        for a, b in zip(hs[::2], hs[2::2]):                    # crossed bracing in the legs
            o0, o1 = half(a), half(b)
            i0, i1 = max(0, o0 - legs(a)), max(0, o1 - legs(b))
            s.line([(x + side * o0, y + a), (x + side * i1, y + b)], 0.4, pale)
            s.line([(x + side * i0, y + a), (x + side * o1, y + b)], 0.4, pale)
            s.line([(x + side * o1, y + b), (x + side * i1, y + b)], 0.3, dark)
    up = [62 + i * 4 for i in range(22)]                       # one spire above the second floor
    s.poly([(x - half(h), y + h) for h in up] + [(x, y + 146), (x, y + 62)], left)
    s.poly([(x + half(h), y + h) for h in up] + [(x, y + 146), (x, y + 62)], right)
    for a, b in zip(up, up[1:]):
        s.line([(x - half(a), y + a), (x + half(b), y + b)], 0.35, pale)
        s.line([(x + half(a), y + a), (x - half(b), y + b)], 0.35, pale)
    r = half(0) - 15.5                                         # the great arch between the legs
    s.line(s.curve(x, y + 4, r + 1, 23, 0, 180, 30), 2.4, s.mat(IRON))
    s.line(s.curve(x, y + 4, r - 0.6, 20.6, 0, 180, 30), 0.5, pale)
    for h, w, t in ((30, half(30) + 3, 4.6), (61, half(61) + 2.4, 3.6), (138, 4, 3)):
        s.rect(x - w, y + h, 2 * w, t, s.mat(IRON))
        s.rect(x - w - 0.6, y + h + t, 2 * w + 1.2, 0.8, pale)
        for i in range(int(w * 2 / 3)):
            s.rect(x - w + 0.8 + i * 3, y + h + 1, 1.5, t - 1.8, (255, 220, 150) if s.night > 0.5 else dark)
    s.solid(x, y + 141, [(3, 0), (2, 5), (0.6, 7), (0.4, 18)], IRON)
    if s.night:                                                # golden light and the hourly sparkle
        rnd = random.Random(3)
        for _ in range(150):
            h = rnd.uniform(0, 140)
            o = half(h)
            i = max(0, o - legs(h))
            s.glow(x + rnd.choice((-1, 1)) * rnd.uniform(i, o), y + h, 0.42, (255, 224, 150))
        s.poly([(x, y + 152), (1000, y + 192), (1000, y + 214)], (200, 220, 255, int(34 * s.night)))
    for side in (-1, 1):
        s.block(x + side * (half(0) - 8) - 10, 20, 4, y - 2, STONE)


def notre_dame(s, x, y):
    s.block(x + 30, 104, 24, y, STONE, split=0.9)              # the nave with its flying buttresses
    for i in range(10):
        cx = x + 38 + i * 10
        s.arch(cx, y + 2, 4.6, 12)
        s.line([(cx + 5, y), (cx + 5, y + 22), (cx + 5, y + 28)], 1.2, s.mat((250, 238, 212)))
        s.line(s.curve(cx + 5, y + 20, 5, 9, 0, 90, 8), 0.7, s.mat((206, 188, 158)))
    s.block(x + 32, 98, 8, y + 24, STONE, split=0.9)
    for i in range(12):
        s.arch(x + 37 + i * 8, y + 25, 2.6, 6)
    s.poly([(x + 28, y + 32), (x + 34, y + 47), (x + 124, y + 47), (x + 132, y + 32)], s.mat(ZINC))
    s.solid(x + 82, y + 46, [(4.4, 0), (3.6, 9), (2, 12), (0, 48)], ZINC)                  # the rebuilt spire
    s.block(x - 26, 58, 46, y, STONE, split=0.85)              # west front
    for dx in (-16, 3, 22):
        s.arch(x + dx, y, 11, 15)
        s.line(s.curve(x + dx, y + 8, 6.6, 8, 0, 180, 12), 0.8, s.mat((250, 238, 212)))
    s.rect(x - 26, y + 18, 58, 3, s.mat((206, 188, 158)))      # gallery of kings
    for i in range(18):
        s.rect(x - 24.6 + i * 3.1, y + 18.3, 1.2, 2.4, s.mat((250, 238, 212)))
    s.poly(s.curve(x + 3, y + 32, 7.6, 7.6, 0, 360, 28), s.mat((206, 188, 158)))           # rose window
    s.poly(s.curve(x + 3, y + 32, 6.4, 6.4, 0, 360, 28), (255, 206, 120) if s.night > 0.5 else s.mat((92, 88, 128)))
    for i in range(12):
        a = math.radians(i * 30)
        s.line([(x + 3, y + 32), (x + 3 + 6.4 * math.cos(a), y + 32 + 6.4 * math.sin(a))], 0.4, s.mat((222, 206, 176)))
    for dx in (-17, 23):
        for k in (-3.4, 3.4):
            s.arch(x + dx + k, y + 25, 4.4, 13)
    s.rect(x - 27, y + 45, 60, 1.6, s.mat((250, 238, 212)))
    for i in range(13):
        s.arch(x - 23 + i * 4.4, y + 40, 1.9, 5)
    for a in (-26, 12):                                        # the two square towers
        s.block(x + a, 20, 28, y + 46, STONE)
        for k in (5.4, 14.6):
            s.arch(x + a + k, y + 49, 5, 20)
        s.battlement(x + a - 0.6, 21.2, 1.4, y + 74, 1.1, STONE, split=0.6)


def arc_de_triomphe(s, x, y):
    s.block(x - 36, 72, 58, y, STONE, split=0.82)
    s.poly([(x - 12.6, y), (x - 12.6, y + 27)] + s.curve(x, y + 27, 12.6, 12.6, 180, 0, 20) + [(x + 12.6, y)], s.sky)
    s.poly([(x + 5, y), (x + 5, y + 27)] + s.curve(x, y + 27, 12.6, 12.6, 62, 0, 10) + [(x + 12.6, y)], s.mat((186, 166, 140)))
    s.line([(x - 13.6, y), (x - 13.6, y + 27)] + s.curve(x, y + 27, 13.6, 13.6, 180, 0, 20) + [(x + 13.6, y)], 1, s.mat((252, 242, 218)))
    for side in (-1, 1):                                       # sculpted groups and reliefs
        cx = x + side * 24.6
        s.rect(cx - 8, y + 5, 16, 1.4, s.mat((252, 242, 218)))
        s.poly([(cx - 6, y + 6), (cx - 7, y + 15), (cx - 3, y + 21), (cx, y + 26), (cx + 3, y + 21), (cx + 7, y + 14), (cx + 6, y + 6)], s.mat((206, 186, 156)))
        s.line([(cx - 3, y + 8), (cx - 1, y + 17), (cx + 3, y + 22)], 0.8, s.mat((250, 238, 212)))
        s.rect(cx - 7, y + 30, 14, 7, s.mat((206, 186, 156)))
    s.rect(x - 38, y + 43, 76, 1.8, s.mat((252, 242, 218)))
    for i in range(24):                                        # frieze
        s.rect(x - 35 + i * 3, y + 45.6, 1.4, 3, s.mat((206, 186, 156)))
    s.rect(x - 39, y + 49.6, 78, 1.8, s.mat((252, 242, 218)))
    s.rect(x - 37, y + 57, 74, 2, s.mat((252, 242, 218)))


def sacre_coeur(s, x, y):
    s.block(x - 30, 60, 17, y, WHITE)
    for dx in (-10, 0, 10):
        s.arch(x + dx, y, 6, 11)
    s.block(x - 40, 8, 20, y, WHITE)
    for dx, r, b in ((-23, 7.4, 17), (23, 7.4, 17)):
        s.block(x + dx - r * 0.86, r * 1.72, 6, y + b, WHITE)
        s.solid(x + dx, y + b + 6, [(r, 0), (r * 0.96, 5), (r * 0.7, 11), (r * 0.3, 15), (0, 18)], WHITE)
    s.block(x - 12, 24, 13, y + 17, WHITE)
    for i in range(6):
        s.arch(x - 9.6 + i * 3.9, y + 19, 2, 9)
    s.solid(x, y + 30, [(13, 0), (13.2, 6), (11.4, 14), (7.4, 21), (3, 25.6), (2.4, 31), (0, 36)], WHITE)
    s.block(x + 32, 11, 44, y, WHITE)                          # campanile
    s.arch(x + 37.5, y + 28, 5, 12)
    s.dome(x + 37.5, y + 44, 6, 8, WHITE)


def haussmann(s, x0, x1, seed, lo=22, hi=30, y=0):
    """Cream stone fronts, iron balconies and mansard roofs of blue-grey zinc."""
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w, h = min(rnd.uniform(22, 36), x1 - x), rnd.uniform(lo, hi)
        if w < 8: break
        c = rnd.choice((STONE, (230, 212, 180), (244, 232, 206)))
        s.block(x, w, h, y, c, split=rnd.choice((0.8, 0.88)))
        n = int(w / 4.4)
        for j in range(int(h / 6)):
            for i in range(n):
                lit = s.night > 0 and rnd.random() < 0.5
                s.rect(x + 1.4 + i * (w - 1) / n, y + 1.6 + j * 6, 1.8, 3.8, (255, 208, 132, int(225 * s.night * (1 - s.haze))) if lit else s.mat((118, 122, 138)))
            if j: s.rect(x, y + 1 + j * 6, w, 0.6, s.mat((92, 88, 100)))
        s.poly([(x - 0.6, y + h), (x + 2, y + h + 7), (x + w - 2, y + h + 7), (x + w + 0.6, y + h)], s.mat(ZINC))
        for i in range(max(1, n // 2)):                        # dormers
            cx = x + 4 + i * (w - 6) / max(1, n // 2)
            s.rect(cx - 1.2, y + h + 1.4, 2.6, 3.8, s.mat(WHITE))
            s.rect(cx - 0.6, y + h + 1.8, 1.4, 2.6, (255, 208, 132) if s.night > 0.6 and rnd.random() < 0.6 else s.mat((98, 104, 122)))
        for i in range(3):                                     # chimney pots
            s.rect(x + w * (0.2 + 0.3 * i), y + h + 7, 1.8, 2.6, s.mat((196, 122, 94)))
        x += w


def pont(s, x0, x1, y):
    """Pont Alexandre III: one low steel arch and gilded statues on tall pillars."""
    s.poly([(x0, y + 10)] + [(x0 + (x1 - x0) * i / 30, y - 2 + 9.5 * math.sin(math.pi * i / 30)) for i in range(31)] + [(x1, y + 10)], s.mat((150, 160, 160)))
    for i in range(1, 30):
        px = x0 + (x1 - x0) * i / 30
        s.line([(px, y - 2 + 9.5 * math.sin(math.pi * i / 30)), (px, y + 10)], 0.4, s.mat((206, 206, 190)))
    s.rect(x0 - 8, y + 10, x1 - x0 + 16, 1.6, s.mat(STONE))
    for i in range(int((x1 - x0 + 16) / 3)):
        s.rect(x0 - 8 + i * 3, y + 11.6, 1.1, 2.4, s.mat(STONE))
    s.rect(x0 - 8, y + 14, x1 - x0 + 16, 0.9, s.mat(WHITE))
    for i in range(1, 9):
        px = x0 + (x1 - x0) * i / 9
        s.rect(px - 0.3, y + 14, 0.6, 7, s.mat((92, 100, 98)))
        for d in (-1.8, 0, 1.8):
            s.glow(px + d, y + 21 + (1.4 if d == 0 else 0), 0.7)
            if not s.night: s.poly(s.curve(px + d, y + 21 + (1.4 if d == 0 else 0), 0.7, 0.7, 0, 360, 8), s.mat(WHITE))
    for px in (x0 - 4, x1 + 4):
        s.block(px - 5, 10, 38, y - 4, STONE)
        s.rect(px - 6.4, y + 33, 12.8, 2, s.mat(WHITE))
        s.poly([(px - 5, y + 35), (px - 3, y + 42), (px + 1, y + 43), (px + 3, y + 48), (px + 5, y + 43), (px + 3, y + 40), (px + 4, y + 35)], s.mat(GOLD))
        s.poly([(px - 1, y + 42), (px - 6, y + 49), (px + 1, y + 46)], s.mat((248, 212, 120)))


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 10, 24, seed=21, colors=(STONE, (230, 212, 180), (214, 200, 180)))
    hill = lambda x: 48 * max(0.0, 1 - abs((x - 640) / 150) ** 2.2)
    s.depth(0.46)
    s.poly([(490, 0)] + [(x, hill(x)) for x in range(490, 791, 10)] + [(790, 0)], s.mat((128, 146, 104)))
    for k, seed in ((0.75, 22), (0.4, 23), (0.1, 24)):
        for x in range(500, 780, 40):
            haussmann(s, x, x + 40, seed + x, 10, 15, hill(x + 20) * k)
    s.trees(585, 700, 7, 11, 38, seed=3, gap=8)
    s.floodlight(0.6)
    s.depth(0.3)
    sacre_coeur(s, 640, 46)
    s.floodlight(0)
    s.depth(0.2)
    haussmann(s, 0, 170, 31, 24, 34)
    haussmann(s, 420, 1000, 33, 20, 28)
    s.depth(0.08)
    s.trees(0, 1000, 11, 18, 0, seed=5, gap=9)
    s.floodlight(0.75)
    eiffel(s, 296, 2)
    arc_de_triomphe(s, 520, 2)
    s.depth(0.04)
    notre_dame(s, 796, 2)
    s.floodlight(0)
    s.trees(0, 236, 10, 15, -1, seed=8, gap=11)
    s.trees(372, 470, 9, 13, -1, seed=9, gap=11)
    s.trees(576, 756, 9, 14, -1, seed=10, gap=11)
    s.depth(0.02)
    s.rect(0, -8, 1000, 9, s.mat((214, 200, 172)))
    s.rect(0, 0.6, 1000, 1, s.mat((246, 238, 218)))
    s.rect(0, -8, 1000, 2, s.mat((186, 172, 148)))
    for x in range(10, 1000, 29):
        s.lamp(x, 8, 0.6, 0.6)
    s.floodlight(0.6)
    pont(s, 588, 744, -10)
    s.floodlight(0)
    s.river(-8, (84, 122, 120))
    s.depth(0)
    s.floodlight(0.6)
    pont(s, 588, 744, -10)
    s.floodlight(0)
    for x, y, k in ((440, -28, 76), (180, -20, 50)):           # bateaux-mouches
        s.poly([(x - k * 0.5, y + 2.4), (x - k * 0.46, y - 2.6), (x + k * 0.46, y - 2.6), (x + k * 0.54, y + 3)], s.mat((62, 84, 110)))
        s.poly([(x - k * 0.44, y + 2.4), (x - k * 0.42, y + 7.4), (x + k * 0.36, y + 7.4), (x + k * 0.42, y + 2.6)], s.mat((190, 214, 226)))
        for i in range(12):
            s.rect(x - k * 0.4 + i * k * 0.066, y + 3.2, k * 0.05, 3.2, (255, 214, 140) if s.night > 0.5 else s.mat((120, 162, 190)))
        s.rect(x - k * 0.43, y + 7.4, k * 0.8, 0.9, s.mat(WHITE))
    s.dim_bottom(-48, 0.6)
