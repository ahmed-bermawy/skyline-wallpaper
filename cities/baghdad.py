"""Baghdad: the split turquoise dome of the Martyrs' Monument, by the Tigris."""

NAME, LAT, LON, TZ = "Baghdad", 33.3152, 44.3661, "Asia/Baghdad"


import math

TURQUOISE = (34, 158, 178)
BRICK = (216, 184, 134)


def half_dome(s, x, side, color):
    """One half of an onion dome, flat side at x, bulging to side (-1 or 1)."""
    prof = []
    for i in range(25):
        t = i / 24
        prof.append((x + side * 25 * math.sin(math.pi * (0.30 + 0.70 * t)) ** 0.8 * (1 - 0.12 * t), 62 * t))
    s.poly([(x, 0)] + prof + [(x, 62)], color)


def draw(s):
    s.houses(470, 590, 8, 24, seed=71, color=BRICK)
    s.minaret(575, 52, 5, color=BRICK)
    left, right = s.faces(TURQUOISE)
    s.rect(610, 0, 140, 3)
    half_dome(s, 690, 1, right)                               # the two halves stand apart
    half_dome(s, 668, -1, left)
    s.line([(679, 0), (679, 20)], 0.6)
    s.glow(679, 4, 1.6, (255, 170, 80))                       # the eternal flame
    for x in (596, 604, 742, 752, 764, 776, 787):
        s.palm(x, 10)


def foreground(s):
    s.water(730, bend=60, boats=((845, 3.4),))
