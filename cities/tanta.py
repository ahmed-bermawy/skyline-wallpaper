"""Tanta: the Mosque of Ahmad al-Badawi, among the palms of the Nile Delta."""

NAME, LAT, LON, TZ = "Tanta", 30.7865, 31.0004, "Africa/Cairo"


STONE = (232, 212, 178)


def draw(s):
    s.houses(500, 590, 8, 22, seed=8)
    s.houses(772, 850, 7, 20, seed=9)
    s.minaret(612, 84, 5, color=STONE)
    s.minaret(752, 84, 5, color=STONE)
    s.arcade(600, 164, 22, 11, color=STONE)
    s.block(655, 54, 28, color=STONE)
    s.arch(682, 0, 13, 23)
    for x in (634, 730):
        s.block(x - 10, 20, 5, 22, STONE)
        s.dome(x, 27, 9, 11, STONE, pointed=True)
    s.block(667, 30, 6, 28, STONE)                            # drum of the main dome
    s.dome(682, 34, 14, 18, STONE, pointed=True)
    for x in (480, 490, 860, 872, 880):
        s.palm(x, 9)
