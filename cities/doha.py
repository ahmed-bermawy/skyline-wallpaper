"""Doha: the West Bay towers, the Museum of Islamic Art, Fanar and the dhows."""
NAME, LAT, LON, TZ = "Doha", 25.2854, 51.531, "Asia/Qatar"
NAME_AR, METHOD = "الدوحة", "qatar"

GLASS = (122, 164, 204)
STEEL = (186, 198, 210)
STONE = (240, 226, 200)
SEA = (32, 126, 148)


def doha_tower(s, x):
    """Jean Nouvel's bullet, wrapped in a mashrabiya screen."""
    prof = [(11.5, 0), (11.6, 40), (11.4, 72), (10.4, 86), (8, 96), (4.4, 102), (0.8, 105)]
    s.solid(x, 0, prof, (164, 172, 180))
    mesh = s.mat((108, 118, 134))
    for j in range(2, 28):
        s.line([(x - 11.4, j * 3.2), (x + 11.4, j * 3.2)], 0.3, mesh)
    for i in range(-4, 5):
        s.line([(x + i * 2.6, 0), (x + i * 2.6, 92 - abs(i) * 2)], 0.3, mesh)
    s.panes(x - 10.6, 0, 21, 90, chance=0.5, color=(255, 190, 110))
    s.line([(x, 104), (x, 122)], 0.7, s.mat(STEEL))
    s.glow(x, 121, 0.8, (255, 90, 80))


def tornado(s, x):
    prof = [(13.5 - 5.6 * (1 - ((h - 50) / 50) ** 2), h) for h in range(0, 90, 4)]
    s.solid(x, 0, prof, GLASS)
    for i in range(-3, 4):                                     # the diagonal net
        s.line([(x + 13.5 * i / 4, 0), (x + 7.9 * (i + 1) / 4, 50), (x + 12 * (i + 2) / 5, 88)], 0.45, s.mat((226, 234, 242)))
        s.line([(x - 13.5 * i / 4, 0), (x - 7.9 * (i + 1) / 4, 50), (x - 12 * (i + 2) / 5, 88)], 0.45, s.mat((226, 234, 242)))
    s.panes(x - 8, 0, 16, 84, chance=0.4)


def palm_towers(s, x):
    for dx in (0, 20):
        s.glass(x + dx, 15, 100, 0, STEEL, slant=8)
        for j in range(5):                                     # crossed braces
            for a, b in ((0, 15), (15, 0)):
                s.line([(x + dx + a, j * 20), (x + dx + b, j * 20 + 20)], 0.45, s.mat((96, 118, 148)))


def museum(s, x, y):
    """I. M. Pei's stacked, turned cubes climbing to the eyed tower."""
    s.poly([(x - 92, y - 5), (x - 84, y + 1), (x + 76, y + 1), (x + 84, y - 5)], s.mat((206, 190, 164)))
    s.block(x - 76, 152, 11, y + 1, STONE, split=0.82)
    for i in range(14):
        s.arch(x - 68 + i * 10.4, y + 1, 5, 8)
    left, right = s.faces(STONE)
    for w, h, b in ((108, 12, 12), (80, 13, 24), (54, 12, 37), (34, 15, 49)):
        k = 0.24                                               # chamfered corners make each step an octagon
        s.rect(x - w / 2, y + b, w * k, h, right if s.sun_left else left)
        s.rect(x - w / 2 + w * k, y + b, w * (1 - 2 * k), h, left)
        s.rect(x + w / 2 - w * k, y + b, w * k, h, right)
        s.rect(x - w / 2, y + b + h - 0.8, w, 0.8, s.mat((254, 246, 230)))
    for dx in (-26, 0, 26):
        s.arch(x + dx, y + 25, 4, 8)
    for dx in (-5, 5):                                         # the two eyes under their brows
        s.poly(s.curve(x + dx, y + 55, 2.8, 3.2, 180, 360, 10), s.mat((86, 76, 78)))
        s.glow(x + dx, y + 54, 1.6, strength=0.8)
    s.rect(x - 10, y + 56, 20, 1, s.mat((214, 198, 170)))


def fanar(s, x):
    """The spiral minaret of the Fanar centre."""
    c = (232, 204, 150)
    s.block(x - 30, 60, 14, 0, c)
    for i in range(7):
        s.arch(x - 25.5 + i * 8.5, 1, 4.4, 10)
    y, w = 0, 13
    for i in range(7):                                         # ramps wind up, each turn narrower
        s.block(x - w, 2 * w, 9, y, c)
        s.poly([(x - w - 1, y + 7), (x + w + 1, y + 10), (x + w + 1, y + 11.4), (x - w - 1, y + 8.4)], s.mat((250, 232, 192)))
        for k in range(max(2, int(w / 2.4))):
            s.arch(x - w + (k + 0.5) * 2 * w / max(2, int(w / 2.4)), y + 1, 1.8, 4.6)
        y, w = y + 9.4, w - 1.5
    s.block(x - 2, 4, 7, y, c)
    s.dome(x, y + 7, 2.6, 4, c, pointed=True)


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 10, 34, seed=90)
    s.depth(0.38)
    s.skyline(250, 690, 34, 78, seed=95)
    s.depth(0.16)
    s.glass(292, 22, 92, 0, GLASS, slant=-8)
    s.glass(322, 18, 118, 0, (104, 146, 192), slant=10)
    tornado(s, 366)
    s.glass(386, 20, 74, 0, STEEL)
    doha_tower(s, 436)
    s.glass(456, 17, 84, 0, GLASS, slant=7)
    palm_towers(s, 484)
    s.glass(528, 22, 90, 0, (150, 182, 206))                   # stepped crown
    s.glass(532, 14, 14, 90, (150, 182, 206))
    s.glass(536, 6, 10, 104, (150, 182, 206))
    s.glass(562, 24, 66, 0, STEEL, slant=-9)
    s.glass(596, 19, 78, 0, (112, 152, 194), slant=9)
    s.line([(596, 0), (615, 87)], 0.5, s.mat((214, 226, 238)))
    s.glass(636, 18, 58, 0, GLASS, slant=5)
    s.floodlight(0.6)
    s.depth(0.08)
    fanar(s, 96)
    s.depth(0.02)
    s.floodlight(0)
    s.trees(0, 690, 6, 10, 0, seed=5, gap=8)
    s.rect(0, -7, 1000, 7.4, s.land((222, 206, 180)))
    s.rect(0, 0, 1000, 0.9, s.land((244, 234, 214)))
    for i, x in enumerate(list(range(6, 700, 26)) + [936, 960, 984]):
        s.date_palm(x, 15 + i * 5 % 7, -1)
    for x in range(20, 700, 34):
        s.lamp(x, 8, 0, 0.6)
    s.floodlight(0.6)
    museum(s, 816, -4)
    s.floodlight(0)
    s.river(-8, SEA)
    s.depth(0)
    s.rocks(724, 902, -9, 4, 2, 4)
    s.surf(3)
    s.dhow(230, -22, 28)
    s.dhow(560, -26, 32, flip=True)
    s.dhow(396, -40, 48)
    s.dhow(690, -44, 40, sail=False)
    s.dim_bottom(-54, 0.55)
