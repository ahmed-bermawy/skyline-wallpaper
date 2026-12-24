"""Riyadh: Kingdom Centre and Al Faisaliah Tower."""

NAME, LAT, LON, TZ = "Riyadh", 24.7136, 46.6753, "Asia/Riyadh"


GLASS = (142, 176, 204)
GOLD = (232, 176, 72)


def draw(s):
    s.houses(470, 860, 8, 26, seed=21)
    s.houses(520, 640, 20, 44, seed=22, color=GLASS)
    # Kingdom Centre: a slab with a curved opening under the sky bridge
    left, right = s.faces(GLASS)
    notch = [(k / 10, 74 + 27 * (k / 10) ** 2) for k in range(0, 11)]
    s.poly([(657, 0), (654, 55), (657, 104)] + [(670 - 9 * t, y) for t, y in reversed(notch)] + [(670, 0)], left)
    s.poly([(683, 0), (686, 55), (683, 104)] + [(670 + 9 * t, y) for t, y in reversed(notch)] + [(670, 0)], right)
    s.rect(657, 101, 26, 3)
    s.windows(657, 0, 26, 74)
    # Al Faisaliah: a tapering spire holding a golden globe
    s.poly([(744, 0), (754, 76), (757, 76), (757, 0)], left)
    s.poly([(770, 0), (760, 76), (757, 76), (757, 0)], right)
    s.poly([(754, 76), (757, 98), (760, 76)])
    s.windows(750, 0, 14, 58)
    s.ball(757, 73, 5.5, GOLD)
    s.glow(757, 73, 4.5)
    for x in (480, 492, 800, 812, 828, 845):
        s.palm(x, 8)
