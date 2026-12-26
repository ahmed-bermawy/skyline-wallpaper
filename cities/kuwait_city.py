"""Kuwait City: the Kuwait Towers, Liberation Tower, Al Hamra and the Grand Mosque on the Gulf."""
import math

NAME, LAT, LON, TZ = "Kuwait City", 29.3759, 47.9774, "Asia/Kuwait"
NAME_AR, METHOD = "مدينة الكويت", "kuwait"
ALIASES = ("kuwait",)

GLASS = (128, 166, 200)
WHITE = (238, 236, 228)
STONE = (230, 208, 170)
SEA = (34, 122, 150)
SEQUINS = ((40, 128, 176), (74, 164, 190), (34, 102, 152), (112, 188, 196))


def sphere(s, x, y, r):
    """Ball covered in blue and green enamelled discs."""
    s.ball(x, y, r, SEQUINS[0])
    rows = max(5, int(r / 1.5))
    for j in range(rows):
        lat = math.pi * ((j + 0.5) / rows - 0.5)
        n = max(3, int(rows * 1.5 * math.cos(lat)))
        for i in range(n):
            lon = math.pi * ((i + 0.5 + (j % 2) * 0.4) / n - 0.5)
            px, py = r * math.cos(lat) * math.sin(lon), r * math.sin(lat)
            q = r * 0.075
            color = SEQUINS[(i * 3 + j) % 4]
            dark = (px > 0) == s.sun_left
            s.poly(s.curve(x + px, y + py, q * max(0.35, math.cos(lon)), q, 0, 360, 8),
                   s.mat(tuple(int(c * (0.74 if dark else 1.0)) for c in color)))
            if (i + j) % 3 == 0: s.glow(x + px, y + py, 0.45, (190, 230, 255), 0.8)


def spire(s, x, y, h, w):
    s.solid(x, y, [(w, 0), (w * 0.8, h * 0.14), (w * 0.62, h * 0.4), (w * 0.4, h * 0.68), (w * 0.16, h * 0.9), (0.12, h)], WHITE)


def towers(s, x, y):
    s.poly([(x - 92, y - 5), (x - 82, y + 2), (x + 98, y + 2), (x + 108, y - 5)], s.mat((222, 206, 176)))
    spire(s, x + 72, y, 88, 4)                                 # the lamp tower, no sphere
    for h in range(8, 80, 9):
        s.glow(x + 72, y + h, 0.7)
    spire(s, x + 34, y, 116, 7)                                # the water tower
    sphere(s, x + 34, y + 54, 17)
    spire(s, x - 24, y, 146, 8)                                # the main tower: restaurant and viewing sphere
    sphere(s, x - 24, y + 62, 20.5)
    sphere(s, x - 24, y + 99, 10)
    s.rect(x - 44.6, y + 60.6, 41.2, 2.6, s.mat((228, 234, 236)))
    for i in range(12):
        s.glow(x - 43 + i * 3.4, y + 61.8, 0.7)
    s.glow(x - 24, y + 145, 0.8, (255, 90, 80))
    s.block(x - 60, 128, 6, y, WHITE, split=0.85)
    for i in range(17):
        s.rect(x - 57 + i * 7.3, y + 1.2, 4.6, 3, s.mat((92, 132, 156)))


def liberation_tower(s, x):
    s.solid(x, 0, [(7, 0), (4.6, 16), (3.8, 70)], WHITE)
    s.solid(x, 66, [(3.8, 0), (10, 7), (11, 10), (11, 14), (7, 17)], STONE)
    s.rect(x - 10.6, 74.6, 21.2, 2.4, s.mat((88, 116, 146)))
    s.solid(x, 83, [(4, 0), (3.4, 16), (6, 19), (6, 23), (3, 25)], WHITE)
    s.solid(x, 108, [(2, 0), (1.3, 18), (0.6, 19), (0.3, 40)], WHITE)
    for i in range(6):
        s.glow(x - 9 + i * 3.6, 75.6, 0.7)
    s.glow(x, 147, 0.8, (255, 90, 80))


def al_hamra(s, x):
    """The carved tower: a glass slab with a sweeping stone cut."""
    s.glass(x, 34, 124, 0, GLASS, slant=16, split=0.5)
    left, right = s.faces((206, 190, 164))
    cut = [(x + 34, 0), (x + 10 , 0), (x + 13, 30), (x + 19, 64), (x + 27, 104), (x + 34, 140)]
    s.poly(cut, right if s.sun_left else left)
    s.line(cut[1:], 0.9, s.mat((240, 234, 220)))
    for j in range(1, 26):
        y = j * 5
        a = x + 10 + 24 * (y / 140) ** 1.35
        s.line([(a, y), (x + 34, y)], 0.25, s.mat((150, 136, 124)))


def grand_mosque(s, x):
    s.block(x, 124, 19, 0, STONE, split=0.85)
    for i in range(13):
        s.arch(x + 5.4 + i * 9.4, 1, 5.6, 14)
    s.rect(x - 1, 19, 126, 1.2, s.mat((250, 236, 208)))
    s.block(x + 40, 44, 8, 19, STONE)
    for i in range(6):
        s.arch(x + 44 + i * 7.2, 20, 3, 5.6)
    s.dome(x + 62, 27, 21, 15, (214, 196, 164))
    s.block(x - 14, 8, 48, 0, STONE)
    s.rect(x - 16, 34, 12, 1.6, s.mat((250, 236, 208)))
    s.arch(x - 10, 14, 2.6, 12)
    s.block(x - 13, 6, 14, 48, STONE)
    s.arch(x - 10, 50, 2.4, 9)
    s.solid(x - 10, 62, [(3.8, 0), (3, 2), (2.6, 7), (0, 13)], (214, 196, 164))
    for y in (36, 50, 62):
        s.glow(x - 10, y, 0.9)


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 12, 44, seed=81)
    s.depth(0.36)
    s.skyline(380, 1000, 26, 72, seed=84)
    s.depth(0.14)
    s.skyline(560, 700, 30, 66, seed=88)
    al_hamra(s, 712)
    s.glass(756, 18, 92, 0, (150, 178, 202), slant=-9)
    s.glass(778, 20, 72, 0, GLASS, slant=6)
    s.floodlight(0.5)
    liberation_tower(s, 536)
    s.depth(0.06)
    s.floodlight(0.65)
    grand_mosque(s, 846)
    s.floodlight(0)
    s.depth(0.03)
    s.trees(0, 1000, 6, 10, 0, seed=6, gap=8)
    s.rect(0, -7, 1000, 7.4, s.land((226, 208, 178)))
    s.rect(0, 0.2, 1000, 0.9, s.land((246, 236, 214)))
    for i, x in enumerate(range(12, 1000, 29)):
        if not 150 < x < 330: s.date_palm(x + i * 7 % 9, 14 + i * 5 % 8, -1)
    for x in range(360, 1000, 34):
        s.lamp(x, 8, 0, 0.6)
    s.floodlight(0.6)
    towers(s, 236, -4)
    s.floodlight(0)
    s.river(-8, SEA)
    s.depth(0)
    s.rocks(142, 348, -9, 4, 2, 4)
    s.surf(4)
    s.dhow(430, -24, 30)
    s.dhow(700, -30, 40, flip=True)
    s.dhow(196, -40, 34)
    s.dim_bottom(-52, 0.55)
