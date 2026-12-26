"""Baghdad: Al-Shaheed Monument, Al-Kadhimiya Mosque, Al-Mustansiriya and the Victory Arch on the Tigris."""
import math, random

NAME, LAT, LON, TZ = "Baghdad", 33.3152, 44.3661, "Asia/Baghdad"
NAME_AR, METHOD = "بغداد", "mwl"

TURQUOISE = (36, 162, 184)
BRICK = (222, 186, 132)
TILE = (46, 116, 168)
GOLD = (240, 184, 58)
STEEL = (196, 200, 206)


def shaheed(s, x):
    """The Martyrs' Monument: a turquoise dome split in two halves that stand apart."""
    s.poly([(x - 104, 0), (x - 96, 5), (x + 96, 5), (x + 104, 0)], s.mat((238, 230, 214)))
    H = 84
    out = [(40 * math.sin(math.pi * (0.30 + 0.70 * i / 30)) ** 0.8 * (1 - 0.1 * i / 30), H * i / 30) for i in range(31)]
    left, right = s.faces(TURQUOISE)
    line = s.mat((24, 118, 146))
    # each half shows its rounded back outside and its flat cut inside; one stands further back
    for side, cx, y, k in ((1, x + 17, 7, 0.94), (-1, x - 9, 5, 1.0)):
        fill = left if side < 0 else right
        s.poly([(cx, y)] + [(cx + side * a * k, y + b * k) for a, b in out] + [(cx, y + H * k)], fill)
        s.poly([(cx, y), (cx + side * 7, y + 2)] + [(cx + side * (a * 0.24) * k, y + b * k) for a, b in out[2:]], s.mat((62, 186, 200)) if side < 0 else line)
        for f in (0.45, 0.66, 0.85):
            s.line([(cx + side * a * f * k, y + b * k) for a, b in out], 0.3, line)
        for j in range(2, 28, 3):
            s.line([(cx + side * out[j][0] * 0.24 * k, y + out[j][1] * k), (cx + side * out[j][0] * k, y + out[j][1] * k)], 0.25, line)
    s.line([(x + 5, 5), (x + 5, 28)], 0.6, s.mat(STEEL))       # flag and eternal flame between them
    for i, c in enumerate(((206, 48, 52), (248, 246, 240), (40, 40, 46))):
        s.rect(x + 5, 25.6 - i * 2, 8, 2, s.mat(c))
    s.glow(x + 4, 7, 2.6, (255, 160, 70))
    for i in range(12):
        s.glow(x - 90 + i * 16.4, 5.6, 0.8)


def victory_arch(s, x, y):
    """Two crossed swords held by bronze arms."""
    bronze = s.mat((122, 104, 88))
    for side in (-1, 1):
        bx = x + side * 72
        s.poly([(bx - 13, y), (bx - 10, y + 5), (bx + 10, y + 5), (bx + 13, y)], s.mat((206, 184, 150)))
        s.poly([(bx - 7, y + 5), (bx - side * 1 - 5, y + 16), (bx - side * 6 - 4, y + 26), (bx - side * 6 + 4, y + 27), (bx - side * 1 + 6, y + 16), (bx + 8, y + 5)], bronze)
        s.poly(s.curve(bx - side * 7, y + 28, 5, 4.4, 0, 360, 12), bronze)
        blade = [(bx - side * 7, y + 28)]
        for i in range(1, 21):                                 # the curved blade crosses the middle
            t = i / 20
            blade.append((bx - side * (7 + 80 * t), y + 28 + 52 * math.sin(math.pi / 2 * t ** 0.86)))
        back = [(px + side * 0.4, py - 3.4 * (1 - (i / 20) ** 3) - 0.3) for i, (px, py) in enumerate(blade)]
        s.poly(blade + back[::-1], s.mat(STEEL))
        s.line(blade, 0.5, s.mat((240, 242, 246)))
        s.line([(bx - side * 13, y + 26), (bx - side * 9, y + 36)], 1.8, s.mat((176, 138, 76)))    # guard
        s.line([(bx - side * 5, y + 26), (bx + side * 2, y + 20)], 1.8, s.mat((176, 138, 76)))


def kadhimiya(s, x):
    """Two golden domes and four gold-topped minarets."""
    for dx, h in ((-58, 82), (-34, 74), (52, 74), (76, 82)):
        s.solid(x + dx, 0, [(4.6, 0), (4.2, h * 0.5), (6.8, h * 0.54), (6.8, h * 0.6), (3.2, h * 0.61)], TILE)
        for k in range(8):
            s.line([(x + dx - 4.4, 5 + k * h * 0.06), (x + dx + 4.4, 8 + k * h * 0.06)], 0.5, s.mat((232, 210, 150)))
        s.solid(x + dx, h * 0.6, [(5, 0), (5, 1.4), (3, 1.6), (2.8, h * 0.2), (3.8, h * 0.21), (3.2, h * 0.29), (0, h * 0.4)], GOLD)
        s.glow(x + dx, h * 0.58, 1.3)
        s.glow(x + dx, h * 0.8, 1)
    s.block(x - 72, 162, 23, 0, BRICK, split=0.86)
    for i in range(15):
        cx = x - 66 + i * 10.7
        s.rect(cx - 4.2, 2, 8.4, 18, s.mat(TILE))
        s.arch(cx, 2, 6, 15)
    s.rect(x - 73, 23, 164, 1.6, s.mat((70, 160, 180)))
    s.block(x - 8, 34, 38, 0, TILE, split=0.7)                 # the tiled gateway
    s.line([(x - 7, 1), (x - 7, 37), (x + 25, 37), (x + 25, 1)], 0.9, s.mat(GOLD))
    s.arch(x + 9, 0, 17, 30)
    s.line(s.curve(x + 9, 17, 10.6, 15, 0, 180, 16), 0.9, s.mat(GOLD))
    for dx in (-15, 33):
        s.block(x + dx - 10, 20, 7, 24, GOLD)
        for i in range(5):
            s.arch(x + dx - 8 + i * 4, 25, 1.9, 4.4)
        s.solid(x + dx, 31, [(10.6, 0), (12.2, 5), (12, 10), (9.6, 16), (5, 20.6), (0, 24)], GOLD)
        side = -1 if s.sun_left else 1
        s.poly([(x + dx + side * 7.6, 34), (x + dx + side * 9, 40), (x + dx + side * 7, 47), (x + dx + side * 5, 47), (x + dx + side * 6.4, 40)], s.mat((255, 232, 150)))
        s.line([(x + dx, 54), (x + dx, 61)], 0.7, s.mat(GOLD))
        s.glow(x + dx, 60, 1, (150, 255, 180))


def mustansiriya(s, x, y):
    """The Abbasid college: a long brick front of iwans on the river bank."""
    s.block(x, 176, 23, y, BRICK, split=0.92)
    for i in range(16):
        cx = x + 6 + i * 11
        s.rect(cx - 3.7, y + 2, 7.4, 18, s.mat((196, 154, 104)))
        s.arch(cx, y + 2, 5.4, 9)
        s.arch(cx, y + 12, 5.4, 7)
    s.rect(x - 1, y + 21, 178, 0.8, s.mat((248, 216, 164)))
    s.block(x + 72, 32, 35, y, BRICK, split=0.8)
    s.arch(x + 88, y, 17, 29)
    for j in range(5):                                         # carved brick bands
        s.line([(x + 73 + k * 2, y + 31 + (k % 2) * 1.4) for k in range(16)], 0.3, s.mat((170, 126, 86)))
        s.line([(x + 73, y + 5 + j * 6), (x + 78, y + 5 + j * 6)], 0.4, s.mat((170, 126, 86)))
    s.battlement(x, 176, 1.4, y + 23, 1.4, BRICK, split=0.92)


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 10, 32, seed=71, colors=(BRICK, (232, 208, 170), (210, 180, 144)))
    s.depth(0.36)
    s.skyline(330, 700, 20, 50, seed=73, colors=((206, 186, 158), (168, 182, 194), (222, 204, 176)))
    s.solid(352, 0, [(4, 0), (2.8, 74)], (214, 206, 196))      # Baghdad Tower
    s.solid(352, 72, [(3, 0), (10, 6), (10, 12), (5, 16)], (214, 206, 196))
    s.line([(352, 88), (352, 112)], 0.9)
    s.glow(352, 111, 0.8, (255, 90, 80))
    s.depth(0.12)
    s.trees(0, 1000, 7, 11, 0, seed=4, gap=9)
    s.depth(0.05)
    s.floodlight(0.5)
    shaheed(s, 480)
    s.floodlight(0.75)
    kadhimiya(s, 846)
    s.floodlight(0.5)
    victory_arch(s, 156, 0)
    s.floodlight(0)
    s.depth(0.02)
    s.rect(0, -7, 1000, 7.6, s.land((206, 178, 138)))
    s.rect(0, 0, 1000, 0.9, s.land((238, 218, 184)))
    s.floodlight(0.6)
    mustansiriya(s, 584, -4)
    s.floodlight(0)
    rnd = random.Random(7)
    for x in list(range(8, 580, 19)) + list(range(768, 1000, 19)):
        if not (100 < x < 214 or 410 < x < 556): s.date_palm(x + rnd.uniform(-5, 5), rnd.uniform(17, 27), -2, rnd.uniform(-0.05, 0.05))
    for x in (110, 128, 184, 204, 408, 566):
        s.date_palm(x, 15, -2)
    for x in range(20, 580, 34):
        s.lamp(x, 8, 0, 0.6)
    s.river(-7, (112, 132, 116))
    s.depth(0)
    s.rocks(0, 1000, -8, 6, 0.8, 1.8)
    for x, y, k, f in ((300, -20, 22, False), (640, -26, 30, True), (440, -40, 40, False)):    # long river boats
        P = lambda *pts: [(x + a * k * (-1 if f else 1), y + b * k) for a, b in pts]
        s.poly(P((-0.7, 0.16), (-0.5, -0.05), (0.5, -0.05), (0.76, 0.22), (0.44, 0.05), (-0.42, 0.05)), s.mat((104, 74, 60)))
        s.poly(P((-0.2, 0.05), (-0.2, 0.24), (0.22, 0.24), (0.22, 0.05), (0.18, 0.05), (0.18, 0.2), (-0.16, 0.2), (-0.16, 0.05)), s.mat((222, 206, 176)))
        s.person(x - 0.34 * k * (-1 if f else 1), y + 0.04 * k, 0.34 * k, (62, 118, 146))
        s.glow(x, y + 0.2 * k, 0.03 * k)
    s.dim_bottom(-46, 0.6)
