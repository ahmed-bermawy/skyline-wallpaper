"""Jerusalem: the Dome of the Rock, Al-Aqsa Mosque, Damascus Gate and the Holy Sepulchre."""
import math, random

NAME, LAT, LON, TZ = "Jerusalem", 31.7683, 35.2137, "Asia/Jerusalem"
NAME_AR, METHOD = "القدس", "mwl"
ALIASES = ("al-quds", "quds")

STONE = (234, 214, 176)
WALL = (218, 194, 152)
MARBLE = (242, 234, 218)
TILE = (44, 108, 172)
GOLD = (240, 184, 58)
LEAD = (134, 142, 156)


def dome_of_the_rock(s, x, y):
    for dx in (-92, 92):                                       # free-standing arches at the stairs
        for i in range(5):
            s.rect(x + dx - 12 + i * 5.6, y - 5, 1.2, 13, s.mat(MARBLE))
            if i < 4: s.line(s.curve(x + dx - 8.6 + i * 5.6, y + 7, 2.4, 3, 0, 180, 8), 0.7, s.mat(MARBLE))
        s.rect(x + dx - 13, y + 10, 25, 2.4, s.mat(MARBLE))
    left, right = s.faces(TILE)
    lo, hi = s.faces(MARBLE)
    walls = ((-52, 26), (-26, 52), (26, 26))                   # three visible sides of the octagon
    for i, (a, w) in enumerate(walls):
        shade = (i == 2) if s.sun_left else (i == 0)
        s.rect(x + a, y, w, 14, hi if (shade == s.sun_left) else lo)
        s.rect(x + a, y + 14, w, 16, right if (shade == s.sun_left) else left)
        n = 5
        for k in range(n):
            cx = x + a + w * (k + 0.5) / n
            r = w / n * 0.36
            s.rect(cx - r, y + 5, 2 * r, 17, s.mat((224, 210, 180)))
            s.poly([(cx - r * 0.75, y + 6), (cx - r * 0.75, y + 16)] + s.curve(cx, y + 16, r * 0.75, 4, 180, 0, 8) + [(cx + r * 0.75, y + 6)],
                   (255, 206, 120) if s.night > 0.6 else s.mat((30, 72, 124)))
        for k in range(int(w / 2.2)):                          # tile pattern
            s.rect(x + a + 0.5 + k * 2.2, y + 23, 1, 1, s.mat((240, 206, 96)))
            s.rect(x + a + 1.4 + k * 2.2, y + 25, 1, 1, s.mat((120, 200, 196)))
    s.rect(x - 52.6, y + 27, 105.2, 2.4, s.mat((24, 66, 120)))    # the inscription band
    for k in range(48):
        s.line([(x - 51 + k * 2.15, y + 27.6), (x - 50.2 + k * 2.15, y + 28.8), (x - 49.6 + k * 2.15, y + 27.8)], 0.3, s.mat(MARBLE))
    s.rect(x - 53, y + 30, 106, 1.2, s.mat(MARBLE))
    s.rect(x - 6, y, 12, 17, s.mat(MARBLE))
    s.arch(x, y, 8, 15)
    s.block(x - 25, 50, 13, y + 31, TILE)                      # the drum
    for k in range(9):
        s.rect(x - 22.6 + k * 5.2, y + 33, 3, 8, (255, 206, 120) if s.night > 0.6 else s.mat((224, 210, 150)))
    s.rect(x - 26, y + 43.4, 52, 1.4, s.mat(GOLD))
    prof = [(25, 0), (26, 4), (25.8, 9), (24, 15), (20.4, 21), (15, 26.4), (8.4, 30.6), (3, 33), (0, 35.4)]
    s.solid(x, y + 44.6, prof, GOLD)
    side = -1 if s.sun_left else 1
    s.poly([(x + side * a * 0.72, y + 44.6 + b) for a, b in prof[1:7]] + [(x + side * a * 0.5, y + 44.6 + b) for a, b in prof[6:0:-1]], s.mat((255, 226, 138)))
    for a in (-0.8, -0.4, 0, 0.4, 0.8):
        s.line([(x + a * hw, y + 44.6 + b) for hw, b in prof], 0.25, s.mat((196, 138, 40)))
    s.line([(x, y + 79), (x, y + 87)], 0.8, s.mat(GOLD))
    s.line(s.curve(x, y + 89, 2.3, 2.3, -70, 250, 14), 0.8, s.mat(GOLD))


def al_aqsa(s, x, y):
    """The porch of seven arches, the long gable and the grey lead dome."""
    s.dome(x, y + 34, 16, 18, LEAD)
    s.block(x - 17, 34, 7, y + 28, STONE)
    for i in range(6):
        s.arch(x - 13.5 + i * 5.4, y + 29, 2.4, 5)
    s.block(x - 62, 124, 19, y, STONE, split=0.86)
    s.block(x - 22, 44, 27, y, STONE, split=0.8)
    s.poly([(x - 24, y + 27), (x, y + 33.4), (x + 24, y + 27)], s.mat(LEAD))
    for i in range(7):
        k = 1.35 if i == 3 else 1.0
        cx = x - 54 + i * 18
        s.arch(cx, y, 10 * k, 13.6 * k)
        s.line(s.curve(cx, y + 8 * k, 6 * k, 7 * k, 0, 180, 12), 0.8, s.mat(MARBLE))
    s.battlement(x - 62, 40, 1.6, y + 19, 1.2, STONE)
    s.battlement(x + 22, 40, 1.6, y + 19, 1.2, STONE)
    s.block(x + 70, 7, 40, y, STONE)                           # minaret
    s.rect(x + 68.6, y + 40, 9.8, 1.6, s.mat(MARBLE))
    s.block(x + 71, 5, 9, y + 41, STONE)
    s.dome(x + 73.5, y + 50, 3, 4, LEAD)
    s.glow(x + 73.5, y + 44, 1, (150, 255, 180))


def holy_sepulchre(s, x, y):
    s.block(x - 40, 80, 22, y, STONE, split=0.8)
    s.block(x - 46, 16, 42, y, STONE)                          # the cut-down bell tower
    for b in (12, 28):
        for dx in (-42, -36):
            s.arch(x + dx - 0.6, y + b, 3, 8)
    s.rect(x - 47, y + 42, 18, 1.4, s.mat(MARBLE))
    for dx in (-10, 4):
        s.arch(x + dx, y, 8, 14)
        s.arch(x + dx, y + 15, 5, 6)
    s.block(x - 20, 32, 6, y + 22, STONE)
    s.dome(x - 4, y + 28, 16.5, 14, LEAD, finial=False)        # the rotunda
    s.block(x + 20, 18, 8, y + 22, STONE)
    s.dome(x + 29, y + 30, 9, 9, (206, 188, 152), finial=False)
    for cx, b in ((x - 4, y + 42), (x + 29, y + 39)):
        s.line([(cx, b), (cx, b + 8)], 0.7, s.mat(GOLD))
        s.line([(cx - 2, b + 5.4), (cx + 2, b + 5.4)], 0.7, s.mat(GOLD))


def old_city(s, x0, x1, y, seed, lo, hi):
    """Stone houses with small domes and water tanks."""
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        w, h = rnd.uniform(9, 17), rnd.uniform(lo, hi)
        c = rnd.choice((STONE, (224, 202, 164), (240, 222, 188)))
        s.block(x, w, h, y, c, split=rnd.choice((0.6, 0.75)))
        if rnd.random() < 0.45: s.dome(x + w / 2, y + h, w * 0.32, w * 0.24, c, finial=False)
        for j in range(int(h / 6)):
            for i in range(int(w / 4.4)):
                if rnd.random() < 0.7: s.arch(x + 2.4 + i * 4.4, y + 2 + j * 6, 1.6, 3)
        x += w + rnd.choice((0, 0, 1))


def damascus_gate(s, x, y):
    s.floodlight(0.7)
    for dx in (-37, 21):                                       # flanking towers
        s.battlement(x + dx, 16, 31, y, 1.6, WALL)
        s.arch(x + dx + 8, y + 17, 2, 6)
    s.battlement(x - 21, 42, 33, y, 1.6, WALL, split=0.85)
    for i in range(5):                                         # the crown of pointed merlons
        k = 5 - abs(i - 2) * 1.2
        s.poly([(x - 14 + i * 7 - 2.2, y + 34), (x - 14 + i * 7, y + 35 + k), (x - 14 + i * 7 + 2.2, y + 34)], s.mat(WALL))
    s.poly([(x - 9, y), (x - 9, y + 13)] + s.curve(x, y + 13, 9, 11, 180, 0, 16) + [(x + 9, y)], s.mat((240, 224, 192)))
    s.arch(x, y, 12, 20)
    for dx in (-14.6, 14.6):
        s.arch(x + dx, y + 14, 2, 7)
    s.arch(x, y + 26, 2.4, 5)
    s.floodlight(0)


def olive(s, x, y, h):
    s.tree(x, h, y, (132, 146, 112))


def paint(s):
    s.depth(0.62)
    s.poly([(0, 0), (0, 24), (140, 34), (320, 40), (520, 36), (720, 44), (880, 34), (1000, 26), (1000, 0)], s.mat((190, 172, 138)))
    s.flats(0, 1000, 26, 48, seed=41, colors=(STONE, (224, 202, 164), (240, 222, 188)))
    s.depth(0.36)
    old_city(s, 0, 1000, 10, 42, 16, 34)
    s.block(716, 9, 74, 0, STONE)                              # a church tower on the skyline
    s.poly([(714.5, 74), (720.5, 90), (726.5, 74)], s.mat(LEAD))
    s.depth(0.22)
    old_city(s, 0, 370, 8, 43, 14, 30)
    old_city(s, 560, 1000, 8, 45, 10, 22)
    s.floodlight(0.5)
    s.depth(0.14)
    holy_sepulchre(s, 250, 24)
    s.floodlight(0)
    old_city(s, 170, 350, 6, 47, 10, 20)
    # the Haram: trees and terrace
    s.depth(0.08)
    s.rect(330, 6, 640, 16, s.mat((206, 184, 146)))
    s.trees(330, 960, 7, 12, 20, seed=8, gap=11)
    for x, h in ((372, 27), (384, 22), (586, 26), (598, 20), (664, 24)):
        s.cypress_tree(x, h, 20)
    s.floodlight(0.7)
    s.depth(0.03)
    dome_of_the_rock(s, 480, 26)
    s.rect(364, 18, 232, 8.4, s.mat(MARBLE))                   # its raised platform
    for j in range(5):
        s.rect(462 - j * 2, 24.6 - j * 1.6, 36 + j * 4, 0.7, s.mat((206, 192, 168)))
    al_aqsa(s, 760, 20)
    s.floodlight(0)
    # the walls of the Old City
    s.floodlight(0.45)
    s.battlement(-4, 1008, 19, -3, 2.0, WALL, split=0.96)
    rnd = random.Random(4)
    for j in range(1, 7):
        s.line([(0, -3 + j * 2.7), (1000, -3 + j * 2.7)], 0.18, s.mat((184, 158, 120)))
        for _ in range(60):
            s.rect(rnd.uniform(0, 1000), -3 + j * 2.7, rnd.uniform(2, 5), 1.5, s.mat(rnd.choice(((206, 178, 136), (230, 208, 170)))))
    for x in (300, 410, 540, 660, 800, 930):
        s.battlement(x, 20, 23, -4, 2.0, WALL, split=0.7)
        s.rect(x + 9.2, 8, 1.4, 5, s.mat((110, 88, 74)))
    s.floodlight(0)
    damascus_gate(s, 142, -4)
    # the slope below: terraces, olives and cypresses
    s.depth(0)
    s.ground(-3, s.bottom, (128, 118, 82), (196, 178, 128))
    for i, y in enumerate((-13, -26, -42)):
        s.line([(x, y + 2.4 * math.sin(x / 90 + i)) for x in range(0, 1001, 20)], 1.3 + i * 0.4, s.mat((222, 202, 160)))
    s.crowd(34, 152, 250, -5, -16, seed=6)
    rnd = random.Random(12)
    for _ in range(46):
        x, y = rnd.uniform(0, 1000), rnd.uniform(-44, -8)
        if not (74 < x < 250 and y > -32): olive(s, x, y, 9 - y * 0.14)
    for x, h, y in ((250, 26, -8), (262, 32, -10), (640, 28, -9), (652, 34, -11), (664, 26, -9), (900, 30, -10), (24, 30, -10), (12, 24, -8)):
        s.cypress_tree(x, h, y)
    s.dim_bottom(-30, 0.72)
