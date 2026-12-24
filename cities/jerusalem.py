"""Jerusalem: the Dome of the Rock behind the Old City walls."""

NAME, LAT, LON, TZ = "Jerusalem", 31.7683, 35.2137, "Asia/Jerusalem"
ALIASES = ('al-quds', 'quds')


STONE = (232, 214, 178)
TILE = (56, 120, 176)
GOLD = (240, 184, 58)


def draw(s):
    s.ridge(420, 900, 24, seed=41)                            # Mount of Olives
    s.houses(540, 625, 12, 24, seed=42, color=STONE)
    s.houses(745, 830, 12, 22, seed=43, color=STONE)
    s.minaret(606, 50, 5, color=STONE)
    s.block(652, 66, 24, color=TILE)                          # octagonal base
    s.rect(651, 23, 68, 1.4)
    for x in range(658, 716, 9):
        s.arch(x + 0.5, 12, 4.5, 9)
    s.block(668, 34, 8, 24, TILE)                             # drum
    s.dome(685, 32, 17, 21, GOLD, pointed=True)
    for x in (636, 643, 730, 738):
        s.cypress(x, 27)
    s.battlement(530, 312, 11, color=STONE)                   # city walls
    for x in (526, 612, 748, 834):
        s.battlement(x, 13, 15, color=STONE)
