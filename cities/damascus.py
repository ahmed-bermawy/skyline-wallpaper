"""Damascus: the Umayyad Mosque under Mount Qasioun, the Sword of Damascus and Souq al-Hamidiyah."""
import math, random

NAME, LAT, LON, TZ = "Damascus", 33.5138, 36.2765, "Asia/Damascus"
NAME_AR, METHOD = "دمشق", "egypt"
ALIASES = ("dimashq", "sham")

STONE = (232, 212, 176)
PALE = (244, 230, 202)
LEAD = (138, 148, 164)
MOSAIC = (96, 140, 92)
GOLD = (226, 180, 82)
HILL = (190, 156, 122)


def square_minaret(s, x, h, w, y=0):
    """Syrian minaret: a square tower, a balcony, a slimmer lantern and a bulb."""
    s.block(x - w, 2 * w, h * 0.62, y, STONE)
    for k in (0.16, 0.36, 0.5):
        s.arch(x, y + h * k, w * 0.7, h * 0.09)
        s.rect(x - w, y + h * (k - 0.03), 2 * w, 0.7, s.mat((206, 178, 138)))
    s.rect(x - w * 1.35, y + h * 0.62, w * 2.7, 1.6, s.mat(PALE))
    s.rect(x - w * 1.35, y + h * 0.66, w * 2.7, 0.5, s.mat(PALE))
    s.block(x - w * 0.66, w * 1.32, h * 0.18, y + h * 0.63, STONE)
    s.arch(x, y + h * 0.66, w * 0.5, h * 0.1)
    s.rect(x - w * 0.95, y + h * 0.81, w * 1.9, 1.2, s.mat(PALE))
    s.solid(x, y + h * 0.82, [(w * 0.42, 0), (w * 0.4, h * 0.07), (w * 0.6, h * 0.09), (w * 0.4, h * 0.13), (0, h * 0.19)], LEAD)
    s.line([(x, y + h), (x, y + h * 1.06)], 0.5, s.mat(GOLD))
    s.glow(x, y + h * 0.64, 1.2, (150, 255, 180))
    s.glow(x, y + h * 0.82, 1, (150, 255, 180))


def umayyad_mosque(s, x):
    square_minaret(s, x - 150, 114, 7)                         # Jesus, the western one, and the Bride
    square_minaret(s, x + 152, 98, 6.4)
    square_minaret(s, x + 34, 106, 6)
    s.block(x - 146, 294, 27, 0, STONE, split=0.9)             # two storeys of arches round the court
    for side in (-1, 1):
        for i in range(8):
            cx = x + side * (38 + i * 14.4)
            s.arch(cx, 0, 9.4, 15)
            for d in (-3.2, 3.2):
                s.arch(cx + d, 17.6, 3.6, 6.4)
            s.rect(cx + 6.2, 0, 1.4, 13, s.mat(PALE))
    s.rect(x - 147, 15.6, 296, 0.9, s.mat((206, 178, 138)))
    s.rect(x - 148, 27, 298, 1.4, s.mat(PALE))
    s.poly([(x - 148, 28.4), (x - 138, 40), (x + 140, 40), (x + 150, 28.4)], s.mat(LEAD))  # lead roof
    for i in range(30):
        s.line([(x - 143 + i * 10, 28.4), (x - 134 + i * 9.4, 40)], 0.25, s.mat((112, 122, 140)))
    s.block(x - 29, 58, 40, 0, STONE, split=0.85)              # the gabled transept with its gold mosaics
    s.poly([(x - 31, 40), (x, 57), (x + 31, 40)], s.mat(PALE))
    s.poly([(x - 25, 41), (x, 54), (x + 25, 41)], s.mat(MOSAIC))
    s.poly([(x - 24, 29)] + s.curve(x, 29, 21, 11, 180, 0, 20) + [(x + 24, 29), (x + 24, 40), (x - 24, 40)], s.mat(MOSAIC))
    rnd = random.Random(6)
    for _ in range(46):                                        # trees and palaces in gold tesserae
        px = x + rnd.uniform(-20, 20)
        py = rnd.uniform(36.4, 41 + 12 * (1 - abs(px - x) / 24))
        s.rect(px, py, rnd.uniform(0.8, 1.6), rnd.uniform(1, 2.6), s.mat(rnd.choice((GOLD, (240, 214, 130), (54, 104, 82)))))
    for dx, w, h in ((0, 13, 24), (-17, 9, 19), (17, 9, 19)):
        s.arch(x + dx, 0, w, h)
        s.line(s.curve(x + dx, h * 0.6, w * 0.58, h * 0.44, 0, 180, 12), 0.8, s.mat(PALE))
    for dx in (-8.6, 8.6):
        s.arch(x + dx, 27, 4, 7)
    s.arch(x, 27, 5, 8.6)
    s.line([(x - 31, 40), (x, 57), (x + 31, 40)], 1.2, s.mat(PALE))
    s.block(x - 17, 34, 11, 52, STONE)                         # the Dome of the Eagle
    for i in range(6):
        s.arch(x - 13.6 + i * 5.4, 54, 2.6, 6.6)
    s.dome(x, 63, 17, 19, LEAD, pointed=True)
    s.ribs(x, 63, 17, 19, (106, 116, 134))
    # the Dome of the Treasury on its eight columns
    tx = x + 92
    for d in (-9, -4.6, 0, 4.6, 9):
        s.rect(tx + d - 0.6, -6, 1.2, 13, s.mat(PALE))
    s.block(tx - 11, 22, 12, 7, (122, 150, 96))
    for i in range(9):
        s.rect(tx - 9.6 + i * 2.2, 9 + (i % 3) * 2, 1, 4, s.mat(GOLD))
    s.dome(tx, 19, 11.5, 7, LEAD)


def sword(s, x, y):
    """The Sword of Damascus: a tall blade of stained glass over the fountains of Umayyad Square."""
    s.poly([(x - 17, y), (x - 13, y + 9), (x + 13, y + 9), (x + 17, y)], s.mat((206, 190, 168)))
    blade = [(x - 8, y + 9), (x - 7, y + 26), (x - 3.6, y + 54), (x - 1, y + 82), (x + 1.4, y + 104), (x + 3.4, y + 82), (x + 5, y + 54), (x + 7.4, y + 26), (x + 8, y + 9)]
    s.poly(blade, s.mat((196, 200, 208)))
    rnd = random.Random(2)
    for j in range(22):                                        # panes of coloured glass
        t = j / 22
        w = 6.4 * (1 - t) ** 0.72
        for k in range(3):
            c = rnd.choice(((196, 60, 58), (64, 118, 170), (232, 176, 72), (74, 148, 112), (238, 232, 214)))
            if s.night > 0.5: c = tuple(min(255, int(v * 1.15)) for v in c)
            s.rect(x + 0.6 * t - w + k * w * 0.68, y + 11 + j * 3.9, w * 0.6, 3.3, c if s.night > 0.5 else s.mat(c))
    s.line(blade, 0.7, s.mat((226, 228, 232)))
    for dx in (-52, -38, -25, 25, 38, 52):                     # fountains
        h = 30 - abs(dx) * 0.28
        for k in range(-3, 4):
            s.line([(x + dx, y - 2), (x + dx + k * 1.1, y - 2 + h * (1 - abs(k) * 0.08)), (x + dx + k * 2.8, y - 2 + h * 0.4), (x + dx + k * 3.4, y - 3)], 0.45, s.mat((236, 246, 252)) + (150,))
    s.poly(s.curve(x, y - 3, 66, 5, 0, 360, 40), s.mat((206, 190, 168)))
    s.poly(s.curve(x, y - 2.4, 62, 4, 0, 360, 40), s.mat((92, 156, 182)))
    for dx in (-52, -25, 25, 52):
        s.glow(x + dx, y - 1, 1.4, (140, 200, 255))


def hamidiyah(s, x, y):
    """The souq's iron vault, with the Roman columns of the Temple of Jupiter before it."""
    s.block(x - 48, 96, 27, y, STONE, split=0.85)
    for i in range(7):
        s.arch(x - 41 + i * 13.6, y + 16, 5, 8)
        if not 1 < i < 5: s.arch(x - 41 + i * 13.6, y, 8, 12)
    s.rect(x - 49, y + 27, 98, 1.4, s.mat(PALE))
    s.poly([(x - 21, y), (x - 21, y + 22)] + s.curve(x, y + 22, 21, 19, 180, 0, 24) + [(x + 21, y)], s.mat((112, 104, 112)))
    s.poly([(x - 17, y), (x - 17, y + 22)] + s.curve(x, y + 22, 17, 15, 180, 0, 24) + [(x + 17, y)], s.mat((62, 54, 66)))
    for a in range(0, 181, 20):                                # ribs of the vault
        s.line([(x + 17 * math.cos(math.radians(a)), y + 22 + 15 * math.sin(math.radians(a))), (x, y + 20)], 0.4, s.mat((150, 142, 150)))
    rnd = random.Random(3)
    for _ in range(26):                                        # light through the bullet holes
        a, r = rnd.uniform(0.2, 2.9), rnd.uniform(0.3, 0.95)
        s.rect(x + 17 * r * math.cos(a), y + 22 + 15 * r * math.sin(a), 0.6, 0.6, (255, 236, 180))
    for i in range(5):
        s.glow(x, y + 4 + i * 3.6, 1.3 - i * 0.16)
    for dx, h in ((-62, 44), (-50, 44), (-38, 34), (40, 44), (52, 44), (64, 26)):
        s.solid(x + dx, y - 5, [(3.2, 0), (3.2, 2), (2.3, 2.4), (2, h)], PALE)
        if h > 40: s.solid(x + dx, y - 5 + h, [(2.1, 0), (3.7, 3.4), (3.7, 4.6)], PALE)
    for a in (-65, 37):
        s.block(x + a, 18, 5, y + 43.4, PALE)
        s.poly([(x + a - 1, y + 48.4), (x + a + 9, y + 55), (x + a + 19, y + 48.4)], s.mat(PALE))


def paint(s):
    s.depth(0.56)
    s.mountain(-140, 1140, 104, seed=61, color=HILL, peak=0.46, rough=0.26)
    s.depth(0.48)                                              # houses climbing Qasioun
    rnd = random.Random(8)
    for y in range(44, 4, -6):
        x = 90 + y * 4.4
        while x < 940 - y * 4.6:
            w = rnd.uniform(6, 11)
            s.block(x, w, rnd.uniform(5, 9), y, rnd.choice((STONE, PALE, (222, 196, 160))))
            if s.night and rnd.random() < 0.6: s.rect(x + w * 0.4, y + 2.4, 1.3, 1.5, (255, 208, 132, int(150 * s.night)))
            x += w + rnd.choice((0, 1, 4))
    s.line([(330, 58), (420, 66), (520, 62), (600, 72), (690, 66)], 0.6, s.mat((226, 200, 166)))
    for i in range(24):
        s.glow(330 + i * 15.6, 60 + 6 * math.sin(i / 3), 0.6)
    s.line([(476, 100), (476, 116)], 0.6)                      # the mast on the summit
    s.glow(476, 116, 0.8, (255, 90, 80))
    s.depth(0.34)
    s.flats(0, 1000, 12, 28, seed=62, colors=(STONE, PALE, (222, 196, 160), (210, 186, 160)))
    s.depth(0.14)
    s.trees(0, 1000, 8, 13, 0, seed=9, gap=9)
    for x in (276, 286, 698, 708, 718):
        s.cypress_tree(x, 30)
    s.depth(0.05)
    s.floodlight(0.65)
    umayyad_mosque(s, 484)
    s.floodlight(0)
    s.depth(0)
    s.plaza(484, (236, 222, 198), (156, 138, 132), joints=36, y0=0)
    s.floodlight(0.6)
    sword(s, 150, -4)
    hamidiyah(s, 826, -5)
    s.floodlight(0)
    for x, h, y in ((52, 25, -8), (232, 27, -8), (246, 21, -9), (916, 28, -9), (934, 23, -10), (984, 26, -9)):
        s.date_palm(x, h, y)
    s.crowd(80, 250, 960, -7, -40, seed=11, colors=((66, 68, 98), (60, 58, 74), (126, 152, 176), (150, 92, 84), (236, 230, 220)))
    rnd = random.Random(5)
    for _ in range(40):                                        # pigeons in the court
        x, y = rnd.gauss(430, 60), rnd.uniform(-22, -9)
        s.poly([(x - 0.9, y), (x, y + 0.9), (x + 1.2, y + 0.5), (x + 0.4, y - 0.2)], s.mat((110, 116, 136)))
    s.dim_bottom(-30, 0.7)
