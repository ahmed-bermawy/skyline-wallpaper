"""Mecca: the Great Mosque below the Clock Tower and the hills."""

NAME, LAT, LON, TZ = "Mecca", 21.4225, 39.8262, "Asia/Riyadh"
ALIASES = ('makkah',)


STONE = (226, 210, 184)
MARBLE = (244, 240, 230)
GOLD = (226, 178, 74)


def draw(s):
    s.ridge(430, 900, 46, seed=4)
    for x, w, h in ((566, 22, 60), (590, 20, 72), (656, 20, 72), (678, 22, 60)):    # hotel towers
        s.block(x, w, h, color=STONE, windows=True)
        s.poly([(x, h), (x + w / 2, h + 9), (x + w, h)])
    s.block(612, 42, 88, color=STONE, windows=True)           # Clock Tower
    s.block(616, 34, 26, 88, STONE)
    s.ball(633, 101, 10.5, MARBLE)
    s.glow(633, 101, 8.5, (150, 255, 190), 0.8)
    s.line([(633, 101), (633, 108)], 0.9)
    s.line([(633, 101), (638, 103)], 0.9)
    s.poly([(616, 114), (633, 140), (650, 114)], s.tint(STONE, 0.8))
    s.line([(633, 138), (633, 150)], 0.8, s.tint(GOLD))
    s.d.arc([*s.pt(630, 156), *s.pt(636, 150)], -50, 230, fill=s.tint(GOLD), width=max(1, int(s.u)))
    for x in (712, 726, 790, 804):                            # the Great Mosque
        s.minaret(x, 56, 4, color=MARBLE)
    s.arcade(700, 118, 15, 15, color=MARBLE)
    s.block(745, 28, 21, color=MARBLE)
    s.arch(759, 0, 10, 18)
