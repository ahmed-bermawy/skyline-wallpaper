"""Medina: the Prophet's Mosque and its Green Dome."""

NAME, LAT, LON, TZ = "Medina", 24.4672, 39.6111, "Asia/Riyadh"
ALIASES = ('madinah', 'madina')


MARBLE = (240, 228, 208)
GREEN = (38, 138, 88)
SILVER = (196, 204, 214)


def draw(s):
    s.ridge(430, 900, 30, seed=12)                            # Mount Uhud
    for x in (586, 640, 762, 816):
        s.minaret(x, 74, 4.6, color=MARBLE)
    s.arcade(576, 250, 18, 22, color=MARBLE)
    for x in (610, 625, 777, 792):
        s.dome(x, 18.8, 5, color=MARBLE)
    s.block(690, 24, 6, 18, MARBLE)                           # the Green Dome
    s.dome(702, 24, 11.5, 14, GREEN, pointed=True)
    s.dome(729, 18.8, 7.5, 8, SILVER)
    for x in range(556, 440, -17):                            # courtyard umbrellas
        s.line([(x, 0), (x, 10)], 0.6)
        s.poly([(x, 7.5), (x - 8, 12), (x + 8, 12)], s.tint(MARBLE))
    for x in (842, 853, 866):
        s.palm(x, 9)
