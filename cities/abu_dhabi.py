"""Abu Dhabi: the white domes of the Sheikh Zayed Grand Mosque."""

NAME, LAT, LON, TZ = "Abu Dhabi", 24.4539, 54.3773, "Asia/Dubai"


WHITE = (250, 248, 242)


def draw(s):
    s.houses(440, 545, 20, 66, seed=101, color=(150, 180, 206))
    for x in (584, 804):
        s.minaret(x, 78, 5, color=WHITE)
    for x in (628, 760):
        s.minaret(x, 72, 4.4, color=WHITE)
    s.arcade(576, 236, 13, 24, color=WHITE)
    for x in range(588, 802, 13):                             # the small domes along the arcade
        if not 640 < x < 748:
            s.dome(x, 13.8, 4.2, 5, WHITE, pointed=True)
    s.block(646, 96, 22, color=WHITE)
    for x, y, r in ((661, 22, 11), (727, 22, 11), (694, 28, 17)):
        s.block(x - r * 0.88, r * 1.76, 6, y, WHITE)
        s.dome(x, y + 6, r, r * 1.2, WHITE, pointed=True)
    s.arch(694, 0, 14, 24)
    for x in (662, 676, 712, 726):
        s.arch(x, 0, 7, 15)


def foreground(s):
    s.water(520, bend=40)                                     # the reflecting pools
