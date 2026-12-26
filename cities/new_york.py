"""New York: the Statue of Liberty, the Empire State and Chrysler buildings, One World Trade and Brooklyn Bridge."""
import math

NAME, LAT, LON, TZ = "New York", 40.7128, -74.006, "America/New_York"
NAME_AR, METHOD = "نيويورك", "isna"
ALIASES = ("nyc", "new york city")

COPPER = (112, 178, 156)
STONE = (222, 206, 180)
BRICK = (190, 126, 98)
GLASS = (128, 168, 200)
STEEL = (204, 210, 216)
SEA = (44, 98, 126)


def liberty(s, x, y):
    """Lady Liberty on her pedestal and star-shaped fort."""
    s.poly([(x - 66, y - 5), (x - 56, y + 2), (x + 56, y + 2), (x + 66, y - 5)], s.mat((132, 152, 106)))
    s.poly([(x - 34, y + 1), (x - 30, y + 9), (x + 30, y + 9), (x + 34, y + 1)], s.mat((196, 178, 152)))
    s.trees(x - 60, x - 32, 6, 9, y, seed=3, gap=6)
    s.trees(x + 34, x + 60, 6, 9, y, seed=4, gap=6)
    s.solid(x, y + 9, [(15, 0), (14, 6), (11.6, 7), (10.4, 26), (12.6, 28), (12.6, 31), (9, 32)], STONE)
    s.arch(x, y + 18, 6, 14)
    for i in range(5):
        s.rect(x - 10 + i * 4.6, y + 34, 1.2, 3.6, s.mat((250, 238, 212)))
    b = y + 41
    left, right = s.faces(COPPER)
    P = lambda *pts: [(x + p, b + q) for p, q in pts]
    s.poly(P((-9, 0), (-8.6, 14), (-7.4, 28), (-7, 36), (-3.4, 40), (3.4, 40), (6.4, 36), (6.6, 26), (8, 13), (9.6, 0)), left)
    s.poly(P((1, 0), (1.6, 16), (0.6, 30), (2, 40), (3.4, 40), (6.4, 36), (6.6, 26), (8, 13), (9.6, 0)), right if s.sun_left else left)
    fold = s.mat((74, 134, 120))
    for p in ((-6, 0, -5.4, 26), (-3, 0, -3.4, 24), (0, 0, 1.6, 22), (3, 0, 4, 20), (6.6, 0, 5, 18)):
        s.line(P((p[0], p[1]), ((p[0] + p[2]) / 2 + 0.6, p[3] / 2), (p[2], p[3])), 0.5, fold)
    s.line(P((-7, 34), (0, 28), (6.6, 20)), 0.8, fold)         # sash across the robe
    s.poly(P((4.4, 24), (10.4, 26), (11.6, 36), (5.6, 34)), s.mat((146, 206, 184)))         # the tablet
    s.poly(P((-7, 36), (-10.4, 46), (-11.4, 57), (-8.4, 57.6), (-6.6, 47), (-2.8, 39)), left)    # raised arm
    s.poly(P((-12.4, 57), (-7.4, 57), (-6.4, 60), (-13.4, 60)), s.mat(COPPER))
    s.poly(P((-12, 60), (-11.6, 65), (-9.6, 70.6), (-7.6, 65), (-7.8, 60)), s.mat((246, 196, 84)))
    s.glow(x - 9.8, b + 65, 3, (255, 200, 100))
    s.poly(s.curve(x, b + 45.4, 3.5, 4.6, 0, 360, 18), s.mat((146, 206, 184)))
    s.poly(P((-3.6, 47), (-3.6, 50), (3.6, 50), (3.6, 47)), s.mat(COPPER))
    for i in range(7):                                         # seven rays
        a = math.radians(26 + i * 21.4)
        s.poly([(x + 3.4 * math.cos(a) - 0.5, b + 49), (x + 9.4 * math.cos(a), b + 49 + 8 * math.sin(a)), (x + 3.4 * math.cos(a) + 0.5, b + 49)], s.mat((146, 206, 184)))


def empire_state(s, x):
    for w, h in ((48, 26), (38, 46), (29, 100), (22, 110), (15, 116)):
        s.block(x - w / 2, w, h, 0, STONE, split=0.64)
        for i in range(int(w / 3)):
            s.rect(x - w / 2 + 1 + i * 3, 2, 1.1, h - 4, s.mat((150, 138, 134)))
        s.rect(x - w / 2 - 0.4, h, w + 0.8, 1, s.mat((248, 236, 212)))
    s.panes(x - 14, 2, 28, 96, chance=0.5)
    s.solid(x, 117, [(6, 0), (5.4, 10), (3.6, 13), (2.4, 16)], STEEL)
    s.solid(x, 133, [(1.4, 0), (0.7, 14), (0.2, 26)], STEEL)
    for h, r in ((104, 5), (113, 4), (122, 3)):
        s.glow(x, h, r, (150, 190, 255), 0.45)
    s.glow(x, 158, 0.8, (255, 90, 80))


def chrysler(s, x):
    for w, h in ((36, 24), (28, 44), (20, 86)):
        s.block(x - w / 2, w, h, 0, (226, 220, 212), split=0.64)
        for i in range(int(w / 3.2)):
            s.rect(x - w / 2 + 1.2 + i * 3.2, 2, 1.2, h - 4, s.mat((136, 138, 150)))
    s.panes(x - 9, 2, 18, 82, chance=0.5)
    for i in range(6):                                         # sunburst crown, arch upon arch
        r = 10 - i * 1.55
        yy = 85 + i * 4.6
        s.poly(s.curve(x, yy, r, r * 1.05, 0, 180, 18), s.mat((222, 228, 234) if i % 2 else (176, 186, 198)))
        for k in range(3):
            a = math.radians(45 + 45 * k)
            px, py = x + r * 0.72 * math.cos(a), yy + r * 0.76 * math.sin(a)
            s.poly([(px - 0.8, py - 0.8), (px, py + 1.2), (px + 0.8, py - 0.8)], (255, 236, 180) if s.night > 0.4 else s.mat((84, 92, 116)))
    s.solid(x, 109, [(2.4, 0), (1, 8), (0.2, 30)], STEEL)


def one_world_trade(s, x):
    """Tapering prism of long glass triangles."""
    left, right = s.faces(GLASS)
    s.rect(x - 17, 0, 34, 16, s.mat((176, 200, 218)))
    s.poly([(x - 17, 16), (x - 11, 126), (x + 11, 126), (x + 17, 16)], left)
    s.poly([(x + 17, 16), (x + 11, 126), (x + 1, 126)], right)
    s.poly([(x - 17, 16), (x - 11, 126), (x - 1, 126)] if not s.sun_left else [(x + 17, 16), (x + 11, 126), (x - 4, 16)], right)
    for j in range(5, 37):
        yy = j * 3.4
        w = 17 - 6 * (yy - 16) / 110
        s.line([(x - w, yy), (x + w, yy)], 0.25, s.mat((226, 238, 246)) + (100,))
    s.line([(x - 17, 16), (x + 1, 126)], 0.5, s.mat((232, 242, 248)))
    s.line([(x + 17, 16), (x - 1, 126)], 0.5, s.mat((232, 242, 248)))
    s.panes(x - 11, 16, 22, 106, chance=0.45)
    s.rect(x - 11.4, 126, 22.8, 1.6, s.mat(STEEL))
    s.solid(x, 127, [(3.6, 0), (3.6, 1.4), (0.8, 2), (0.3, 30)], STEEL)
    s.glow(x, 157, 0.9, (255, 90, 80))


def brooklyn_bridge(s, x0, x1, y):
    a, b = x0 + (x1 - x0) * 0.24, x0 + (x1 - x0) * 0.8
    steel, stone = s.mat((150, 146, 146)), (196, 164, 134)
    deck = y + 19
    H = y + 70
    main = [(a + (b - a) * i / 30, deck + 5 + (H - deck - 8) * (2 * i / 30 - 1) ** 2) for i in range(31)]
    s.rect(x0, deck, x1 - x0, 2.6, s.mat((126, 112, 108)))
    s.rect(x0, deck + 2.6, x1 - x0, 0.8, s.mat((214, 200, 184)))
    for px, py in main:
        s.line([(px, py), (px, deck)], 0.25, steel)
    for t, d in ((a, 1), (a, -1), (b, 1), (b, -1)):            # the web of diagonal stays
        for k in range(1, 10):
            s.line([(t, H - 3), (t + d * k * (b - a) * 0.034, deck)], 0.22, steel)
    s.line(main, 1.0, steel)
    s.line([(x0, deck + 10), (a, H - 3)], 1.0, steel)
    s.line([(b, H - 3), (x1, deck + 6)], 1.0, steel)
    for px, py in main[1:-1:2]:
        s.glow(px, py + 0.6, 0.6)
    for t in (a, b):                                           # granite towers with twin Gothic arches
        s.block(t - 17, 34, 10, y - 4, stone)
        s.block(t - 14, 28, 66, y + 4, stone)
        for dx in (-6, 6):
            s.poly([(t + dx - 3.6, deck + 3), (t + dx - 3.6, deck + 26), (t + dx - 2, deck + 32), (t + dx, deck + 36), (t + dx + 2, deck + 32), (t + dx + 3.6, deck + 26), (t + dx + 3.6, deck + 3)], s.sky)
        s.rect(t - 15, H - 1, 30, 2.6, s.mat((226, 196, 164)))
        s.rect(t - 14.6, H - 7, 29.2, 1, s.mat((226, 196, 164)))
        s.line([(t, H + 1.6), (t, H + 12)], 0.4)
        s.poly([(t, H + 12), (t + 7, H + 11.4), (t + 7, H + 7.4), (t, H + 8)], s.mat((206, 60, 66)))
        s.poly([(t, H + 12), (t + 3, H + 11.8), (t + 3, H + 9.8), (t, H + 10)], s.mat((48, 66, 118)))


def paint(s):
    s.depth(0.6)
    s.skyline(120, 1000, 22, 64, seed=7, colors=(STONE, (190, 178, 170), GLASS, (176, 188, 200)))
    s.depth(0.4)
    s.skyline(230, 800, 34, 88, seed=9, colors=(STONE, BRICK, GLASS, (176, 188, 200), (206, 184, 160)))
    s.depth(0.2)
    s.floodlight(0.35)
    for x, w, h, c in ((286, 15, 112, GLASS), (322, 9, 138, (222, 224, 226))):             # the pencil towers of Midtown
        s.glass(x, w, h, 0, c, slant=3)
    chrysler(s, 372)
    empire_state(s, 446)
    s.floodlight(0)
    s.depth(0.12)
    s.flats(236, 700, 18, 42, seed=12, colors=(BRICK, STONE, (206, 164, 130), (176, 112, 92)))
    for x, w, h, c, sl in ((520, 22, 74, (206, 184, 160), 0), (546, 19, 92, GLASS, 9), (640, 24, 88, (164, 190, 208), -8), (668, 20, 70, STONE, 0)):
        s.glass(x, w, h, 0, c, slant=sl)
    one_world_trade(s, 598)
    s.solid(530.8, 74, [(9, 0), (5, 8), (3, 9), (0, 24)], (112, 160, 142))                 # a green copper roof downtown
    s.depth(0.04)
    s.trees(236, 700, 7, 11, 0, seed=5, gap=9)
    s.rect(230, -7, 480, 8, s.land((186, 172, 152)))
    s.rect(230, 0.2, 480, 0.9, s.land((222, 210, 190)))
    for x in range(244, 700, 23):                              # piers
        s.rect(x, -8, 9, 3, s.mat((132, 112, 98)))
    s.rect(0, -7, 232, 7.4, s.mat((104, 142, 160)))
    s.rect(708, -7, 292, 7.4, s.mat((104, 142, 160)))
    s.floodlight(0.55)
    liberty(s, 126, -5)
    brooklyn_bridge(s, 690, 1012, -9)
    s.floodlight(0)
    s.river(-7, SEA)
    s.depth(0)
    s.rocks(58, 196, -9, 4, 1.4, 3)
    s.surf(14)
    s.floodlight(0.55)
    brooklyn_bridge(s, 690, 1012, -9)
    s.floodlight(0)
    x, y, k = 420, -28, 66                                     # the Staten Island Ferry
    s.poly([(x - k * 0.5, y + 4), (x - k * 0.44, y - 3), (x + k * 0.44, y - 3), (x + k * 0.5, y + 4)], s.mat((232, 120, 50)))
    s.rect(x - k * 0.44, y + 4, k * 0.88, 5, s.mat((240, 132, 58)))
    s.rect(x - k * 0.36, y + 9, k * 0.72, 4.4, s.mat((240, 132, 58)))
    s.rect(x - 5, y + 13.4, 10, 3, s.mat((250, 240, 224)))
    for i in range(15):
        s.rect(x - k * 0.41 + i * k * 0.055, y + 5, k * 0.036, 2.6, (255, 226, 160) if s.night > 0.5 else s.mat((74, 82, 104)))
        if 0 < i < 13: s.rect(x - k * 0.38 + i * k * 0.055, y + 9.8, k * 0.036, 2.4, (255, 226, 160) if s.night > 0.5 else s.mat((74, 82, 104)))
    s.boat(610, -24, 22, (52, 96, 150))
    if s.day > 0.2:
        for x, y, k in ((206, 60, 5), (226, 70, 4), (70, 74, 4)):
            s.gull(x, y, k)
    s.dim_bottom(-52, 0.58)
