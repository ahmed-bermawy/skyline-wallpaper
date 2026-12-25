"""Tokyo: Mount Fuji, Tokyo Tower, the Skytree, Senso-ji and its pagoda among the cherry blossom."""
import random

NAME, LAT, LON, TZ = "Tokyo", 35.6762, 139.6503, "Asia/Tokyo"
NAME_AR, METHOD = "طوكيو", "mwl"

RED = (226, 82, 52)
VERMILION = (206, 58, 44)
WHITE = (248, 246, 242)
TILE = (92, 104, 122)
GOLD = (232, 184, 82)
BLOSSOM = (248, 190, 206)


def fuji(s, x, h):
    side = lambda t: h * (1 - t) ** 1.7
    n = 40
    left = [(x - 14 - 320 * i / n, side(i / n)) for i in range(n + 1)]
    right = [(x + 14 + 320 * i / n, side(i / n)) for i in range(n + 1)]
    s.poly(left[::-1] + [(x - 5, h - 2), (x + 6, h - 1)] + right, s.mat((112, 132, 170)))
    shade = right if s.sun_left else left
    s.poly([(x, h - 2)] + shade + [(x, 0)], s.mat((86, 104, 148)) + (120,))
    snow = [(px, py) for px, py in left if py > h * 0.62][::-1] + [(x - 5, h - 2), (x + 6, h - 1)] + [(px, py) for px, py in right if py > h * 0.62]
    a, b = snow[0], snow[-1]
    rnd = random.Random(5)
    jag = [(b[0] + (a[0] - b[0]) * i / 14, h * 0.62 + (rnd.uniform(6, 15) if i % 2 else rnd.uniform(-9, 0))) for i in range(1, 14)]
    s.poly(snow + jag, s.mat((250, 250, 254)))
    s.poly([p for p in snow if (p[0] > x) == s.sun_left] + [(x + (22 if s.sun_left else -22), h * 0.7), (x, h * 0.8)], s.mat((206, 216, 236)))


def tokyo_tower(s, x, y):
    """Red and white lattice on four spreading legs."""
    half = lambda h: 1.2 + 29 * (1 - h / 128) ** 2.5 + 2.4 * (1 - h / 128)
    bands = [(0, 34, RED), (34, 47, WHITE), (47, 64, RED), (64, 77, WHITE), (77, 92, RED), (92, 106, WHITE), (106, 128, RED)]
    dark = s.mat((150, 48, 40))
    for a, b, c in bands:
        left, right = s.faces(c)
        hs = [a + (b - a) * i / 6 for i in range(7)]
        for side, fill in ((-1, left), (1, right)):
            inner = lambda h: max(0, half(h) - 10) if h < 26 else 0
            s.poly([(x + side * half(h), y + h) for h in hs] + [(x + side * inner(h), y + h) for h in reversed(hs)], fill)
    for h in range(0, 124, 5):
        for side in (-1, 1):
            i0, i1 = (max(0, half(h) - 10), max(0, half(h + 5) - 10)) if h < 26 else (-half(h), -half(h + 5))
            if h >= 26 and side < 0: continue
            s.line([(x + side * half(h), y + h), (x + side * i1, y + h + 5)], 0.4, dark)
            s.line([(x + side * i0, y + h), (x + side * half(h + 5), y + h + 5)], 0.4, dark)
    s.line(s.curve(x, y, half(0) - 10, 24, 0, 180, 24), 1.4, s.mat(RED))
    s.block(x - 13, 26, 8, y + 56, WHITE)                      # main deck
    s.rect(x - 13, y + 58, 26, 2, (255, 226, 160) if s.night > 0.4 else s.mat((92, 122, 150)))
    s.rect(x - 13, y + 61, 26, 1.6, (255, 226, 160) if s.night > 0.4 else s.mat((92, 122, 150)))
    s.block(x - 4.6, 9.2, 5, y + 96, WHITE)
    s.rect(x - 4.6, y + 97.6, 9.2, 1.8, (255, 226, 160) if s.night > 0.4 else s.mat((92, 122, 150)))
    s.solid(x, y + 126, [(1.2, 0), (0.8, 10), (0.2, 24)], WHITE)
    s.glow(x, y + 149, 0.8, (255, 90, 80))
    if s.night:
        for h in range(4, 124, 8):
            s.glow(x - half(h) * 0.8, y + h, 0.7, (255, 170, 90))
            s.glow(x + half(h) * 0.8, y + h, 0.7, (255, 170, 90))


def skytree(s, x):
    c = (222, 228, 236)
    s.solid(x, 0, [(13, 0), (9, 26), (6.6, 60), (5.4, 104)], c)
    mesh = s.mat((160, 174, 192))
    w = lambda h: 13 - 7.8 * (h / 104) ** 0.62
    for h in range(0, 100, 5):
        s.line([(x - w(h), h), (x + w(h + 5), h + 5)], 0.35, mesh)
        s.line([(x + w(h), h), (x - w(h + 5), h + 5)], 0.35, mesh)
    s.solid(x, 100, [(5.6, 0), (11, 6), (12, 11), (11.4, 13), (5, 14)], c)
    s.rect(x - 11.6, 107.4, 23.2, 2, (190, 224, 255) if s.night > 0.4 else s.mat((92, 122, 150)))
    s.solid(x, 114, [(4.4, 0), (4, 14), (7.4, 17), (7.6, 21), (3, 23)], c)
    s.rect(x - 7.4, 131.6, 14.8, 1.6, (190, 224, 255) if s.night > 0.4 else s.mat((92, 122, 150)))
    s.solid(x, 137, [(2.2, 0), (1.8, 14), (0.6, 15), (0.2, 28)], c)
    for h in (20, 46, 72, 98, 122):
        s.glow(x, h, 3, (120, 180, 255), 0.4)


def eaves(s, x, y, w, h, lift, color=TILE):
    """Japanese roof: concave slopes and corners that turn up."""
    pts = [(x - w, y + lift), (x - w * 0.86, y + h * 0.12), (x - w * 0.6, y + h * 0.45), (x - w * 0.42, y + h), (x + w * 0.42, y + h), (x + w * 0.6, y + h * 0.45), (x + w * 0.86, y + h * 0.12), (x + w, y + lift), (x + w * 0.8, y - 0.6), (x - w * 0.8, y - 0.6)]
    s.roof(pts, color)
    far = [(x + a, b) for a, b in ((w * 0.42, y + h), (w * 0.6, y + h * 0.45), (w * 0.86, y + h * 0.12), (w, y + lift), (w * 0.8, y - 0.6), (w * 0.1, y - 0.6), (w * 0.1, y + h))]
    s.poly(far if s.sun_left else [(2 * x - a, b) for a, b in far], (16, 22, 54, 60))
    s.line([(x - w, y + lift), (x - w * 0.8, y - 0.6), (x + w * 0.8, y - 0.6), (x + w, y + lift)], 0.7, s.mat((236, 206, 150)))


def pagoda(s, x, y):
    """The five-storey pagoda of Senso-ji."""
    s.rect(x - 24, y, 48, 3, s.mat((206, 198, 186)))
    b, w = y + 3, 15
    for i in range(5):
        s.block(x - w, 2 * w, 12, b, VERMILION)
        for k in (-0.62, 0, 0.62):
            s.rect(x + k * w - 1.7, b + 1.6, 3.4, 7, s.mat(WHITE))
            s.rect(x + k * w - 1, b + 1.6, 2, 6, (255, 206, 120) if s.night > 0.5 else s.mat((112, 62, 52)))
        s.rect(x - w - 1.4, b, 2 * w + 2.8, 1.2, s.mat((236, 112, 76)))
        eaves(s, x, b + 11, w + 11, 5.6, 2.4)
        b, w = b + 16, w - 1.5
    s.solid(x, b, [(6, 0), (1.4, 3), (0.6, 4), (0.6, 26)], GOLD)
    for i in range(7):
        s.rect(x - 2.6 + i * 0.16, b + 6 + i * 2.2, 5.2 - i * 0.32, 0.9, s.mat(GOLD))


def sensoji(s, x, y):
    """The Kaminarimon thunder gate with its huge lantern."""
    s.rect(x - 44, y, 88, 2, s.mat((206, 198, 186)))
    for dx in (-36, -15, 15, 36):
        s.block(x + dx - 2.4, 4.8, 33, y + 2, VERMILION)
    for dx in (-25.5, 25.5):
        s.rect(x + dx - 8, y + 2, 16, 26, s.mat((132, 52, 46)))
        for k in range(6):
            s.rect(x + dx - 7.4 + k * 2.8, y + 3, 0.8, 22, s.mat((214, 92, 64)))
        s.rect(x + dx - 8, y + 25, 16, 3, s.mat(WHITE))
    s.rect(x - 40, y + 30, 80, 5, s.mat(VERMILION))
    for i in range(13):
        s.rect(x - 38 + i * 6.2, y + 31, 2, 3, s.mat(GOLD))
    eaves(s, x, y + 35, 54, 16, 4)
    s.rect(x - 23, y + 50, 46, 3, s.mat((66, 76, 94)))
    for dx in (-23, 23):
        s.poly([(x + dx - 2, y + 50), (x + dx, y + 57), (x + dx + 2, y + 50)], s.mat(GOLD))
    red = (238, 74, 50) if s.night > 0.5 else s.mat((214, 52, 44))
    s.poly(s.curve(x, y + 18, 8.4, 10.4, 0, 360, 30), red)     # the great lantern
    s.rect(x - 6, y + 27, 12, 2, s.mat((46, 44, 52)))
    s.rect(x - 6, y + 7, 12, 2, s.mat((46, 44, 52)))
    ink = s.mat((38, 34, 42))
    for a, b, c, d in ((-3.6, 23, 3.6, 23), (0, 25, 0, 19), (-4, 20.6, -4, 18.6), (4, 20.6, 4, 18.6), (-4, 20.6, 4, 20.6), (-3, 16, 3, 16), (-3, 13, 3, 13), (-3, 16, -3, 11), (3, 16, 3, 11), (0, 16, 0, 11), (-3, 11, 3, 11)):
        s.line([(x + a, y + b), (x + c, y + d)], 0.8, ink)
    s.glow(x, y + 18, 5, (255, 130, 80), 0.4)


def cherry(s, x, h, y):
    """Cherry tree in full blossom."""
    rnd = random.Random(int(x * 7))
    trunk = s.mat((98, 72, 72))
    s.poly([(x - h * 0.05, y), (x - h * 0.02, y + h * 0.5), (x + h * 0.03, y + h * 0.5), (x + h * 0.06, y)], trunk)
    for a in (-0.32, -0.14, 0.18, 0.34):
        s.line([(x, y + h * 0.36), (x + a * h * 0.6, y + h * 0.58), (x + a * h, y + h * 0.74)], h * 0.028, trunk)
    side = -1 if s.sun_left else 1
    for tone, n, spread, off in (((206, 134, 164), 10, 0.44, 0), (BLOSSOM, 11, 0.38, 0.05), ((255, 226, 232), 8, 0.28, 0.12)):
        for _ in range(n):
            cx, cy = x + (rnd.uniform(-spread, spread) + side * off) * h, y + h * (0.68 + off * 0.6 + rnd.uniform(-0.14, 0.17))
            r = h * rnd.uniform(0.1, 0.17)
            s.poly(s.curve(cx, cy, r, r * 0.82, 0, 360, 12), s.land(tone, 0.75))


def paint(s):
    s.depth(0.42)
    fuji(s, 330, 118)
    s.depth(0.62)
    s.skyline(0, 1000, 12, 38, seed=7)
    s.depth(0.42)
    s.skyline(420, 1000, 26, 74, seed=8, colors=((164, 190, 208), (196, 200, 204), (212, 204, 192), (136, 172, 204)))
    s.depth(0.26)
    s.skyline(560, 760, 34, 84, seed=9)
    s.flats(0, 1000, 12, 28, seed=10, colors=(WHITE, (222, 216, 208), (206, 200, 198), (232, 222, 206)))
    s.depth(0.14)
    s.floodlight(0.5)
    skytree(s, 836)
    s.depth(0.08)
    tokyo_tower(s, 566, 2)
    s.floodlight(0)
    s.trees(0, 1000, 10, 16, 0, seed=4, gap=9)
    s.floodlight(0.65)
    s.depth(0.03)
    pagoda(s, 92, 0)
    sensoji(s, 226, -2)
    s.floodlight(0)
    s.depth(0)
    s.ground(0.4, -12, (150, 164, 108), (176, 186, 126))       # the river bank under the blossom
    s.poly([(150, -1), (300, -1), (330, -12), (120, -12)], s.land((222, 212, 196)))
    rnd = random.Random(6)
    for x in list(range(18, 60, 22)) + [146, 164] + list(range(296, 1000, 25)):
        cherry(s, x + rnd.uniform(-5, 5), rnd.uniform(19, 28), rnd.uniform(-9, -3))
    s.crowd(40, 130, 960, -4, -11, seed=5, colors=((66, 68, 98), (206, 90, 110), (126, 152, 176), (236, 230, 220), (96, 120, 96)))
    s.rect(0, -14.4, 1000, 3, s.land((186, 178, 166)))
    s.rect(0, -12, 1000, 0.8, s.land((232, 226, 214)))
    for i in range(26):                                        # paper lanterns along the water
        x = 20 + i * 38.5
        s.line([(x, -12), (x, -4)], 0.3, s.mat((110, 92, 88)))
        s.poly(s.curve(x, -4.6, 1.4, 1.9, 0, 360, 10), (255, 150, 110) if s.night > 0.5 else s.mat((238, 112, 92)))
        s.glow(x, -4.6, 1.2, (255, 170, 120))
    s.river(-14, (74, 116, 146))
    rnd = random.Random(9)
    for _ in range(150):                                       # petals on the water and in the air
        x, y = rnd.uniform(0, 1000), rnd.uniform(-64, -16)
        s.poly([(x - 0.9, y), (x, y + 0.4), (x + 0.9, y), (x, y - 0.4)], s.mat((255, 216, 226)))
    for _ in range(60):
        x, y = rnd.uniform(0, 1000), rnd.uniform(-10, 46)
        s.poly([(x - 0.7, y), (x, y + 0.7), (x + 0.7, y), (x, y - 0.6)], s.mat((255, 214, 224)))
    for x, y, k, f in ((430, -28, 58, 1), (700, -38, 74, -1)):    # roofed yakatabune boats
        P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
        s.poly(P((-0.54, 0.09), (-0.46, -0.04), (0.44, -0.04), (0.6, 0.12), (0.4, 0.05), (-0.42, 0.05)), s.mat((132, 84, 62)))
        s.poly(P((-0.38, 0.05), (-0.38, 0.13), (0.32, 0.13), (0.32, 0.05)), (255, 214, 140) if s.night > 0.5 else s.mat((240, 226, 196)))
        s.poly(P((-0.43, 0.13), (-0.38, 0.17), (0.32, 0.17), (0.37, 0.13)), s.mat(TILE))
        for i in range(9):
            s.poly(s.curve(x + (-0.36 + i * 0.083) * k * f, y + 0.115 * k, 0.014 * k, 0.02 * k, 0, 360, 8), s.mat((226, 70, 54)))
            s.glow(x + (-0.36 + i * 0.083) * k * f, y + 0.115 * k, 0.012 * k, (255, 130, 90))
    s.dim_bottom(-48, 0.6)
