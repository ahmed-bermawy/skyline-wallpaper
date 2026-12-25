"""Manama: the World Trade Center sails with their wind turbines, Al Fateh Mosque and Bahrain Fort."""
import math

NAME, LAT, LON, TZ = "Manama", 26.2285, 50.586, "Asia/Bahrain"
NAME_AR, METHOD = "المنامة", "makkah"
ALIASES = ("bahrain",)

GLASS = (112, 160, 188)
WHITE = (240, 242, 242)
STONE = (232, 212, 174)
FORT = (216, 178, 128)
SEA = (40, 138, 154)


def world_trade_center(s, x):
    """Twin sails leaning to each other, three bridges with a turbine each."""
    H = 142
    for side in (-1, 1):
        outer = [(x + side * (52 - 34 * (i / 20) ** 1.9), H * i / 20) for i in range(21)]
        inner = [(x + side * (18 - 2 * (i / 20)), H * i / 20 * 0.98) for i in range(21)]
        left, right = s.faces(GLASS)
        s.poly(outer + inner[::-1], left if side < 0 else right)
        edge = [(x + side * (52 - 34 * (i / 20) ** 1.9 - 5 * (1 - i / 20)), H * i / 20) for i in range(21)]
        s.poly(outer + edge[::-1], s.mat(WHITE))
        for j in range(1, 34):                                 # floors as pale balconies
            t = j / 34
            a, b = 52 - 34 * t ** 1.9 - 5 * (1 - t), 18 - 2 * t
            s.line([(x + side * a, H * t), (x + side * b, H * t * 0.985)], 0.5, s.mat((206, 222, 228)))
        if s.night:
            for j in range(2, 32, 2):
                t = j / 34
                for k in range(int((34 - 34 * t ** 1.9) / 4)):
                    if (j * 7 + k * 5) % 3: s.rect(x + side * (21 + k * 4) - 0.8, H * t + 0.8, 1.8, 1.2, (255, 214, 140, int(170 * s.night)))
        s.line([(x + side * 17, H * 0.97), (x + side * 16.5, H + 12)], 0.8, s.mat(WHITE))
        s.glow(x + side * 16.5, H + 12, 0.8, (255, 90, 80))
    for y, a in ((36, 10), (64, 50), (92, 85)):
        s.poly([(x - 18, y), (x, y - 2.4), (x + 18, y), (x + 18, y + 2.4), (x, y + 1), (x - 18, y + 2.4)], s.mat((214, 220, 224)))
        s.solid(x, y + 0.6, [(1.8, 0), (1.8, 3.4)], WHITE)
        for k in range(3):
            t = math.radians(a + 120 * k)
            tip = (x + 13 * math.cos(t), y + 3 + 13 * math.sin(t))
            q = (1.3 * math.sin(t), -1.3 * math.cos(t))
            s.poly([(x + q[0], y + 3 + q[1]), tip, (x - q[0] * 0.4, y + 3 - q[1] * 0.4)], s.mat((252, 252, 252)))
        s.poly(s.curve(x, y + 3, 1.6, 1.6, 0, 360, 12), s.mat((150, 160, 172)))
    s.block(x - 72, 144, 10, 0, WHITE, split=0.8)
    for i in range(19):
        s.rect(x - 69 + i * 7.4, 2, 5, 5.4, s.mat((96, 140, 166)))


def al_fateh(s, x):
    """Al Fateh Grand Mosque: a vast fibreglass dome and two minarets."""
    for dx in (-70, 70):
        s.block(x + dx - 4.6, 9.2, 40, 0, STONE)
        s.arch(x + dx, 22, 3, 10)
        s.solid(x + dx, 40, [(6, 0), (6, 2), (3.4, 2.2), (3.2, 20), (5.2, 22), (5.2, 24), (2.4, 24.4), (2.4, 34), (3, 36), (0, 45)], STONE)
        for k in range(5):
            s.line([(x + dx - 3.2, 45 + k * 3.4), (x + dx + 3.2, 46.6 + k * 3.4)], 0.35, s.mat((190, 164, 128)))
        s.glow(x + dx, 41, 1)
        s.glow(x + dx, 65, 0.9)
    s.block(x - 82, 164, 20, 0, STONE, split=0.85)
    for i in range(17):
        s.arch(x - 76 + i * 9.5, 1, 5.6, 14)
    s.battlement(x - 82, 164, 1.6, 20, 1.1, STONE, split=0.85)
    s.block(x - 44, 88, 30, 0, STONE, split=0.75)
    for i in range(9):
        s.arch(x - 38 + i * 9.5, 4, 5, 18)
    for dx in (-52, 52):
        s.dome(x + dx, 22, 7, 7, (206, 186, 150))
    s.block(x - 24, 48, 7, 30, STONE)
    for i in range(8):
        s.arch(x - 21 + i * 6, 31, 2.6, 5)
    s.dome(x, 37, 23, 22, (206, 186, 150))
    s.ribs(x, 37, 23, 22, (170, 146, 116))


def fort(s, x):
    """Qal'at al-Bahrain, the old capital's fort on its mound by the shore."""
    s.poly([(x - 116, -6), (x - 100, 5), (x - 60, 15), (x + 70, 16), (x + 110, 6), (x + 130, -6)], s.mat((206, 172, 126)))
    s.poly([(x - 100, 5), (x - 60, 15), (x + 70, 16), (x + 82, 12), (x - 40, 7)], s.mat((222, 190, 142)))
    for dx, w, h in ((-78, 24, 20), (-54, 118, 13), (50, 26, 22)):
        s.battlement(x + dx, w, h, 13, 1.5, FORT)
    for dx in (-36, -14, 8, 30):
        s.arch(x + dx, 13, 5, 9)
    s.battlement(x - 20, 30, 28, 13, 1.5, FORT)
    s.arch(x - 5, 13, 8, 15)
    s.battlement(x - 96, 26, 10, 7, 1.5, FORT)
    s.battlement(x + 72, 30, 11, 7, 1.5, FORT)
    line = s.mat((170, 130, 96))
    for j in range(1, 6):
        s.line([(x - 54, 13 + j * 2.2), (x + 64, 13 + j * 2.2)], 0.2, line)


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 10, 38, seed=111)
    s.depth(0.34)
    s.skyline(270, 760, 24, 66, seed=113)
    s.depth(0.14)
    for x, side in ((634, 1), (664, -1)):                      # Financial Harbour, the dual towers
        s.glass(x, 24, 96, 0, (118, 158, 190), slant=14 * side)
        s.rect(x + (0 if side > 0 else 21), 0, 3, 98, s.mat(WHITE))
    s.glass(590, 26, 58, 0, (150, 180, 196), slant=5)
    s.glass(700, 24, 70, 0, GLASS, slant=-6)
    s.depth(0.06)
    s.floodlight(0.4)
    world_trade_center(s, 452)
    s.floodlight(0.65)
    al_fateh(s, 176)
    s.floodlight(0)
    s.depth(0.02)
    s.trees(0, 760, 6, 10, 0, seed=6, gap=8)
    s.rect(0, -7, 1000, 7.4, s.land((226, 208, 178)))
    s.rect(0, 0.2, 1000, 0.9, s.land((246, 236, 214)))
    for i, x in enumerate(range(8, 760, 27)):
        s.date_palm(x + i * 7 % 9, 14 + i * 5 % 8, -1)
    for x in range(20, 760, 34):
        s.lamp(x, 8, 0, 0.6)
    s.floodlight(0.6)
    fort(s, 868)
    s.floodlight(0)
    for x, h in ((756, 22), (772, 17), (978, 22), (992, 17)):
        s.date_palm(x, h, -3)
    s.river(-7, SEA)
    s.depth(0)
    s.surf(6)
    s.dhow(330, -24, 32)
    s.dhow(590, -30, 40, flip=True)
    s.dhow(730, -21, 22)
    s.dhow(200, -40, 36, flip=True)
    s.dim_bottom(-52, 0.55)
