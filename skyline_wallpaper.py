#!/usr/bin/env python3
"""skyline-wallpaper: a live sky wallpaper for GNOME, with your city's skyline.

Draws the real sky for your city (sun, moon phase, stars, planets, weather, twilight
colours) once a minute and sets it as the desktop wallpaper. Also shows sun and prayer
times. Python + Pillow only. The weather is its only use of the network, and
`weather off` stops it.
"""
import argparse, difflib, functools, importlib, json, math, os, random, subprocess, sys, time, unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import decorations, notify, sky, weather
from prayer import METHODS, PRAYERS, hijri, jd, next_prayer, rules_for, solar_events
from scene import Scene, lerp
from words import LANGUAGES, can_draw, system_language

APP = "skyline-wallpaper"
CFG = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / APP / "config.json"
OUT = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / APP
RAD = math.pi / 180

# ---------- astronomy ----------
def alt_az(ra_h, dec, j, lat, lon):
    gmst = (18.697374558 + 24.06570982441908 * (j - 2451545.0)) % 24
    ha = ((gmst + lon / 15 - ra_h) % 24) * 15 * RAD
    la, de = lat * RAD, dec * RAD
    alt = math.asin(math.sin(la) * math.sin(de) + math.cos(la) * math.cos(de) * math.cos(ha))
    az = math.atan2(-math.cos(de) * math.sin(ha),
                    math.sin(de) * math.cos(la) - math.cos(de) * math.sin(la) * math.cos(ha))
    return math.degrees(alt), math.degrees(az) % 360

def sun_pos(j, lat, lon):
    d = j - 2451545.0
    g = (357.529 + 0.98560028 * d) % 360
    q = (280.459 + 0.98564736 * d) % 360
    L = (q + 1.915 * math.sin(g * RAD) + 0.020 * math.sin(2 * g * RAD)) % 360
    e = 23.439 * RAD
    ra = math.atan2(math.cos(e) * math.sin(L * RAD), math.cos(L * RAD)) / RAD / 15 % 24
    dec = math.degrees(math.asin(math.sin(e) * math.sin(L * RAD)))
    return alt_az(ra, dec, j, lat, lon)

def moon_pos(j, lat, lon):
    """Approximate Moon alt/az, illuminated fraction and waxing flag (~1 deg accuracy)."""
    d = j - 2451545.0
    L = (218.316 + 13.176396 * d) % 360
    M = (134.963 + 13.064993 * d) % 360
    F = (93.272 + 13.229350 * d) % 360
    lam = L + 6.289 * math.sin(M * RAD)
    beta = 5.128 * math.sin(F * RAD)
    e = 23.439 * RAD
    x = math.cos(beta * RAD) * math.cos(lam * RAD)
    y = math.cos(beta * RAD) * math.sin(lam * RAD) * math.cos(e) - math.sin(beta * RAD) * math.sin(e)
    z = math.cos(beta * RAD) * math.sin(lam * RAD) * math.sin(e) + math.sin(beta * RAD) * math.cos(e)
    ra = math.atan2(y, x) / RAD / 15 % 24
    dec = math.degrees(math.asin(z))
    alt, az = alt_az(ra, dec, j, lat, lon)
    sun_lon = (280.459 + 0.98564736 * d + 1.915 * math.sin((357.529 + 0.98560028 * d) * RAD)) % 360
    elong = (lam - sun_lon) % 360
    return alt, az, (1 - math.cos(elong * RAD)) / 2, elong < 180

# ---------- rendering ----------
# Sky palette: (sun altitude, [colour at zenith .. horizon]). Five vertical stops per
# altitude, so the sky has real bands (navy > indigo > purple > magenta > orange at dusk)
# instead of a single two-colour fade. Altitudes in between are blended stop by stop.
STOP_T = (0.0, 0.30, 0.60, 0.85, 1.0)
SKY = [
    (-18, [(3, 5, 15), (5, 8, 24), (8, 12, 34), (12, 18, 46), (16, 24, 58)]),               # deep night
    (-12, [(8, 12, 36), (14, 20, 52), (28, 34, 78), (52, 54, 100), (82, 70, 122)]),          # nautical dusk / dawn
    (-6,  [(26, 36, 88), (48, 54, 110), (92, 66, 122), (168, 90, 112), (228, 124, 92)]),     # civil twilight: purple + magenta
    (-2,  [(34, 46, 104), (70, 66, 124), (136, 80, 124), (210, 108, 100), (246, 146, 86)]),  # sun just set / about to rise
    (1,   [(44, 70, 140), (96, 96, 156), (176, 112, 140), (236, 140, 104), (255, 178, 96)]), # sunrise / sunset
    (5,   [(54, 100, 176), (104, 140, 202), (186, 168, 192), (240, 188, 150), (253, 206, 134)]),  # golden hour
    (12,  [(52, 110, 192), (98, 150, 212), (150, 184, 224), (205, 208, 212), (242, 218, 182)]),   # morning / late afternoon
    (28,  [(44, 108, 200), (86, 150, 222), (130, 180, 232), (172, 204, 238), (202, 222, 240)]),
    (90,  [(28, 88, 190), (50, 118, 208), (84, 152, 224), (128, 184, 236), (166, 208, 242)]),     # midday
]
def sky_stops(alt):
    """Five colours (zenith to horizon) for a sun altitude."""
    if alt <= SKY[0][0]: return SKY[0][1]
    for (a0, s0), (a1, s1) in zip(SKY, SKY[1:]):
        if alt <= a1:
            t = (alt - a0) / (a1 - a0)
            t = t * t * (3 - 2 * t)                      # smoothstep: slower, softer transitions
            return [lerp(c0, c1, t) for c0, c1 in zip(s0, s1)]
    return SKY[-1][1]
def sky_at(stops, t):
    for (t0, t1), (c0, c1) in zip(zip(STOP_T, STOP_T[1:]), zip(stops, stops[1:])):
        if t <= t1:
            u = (t - t0) / (t1 - t0)
            return lerp(c0, c1, u * u * (3 - 2 * u))
    return stops[-1]

FONTS = "/usr/share/fonts/truetype/"
@functools.lru_cache
def font_file(bold, code):
    """A sans font for the language on any distribution: Noto, else DejaVu, else whatever fontconfig suggests."""
    weight = "Bold" if bold else "Regular"
    for p in (f"{FONTS}noto/NotoSans{'Arabic' if code == 'ar' else ''}-{weight}.ttf", f"{FONTS}dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf"):
        if os.path.exists(p): return p
    try:
        p = subprocess.run(["fc-match", "-f", "%{file}", f"sans{':bold' if bold else ''}:lang={code}"], capture_output=True, text=True).stdout
        ImageFont.truetype(p, 10)
        return p
    except OSError: sys.exit("no usable font found: please install Noto Sans or DejaVu Sans")

def font(size, bold=False, code="en"):
    return ImageFont.truetype(font_file(bold, code), size)

def soft_glow(size, center, radius, color, strength, squash=1.0):
    """Radial glow drawn at 1/4 resolution then upscaled (cheap and smooth).
    squash < 1 flattens it vertically, so low-sun light spreads along the horizon."""
    q = 4
    sw, sh = size[0] // q, size[1] // q
    g = Image.new("RGB", (sw, sh), (0, 0, 0))
    gd = ImageDraw.Draw(g)
    cx, cy, r = center[0] / q, center[1] / q, radius / q
    steps = 40
    for i in range(steps):
        t = i / steps                     # 0 outer .. 1 inner
        rr = r * (1 - t)
        k = (t ** 2.2) * strength
        gd.ellipse([cx - rr, cy - rr * squash, cx + rr, cy + rr * squash], fill=tuple(min(255, int(c * k)) for c in color))
    return g.filter(ImageFilter.GaussianBlur(5)).resize(size, Image.BILINEAR)

def shade(img, place, seen, texts):
    """Darken the picture softly behind the texts, given as (place, words, font options).
    `seen` is a mask of where and how much, and `place` the corner of that mask in the picture."""
    H = img.height
    for (x, y), text, how in texts:
        mask = Image.new("L", seen.size, 0)
        ImageDraw.Draw(mask).text((x - place[0], y - place[1]), text, fill=255, stroke_width=max(1, round(H * 0.006)), stroke_fill=255, **how)
        if not mask.getbbox(): continue
        mask = mask.filter(ImageFilter.GaussianBlur(H * 0.003)).point(lambda v: int(v * 0.8))
        img.paste((20, 12, 30), place, ImageChops.multiply(mask, seen))

def shade_moon(img, place, seen, texts):
    """Darken the moon behind the texts in front of it. `seen` is a mask of the part of its disc that nothing hides."""
    shade(img, place, seen, texts)

def shade_snow(img, texts, land=None, enough=105):
    """Darken what is bright behind the texts, just enough to read them. `land` is a mask of where to do so (None: everywhere).
    `enough` is the grey on which the letters are easy to read; the default fits white ones."""
    d = ImageDraw.Draw(img)
    need = lambda v: max(0.0, (v - enough) / (v - 15)) / 0.8 if v > enough else 0.0      # shade() paints 0.8 of it
    room = round(img.height * 0.016)
    for (x, y), text, how in texts:
        a, b, c, e = d.textbbox((x, y), text, **how)
        place = max(0, int(a) - room), max(0, int(b) - room)
        box = img.crop((*place, min(img.width, int(c) + room), min(img.height, int(e) + room)))
        seen = box.convert("L").point(lambda v: min(255, round(255 * need(v))))
        if land: seen = ImageChops.multiply(seen, land.crop((*place, place[0] + box.width, place[1] + box.height)))
        shade(img, place, seen, [((x, y), text, how)])

def dune(w, h, y0, amp, seed, phase=0.0):
    rnd = random.Random(seed)
    waves = [(rnd.uniform(0.6, 2.2), rnd.uniform(0, 6.28), rnd.uniform(0.4, 1)) for _ in range(3)]
    pts = []
    for x in range(0, w + 8, 8):
        u = x / w
        yy = y0 - amp * sum(a * math.sin(f * 6.28 * u + p + phase) for f, p, a in waves) / 3
        pts.append((x, yy))
    return pts + [(w, h), (0, h)]

def city_blocks(d, w, horizon, col, white, snow, seed=7):
    rnd = random.Random(seed)
    x = 0
    while x < w:
        bw = rnd.choice([30, 44, 60, 80]); bh = rnd.choice([0, 6, 14, 26, 48, 80, 20])
        if bh: d.rectangle([x, horizon - bh, x + bw, horizon + 2], fill=col)
        if bh and snow: d.rectangle([x, horizon - bh, x + bw, horizon - bh + 2 + 6 * snow], fill=white)
        x += bw + rnd.choice([0, 0, 6, 14])

def render(now, lat, lon, w=1920, h=1080, city=None, wx=None, code="en", rules=None, decorated=True):
    """The picture for one moment.

    `wx` is a weather.Weather (None: a clear sky), `code` a language of words.py, and `rules`
    prayer.Rules (None: the way of the city's country). `decorated` allows the decorations of Ramadan and Eid."""
    lang, rules = LANGUAGES[code], rules or rules_for(city)
    S = 2
    W, H = w * S, h * S
    j = jd(now)
    s_alt, s_az = sun_pos(j, lat, lon)
    m_alt, m_az, m_frac, waxing = moon_pos(j, lat, lon)
    ev = solar_events(now, lat, lon, rules)
    horizon = int(H * 0.76)
    gloom = sky.gloom_of(wx)

    # sky gradient
    stops = sky_stops(s_alt)
    if gloom:                                           # no sunset colours through a grey sky
        light, dark = sky.cloud_colors(s_alt, 1)
        stops = [lerp(c, lerp(dark, light, 0.35 + 0.65 * v), 0.85 * min(1, gloom * 1.4)) for c, v in zip(stops, STOP_T)]
    hor = stops[-1]
    col = Image.new("RGB", (1, horizon))
    for y in range(horizon):
        col.putpixel((0, y), sky_at(stops, y / horizon))
    img = Image.new("RGB", (W, H), hor)
    img.paste(col.resize((W, horizon)), (0, 0))
    # fine grain breaks up 8-bit banding in the long, soft gradients
    noise = Image.effect_noise((W // 2, horizon // 2), 5).resize((W, horizon), Image.BILINEAR)
    sky_part = img.crop((0, 0, W, horizon))
    img.paste(ImageChops.add(sky_part, noise.convert("RGB"), 1.0, -128), (0, 0))

    # sun arc geometry: sunrise on the left, sunset on the right
    cx, rx, ry = W / 2, W * 0.385, H * 0.48
    sr, ss = ev["rise"], ev["set"]
    frac = (now - sr).total_seconds() / max(1, (ss - sr).total_seconds()) if sr and ss else 0.5
    ang = math.pi * frac
    sx, sy = cx - rx * math.cos(ang), horizon - ry * math.sin(ang)

    # light of the sun: a wide warm bloom hugging the horizon when low, a pale halo when high
    if s_alt > -14:
        low = max(0.0, min(1.0, 1 - s_alt / 25))              # 1 at the horizon .. 0 when high
        fade = (1.0 if s_alt > -2 else max(0.0, 1 + (s_alt + 2) / 12)) * (1 - 0.85 * gloom)
        gy = min(sy, horizon)
        # 1. broad horizon wash, spreads sideways and tints the whole low sky
        img = ImageChops.add(img, soft_glow((W, H), (sx, horizon), W * (0.30 + 0.35 * low), lerp((255, 214, 170), (255, 120, 60), low), 0.34 * fade * (0.15 + 0.85 * low ** 1.6), 0.45))
        # 2. warm bloom around the disc
        img = ImageChops.add(img, soft_glow((W, H), (sx, gy), H * (0.45 + 0.25 * low), lerp((235, 245, 255), (255, 160, 90), low), 0.36 * fade, 0.85))
        # 3. tight bright core
        img = ImageChops.add(img, soft_glow((W, H), (sx, gy), H * 0.14, lerp((255, 250, 235), (255, 215, 150), low), 0.38 * fade))

    d = ImageDraw.Draw(img, "RGBA")
    # stars
    night = min(1.0, max(0.0, (-s_alt - 4) / 12))
    sky.draw_stars(img, j, s_alt, horizon, lambda ra, dec: alt_az(ra, dec, j, lat, lon))

    # moon with real phase
    moon = None                                         # its place, which the decorations leave free
    if m_alt > -3 and gloom < 0.6:
        # among the stars, but kept on the screen when it stands behind the viewer
        mx, my = sky.project(max(m_alt, 3), m_az, W, horizon) or (W if m_az > 180 else 0, horizon * 0.4)
        mx, my = min(max(mx, W * 0.08), W * 0.92), min(max(my, H * 0.09), horizon - 20)
        r = int(H * 0.034)
        moon = mx - r * 1.4, my - r * 1.4, mx + r * 1.4, my + r * 1.4
        c = r * 3
        layer = Image.new("RGBA", (c * 2, c * 2), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for k, a in ((2.6, 14), (1.9, 26), (1.4, 40)):
            ld.ellipse([c - r * k, c - r * k, c + r * k, c + r * k], fill=(235, 240, 255, a))
        ld.ellipse([c - r, c - r, c + r, c + r], fill=(48, 54, 78, 235 if night > 0.2 else 150))
        k = 1 - 2 * m_frac
        half = Image.new("L", layer.size, 0)
        ImageDraw.Draw(half).pieslice([c - r, c - r, c + r, c + r], -90 if waxing else 90, 90 if waxing else 270, fill=255)
        ell = Image.new("L", layer.size, 0)
        ImageDraw.Draw(ell).ellipse([c - abs(k) * r, c - r, c + abs(k) * r, c + r], fill=255)
        mask = ImageChops.subtract(half, ell) if k > 0 else ImageChops.lighter(half, ell)
        disc = Image.new("L", layer.size, 0)
        ImageDraw.Draw(disc).ellipse([c - r, c - r, c + r, c + r], fill=255)
        mask = ImageChops.multiply(mask, disc)
        layer.paste((250, 247, 228, 255), (0, 0), mask)
        img.paste(layer, (int(mx - c), int(my - c)), layer)
        m_disc = disc.crop(disc.getbbox())              # the disc alone, and its box in the picture
        m_x, m_y = int(mx - c) + c - r, int(my - c) + c - r
        m_box = m_x, m_y, m_x + m_disc.width, m_y + m_disc.height

    # sun disc
    if s_alt > -1.5 and gloom < 0.6:
        r = int(H * 0.036)
        disc = Image.new("RGBA", (r * 8, r * 8), (0, 0, 0, 0))
        dd = ImageDraw.Draw(disc)
        for k, a in ((3.2, 18), (2.2, 34), (1.5, 60)):
            dd.ellipse([r * 4 - r * k, r * 4 - r * k, r * 4 + r * k, r * 4 + r * k], fill=(255, 232, 180, a))
        dd.ellipse([r * 3, r * 3, r * 5, r * 5], fill=lerp((255, 244, 205), (255, 170, 90), max(0.0, min(1.0, 1 - s_alt / 12))) + (255,))
        img.paste(disc, (int(sx - r * 4), int(sy - r * 4)), disc)

    if wx:
        sky.draw_clouds(img, wx, now.timestamp() / 60, s_alt, horizon)
        if wx.thunder: sky.draw_bolt(img, int(now.timestamp() // 60), horizon)

    if moon: open_moon = img.crop(m_box)                # to see later what the city hides of it

    # land: landmark + three dune layers tinted by the sky
    far = lerp(hor, (14, 24, 44), 0.55 + 0.25 * (1 - min(1, max(0, (s_alt + 6) / 30))))
    day = max(0.0, min(1.0, (s_alt + 4) / 14))          # how much sunlight reaches the stone
    sun_left = sx < 0.62 * W
    far_lit = lerp(lerp(far, hor, 0.55), (236, 190, 150), 0.30 * day)   # sunlit face: warmed by the low sun
    far_shade = lerp(far_lit, (16, 22, 44), 0.30 + 0.25 * (1 - day))                            # shaded face
    far_cap = lerp(far_lit, (255, 226, 180), 0.5 * day)
    mid = lerp(far, (8, 14, 28), 0.5)
    near = lerp(far, (6, 10, 20), 0.8)
    d = ImageDraw.Draw(img, "RGBA")
    hijri_day, month, year = hijri(now, rules)
    festive = decorations.season(hijri_day, month) if decorated else None
    open_sky = decorations.upper_part(img) if festive else None     # to see later how far the city reaches up
    scene = Scene(img, W, H, horizon, hor, sx, s_alt, far_shade, far_lit, far_cap, sun_left, gloom, wx.lying if wx else 0.0)
    bare_sky = img.copy() if scene.snow and wx.kind != "snow" else None     # to see later where the land is
    if hasattr(city, "paint"):                          # a full scene: the city paints its own ground too
        scene.start_painting()
        city.paint(scene)
    else:
        if city: city.draw(scene)
        else: city_blocks(d, W, horizon, far, scene.snowed(far, 0.9), scene.snow)
        d.polygon(dune(W, H, horizon + H * 0.01, H * 0.012, 3), fill=scene.snowed(far, 0.9))
        if hasattr(city, "foreground"):                 # water and anything else in front of the ground
            city.foreground(scene)
            d = ImageDraw.Draw(img, "RGBA")
        d.polygon(dune(W, H, horizon + H * 0.07, H * 0.02, 11, 1.2), fill=scene.snowed(mid, 0.75))
        d.polygon(dune(W, H, horizon + H * 0.15, H * 0.03, 19, 2.4), fill=scene.snowed(near, 0.6))

    # grey snow clouds need a shade behind the texts too, a blue sky does not
    land = ImageChops.difference(bare_sky, img).convert("L").point(lambda v: 255 * (v > 0)) if bare_sky else None
    if moon:
        hidden = ImageChops.difference(open_moon, img.crop(m_box))
        for beam in scene.beams:                        # the moon shines through a beam of light
            ImageDraw.Draw(hidden).polygon([(int(x) - m_x, int(y) - m_y) for x, y in beam], fill=(0, 0, 0))
        m_seen = ImageChops.subtract(m_disc, hidden.convert("L").point(lambda v: 255 * (v > 0)))
    towers = decorations.towers(open_sky, decorations.upper_part(img), scene.beams) if festive else []

    if wx and wx.kind: sky.draw_weather(img, wx, int(now.timestamp() // 60), s_alt, horizon)

    em = H * (1.12 if lang.rtl else 1)                  # Arabic letters are smaller at the same font size
    way = {"direction": "rtl", "language": code} if lang.rtl else {}
    if festive:
        busy, greeting = [moon, *towers] if moon else towers, None
        if festive == "eid":
            f_g = font(int(em * 0.042), True, code)
            x0, y0, x1, y1 = f_g.getbbox(lang.eid, anchor="mm", **way)
            width = x1 - x0 + H * 0.02
            greeting = decorations.greeting_place(W, H, width, y1 - y0 + H * 0.01, moon, towers)
            f_g = font(int(em * 0.042 * (greeting[2] - greeting[0]) / width + 1e-6), True, code)     # as large as its box allows
            busy = [*busy, greeting]
        decorations.Decorations(img, s_alt, scene.day, busy).draw(festive)
        if greeting:
            ImageDraw.Draw(img, "RGBA").text(((greeting[0] + greeting[2]) / 2, (greeting[1] + greeting[3]) / 2), lang.eid, font=f_g, anchor="mm",
                                             fill=(255, 222, 150, 255), stroke_width=4, stroke_fill=(20, 12, 30, 120), **way)

    # full dotted sun path (dips below the horizon so Fajr and Isha sit on it)
    ov = ImageDraw.Draw(img, "RGBA")
    for i in range(-24, 205, 2):
        a = math.radians(i)
        px, py = cx - rx * math.cos(a), horizon - ry * math.sin(a)
        below = py > horizon
        ov.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255, 40 if below else (95 if s_alt > -6 else 55)))

    # the five prayers, each placed where the sun is at that time
    nxt = next_prayer(now, lat, lon, rules)
    f_n, f_t, f_s = font(int(em * 0.021), True, code), font(int(em * 0.018), False, code), font(int(em * 0.015), False, code)
    texts = []                                          # written last, so that no shade falls on another text
    def say(x, y, text, f, fill, anchor="mm", halo=3, shade=100):
        texts.append(((x, y), text, dict(font=f, anchor=anchor, **way), dict(fill=fill, stroke_width=halo, stroke_fill=(20, 12, 30, shade))))
    span = max(1, (ss - sr).total_seconds()) if sr and ss else 1
    dip = math.asin((H * 0.96 - horizon) / ry)          # lowest point of the path that leaves room for its label
    for key in PRAYERS:
        t = ev[key]
        if not t or not sr: continue
        a = min(max(math.pi * (t - sr).total_seconds() / span, -dip), math.pi + dip)
        px, py = cx - rx * math.cos(a), horizon - ry * math.sin(a)
        is_next = nxt and nxt[0] == key
        r = 9 if is_next else 6
        ov.ellipse([px - r - 5, py - r - 5, px + r + 5, py + r + 5], fill=(255, 200, 120, 70 if is_next else 0))
        ov.ellipse([px - r, py - r, px + r, py + r], fill=(255, 205, 130, 255) if is_next else (255, 255, 255, 235))
        if key == "dhuhr": tx, ty, anc = px, py - H * 0.075, "mm"
        elif key in ("fajr", "asr"): tx, ty, anc = px - r - 16, py - H * 0.012, "rm"
        else: tx, ty, anc = px + r + 16, py - H * 0.012, "lm"
        say(tx, ty, lang.prayers[key], f_n, (255, 255, 255, 250), anc, shade=110)
        say(tx, ty + H * 0.026, lang.time(t), f_t, (255, 255, 255, 235), anc)

    if month: say(cx, H * 0.06, lang.date(hijri_day, month, year), f_t, (255, 255, 255, 225))
    if wx: say(cx, H * (0.088 if month else 0.06), lang.weather(wx), f_t, (255, 255, 255, 225))

    # sunrise point (Maghrib already marks sunset)
    if sr:
        ov.ellipse([cx - rx - 4, horizon - 4, cx - rx + 4, horizon + 4], fill=(255, 255, 255, 170))
        say(cx - rx, horizon + H * 0.03, f"{lang.prayers['sunrise']} {lang.time(ev['sunrise'])}", f_s, (255, 255, 255, 220), halo=2, shade=110)

    # bottom strip: five prayers in a row, next one highlighted with a countdown
    cw = W * 0.11
    x0 = W / 2 - cw * 2.5
    y0 = H * 0.90
    countdown = []
    for i, key in enumerate(PRAYERS):
        t = ev[key]
        cxx = x0 + cw * ((4 - i if lang.rtl else i) + 0.5)
        hot = nxt and nxt[0] == key
        if hot:
            ov.rounded_rectangle([cxx - cw * 0.46, y0 - H * 0.03, cxx + cw * 0.46, y0 + H * 0.075], radius=18, fill=(255, 190, 110, 45), outline=(255, 205, 130, 170), width=2)
        say(cxx, y0, lang.prayers[key], f_n, (255, 215, 150, 255) if hot else (255, 255, 255, 215), halo=0)
        say(cxx, y0 + H * 0.028, lang.time(t) if t else "--", f_t, (255, 255, 255, 235), halo=0)
        if hot:
            say(cxx, y0 + H * 0.054, lang.left(minutes_to(nxt[1], now)), f_s, (255, 215, 150, 235), halo=0)
            countdown = [texts[-1][:3]]
    if moon: shade_moon(img, m_box[:2], m_seen, [(xy, text, how) for xy, text, how, _ in texts])
    if scene.snow: shade_snow(img, [(xy, text, how) for xy, text, how, _ in texts], land)
    shade_snow(img, countdown, enough=85)               # small orange letters need a darker ground than white ones, with or without snow
    for xy, text, how, look in texts: ov.text(xy, text, **how, **look)
    return img.resize((w, h), Image.LANCZOS)

def minutes_to(t, now):
    return int((t - now).total_seconds() // 60)

# ---------- cities ----------
def load_cities():
    """Every cities/<key>.py, keyed by file name (kuwait_city.py -> kuwait-city)."""
    files = sorted((Path(__file__).resolve().parent / "cities").glob("[a-z]*.py"))
    return {f.stem.replace("_", "-"): importlib.import_module(f"cities.{f.stem}") for f in files}

def plain(name):
    """A city name without what people leave out: capitals, dashes, Arabic vowel signs and hamzas."""
    letters = unicodedata.normalize("NFD", name.lower().replace("_", " ").replace("-", " "))
    return "-".join("".join(c for c in letters if not unicodedata.combining(c)).split())

def match_city(name):
    """(key, module), or None if no city has that name."""
    for k, c in load_cities().items():
        if plain(name) in map(plain, (k, getattr(c, "NAME_AR", k), *getattr(c, "ALIASES", ()))): return k, c
    return None

def did_you_mean(name):
    near = difflib.get_close_matches(name.lower().replace(" ", "-"), load_cities(), 1)
    return f" Did you mean {near[0]}?" if near else ""

def find_city(name):
    found = match_city(name)
    if not found: sys.exit(f"unknown city '{name}'.{did_you_mean(name)}\nrun {APP} to pick from the list, or use --lat and --lon for any other place")
    return found

def check_coords(lat, lon):
    if lat is None or lon is None: sys.exit("--lat and --lon must be given together")
    if not (-90 <= lat <= 90 and -180 <= lon <= 180): sys.exit("latitude must be -90..90 and longitude -180..180")
    return lat, lon

def location(cfg, args):
    """(lat, lon, city module or None, time zone or None for the system one)."""
    if args.lat is not None or args.lon is not None: return (*check_coords(args.lat, args.lon), None, None)
    if not args.city and "lat" in cfg: return (*check_coords(cfg["lat"], cfg.get("lon")), None, None)
    name = args.city or cfg.get("city")
    if not name: sys.exit(f"no city chosen yet. run: {APP} use <city>")
    _, c = find_city(name)
    return c.LAT, c.LON, c, ZoneInfo(c.TZ)

# ---------- CLI ----------
def load_cfg():
    cfg = {"interval": 60, "size": "1920x1080", "weather": True, "notify": None, "decorations": True}
    if CFG.exists(): cfg.update(json.loads(CFG.read_text()))
    return cfg

def cfg_stamp():
    return CFG.stat().st_mtime_ns if CFG.exists() else 0

def wait_for_redraw(seconds, stamp, each_second):
    """Sleep until the next redraw is due, or until the settings change."""
    end = time.monotonic() + seconds
    while time.monotonic() < end and cfg_stamp() == stamp:
        each_second()
        time.sleep(1)

def save_cfg(change):
    """Write the settings back. A running wallpaper notices by itself."""
    cfg = json.loads(CFG.read_text()) if CFG.exists() else {}
    change(cfg)
    CFG.parent.mkdir(parents=True, exist_ok=True)
    tmp = CFG.with_suffix(".tmp")
    tmp.write_text(json.dumps(cfg, indent=2) + "\n")
    tmp.replace(CFG)                                    # atomic: a running wallpaper may read it any time
    return cfg

def save_choice(**choice):
    """Remember city=KEY, or lat= and lon=, and the language, which the service cannot see."""
    def change(cfg):
        for k in ("city", "lat", "lon"): cfg.pop(k, None)
        cfg.setdefault("language", system_language())
        cfg.update(choice)
    cfg = save_cfg(change)
    print("saved:", load_cities()[cfg["city"]].NAME if "city" in cfg else (cfg["lat"], cfg["lon"]))

def language_of(cfg):
    """The language of the wallpaper: the chosen one if this computer can write it."""
    code = cfg.get("language") or system_language()
    return LANGUAGES[code if code in LANGUAGES and can_draw(code) else "en"]

def save_language(code):
    if code not in LANGUAGES: sys.exit(f"unknown language '{code}'. choose from: {', '.join(LANGUAGES)}")
    if not can_draw(code): sys.exit(f"this Pillow cannot join {LANGUAGES[code].name} letters: it was built without Raqm. Install your distribution's Pillow package")
    save_cfg(lambda cfg: cfg.update(language=code))

def ask_language():
    codes = list(LANGUAGES)
    print("Which language should the wallpaper be in?")
    for i, c in enumerate(codes, 1): print(f"{i:3d}) {LANGUAGES[c].name}")
    while True:
        answer = input("1-%d: " % len(codes)).strip().lower()
        if answer.isdecimal() and 1 <= int(answer) <= len(codes): return codes[int(answer) - 1]
        if answer in codes: return answer

def choose_language(words):
    if len(words) > 1: sys.exit("say one language, e.g. `language ar`")
    if not words and not sys.stdin.isatty(): sys.exit(f"say which language: {', '.join(LANGUAGES)}")
    try: save_language(words[0].lower() if words else ask_language())
    except (EOFError, KeyboardInterrupt): sys.exit("\ncancelled, nothing changed")
    print("wallpaper language:", language_of(load_cfg()).name)

def choose_prayer(words):
    """`prayer egypt hanafi fajr=2 hijri=-1`: any of a method, an Asr, and corrections. Alone: show them."""
    changes, adjust = {}, {}
    for w in (w.lower() for w in words):
        key, eq, n = w.partition("=")
        if w == "auto" or w in METHODS: changes["method"] = None if w == "auto" else w
        elif w in ("standard", "hanafi"): changes["asr"] = w
        elif eq and key in (*PRAYERS, "sunrise", "hijri"):
            try: adjust[key] = int(n)
            except ValueError: sys.exit(f"'{w}': write whole minutes (days for hijri), such as fajr=2 or isha=-1")
            if abs(adjust[key]) > (2 if key == "hijri" else 60): sys.exit(f"'{w}' is too large a correction")
        else: sys.exit(f"unknown choice '{w}'. choose auto, standard, hanafi, a correction such as fajr=2 or hijri=-1, or a method:\n  " + ", ".join(METHODS))
    def change(cfg):
        cfg.update(changes)
        if cfg.get("method", "") is None: del cfg["method"]
        cfg["adjust"] = {k: n for k, n in {**cfg.get("adjust", {}), **adjust}.items() if n}
        if not cfg["adjust"]: del cfg["adjust"]
    cfg = save_cfg(change) if words else load_cfg()
    city = match_city(cfg["city"]) if cfg.get("city") else None
    rules = rules_for(city and city[1], cfg)
    print(f"method: {rules.method}, {METHODS[rules.method].name}" + ("" if cfg.get("method") else " (chosen by city)" if city else " (default)"))
    print("asr:    " + ("hanafi" if rules.hanafi else "standard"))
    if rules.adjust: print("adjust: " + ", ".join(f"{k} {n:+d}" for k, n in rules.adjust.items()))

def weather_now(cfg, args, lat, lon, now):
    """The weather to draw, or None for a clear sky without a caption."""
    if args.weather: return weather.EXAMPLES[args.weather]
    return weather.current(OUT, lat, lon, now, pretend=bool(args.at)) if cfg["weather"] else None

def switch_weather(state):
    if state: save_cfg(lambda cfg: cfg.update(weather=state == "on"))
    print("weather is " + ("on. Data: MET Norway (CC BY 4.0)" if load_cfg()["weather"] else "off. Nothing is sent or fetched"))

def switch_decorations(state):
    if state: save_cfg(lambda cfg: cfg.update(decorations=state == "on"))
    print("decorations are " + ("on, in Ramadan and on both Eids" if load_cfg()["decorations"] else "off"))

def notify_lead(cfg):
    """Minutes ahead of each prayer, or None for off. Edited by hand it may also be true or false."""
    return {True: 0, False: None}[cfg["notify"]] if isinstance(cfg["notify"], bool) else cfg["notify"]

def choose_notify(words):
    """`notify on`, `notify 10` (minutes ahead) or `notify off`. Alone: show the present choice."""
    if len(words) > 1: sys.exit("say one choice, e.g. `notify on` or `notify 10`")
    if words:
        w = words[0].lower()
        if w not in ("on", "off") and not (w.isdecimal() and int(w) <= notify.MAX_LEAD):
            sys.exit(f"unknown choice '{w}'. say on, off, or how many minutes ahead (up to {notify.MAX_LEAD})")
        save_cfg(lambda cfg: cfg.update(notify=None if w == "off" else 0 if w == "on" else int(w)))
    lead = notify_lead(load_cfg())
    print("notifications are " + ("off" if lead is None else f"on, {lead} min before each prayer" if lead else "on, at each prayer time"))
    if lead is not None and notify.missing(): print(notify.missing())

def announce(cfg, lat, lon, city, tz, lang, rules):
    """Show a notification if one is due now and has not been shown yet."""
    lead = notify_lead(cfg)
    if lead is None: return
    found = notify.due(datetime.now(timezone.utc).astimezone(tz), lead, lat, lon, rules)
    if found and notify.first_time(OUT / "announced.json", *found, [lat, lon]):
        place = city and (getattr(city, "NAME_AR", city.NAME) if lang.code == "ar" else city.NAME)
        notify.show(*notify.message(lang, *found, lead, place))

def ask_coords():
    print("Your sky will be exact, above a generic skyline. To add your city's landmark, see CONTRIBUTING.md.\n"
          "Find the coordinates by right-clicking your city in any online map.")
    try: lat, lon = float(input("Latitude  (e.g. 30.7865): ")), float(input("Longitude (e.g. 31.0004): "))
    except ValueError: lat = lon = math.inf
    if abs(lat) <= 90 and abs(lon) <= 180: return {"lat": lat, "lon": lon}
    print("Those are not valid coordinates. Use plain numbers such as 30.7865.")

def ask_city():
    """The menu: returns what to hand to save_choice()."""
    cities, current = list(load_cities().items()), load_cfg().get("city")
    print("Which city's sky do you want?")
    entries = [f"{i:3d}) {c.NAME + (' *' if k == current else ''):17s}" for i, (k, c) in enumerate(cities, 1)]
    rows = -(-len(entries) // 3)                        # alphabetical down each column
    for r in range(rows): print("".join(entries[r::rows]).rstrip())
    print("  0) My city is not listed" + ("        (* = now)" if current else ""))
    while True:
        answer = input("Number or name: ").strip()
        if answer.isdecimal():
            n = int(answer)
            if 1 <= n <= len(cities): return {"city": cities[n - 1][0]}
            if n > 0: print(f"There is no number {n}."); continue
            coords = ask_coords()
            if coords: return coords
        elif answer:
            found = match_city(answer)
            if found: return {"city": found[0]}
            print(f"I don't know '{answer}'.{did_you_mean(answer)} Pick a number, or 0 to enter coordinates.")

def choose(args):
    name = " ".join(args.words) or args.city
    if args.lat is not None or args.lon is not None:
        lat, lon = check_coords(args.lat, args.lon)
        place = {"lat": lat, "lon": lon}
    else: place = {"city": find_city(name)[0]} if name else None
    if args.language: save_language(args.language)
    if place: save_choice(**place)
    else:
        if not sys.stdin.isatty(): sys.exit(f"no terminal to ask in. say which city: {APP} use <city>")
        try:
            if "language" not in load_cfg(): save_language(ask_language())
            save_choice(**ask_city())
        except (EOFError, KeyboardInterrupt): sys.exit("\ncancelled, no city changed")

def set_wallpaper(path):
    uri = path.resolve().as_uri()
    for key in ("picture-uri", "picture-uri-dark"):
        subprocess.run(["gsettings", "set", "org.gnome.desktop.background", key, uri], check=False)
    subprocess.run(["gsettings", "set", "org.gnome.desktop.background", "picture-options", "zoom"], check=False)

def describe(now, lat, lon, wx, rules):
    lang = LANGUAGES["en"]                              # the chosen language is only for the wallpaper
    ev, nxt = solar_events(now, lat, lon, rules), next_prayer(now, lat, lon, rules)
    day, month, year = hijri(now, rules)
    if month: print(lang.date(day, month, year))
    if wx: print(lang.weather(wx) + " (MET Norway)")
    for k in ("fajr", "sunrise", *PRAYERS[1:]):
        mark = f"  <- {lang.left(minutes_to(nxt[1], now))}" if nxt and nxt[0] == k else ""
        print(f"  {lang.prayers[k]:8s} {lang.time(ev[k]) if ev[k] else '--'}{mark}")

def main():
    p = argparse.ArgumentParser(prog=APP, description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["run", "once", "use", "times", "cities", "preview", "weather", "language", "prayer", "notify", "decorations"], nargs="?", default="use",
                   help="without a command: pick your city from a list")
    p.add_argument("words", nargs="*", help="`use` CITY, `weather` on|off, `language` en|ar, `prayer` METHOD hanafi fajr=2, `notify` on|off|MINUTES, `decorations` on|off; "
                   "leave them out to be asked, or to see the present choice")
    p.add_argument("--city", help="override the saved city"); p.add_argument("--lat", type=float); p.add_argument("--lon", type=float)
    p.add_argument("--at", help="pretend it is this local time in the city, e.g. 2026-12-14T18:05")
    p.add_argument("--out", help="output image for `preview`")
    p.add_argument("--weather", choices=weather.EXAMPLES, help="pretend this weather, for `preview`")
    p.add_argument("--language", choices=LANGUAGES, help="language of the wallpaper, for `use` (saved) and `preview`")
    p.add_argument("--size", help="e.g. 2560x1440 (default 1920x1080)")
    a = p.parse_intermixed_args()
    if a.command == "language": choose_language(a.words); return
    if a.command == "prayer":
        if a.city or a.lat is not None or a.lon is not None: p.error("`prayer` is for the saved city; for another one use: times --city NAME")
        choose_prayer(a.words); return
    if a.command == "notify":
        if a.city or a.lat is not None or a.lon is not None: p.error("`notify` is for the saved city; choose that with: use CITY")
        choose_notify(a.words); return
    if a.command == "weather":
        if a.words not in ([], ["on"], ["off"]): p.error("say `weather on` or `weather off`")
        switch_weather("".join(a.words)); return
    if a.command == "decorations":
        if a.words not in ([], ["on"], ["off"]): p.error("say `decorations on` or `decorations off`")
        switch_decorations("".join(a.words)); return
    if a.words and a.command != "use": p.error("a city name goes with `use`; otherwise write --city NAME")
    if a.command == "cities":
        for k, c in load_cities().items(): print(f"{k:14s} {c.NAME}")
        return
    if a.command == "use": choose(a); return
    if a.command == "times" and a.language: p.error("--language is for the wallpaper; `times` is always in English")
    OUT.mkdir(parents=True, exist_ok=True)
    while True:
        stamp = cfg_stamp()
        cfg = load_cfg()                                # re-read, so `use` applies to a running wallpaper
        lat, lon, city, tz = location(cfg, a)
        w, h = map(int, (a.size or cfg["size"]).lower().split("x"))
        now = datetime.fromisoformat(a.at) if a.at else datetime.now(timezone.utc)
        now = now.replace(tzinfo=tz) if a.at and tz else now.astimezone(tz)
        lang, rules = language_of({**cfg, "language": a.language or cfg.get("language")}), rules_for(city, cfg)
        wx = weather_now(cfg, a, lat, lon, now)
        if a.command == "times": describe(now, lat, lon, wx, rules); return
        if a.command == "preview":
            out = Path(a.out or OUT / "preview.png"); render(now, lat, lon, w, h, city, wx, lang.code, rules, cfg["decorations"]).save(out); print(out); return
        f = OUT / f"sky-{time.time_ns()}.png"             # new name so GNOME reloads it
        render(now, lat, lon, w, h, city, wx, lang.code, rules, cfg["decorations"]).save(f)
        set_wallpaper(f)
        for old in OUT.glob("sky-*.png"):
            if old != f: old.unlink(missing_ok=True)
        if a.command == "once": return
        wait_for_redraw(max(5, cfg["interval"]), stamp, functools.partial(announce, cfg, lat, lon, city, tz, lang, rules))

if __name__ == "__main__":
    main()
