"""Alexandria: the Library, Qaitbay Citadel, Stanley Bridge and Montaza Palace, seen from the sea."""
import math, random

from scene import lerp

NAME, LAT, LON, TZ = "Alexandria", 31.2001, 29.9187, "Africa/Cairo"
NAME_AR, METHOD = "الإسكندرية", "egypt"
ALIASES = ("alex", "iskandariya")

LIMESTONE = (238, 214, 166)
CREAM = (244, 228, 192)
BRICK = (188, 92, 72)
GRANITE = (166, 160, 158)
MURSI = (240, 224, 190)
SEA = (30, 118, 158)


def belvedere(s, x, y, w):
    """Open lookout with wide red eaves and a spire, as on Stanley Bridge and Montaza."""
    s.rect(x - w * 0.62, y, w * 1.24, w * 0.14, s.mat(CREAM))
    for i in range(4):
        s.rect(x - w * 0.5 + i * w * 0.3, y + w * 0.14, w * 0.1, w * 0.55, s.mat(CREAM))
    s.glow(x, y + w * 0.4, w * 0.16)
    left, right = s.faces(BRICK)
    s.rect(x - w * 0.85, y + w * 0.66, w * 1.7, w * 0.1, s.mat((120, 66, 56)))
    s.poly([(x - w * 0.88, y + w * 0.74), (x - w * 0.2, y + w * 1.08), (x, y + w * 1.12), (x, y + w * 0.74)], left)
    s.poly([(x + w * 0.88, y + w * 0.74), (x + w * 0.2, y + w * 1.08), (x, y + w * 1.12), (x, y + w * 0.74)], right)
    s.line([(x, y + w * 1.1), (x, y + w * 1.6)], 0.4)


def montaza(s, x, y):
    """The Haramlik palace: a tall Florentine tower at one end, a lookout at the other."""
    s.block(x, 92, 27, y, CREAM)
    for j in range(3):
        for dx in (17.8, 24, 30.2, 36.4, 60.6, 66.6, 89.4):    # between the towers
            s.arch(x + dx, y + 1.5 + j * 8.6, 3, 5.8)
        s.rect(x, y + 8.3 + j * 8.6, 92, 0.8, s.mat(BRICK))
    s.battlement(x, 92, 2, y + 27, 0.9, CREAM, split=0.6)
    s.block(x + 40, 17, 34, y, CREAM)                          # middle pavilion
    s.arch(x + 48.5, y + 20, 6, 10)
    s.poly([(x + 38, y + 34), (x + 48.5, y + 39), (x + 59, y + 34)], s.mat(BRICK))
    s.block(x + 72, 15, 38, y, CREAM)                          # lookout tower
    for b in (20, 29):
        s.arch(x + 79.5, y + b, 4, 6)
    belvedere(s, x + 79.5, y + 38, 14)
    s.block(x, 14, 62, y, CREAM)                               # the great tower
    for j in range(8):
        s.rect(x, y + 5 + j * 7.4, 14, 0.8, s.mat(BRICK))
        s.arch(x + 7, y + 7 + j * 7.4, 2.4, 4)
    s.poly([(x, y + 60), (x - 2.5, y + 65), (x + 16.5, y + 65), (x + 14, y + 60)], s.mat((206, 172, 134)))
    s.battlement(x - 2.5, 19, 4, y + 65, 0.9, CREAM, split=0.6)
    s.block(x + 3.5, 7, 13, y + 69, CREAM)
    s.arch(x + 7, y + 71, 3, 7)
    s.poly([(x + 2, y + 82), (x + 7, y + 89), (x + 12, y + 82)], s.mat(BRICK))
    s.line([(x + 7, y + 88), (x + 7, y + 95)], 0.4)


def library(s, x, y):
    """The sun disc of the Bibliotheca tilting to the sea, its granite wall and the planetarium."""
    rx, ry, tilt = 112, 25, math.radians(10)
    cy = y + 32

    def disc(u, v):                                            # u, v in -1..1 on the roof
        a, b = u * rx, v * ry
        return x + a * math.cos(tilt) - b * math.sin(tilt), cy + a * math.sin(tilt) + b * math.cos(tilt)

    rim = [disc(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 4)]
    front = [disc(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(200, 364, 4)]
    front = [(px, max(py, y)) for px, py in front]
    s.poly(front + [(front[-1][0], y), (front[0][0], y)], s.mat(GRANITE))                 # the wall
    rnd = random.Random(4)
    carve, joint = s.mat((116, 110, 114)), s.mat((140, 134, 134))
    top_at = lambda px: min(front, key=lambda p: abs(p[0] - px))[1]
    for row in range(1, 13):                                   # stone courses with carved letters
        yy = y + row * 3.2
        for i in range(74):
            px = x - 108 + i * 3
            if top_at(px) > yy + 2.6 and px < front[-1][0] - 3:
                s.rect(px, yy - 0.5, 3, 0.25, joint)
                kind = rnd.randrange(5)
                if kind == 0: s.line([(px + 0.4, yy + 0.4), (px + 1.2, yy + 1.9), (px + 2, yy + 0.4)], 0.3, carve)
                elif kind == 1: s.line([(px + 0.5, yy + 0.4), (px + 0.5, yy + 1.9), (px + 1.8, yy + 1.9)], 0.3, carve)
                elif kind == 2: s.line([(px + 0.4, yy + 1.2), (px + 1.9, yy + 1.2)], 0.3, carve)
                elif kind == 3: s.line(s.curve(px + 1.2, yy + 1.1, 0.8, 0.8, 20, 300, 8), 0.3, carve)
    s.poly(rim, s.mat((214, 222, 226)))                        # the roof
    n = 9
    seam = s.mat((142, 156, 168))
    pane = lerp(s.mat((84, 128, 156)), (255, 210, 136), 0.8 * s.night)
    for i in range(-n, n):                                     # aluminium panels, each with its skylight
        for j in range(-5, 5):
            u0, u1, v0, v1 = i / n, (i + 1) / n, j / 5, (j + 1) / 5
            if max(a * a + b * b for a in (u0, u1) for b in (v0, v1)) > 0.97: continue
            du, dv = u1 - u0, v1 - v0
            s.poly([disc(u0 + du * 0.16, v0 + dv * 0.24), disc(u0 + du * 0.84, v0 + dv * 0.24), disc(u0 + du * 0.84, v0 + dv * 0.8)], pane)
    for i in range(-n + 1, n):
        h = math.sqrt(1 - (i / n) ** 2)
        s.line([disc(i / n, -h), disc(i / n, h)], 0.3, seam)
    for j in range(-4, 5):
        h = math.sqrt(1 - (j / 5) ** 2)
        s.line([disc(-h, j / 5), disc(h, j / 5)], 0.3, seam)
    s.line(rim + rim[:1], 1.1, s.mat((246, 244, 238)))
    # planetarium: a dark sphere ringed with light bands, half sunk in the plaza
    px, r = x - 92, 19
    s.poly(s.curve(px, y, r, r, 0, 180, 30), s.mat((84, 88, 104)))
    side = -1 if s.sun_left else 1
    s.poly(s.curve(px, y, r, r, 90, 90 - side * 90, 18) + [(px, y)], s.mat((108, 112, 128)))
    glow = lerp(s.mat((224, 228, 232)), (150, 206, 255), 0.75 * s.night)
    for q in (0.92, 0.62, 0.32):
        s.line(s.curve(px, y, r * q, r * q, 0, 180, 24), 0.7, glow)


def mursi(s, x, y):
    """Abu al-Abbas al-Mursi Mosque: tall carved domes and one slender minaret."""
    s.block(x, 78, 26, y, MURSI)
    for dx in (5, 12, 19, 26, 52, 59, 66, 73):
        s.arch(x + dx, y + 4, 3.2, 15)
    s.rect(x, y + 21, 78, 0.7, s.mat((206, 178, 142)))
    s.battlement(x, 78, 2.4, y + 26, 0.8, MURSI, split=0.6)
    s.block(x + 31, 16, 33, y, MURSI)                          # the portal
    s.arch(x + 39, y, 9, 25)
    s.battlement(x + 31, 16, 1.6, y + 33, 0.8, MURSI, split=0.6)
    for cx, r, h, d in ((x + 13, 6.5, 11, 6), (x + 65, 6.5, 11, 6), (x + 39, 11, 19, 15)):
        s.block(cx - r, 2 * r, d, y + 28, MURSI)
        for i in range(5 if r > 8 else 3):
            k = 5 if r > 8 else 3
            s.arch(cx - r + (i + 0.5) * 2 * r / k, y + 28 + d - 5.4, r * 0.2, 4)
        s.dome(cx, y + 28 + d, r, h, MURSI, pointed=True)
        for a in (-0.6, -0.25, 0.25, 0.6):                     # ribs carved on the dome
            s.line([(cx + a * r * math.cos(math.radians(t)), y + 28 + d + h * math.sin(math.radians(t))) for t in range(0, 86, 12)], 0.25, s.mat((204, 180, 144)))
    mx = x + 86
    s.block(mx - 5, 10, 40, y, MURSI)
    s.arch(mx, y + 26, 3, 9)
    s.rect(mx - 6.2, y + 40, 12.4, 1.8, s.mat(MURSI))
    s.block(mx - 3.4, 6.8, 22, y + 41.8, MURSI)
    s.arch(mx, y + 47, 2, 9)
    s.rect(mx - 5, y + 63, 10, 1.6, s.mat(MURSI))
    s.block(mx - 2.2, 4.4, 14, y + 64.6, MURSI)
    s.rect(mx - 3.4, y + 78, 6.8, 1.2, s.mat(MURSI))
    s.dome(mx, y + 79, 2.4, 5, MURSI, pointed=True)
    for b in (42, 65, 79):
        s.glow(mx, y + b, 0.8)


def qaitbay(s, x, y):
    """The citadel on the rocks where the ancient lighthouse stood."""
    dark = s.mat((176, 142, 104))

    def drum(cx, w, h, b, head):                               # round tower with a corbelled head
        s.block(cx - w / 2, w, h, b, LIMESTONE, split=0.55)
        for i in range(1, int(h / 3)):
            s.rect(cx - w / 2, b + i * 3, w, 0.2, dark)
        s.poly([(cx - w / 2, b + h - 1), (cx - w * 0.62, b + h + 2), (cx + w * 0.62, b + h + 2), (cx + w / 2, b + h - 1)], dark)
        s.battlement(cx - w * 0.62, w * 1.24, head, b + h + 2, 0.95, LIMESTONE, split=0.55)

    keep = 0.8 if s.sun_left else 0.95                         # its sea front faces the evening sun
    s.block(x + 38, 74, 46, y, LIMESTONE, split=keep)
    rnd = random.Random(8)
    for j in range(1, 17):                                     # masonry
        s.rect(x + 38, y + j * 2.7, 74, 0.18, dark)
        for _ in range(7):
            s.rect(x + (40 + rnd.random() * 54 if s.sun_left else 46 + rnd.random() * 62), y + j * 2.7, 2.6, 1.3, s.mat((224, 192, 142)))
    s.battlement(x + 38, 74, 2.4, y + 46, 1.3, LIMESTONE, split=keep)
    s.battlement(x + 64, 22, 8, y + 48, 1.1, LIMESTONE)        # twin-arched turret
    for dx in (71, 79):
        s.arch(x + dx, y + 45, 4.6, 9)
    s.arch(x + 75, y + 22, 10, 18, s.mat((210, 176, 128)))      # the great window
    s.arch(x + 75, y + 23, 6, 13)
    for dx in (50, 62, 88, 100):
        for b in (24, 35):
            s.arch(x + dx, y + b, 2.4, 4.6)
    for dx in (57, 93):
        s.rect(x + dx - 2.4, y + 42, 4.8, 3, dark)
    drum(x + 38, 13, 48, y, 5)
    drum(x + 112, 13, 48, y, 5)
    s.line([(x + 75, y + 58), (x + 75, y + 72)], 0.45)         # flag
    for i, c in enumerate(((206, 48, 52), (248, 246, 240), (40, 40, 46))):
        s.rect(x + 75, y + 69.6 - i * 1.7, 8.5, 1.7, s.mat(c))
    s.block(x - 10, 172, 14, y - 4, LIMESTONE, split=0.9)      # outer wall on the sea
    s.battlement(x - 10, 172, 1.6, y + 10, 1.4, LIMESTONE, split=0.9)
    for j in range(1, 5):
        s.rect(x - 10, y - 4 + j * 2.8, 172, 0.2, dark)
    for i in range(13):
        s.rect(x + i * 12.6, y + 2, 1.1, 3.4, s.mat((110, 86, 74)))
    for dx in (-8, 34, 116, 160):
        drum(x + dx, 14, 13, y - 4, 2.4)


def stanley(s, x0, x1, y):
    """Stanley Bridge: arched spans in the sea and its pairs of red-roofed towers."""
    n, deck = 6, y + 11
    span = (x1 - x0) / n
    stone, under = s.mat(CREAM), s.mat((176, 158, 140))
    for i in range(n):
        a = x0 + i * span
        s.poly([(a, deck), (a + span, deck), (a + span, deck - 5)] + s.curve(a + span / 2, deck - 6, span / 2 - 3, 4.2, 0, 180) + [(a, deck - 5)], under)
    s.rect(x0 - 8, deck, x1 - x0 + 16, 1.6, stone)
    for i in range(int((x1 - x0 + 16) / 2.4)):                 # balustrade
        s.rect(x0 - 8 + i * 2.4, deck + 1.6, 0.8, 2, stone)
    s.rect(x0 - 8, deck + 3.4, x1 - x0 + 16, 0.7, stone)
    for i in range(n + 1):
        px = x0 + i * span
        s.block(px - 3.6, 7.2, 13, y - 3, CREAM)
        s.rect(px - 5, y - 4, 10, 2.6, under)
        for k in range(5):                                     # its reflection
            s.rect(px - 4 + k * 0.6, y - 6 - k * 2.4, 8 - k * 1.2, 1, stone + (70 - k * 12,))
    for i in range(2 * n + 1):
        s.lamp(x0 + i * span / 2, 8, deck + 3, 0.6)
    s.floodlight(0.6)
    for i, k in ((1, 1.08), (1.5, 1.25), (4.5, 1.25), (5, 1.08)):
        px, w = x0 + i * span, 11 * k
        s.block(px - w / 2, w, 27 * k, deck, CREAM)
        for b in range(4):
            s.rect(px - w / 2, deck + (3 + b * 6) * k, w, 0.8, s.mat(BRICK))
        s.arch(px, deck + 1, w * 0.5, 11 * k)
        s.rect(px - w * 0.3, deck + 15 * k, w * 0.6, 7 * k, s.mat(BRICK))
        s.arch(px, deck + 15.6 * k, w * 0.3, 5.6 * k)
        s.poly([(px - w / 2, deck + 25 * k), (px - w * 0.62, deck + 28 * k), (px + w * 0.62, deck + 28 * k), (px + w / 2, deck + 25 * k)], s.mat((206, 172, 134)))
        belvedere(s, px, deck + 28 * k, w * 1.05)
    s.floodlight(0)


def paint(s):
    # the long wall of flats along the Corniche
    s.depth(0.6)
    s.flats(0, 1000, 16, 40, seed=71)
    s.depth(0.42)
    s.flats(150, 470, 16, 40, seed=72, colors=((236, 222, 196), (222, 200, 170), (212, 190, 172), (232, 208, 184)))
    s.flats(660, 850, 12, 26, seed=74)
    # east: Montaza gardens
    s.depth(0.1)
    s.trees(0, 170, 13, 22, 0, seed=11, gap=8)
    s.floodlight(0.6)
    montaza(s, 34, 5)
    s.floodlight(0)
    s.poly([(0, -6), (0, 8), (60, 9), (140, 6), (184, 1), (196, -6)], s.land((120, 142, 86)))
    s.trees(0, 170, 6, 10, 1, seed=12, gap=9)
    for x, h in ((12, 24), (136, 27), (154, 21)):
        s.date_palm(x, h, 2)
    # middle: the mosque, then the Library on its plaza
    s.depth(0.14)
    s.floodlight(0.55)
    mursi(s, 722, 1)
    s.floodlight(0.3)
    s.depth(0.05)
    library(s, 568, 0)
    s.floodlight(0)
    # the Corniche: road wall, palms and lamps
    s.depth(0.02)
    s.rect(170, -7, 830, 7.6, s.land((206, 186, 158)))
    s.rect(170, 0.2, 830, 1.0, s.land((242, 228, 204)))
    s.rect(204, -7, 228, 7, s.mat((96, 160, 178)))             # Stanley Bay, seen under the bridge
    for x, h in ((440, 20), (462, 17), (694, 21), (710, 17), (826, 18)):
        s.date_palm(x, h, 0)
    for x in range(448, 840, 32):
        s.lamp(x, 9, 0.6, 0.6)
    rnd = random.Random(3)
    for _ in range(26):
        s.person(rnd.uniform(440, 830), 0.8, 3.6, rnd.choice(((66, 68, 98), (150, 92, 84), (62, 118, 146), (222, 190, 120))))
    s.floodlight(0.65)
    qaitbay(s, 838, 1)
    s.floodlight(0)
    s.depth(0)
    stanley(s, 212, 424, -10)                                  # once for its reflection, again over the water
    s.river(-7, SEA)
    s.rocks(0, 190, -8, 2)
    s.rocks(436, 826, -8, 3, 1.4, 3.6)
    s.rocks(812, 1004, -9, 4, 3, 7)
    s.surf()
    stanley(s, 212, 424, -10)
    s.boat(520, -20, 20, (40, 112, 168))
    s.boat(640, -27, 26, (46, 140, 118), flip=True)
    s.boat(470, -36, 34, (214, 78, 60))
    s.boat(770, -44, 42, (36, 98, 160), flip=True)
    if s.day > 0.2:
        for x, y, k in ((452, 74, 5), (478, 82, 4), (690, 88, 5), (300, 70, 4), (820, 96, 4)):
            s.gull(x, y, k)
    s.dim_bottom(-52, 0.55)
