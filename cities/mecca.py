"""Mecca: the Kaaba in the court of the Great Mosque, the Clock Tower and Jabal al-Nour."""
import math, random

NAME, LAT, LON, TZ = "Mecca", 21.4225, 39.8262, "Asia/Riyadh"
NAME_AR, METHOD = "مكة المكرمة", "makkah"
ALIASES = ("makkah",)

STONE = (222, 200, 168)
MARBLE = (244, 238, 226)
GOLD = (226, 178, 74)
ROCK = (168, 134, 110)


def clock_tower(s, x):
    """Abraj Al Bait: the great clock between its lower towers."""
    for dx, w, h in ((-76, 22, 70), (54, 22, 70), (-50, 23, 88), (27, 23, 88)):
        s.glass(x + dx, w, h, 0, STONE, chance=0.5)
        for k in (0.16, 0.5, 0.84):
            s.rect(x + dx + w * k - 0.6, 0, 1.2, h, s.mat((92, 150, 150)))
        s.rect(x + dx - 0.8, h, w + 1.6, 1.8, s.mat(MARBLE))
        s.solid(x + dx + w / 2, h + 1.8, [(w * 0.42, 0), (w * 0.4, 5), (w * 0.14, 12), (0, 19)], STONE)
    s.block(x - 80, 160, 26, 0, STONE)                         # podium
    for i in range(26):
        s.arch(x - 77 + i * 6.15, 12, 3, 10)
    s.glass(x - 21, 42, 104, 0, STONE, chance=0.55)
    for k in (0.1, 0.36, 0.64, 0.9):
        s.rect(x - 21 + 42 * k - 1, 0, 2, 104, s.mat((92, 150, 150)))
    s.rect(x - 24, 103, 48, 2.4, s.mat(MARBLE))
    s.block(x - 20, 40, 32, 105, STONE)                        # the clock storey
    for dx in (-19, 19):
        s.solid(x + dx, 105, [(2.6, 0), (2.6, 34), (1.8, 38), (0, 45)], STONE)
    s.poly(s.curve(x, 121, 14.6, 14.6, 0, 360, 40), s.mat(GOLD))
    face = (92, 236, 150) if s.night > 0.5 else s.mat((248, 248, 240))
    s.poly(s.curve(x, 121, 13, 13, 0, 360, 40), face)
    s.glow(x, 121, 9, (110, 255, 170), 0.5)
    ink = (250, 255, 250) if s.night > 0.5 else s.mat((34, 74, 60))
    for i in range(12):
        a = math.radians(i * 30)
        s.line([(x + 10 * math.cos(a), 121 + 10 * math.sin(a)), (x + 12 * math.cos(a), 121 + 12 * math.sin(a))], 0.8, ink)
    s.line([(x, 121), (x - 5.6, 125)], 1.2, ink)
    s.line([(x, 121), (x + 5, 129.5)], 0.9, ink)
    s.rect(x - 22, 137, 44, 2, s.mat(MARBLE))
    s.solid(x, 139, [(15, 0), (13, 6), (8, 9), (6.5, 20), (3.4, 23), (2.4, 32), (0.8, 42)], STONE)
    for h in (148, 158, 168):
        s.glow(x, h, 1.2, (120, 255, 170))
    s.line(s.curve(x, 186, 4.4, 4.4, 125, 415, 24), 1.2, s.mat(GOLD))                      # the crescent


def haram_minaret(s, x, h):
    """Slender white minaret with two balconies."""
    s.block(x - 3.4, 6.8, h * 0.3, 0, MARBLE)
    s.solid(x, h * 0.3, [(2.6, 0), (2.4, h * 0.27)], MARBLE)
    s.solid(x, h * 0.55, [(2.4, 0), (4.2, 2), (4.2, 3.4)], MARBLE)
    s.solid(x, h * 0.55 + 3.4, [(2, 0), (1.8, h * 0.22)], MARBLE)
    s.solid(x, h * 0.8, [(1.8, 0), (3.4, 1.6), (3.4, 2.8)], MARBLE)
    s.solid(x, h * 0.8 + 2.8, [(1.5, 0), (1.5, h * 0.06), (1.9, h * 0.085), (0, h * 0.15)], MARBLE)
    s.line([(x, h * 0.95), (x, h * 1.02)], 0.6, s.mat(GOLD))
    for k in (0.2, 0.42, 0.7):
        s.arch(x, h * k, 1.5, 4.5)
    s.glow(x, h * 0.55 + 4, 1.1, (190, 255, 210))
    s.glow(x, h * 0.8 + 3, 1.0, (190, 255, 210))


def kaaba(s, x, y, k):
    """The Kaaba in its black kiswa with the gold band; k is the height."""
    cloth, side = s.mat((44, 42, 48)), s.mat((26, 25, 33))
    w, d = k * 0.66, k * 0.3                                   # the door side and the narrow side turned away
    s.poly([(x - w * 0.6, y - 1.4), (x + w * 0.42, y - 3), (x + w * 0.42 + d * 1.05, y + 1.6), (x + w * 0.4, y + 4)], s.mat((206, 200, 194)))
    A = lambda u, v: (x - w * 0.56 + w * u, y + 1.6 * (1 - u) + (k - 3.4 * (1 - u)) * v)    # front face, u and v in 0..1
    B = lambda u, v: (x + w * 0.44 + d * u, y + 3.4 * u + (k - 6.4 * u) * v)
    s.poly([A(0, 0), A(1, 0), A(1, 1), A(0, 1)], cloth)
    s.poly([B(0, 0), B(1, 0), B(1, 1), B(0, 1)], side)
    for u in range(1, 7):
        s.line([A(u / 7, 0), A(u / 7, 1)], 0.25, s.mat((66, 62, 66)))
    gold, pale = s.mat((232, 188, 84)), s.mat((252, 224, 150))
    for F in (A, B):
        s.poly([F(0, 0.66), F(1, 0.66), F(1, 0.76), F(0, 0.76)], gold)
        for i in range(12 if F is A else 6):                   # woven letters
            u = (i + 0.3) / (12 if F is A else 6)
            s.line([F(u, 0.685), F(u + 0.02, 0.735), F(u + 0.045, 0.7)], 0.4, cloth)
        s.line([F(0, 0.8), F(1, 0.8)], 0.3, gold)
        s.line([F(0, 0.01), F(1, 0.01)], 1.2, pale if F is A else s.mat((190, 180, 168)))
    s.poly([A(0.17, 0.14), A(0.35, 0.14), A(0.35, 0.5), A(0.17, 0.5)], gold)                # the door, near the Black Stone corner
    s.poly([A(0.195, 0.16), A(0.325, 0.16), A(0.325, 0.47), A(0.195, 0.47)], pale)
    s.line([A(0.26, 0.16), A(0.26, 0.47)], 0.3, gold)
    for u in (0.48, 0.66, 0.84):                               # embroidered panels
        s.poly([A(u, 0.55), A(u + 0.09, 0.55), A(u + 0.09, 0.6), A(u, 0.6)], gold)


def pilgrims(s, x, y, back):
    """Rings of pilgrims around the Kaaba; back=True draws those behind it."""
    rnd = random.Random(7)
    for ring in range(13):
        rx, ry = 44 + ring * 15, 8 + ring * 3.0
        n = 26 + ring * 9
        for i in range(n):
            a = 2 * math.pi * (i + rnd.random()) / n
            behind = math.sin(a) > 0
            px, py = x + rx * math.cos(a), y + ry * math.sin(a)
            color = rnd.choice(((248, 246, 240), (248, 246, 240), (240, 236, 226), (52, 52, 66), (198, 186, 170)))
            if behind == back and s.bottom < py < -1.5:
                s.person(px, py, 4.4 - (py - y) * 0.05, color)


def paint(s):
    # the bare hills around the valley, Jabal al-Nour the steep one on the left
    s.depth(0.6)
    s.mountain(-60, 560, 62, seed=14, color=ROCK, peak=0.3)
    s.mountain(420, 1080, 54, seed=22, color=ROCK, peak=0.7)
    s.depth(0.4)
    s.poly([(60, 0), (100, 24), (132, 48), (150, 66), (161, 84), (170, 90), (181, 88), (190, 74), (204, 60), (232, 40), (276, 18), (320, 0)], s.land(ROCK))
    s.poly([(170, 90), (181, 88), (190, 74), (204, 60), (232, 40), (276, 18), (320, 0), (212, 0), (196, 40), (180, 62)] if s.sun_left else
           [(170, 90), (161, 84), (150, 66), (132, 48), (100, 24), (60, 0), (160, 0), (158, 40), (168, 64)], s.mat((132, 102, 94)))
    s.line([(208, 20), (194, 34), (200, 46), (186, 58), (190, 70), (178, 82)], 0.7, s.mat((206, 176, 144)))    # the path to Hira
    s.glow(178, 86, 1)
    s.depth(0.34)
    s.flats(0, 1000, 10, 30, seed=31)
    s.depth(0.14)
    s.floodlight(0.5)
    clock_tower(s, 742)
    # the Great Mosque round the court
    s.depth(0.07)
    s.floodlight(0.75)
    for x, h in ((60, 82), (92, 82), (318, 88), (352, 88), (560, 92), (596, 92), (886, 86), (920, 86)):
        haram_minaret(s, x, h)
    s.rect(0, 27, 1000, 15, s.mat((226, 214, 196)))            # upper storey, then the great arcade
    for i in range(72):
        s.arch(7 + i * 14, 28.5, 7, 11)
    s.rect(0, 41.4, 1000, 1.6, s.mat(MARBLE))
    s.rect(0, 0, 1000, 27, s.mat((238, 226, 206)))
    for i in range(50):
        s.arch(10 + i * 20, 0, 13, 22, None)
        s.line(s.curve(10 + i * 20, 12, 8, 12, 0, 180, 12), 0.7, s.mat((178, 152, 122)))
        s.glow(10 + i * 20, 15, 1.3, strength=0.7)
    s.rect(0, 25.4, 1000, 1.8, s.mat(MARBLE))
    for i in range(125):
        s.rect(i * 8, 43, 4, 1.6, s.mat(MARBLE))
    for x in (206, 456, 700):                                  # gate domes
        s.dome(x, 43, 9, 11, MARBLE, pointed=True)
    s.floodlight(0.45)
    s.depth(0)
    s.plaza(500, (240, 236, 230), (190, 182, 184), joints=46)
    for i in range(7):                                         # marble rings of the mataf
        s.line(s.curve(500, -16, 60 + i * 38, 11 + i * 7.6, 180, 360, 60), 0.35, s.mat((186, 176, 172)))
    pilgrims(s, 500, -17, True)
    s.floodlight(0.7)
    kaaba(s, 500, -17, 66)
    s.floodlight(0.45)
    pilgrims(s, 500, -17, False)
    s.floodlight(0)
    s.dim_bottom(-34, 0.72)
