"""Muscat: Al Jalali Fort between the mountains and the Gulf of Oman."""

NAME, LAT, LON, TZ = "Muscat", 23.588, 58.3829, "Asia/Muscat"


WHITE = (246, 240, 226)
STONE = (216, 184, 140)


def draw(s):
    s.ridge(380, 930, 72, seed=123, rough=0.6, fade=0.5)      # the Hajar mountains
    s.ridge(460, 760, 34, seed=127, rough=0.6, fade=0.25)
    s.houses(480, 630, 6, 13, seed=122, color=WHITE)          # the whitewashed old town
    s.minaret(560, 38, 4, color=WHITE)
    s.dome(576, 11, 7, 8, WHITE, pointed=True)
    s.poly([(640, 0), (650, 14), (662, 19), (672, 25), (770, 27), (784, 18), (796, 12), (804, 0)])   # the rock
    s.battlement(676, 90, 15, 25, color=STONE)
    for x, w, h in ((664, 22, 26), (752, 24, 22)):            # round towers
        s.battlement(x, w, h, 22, color=STONE)
    s.block(712, 16, 9, 40, STONE)
    for x in (690, 702, 740):
        s.arch(x, 30, 3, 6)
    s.line([(675, 48), (675, 60)], 0.5)


def foreground(s):
    s.water(0, boats=((600, 3.4), (850, 4.4)))
