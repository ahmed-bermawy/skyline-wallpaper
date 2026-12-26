"""Moscow: St Basil's Cathedral, the Spasskaya Tower and the Kremlin above the Moskva river."""
import math

NAME, LAT, LON, TZ = "Moscow", 55.7558, 37.6173, "Europe/Moscow"
NAME_AR, METHOD = "موسكو", "russia"
ALIASES = ("moskva", "moskau")

WALL = (176, 72, 58)
BRICK = (186, 84, 66)
WHITE = (244, 240, 230)
YELLOW = (240, 212, 142)
GREEN = (74, 136, 108)
GOLD = (236, 184, 72)
STONE = (214, 198, 172)
FLATS = ((234, 214, 178), (214, 188, 156), (226, 204, 170), (208, 176, 148), (240, 228, 204))

ONION = ((0.62, 0), (0.86, 0.1), (0.99, 0.23), (1.0, 0.34), (0.9, 0.47), (0.68, 0.6), (0.42, 0.72), (0.2, 0.84), (0.08, 0.94), (0, 1.0))


def cross(s, x, y, h):
    c = s.mat(GOLD)
    s.line([(x, y), (x, y + h)], 0.5, c)
    s.line([(x - h * 0.22, y + h * 0.68), (x + h * 0.22, y + h * 0.68)], 0.5, c)


def onion(s, x, y, r, h, a, b=None, twist=0.0, n=14):
    """Onion dome; with two colours it is striped, and the stripes wind around it by `twist`."""
    if b is None:
        s.solid(x, y, [(r * w, h * t) for w, t in ONION], a)
    else:
        sun = -1 if s.sun_left else 1
        for i in range(-n, 2 * n):
            edges = []
            for j in (i, i + 1):
                edge = []
                for w, t in ONION:
                    ang = min(90, max(-90, -90 + 180 * j / n + twist * 180 * (t - 0.4)))
                    edge.append((x + r * w * math.sin(math.radians(ang)), y + h * t))
                edges.append(edge)
            mid = min(90, max(-90, -90 + 180 * (i + 0.5) / n))
            if edges[0] == edges[1]: continue
            f = 0.86 + 0.14 * sun * math.sin(math.radians(mid))
            s.poly(edges[0] + edges[1][::-1], s.mat(tuple(int(c * f) for c in (a if i % 2 == 0 else b))))
        s.drift(x, y, [(r * w, h * t) for w, t in ONION])
    cross(s, x, y + h, h * 0.42)


def chapel(s, x, y, w, h, r, dome_h, a, b, twist=0.0, n=14):
    """One of the towers of St Basil's: brick drum, white arches, gables and its own dome."""
    s.solid(x, y, [(w, 0), (w, h * 0.7)], BRICK)
    for k in (-0.55, 0.05, 0.6):
        s.arch(x + k * w, y + h * 0.16, w * 0.36, h * 0.4)
    for t in (0.1, 0.64): s.rect(x - w * 1.04, y + h * t, w * 2.08, 1, s.mat(WHITE))
    for k in (-0.68, 0, 0.68):                                 # kokoshnik gables
        s.poly(s.curve(x + k * w, y + h * 0.69, w * 0.36, h * 0.12, 0, 180, 10), s.mat(WHITE))
        s.poly(s.curve(x + k * w, y + h * 0.69, w * 0.22, h * 0.07, 0, 180, 10), s.mat((72, 128, 102)))
    s.solid(x, y + h * 0.78, [(w * 0.62, 0), (w * 0.62, h * 0.22)], BRICK)
    for k in (-0.3, 0.1, 0.42): s.arch(x + k * w, y + h * 0.82, w * 0.16, h * 0.14)
    s.rect(x - w * 0.68, y + h * 0.985, w * 1.36, 1, s.mat(WHITE))
    onion(s, x, y + h, r, dome_h, a, b, twist, n)


def st_basil(s, x, y):
    red, green, blue, cream, yellow = (198, 62, 56), (54, 134, 92), (52, 110, 178), (246, 240, 224), (238, 190, 78)
    s.block(x - 66, 132, 14, y, (214, 196, 172), split=0.85)
    chapel(s, x - 30, y + 10, 10, 58, 11.6, 25, green, yellow, 0.5)                        # the towers behind
    chapel(s, x + 31, y + 10, 10, 60, 11.6, 25, (70, 150, 160), cream, -0.5)
    s.solid(x, y + 10, [(14, 0), (14, 50)], BRICK)             # the central tent
    for k in (-0.56, 0.06, 0.62): s.arch(x + k * 14, y + 42, 4, 13)
    s.rect(x - 15, y + 59, 30, 1.4, s.mat(WHITE))
    for j, w in ((0, 13.4), (1, 11.6)):
        for i in range(5):
            cx = x + (i - 2) * w * 0.44
            s.poly(s.curve(cx, y + 60 + j * 4, w * 0.24, 5, 0, 180, 10), s.mat(WHITE))
            s.poly(s.curve(cx, y + 60 + j * 4, w * 0.14, 3, 0, 180, 10), s.mat(red))
    s.solid(x, y + 68, [(11, 0), (3.4, 42)], BRICK)
    for j in range(8):
        w = 11 - 7.6 * (j * 5 + 3) / 42
        s.line([(x - w, y + 71 + j * 5), (x, y + 69.6 + j * 5), (x + w, y + 71 + j * 5)], 0.7, s.mat((236, 198, 120) if j % 2 else (96, 156, 116)))
    s.solid(x, y + 110, [(4, 0), (3, 1), (3, 6)], WHITE)
    onion(s, x, y + 116, 5.6, 12, GOLD)
    chapel(s, x - 49, y + 6, 11, 46, 13.2, 28, red, green, 0.0, 12)                        # the towers in front
    chapel(s, x + 50, y + 6, 11, 46, 13.2, 28, green, red, 0.6, 12)
    chapel(s, x - 17, y + 4, 9.6, 38, 11, 23, blue, cream, 0.35, 12)
    chapel(s, x + 18, y + 4, 9.6, 38, 11, 23, yellow, green, -0.45, 12)
    s.block(x - 68, 136, 13, y, BRICK, split=0.9)              # the gallery around them
    for i in range(14): s.arch(x - 61.6 + i * 9.4, y + 1.6, 5.4, 8.6)
    s.rect(x - 69, y + 12.4, 138, 1.6, s.mat(WHITE))
    s.snowcap(x - 69, 138, y + 14)
    for a in (-60, 60):                                        # tented porches
        s.block(x + a - 7, 14, 17, y, WHITE)
        s.arch(x + a, y, 7, 13)
        s.solid(x + a, y + 17, [(8.6, 0), (0, 15)], GREEN)


def star(s, x, y, r):
    pts = [(x + r * (1 if i % 2 == 0 else 0.42) * math.sin(math.pi * i / 5), y + r * (1 if i % 2 == 0 else 0.42) * math.cos(math.pi * i / 5)) for i in range(10)]
    s.poly(pts, (255, 70, 62) if s.night > 0.4 else s.mat((214, 48, 46)))
    s.glow(x, y, r * 0.8, (255, 80, 70), 0.6)


def spasskaya(s, x, y):
    s.block(x - 16, 32, 62, y, BRICK, split=0.72)
    s.arch(x, y, 12, 22)
    s.line(s.curve(x, y + 13, 7.6, 11, 0, 180, 14), 1, s.mat(WHITE))
    s.block(x - 5, 10, 13, y + 32, WHITE)
    s.arch(x, y + 34, 5, 9)
    s.battlement(x - 17, 34, 3, y + 62, 1.9, WHITE, split=0.72)
    for a in (-15, 15): s.solid(x + a, y + 62, [(1.8, 0), (1.8, 6), (0, 14)], WHITE)
    s.block(x - 12.4, 24.8, 25, y + 62, BRICK, split=0.72)     # the clock storey
    s.poly(s.curve(x, y + 75, 9.6, 9.6, 0, 360, 30), s.mat(GOLD))
    s.poly(s.curve(x, y + 75, 8.2, 8.2, 0, 360, 30), (46, 44, 54))
    for a in range(0, 360, 30):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line([(x + 6 * ca, y + 75 + 6 * sa), (x + 7.4 * ca, y + 75 + 7.4 * sa)], 0.7, s.mat(GOLD))
    s.line([(x, y + 75), (x, y + 81)], 0.8, s.mat(GOLD))
    s.line([(x, y + 75), (x + 3.8, y + 72.6)], 0.8, s.mat(GOLD))
    s.glow(x, y + 75, 5, (255, 220, 130), 0.4)
    s.rect(x - 13.4, y + 86.4, 26.8, 1.6, s.mat(WHITE))
    s.snowcap(x - 13.4, 26.8, y + 88)
    s.block(x - 8.6, 17.2, 13, y + 88, BRICK)
    for a in (-4.6, 0, 4.6): s.arch(x + a, y + 90, 3, 9)
    s.rect(x - 9.6, y + 101, 19.2, 1.4, s.mat(WHITE))
    s.solid(x, y + 102, [(8.6, 0), (3, 24), (2.6, 30), (0, 38)], GREEN)
    for a in (-0.5, 0.1, 0.6): s.line([(x + a * 8.6, y + 102), (x + a * 2.8, y + 127)], 0.35, s.mat(GOLD))
    star(s, x, y + 144, 4.8)


def wall_tower(s, x, y, w, h, top):
    """A smaller tower of the Kremlin wall with a stepped green tent."""
    s.block(x - w, 2 * w, h, y, WALL, split=0.7)
    for b in (0.3, 0.62): s.arch(x, y + h * b, w * 0.42, h * 0.14)
    s.battlement(x - w - 1, 2 * w + 2, 2.4, y + h, 1.8, WALL, split=0.7)
    s.solid(x, y + h + 3, [(w * 0.92, 0), (w * 0.5, top * 0.4)], GREEN)
    s.block(x - w * 0.44, w * 0.88, top * 0.17, y + h + 3 + top * 0.38, WALL)
    s.solid(x, y + h + 3 + top * 0.55, [(w * 0.56, 0), (0, top * 0.45)], GREEN)
    s.line([(x, y + h + 3 + top), (x, y + h + 8 + top)], 0.4, s.mat(GOLD))


def kremlin_wall(s, x0, x1, y):
    s.block(x0, x1 - x0, 15, y, WALL, split=1.0)
    s.rect(x0, y + 14, x1 - x0, 0.9, s.mat((214, 124, 100)))
    c, x = s.mat(WALL), x0 + 1
    while x < x1 - 3:                                          # swallowtail merlons
        s.poly([(x, y + 15), (x, y + 20), (x + 1.3, y + 18.2), (x + 2.6, y + 20), (x + 2.6, y + 15)], c)
        for a in (0, 1.3): s.snowcap(x + a, 1.3, y + 20 - a * 1.38, y + 18.2 + a * 1.38)
        x += 4.2


def palace(s, x, y):
    """The Grand Kremlin Palace."""
    s.block(x, 142, 32, y, YELLOW, split=0.94)
    s.rect(x - 1, y + 31, 144, 1.8, s.mat(WHITE))
    s.rect(x, y + 14, 142, 1, s.mat(WHITE))
    for i in range(20):
        s.arch(x + 6 + i * 6.8, y + 3, 3.4, 9)
        s.arch(x + 6 + i * 6.8, y + 17, 3.4, 11)
    s.snowcap(x - 1, 144, y + 32.8)
    s.block(x + 50, 42, 40, y, YELLOW)
    for i in range(5): s.arch(x + 56 + i * 7.5, y + 17, 4, 17)
    s.rect(x + 49, y + 39, 44, 1.8, s.mat(WHITE))
    s.roof([(x + 51, y + 41), (x + 57, y + 53), (x + 85, y + 53), (x + 91, y + 41)], GREEN)
    s.line([(x + 71, y + 53), (x + 71, y + 66)], 0.5)
    s.flag(x + 71, y + 66, 6, ((246, 246, 246), (52, 92, 178), (206, 54, 54)), 9)


def ivan_bell_tower(s, x, y):
    for a, h in ((-30, 34), (-50, 26)):                        # the cathedrals of the Kremlin
        s.block(x + a - 11, 22, h, y, WHITE)
        for d in (-5.4, 0, 5.4): s.arch(x + a + d, y + h * 0.3, 2.4, h * 0.4)
        for d in (-6.6, 6.6): onion(s, x + a + d, y + h, 3.4, 10, GOLD)
        s.solid(x + a, y + h, [(3.4, 0), (3.4, 6)], WHITE)
        onion(s, x + a, y + h + 6, 5.4, 14, GOLD)
    s.block(x - 18, 20, 40, y, WHITE)
    for d in (-12.6, -5.4): s.arch(x + d, y + 20, 4.6, 14)
    onion(s, x - 9, y + 40, 6, 14, GOLD)
    for b, w, h in ((0, 9.4, 46), (46, 7.6, 24), (70, 5.8, 14)):
        s.solid(x + 9, y + b, [(w, 0), (w * 0.94, h)], WHITE)
        for k in (-0.46, 0.08, 0.56): s.arch(x + 9 + k * w, y + b + h * 0.55, w * 0.32, h * 0.34)
        s.rect(x + 9 - w * 1.08, y + b + h - 0.6, w * 2.16, 1.5, s.mat(GOLD if b else WHITE))
    onion(s, x + 9, y + 84, 7.2, 18, GOLD)


def saviour(s, x, y):
    """The Cathedral of Christ the Saviour."""
    s.block(x - 36, 72, 42, y, WHITE, split=0.82)
    for a in (-24, 0, 24):
        s.arch(x + a, y, 7, 15)
        s.arch(x + a, y + 20, 5, 14)
        s.poly(s.curve(x + a, y + 41, 11.6, 10, 0, 180, 16), s.mat(WHITE))
        s.line(s.curve(x + a, y + 41, 11, 9.4, 0, 180, 16), 0.7, s.mat((206, 196, 176)))
    for a in (-26, 26):
        s.solid(x + a, y + 46, [(5.4, 0), (5.4, 11)], WHITE)
        for d in (-2.4, 1.6): s.arch(x + a + d, y + 48, 1.8, 7)
        onion(s, x + a, y + 57, 7, 14, GOLD)
    s.solid(x, y + 46, [(14, 0), (14, 18)], WHITE)
    for d in (-9.6, -4.6, 0.6, 5.8, 10.4): s.arch(x + d, y + 49, 2.8, 12)
    s.rect(x - 15, y + 63.4, 30, 1.4, s.mat(GOLD))
    onion(s, x, y + 64.6, 16.4, 32, GOLD)
    for k in (-0.6, -0.25, 0.15, 0.5): s.line([(x + 16.4 * w * k, y + 64.6 + 32 * t) for w, t in ONION], 0.35, s.mat((186, 134, 48)))


def moscow_city(s, x):
    s.glass(x, 18, 118, 0, (104, 150, 190), slant=10)          # Federation
    s.glass(x + 20, 15, 88, 0, (116, 160, 196), slant=-8)
    s.glass(x + 40, 17, 104, 0, (206, 140, 84), slant=6)       # Mercury, copper glass
    for i in range(12):                                        # Evolution, a twisted tower
        d = 4 * math.sin(i * 0.42)
        s.block(x + 62 + d, 14, 8, i * 8, (176, 200, 214))
    s.glass(x + 84, 16, 74, 0, (92, 120, 152), slant=5)
    s.glass(x + 103, 15, 112, 0, (128, 164, 192), slant=-7)    # OKO
    s.glass(x + 121, 13, 82, 0, (128, 164, 192), slant=6)


def stalin_tower(s, x, y):
    """The Kotelnicheskaya tower, one of the Seven Sisters."""
    for a, w, h in ((-62, 30, 42), (32, 30, 42), (-38, 76, 62), (-23, 46, 88), (-14, 28, 110)):
        s.block(x + a, w, h, y, STONE, split=0.72)
        for i in range(int(w / 4.4)):
            for j in range(int(h / 6) - 1):
                lit = s.night > 0.4 and (i * 5 + j * 3 + w) % 4 == 0
                s.rect(x + a + 1.8 + i * 4.4, y + 4 + j * 6, 1.6, 3.2, (255, 212, 140) if lit else s.mat((150, 134, 118)))
        s.rect(x + a - 0.6, y + h - 0.8, w + 1.2, 1.5, s.mat((238, 226, 202)))
        s.snowcap(x + a - 0.6, w + 1.2, y + h + 0.7)
        for e in (1.6, w - 1.6): s.solid(x + a + e, y + h, [(1.4, 0), (1.1, 5), (0, 11)], STONE)
    s.block(x - 8.6, 17.2, 13, y + 110, STONE)
    for d in (-4.6, 0, 4.6): s.arch(x + d, y + 112, 2.6, 8)
    s.solid(x, y + 123, [(7, 0), (5, 5), (4.4, 10), (2, 14), (0.6, 34)], STONE)
    star(s, x, y + 160, 3)


def river_boat(s, x, y, k):
    s.poly([(x - k * 0.5, y + 3), (x - k * 0.45, y - 2.6), (x + k * 0.42, y - 2.6), (x + k * 0.58, y + 4)], s.mat((248, 248, 246)))
    s.line([(x - k * 0.48, y + 1), (x + k * 0.52, y + 1.6)], 0.8, s.mat((52, 92, 156)))
    s.poly([(x - k * 0.42, y + 3), (x - k * 0.4, y + 9), (x + k * 0.26, y + 9), (x + k * 0.42, y + 3)], (255, 220, 150) if s.night > 0.5 else s.mat((92, 126, 156)))
    for i in range(11): s.rect(x - k * 0.4 + i * k * 0.066, y + 3, 0.5, 6, s.mat((248, 248, 246)))
    s.rect(x - k * 0.44, y + 9, k * 0.74, 1, s.mat((248, 248, 246)))


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 14, 34, seed=171, colors=FLATS)
    s.depth(0.44)
    moscow_city(s, 14)
    s.depth(0.34)
    s.flats(0, 1000, 16, 36, seed=172, colors=FLATS)
    s.floodlight(0.4)
    s.depth(0.24)
    stalin_tower(s, 886, 0)
    s.floodlight(0.6)
    s.depth(0.14)
    saviour(s, 204, 0)
    s.floodlight(0)
    s.flats(0, 140, 24, 42, seed=173, colors=FLATS)
    s.flats(790, 1000, 18, 30, seed=174, colors=FLATS)
    s.trees(0, 300, 10, 18, 0, seed=2, gap=8)
    s.trees(790, 1000, 10, 18, 0, seed=3, gap=8)
    s.depth(0.1)
    s.poly([(262, 0), (290, 12), (560, 12), (600, 0)], s.land((88, 122, 76)))               # the Kremlin hill
    s.floodlight(0.65)
    palace(s, 302, 14)
    ivan_bell_tower(s, 506, 14)
    s.floodlight(0)
    s.trees(276, 590, 9, 15, 8, seed=4, gap=8)
    s.depth(0.05)
    s.floodlight(0.7)
    kremlin_wall(s, 268, 612, 1)
    wall_tower(s, 274, 1, 10, 34, 32)
    wall_tower(s, 370, 1, 8.4, 28, 28)
    wall_tower(s, 452, 1, 8.4, 28, 28)
    wall_tower(s, 540, 1, 8.4, 28, 28)
    spasskaya(s, 612, 1)
    st_basil(s, 716, 1)
    s.floodlight(0)
    s.depth(0.03)
    s.trees(0, 262, 7, 12, 0, seed=6, gap=10)
    s.trees(796, 1000, 7, 12, 0, seed=7, gap=10)
    s.rect(0, -7, 1000, 8, s.land((176, 160, 146)))             # the granite embankment
    s.rect(0, 0.6, 1000, 1.1, s.land((218, 206, 192)))
    for x in range(0, 1000, 16): s.rect(x, -7, 0.5, 7, s.mat((146, 130, 120)))
    for x in range(12, 1000, 28): s.lamp(x, 8, 0.6, 0.6)
    s.crowd(16, 640, 800, 2, 0, seed=5)
    s.river(-7, (74, 100, 118))
    s.depth(0)
    river_boat(s, 400, -24, 64)
    river_boat(s, 820, -30, 54)
    s.dim_bottom(-48, 0.6)
