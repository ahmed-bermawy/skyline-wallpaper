"""Alexandria: the Citadel of Qaitbay on the Mediterranean."""

NAME, LAT, LON, TZ = "Alexandria", 31.2001, 29.9187, "Africa/Cairo"
ALIASES = ('alex',)


STONE = (226, 204, 164)


def draw(s):
    s.houses(470, 575, 8, 24, seed=5)                         # the corniche
    s.battlement(610, 160, 13, color=STONE)                   # outer wall
    for x in (606, 762):
        s.battlement(x, 12, 18, color=STONE)
    s.battlement(655, 62, 36, color=STONE)                    # the keep
    for x in (651, 709):                                      # round corner towers
        s.battlement(x, 12, 42, tooth=1.2, color=STONE)
    s.arch(686, 0, 9, 17)
    for x in (672, 686, 700):
        s.arch(x, 23, 3, 6)


def foreground(s):
    s.water(0, boats=((560, 3.0), (820, 4.0), (905, 3.0)))
