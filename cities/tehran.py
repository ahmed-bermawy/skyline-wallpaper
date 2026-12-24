"""Tehran: the Azadi Tower and Milad Tower beneath the Alborz."""

NAME, LAT, LON, TZ = "Tehran", 35.6892, 51.389, "Asia/Tehran"


MARBLE = (242, 238, 228)


def draw(s):
    s.ridge(360, 960, 96, seed=164, fade=0.62, snow=26)       # the Alborz
    s.houses(470, 600, 10, 30, seed=162)
    s.houses(736, 860, 10, 32, seed=163)
    # Azadi Tower: flared legs sweeping up into a square crown
    left, right = s.faces(MARBLE)
    leg = [(34 - 23 * (t / 10) ** 0.55, 38 * t / 10) for t in range(11)]
    arch = [(14 * (1 - (t / 8) ** 2) ** 0.5, 25 * t / 8) for t in range(9)]
    s.poly([(670 - hw, y) for hw, y in leg] + [(659, 58), (670, 58)] + [(670 - hw, y) for hw, y in reversed(arch)], left)
    s.poly([(670 + hw, y) for hw, y in leg] + [(681, 58), (670, 58)] + [(670 + hw, y) for hw, y in reversed(arch)], right)
    s.rect(658, 58, 24, 2)
    for x in (663, 670, 677):
        s.arch(x, 44, 3, 9)
    # Milad Tower: a slim shaft, a wide pod and a mast
    s.block(781.5, 5, 78, color=MARBLE)
    s.poly([(781, 74), (773, 83), (795, 83), (787, 74)], left)
    s.block(773, 22, 4, 83, MARBLE)
    s.poly([(775, 87), (781, 93), (787, 93), (793, 87)], right)
    s.line([(784, 93), (784, 122)], 0.8)
    s.glow(784, 121, 0.8, (255, 90, 80))
