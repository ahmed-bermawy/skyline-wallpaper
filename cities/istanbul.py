"""Istanbul: the Blue Mosque and Hagia Sophia above the Bosphorus."""

NAME, LAT, LON, TZ = "Istanbul", 41.0082, 28.9784, "Europe/Istanbul"


STONE = (206, 208, 212)
LEAD = (138, 154, 176)
ROSE = (214, 156, 128)


def draw(s):
    s.houses(440, 850, 7, 17, seed=151, color=(224, 190, 160))
    for x in (640, 662, 738, 760):                            # Blue Mosque
        s.minaret(x, 84, 3.6, color=STONE, pencil=True)
    for x in (622, 778):
        s.minaret(x, 72, 3.4, color=STONE, pencil=True)
    s.arcade(630, 140, 16, 14, color=STONE)
    s.block(662, 76, 24, color=STONE)
    for x in (668, 732):
        s.dome(x, 24, 8, color=LEAD)
    s.dome(700, 24, 27, 16, LEAD, finial=False)               # half domes cascading from the main one
    s.block(683, 34, 5, 35, STONE)
    s.dome(700, 40, 17.5, 15, LEAD)
    for x in (506, 588):                                      # Hagia Sophia
        s.minaret(x, 60, 4.4, color=ROSE, pencil=True)
    s.block(514, 68, 20, color=ROSE)
    s.dome(548, 20, 25, 13, LEAD, finial=False)
    s.block(533, 30, 5, 28, ROSE)
    s.dome(548, 33, 15.5, 12, LEAD)


def foreground(s):
    s.water(0, boats=((600, 2.8), (850, 3.6)))
