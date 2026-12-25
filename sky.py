"""What is in the sky: the real stars and planets, clouds, rain, snow and fog."""
import functools, math, random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

from scene import lerp

RAD = math.pi / 180

# ---------- where things are ----------
def project(alt, az, W, horizon):
    """Pixel of a point in the sky, facing south with east on the left.

    Stereographic: the horizon stays straight and constellations keep their shape. The left and
    right edges are a little beyond due east and west. None: behind the viewer."""
    k = horizon * 1.06
    a, z = alt * RAD, (az - 180) * RAD
    near = 1 + math.cos(a) * math.cos(z)
    if near < 0.15: return None
    return W / 2 + k * math.cos(a) * math.sin(z) / near, horizon - k * math.sin(a) / near

@functools.lru_cache(maxsize=1)
def stars():
    """(right ascension in hours, declination, magnitude, colour), brightest first."""
    rows = []
    for line in Path(__file__).with_name("stars.csv").read_text().splitlines():
        if line.startswith("#"): continue
        ra, dec, mag, bv = map(float, line.split(","))
        rows.append((ra / 15, dec, mag, star_color(bv)))
    return rows

def star_color(bv):
    """Blue-white Rigel to orange Betelgeuse, a little stronger than the eye sees it."""
    if bv < 0.4: return lerp((176, 204, 255), (255, 255, 255), max(0.0, (bv + 0.2) / 0.6))
    return lerp((255, 252, 244), (255, 186, 126), min(1.0, (bv - 0.4) / 1.3))

# Keplerian elements at J2000 and their change per century (E. M. Standish, JPL):
# semi-major axis, eccentricity, inclination, mean longitude, perihelion, ascending node
PLANETS = {
    "earth": ((1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0.0),
              (0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0.0)),
    "venus": ((0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255),
              (0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418)),
    "mars": ((1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891),
             (0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343)),
    "jupiter": ((5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909),
                (-0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106)),
    "saturn": ((9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448),
               (-0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794)),
}
LOOK = {"venus": (-4.4, (255, 252, 236)), "mars": (-1.52, (255, 170, 120)),
        "jupiter": (-9.4, (255, 244, 220)), "saturn": (-8.9, (255, 232, 186))}      # magnitude at 1 au, colour

def heliocentric(name, j):
    """Ecliptic x, y, z in astronomical units."""
    T = (j - 2451545.0) / 36525
    a, e, i, L, peri, node = (v + r * T for v, r in zip(*PLANETS[name]))
    M = (L - peri + 180) % 360 - 180
    E = M * RAD
    for _ in range(6): E -= (E - e * math.sin(E) - M * RAD) / (1 - e * math.cos(E))
    x, y = a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)
    w, o, i = (peri - node) * RAD, node * RAD, i * RAD
    u, v = x * math.cos(w) - y * math.sin(w), x * math.sin(w) + y * math.cos(w)
    return (u * math.cos(o) - v * math.sin(o) * math.cos(i),
            u * math.sin(o) + v * math.cos(o) * math.cos(i), v * math.sin(i))

def planets(j):
    """(right ascension in hours, declination, magnitude, colour) of the bright planets."""
    ex, ey, ez = heliocentric("earth", j)
    tilt, found = 23.439 * RAD, []
    for name, (mag, color) in LOOK.items():
        px, py, pz = heliocentric(name, j)
        x, y, z = px - ex, py - ey, pz - ez
        far = math.sqrt(x * x + y * y + z * z)
        y, z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
        if name != "venus": mag += 5 * math.log10(far * math.sqrt(px * px + py * py + pz * pz))
        found.append((math.atan2(y, x) / RAD / 15 % 24, math.asin(z / far) / RAD, mag, color))
    return found

def draw_stars(img, j, sun_alt, horizon, place):
    """Tonight's stars and planets. `place` turns (right ascension, declination) into (altitude, azimuth)."""
    limit = min(5.5, -1.2 - (sun_alt + 2) * 0.56)       # the brightest appear first after sunset
    if limit < -4.4: return
    W, H = img.size
    d, unit = ImageDraw.Draw(img, "RGBA"), H / 2160
    for ra, dec, mag, color in planets(j) + stars():
        if mag > limit: continue
        alt, az = place(ra, dec)
        if alt < 0.5: continue
        at = project(alt, az, W, horizon)
        if not at or not (0 <= at[0] < W and 0 <= at[1]): continue
        (x, y), show = at, min(1.0, (limit - mag) / 1.6) * min(1.0, alt / 9)        # dimmer in the haze low down
        r = unit * (0.9 + 0.62 * max(0.0, 5.5 - mag) ** 0.9)
        if mag < 1.8:
            for k, a in ((4.2, 12), (2.7, 26), (1.7, 52)):
                d.ellipse([x - r * k, y - r * k, x + r * k, y + r * k], fill=color + (int(a * show),))
        a = 255 if mag < 2.5 else 255 - 48 * (mag - 2.5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=color + (int(a * show),))

# ---------- weather ----------
@functools.lru_cache(maxsize=1)
def cloud_field(n=1024):
    """Seamless cloud thickness, spread evenly over 0..255, so a threshold gives an exact cloud cover."""
    rnd, field, total = random.Random(8), None, 0.0
    for cells, weight in ((5, 1.0), (11, 0.62), (23, 0.40), (47, 0.25), (97, 0.15), (199, 0.09)):
        tile = Image.frombytes("L", (cells, cells), bytes(rnd.randrange(256) for _ in range(cells * cells)))
        around = Image.new("L", (cells + 6, cells + 6))   # its own neighbour on every side
        for x in (3 - cells, 3, 3 + cells):
            for y in (3 - cells, 3, 3 + cells): around.paste(tile, (x, y))
        layer = around.resize((n, n), Image.BICUBIC, box=(3, 3, 3 + cells, 3 + cells))
        total += weight
        field = Image.blend(field, layer, weight / total) if field else layer
    return ImageOps.equalize(field)

# sun altitude, sunlit edge of a cloud, its thick middle
CLOUD = [(-14, (40, 48, 78), (24, 30, 54)), (-7, (92, 84, 120), (58, 58, 92)), (-2, (222, 138, 124), (116, 88, 122)),
         (2, (255, 190, 146), (168, 128, 146)), (8, (255, 232, 206), (190, 184, 196)), (20, (252, 252, 252), (198, 208, 222))]

def cloud_colors(sun_alt, gloom):
    a = max(CLOUD[0][0], min(CLOUD[-1][0], sun_alt))
    for (a0, l0, c0), (a1, l1, c1) in zip(CLOUD, CLOUD[1:]):
        if a <= a1: break
    t = (a - a0) / (a1 - a0)
    edge, core = lerp(l0, l1, t), lerp(c0, c1, t)
    dark = max(0.0, min(1.0, -a / 10))                  # a grey day, but a blue night
    grey = lambda c, k: [sum(c) / 3 * (v + (n - v) * dark) * (k + 0.3 * dark) for v, n in ((0.96, 0.74), (0.98, 0.90), (1.06, 1.36))]
    return lerp(edge, grey(edge, 0.62), gloom), lerp(core, grey(core, 0.60), gloom)

def gloom_of(w):
    """0 for a sky with sun in it .. 1 for a dark rain cloud from edge to edge."""
    if not w: return 0.0
    wet = 0.25 + 0.35 * w.amount if w.kind in ("rain", "sleet", "snow") else 0.0
    return min(1.0, max(0.0, (w.cover - 0.7) / 0.3) * 0.6 + wet + (0.2 if w.thunder else 0))

def draw_clouds(img, w, minutes, sun_alt, horizon):
    """Clouds over the painted sky, drifting slowly sideways, flatter and closer together far away."""
    if w.cover < 0.04: return
    q = 3                                               # soft shapes: a third of the resolution will do
    W, h = img.size[0] // q, horizon // q
    field = cloud_field()
    n = field.size[0]
    field = ImageChops.offset(field, int(minutes * 1.6) % n, 0)
    wide = Image.new("L", (n * 5, n * 2))               # the pattern repeats beyond its edges
    for x in range(0, 5 * n, n):
        for y in (0, n): wide.paste(field, (x, y))
    # a flat layer of cloud seen from below: at height e (0..1) above the horizon it is 1 / (e + lift) away,
    # so src = (mid + (x - W/2) * flat / (e + lift), tall / (e + lift)) with e = 1 - y / h
    lift, tall, mid = 0.16, n * 0.30, n * 2.5
    flat, s = tall * 2.4 / W, 1 + lift
    view = wide.transform((W, h), Image.PERSPECTIVE,
                          (flat / s, -mid / h / s, mid - W / 2 * flat / s, 0, 0, tall / s, 0, -1 / h / s), Image.BICUBIC)
    clear = 255 * (1 - w.cover) - (40 if w.cover > 0.9 else 0)
    soft, deep = 34 + 40 * w.cover, 70 + 60 * w.cover
    ramp = lambda v, start, width: max(0.0, min(1.0, (v - start) / width))
    alpha = view.point(lambda v: int(ramp(v, clear, soft) * 246)).filter(ImageFilter.GaussianBlur(0.8))
    thick = view.point(lambda v: int(ramp(v, clear + soft * 0.55, deep) * 255)).filter(ImageFilter.GaussianBlur(1.4))
    edge, core = cloud_colors(sun_alt, gloom_of(w))
    size = (img.size[0], horizon)
    body = Image.composite(Image.new("RGB", (W, h), core), Image.new("RGB", (W, h), edge), thick)
    img.paste(body.resize(size, Image.BICUBIC), (0, 0), alpha.resize(size, Image.BICUBIC))

def draw_bolt(img, seed, horizon):
    """Lightning, from the clouds to the horizon."""
    W, rnd, d, unit = img.size[0], random.Random(seed), ImageDraw.Draw(img, "RGBA"), img.size[1] / 2160
    x, y = W * rnd.choice((0.2, 0.3, 0.62, 0.72)), horizon * 0.22
    path = [(x, y)]
    while y < horizon:
        x, y = x + rnd.uniform(-0.016, 0.016) * W, y + rnd.uniform(0.03, 0.07) * horizon
        path.append((x, y))
        if rnd.random() < 0.3:                          # a side branch
            s = rnd.choice((-1, 1)) * W
            d.line([(x, y), (x + 0.012 * s, y + 0.04 * horizon), (x + 0.018 * s, y + 0.09 * horizon)],
                   fill=(226, 226, 255, 150), width=max(1, round(2 * unit)))
    for width, a in ((22, 20), (12, 44), (4, 255)):
        d.line(path, fill=(232, 232, 255, a), width=max(1, round(width * unit)), joint="curve")

def draw_weather(img, w, seed, sun_alt, horizon):
    """Rain, snow or fog in front of everything."""
    W, H = img.size
    rnd, day = random.Random(seed), max(0.0, min(1.0, (sun_alt + 6) / 14))
    if w.kind == "fog":                                 # thickest along the horizon
        tone = lerp((58, 64, 88), (214, 220, 226), day)
        ramp = Image.linear_gradient("L")
        above = ramp.resize((W, horizon)).point(lambda v: int(40 + v * 0.62))
        below = ramp.transpose(Image.FLIP_TOP_BOTTOM).resize((W, H - horizon)).point(lambda v: int(v * 0.78))
        img.paste(Image.new("RGB", (W, horizon), tone), (0, 0), above)
        img.paste(Image.new("RGB", (W, H - horizon), tone), (0, horizon), below)
        return
    d, unit, wet = ImageDraw.Draw(img, "RGBA"), H / 2160, 0.3 + 0.7 * w.amount
    if w.kind in ("rain", "sleet"):
        tone = lerp((150, 164, 200), (236, 242, 250), day)
        for _ in range(int(1500 * wet * (0.5 if w.kind == "sleet" else 1))):
            near = rnd.random() ** 2                    # a few long drops close by, many small ones far off
            x, y, long = rnd.uniform(0, W * 1.05), rnd.uniform(-60, H), (26 + 60 * near) * unit
            d.line([(x, y), (x - long * 0.2, y + long)], fill=tone + (int(46 + 74 * near),), width=max(1, round((1.4 + 1.8 * near) * unit)))
    if w.kind in ("snow", "sleet"):
        tone = lerp((196, 204, 230), (255, 255, 255), day)
        for _ in range(int(1500 * wet * (0.4 if w.kind == "sleet" else 1))):
            near = rnd.random() ** 3
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), (2.2 + 6.5 * near) * unit
            d.ellipse([x - r, y - r, x + r, y + r], fill=tone + (int(225 - 90 * near),))
