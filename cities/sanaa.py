"""Sanaa: the gingerbread tower houses of the old city."""

NAME, LAT, LON, TZ = "Sanaa", 15.3694, 44.191, "Asia/Aden"
ALIASES = ("sana'a",)


import random

BRICK = (182, 118, 76)
GYPSUM = (250, 240, 222)


def draw(s):
    s.ridge(400, 920, 58, seed=131, fade=0.6)
    rnd = random.Random(14)
    trim = s.tint(GYPSUM)
    s.minaret(604, 66, 5, color=GYPSUM)
    s.minaret(778, 60, 5, color=GYPSUM)
    for row, (lo, hi) in enumerate(((36, 52), (18, 34))):     # tall houses behind, low ones in front
        x = 520 + row * 8
        while x < 838:
            w, h = rnd.uniform(15, 21), rnd.uniform(lo, hi)
            s.block(x, w, h, color=BRICK)
            s.rect(x, h, w, 1, trim)
            y = 7
            while y < h - 6:                                  # white bands and arched fanlights
                s.rect(x, y - 1.6, w, 0.6, trim)
                for i in range(3):
                    cx = x + w * (i + 0.5) / 3
                    s.arch(cx, y, 3.4, 5.4, trim)
                    s.arch(cx, y, 2.2, 4.2)
                y += 8.5
            x += w + rnd.uniform(0, 3)
