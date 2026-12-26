"""Amman: the Citadel with the Temple of Hercules, the Roman Theatre and King Abdullah I Mosque."""
import math, random

NAME, LAT, LON, TZ = "Amman", 31.9454, 35.9284, "Asia/Amman"
NAME_AR, METHOD = "عمّان", "jordan"

STONE = (240, 226, 198)
OLD = (232, 204, 156)
BLUE = (58, 140, 186)
HILL = (206, 178, 136)
HOUSES = ((240, 228, 204), (228, 212, 184), (246, 238, 220), (220, 200, 170))


def houses_on(s, hill, x0, x1, seed, rows=5, size=1.0):
    """Cubes of white stone climbing a hill, far rows first."""
    rnd = random.Random(seed)
    for row in range(rows, 0, -1):
        x = x0 + rnd.uniform(0, 8)
        while x < x1:
            w, h = rnd.uniform(9, 16) * size, rnd.uniform(9, 17) * size
            y = hill(x + w / 2) * row / rows - 5
            c = rnd.choice(HOUSES)
            s.block(x, w, h, y, c, split=rnd.choice((0.55, 0.7)))
            s.rect(x - 0.3, y + h, w + 0.6, 0.6, s.mat((252, 246, 232)))
            for j in range(int(h / 5)):
                for i in range(int(w / 4)):
                    lit = s.night > 0 and rnd.random() < 0.5
                    s.rect(x + 1.4 + i * 4, y + 2 + j * 4.6, 1.7, 2.3, (255, 208, 132, int(220 * s.night * (1 - s.haze))) if lit else s.mat((128, 116, 116)))
            if rnd.random() < 0.3: s.rect(x + w * 0.3, y + h, 2.4, 2, s.mat((206, 200, 196)))
            x += w + rnd.choice((0, 0, 1.5, 4))


def hercules(s, x, y):
    """The surviving columns of the temple and the stones around them."""
    s.rect(x - 40, y - 2, 84, 4, s.mat((214, 184, 138)))
    for i, h in ((0, 48), (1, 48), (2, 26), (3, 48), (4, 14), (5, 20)):
        cx = x - 28 + i * 12
        s.solid(cx, y + 2, [(3.4, 0), (3.4, 2), (2.5, 2.4), (2.1, h)], OLD)
        for j in range(1, int(h / 7)):
            s.line([(cx - 2.5, y + 2 + j * 7), (cx + 2.5, y + 2 + j * 7)], 0.3, s.mat((184, 148, 108)))
        if h > 40: s.solid(cx, y + 2 + h, [(2.2, 0), (3.9, 3.4), (3.9, 4.4)], OLD)
    s.block(x - 32.4, 20, 5, y + 54, OLD)                      # what is left of the architrave
    s.rect(x - 33, y + 59, 21, 1.4, s.mat((250, 230, 190)))
    s.poly([(x + 48, y), (x + 50, y + 5), (x + 58, y + 6), (x + 62, y)], s.mat(OLD))


def umayyad_palace(s, x, y):
    s.block(x - 20, 40, 15, y, OLD)
    for i in range(4):
        s.arch(x - 14 + i * 9.4, y + 1, 5, 10)
    s.block(x - 11, 22, 5, y + 15, OLD)
    s.dome(x, y + 20, 12, 9, LEAD_DOME, finial=False)


LEAD_DOME = (124, 130, 140)


def theatre(s, x, y):
    """The Roman Theatre: three tiers of steep seats cut into the hill, stage and colonnade in front."""
    s.poly(s.curve(x, y, 124, 74, 0, 180, 40), s.mat((192, 160, 116)))
    seat, riser = s.mat((236, 212, 168)), s.mat((176, 146, 112))
    left = s.faces((232, 208, 164))[0]
    for i in range(27):
        rx, ry = 116 - i * 3.3, 68 - i * 2.0
        s.poly(s.curve(x, y, rx, ry, 0, 180, 40), riser if i % 9 == 0 else (left if i % 2 else seat))
        s.line(s.curve(x, y, rx, ry, 0, 180, 40), 0.35, riser)
    shade = (28, 30, 66, 52)                                   # the half turned from the sun
    s.poly(s.curve(x, y, 116, 68, 0, 90, 20) + [(x, y)] if not s.sun_left else s.curve(x, y, 116, 68, 90, 180, 20) + [(x, y)], shade)
    for a in range(18, 170, 18):                               # stairways
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line([(x + 30 * c, y + 16 * d), (x + 116 * c, y + 68 * d)], 0.8, s.mat((250, 234, 200)))
    s.poly(s.curve(x, y, 29, 15, 0, 180, 24), s.mat((222, 196, 150)))
    s.rect(x - 9, y + 60, 18, 9, s.mat((206, 176, 130)))       # the niche at the top
    s.arch(x, y + 60, 6, 7)
    s.block(x - 96, 192, 6, y - 3, OLD, split=0.9)             # stage building
    for i in range(20):
        s.arch(x - 90 + i * 9.4, y - 3, 3.6, 5)
    for i in range(13):                                        # the forum colonnade
        cx = x - 128 + i * 9
        s.solid(cx, y - 8, [(1.5, 0), (1.1, 1), (1, 17), (1.7, 18.4)], OLD)
    s.rect(x - 130, y + 10.4, 74, 2, s.mat((246, 224, 180)))


def king_abdullah_mosque(s, x, y):
    for dx in (-62, 66):
        s.block(x + dx - 3.4, 6.8, 44, y, STONE)
        s.solid(x + dx, y + 44, [(5.4, 0), (5.4, 2), (3, 2.4), (2.8, 15), (4.6, 17), (4.6, 19), (2.2, 19.4), (2.2, 26), (2.8, 28), (0, 37)], STONE)
        s.arch(x + dx, y + 24, 2.6, 9)
        for b in (45, 62):
            s.glow(x + dx, y + b, 1, (150, 255, 180))
    s.block(x - 50, 100, 19, y, STONE, split=0.85)
    for i in range(9):
        s.arch(x - 44 + i * 11, y + 2, 6, 14)
    s.rect(x - 51, y + 19, 102, 1.6, s.mat((252, 246, 232)))
    s.block(x - 38, 76, 6, y + 20, STONE)
    for i in range(10):
        s.arch(x - 34 + i * 7.6, y + 20.6, 3, 4.6)
    prof = [(37 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a))) for a in range(0, 91, 6)]
    s.solid(x, y + 26, prof, BLUE)
    for j in range(1, 8):                                      # mosaic rings, pale and dark
        a = math.radians(j * 11)
        s.line([(x - 37 * math.cos(a), y + 26 + 30 * math.sin(a)), (x + 37 * math.cos(a), y + 26 + 30 * math.sin(a))], 0.7, s.mat((150, 206, 220) if j % 2 else (30, 92, 146)))
    for k in range(-5, 6):
        s.line([(x + 37 * math.cos(math.radians(a)) * k / 5.6, y + 26 + 30 * math.sin(math.radians(a))) for a in range(0, 88, 8)], 0.25, s.mat((24, 80, 132)))
    s.line([(x, y + 56), (x, y + 64)], 0.8, s.mat((226, 178, 74)))
    s.line(s.curve(x, y + 66, 2, 2, 120, 420, 12), 0.7, s.mat((226, 178, 74)))


def paint(s):
    s.depth(0.6)
    far = lambda x: 44 + 12 * math.sin(x / 130) + 8 * math.sin(x / 57 + 1)
    s.poly([(0, 0)] + [(x, far(x)) for x in range(0, 1001, 10)] + [(1000, 0)], s.land(HILL))
    houses_on(s, far, 0, 1000, 3, 5)
    s.depth(0.26)                                              # Jabal al-Qal'a, the Citadel hill
    hill = lambda x: 72 * max(0.0, 1 - abs((x - 285) / 330) ** 2.6)
    s.poly([(0, 0)] + [(x, hill(x)) for x in range(0, 621, 10)] + [(620, 0)], s.land(HILL))
    s.depth(0.18)
    s.battlement(196, 170, 9, 62, 1.6, OLD, split=0.9)
    s.floodlight(0.7)
    s.depth(0.08)
    hercules(s, 250, 70)
    umayyad_palace(s, 362, 66)
    s.floodlight(0)
    for x, h in ((190, 20), (200, 15), (322, 18), (394, 17)):
        s.cypress_tree(x, h, hill(x) - 3)
    s.depth(0.14)
    houses_on(s, lambda x: hill(x) - 14, 0, 560, 9, 4)
    s.depth(0.12)                                              # the slope the theatre is cut into
    slope = lambda x: 78 * max(0.0, 1 - abs((x - 556) / 190) ** 2.6)
    s.poly([(366, -6)] + [(x, slope(x)) for x in range(366, 747, 10)] + [(746, -6)], s.land(HILL))
    houses_on(s, slope, 420, 692, 17, 4)
    s.depth(0.1)
    east = lambda x: 40 * max(0.0, 1 - abs((x - 850) / 250) ** 2.6)
    s.poly([(600, 0)] + [(x, east(x)) for x in range(600, 1001, 10)] + [(1000, 0)], s.land(HILL))
    houses_on(s, lambda x: east(x) + 6, 660, 1000, 14, 4)
    s.trees(740, 960, 8, 13, 24, seed=5, gap=9)
    s.floodlight(0.6)
    s.depth(0.03)
    king_abdullah_mosque(s, 846, 22)
    s.floodlight(0)
    houses_on(s, lambda x: 12, 0, 400, 21, 2)
    houses_on(s, lambda x: 10, 692, 1000, 22, 2)
    s.floodlight(0.65)
    theatre(s, 556, -2)
    s.floodlight(0)
    s.rect(0, -7, 1000, 9, s.land((214, 194, 160)))
    s.depth(0)
    s.plaza(556, (214, 194, 160), (130, 108, 92), joints=36, y0=-6)
    s.trees(0, 410, 9, 14, -8, seed=9, gap=12)
    s.trees(704, 1000, 9, 14, -8, seed=10, gap=12)
    for x, h in ((420, 26), (432, 21), (688, 25), (676, 20), (40, 28), (950, 27)):
        s.cypress_tree(x, h, -9)
    for x in range(30, 1000, 62):
        s.lamp(x, 13, -14, 0.8)
    s.crowd(56, 300, 860, -11, -38, seed=7)
    s.dim_bottom(-30, 0.7)
