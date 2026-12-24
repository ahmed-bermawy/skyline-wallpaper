"""Doha: the West Bay towers and dhows on the bay."""

NAME, LAT, LON, TZ = "Doha", 25.2854, 51.531, "Asia/Qatar"


GLASS = (136, 172, 202)
STEEL = (184, 196, 208)


def draw(s):
    s.houses(560, 830, 18, 46, seed=91, color=GLASS)
    left, right = s.faces(STEEL)
    # Tornado Tower: waisted
    waist = [(13 - 5 * (1 - ((y - 42) / 42) ** 2), y) for y in range(0, 73, 4)]
    s.poly([(620 - hw, y) for hw, y in waist] + [(620, 72), (620, 0)], left)
    s.poly([(620 + hw, y) for hw, y in waist] + [(620, 72), (620, 0)], right)
    s.windows(613, 0, 14, 70)
    # Doha Tower: a bullet with a needle
    s.block(664, 22, 62, color=GLASS, windows=True)
    s.dome(675, 62, 11, 15, GLASS, finial=False)
    s.line([(675, 77), (675, 90)], 0.7)
    # Palm Tower twins and the stepped slab
    for x in (708, 726):
        s.block(x, 13, 70, color=STEEL, windows=True)
        s.poly([(x, 70), (x + 13, 78), (x + 13, 70)])
    s.block(758, 24, 48, color=GLASS, windows=True)
    s.block(762, 16, 14, 48, GLASS, windows=True)
    s.block(766, 8, 9, 62, GLASS)


def foreground(s):
    s.water(0, boats=((530, 4.5), (600, 3.2), (850, 5.0)))
