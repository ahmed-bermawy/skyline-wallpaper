"""Giza: the three great pyramids and the Sphinx on the desert plateau."""
import random
from cities.cairo import LIMESTONE, camel, pyramid, sphinx

NAME, LAT, LON, TZ = "Giza", 29.9870, 31.2118, "Africa/Cairo"
NAME_AR, METHOD = "الجيزة", "egypt"
ALIASES = ("pyramids",)

SAND = (232, 198, 146)
DUNE = (212, 170, 118)


def dune(s, pts, color, lit=True):
    """A bank of sand down to the lower edge, with a bright crest."""
    s.poly([(0, s.bottom)] + pts + [(1000, s.bottom)], s.land(color))
    if lit: s.line(pts, 0.7, s.land((248, 220, 172)))


def wave(y, a, step, seed):
    rnd = random.Random(seed)
    knots = [y + rnd.uniform(-a, a) for _ in range(1000 // step + 2)]
    out = []
    for x in range(0, 1001, 10):
        i, t = x // step, x % step / step
        t = t * t * (3 - 2 * t)
        out.append((x, knots[i] * (1 - t) + knots[i + 1] * t))
    return out


def causeway(s, x0, x1):
    """Valley temple beside the Sphinx: huge plain blocks and square doorways."""
    s.block(x0, x1 - x0, 13, -9, LIMESTONE, split=0.9)
    for j in range(1, 4):
        s.line([(x0, -9 + j * 3.2), (x1, -9 + j * 3.2)], 0.3, s.mat((178, 142, 108)))
    for i in range(int((x1 - x0) / 13)):
        s.rect(x0 + 5 + i * 13, -9, 4.4, 8.4, s.mat((110, 82, 72)))
        s.rect(x0 + 4 + i * 13, -0.6, 6.4, 1.2, s.mat((246, 222, 180)))


def paint(s):
    s.depth(0.62)                                              # Cairo in the haze, beyond the plateau
    s.flats(0, 330, 8, 22, seed=41)
    s.flats(860, 1000, 7, 18, seed=42)
    s.depth(0.45)
    s.poly([(0, -4)] + [(x, y + 9) for x, y in wave(4, 4, 200, 3)] + [(1000, -4)], s.land(DUNE))
    s.floodlight(0.55)
    s.depth(0.2)
    pyramid(s, 196, 116, 66, 5)                                # Menkaure
    s.depth(0.13)
    pyramid(s, 424, 236, 146, 3, casing=0.24)                  # Khafre keeps its smooth cap
    s.depth(0.08)
    pyramid(s, 712, 250, 150, 0)                               # Khufu
    for x, w, h in ((56, 38, 22), (88, 36, 20), (120, 40, 21)):    # queens' pyramids
        pyramid(s, x, w, h, 4)
    for x in (862, 900):
        pyramid(s, x, 42, 24, 0)
    s.floodlight(0)
    s.depth(0.06)
    rnd = random.Random(5)
    for _ in range(46):                                        # mastaba tombs and fallen blocks
        x = rnd.choice((rnd.uniform(130, 330), rnd.uniform(520, 600), rnd.uniform(800, 930)))
        s.block(x, rnd.uniform(4, 13), rnd.uniform(1.6, 4), rnd.uniform(-3, 1), LIMESTONE)
    s.depth(0.03)
    dune(s, wave(-3, 2.5, 160, 7), SAND)
    s.floodlight(0.6)
    causeway(s, 440, 560)
    sphinx(s, 548, -13, 178)
    s.floodlight(0)
    s.depth(0)
    dune(s, wave(-14, 2.4, 200, 9), (226, 188, 134))
    for i, x in enumerate((214, 246, 278, 310)):               # a caravan on the crest
        camel(s, x, -17 + i % 2, 23, ((206, 70, 60), (62, 118, 146), (222, 160, 62), (120, 90, 140))[i])
    s.crowd(26, 400, 760, -15, -24, seed=8)
    dune(s, wave(-36, 6, 250, 12), DUNE)
    for k in range(9):                                         # wind ripples
        y = -42 - k * 5
        s.line([(x, b * 0.35 + y + 13) for x, b in wave(-36, 6, 100, 20 + k)], 0.35, s.mat((190, 146, 100)) + (120,))
    for x, h, y in ((14, 44, -18), (40, 34, -16), (62, 40, -21), (786, 32, -17), (808, 40, -20), (962, 44, -20), (986, 34, -17)):
        s.date_palm(x, h, y)
    s.dim_bottom(-30, 0.7)
