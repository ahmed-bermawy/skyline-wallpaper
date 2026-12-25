"""Sanaa: the tower houses of the old city, Bab al-Yemen and Al Saleh Mosque."""
import random

NAME, LAT, LON, TZ = "Sanaa", 15.3694, 44.191, "Asia/Aden"
NAME_AR, METHOD = "صنعاء", "makkah"
ALIASES = ("sana'a",)

BRICK = (190, 122, 78)
CLAY = (172, 108, 74)
STONE = (150, 122, 104)
GYPSUM = (252, 244, 228)
MOSQUE = (240, 222, 188)
QAMARIYA = ((226, 84, 70), (84, 160, 206), (246, 196, 82), (96, 176, 120))


def house(s, x, w, h, y, rnd):
    """Tower house: stone below, baked brick above, white gypsum bands and coloured fanlights."""
    c = rnd.choice((BRICK, CLAY, (202, 138, 92)))
    split = rnd.choice((0.6, 0.72, 0.8))
    s.block(x, w, h, y, c, split=split)
    s.block(x, w, h * 0.2, y, STONE, split=split)
    trim = s.mat(GYPSUM)
    for i in range(3):                                         # small slits in the stone storey
        s.rect(x + w * (0.2 + 0.28 * i), y + h * 0.1, 0.8, 1.8, s.mat((84, 68, 66)))
    b, n = y + h * 0.24, max(2, int(w / 6.4))
    while b < y + h - 7:
        s.rect(x, b - 1.5, w, 0.7, trim)
        for i in range(int(w / 2)):                            # zigzag frieze under each floor
            s.line([(x + i * 2, b - 0.8), (x + i * 2 + 1, b + 0.2), (x + i * 2 + 2, b - 0.8)], 0.25, trim)
        for i in range(n):
            cx = x + w * (i + 0.5) / n
            s.rect(cx - 1.9, b + 0.6, 3.8, 4, trim)
            s.arch(cx, b + 1, 2.6, 3.2)
            s.poly(s.curve(cx, b + 4.8, 2, 2.2, 0, 180, 8), trim)
            pane = rnd.choice(QAMARIYA)
            s.poly(s.curve(cx, b + 4.9, 1.3, 1.5, 0, 180, 6), pane + (255,) if s.night > 0.5 else s.mat(pane))
        b += 9
    s.rect(x - 0.3, y + h, w + 0.6, 1.3, trim)                 # whitewashed parapet
    for i in range(int(w / 2.6)):
        s.rect(x + 0.3 + i * 2.6, y + h + 1.3, 1.2, 1.3, trim)
    if rnd.random() < 0.45:                                    # mafraj, the sitting room on the roof
        k = w * 0.5
        s.block(x + w * 0.25, k, 8, y + h, c)
        s.poly(s.curve(x + w * 0.5, y + h + 2.6, k * 0.32, 3.4, 0, 180, 10), trim)
        s.poly(s.curve(x + w * 0.5, y + h + 2.8, k * 0.22, 2.4, 0, 180, 8), pane + (255,) if s.night > 0.5 else s.mat(pane))
        s.rect(x + w * 0.25, y + h + 8, k, 1, trim)


def saleh_mosque(s, x):
    """Al Saleh Mosque: a big dome among smaller ones and six tall minarets."""
    for dx in (-80, -66, -36, 40, 70, 84):
        h = 78 if abs(dx) < 50 else 98
        s.block(x + dx - 3, 6, h * 0.4, 0, MOSQUE)
        s.solid(x + dx, h * 0.4, [(4, 0), (4, 1.8), (2.4, 2), (2.3, h * 0.2), (3.6, h * 0.22), (3.6, h * 0.24), (1.9, h * 0.25), (1.8, h * 0.4), (2.6, h * 0.42), (0, h * 0.54)], MOSQUE)
        for k in range(4):
            s.rect(x + dx - 2.4, h * (0.44 + k * 0.035), 4.8, 0.6, s.mat((186, 120, 84)))
        s.glow(x + dx, h * 0.42, 0.8)
        s.glow(x + dx, h * 0.64, 0.8)
    s.block(x - 62, 126, 21, 0, MOSQUE, split=0.85)
    for i in range(13):
        s.arch(x - 57 + i * 9.6, 1, 5, 15)
    s.rect(x - 63, 17.6, 128, 0.9, s.mat((186, 120, 84)))
    s.rect(x - 63, 21, 128, 1.2, s.mat(GYPSUM))
    for dx in (-42, -22, 24, 44):
        s.dome(x + dx, 22, 8.6, 9, (236, 214, 172), pointed=True)
    s.block(x - 13, 28, 9, 22, MOSQUE)
    s.dome(x + 1, 31, 14, 17, (236, 214, 172), pointed=True)


def bab_al_yemen(s, x, y):
    """The arched gate between its two round bastions, and the city wall."""
    s.block(0, 1000, 13, y, (184, 142, 104), split=0.94)
    line = s.mat((150, 112, 84))
    for j in range(1, 4):
        s.line([(0, y + j * 3.4), (1000, y + j * 3.4)], 0.2, line)
    for i in range(167):
        s.rect(i * 6, y + 13, 3.4, 1.7, s.mat((192, 150, 110)))
    s.floodlight(0.7)
    s.block(x - 27, 54, 34, y, STONE, split=0.8)
    for dx in (-44, 44):
        s.solid(x + dx, y, [(17, 0), (15.6, 12), (14.8, 26)], (206, 150, 104))
        for j in (17, 22):
            s.line([(x + dx - 15, y + j), (x + dx + 15, y + j)], 0.7, s.mat(GYPSUM))
        for i in range(8):
            s.rect(x + dx - 14 + i * 3.7, y + 26, 2.1, 2.2, s.mat((214, 164, 118)))
    pale = s.mat((224, 204, 178))
    s.rect(x - 28, y + 28, 56, 1.4, pale)
    s.rect(x - 28, y + 33.6, 56, 1.6, pale)
    for i in range(9):
        s.arch(x - 23 + i * 5.8, y + 29.6, 2.6, 3.6)
    s.poly([(x - 13, y), (x - 13, y + 14)] + s.curve(x, y + 14, 13, 12.6, 180, 0, 24) + [(x + 13, y)], pale)
    s.poly([(x - 10, y), (x - 10, y + 14)] + s.curve(x, y + 14, 10, 9.6, 180, 0, 24) + [(x + 10, y)], s.mat((94, 72, 66)))
    s.glow(x, y + 15, 3)
    for dx in (-19.5, 19.5):
        s.arch(x + dx, y, 7, 16)
        s.arch(x + dx, y + 18, 4, 8)
    s.floodlight(0)


def paint(s):
    s.depth(0.6)
    s.mountain(-80, 620, 92, seed=131, color=(164, 128, 108), peak=0.35, rough=0.5)
    s.mountain(380, 1090, 78, seed=139, color=(164, 128, 108), peak=0.62, rough=0.5)
    s.depth(0.42)
    s.flats(0, 1000, 10, 24, seed=60, colors=((206, 166, 130), (190, 140, 106), (222, 194, 162)))
    s.floodlight(0.6)
    s.depth(0.2)
    saleh_mosque(s, 142)
    s.floodlight(0.22)
    rnd = random.Random(14)
    for haze, lo, hi, x0, x1, y in ((0.26, 58, 92, 262, 990, 0), (0.1, 38, 66, 270, 1000, 0), (0.03, 22, 42, 232, 1000, 2)):
        s.depth(haze)
        x = x0
        while x < x1:
            w = rnd.uniform(15, 25)
            if not (haze < 0.05 and 552 < x + w and x < 664): house(s, x, w, rnd.uniform(lo, hi), y, rnd)
            x += w + rnd.choice((0, 0, 1.5, 6 if haze > 0.05 else 16))
    s.depth(0.04)
    for x, h in ((452, 78), (842, 84)):                        # brick minarets of the old mosques
        s.solid(x, 0, [(5, 0), (4.6, h * 0.62), (6.4, h * 0.64), (6.4, h * 0.67), (3.4, h * 0.68), (3.2, h * 0.84), (4, h * 0.86), (0, h)], (222, 186, 146))
        for k in range(9):
            s.line([(x - 4.8, h * 0.1 + k * h * 0.056), (x, h * 0.13 + k * h * 0.056), (x + 4.8, h * 0.1 + k * h * 0.056)], 0.5, s.mat(GYPSUM))
        s.glow(x, h * 0.7, 1)
    s.floodlight(0)
    s.trees(0, 260, 7, 12, 0, seed=4, gap=9)
    s.depth(0)
    bab_al_yemen(s, 608, -3)
    s.plaza(608, (206, 172, 136), (138, 104, 88), joints=38, y0=-3)
    s.crowd(110, 380, 860, -5, -34, seed=5, colors=((248, 246, 240), (60, 58, 74), (160, 60, 60), (90, 110, 130), (206, 176, 140)))
    for x, c in ((408, (62, 118, 146)), (446, (196, 70, 62)), (742, (222, 160, 62)), (786, (92, 138, 88))):    # market umbrellas
        s.poly([(x - 9, -3), (x, 2), (x + 9, -3)], s.mat(c))
        s.line([(x, 0), (x, -11)], 0.5, s.mat((110, 84, 70)))
        s.rect(x - 7, -11, 14, 4, s.mat((150, 104, 72)))
    s.dim_bottom(-28, 0.7)
