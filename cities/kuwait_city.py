"""Kuwait City: the Kuwait Towers on the Gulf."""

NAME, LAT, LON, TZ = "Kuwait City", 29.3759, 47.9774, "Asia/Kuwait"
ALIASES = ('kuwait',)


WHITE = (232, 232, 226)
BLUE = (52, 142, 184)


def spire(s, x, h, w):
    left, right = s.faces(WHITE)
    s.poly([(x - w, 0), (x, h), (x, 0)], left)
    s.poly([(x + w, 0), (x, h), (x, 0)], right)


def draw(s):
    s.houses(450, 600, 14, 48, seed=81, color=(158, 182, 202))
    spire(s, 672, 118, 5)                                     # main tower, two spheres
    s.ball(672, 52, 14, BLUE)
    s.ball(672, 80, 7.5, BLUE)
    spire(s, 716, 92, 4.5)                                    # water tower, one sphere
    s.ball(716, 42, 12.5, BLUE)
    spire(s, 750, 72, 3)                                      # the needle
    for x, y, r in ((672, 52, 14), (672, 80, 7.5), (716, 42, 12.5)):
        for k in (-0.6, -0.2, 0.2, 0.6):
            s.glow(x + k * r, y, 0.8)
    for x in (620, 632, 782, 794):
        s.palm(x, 8)


def foreground(s):
    s.water(0, boats=((590, 3.0), (840, 4.0)))
