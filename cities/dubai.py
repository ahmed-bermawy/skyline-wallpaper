"""Dubai: Burj Khalifa and the sail of the Burj Al Arab."""

NAME, LAT, LON, TZ = "Dubai", 25.2048, 55.2708, "Asia/Dubai"


GLASS = (146, 180, 208)
WHITE = (240, 242, 244)


def draw(s):
    s.houses(520, 740, 14, 50, seed=141, color=GLASS)
    for w, h in ((34, 34), (27, 58), (20, 84), (13, 108), (7, 128)):    # Burj Khalifa, tier by tier
        s.block(650 - w / 2, w, h, color=GLASS, windows=True)
    s.poly([(648, 128), (650, 158), (652, 128)])
    s.glow(650, 156, 0.9, (255, 90, 80))
    for x in (584, 602):                                      # Emirates Towers
        s.block(x, 12, 58, color=GLASS, windows=True)
        s.poly([(x, 58), (x + 12, 74), (x + 12, 58)])
    # Burj Al Arab: a mast and a billowing sail
    sail = [(804 - 30 * (1 - (y / 62) ** 2) ** 0.6, y) for y in range(0, 63, 2)]
    s.poly([(804, 0)] + sail, s.tint(WHITE))
    for y in (16, 30, 44):
        s.line([(804 - 30 * (1 - (y / 62) ** 2) ** 0.6, y), (804, y)], 0.6)
    s.rect(803, 0, 2.6, 66)
    s.line([(804.3, 66), (804.3, 76)], 0.6)
    s.rect(790, 56, 12, 1.4)                                  # helipad
    s.rect(768, 0, 46, 3)


def foreground(s):
    s.water(715, bend=50, boats=((850, 4.0),))
