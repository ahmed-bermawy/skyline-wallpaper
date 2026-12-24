"""Manama: the twin sails of the Bahrain World Trade Center."""

NAME, LAT, LON, TZ = "Manama", 26.2285, 50.586, "Asia/Bahrain"


GLASS = (128, 172, 196)
WHITE = (228, 232, 234)


def draw(s):
    s.houses(520, 850, 10, 36, seed=111, color=GLASS)
    left, right = s.faces(GLASS)
    for y in (30, 48, 66):                                    # bridges carrying the wind turbines
        s.rect(655, y, 50, 1.4)
        for dx, dy in ((0, 7), (6, -3.6), (-6, -3.6)):
            s.line([(680, y + 0.7), (680 + dx, y + 0.7 + dy)], 0.6, s.tint(WHITE))
    curve = [(t / 12, 104 * t / 12) for t in range(13)]
    s.poly([(640, 0)] + [(640 + 24 * k ** 1.8, y) for k, y in curve] + [(670, 0)], left)
    s.poly([(720, 0)] + [(720 - 24 * k ** 1.8, y) for k, y in curve] + [(690, 0)], right)
    s.windows(652, 0, 12, 50)
    s.windows(696, 0, 12, 50)
    for x in (764, 788):                                      # Financial Harbour towers
        s.block(x, 15, 66, color=GLASS, windows=True)
        s.poly([(x, 66), (x + 15, 78), (x + 15, 66)])


def foreground(s):
    s.water(0, boats=((590, 4.0), (842, 3.4)))
