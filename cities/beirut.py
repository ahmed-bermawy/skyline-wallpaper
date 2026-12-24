"""Beirut: the Pigeon Rocks at Raouche."""

NAME, LAT, LON, TZ = "Beirut", 33.8938, 35.5018, "Asia/Beirut"


ROCK = (206, 180, 146)


def draw(s):
    s.ridge(380, 700, 44, seed=52, fade=0.7, snow=9)          # Mount Lebanon
    s.poly([(400, 0), (404, 9), (560, 13), (590, 10), (598, 0)])
    s.houses(410, 585, 20, 56, seed=53)
    left, right = s.faces(ROCK)
    # the big rock, with the sea arch cut through it
    s.poly([(650, 0), (646, 14), (652, 32), (661, 44), (676, 49), (682, 49), (682, 22), (676, 19), (671, 11), (669, 0)], left)
    s.poly([(682, 49), (703, 46), (715, 36), (720, 18), (717, 0), (696, 0), (694, 11), (689, 19), (682, 22)], right)
    # the slender one
    s.poly([(752, 0), (750, 14), (755, 30), (761, 38), (763, 0)], left)
    s.poly([(761, 38), (768, 32), (773, 13), (771, 0), (763, 0)], right)


def foreground(s):
    s.water(0, boats=((625, 2.6), (736, 2.6), (850, 4.0)))
