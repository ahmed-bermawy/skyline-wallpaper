"""Cairo: the pyramids and the Sphinx, the Citadel and Cairo Tower along the Nile."""
import random

NAME, LAT, LON, TZ = "Cairo", 30.0444, 31.2357, "Africa/Cairo"
NAME_AR, METHOD = "القاهرة", "egypt"

LIMESTONE = (226, 200, 160)
ALABASTER = (238, 224, 204)
LEAD = (176, 184, 196)
CONCRETE = (224, 204, 178)
PYRAMID = (232, 196, 140)
SAND = (228, 192, 142)


def citadel(s, x, y):
    """Muhammad Ali Mosque on the fortress spur; (x, y) is the middle of its platform."""
    s.poly([(x - 128, 0), (x - 104, 9), (x - 70, y - 6), (x + 74, y - 6), (x + 112, 12), (x + 150, 0)], s.mat((186, 150, 118)))
    s.trees(x - 116, x + 128, 5, 8, 0, seed=8, gap=6)
    s.battlement(x - 84, 176, 11, y - 11, 1.3, LIMESTONE)
    for tx, w, h in ((x - 90, 11, 15), (x - 38, 8, 13), (x + 32, 8, 13), (x + 84, 12, 16)):
        s.battlement(tx, w, h, y - 12, 1.1, LIMESTONE)
    for side in (-1, 1):                                       # the two needle minarets
        s.minaret(x + side * 21, 66, 2.3, y, ALABASTER, pencil=True)
    s.block(x - 48, 28, 10, y, ALABASTER)                      # courtyard
    for i in range(4):
        s.arch(x - 44.5 + i * 7, y, 3.2, 6.6)
        s.dome(x - 44.5 + i * 7, y + 10, 2.6, 2, LEAD, finial=False)
    s.minaret(x - 47, 22, 3, y, ALABASTER)                     # clock tower
    s.block(x - 19, 38, 17, y, ALABASTER)
    for i in range(5):
        s.arch(x - 14 + i * 7, y + 1, 3.4, 7)
        s.arch(x - 14 + i * 7, y + 10, 2.2, 4)
    for dx in (-15.5, 15.5):
        s.dome(x + dx, y + 17, 4.2, 4.4, LEAD)
    s.dome(x, y + 17, 14, 8, LEAD, finial=False)               # half domes under the great one
    s.block(x - 9.5, 19, 4, y + 23, ALABASTER)
    for i in range(6):
        s.arch(x - 7.6 + i * 3.05, y + 23.4, 1.3, 2.8)
    s.dome(x, y + 27, 9.5, 10.5, LEAD)


def cairo_tower(s, x, y):
    """The lotus-stalk lattice tower on Gezira island."""
    left, right = s.faces((228, 194, 158))
    half = lambda t: 3.7 - 1.0 * t                             # half width, narrowing upwards
    s.poly([(x - 3.7, y), (x - 2.7, y + 78), (x, y + 78), (x, y)], left)
    s.poly([(x + 3.7, y), (x + 2.7, y + 78), (x, y + 78), (x, y)], right)
    mesh = s.mat((142, 104, 90))
    for i in range(17):                                        # the diamond lattice
        a, b = i / 17, (i + 1) / 17
        s.line([(x - half(a), y + 78 * a), (x + half(b), y + 78 * b)], 0.4, mesh)
        s.line([(x + half(a), y + 78 * a), (x - half(b), y + 78 * b)], 0.4, mesh)
    for i in range(1, 9):
        s.glow(x, y + i * 9, 0.6, strength=0.8)
    for y0, w0, w1, h in ((78, 2.7, 6.2, 5), (84, 4.6, 5.6, 4), (89, 3.2, 3.8, 4)):    # open lotus crown
        s.poly([(x - w0, y + y0), (x - w1, y + y0 + h), (x, y + y0 + h), (x, y + y0)], left)
        s.poly([(x + w0, y + y0), (x + w1, y + y0 + h), (x, y + y0 + h), (x, y + y0)], right)
        s.rect(x - w1, y + y0 + h - 1.4, 2 * w1, 0.8, s.lamplight)
    s.line([(x, y + 93), (x, y + 114)], 0.8)
    s.glow(x, y + 113, 0.8, (255, 90, 80))


def bridge(s, x0, x1, y):
    """Qasr El Nil Bridge: low steel spans on stone piers, a lion at its near end."""
    steel, stone = s.mat((120, 122, 132)), s.mat(LIMESTONE)
    n = 5
    span = (x1 - x0) / n
    for i in range(n):
        a = x0 + i * span
        s.poly([(a, y + 6), (a + span, y + 6)] + s.curve(a + span / 2, y + 0.5, span / 2 - 1.2, 4.4, 0, 180), steel)
    s.rect(x0, y + 6, x1 - x0, 1.6, s.mat((206, 196, 184)))
    for i in range(n + 1):
        s.rect(x0 + i * span - 1.6, y - 2, 3.2, 8.4, stone)
    for i in range(2 * n + 1):
        s.lamp(x0 + i * span / 2, 5.5, y + 7.6, 0.55)
    s.rect(x0 - 6, y - 2, 7, 13, stone)                        # pedestal and seated lion
    lion = ((0.5, 11), (-0.4, 14.6), (-3, 16), (-3.4, 18.2), (-5.4, 18), (-5.6, 11))
    s.poly([(x0 + a, y + b) for a, b in lion], s.mat((104, 92, 84)))


def pyramid(s, x, w, h, y=0, casing=0.0):
    """Stepped courses on two faces; casing is the share of smooth stone left at the tip."""
    left, right = s.faces(PYRAMID)
    ridge = x + w * (0.07 if s.sun_left else -0.07)            # the corner turned towards us
    s.poly([(x - w / 2, y), (x, y + h), (ridge, y)], left)
    s.poly([(x + w / 2, y), (x, y + h), (ridge, y)], right)
    rnd = random.Random(int(x))
    dark = s.mat((150, 112, 84)) + (74,)
    n = int(h / 2.1)
    for i in range(1, n):
        t = i / n
        half = w / 2 * (1 - t)
        s.line([(x - half, y + h * t), (x + half, y + h * t)], 0.28, dark)
        for _ in range(int(9 * (1 - t))):                      # worn blocks
            bx = x + rnd.uniform(-half, half) * 0.94
            s.rect(bx, y + h * t, rnd.uniform(1, 2.6), 0.9, dark)
    if casing:
        t = 1 - casing
        half, tip = w / 2 * casing, (x, y + h + 0.4)
        smooth = s.faces((246, 226, 188))
        jag = [(x - half * 1.05, y + h * t), (x - half * 0.5, y + h * (t - 0.025)), (x + (ridge - x) * casing, y + h * (t + 0.02))]
        s.poly(jag + [tip], smooth[0])
        s.poly([jag[2], (x + half * 0.5, y + h * (t - 0.03)), (x + half * 1.05, y + h * t), tip], smooth[1])


def sphinx(s, x, y, k):
    """The Great Sphinx in profile, looking towards the river. k is its length."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    stone, dark, pale = s.mat((214, 168, 114)), s.mat((158, 114, 84)), s.mat((238, 200, 146))
    s.poly(P((0.0, 0), (0.0, 0.14), (0.03, 0.225), (0.09, 0.265), (0.2, 0.262), (0.36, 0.245), (0.5, 0.25), (0.6, 0.29),
             (0.7, 0.28), (0.735, 0.2), (0.74, 0.0)), stone)
    s.poly(P((0.16, 0), (0.2, 0.07), (0.34, 0.1), (0.52, 0.09), (0.6, 0.0)), dark)          # shadow under the flank
    s.poly([(x + 0.13 * k + a * k, y + b * k) for a, b in s.curve(0, 0, 0.125, 0.19, 0, 180)], pale)    # haunch
    s.poly(P((0.6, 0), (0.6, 0.12), (0.66, 0.2), (0.735, 0.17), (0.74, 0)), pale)           # chest and shoulder
    s.poly(P((0.7, 0), (0.7, 0.085), (0.94, 0.088), (0.985, 0.066), (0.995, 0.0)), stone)   # outstretched paws
    s.line(P((0.7, 0.086), (0.94, 0.089), (0.985, 0.067)), 0.45, pale)
    for a in (0.945, 0.965):
        s.line(P((a, 0.0), (a, 0.045)), 0.3, dark)
    for b in (0.19, 0.145):                                    # weathered layers along the body
        s.line(P((0.26, b), (0.42, b - 0.012), (0.59, b + 0.004)), 0.4, dark)
    s.poly(P((0.688, 0.468), (0.752, 0.452), (0.757, 0.418), (0.764, 0.392), (0.754, 0.384), (0.757, 0.36), (0.744, 0.336),
             (0.71, 0.322), (0.68, 0.33)), pale)               # face, nose long gone
    s.poly(P((0.578, 0.215), (0.562, 0.33), (0.574, 0.42), (0.61, 0.482), (0.664, 0.502), (0.722, 0.49), (0.752, 0.458),
             (0.704, 0.452), (0.692, 0.4), (0.694, 0.335), (0.71, 0.215)), stone)           # nemes headcloth
    for i in range(6):
        b = 0.245 + i * 0.034
        s.line(P((0.574 - 0.004 * (i > 2), b), (0.692, b + 0.012)), 0.36, dark)
    s.line(P((0.716, 0.422), (0.742, 0.42)), 0.5, dark)        # eye
    s.line(P((0.732, 0.362), (0.754, 0.364)), 0.4, dark)       # mouth


def camel(s, x, y, k, rider=(206, 70, 60)):
    """Camel walking right, with a rider."""
    P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
    coat = s.mat((150, 104, 70))
    s.poly(P((0, 0.5), (0.05, 0.68), (0.22, 0.72), (0.34, 0.9), (0.48, 0.72), (0.62, 0.66), (0.74, 0.62), (0.84, 0.92),
             (0.88, 1.06), (1.04, 1.02), (1.03, 0.95), (0.93, 0.92), (0.86, 0.6), (0.72, 0.44), (0.1, 0.42)), coat)
    for a, b in ((0.05, -0.02), (0.17, 0.05), (0.6, -0.03), (0.7, 0.05)):
        s.poly(P((a, 0.5), (a + 0.09, 0.5), (a + b + 0.07, 0), (a + b + 0.01, 0)), coat)
    s.poly(P((0.2, 0.74), (0.34, 0.92), (0.5, 0.74), (0.48, 0.56), (0.22, 0.56)), s.mat(rider))
    s.person(x + 0.35 * k, y + 0.84 * k, 0.72 * k, (240, 234, 222))


def giza(s):
    """The plateau on the west bank."""
    s.depth(0.2)
    s.poly([(0, 0), (0, 13), (70, 15), (190, 12), (300, 13), (392, 5), (432, 0)], s.land(SAND))
    s.floodlight(0.5)
    pyramid(s, 66, 62, 39, 11)                                 # Menkaure
    s.depth(0.13)
    pyramid(s, 152, 116, 75, 8, casing=0.24)                   # Khafre keeps its cap
    s.depth(0.08)
    pyramid(s, 264, 126, 75, 5)                                # Khufu
    for x in (24, 40, 344):                                    # queens' pyramids
        pyramid(s, x, 19, 11, 8 if x < 100 else 5)
    s.floodlight(0)
    s.depth(0.04)
    s.poly([(0, -6), (0, 7), (60, 9), (150, 6), (250, 8), (340, 5), (402, 3), (448, -6)], s.land(SAND))
    s.poly([(0, -6), (0, 3), (90, 2), (210, 4), (330, 0), (424, -3), (446, -6)], s.land((206, 164, 118)))
    for i, x in enumerate((92, 113, 134)):
        camel(s, x, 1.5, 11, ((206, 70, 60), (62, 118, 146), (222, 160, 62))[i])
    s.floodlight(0.6)
    sphinx(s, 322, 0, 62)
    s.floodlight(0)
    for x, h in ((10, 19), (30, 15), (232, 13), (412, 17), (430, 14)):
        s.date_palm(x, h, -2)


def paint(s):
    s.lamplight = tuple(int(a + (b - a) * s.night) for a, b in zip(s.mat((122, 92, 84)), (255, 206, 130)))
    # far: the Mokattam hills and the hazy city
    s.depth(0.66)
    s.poly([(400, 0), (450, 16), (520, 27), (640, 31), (740, 36), (830, 34), (900, 26), (1000, 20), (1000, 0)], s.land((206, 160, 124)))
    s.depth(0.58)
    s.flats(380, 1000, 12, 32, seed=21)
    # middle: Islamic Cairo and the Citadel
    s.depth(0.36)
    s.flats(395, 560, 8, 20, seed=5)
    s.floodlight(0.4)
    for x, h in ((428, 44), (447, 50), (513, 38)):
        s.minaret(x, h, 3.4, color=LIMESTONE)
    s.block(453, 46, 25, color=LIMESTONE)                      # Sultan Hassan
    for i in range(7):
        s.arch(457 + i * 6.3, 5, 2, 15)
    s.dome(476, 25, 8.5, 11, LIMESTONE, pointed=True)
    s.floodlight(0)
    s.depth(0.20)
    s.floodlight(0.6)
    citadel(s, 622, 24)
    s.floodlight(0)
    # near bank: the Corniche towers and Gezira island
    s.depth(0.12)
    s.flats(740, 1000, 12, 32, seed=36)
    s.block(906, 17, 56, color=CONCRETE, windows=True)         # Maspero
    s.block(900, 30, 24, color=CONCRETE)
    s.windows(900, 0, 30, 24)
    for j in range(10):
        s.rect(906, 24 + j * 3.2, 17, 0.7, s.mat((150, 124, 116)))
    s.line([(914, 56), (914, 76)], 0.7)
    s.block(958, 24, 66, color=(214, 186, 156), windows=True)  # a Corniche hotel
    for i in range(6):
        s.rect(959 + i * 4, 3, 0.7, 61, s.mat((160, 128, 116)))
    s.floodlight(0.4)
    cairo_tower(s, 806, 2)
    s.floodlight(0)
    # the shore: trees, palms, lamps and the embankment wall
    s.depth(0.04)
    s.ground(0.6, -5, (150, 128, 108))
    s.trees(752, 866, 9, 15, -1, seed=3, gap=6)
    s.trees(400, 1000, 5, 9, -2, seed=4, gap=7)
    rnd = random.Random(9)
    for x in range(455, 1000, 37):
        s.date_palm(x + rnd.uniform(-9, 9), rnd.uniform(12, 18), -2, rnd.uniform(-0.05, 0.05))
    s.rect(0, -6.5, 1000, 3.6, s.land((196, 172, 146)))
    s.rect(0, -3.2, 1000, 0.7, s.land((230, 212, 188)))
    for x in range(454, 1000, 26):
        s.lamp(x, 6, -3, 0.6)
    giza(s)
    s.river(-6.5)
    s.depth(0)
    bridge(s, 868, 1010, -9)
    s.felucca(560, -14, 13)
    s.felucca(470, -24, 25)
    s.dim_bottom()
    s.felucca(716, -45, 38, flip=True)
