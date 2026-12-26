"""Dubai: Burj Khalifa, Burj Al Arab, the Museum of the Future and the Dubai Frame on the Gulf."""
import math, random

NAME, LAT, LON, TZ = "Dubai", 25.2048, 55.2708, "Asia/Dubai"
NAME_AR, METHOD = "دبي", "dubai"

STEEL = (188, 200, 212)
WHITE = (246, 246, 244)
GOLD = (222, 176, 84)
SEA = (34, 134, 158)


def burj_khalifa(s, x):
    """Setbacks spiral up the three wings, so the steps alternate from side to side."""
    left, right = s.faces(STEEL)
    sides = {-1: [(25, 22), (21, 44), (17, 68), (13.4, 92), (9.8, 116), (6.4, 138)],
             1: [(25, 14), (22, 34), (18.4, 56), (15, 80), (11.4, 104), (8, 127)]}
    for side, fill in ((-1, left), (1, right)):
        pts, y = [(x, 0)], 0
        for w, top in sides[side]:
            pts += [(x + side * w, y), (x + side * w, top)]
            y = top
        s.poly(pts + [(x + side * 4, y), (x + side * 4, 152), (x, 152)], fill)
        for w, top in sides[side]:                             # bright fin at every setback
            s.line([(x + side * (w - 0.5), max(0, top - 24)), (x + side * (w - 0.5), top)], 0.6, s.mat((228, 236, 242)))
            s.rect(x + side * w - (0 if side < 0 else 4), top - 1.2, 4, 1.2, s.mat((112, 138, 168)))
    for w in (3, 8.4, 13, 17.6):
        for side in (-1, 1):
            top = max([t for ww, t in sides[side] if ww > w] or [150])
            s.line([(x + side * w, 0), (x + side * w, top)], 0.3, s.mat((108, 138, 172)) + (150,))
    sheen = s.mat((232, 240, 246)) + (70,)
    for y in range(4, 150, 4):
        a = max(w for w, t in sides[-1] + [(4, 160)] if t > y)
        b = max(w for w, t in sides[1] + [(4, 160)] if t > y)
        s.line([(x - a, y), (x + b, y)], 0.25, sheen)
    for y0, y1, w in ((0, 40, 40), (40, 90, 26), (90, 138, 13)):
        s.panes(x - w / 2, y0, w, y1 - y0, chance=0.5)
    s.solid(x, 152, [(3.2, 0), (2.6, 7), (1.4, 8), (0.9, 18), (0.2, 26)], STEEL)
    s.glow(x, 177, 0.9, (255, 90, 80))


def museum(s, x, y):
    """The silver torus written over with calligraphy, on its green hill."""
    s.poly([(x - 48, y - 1), (x - 30, y + 9), (x, y + 13), (x + 30, y + 9), (x + 48, y - 1)], s.mat((118, 150, 92)))
    tilt = math.radians(14)

    def ring(rx, ry, cx=0, cy=0, n=48):
        out = []
        for i in range(n):
            a = 2 * math.pi * i / n
            u, v = cx + rx * math.cos(a), cy + ry * math.sin(a)
            out.append((x + u * math.cos(tilt) - v * math.sin(tilt), y + 35 + u * math.sin(tilt) + v * math.cos(tilt)))
        return out
    left, right = s.faces(STEEL)
    s.poly(ring(35, 25), left if s.sun_left else right)
    s.poly(ring(35, 25)[-14:] + ring(35, 25)[:12] + ring(20, 25, 8)[:12][::-1] + ring(20, 25, 8)[-14:][::-1], right if s.sun_left else left)
    hole = ring(17.5, 10, 5, 2)
    ink = (255, 236, 190) if s.night > 0.5 else s.mat((74, 88, 112))
    rnd = random.Random(6)
    for _ in range(64):                                        # looping strokes of script
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.62, 0.92)
        cx, cy = 35 * r * math.cos(a), 25 * r * math.sin(a)
        if ((cx - 5) / 21) ** 2 + ((cy - 2) / 13) ** 2 < 1: continue
        w, h = rnd.uniform(1.6, 3.4), rnd.uniform(1, 2.4)
        px, py = x + cx * math.cos(tilt) - cy * math.sin(tilt), y + 35 + cx * math.sin(tilt) + cy * math.cos(tilt)
        s.line(s.curve(px, py, w, h, rnd.uniform(0, 180), rnd.uniform(220, 400), 9), 0.65, ink)
        if rnd.random() < 0.5: s.line([(px + w, py), (px + w + 0.4, py + h * 2)], 0.6, ink)
    s.poly(hole, s.sky)
    s.line(hole + hole[:1], 1.0, s.mat((112, 124, 146)))


def frame(s, x):
    """The Dubai Frame: a golden picture frame 48 storeys high."""
    left, right = s.faces(GOLD)
    for a, w in ((x - 28, 10), (x + 18, 10)):
        s.rect(a, 0, w, 82, left)
        s.rect(a + w * 0.72, 0, w * 0.28, 82, right)
    s.rect(x - 28, 74, 56, 9, left)
    s.rect(x - 18, 74, 36, 1.6, right)
    s.rect(x - 30, 0, 60, 7, left)
    line = s.mat((166, 118, 50))
    for a in (x - 28, x + 18):                                 # interlocking rings of the cladding
        for j in range(17):
            s.line(s.curve(a + 5, 6 + j * 4.2, 3.4, 2.7, 0, 360, 12), 0.3, line)
    for i in range(10):
        s.line(s.curve(x - 20 + i * 4.5, 79, 2.8, 2.8, 0, 360, 12), 0.3, line)
    for y in range(8, 80, 12):
        s.glow(x - 23, y, 0.7)
        s.glow(x + 23, y, 0.7)


def burj_al_arab(s, x, y):
    """The sail hotel on its island: mast, curved exoskeleton, white fabric, helipad."""
    s.poly([(x - 46, y - 4), (x - 38, y + 3), (x + 28, y + 3), (x + 36, y - 4)], s.mat((214, 200, 176)))
    bow = lambda t: x + 14 - 46 * (1 - t ** 1.9) ** 0.72       # leading edge of the sail
    H = 88
    edge = [(bow(i / 24), y + 3 + H * i / 24) for i in range(25)]
    left, right = s.faces(WHITE)
    s.poly([(x + 14, y + 3)] + edge, left)
    mid = [(x + 14 - (x + 14 - px) * 0.42, py) for px, py in edge]
    s.poly([(x + 14, y + 3)] + mid, right if s.sun_left else s.mat((226, 230, 236)))
    for i in range(1, 9):                                      # floors of the glass wing, then the fabric bands
        t = i / 9.6
        s.line([(bow(t), y + 3 + H * t), (x + 14 - (x + 14 - bow(t)) * 0.42, y + 3 + H * t)], 0.7, s.mat((92, 134, 176)))
        s.line([(x + 14 - (x + 14 - bow(t)) * 0.42, y + 3 + H * t), (x + 14, y + 3 + H * (t + 0.03))], 0.35, s.mat((170, 178, 194)))
    s.line(edge, 1.6, s.mat((250, 250, 250)))
    for a, b in ((0.0, 0.34), (0.34, 0.66), (0.66, 0.96)):     # the diagonal trusses
        s.line([(bow(a), y + 3 + H * a), (x + 14, y + 3 + H * b)], 0.8, s.mat((238, 240, 244)))
    s.rect(x + 13, y + 3, 3, 98, s.mat((236, 238, 242)))
    s.line([(x + 14.5, y + 100), (x + 14.5, y + 118)], 0.7, s.mat((236, 238, 242)))
    s.poly([(x - 10, y + 79), (x + 6, y + 77), (x + 6, y + 80), (x - 10, y + 80.6)], s.mat((206, 212, 220)))
    for i in range(1, 9):
        t = i / 9.6
        for k in (0.62, 0.78, 0.92):
            s.glow(x + 14 - (x + 14 - bow(t)) * k, y + 5 + H * t, 0.6, strength=0.8)
    if s.night: s.poly([(x + 14, y + 3)] + mid, (96, 160, 255, int(70 * s.night)))
    s.glow(x + 14.5, y + 118, 0.9, (255, 90, 80))
    s.line([(x + 30, y), (x + 78, y - 2)], 1.4, s.mat((206, 194, 174)))


def paint(s):
    s.depth(0.6)
    s.skyline(0, 1000, 16, 52, seed=141)
    s.depth(0.4)
    s.skyline(230, 660, 34, 82, seed=147)
    s.skyline(690, 1000, 14, 44, seed=149)
    s.depth(0.2)
    for x, h in ((566, 86), (590, 78)):                        # Emirates Towers
        s.glass(x, 17, h * 0.86, 0, STEEL, slant=16)
        s.line([(x + 17, h * 0.86 + 16), (x + 17, h * 0.86 + 32)], 0.6)
    s.floodlight(0.55)
    burj_khalifa(s, 440)
    s.depth(0.1)
    s.floodlight(0.8)
    frame(s, 122)
    museum(s, 268, 0)
    s.floodlight(0)
    s.depth(0.04)
    s.trees(0, 1000, 5, 8, 0, seed=8, gap=9)
    s.rect(0, -7, 1000, 8, s.land((240, 218, 178)))             # the beach
    s.rect(0, 0.4, 1000, 0.9, s.land((250, 238, 212)))
    for i, x in enumerate(range(8, 1000, 31)):
        s.date_palm(x + (i * 7) % 11, 13 + (i * 5) % 7, -1)
    rnd = random.Random(2)
    for _ in range(26):                                        # parasols
        x = rnd.uniform(10, 760)
        s.poly([(x - 2.4, -2.4), (x, -0.8), (x + 2.4, -2.4)], s.mat(rnd.choice(((214, 78, 60), (62, 128, 176), (250, 246, 236)))))
        s.line([(x, -1), (x, -4.6)], 0.3)
    s.floodlight(0.7)
    s.depth(0.02)
    burj_al_arab(s, 836, -5)
    s.floodlight(0)
    s.river(-7, SEA)
    s.depth(0)
    s.rocks(786, 878, -8, 4, 2, 4)
    s.surf(9)
    s.dhow(330, -22, 24)
    s.dhow(612, -28, 32, flip=True)
    s.dhow(196, -42, 44, flip=True)
    s.dim_bottom(-52, 0.55)
