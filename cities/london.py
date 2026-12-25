"""London: Big Ben and Parliament, the London Eye, St Paul's, the Shard and Tower Bridge on the Thames."""
import math

NAME, LAT, LON, TZ = "London", 51.5072, -0.1276, "Europe/London"
NAME_AR, METHOD = "لندن", "mwl"

GOTHIC = (222, 194, 142)
STONE = (222, 216, 202)
SLATE = (112, 124, 142)
GLASS = (132, 168, 196)
GOLD = (226, 178, 74)
BLUE = (86, 156, 196)
FLATS = ((196, 140, 112), (222, 206, 180), (208, 168, 136), (232, 220, 200))


def spirelet(s, x, y, w, h):
    s.block(x - w / 2, w, h * 0.55, y, GOTHIC)
    s.poly([(x - w * 0.62, y + h * 0.55), (x, y + h), (x + w * 0.62, y + h * 0.55)], s.mat(SLATE))


def parliament(s, x, y):
    s.block(x, 176, 27, y, GOTHIC, split=0.92)
    for i in range(29):                                        # perpendicular bays
        cx = x + 3 + i * 6
        s.arch(cx + 1, y + 3, 2.6, 9)
        s.arch(cx + 1, y + 15, 2.6, 8)
        s.rect(cx - 2, y, 0.8, 29, s.mat((240, 216, 170)))
        s.poly([(cx - 2.6, y + 29), (cx - 1.6, y + 33), (cx - 0.6, y + 29)], s.mat(GOTHIC))
    s.poly([(x + 2, y + 27), (x + 8, y + 34), (x + 168, y + 34), (x + 174, y + 27)], s.mat(SLATE))
    s.solid(x + 86, y + 30, [(9, 0), (8, 16), (5, 20), (4.4, 32), (0, 52)], GOTHIC)        # central tower
    for i in range(3):
        s.arch(x + 81 + i * 5, y + 33, 2.6, 11)
    tx = x + 18                                                # Victoria Tower
    s.block(tx - 13, 26, 74, y, GOTHIC)
    for b, h in ((2, 18), (26, 16), (47, 19)):
        for i in range(3):
            s.arch(tx - 8 + i * 8, y + b, 4.4, h)
    for dx in (-13, 13):
        spirelet(s, tx + dx, y + 66, 5, 24)
    s.line([(tx, y + 74), (tx, y + 100)], 0.6)
    s.poly([(tx, y + 99), (tx + 11, y + 98), (tx + 11, y + 92), (tx, y + 93)], s.mat((36, 62, 128)))
    s.line([(tx, y + 99), (tx + 11, y + 92)], 0.9, s.mat((248, 246, 244)))
    s.line([(tx, y + 93), (tx + 11, y + 98)], 0.9, s.mat((248, 246, 244)))
    s.line([(tx + 5.5, y + 98.5), (tx + 5.5, y + 92.5)], 1.1, s.mat((206, 44, 56)))
    s.line([(tx, y + 96), (tx + 11, y + 95)], 1.1, s.mat((206, 44, 56)))


def big_ben(s, x, y):
    s.block(x - 8, 16, 78, y, GOTHIC)
    for k in range(4):
        s.rect(x - 6.4 + k * 3.8, y + 4, 1.6, 70, s.mat((196, 164, 116)))
    for b in (18, 36, 54, 72):
        s.rect(x - 8.4, y + b, 16.8, 1, s.mat((244, 222, 178)))
    s.block(x - 10, 20, 21, y + 78, GOTHIC)
    face = (255, 246, 206) if s.night > 0.4 else s.mat((250, 246, 232))
    s.poly(s.curve(x, y + 88.6, 8.6, 8.6, 0, 360, 30), s.mat(GOLD))
    s.poly(s.curve(x, y + 88.6, 7.6, 7.6, 0, 360, 30), face)
    s.glow(x, y + 88.6, 5, (255, 236, 170), 0.35)
    ink = (52, 54, 74)
    for i in range(12):
        a = math.radians(i * 30)
        s.line([(x + 5.9 * math.cos(a), y + 88.6 + 5.9 * math.sin(a)), (x + 7 * math.cos(a), y + 88.6 + 7 * math.sin(a))], 0.5, ink)
    s.line([(x, y + 88.6), (x - 3.4, y + 91)], 0.9, ink)
    s.line([(x, y + 88.6), (x + 2.4, y + 94)], 0.7, ink)
    s.rect(x - 11, y + 99, 22, 1.6, s.mat(GOLD))
    s.solid(x, y + 100.6, [(10, 0), (6.4, 9)], SLATE)
    s.block(x - 6, 12, 6, y + 109, GOTHIC)
    for i in range(4):
        s.arch(x - 4.4 + i * 2.9, y + 109.6, 1.7, 4.8)
    s.solid(x, y + 115, [(7, 0), (3, 11), (0, 24)], SLATE)
    s.line([(x, y + 138), (x, y + 145)], 0.6, s.mat(GOLD))
    for dx in (-9.4, 9.4):
        s.poly([(x + dx - 1.2, y + 99), (x + dx, y + 107), (x + dx + 1.2, y + 99)], s.mat(GOLD))


def london_eye(s, x, y):
    r, cy = 57, y + 66
    rim = s.mat((236, 240, 244))
    for a, b in ((x - 26, 0), (x + 26, 0)):
        s.line([(a, y), (x, cy)], 2, s.mat((222, 226, 232)))
    for i in range(32):
        a = math.radians(i * 11.25)
        s.line([(x, cy), (x + r * math.cos(a), cy + r * math.sin(a))], 0.25, rim + (150,))
    for q, w in ((r, 1.3), (r - 3.6, 0.6)):
        s.line(s.curve(x, cy, q, q, 0, 360, 72), w, rim)
    for i in range(64):
        a = math.radians(i * 5.625)
        k = r - (3.6 if i % 2 else 0)
        b = a + math.radians(5.625)
        q = r - (0 if i % 2 else 3.6)
        s.line([(x + k * math.cos(a), cy + k * math.sin(a)), (x + q * math.cos(b), cy + q * math.sin(b))], 0.3, rim)
    for i in range(32):                                        # the capsules
        a = math.radians(i * 11.25)
        px, py = x + (r + 2.6) * math.cos(a), cy + (r + 2.6) * math.sin(a)
        s.poly(s.curve(px, py, 2.4, 1.5, 0, 360, 10), s.mat((174, 208, 228)))
        s.glow(px, py, 1, (190, 120, 255))
    s.poly(s.curve(x, cy, 3, 3, 0, 360, 14), rim)


def st_pauls(s, x, y):
    s.block(x - 50, 100, 26, y, STONE, split=0.8)
    for i in range(11):
        s.arch(x - 45 + i * 9, y + 3, 3.6, 8)
        s.arch(x - 45 + i * 9, y + 14, 3.6, 8)
    for dx in (-44, -30):                                      # west towers
        s.block(x + dx - 5, 10, 38, y, STONE)
        s.arch(x + dx, y + 27, 4, 8)
        s.solid(x + dx, y + 38, [(4.4, 0), (4, 7), (2.6, 11), (0, 18)], STONE)
    s.block(x - 21, 42, 14, y + 26, STONE)
    for i in range(10):                                        # colonnade round the drum
        s.rect(x - 19.4 + i * 4.2, y + 27, 1.3, 11, s.mat((250, 246, 236)))
        s.rect(x - 18 + i * 4.2, y + 27, 2.4, 10, s.mat((130, 126, 132)))
    s.rect(x - 22.6, y + 39, 45.2, 1.6, s.mat((248, 244, 234)))
    s.block(x - 17, 34, 6, y + 40, STONE)
    s.dome(x, y + 46, 17.6, 20, (148, 164, 174), finial=False)
    s.ribs(x, y + 46, 17.6, 20, (112, 128, 142))
    s.block(x - 4, 8, 9, y + 65, STONE)
    s.solid(x, y + 74, [(3.4, 0), (1.6, 4), (0, 5)], (148, 164, 174))
    s.poly(s.curve(x, y + 80, 1.5, 1.5, 0, 360, 12), s.mat(GOLD))
    s.line([(x, y + 81), (x, y + 87)], 0.7, s.mat(GOLD))
    s.line([(x - 1.8, y + 85), (x + 1.8, y + 85)], 0.7, s.mat(GOLD))


def shard(s, x):
    left, right = s.faces((164, 194, 212))
    s.poly([(x - 20, 0), (x - 2.4, 146), (x - 0.6, 138), (x + 2, 0)], left)
    s.poly([(x + 20, 0), (x + 1.6, 150), (x - 0.6, 138), (x + 2, 0)], right)
    for j in range(1, 34):
        y = j * 4
        w = 20 * (1 - y / 152)
        s.line([(x - w, y), (x + w, y)], 0.25, s.mat((214, 230, 238)) + (120,))
    s.line([(x + 2, 0), (x - 0.6, 138)], 0.5, s.mat((232, 242, 248)))
    s.panes(x - 11, 0, 22, 70, chance=0.5)
    s.glow(x, 144, 1.6, (255, 250, 230))


def gherkin(s, x):
    prof = [(11, 0), (13.6, 18), (14.4, 34), (13.4, 52), (10.6, 68), (6.4, 80), (2.4, 86), (0, 87.6)]
    s.solid(x, 0, prof, (96, 134, 158))
    def at(h):
        for (a, b), (c, d) in zip(prof, prof[1:]):
            if b <= h <= d: return a + (c - a) * (h - b) / (d - b)
        return 0
    for k in range(-5, 6):                                     # spiral glazing
        for f in (1, -1):
            s.line([(x + f * at(h) * math.sin(k * 0.5 + h * 0.028), h) for h in range(0, 87, 5) if abs(k * 0.5 + h * 0.028) < 1.57], 0.6, s.mat((196, 220, 230)))
    s.panes(x - 11, 0, 22, 66, chance=0.45)


def tower_bridge(s, x0, x1, y):
    a, b = x0 + (x1 - x0) * 0.32, x0 + (x1 - x0) * 0.68
    blue, pale = s.mat(BLUE), s.mat((238, 242, 244))
    s.rect(x0, y + 11, x1 - x0, 3, blue)
    s.rect(x0, y + 13.4, x1 - x0, 1, pale)
    for p, q in ((x0, a), (b, x1)):                            # suspension chains of the side spans
        lo, hi = (p, q) if p == x0 else (q, p)
        pts = [(lo + (hi - lo) * i / 14, y + 16 + 32 * (i / 14) ** 1.9) for i in range(15)]
        s.line(pts, 2, blue)
        s.line([(px, py + 1.4) for px, py in pts], 0.5, pale)
        for px, py in pts[1:-1]:
            s.line([(px, py), (px, y + 14)], 0.45, pale)
    for h in (49, 56):                                         # high walkways
        s.rect(a, y + h, b - a, 2.2, blue)
        s.rect(a, y + h + 1.8, b - a, 0.6, pale)
    n = 12
    for i in range(n):
        u, v = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        s.line([(u, y + 50), (v, y + 57)], 0.4, pale)
        s.line([(v, y + 50), (u, y + 57)], 0.4, pale)
    for t in (a, b):
        s.block(t - 16, 32, 11, y - 3, (206, 196, 180))
        s.block(t - 11, 22, 58, y + 8, STONE)
        s.arch(t, y + 14, 11, 17)
        for bb in (36, 47):
            for dx in (-5, 0, 5):
                s.arch(t + dx, y + bb, 2.6, 7)
        s.rect(t - 11.6, y + 33, 23.2, 1, s.mat((248, 244, 234)))
        for dx in (-11, 11):                                   # corner turrets
            s.block(t + dx - 2.4, 4.8, 62, y + 8, STONE)
            s.poly([(t + dx - 3, y + 70), (t + dx, y + 83), (t + dx + 3, y + 70)], s.mat(SLATE))
            s.line([(t + dx, y + 82), (t + dx, y + 87)], 0.4, s.mat(GOLD))
        s.poly([(t - 11, y + 66), (t - 3, y + 86), (t + 3, y + 86), (t + 11, y + 66)], s.mat(SLATE))
        s.block(t - 3.4, 6.8, 9, y + 66, STONE)
        s.arch(t, y + 67, 3, 6)
        s.line([(t, y + 86), (t, y + 95)], 0.6, s.mat(GOLD))
    for i in range(16):
        s.glow(x0 + (x1 - x0) * i / 15, y + 15.4, 0.7)


def paint(s):
    s.depth(0.62)
    s.flats(0, 1000, 10, 28, seed=7, colors=FLATS)
    s.depth(0.4)
    s.skyline(560, 760, 30, 74, seed=8)
    s.depth(0.22)
    s.glass(622, 22, 104, 0, (120, 152, 176), slant=20)        # the Cheesegrater
    s.glass(700, 18, 92, 0, GLASS, slant=-6)
    s.poly([(662, 0), (660, 60), (657, 88), (690, 92), (686, 60), (684, 0)], s.faces((150, 176, 192))[1])    # the Walkie-Talkie
    s.panes(662, 0, 22, 84)
    gherkin(s, 594)
    s.depth(0.14)
    s.floodlight(0.35)
    shard(s, 958)
    s.floodlight(0.6)
    s.flats(420, 720, 9, 20, seed=11, colors=FLATS)
    st_pauls(s, 494, 5)
    s.floodlight(0)
    s.depth(0.08)
    s.trees(210, 1000, 8, 13, 0, seed=5, gap=9)
    s.floodlight(0.4)
    london_eye(s, 330, -2)
    s.floodlight(0.65)
    s.depth(0.03)
    parliament(s, 26, 1)
    big_ben(s, 222, 1)
    s.floodlight(0)
    s.rect(0, -7, 1000, 8, s.mat((206, 196, 178)))
    s.rect(0, 0.4, 1000, 0.9, s.mat((236, 230, 216)))
    for x in range(12, 1000, 27):
        s.lamp(x, 8, 0, 0.7)
    for x in range(6, 730, 22):                                # plane trees and arches along the embankment
        s.poly(s.curve(x + 6, -7, 5, 4, 0, 180, 10), s.mat((150, 140, 130)))
    s.depth(0)
    s.floodlight(0.6)
    tower_bridge(s, 690, 1012, -9)
    s.floodlight(0)
    s.river(-7, (92, 116, 122))
    s.floodlight(0.6)
    tower_bridge(s, 690, 1012, -9)
    s.floodlight(0)
    for x, y, k, c in ((560, -24, 46, (206, 52, 56)), (300, -34, 56, (40, 70, 120))):      # river boats
        s.poly([(x - k * 0.5, y + 3), (x - k * 0.44, y - 2.4), (x + k * 0.44, y - 2.4), (x + k * 0.56, y + 3.6)], s.mat(c))
        s.poly([(x - k * 0.42, y + 3), (x - k * 0.4, y + 9), (x + k * 0.3, y + 9), (x + k * 0.4, y + 3)], s.mat((248, 248, 244)))
        for i in range(9):
            s.rect(x - k * 0.37 + i * k * 0.077, y + 4.4, k * 0.05, 2.8, (255, 214, 140) if s.night > 0.5 else s.mat((86, 116, 146)))
    s.dim_bottom(-48, 0.6)
