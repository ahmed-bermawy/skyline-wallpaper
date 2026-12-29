"""Marsa Matrouh: the Sails on the Corniche, Al-Awwam Mosque and yachts in the turquoise lagoon."""
import math, random

from scene import lerp

NAME, LAT, LON, TZ = "Marsa Matrouh", 31.3525, 27.2361, "Africa/Cairo"
NAME_AR, METHOD = "مرسى مطروح", "egypt"
ALIASES = ("matrouh", "matruh", "marsa matruh", "mersa matruh", "مطروح")

TEAL = (38, 172, 190)
CREAM = (240, 230, 208)
ORANGE = (246, 174, 84)
MARBLE = (240, 232, 214)
SEA = (22, 128, 172)
SHALLOWS = (104, 222, 216)
SAND = (246, 232, 204)


def paint_of(s, color):
    """The paint of the Sails. White lamps light it at night, so the teal stays teal; floodlight() is warm and turns it green."""
    return lerp(s.mat(color), [c * 0.92 for c in color], 0.8 * s.night)


def sail(s, x, y, h, left, right, slant, cuts, edge):
    """One curved shell with slanted bands. left and right give its sides for t from 0 (ground) to 1 (tip)."""
    def at(u, t):                                              # u runs across the shell, t up along it
        t += slant * (u - 0.5) * min(1, t * 3) * (1 - t ** 5) - 0.03 * (2 * u - 1) ** 2 * t ** 20    # level at the ground, blunt at the tip
        a, b = left(t), right(t)
        return x + a + (b - a) * u, y + h * t

    def strip(u0, u1, t0, t1, fill):
        n = 14
        s.poly([at(u0, t0 + (t1 - t0) * i / n) for i in range(n + 1)] + [at(u0 + (u1 - u0) * i / 6, t1) for i in range(7)]
               + [at(u1, t1 - (t1 - t0) * i / n) for i in range(n + 1)] + [at(u1 + (u0 - u1) * i / 6, t0) for i in range(7)], fill)

    for t0, t1, c in zip((0,) + cuts, cuts + (1,), (TEAL, ORANGE, CREAM, TEAL)):
        strip(0, 1, t0, t1, paint_of(s, c))
    u0, u1, c = edge                                           # the thickness of the shell
    strip(u0, u1, 0, 0.97, paint_of(s, c))
    strip(*((0.62, 1) if s.sun_left else (0, 0.38)), 0, 1, (20, 30, 70, 34))


def sails(s, x, y):
    """Three painted concrete sails, standing on pointed arches by the sea."""
    sail(s, x, y, 93, lambda t: -9 + 8 * t ** 3, lambda t: 6 - 3 * t ** 3, 0.05, (0.40, 0.62, 0.82), (0, 0.3, CREAM))
    sail(s, x, y, 83, lambda t: -35 - 6 * t ** 3, lambda t: -8 - 23 * t ** 2.4, -0.12, (0.42, 0.60, 0.80), (0, 0.17, CREAM))
    sail(s, x, y, 102, lambda t: -5 + 30 * t ** 2.7, lambda t: 25 + 13 * t ** 3, -0.10, (0.40, 0.66, 0.84), (0.9, 1, ORANGE))
    inside = lerp(s.mat((112, 164, 184)), (255, 206, 120), 0.75 * s.night)
    for dx, w, h in ((-19, 12, 19), (9.5, 19, 24)):
        s.arch(x + dx, y, w + 5, h + 5, paint_of(s, CREAM))
        s.arch(x + dx, y, w, h, inside)


def entrance(s, x, y):
    """The plinth, the lit steps and the iron arch with the name of the city."""
    s.rect(x - 52, y - 3.4, 104, 4, s.land((222, 208, 182)))
    s.rect(x - 52, y + 0.2, 104, 0.7, s.land((250, 242, 224)))
    for i in range(5):
        s.rect(x - 11 - i * 0.8, y - 0.6 - i * 1.1, 22 + i * 1.6, 1.0, lerp(s.land((236, 220, 186)), (255, 216, 116), 0.6 * s.night))
    iron = s.mat((52, 54, 66))
    for r in (12.6, 11.2):
        s.line([(x - r, y - 5)] + s.curve(x, y + 7, r, r * 0.72, 180, 0, 18) + [(x + r, y - 5)], 0.55, iron)
    s.rect(x - 6, y - 3.4, 12, 2.2, s.mat((36, 84, 156)))
    for i in range(6):
        s.rect(x - 4.8 + i * 1.7, y - 2.7, 1.0, 0.8, s.mat((244, 246, 250)))
    for dx in (-46, -38, -30, -22, 22, 30, 38, 46):
        s.glow(x + dx, y + 1, 0.9)


def awwam_minaret(s, x, y):
    s.solid(x, y, [(9, 0), (9, 20), (5.6, 29)], MARBLE)         # flaring base
    s.solid(x, y + 28, [(5.6, 0), (5.0, 24), (7.4, 29), (7.4, 33), (4.4, 33.4), (4.2, 50), (6, 53), (6, 56), (2, 56.4)], MARBLE)
    groove, shadow = s.mat((206, 190, 164)), s.mat((182, 160, 134))
    for dx in (-2.4, 2.4):                                     # long niches
        s.arch(x + dx, y + 31, 1.5, 19, groove)
    s.arch(x, y + 5, 4.4, 17, groove)
    for w, b in ((7.4, 57), (6, 81)):                          # carved balconies
        s.rect(x - w, y + b, 2 * w, 0.6, shadow)
        for i in range(6):
            s.rect(x - w + 0.7 + i * (2 * w - 1.4) / 6, y + b + 1.2, w * 0.2, 1.7, shadow)
    for j in range(5):
        s.rect(x - 4.2, y + 64 + j * 3, 8.4, 0.25, groove)
    s.rect(x - 1.6, y + 84, 3.2, 10, shadow)                   # open lantern on columns
    for dx in (-3.4, -1.2, 1.2, 3.4):
        s.rect(x + dx - 0.45, y + 84, 0.9, 10, s.mat(MARBLE))
    s.solid(x, y + 94, [(4, 0), (5, 2.4), (5, 4.2), (1.8, 5), (3.2, 8.4), (2.8, 11.4), (1, 15), (0, 16.4)], MARBLE)
    s.line([(x, y + 110), (x, y + 116)], 0.5, s.mat((70, 74, 72)))
    for b in (60, 84, 95):
        s.glow(x, y + b, 1.3, (130, 255, 160))


def awwam(s, x, y):
    """Al-Awwam Mosque: a ribbed dome between two tall minarets."""
    s.block(x - 17, 34, 38, y, MARBLE)                         # drum and dome
    for i in range(5):
        s.arch(x - 12.8 + i * 6.4, y + 40, 3.2, 7, s.mat(MARBLE))
    s.block(x - 15, 30, 11, y + 38, MARBLE)
    for i in range(5):
        s.arch(x - 11.6 + i * 5.8, y + 40, 2.8, 7)
    s.rect(x - 16.4, y + 49, 32.8, 1.2, s.mat((252, 246, 232)))
    s.dome(x, y + 50, 15.4, 18, MARBLE, pointed=True)
    s.ribs(x, y + 50, 15, 17.6, (202, 186, 158), at=(-0.86, -0.66, -0.44, -0.22, 0, 0.22, 0.44, 0.66, 0.86))
    s.block(x - 52, 104, 27, y, MARBLE, split=0.86)            # prayer hall
    s.battlement(x - 52, 104, 1.6, y + 27, 1.0, MARBLE, split=0.86)
    s.rect(x - 52, y + 23.6, 104, 0.7, s.mat((206, 190, 164)))
    for dx in (-45, -22, 22, 45):                              # latticed windows in threes
        for k in (-3.2, 0, 3.2):
            s.arch(x + dx + k, y + 11, 2.3, 9)
        s.rect(x + dx - 5.4, y + 9.6, 10.8, 0.7, s.mat((206, 190, 164)))
        s.rect(x + dx - 4.6, y + 2, 9.2, 5, s.mat((186, 176, 160)))
    for side in (-1, 1):
        awwam_minaret(s, x + side * 33.5, y)
    s.block(x - 12, 24, 33, y, MARBLE)                         # portal
    s.battlement(x - 12, 24, 1.4, y + 33, 1.0, MARBLE)
    s.arch(x, y, 14, 29, s.mat((212, 196, 168)))
    s.arch(x, y, 9, 21)


def hull_light(s, x, y, w, color):
    """What a yacht throws on the water: a dark waterline, its broken reflection and, at night, the glow of underwater lamps."""
    s.poly(s.curve(x, y, w * 0.52, w * 0.022, 0, 360), (10, 30, 60, 80))
    for i in range(5):
        k = w * (0.44 - i * 0.05)
        s.rect(x - k + (i % 2) * w * 0.03, y - w * (0.035 + i * 0.022), 2 * k, w * 0.009, s.mat(color) + (92 - i * 16,))
    if s.night:
        for q, a in ((0.5, 40), (0.4, 60), (0.28, 70)):
            s.poly(s.curve(x, y - w * 0.01, w * q, w * q * 0.11, 0, 360), (70, 226, 255, int(a * s.night)))


def motor_yacht(s, x, y, k, flip=False, hull=(250, 250, 248)):
    """A sleek motor yacht with raked bow, tinted glass and a flybridge; k is its length."""
    f = -1 if flip else 1
    P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
    white, shade = s.mat((252, 252, 250)), s.mat((206, 214, 226))
    glass = lerp(s.mat((34, 52, 76)), (255, 214, 142), 0.85 * s.night)
    hull_light(s, x, y, k, hull)
    s.poly(P((-0.5, 0.035), (-0.47, -0.012), (0.36, -0.012), (0.46, 0.06), (0.56, 0.135), (0.3, 0.118), (-0.1, 0.09), (-0.44, 0.085)), s.mat(hull))
    s.poly(P((-0.475, -0.002), (-0.47, -0.012), (0.36, -0.012), (0.375, -0.002)), s.mat((186, 52, 56)))              # antifouling
    s.poly(P((-0.49, 0.03), (-0.485, 0.02), (0.4, 0.02), (0.415, 0.03)), s.mat((212, 172, 92)))                        # gold line
    for i in range(6):
        s.poly(P((-0.26 + i * 0.09, 0.05), (-0.255 + i * 0.09, 0.068), (-0.2 + i * 0.09, 0.072), (-0.205 + i * 0.09, 0.052)), glass)
    s.poly(P((-0.52, 0.02), (-0.52, 0.03), (-0.42, 0.034), (-0.42, 0.02)), s.mat((176, 124, 78)))                      # teak swim platform
    s.poly(P((-0.4, 0.085), (-0.38, 0.165), (0.1, 0.172), (0.3, 0.118), (-0.1, 0.09)), white)                          # main deck
    s.poly(P((-0.3, 0.105), (-0.29, 0.148), (0.09, 0.154), (0.2, 0.122), (0.0, 0.108)), glass)
    for a in (-0.18, -0.06, 0.05):
        s.line(P((a, 0.106), (a + 0.012, 0.152)), 0.012 * k, white)
    s.poly(P((-0.42, 0.165), (-0.42, 0.178), (0.1, 0.182), (0.13, 0.166)), white)                                      # overhanging roof
    s.poly(P((-0.42, 0.165), (-0.42, 0.17), (0.12, 0.173), (0.13, 0.166)), shade)
    s.poly(P((-0.26, 0.178), (-0.24, 0.24), (-0.02, 0.244), (0.09, 0.182)), white)                                     # bridge deck
    s.poly(P((-0.21, 0.19), (-0.2, 0.226), (-0.03, 0.23), (0.05, 0.19)), glass)
    s.poly(P((-0.3, 0.24), (-0.3, 0.25), (-0.03, 0.254), (-0.01, 0.242)), white)
    s.poly(P((-0.2, 0.25), (-0.15, 0.32), (-0.11, 0.32), (-0.13, 0.25)), shade)                                        # radar arch
    s.poly(P((-0.19, 0.316), (-0.19, 0.326), (-0.08, 0.326), (-0.08, 0.316)), white)
    s.ball(*P((-0.155, 0.342))[0], 0.018 * k, (244, 246, 250))
    s.line(P((-0.11, 0.326), (-0.12, 0.42)), 0.006 * k, white)
    for a, b, c, d in ((0.18, 0.112, 0.54, 0.165), (-0.43, 0.085, -0.4, 0.085)):                                       # bow rail
        s.line(P((a, b + 0.035), (c, d)), 0.005 * k, shade)
    for i in range(5):
        s.line(P((0.22 + i * 0.075, 0.113 + i * 0.006), (0.22 + i * 0.075, 0.153 + i * 0.0045)), 0.004 * k, shade)
    s.poly(P((-0.49, 0.085), (-0.49, 0.18), (-0.485, 0.18), (-0.485, 0.085)), shade)                                   # ensign
    for i, c in enumerate(((206, 48, 52), (248, 246, 240), (40, 40, 46))):
        s.poly(P((-0.49, 0.18 - i * 0.017), (-0.56, 0.176 - i * 0.017), (-0.56, 0.159 - i * 0.017), (-0.49, 0.163 - i * 0.017)), s.mat(c))
    s.glow(*P((-0.12, 0.42))[0], 0.012 * k)
    for a in (-0.38, -0.28, -0.18, -0.08, 0.02):
        s.glow(*P((a, 0.164))[0], 0.006 * k)
    s.glow(*P((0.55, 0.14))[0], 0.01 * k, (150, 255, 170))


def sailing_yacht(s, x, y, k, flip=False, hull=(24, 48, 92)):
    """A tall racing yacht under full sail; k is the height of its mast."""
    f = -1 if flip else 1
    P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
    white, seam = s.mat((252, 250, 244)), s.mat((206, 208, 214))
    hull_light(s, x, y, k * 0.8, (252, 250, 244))
    s.poly(P((-0.4, 0.075), (-0.36, -0.012), (0.3, -0.012), (0.47, 0.088), (0.2, 0.072), (-0.2, 0.068)), s.mat(hull))
    s.poly(P((-0.365, 0.0), (-0.36, -0.012), (0.3, -0.012), (0.32, 0.0)), s.mat((186, 52, 56)))
    s.poly(P((-0.395, 0.062), (-0.392, 0.054), (0.41, 0.058), (0.43, 0.068)), s.mat((212, 172, 92)))
    s.poly(P((-0.4, 0.075), (-0.2, 0.068), (0.2, 0.072), (0.47, 0.088), (0.2, 0.082), (-0.2, 0.078)), s.mat((190, 140, 90)))    # teak deck
    s.poly(P((-0.16, 0.078), (-0.13, 0.108), (0.08, 0.108), (0.17, 0.08)), white)                                      # cabin
    for i in range(4):
        s.poly(P((-0.1 + i * 0.05, 0.086), (-0.1 + i * 0.05, 0.098), (-0.066 + i * 0.05, 0.098), (-0.066 + i * 0.05, 0.086)),
               lerp(s.mat((40, 58, 84)), (255, 214, 142), 0.85 * s.night))
    mast = lambda t: (0.03, 0.09 + 0.91 * t)
    leech = [(-0.36 + 0.36 * t - 0.055 * (1 - (2 * t - 1) ** 2), 0.15 + 0.83 * t) for t in (i / 10 for i in range(11))]
    s.poly(P((0.022, 0.15), *leech, (0.022, 0.98)), white)                                                             # mainsail
    s.poly(P((0.022, 0.15), *[(a * 0.42, b) for a, b in leech], (0.022, 0.98)), s.mat((230, 232, 236)))
    for t in (0.2, 0.4, 0.6, 0.8):                                                                                     # battens
        a, b = leech[int(t * 10)]
        s.line(P((a, b), (0.02, b + 0.03)), 0.005 * k, seam)
    luff = [(0.44 - 0.4 * t, 0.12 + 0.76 * t) for t in (0, 0.5, 1)]
    foot = [(-0.02 + 0.06 * t + 0.07 * math.sin(math.pi * t), 0.14 + 0.74 * t) for t in (i / 10 for i in range(11))]
    s.poly(P(*luff, *foot[::-1]), s.mat((244, 246, 248)))                                                              # genoa
    s.poly(P(luff[0], luff[1], luff[2], (0.16, 0.5)), white)
    s.poly(P((0.36, 0.19), (0.31, 0.275), (0.075, 0.275), (0.07, 0.19)), s.mat(TEAL))                                  # its coloured band
    s.line(P(mast(0), mast(1)), 0.012 * k, s.mat((176, 182, 192)))
    s.line(P((0.03, 0.13), (-0.37, 0.14)), 0.014 * k, s.mat((176, 182, 192)))
    s.line(P((0.46, 0.09), (0.03, 0.97)), 0.004 * k, seam)
    s.poly(P((0.03, 1.0), (-0.05, 1.012), (0.03, 1.03)), s.mat(ORANGE))                                                # pennant
    s.glow(*P((0.03, 1.0))[0], 0.012 * k)
    s.glow(*P((0.45, 0.1))[0], 0.009 * k, (150, 255, 170))


def parasol(s, x, y, k, color):
    """Beach umbrella with white stripes and its shadow; k is its height."""
    s.poly(s.curve(x + (0.3 if s.sun_left else -0.3) * k, y, k * 0.5, k * 0.08, 0, 360), (30, 26, 50, 60))
    s.rect(x - k * 0.02, y, k * 0.04, k * 0.8, s.mat((236, 232, 224)))
    rim, n = k * 0.52, 6
    for i in range(n):
        a, b = -rim + 2 * rim * i / n, -rim + 2 * rim * (i + 1) / n
        s.poly([(x + a, y + k * 0.7), (x + a * 0.62, y + k * 0.91), (x, y + k), (x + b * 0.62, y + k * 0.91), (x + b, y + k * 0.7)],
               s.land(color if i % 2 else (250, 246, 236), 0.6))


def beach(s, y0, y1):
    """The water turns to turquoise and then to white sand, like El Gharam beach."""
    far, near = s.mat(SEA), s.mat(SHALLOWS)
    top, end = int(s.pt(0, y0)[1]), int(s.pt(0, y1 - 8)[1])
    for y in range(top, end):
        t = (y - top) / (end - top)
        s.d.line([(0, y), (s.W, y)], fill=lerp(far, near, t ** 0.7) + (int(235 * t ** 0.5),))
    rnd = random.Random(6)
    shore = [(i * 25, y1 + rnd.uniform(-1.2, 1.2) - 5 * (i / 40 - 0.5) ** 2 * 4) for i in range(41)]
    s.poly(shore + [(1000, s.bottom), (0, s.bottom)], s.land((222, 200, 166)))                                         # wet sand
    s.line([(x, y + 0.6) for x, y in shore], 1.5, lerp(near, s.mat((255, 255, 255)), 0.85))                            # foam
    s.poly([(x, y - 3.6) for x, y in shore] + [(1000, s.bottom), (0, s.bottom)], s.land(SAND))
    for _ in range(160):                                       # footprints
        x, y = rnd.uniform(0, 1000), rnd.uniform(s.bottom, y1 - 11)
        s.line([(x, y), (x + rnd.uniform(3, 8), y - 0.3)], 0.5, s.mat((196, 170, 138)) + (90,))


def paint(s):
    s.depth(0.6)
    s.rect(0, -7, 1000, 7, s.mat(SEA))                         # the open sea behind the lagoon
    s.poly([(0, -3), (0, 6), (60, 7.5), (130, 5), (210, 5.6), (300, 3), (380, 1), (420, -3)], s.land((224, 204, 170)))
    s.flats(20, 130, 5, 10, seed=81, y=4)                      # the far spit that shelters the bay
    s.flats(400, 1000, 14, 34, seed=82)
    s.depth(0.38)
    pale = ((236, 222, 196), (226, 204, 172), (214, 196, 178), (240, 230, 210))
    s.flats(420, 470, 12, 24, seed=83, colors=pale)
    s.flats(590, 1000, 18, 42, seed=84, colors=pale)
    s.depth(0.2)
    s.flats(840, 1000, 24, 46, seed=86, colors=pale)
    s.trees(600, 1000, 7, 11, 0, seed=5, gap=11)
    # the Corniche
    s.depth(0.05)
    s.poly([(396, -7), (408, 0.6), (1000, 0.6), (1000, -7)], s.land((214, 196, 168)))
    s.rect(406, 0.4, 594, 1.0, s.land((246, 236, 214)))
    s.floodlight(0.6)
    awwam(s, 746, 1)
    s.floodlight(0.75)
    sails(s, 520, 1.6)
    s.floodlight(0.3)
    entrance(s, 520, 1)
    s.floodlight(0)
    for i in range(0, 148):                                    # blue and white kerb
        s.rect(408 + i * 4, -7, 4, 1.2, s.mat((62, 142, 196) if i % 2 else (246, 246, 242)))
    for x, h in ((424, 22), (442, 18), (606, 23), (628, 19), (652, 24), (846, 24), (872, 19), (902, 25), (940, 20), (976, 24)):
        s.date_palm(x, h, 0)
    for x in list(range(414, 466, 24)) + list(range(590, 1000, 26)):
        s.lamp(x, 9, 0.6, 0.6)
    rnd = random.Random(9)
    for _ in range(26):
        s.person(rnd.choice((rnd.uniform(410, 495), rnd.uniform(560, 990))), -4.6, 3.8, rnd.choice(((66, 68, 98), (150, 92, 84), (62, 118, 146), (236, 230, 220))))
    s.river(-7, SEA)
    s.depth(0)
    s.rocks(398, 1000, -8.6, 3, 1.2, 3)
    beach(s, -14, -84)
    sailing_yacht(s, 352, -10, 34, hull=(250, 250, 248))
    sailing_yacht(s, 248, -20, 72)
    motor_yacht(s, 428, -27, 74)
    motor_yacht(s, 652, -22, 50, flip=True, hull=(28, 50, 88))
    sailing_yacht(s, 838, -24, 46, flip=True, hull=(186, 52, 56))
    for x, y, k, c in ((40, -103, 30, ORANGE), (78, -98, 24, TEAL), (196, -98, 26, (214, 78, 60)), (240, -103, 30, TEAL),
                       (790, -98, 26, ORANGE), (836, -103, 30, (62, 142, 196)), (964, -100, 28, (214, 78, 60))):       # between the prayer times
        parasol(s, x, y, k, c)
    if s.day > 0.2:
        for x, y in ((206, -56), (222, -58), (335, -52), (445, -50), (555, -47), (665, -53), (930, -50)):             # bathers
            s.poly(s.curve(x, y + 2, 1.1, 1.3, 0, 360, 10), s.mat((124, 84, 66)))
            s.poly(s.curve(x, y, 2.2, 1.5, 0, 180, 8), s.mat((124, 84, 66)))
            s.line([(x - 4, y - 0.4), (x + 4, y - 0.4)], 0.4, s.mat((236, 252, 250)))
        for x, y, k in ((330, 74, 5), (352, 82, 4), (640, 112, 5), (240, 62, 4)):
            s.gull(x, y, k)
    s.dim_bottom(-52, 0.68)
