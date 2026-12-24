"""Damascus: the Umayyad Mosque under Mount Qasioun."""

NAME, LAT, LON, TZ = "Damascus", 33.5138, 36.2765, "Asia/Damascus"


STONE = (230, 208, 170)
LEAD = (150, 162, 178)


def draw(s):
    s.ridge(400, 920, 62, seed=61)                            # Mount Qasioun
    s.houses(480, 600, 8, 20, seed=62, color=STONE)
    s.houses(772, 860, 8, 18, seed=63, color=STONE)
    s.minaret(612, 66, 6, color=STONE)
    s.minaret(760, 60, 6, color=STONE)
    s.minaret(700, 74, 5.5, color=STONE)                      # Minaret of the Bride
    s.arcade(600, 172, 17, 16, color=STONE)
    s.poly([(598, 17.8), (606, 23), (766, 23), (774, 17.8)], s.tint(LEAD))
    s.block(664, 40, 24, color=STONE)                         # gabled transept
    s.poly([(661, 24), (684, 35), (707, 24)], s.tint(LEAD))
    s.arch(684, 0, 13, 20)
    s.block(673, 22, 8, 31, STONE)
    s.dome(684, 39, 11.5, 14, LEAD, pointed=True)
    for x in (586, 780, 788):
        s.cypress(x, 22)
