"""Casablanca: the Hassan II Mosque on the Atlantic, the white city and the Twin Center."""
import random

NAME, LAT, LON, TZ = "Casablanca", 33.5731, -7.5898, "Africa/Casablanca"
NAME_AR, METHOD = "الدار البيضاء", "morocco"
ALIASES = ("casa",)

STONE = (236, 216, 180)
TILE = (40, 140, 112)
WHITE = (248, 244, 234)
SEA = (28, 104, 138)


def minaret(s, x, y):
    """The 210-metre square minaret, its green faience and copper globes."""
    w, h = 15, 122
    s.block(x - w, 2 * w, h, y, STONE, split=0.62)
    f = 0.62 if s.sun_left else 0.38
    faces = ((x - w, 2 * w * f), (x - w + 2 * w * f, 2 * w * (1 - f)))
    line = s.mat((204, 176, 136))
    for a, b in faces:
        s.rect(a + b * 0.14, y + 6, b * 0.72, 20, s.mat((222, 198, 158)))
        s.arch(a + b / 2, y + 8, b * 0.4, 15)
        for k in (0.16, 0.5, 0.84):                           # tall blind arches
            s.arch(a + b * k, y + 34, b * 0.24, 26, s.mat((214, 186, 146)))
            s.arch(a + b * k, y + 36, b * 0.12, 18)
        for j in range(8):                                     # the sebka net of interlaced arches
            for i in range(4):
                cx, cy = a + b * (0.17 + i * 0.22), y + 66 + j * 4.4
                s.line([(cx - b * 0.1, cy), (cx, cy + 4.2), (cx + b * 0.1, cy)], 0.45, line)
        s.rect(a + b * 0.05, y + 104, b * 0.9, 13, s.mat(TILE))
        for i in range(5):
            for j in range(3):
                cx, cy = a + b * (0.14 + i * 0.18), y + 106 + j * 4
                s.poly([(cx - 0.9, cy), (cx, cy + 1.6), (cx + 0.9, cy), (cx, cy - 1.6)], s.mat((216, 238, 220)))
    s.rect(x - w - 0.8, y + 29, 2 * w + 1.6, 1.4, s.mat(WHITE))
    s.rect(x - w - 0.8, y + 63, 2 * w + 1.6, 1.4, s.mat(WHITE))
    s.rect(x - w - 0.8, y + 119, 2 * w + 1.6, 3, s.mat(WHITE))
    for i in range(8):
        s.poly([(x - w + i * 4.2, y + 122), (x - w + i * 4.2 + 1.2, y + 126), (x - w + i * 4.2 + 2.4, y + 122)], s.mat(STONE))
    s.block(x - 7.5, 15, 20, y + 122, STONE, split=0.62)       # the lantern
    s.arch(x - 2, y + 125, 4.6, 11)
    s.rect(x - 7.5, y + 137, 15, 4, s.mat(TILE))
    for i in range(4):
        s.poly([(x - 7.4 + i * 4.2, y + 142), (x - 6.4 + i * 4.2, y + 145), (x - 5.4 + i * 4.2, y + 142)], s.mat(STONE))
    s.poly([(x - 6, y + 142), (x, y + 149), (x + 6, y + 142)], s.mat(TILE))
    gold = s.mat((230, 178, 74))
    for b, r in ((151, 2.3), (155.4, 1.7), (158.6, 1.1)):
        s.poly(s.curve(x, y + b, r, r, 0, 360, 14), gold)
    s.glow(x, y + 147, 2.2, (170, 255, 200))


def prayer_hall(s, x, y):
    """The hall with its green sliding roof, over the water."""
    s.block(x, 214, 30, y, STONE, split=0.9)
    for i in range(12):
        cx = x + 12 + i * 17.2
        s.rect(cx - 6.4, y + 2, 12.8, 25, s.mat((222, 198, 158)))
        s.arch(cx, y + 2, 9, 20, s.mat((248, 232, 200)))
        s.arch(cx, y + 2, 6.4, 16)
        s.rect(cx - 6.4, y + 23.4, 12.8, 2.4, s.mat(TILE))
    s.rect(x - 1, y + 30, 216, 1.6, s.mat(WHITE))
    for i in range(43):
        s.poly([(x + i * 5, y + 31.6), (x + 1.2 + i * 5, y + 34), (x + 2.4 + i * 5, y + 31.6)], s.mat(STONE))
    s.poly([(x + 6, y + 32), (x + 18, y + 40), (x + 196, y + 40), (x + 208, y + 32)], s.mat(TILE))
    s.block(x + 30, 154, 13, y + 38, STONE, split=0.88)
    for i in range(14):
        s.arch(x + 36.5 + i * 10.9, y + 40, 5, 8.4)
    s.poly([(x + 24, y + 51), (x + 42, y + 63), (x + 172, y + 63), (x + 190, y + 51)], s.mat(TILE))
    for i in range(24):
        s.line([(x + 26 + i * 7, y + 51), (x + 44 + i * 5.5, y + 63)], 0.35, s.mat((26, 108, 88)))
    s.rect(x + 42, y + 62.4, 130, 1.6, s.mat((206, 226, 200)))


def el_hank(s, x, y):
    s.solid(x, y, [(5, 0), (3.6, 46), (5, 47.6), (5, 49), (2.8, 49.4), (2.8, 54), (3.6, 54.6), (0, 60)], WHITE)
    for b in (15, 31):
        s.rect(x - 4.4, y + b, 8.8, 0.8, s.mat((206, 196, 180)))
    s.block(x - 12, 24, 8, y, WHITE)
    s.glow(x, y + 52, 2.6, (255, 240, 190))


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 12, 34, seed=7, colors=(WHITE, (238, 230, 214), (228, 216, 196)))
    s.depth(0.34)
    s.flats(0, 470, 18, 44, seed=8, colors=(WHITE, (240, 232, 216), (232, 220, 200)))
    s.flats(820, 1000, 16, 38, seed=9, colors=(WHITE, (240, 232, 216), (232, 220, 200)))
    s.depth(0.2)
    for x in (246, 280):                                       # the Twin Center
        s.block(x, 24, 100, 0, (236, 228, 214), split=0.6)
        for i in range(5):
            s.rect(x + 2.6 + i * 4.2, 4, 1.9, 88, s.mat((112, 138, 160)))
        s.panes(x, 2, 24, 90, step=4.2, chance=0.4)
        s.poly([(x - 1, 100), (x + 4, 107), (x + 20, 107), (x + 25, 100)], s.mat((206, 192, 172)))
    s.block(238, 74, 22, 0, (236, 228, 214))
    for i in range(10):
        s.arch(243 + i * 7.2, 2, 4, 12)
    s.depth(0.1)
    rnd = random.Random(12)                                    # Art Deco blocks with stepped corners
    x = 0
    while x < 470:
        w, h = rnd.uniform(24, 36), rnd.uniform(24, 40)
        if not 226 < x + w / 2 < 326:
            s.block(x, w, h, 0, WHITE, split=0.7)
            s.block(x + w * 0.3, w * 0.4, 8, h, WHITE)
            s.block(x + w * 0.42, w * 0.16, 6, h + 8, WHITE)
            for j in range(int(h / 7)):
                for i in range(int(w / 5)):
                    s.arch(x + 3 + i * 5, 2.4 + j * 7, 2.2, 4.6)
                s.rect(x, 7.6 + j * 7, w, 0.6, s.mat((206, 196, 180)))
        x += w + 1
    s.trees(0, 470, 7, 11, 0, seed=5, gap=10)
    s.floodlight(0.6)
    el_hank(s, 938, 0)
    s.floodlight(0)
    s.depth(0.03)
    s.rect(0, -8, 1000, 8.6, s.mat((206, 190, 164)))
    s.rect(0, 0.2, 1000, 0.9, s.mat((244, 234, 214)))
    for i, x in enumerate(range(10, 470, 26)):
        s.date_palm(x + i * 7 % 9, 16 + i * 5 % 8, -1)
    for x in range(20, 470, 32):
        s.lamp(x, 8, 0, 0.6)
    s.rect(486, -9, 400, 11, s.mat((226, 208, 176)))           # the terrace standing in the sea
    for i in range(20):
        s.arch(496 + i * 20, -9, 11, 8, s.mat((120, 112, 112)))
    s.rect(485, 1.4, 402, 1.2, s.mat(WHITE))
    s.floodlight(0.7)
    prayer_hall(s, 598, 2)
    minaret(s, 572, 2)
    for i in range(5):                                         # the arcade of the square
        s.block(502 + i * 11, 9, 15, 2, STONE)
        s.arch(506.5 + i * 11, 2, 5.6, 11)
    s.floodlight(0)
    if s.night > 0.6:                                          # the beam towards Mecca
        s.poly([(572, 153), (1000, 196), (1000, 206), (572, 154.4)], (150, 255, 200, int(34 * s.night)))
    s.river(-8, SEA)
    s.depth(0)
    s.rocks(0, 480, -9, 3, 2, 5)
    s.rocks(480, 1000, -9, 5, 3, 7)
    s.surf(13)
    rnd = random.Random(4)
    for _ in range(26):                                        # Atlantic spray against the wall
        x, h = rnd.uniform(486, 990), rnd.uniform(3, 9)
        for k in range(5):
            s.line([(x + k * 1.6, -10), (x + k * 2.4 - 1.6, -10 + h * (1 - abs(k - 2) * 0.24))], 0.6, s.mat((244, 250, 252)) + (110,))
    s.boat(300, -26, 28, (40, 112, 168))
    s.boat(210, -40, 36, (214, 78, 60), flip=True)
    s.boat(760, -34, 30, (46, 140, 118), flip=True)
    if s.day > 0.2:
        for x, y, k in ((470, 92, 5), (500, 104, 4), (680, 92, 5), (820, 86, 4)):
            s.gull(x, y, k)
    s.dim_bottom(-54, 0.55)
