"""Oslo: the City Hall, Akershus Fortress, the Opera House and the Holmenkollen ski jump around the fjord."""
import math, random

NAME, LAT, LON, TZ = "Oslo", 59.9139, 10.7522, "Europe/Oslo"
NAME_AR, METHOD = "أوسلو", "mwl"

BRICK = (164, 88, 66)
MARBLE = (238, 242, 246)
STONE = (176, 160, 142)
PLASTER = (232, 216, 184)
COPPER = (112, 172, 150)
GLASS = (126, 172, 188)
SLATE = (96, 88, 92)
FLATS = ((234, 214, 178), (206, 132, 100), (240, 232, 214), (188, 102, 84), (222, 190, 140))


def holmenkollen(s, x, y, k):
    """The ski jump: a steel beam that leans out of the forest and sweeps down."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    steel, dark = s.land((236, 242, 248)), s.mat((150, 166, 184))
    s.poly(P((14, -6), (22, -6), (6, 45), (-1, 45)), dark)
    curve = [(-3, 47), (6, 38), (16, 26), (27, 16), (40, 9), (54, 6)]
    s.poly(P(*curve, (54, 3), (40, 5), (27, 11), (15, 20), (4, 32), (-6, 43)), steel)
    s.poly(P((-9, 42), (-9, 52), (3, 54), (4, 44)), steel)
    s.poly(P((-7.6, 46), (-7.6, 50), (2, 51.6), (2, 47.6)), (255, 226, 160) if s.night > 0.4 else s.mat((92, 132, 164)))
    s.poly(P((50, 6.6), (56, 5), (64, -4), (76, -15), (92, -21), (92, -25), (72, -22), (58, -10), (50, 3.6)), steel)     # landing slope
    for a, b in ((-4, 53), (6, 38), (16, 26), (27, 16), (40, 9)): s.glow(x + a * k, y + b * k, 1.1, (220, 236, 255))


def city_hall(s, x, y):
    s.block(x - 72, 144, 34, y, BRICK, split=0.9)
    for i in range(22):
        for j in range(3): s.rect(x - 68 + i * 6.3, y + 6 + j * 9, 2.4, 5, (255, 212, 140) if s.night > 0.4 and (i * 7 + j * 5) % 3 else s.mat((92, 66, 66)))
    s.rect(x - 73, y + 33.4, 146, 1.6, s.mat((206, 140, 112)))
    s.snowcap(x - 73, 146, y + 35)
    s.block(x - 24, 48, 44, y, BRICK)
    for i in range(7): s.rect(x - 20 + i * 6.2, y + 12, 3, 26, (255, 212, 140) if s.night > 0.4 else s.mat((92, 66, 66)))
    s.rect(x - 25, y + 43, 50, 1.6, s.mat((206, 140, 112)))
    s.snowcap(x - 25, 50, y + 44.6)
    for i in range(5): s.rect(x - 19 + i * 8.6, y, 4.6, 8, s.mat((84, 62, 62)))
    for side in (-1, 1):                                       # the two square towers
        cx = x + side * 39
        s.block(cx - 17, 34, 100, y, BRICK, split=0.72)
        s.rect(cx - 17.6, y + 98, 35.2, 2.4, s.mat((206, 140, 112)))
        s.snowcap(cx - 17.6, 35.2, y + 100.4)
        for i in range(4):
            for j in range(9): s.rect(cx - 13.4 + i * 7.4, y + 40 + j * 5.6, 2.2, 3.2, (255, 212, 140) if s.night > 0.4 and (i * 3 + j * 5 + side) % 4 == 0 else s.mat((96, 58, 54)))
    cx, cy = x + 39, y + 89                                    # the great clock on the eastern tower
    s.poly(s.curve(cx - 2, cy, 7.2, 7.2, 0, 360, 28), s.mat((112, 62, 54)))
    s.line(s.curve(cx - 2, cy, 7.2, 7.2, 0, 360, 28), 0.8, s.mat((236, 190, 96)))
    for a in range(0, 360, 30): s.line(s.curve(cx - 2, cy, 5.6, 5.6, a, a + 6, 2), 0.9, s.mat((236, 190, 96)))
    s.line([(cx - 2, cy), (cx - 2, cy + 5.2)], 0.7, s.mat((246, 214, 130)))
    s.line([(cx - 2, cy), (cx + 1.4, cy - 1.8)], 0.7, s.mat((246, 214, 130)))
    s.glow(cx - 2, cy, 4, (255, 220, 140), 0.35)
    s.line([(x, y + 44), (x, y + 62)], 0.5)
    norway(s, x, y + 62, 6, 9)


def norway(s, x, y, h, w):
    s.rect(x, y - h, w, h, s.mat((206, 48, 58)))
    for a, b, c in ((0.26, 0.24, (248, 248, 248)), (0.32, 0.12, (36, 52, 112))):
        s.rect(x + w * a, y - h, w * b, h, s.mat(c))
        s.rect(x, y - h * (0.5 + b * 0.7), w, h * b * 1.4, s.mat(c))


def spire(s, x, y, w, h, top):
    """A tower of the castle with its slender copper spire."""
    s.block(x - w, 2 * w, h, y, STONE)
    for b in (0.35, 0.7): s.arch(x, y + h * b, w * 0.5, h * 0.14)
    s.rect(x - w - 1, y + h, 2 * w + 2, 1.4, s.mat(PLASTER))
    s.solid(x, y + h + 1.4, [(w * 1.05, 0), (w * 0.5, top * 0.22), (w * 0.46, top * 0.36), (w * 0.64, top * 0.38), (w * 0.2, top * 0.6), (0, top)], COPPER)
    s.line([(x, y + h + top), (x, y + h + top + 5)], 0.4, s.mat((232, 190, 96)))


def akershus(s, x, y):
    rnd = random.Random(7)
    s.poly([(x - 104, y), (x - 88, y + 11), (x - 40, y + 21), (x + 50, y + 21), (x + 86, y + 12), (x + 104, y)], s.land((104, 128, 84)))     # the headland
    s.trees(x - 96, x + 100, 8, 14, y + 3, seed=12, gap=8)
    s.poly([(x - 92, y + 4), (x - 92, y + 16), (x - 46, y + 16), (x - 46, y + 25), (x + 58, y + 25), (x + 58, y + 17), (x + 92, y + 17), (x + 92, y + 4)], s.mat(STONE))
    s.line([(x - 92, y + 16), (x - 46, y + 16), (x - 46, y + 25), (x + 58, y + 25), (x + 58, y + 17), (x + 92, y + 17)], 1.2, s.mat((206, 192, 170)))
    for a, w, b in ((-92, 46, 16), (-46, 104, 25), (58, 34, 17)): s.snowcap(x + a, w, y + b + 0.5)
    for _ in range(70): s.rect(x + rnd.uniform(-90, 88), y + rnd.uniform(5, 15), rnd.uniform(1.6, 3.6), 0.9, s.mat(rnd.choice(((150, 136, 122), (196, 180, 160)))))
    s.block(x - 40, 80, 27, y + 25, PLASTER, split=0.8)        # the castle's wings
    for i in range(10):
        for j in range(2): s.arch(x - 35 + i * 7.6, y + 29 + j * 11, 2.6, 5.6)
    s.roof([(x - 42, y + 52), (x - 34, y + 65), (x + 34, y + 65), (x + 42, y + 52)], SLATE)
    s.block(x + 40, 22, 20, y + 23, STONE)
    s.roof([(x + 38, y + 43), (x + 51, y + 54), (x + 64, y + 43)], (176, 88, 66))
    for a in (46, 55): s.arch(x + a, y + 28, 2.6, 6)
    spire(s, x - 24, y + 25, 6.4, 40, 34)
    spire(s, x + 26, y + 25, 6.4, 40, 34)
    s.solid(x - 72, y + 14, [(9, 0), (9, 15), (10, 15.6), (0, 27)], STONE)                 # round tower by the water
    s.line([(x + 78, y + 17), (x + 78, y + 40)], 0.5)
    norway(s, x + 78, y + 40, 6, 9)


def opera(s, x, y):
    """White marble that climbs out of the fjord, around a hall of glass."""
    white, shade = s.land(MARBLE), s.land((204, 214, 226), 0.6)
    s.block(x + 104, 74, 54, y + 6, (226, 230, 236), split=0.8)                            # fly tower
    for i in range(12): s.rect(x + 107 + i * 5.4, y + 10, 0.5, 48, shade)
    s.poly([(x + 44, y + 6), (x + 44, y + 21), (x + 60, y + 40), (x + 196, y + 34), (x + 182, y + 6)], (246, 206, 134) if s.night > 0.4 else s.mat(GLASS))
    if s.night > 0.4: s.poly([(x + 78, y + 6), (x + 78, y + 32), (x + 150, y + 30), (x + 150, y + 6)], s.mat((206, 138, 76)))   # the oak foyer
    for i in range(15): s.line([(x + 48 + i * 9.6, y + 6), (x + 52 + i * 9.7, y + 38)], 0.4, s.mat((232, 242, 246)))
    for a in (72, 104, 136): s.line([(x + a, y + 6), (x + a + 8, y + 36)], 1.3, white)
    s.poly([(x + 36, y + 21), (x + 57, y + 41), (x + 214, y + 34.4), (x + 214, y + 31), (x + 60, y + 36.6), (x + 44, y + 21)], white)
    s.poly([(x - 34, y - 9), (x + 20, y + 8), (x + 72, y + 9), (x + 262, y - 9)], shade)   # the plaza, down into the water
    s.poly([(x - 34, y - 9), (x + 52, y + 17), (x + 78, y + 15), (x + 40, y - 9)], white)
    s.poly([(x + 214, y + 34.4), (x + 214, y + 31), (x + 92, y - 1), (x + 60, y - 3), (x + 82, y + 3)], white)              # the long ramp
    for k in (0.25, 0.5, 0.75): s.line([(x - 34 + 74 * k, y - 9), (x + 52 + 26 * k, y + 17 - 2 * k)], 0.25, shade)
    s.crowd(14, x + 4, x + 200, 4, y + 3, seed=6)


def barcode(s, x, y):
    """Narrow towers with gaps between them, like the stripes of a barcode."""
    for dx, w, h, c in ((0, 17, 62, (70, 78, 92)), (21, 13, 78, (236, 238, 240)), (38, 20, 88, (98, 132, 150)), (62, 12, 70, (178, 100, 74)),
                        (78, 18, 96, (232, 234, 236)), (100, 14, 74, (84, 92, 106)), (118, 20, 90, (150, 182, 196)), (142, 14, 66, (240, 240, 238)), (160, 18, 80, (112, 118, 130))):
        s.block(x + dx, w, h, y, c)
        for j in range(int(h / 5) - 1):
            for i in range(int(w / 3.6)):
                lit = s.night > 0.4 and (i * 5 + j * 7 + dx) % 3 == 0
                s.rect(x + dx + 1.4 + i * 3.6, y + 4 + j * 5, 2, 2.8, (255, 218, 150) if lit else s.mat((74, 96, 118) if sum(c) > 420 else (150, 176, 194)))


def munch(s, x, y):
    """The Munch museum bows towards the city."""
    left, right = s.faces((176, 188, 196))
    s.poly([(x, y), (x, y + 72), (x - 13, y + 96), (x - 13, y + 102), (x + 20, y + 102), (x + 34, y + 72), (x + 34, y)], left)
    s.poly([(x + 26, y), (x + 26, y + 72), (x + 13, y + 102), (x + 20, y + 102), (x + 34, y + 72), (x + 34, y)], right)
    s.snowcap(x - 13, 33, y + 102)
    for j in range(17): s.line([(x, y + 4 + j * 4.2), (x + 34, y + 4 + j * 4.2)], 0.4, s.mat((220, 230, 236)))
    s.poly([(x - 1.4, y + 74), (x - 11.6, y + 94), (x + 19, y + 94), (x + 29, y + 74)], (255, 222, 158) if s.night > 0.4 else s.mat((94, 128, 150)))


def tall_ship(s, x, y, k):
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    s.poly(P((-1, 0.16), (-0.86, -0.06), (0.8, -0.06), (1, 0.2), (0.7, 0.1), (-0.8, 0.09)), s.mat((248, 248, 246)))
    s.line(P((-0.94, 0.05), (0.9, 0.06)), 0.03 * k, s.mat((62, 84, 122)))
    s.line(P((0.94, 0.17), (1.4, 0.34)), 0.022 * k, s.mat((206, 158, 96)))
    for m, h in ((-0.5, 0.96), (0.06, 1.12), (0.56, 1.02)):
        s.line(P((m, 0.08), (m, h)), 0.024 * k, s.mat((214, 170, 110)))
        for j, w in ((0.4, 0.23), (0.6, 0.18), (0.78, 0.13)): s.line(P((m - w, h * j), (m + w, h * j)), 0.03 * k, s.mat((240, 232, 212)))
        for a in (-0.25, 0.25): s.line(P((m, h * 0.95), (m + a, 0.1)), 0.006 * k)
    s.line(P((1.4, 0.34), (0.56, 1.0), (0.06, 1.1), (-0.5, 0.94), (-0.96, 0.16)), 0.006 * k)
    for i in range(10): s.glow(x + (-0.8 + i * 0.17) * k, y + 0.13 * k, 0.8)


def sailing_boat(s, x, y, k):
    s.poly([(x - k * 0.5, y + 1.2), (x - k * 0.36, y - 1.6), (x + k * 0.36, y - 1.6), (x + k * 0.54, y + 1.4)], s.mat((248, 248, 246)))
    s.line([(x, y), (x, y + k * 1.5)], 0.4)
    s.poly([(x - 0.6, y + 2.4), (x - 0.6, y + k * 1.44), (x - k * 0.46, y + 2.4)], s.mat((250, 250, 246)))
    s.poly([(x + 0.6, y + 2.4), (x + 0.6, y + k * 1.2), (x + k * 0.46, y + 2.4)], s.mat((222, 230, 238)))


def paint(s):
    s.depth(0.62)
    s.mountain(-60, 460, 118, seed=31, color=(84, 116, 104), rough=0.16, peak=0.36)
    s.mountain(330, 800, 82, seed=32, color=(88, 120, 110), rough=0.16, peak=0.5)
    s.mountain(640, 1080, 98, seed=33, color=(86, 118, 108), rough=0.16, peak=0.6)
    s.depth(0.4)
    s.mountain(-80, 330, 86, seed=34, color=(62, 100, 76), rough=0.12, peak=0.3)           # the forest of Nordmarka
    s.depth(0.22)
    holmenkollen(s, 38, 76, 1.0)
    s.depth(0.3)
    s.flats(0, 1000, 14, 32, seed=161, colors=FLATS)
    s.depth(0.16)
    s.flats(0, 118, 22, 40, seed=162, colors=FLATS)
    s.flats(270, 380, 22, 38, seed=163, colors=FLATS)
    s.flats(560, 640, 22, 36, seed=164, colors=FLATS)
    s.flats(940, 1000, 22, 36, seed=165, colors=FLATS)
    barcode(s, 646, 0)
    s.depth(0.08)
    s.trees(0, 640, 9, 16, 0, seed=3, gap=9)
    s.floodlight(0.6)
    s.depth(0.05)
    city_hall(s, 208, 1)
    akershus(s, 468, -4)
    munch(s, 900, 1)
    s.floodlight(0)
    s.depth(0.03)
    s.trees(96, 136, 9, 13, 0, seed=8, gap=8)
    s.trees(282, 356, 9, 13, 0, seed=9, gap=8)
    s.rect(0, -7, 372, 8, s.land((170, 160, 150)))
    s.rect(0, 0.6, 372, 1, s.land((212, 204, 194)))
    s.rect(566, -7, 434, 8, s.land((170, 160, 150)))
    s.poly([(364, -7), (372, 1), (566, 1), (574, -7)], s.land((128, 122, 116)))
    for x in list(range(10, 370, 26)) + [582, 606, 630, 960, 984]: s.lamp(x, 8, 0.6, 0.6)
    s.floodlight(0.6)
    opera(s, 640, 1)
    s.floodlight(0)
    s.river(-7, (70, 104, 128))
    s.surf(9)
    s.depth(0)
    tall_ship(s, 330, -14, 42)
    sailing_boat(s, 566, -24, 17)
    sailing_boat(s, 600, -18, 12)
    sailing_boat(s, 214, -22, 14)
    x, y, k = 780, -30, 56                                     # the ferry to the islands
    s.poly([(x - k * 0.5, y + 3), (x - k * 0.44, y - 2.8), (x + k * 0.44, y - 2.8), (x + k * 0.54, y + 4)], s.mat((248, 248, 246)))
    s.rect(x - k * 0.47, y - 0.8, k * 0.96, 1.4, s.mat((196, 52, 52)))
    s.block(x - k * 0.38, k * 0.7, 6.4, y + 3, (248, 248, 246), split=0.95)
    for i in range(10): s.rect(x - k * 0.35 + i * k * 0.066, y + 4.6, k * 0.046, 3, (255, 214, 140) if s.night > 0.5 else s.mat((70, 100, 130)))
    s.block(x + k * 0.08, k * 0.18, 4.4, y + 9.4, (248, 248, 246))
    if s.day > 0.2:
        for x, y, k in ((360, 98, 5), (380, 106, 4), (610, 100, 5)): s.gull(x, y, k)
    s.dim_bottom(-50, 0.58)
