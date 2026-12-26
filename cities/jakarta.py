"""Jakarta: the National Monument with its golden flame, Istiqlal Mosque and the towers of Sudirman."""
import math

NAME, LAT, LON, TZ = "Jakarta", -6.2088, 106.8456, "Asia/Jakarta"
NAME_AR, METHOD = "جاكرتا", "indonesia"

MARBLE = (246, 242, 232)
GOLD = (244, 184, 52)
WHITE = (248, 248, 246)
STEEL = (190, 198, 206)


def monas(s, x, y):
    """The obelisk rising from its wide cup, with a flame of gold on top."""
    for w, h in ((128, 0), (112, 2.2), (96, 4.4)):
        s.rect(x - w / 2, y + h, w, 2.4, s.mat((226, 214, 196)))
        s.rect(x - w / 2, y + h + 1.9, w, 0.5, s.mat(WHITE))
    left, right = s.faces(MARBLE)
    cup = [(13, 6.6), (13.4, 11), (17, 17), (27, 22), (41, 26)]
    s.solid(x, y, cup + [(41, 30), (0, 30)], MARBLE)
    under = s.mat((178, 164, 150))
    s.poly([(x - 41, y + 26), (x - 27, y + 22), (x - 17, y + 17), (x + 17, y + 17), (x + 27, y + 22), (x + 41, y + 26)], under)
    s.rect(x - 42, y + 26, 84, 4.4, left)
    s.rect(x + (2 if s.sun_left else -42), y + 26, 40, 4.4, right)
    s.rect(x - 42, y + 30, 84, 1, s.mat(WHITE))
    s.solid(x, y + 31, [(11, 0), (8.6, 6), (7.2, 16), (5.6, 50), (4.6, 88)], MARBLE)
    for a in (-0.5, 0.5):
        s.line([(x + a * 13, y + 38), (x + a * 9, y + 118)], 0.35, s.mat((206, 196, 184)))
    for j in range(12):
        s.rect(x - 1, y + 40 + j * 6.4, 2, 2.6, s.mat((186, 176, 168)))
    s.solid(x, y + 119, [(4.6, 0), (9.4, 3.4), (9.4, 7.6), (6, 8)], MARBLE)                # viewing platform
    s.rect(x - 9, y + 123.6, 18, 1.8, (255, 214, 140) if s.night > 0.5 else s.mat((92, 122, 150)))
    flame = [(4, 0), (6.6, 3), (7.4, 7), (6.4, 11), (4.4, 15), (3, 18), (0.4, 24)]
    s.solid(x, y + 127, flame, GOLD)
    for a, h in ((-4.6, 14), (4.4, 16), (-1.6, 21)):           # tongues of fire
        s.poly([(x + a - 2.4, y + 130), (x + a - 1.8, y + 127 + h * 0.6), (x + a + 0.8, y + 127 + h), (x + a + 1.4, y + 127 + h * 0.5), (x + a + 2.2, y + 130)], s.mat((255, 214, 106)))
    s.glow(x, y + 137, 8, (255, 190, 90), 0.7)


def istiqlal(s, x, y):
    """A great white dome over a lattice of steel, with one tall minaret."""
    s.block(x - 86, 172, 22, y, WHITE, split=0.86)
    for j in range(3):
        s.rect(x - 86, y + 5.6 + j * 6.6, 172, 1.2, s.mat((206, 210, 212)))
        for i in range(28):
            s.rect(x - 83 + i * 6.1, y + 1 + j * 6.6, 3.6, 4.2, s.mat((126, 140, 152)))
    if s.night: s.panes(x - 84, y, 168, 20, step=6.1, chance=0.6)
    s.rect(x - 90, y + 22, 180, 2.4, s.mat(WHITE))
    s.block(x - 48, 96, 9, y + 24, WHITE, split=0.8)
    for i in range(16):
        s.rect(x - 45 + i * 5.8, y + 25.4, 3.2, 6, s.mat((126, 140, 152)))
    prof = [(42 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a))) for a in range(0, 91, 5)]
    s.solid(x, y + 33, prof, WHITE)
    net = s.mat((206, 212, 218))
    for k in range(-5, 6):
        s.line([(x + 42 * math.cos(math.radians(a)) * k / 5.5, y + 33 + 30 * math.sin(math.radians(a))) for a in range(0, 90, 8)], 0.3, net)
    for a in range(12, 84, 12):
        w = 42 * math.cos(math.radians(a))
        s.line([(x - w, y + 33 + 30 * math.sin(math.radians(a))), (x + w, y + 33 + 30 * math.sin(math.radians(a)))], 0.3, net)
    s.line([(x, y + 63), (x, y + 76)], 0.8, s.mat(STEEL))
    s.line(s.curve(x, y + 78, 2.4, 2.4, 120, 420, 14), 0.8, s.mat(STEEL))
    mx = x + 104                                               # the minaret and its steel spire
    s.block(mx - 4, 8, 70, y, WHITE)
    for j in range(16):
        s.rect(mx - 4, y + 4 + j * 4.2, 8, 0.8, s.mat((186, 192, 198)))
    s.rect(mx - 6, y + 70, 12, 1.6, s.mat(WHITE))
    s.solid(mx, y + 71.6, [(3, 0), (0.3, 36)], STEEL)
    for j in range(6):
        s.line([(mx - 2.6 + j * 0.4, y + 73 + j * 5), (mx + 2.2 - j * 0.4, y + 78 + j * 5)], 0.3, s.mat((126, 136, 148)))
    s.glow(mx, y + 106, 0.8, (255, 90, 80))


def coconut(s, x, h, y, lean):
    """Coconut palm leaning on its slender trunk."""
    pts = [(x + lean * h * (t / 6) ** 1.6, y + h * t / 6) for t in range(7)]
    s.line(pts, h * 0.035, s.mat((134, 112, 92)))
    tx, ty = pts[-1]
    for tone in ((44, 82, 52), (86, 132, 66)):
        for i in range(9):
            a = math.radians(-24 + 228 * i / 8 + (6 if tone[0] > 50 else 0))
            r = h * 0.42
            mid = (tx + math.cos(a) * r * 0.55, ty + math.sin(a) * r * 0.42 + r * 0.1)
            end = (tx + math.cos(a) * r, ty + math.sin(a) * r * 0.5 - r * 0.42)
            s.poly([(tx, ty), mid, end, (mid[0], mid[1] - h * 0.06)], s.mat(tone))


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 20, 66, seed=172)
    s.depth(0.36)
    s.skyline(0, 180, 40, 92, seed=173)
    s.skyline(540, 1000, 40, 104, seed=174)
    s.depth(0.2)
    s.glass(676, 22, 128, 0, (120, 158, 196), slant=12)        # the towers of Jalan Sudirman
    s.glass(748, 26, 104, 0, (164, 190, 208), slant=-10)
    s.glass(812, 20, 116, 0, (136, 172, 204))
    s.solid(822, 116, [(10, 0), (7, 8), (2, 14), (0.4, 28)], STEEL)
    s.glass(872, 28, 86, 0, (206, 196, 180), slant=8)
    s.glass(930, 22, 98, 0, (120, 158, 196), slant=-7)
    s.depth(0.1)
    s.trees(0, 1000, 16, 26, 0, seed=3, gap=9)
    s.floodlight(0.6)
    s.depth(0.05)
    istiqlal(s, 206, 5)
    s.floodlight(0)
    s.trees(60, 390, 10, 16, -2, seed=7, gap=9)
    s.trees(600, 1000, 12, 20, -3, seed=8, gap=9)
    s.depth(0)
    s.ground(0.4, s.bottom, (74, 112, 62), (132, 168, 92))     # Merdeka Square
    s.poly([(470, -1), (530, -1), (530 - 1.0 * s.bottom, s.bottom), (470 + 1.0 * s.bottom, s.bottom)], s.land((222, 206, 182)))
    for i in range(1, 9):
        y = -2 - 1.9 * i ** 1.55
        s.line([(470 + y, y), (530 - y, y)], 0.5, s.mat((190, 172, 150)))
    s.poly([(484, -12), (516, -12), (532, -38), (468, -38)], s.mat((96, 158, 178)))        # reflecting pool
    s.line([(484, -12), (516, -12), (532, -38), (468, -38), (484, -12)], 0.9, s.mat(WHITE))
    s.poly([(497, -13), (503, -13), (506, -36), (494, -36)], s.mat(MARBLE) + (120,))
    s.poly([(494, -30), (506, -30), (504, -37), (496, -37)], s.mat(GOLD) + (130,))
    s.floodlight(0.7)
    monas(s, 500, -5)
    s.floodlight(0)
    for x, h, y, lean in ((400, 36, -8, 0.12), (418, 30, -10, -0.1), (590, 34, -8, -0.12), (612, 40, -11, 0.1), (30, 42, -14, 0.14), (62, 36, -12, -0.08),
                          (300, 34, -14, 0.1), (720, 38, -14, -0.12), (752, 32, -11, 0.12), (962, 42, -15, -0.14), (984, 34, -12, 0.06)):
        coconut(s, x, h, y, lean)
    for side in (-1, 1):                                       # clipped hedges and flowers along the way
        for i in range(8):
            y = -5 - i * 4.6
            x = 500 + side * (44 - y * 1.12)
            s.poly(s.curve(x, y, 6 + i * 0.7, 2 + i * 0.2, 0, 180, 12), s.mat((58, 104, 58)))
            s.poly(s.curve(x + side * 14, y - 0.6, 6 + i * 0.6, 1.2, 0, 360, 12), s.mat(((206, 62, 66), (248, 244, 236))[i % 2]))
    s.crowd(60, 420, 580, -8, -40, seed=6)
    s.dim_bottom(-32, 0.7)
