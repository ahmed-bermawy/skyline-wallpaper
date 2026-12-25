"""Medina: the Prophet's Mosque with the Green Dome, its umbrellas, Quba Mosque and Mount Uhud."""
NAME, LAT, LON, TZ = "Medina", 24.4672, 39.6111, "Asia/Riyadh"
NAME_AR, METHOD = "المدينة المنورة", "makkah"
ALIASES = ("madinah", "madina")

MARBLE = (240, 226, 202)
ROSE = (214, 176, 152)
GREEN = (30, 122, 78)
SILVER = (196, 202, 210)
WHITE = (250, 248, 242)
GOLD = (226, 178, 74)
UHUD = (182, 122, 98)


def minaret(s, x, h):
    """Tall minaret of the Prophet's Mosque: square foot, octagon, round shaft, lantern, gold crescent."""
    s.block(x - 5, 10, h * 0.32, 0, MARBLE)
    for k in (0.1, 0.2):
        s.arch(x, h * k, 3, 7)
    s.solid(x, h * 0.32, [(5.6, 0), (5.6, 2), (3.8, 2.4), (3.6, h * 0.22)], MARBLE)
    s.arch(x, h * 0.4, 2, 8)
    s.solid(x, h * 0.54, [(3.6, 0), (5.4, 2.2), (5.4, 3.8), (2.8, 4), (2.6, h * 0.2)], MARBLE)
    for k in range(4):
        s.rect(x - 2.7, h * (0.6 + k * 0.032), 5.4, 0.7, s.mat(ROSE))
    s.solid(x, h * 0.74, [(2.6, 0), (4.2, 2), (4.2, 3.4), (1.9, 3.6), (1.8, h * 0.09), (2.5, h * 0.11), (1.2, h * 0.17), (0, h * 0.22)], MARBLE)
    s.line([(x, h * 0.95), (x, h * 1.02)], 0.6, s.mat(GOLD))
    s.line(s.curve(x, h * 1.04, 1.5, 1.5, 120, 420, 12), 0.6, s.mat(GOLD))
    for k in (0.33, 0.58, 0.78):
        s.glow(x, h * k, 1.1, (200, 255, 214))


def mosque(s):
    s.block(150, 520, 30, 0, MARBLE, split=0.94)
    for y, h in ((2, 17), (22, 6)):
        for i in range(32):
            s.arch(161 + i * 16.05, y, 7.4 if h > 10 else 4, h)
            if h > 10: s.line(s.curve(161 + i * 16.05, y + 10, 4.6, 8.4, 0, 180, 10), 0.8, s.mat(ROSE))
    s.rect(150, 20, 520, 0.9, s.mat(ROSE))
    s.rect(148, 30, 524, 1.8, s.mat(WHITE))
    for i in range(65):
        s.rect(150 + i * 8, 31.8, 4, 1.8, s.mat(MARBLE))
    for x in (250, 410, 570):                                  # the portals
        s.block(x - 17, 34, 40, 0, MARBLE)
        s.arch(x, 0, 15, 32)
        s.line(s.curve(x, 17, 9.4, 17, 0, 180, 14), 1.2, s.mat(ROSE))
        s.battlement(x - 17, 34, 1.4, 40, 1.2, MARBLE, split=0.6)
    for x in (186, 208, 300, 322, 344, 468, 490, 512, 618, 640):    # sliding domes
        s.dome(x, 32.4, 7, 6, (214, 190, 160))
    # the old mosque: silver dome and the Green Dome over the Prophet's chamber
    s.block(354, 22, 6, 32, MARBLE)
    s.dome(365, 38, 10, 11, SILVER)
    s.block(425, 40, 9, 32, MARBLE)
    for i in range(5):
        s.arch(430 + i * 7.5, 33.5, 3, 6)
    s.dome(445, 41, 18, 22, GREEN, pointed=True)
    s.ribs(445, 41, 18, 22, (16, 88, 58), at=(-0.72, -0.38, 0.38, 0.72), width=0.35)
    s.line([(445, 66), (445, 76)], 0.9, s.mat(GOLD))
    s.line(s.curve(445, 78, 2.2, 2.2, 120, 420, 14), 0.8, s.mat(GOLD))


def quba(s, x):
    """Quba Mosque, white, with four minarets and clustered domes."""
    s.block(x, 150, 19, 0, WHITE)
    for i in range(14):
        s.arch(x + 8 + i * 10.3, 3, 4.4, 11)
    s.rect(x - 1, 19, 152, 1.4, s.mat((226, 218, 206)))
    for dx, r in ((26, 7), (124, 7), (48, 9), (102, 9)):
        s.block(x + dx - r * 0.8, r * 1.6, 4, 20, WHITE)
        s.dome(x + dx, 24, r, r * 1.05, WHITE)
    s.block(x + 62, 26, 10, 20, WHITE)
    s.dome(x + 75, 30, 14, 15, WHITE)
    for dx in (-3, 30, 120, 153):
        h = 72 if dx in (-3, 153) else 64
        s.block(x + dx - 3.6, 7.2, h * 0.42, 0, WHITE)
        s.solid(x + dx, h * 0.42, [(4.8, 0), (4.8, 1.6), (3, 2), (2.8, h * 0.24), (4.2, h * 0.27), (4.2, h * 0.29), (2, h * 0.3), (2, h * 0.4), (2.6, h * 0.42), (0, h * 0.56)], WHITE)
        s.arch(x + dx, h * 0.24, 2, 7)
        s.glow(x + dx, h * 0.44, 1, (200, 255, 214))
        s.glow(x + dx, h * 0.72, 0.9, (200, 255, 214))


def umbrella(s, x, y, k):
    """Folding sunshade of the courtyard: open by day, furled at night."""
    cloth, seam, gold = s.mat((250, 244, 228)), s.mat((130, 158, 190)), s.mat(GOLD)
    s.rect(x - 0.035 * k, y, 0.07 * k, k * 0.86, s.mat((226, 214, 190)))
    s.rect(x - 0.07 * k, y, 0.14 * k, k * 0.1, s.mat((206, 186, 158)))
    if s.day > 0.15:
        top, half = y + k * 0.98, 0.68 * k
        s.poly([(x - half, top), (x, y + k * 0.66), (x + half, top), (x + half * 0.5, top + k * 0.03), (x, top + k * 0.015), (x - half * 0.5, top + k * 0.03)], cloth)
        s.poly([(x, y + k * 0.66), (x + half, top), (x + half * 0.5, top + k * 0.03), (x, top + k * 0.015)] if s.sun_left else
               [(x, y + k * 0.66), (x - half, top), (x - half * 0.5, top + k * 0.03), (x, top + k * 0.015)], s.mat((224, 212, 200)))
        for a in (-0.66, -0.33, 0, 0.33, 0.66):
            s.line([(x, y + k * 0.66), (x + a * half, top + k * 0.01)], 0.012 * k, seam)
        s.rect(x - half, top - 0.012 * k, half * 2, 0.022 * k, gold)
    else:
        s.solid(x, y + k * 0.5, [(0.03 * k, 0), (0.09 * k, 0.12 * k), (0.07 * k, 0.4 * k), (0, 0.6 * k)], (240, 232, 214))
        s.glow(x, y + k * 0.46, 0.04 * k)


def paint(s):
    s.depth(0.52)
    s.mountain(-80, 700, 66, seed=9, color=UHUD, peak=0.55, rough=0.3)                     # Mount Uhud
    s.mountain(560, 1120, 46, seed=33, color=UHUD, peak=0.4, rough=0.3)
    s.depth(0.42)
    s.flats(0, 1000, 10, 28, seed=61, colors=((232, 214, 184), (222, 200, 170), (240, 226, 204)))
    s.depth(0.2)
    s.trees(690, 1000, 6, 10, 0, seed=5, gap=8)
    s.floodlight(0.7)
    quba(s, 786)
    s.depth(0.06)
    for x, h in ((158, 98), (308, 104), (512, 104), (662, 98)):
        minaret(s, x, h)
    mosque(s)
    s.floodlight(0.4)
    s.depth(0)
    s.plaza(445, (240, 232, 220), (186, 172, 170), joints=40)
    for x, h in ((700, 24), (722, 29), (748, 22), (964, 26), (985, 21), (112, 27), (88, 22)):
        s.date_palm(x, h, -3)
    for i in range(8):
        umbrella(s, 72 + i * 92, -10, 22)
    for i in range(7):
        umbrella(s, 20 + i * 150, -30, 34)
    s.crowd(70, 160, 960, -5, -46, seed=8, colors=((248, 246, 240), (236, 230, 220), (60, 58, 74), (198, 176, 150), (126, 152, 176)))
    s.floodlight(0)
    s.dim_bottom(-30, 0.7)
