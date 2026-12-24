"""Amman: the Temple of Hercules above houses stacked on the hills."""

NAME, LAT, LON, TZ = "Amman", 31.9454, 35.9284, "Asia/Amman"


import random

STONE = (238, 222, 192)


def draw(s):
    s.ridge(420, 900, 26, seed=30)
    hill = lambda x: 30 * max(0.0, 1 - abs((x - 680) / 190) ** 2.4)
    s.poly([(490, 0)] + [(x, hill(x)) for x in range(490, 871, 5)] + [(870, 0)])
    rnd = random.Random(3)
    for level in (0.72, 0.45, 0.2, 0.0):                      # houses, from the top terrace down
        x = 505
        while x < 850:
            w, y = rnd.uniform(7, 13), hill(x + 5) * level
            if hill(x + 5) > 3:
                s.block(x, w, rnd.uniform(6, 11), y, STONE, windows=True)
            x += w + rnd.uniform(0, 4)
    for x in (664, 675, 686):                                 # Temple of Hercules
        s.block(x, 3.2, 26, 29, STONE)
        s.rect(x - 0.8, 54, 4.8, 2)
    s.block(662, 18, 4, 56, STONE)
    s.block(698, 3.2, 12, 29, STONE)                          # broken columns
    s.block(708, 3.2, 7, 29, STONE)
    for x in (640, 648, 724):
        s.cypress(x, 36)
