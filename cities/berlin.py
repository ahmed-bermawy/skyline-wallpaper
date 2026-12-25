"""Berlin: the Brandenburg Gate, the Reichstag, the Television Tower, the Cathedral and Oberbaum Bridge on the Spree."""
import math

NAME, LAT, LON, TZ = "Berlin", 52.5200, 13.4050, "Europe/Berlin"
NAME_AR, METHOD = "برلين", "mwl"

SAND = (226, 206, 168)
STONE = (206, 196, 180)
PALE = (242, 232, 210)
COPPER = (112, 172, 156)
BRICK = (190, 96, 72)
GLASS = (150, 190, 206)
GOLD = (228, 180, 78)
FLATS = ((232, 214, 184), (214, 188, 156), (226, 200, 160), (204, 190, 176), (222, 170, 140))


def reichstag(s, x, y):
    s.block(x, 176, 34, y, STONE, split=0.93)
    for i in range(16):
        cx = x + 13 + i * 10
        if 5 < i < 10: continue
        s.arch(cx, y + 3, 5, 11)
        s.arch(cx, y + 17, 5, 13)
        s.rect(cx + 4, y + 2, 1.4, 30, s.mat(PALE))
    s.rect(x - 1, y + 33, 178, 2, s.mat(PALE))
    for i in range(44): s.rect(x + i * 4, y + 35, 2, 1.8, s.mat(PALE))
    for a in (0, 154):                                         # corner towers with their flags
        s.block(x + a, 22, 49, y, STONE, split=0.7)
        for b in (3, 18): s.arch(x + a + 11, y + b, 7, 12)
        s.arch(x + a + 11, y + 36, 6, 8)
        s.rect(x + a - 1, y + 48, 24, 2, s.mat(PALE))
        s.line([(x + a + 11, y + 50), (x + a + 11, y + 66)], 0.5)
        s.flag(x + a + 11, y + 66, 5, ((40, 40, 46), (212, 48, 48), (240, 196, 68)), 9)
    s.block(x + 62, 52, 36, y, STONE)                          # the portico
    s.rect(x + 63, y + 4, 50, 29, s.mat((112, 100, 100)))
    s.rect(x + 82, y, 12, 14, (255, 206, 130) if s.night > 0.5 else s.mat((84, 78, 88)))
    for i in range(6): s.solid(x + 66 + i * 8.8, y + 3, [(2.1, 0), (1.8, 27), (2.5, 29)], PALE)
    s.rect(x + 60, y + 32, 56, 4, s.mat(PALE))
    s.rect(x + 68, y + 33.4, 40, 1.1, s.mat((120, 108, 96)))
    s.poly([(x + 59, y + 36), (x + 88, y + 47), (x + 117, y + 36)], s.mat(STONE))
    s.line([(x + 59, y + 36), (x + 88, y + 47), (x + 117, y + 36), (x + 59, y + 36)], 1, s.mat(PALE))
    s.block(x + 70, 36, 6, y + 40, STONE)
    prof = [(18 * math.cos(math.radians(a)), 26 * math.sin(math.radians(a))) for a in range(0, 81, 8)]
    s.solid(x + 88, y + 46, prof, GLASS)                       # Foster's glass dome with its spiral ramp
    rib = s.mat((236, 244, 246))
    for k in (-0.8, -0.5, -0.2, 0.2, 0.5, 0.8): s.line([(x + 88 + a * k, y + 46 + b) for a, b in prof], 0.3, rib)
    for j in range(1, 7): s.line([(x + 88 - prof[j][0], y + 46 + prof[j][1]), (x + 88 + prof[j][0], y + 46 + prof[j + 1][1])], 0.7, rib)
    s.glow(x + 88, y + 56, 7, (255, 236, 180), 0.6)


def brandenburg_gate(s, x, y):
    left, right = s.faces(SAND)
    s.rect(x - 41, y, 82, 2.4, s.mat((190, 172, 140)))
    s.rect(x - 38, y + 2, 76, 34, s.mat((150, 132, 112)))      # the piers behind the columns
    for i in range(5):                                         # five passages, the middle one wider
        cx = x + (-28.4, -15.4, 0, 15.4, 28.4)[i]
        w = 12.6 if i == 2 else 8.6
        s.rect(cx - w / 2, y + 2.4, w, 29, s.sky)
    for a in (-35.6, -21.8, -8.2, 8.2, 21.8, 35.6):
        s.solid(x + a, y + 2.4, [(3, 0), (3, 1.4), (2.3, 1.8), (2, 29), (3, 31), (3, 33)], SAND)
        s.line([(x + a - 0.5, y + 5), (x + a - 0.4, y + 30)], 0.25, s.mat((190, 168, 130)))
    s.rect(x - 40, y + 35, 80, 7, left)
    s.rect(x + (28 if s.sun_left else -40), y + 35, 12, 7, right)
    for i in range(20): s.rect(x - 38 + i * 4, y + 37, 1.3, 3.6, s.mat((186, 164, 128)))
    s.rect(x - 42, y + 42, 84, 1.8, s.mat(PALE))
    s.block(x - 30, 60, 8, y + 43.8, SAND, split=0.86)
    s.rect(x - 22, y + 45, 44, 5, s.mat((206, 184, 146)))
    s.rect(x - 31, y + 51, 62, 1.4, s.mat(PALE))
    s.block(x - 12, 24, 4, y + 52.4, SAND)
    c, b = s.mat((98, 156, 140)), y + 56.4                     # the Quadriga
    for k in (-9, -4.4, 0.2, 4.8):
        s.poly([(x + k, b), (x + k + 0.4, b + 5), (x + k + 0.2, b + 7), (x + k + 1.6, b + 11), (x + k + 3.6, b + 10), (x + k + 2.8, b + 8), (x + k + 3.4, b + 5), (x + k + 3.8, b), (x + k + 2.8, b), (x + k + 2.2, b + 4), (x + k + 1.4, b + 4), (x + k + 1, b)], c)
    s.poly([(x - 2.4, b + 6), (x - 1.6, b + 15), (x + 1.6, b + 15), (x + 2.4, b + 6)], c)
    s.poly(s.curve(x, b + 16.4, 1.3, 1.6, 0, 360, 10), c)
    s.poly([(x - 1.4, b + 14), (x - 7, b + 18), (x - 5, b + 11)], c)
    s.line([(x + 3, b + 8), (x + 3, b + 21)], 0.6, c)
    s.line(s.curve(x + 3, b + 22.4, 1.7, 1.7, 0, 360, 12), 0.6, c)
    for side in (-1, 1):                                       # guard houses
        s.block(x + side * 54 - 11, 22, 20, y, SAND)
        for i in range(4): s.solid(x + side * 54 - 8 + i * 5.4, y + 1, [(1.2, 0), (1, 15)], PALE)
        s.poly([(x + side * 54 - 12, y + 20), (x + side * 54, y + 26), (x + side * 54 + 12, y + 20)], s.mat(PALE))


def tv_tower(s, x):
    s.solid(x, 0, [(9, 0), (4.6, 12), (3.4, 60), (2.6, 116)], (222, 222, 220))
    for h in range(20, 112, 13): s.rect(x - 1, h, 1, 2, s.mat((140, 146, 156)))
    s.ball(x, 126, 12.4, (196, 206, 216))
    for k in (-7, -3.6, 3.6, 7):                               # facets of the steel sphere
        w = (12.4 ** 2 - k * k) ** 0.5
        s.line([(x - w, 126 + k), (x + w, 126 + k)], 0.3, s.mat((150, 162, 178)))
    for h, c in ((124.4, (62, 78, 104)), (127, (62, 78, 104))):
        s.rect(x - 12.2, h, 24.4, 1.4, (255, 222, 150) if s.night > 0.4 else s.mat(c))
    if s.day > 0.3: s.poly(s.curve(x + (-5 if s.sun_left else 5), 131.4, 2.4, 2, 0, 360, 12), (255, 255, 255, 170))
    s.solid(x, 138, [(3, 0), (2.4, 4), (1.7, 5)], (222, 222, 220))
    for j in range(6): s.rect(x - 1.7 + j * 0.16, 143 + j * 6, 3.4 - j * 0.32, 6, s.mat((214, 62, 54) if j % 2 == 0 else (246, 244, 240)))
    s.line([(x, 178), (x, 190)], 0.5, s.mat((214, 62, 54)))
    for h in (143, 162, 189): s.glow(x, h, 1, (255, 80, 70))


def cathedral(s, x, y):
    s.block(x - 54, 108, 30, y, STONE, split=0.85)
    for i in range(11):
        if 3 < i < 7: continue
        s.arch(x - 48 + i * 9.6, y + 4, 5, 19)
        s.rect(x - 43.8 + i * 9.6, y + 2, 1.3, 26, s.mat(PALE))
    s.rect(x - 55, y + 29, 110, 2, s.mat(PALE))
    s.block(x - 17, 34, 40, y, STONE)                          # the great portal
    s.arch(x, y, 18, 31)
    s.line(s.curve(x, y + 18, 10.6, 14.6, 0, 180, 16), 1.1, s.mat(PALE))
    s.rect(x - 18, y + 39, 36, 1.8, s.mat(PALE))
    for side in (-1, 1):                                       # corner towers with small domes
        cx = x + side * 44
        s.block(cx - 9, 18, 23, y + 30, STONE)
        for dx in (-4.2, 4.2): s.arch(cx + dx, y + 34, 4, 14)
        s.rect(cx - 10, y + 52, 20, 1.6, s.mat(PALE))
        s.dome(cx, y + 53.6, 9, 10, COPPER, finial=False)
        s.ribs(cx, y + 53.6, 9, 10, (84, 142, 128))
        s.solid(cx, y + 63, [(2, 0), (1.8, 5), (2.4, 5.4), (0, 10)], COPPER)
        s.line([(cx, y + 72), (cx, y + 77)], 0.5, s.mat(GOLD))
    s.block(x - 25, 50, 21, y + 38, STONE)
    for i in range(9):
        s.arch(x - 21.4 + i * 5.3, y + 41, 3, 13)
    s.rect(x - 26.6, y + 58, 53.2, 2, s.mat(PALE))
    s.dome(x, y + 60, 25, 29, COPPER, finial=False)
    s.ribs(x, y + 60, 25, 29, (84, 142, 128), width=0.6)
    for dx in (-13, 0, 13): s.poly(s.curve(x + dx, y + 68, 1.7, 2.3, 0, 360, 12), s.mat((72, 112, 108)))
    s.solid(x, y + 88, [(5, 0), (4.4, 9), (5.6, 9.8), (4, 13), (0, 18)], COPPER)
    s.line([(x, y + 105), (x, y + 116)], 0.8, s.mat(GOLD))
    s.line([(x - 2.6, y + 112), (x + 2.6, y + 112)], 0.8, s.mat(GOLD))


def oberbaum(s, x0, x1, y):
    """The double-decked brick bridge with its two towers and the yellow U-Bahn."""
    brick, pale = s.mat(BRICK), s.mat((228, 170, 134))
    mid = (x0 + x1) / 2 - 8
    n, w = 7, (x1 - x0) / 7
    s.rect(x0, y + 4, x1 - x0, 13, brick)
    for i in range(n):                                         # river arches
        cx = x0 + w * (i + 0.5)
        s.poly([(cx - w * 0.41, y - 5)] + s.curve(cx, y - 1, w * 0.41, 13, 180, 0, 18) + [(cx + w * 0.41, y - 5)], s.mat((84, 100, 110)))
        s.line(s.curve(cx, y - 1, w * 0.41, 13, 180, 0, 18), 0.9, pale)
        s.rect(cx + w * 0.42, y - 6, w * 0.16, 12, s.mat((196, 180, 160)))
    s.rect(x0, y + 16, x1 - x0, 1.4, pale)
    for i in range(int((x1 - x0) / 7.4)):                      # the pointed arcade under the railway
        cx = x0 + 4 + i * 7.4
        s.rect(cx - 3.7, y + 17, 7.4, 13, brick)
        s.arch(cx, y + 17.4, 5, 10.6)
    s.rect(x0, y + 30, x1 - x0, 2.4, pale)
    for i, tx in enumerate((x0 + 22, x0 + 45, x0 + 68)):       # a train
        s.rect(tx, y + 32.4, 21.6, 7.6, s.mat((244, 196, 44)))
        s.rect(tx, y + 32.4, 21.6, 1, s.mat((60, 60, 70)))
        for k in range(5): s.rect(tx + 1.6 + k * 4, y + 35.4, 2.8, 2.8, (255, 236, 180) if s.night > 0.4 else s.mat((70, 90, 112)))
    for tx in (mid - 27, mid + 27):
        s.block(tx - 9, 18, 56, y + 2, BRICK)
        for b in (6, 22, 38): s.arch(tx, y + b, 5.4, 10)
        for b in (18, 34, 50): s.rect(tx - 9.4, y + b, 18.8, 1.1, pale)
        s.battlement(tx - 10.4, 20.8, 3, y + 58, 2, BRICK, split=0.6)
        s.block(tx - 6, 12, 8, y + 60, BRICK)
        s.solid(tx, y + 68, [(7.4, 0), (0, 21)], (96, 112, 120))
        s.line([(tx, y + 88), (tx, y + 94)], 0.5, s.mat(GOLD))
        s.glow(tx, y + 63, 1.2)
    for i in range(12): s.glow(x0 + 8 + i * (x1 - x0) / 12, y + 18.6, 0.8)


def excursion_boat(s, x, y, k, color):
    s.poly([(x - k * 0.5, y + 3), (x - k * 0.45, y - 2.4), (x + k * 0.45, y - 2.4), (x + k * 0.56, y + 3.4)], s.mat(color))
    s.poly([(x - k * 0.42, y + 3), (x - k * 0.4, y + 9), (x + k * 0.32, y + 9), (x + k * 0.4, y + 3)], s.mat((248, 248, 244)))
    for i in range(10): s.rect(x - k * 0.37 + i * k * 0.07, y + 4.2, k * 0.05, 3.2, (255, 214, 140) if s.night > 0.5 else s.mat((92, 122, 150)))
    s.rect(x - k * 0.42, y + 9, k * 0.78, 0.8, s.mat((206, 62, 56)))


def paint(s):
    s.depth(0.6)
    s.flats(0, 1000, 12, 30, seed=141, colors=FLATS)
    s.depth(0.42)
    s.skyline(690, 930, 34, 78, seed=142)
    s.flats(0, 1000, 14, 30, seed=143, colors=FLATS)
    s.depth(0.2)
    s.floodlight(0.45)
    tv_tower(s, 480)
    s.floodlight(0)
    s.flats(412, 560, 18, 32, seed=144, colors=FLATS)
    for x in (522, 536):                                       # the twin spires of St Nicholas
        s.block(x - 5, 10, 44, 0, BRICK)
        s.arch(x, 30, 4, 9)
        s.solid(x, 44, [(6, 0), (0, 36)], COPPER)
    s.depth(0.1)
    s.trees(0, 1000, 11, 19, 0, seed=5, gap=9)
    s.floodlight(0.7)
    s.depth(0.05)
    reichstag(s, 22, 1)
    brandenburg_gate(s, 328, 1)
    s.depth(0.03)
    cathedral(s, 626, 1)
    s.floodlight(0)
    s.trees(396, 560, 9, 15, 0, seed=7, gap=10)
    s.trees(204, 262, 9, 14, 0, seed=8, gap=10)
    s.rect(0, -7, 1000, 8, s.land((190, 180, 162)))
    s.rect(0, 0.6, 1000, 1, s.land((228, 220, 204)))
    for x in range(0, 720, 20): s.rect(x, -7, 0.5, 7, s.mat((160, 150, 136)))
    for x in range(12, 720, 30): s.lamp(x, 8, 0.6, 0.6)
    s.crowd(18, 276, 384, 1, 0, seed=4)
    s.floodlight(0.55)
    s.depth(0)
    oberbaum(s, 716, 1010, -9)                                 # once for its mirror image, once in front of the water
    s.floodlight(0)
    s.river(-7, (78, 108, 116))
    s.floodlight(0.55)
    oberbaum(s, 716, 1010, -9)
    s.floodlight(0)
    excursion_boat(s, 470, -26, 64, (44, 72, 112))
    excursion_boat(s, 250, -20, 44, (62, 112, 92))
    s.dim_bottom(-48, 0.6)
