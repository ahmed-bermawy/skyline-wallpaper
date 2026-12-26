"""Drawing kit handed to every city file.

Coordinates are layout units, not pixels: x runs 0..1000 across the screen and y is
the height above the horizon (negative is in front of it, down to s.bottom at the
lower edge: -135 on a 16:9 screen, deeper on taller ones). The Great Pyramid is 75 units
tall in cities/cairo.py and 150, close up, in cities/giza.py.
"""
import math, random

from PIL import Image, ImageDraw, ImageFilter


SNOW = (246, 249, 254)                                  # in full daylight

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Scene:
    def __init__(self, img, W, H, horizon, hor, sun_x, sun_alt, shade, lit, cap, sun_left, gloom=0.0, snow=0.0):
        self.img, self.W, self.H, self.horizon = img, W, H, horizon
        self.hor, self.sun_x, self.sun_alt = hor, sun_x, sun_alt
        self.shade, self.lit, self.cap, self.sun_left = shade, lit, cap, sun_left
        self.u = W / 1000.0                                    # pixels per layout unit
        self.base = horizon + 2
        self.bottom = -(H - self.base) / self.u - 1            # just past the lower edge
        self.sky = img.getpixel((W // 3, max(0, int(horizon - 0.05 * H))))    # seen through openings
        self.day = max(0.0, min(1.0, (sun_alt + 4) / 14))      # 0 at night .. 1 in full sun
        self.night = max(0.0, min(1.0, (2 - sun_alt) / 8))     # how strongly lamps glow
        self.gloom = gloom                                     # 0 clear .. 1 under dark clouds
        self.snow = snow                                       # snow lying on everything: 0 none .. 1 deep
        self.painted, self.haze, self.flood = False, 0.0, 0.0
        self.beams = []                                        # pixel outlines of the beams of light
        self.d = ImageDraw.Draw(img, "RGBA")

    # ----- colour -----
    def tint(self, color, k=1.0):
        """`color` as it looks in the current light: vivid by day, sunk into the dusk by night."""
        if self.painted: return self.mat(color)
        return lerp(self.lit, color, (0.22 + 0.5 * self.day) * k)

    def faces(self, color=None):
        """(left, right) colours of a solid: the side facing the sun is the bright one."""
        if self.painted:
            color = color or (214, 192, 160)
            lit, shade = self.mat(color), self.mat(lerp(color, (58, 56, 92), 0.36))
            return (lit, shade) if self.sun_left else (shade, lit)
        lit = self.tint(color) if color else self.lit
        shade = lerp(lit, self.shade, 0.6) if color else self.shade
        return (lit, shade) if self.sun_left else (shade, lit)

    # ----- basic shapes -----
    def pt(self, x, y):
        return x * self.u, self.base - y * self.u

    def poly(self, pts, fill=None):
        self.d.polygon([self.pt(x, y) for x, y in pts], fill=fill or self.shade)

    def beam(self, pts, fill):
        """A faint beam of light across the sky. Unlike a tower, it may shine behind the decorations of Ramadan and Eid."""
        self.beams.append([self.pt(x, y) for x, y in pts])
        self.poly(pts, fill)

    def rect(self, x, y, w, h, fill=None):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)

    def line(self, pts, width=0.5, fill=None):
        self.d.line([self.pt(x, y) for x, y in pts], fill=fill or self.shade, width=max(1, int(width * self.u)))

    def ball(self, cx, cy, r, color=None):
        """Sphere with a lit and a shaded side."""
        left, right = self.faces(color)
        for fill, a0 in ((left, 90), (right, 270)):
            self.poly([(cx + r * math.cos(math.radians(a0 + a)), cy + r * math.sin(math.radians(a0 + a)))
                       for a in range(0, 181, 6)], fill)

    def glow(self, cx, cy, r, color=(255, 214, 140), strength=1.0):
        """Lamp that only shows after sunset."""
        if self.night <= 0: return
        x, y = self.pt(cx, cy)
        for k, a in ((2.4, 26), (1.6, 50), (1.0, 220)):
            rr = r * k * self.u
            self.d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=color + (int(a * self.night * strength),))

    # ----- snow -----
    # The shapes below put snow on themselves. Without snow, none of this draws or changes anything.
    def white(self):
        """Snow in the present light: brighter than the rest under clouds, and never floodlit, so that it stays blue at night."""
        kept = self.flood, self.gloom
        self.flood, self.gloom = 0.0, self.gloom * 0.45
        try: seen = self.mat(SNOW)
        finally: self.flood, self.gloom = kept
        grey = sum(seen) / 3                                   # snow is white in the winter sun and under clouds; only a sunset colours it
        neutral = max(min(1.0, self.gloom * 1.4), min(1.0, 1.1 * self.day))
        return lerp(seen, (grey * 0.98, grey, min(255, grey * 1.04)), neutral * (1 - self.night))

    def snowed(self, color, share=1.0):
        """A colour that is already lit, under the lying snow; `share` is how white deep snow can make it."""
        return lerp(color, self.white(), (0.3 + 0.7 * self.snow) * share) if self.snow else color

    def land(self, color, share=0.94):
        """Like mat(), for ground that turns white in snow. Never for water."""
        return self.snowed(self.mat(color), share)

    def snowcap(self, x, w, y, y1=None):
        """Snow on a flat roof from x to x + w at height y, or on a slanted one that ends at height y1."""
        if not self.snow or w <= 0: return
        y1 = y if y1 is None else y1
        t, e = min(0.5 + 1.7 * self.snow, w * 0.3), min(0.7, w * 0.12)
        self.poly([(x - 0.2, y), (x + e * 0.4, y + t * 0.75), (x + e * 1.6, y + t), (x + w - e * 1.6, y1 + t), (x + w - e * 0.4, y1 + t * 0.75), (x + w + 0.2, y1)], self.white())

    def roof(self, pts, color):
        """Sloping roof with this outline. The snow slides off its lower edge, so some of its colour always shows."""
        self.poly(pts, self.mat(color))
        if not self.snow: return
        low, high = min(y for _, y in pts), max(y for _, y in pts)
        cut = low + (high - low) * (0.2 + 0.45 * (1 - self.snow))
        out = []
        for (xa, ya), (xb, yb) in zip(pts, pts[1:] + pts[:1]):     # keep what is above the cut
            if ya >= cut: out.append((xa, ya))
            if (ya - cut) * (yb - cut) < 0: out.append((xa + (xb - xa) * (cut - ya) / (yb - ya), cut))
        if len(out) > 2: self.poly(out, self.white())

    def drift(self, cx, y, prof, steep=0.3):
        """Snow on anything symmetrical, given as for solid(): along both edges where the outline leans in, more on the left."""
        if not self.snow: return
        for (w0, h0), (w1, h1) in zip(prof, prof[1:]):
            if w0 - w1 <= steep * abs(h1 - h0): continue
            for side, k in ((-1, 0.22 + 0.4 * self.snow), (1, 0.1 + 0.25 * self.snow)):
                self.poly([(cx + side * w0, y + h0), (cx + side * w1, y + h1), (cx + side * w1 * (1 - k), y + h1), (cx + side * w0 * (1 - k), y + h0)], self.white())
        if prof[-1][0] > 0: self.snowcap(cx - prof[-1][0], 2 * prof[-1][0], y + prof[-1][1])

    # ----- architecture -----
    def block(self, x, w, h, y=0, color=None, windows=False, split=0.6):
        """Box with a lit and a shaded face. windows=True adds lights after sunset."""
        left, right = self.faces(color)
        f = split if self.sun_left else 1 - split
        self.rect(x, y, w * f, h, left)
        self.rect(x + w * f, y, w * (1 - f), h, right)
        self.snowcap(x, w, y + h)
        if windows: self.windows(x, y, w, h)

    def windows(self, x, y, w, h, step=2.6, chance=0.45):
        if self.night <= 0: return
        rnd = random.Random(int(x * 97 + w * 13 + h * 7))
        for j in range(1, int(h / step)):
            for i in range(int(w / step)):
                if rnd.random() < chance:
                    a = int(rnd.uniform(90, 210) * self.night)
                    self.rect(x + (i + 0.3) * step, y + j * step, step * 0.42, step * 0.42, (255, 214, 140, a))

    def dome(self, cx, y, r, h=None, color=None, pointed=False, finial=True):
        """Dome sitting at height y. h defaults to r; pointed=True gives an ogee tip."""
        h = h or r
        left, right = self.faces(color)
        prof = []                                              # (half width, height) from rim to tip
        for i in range(19):
            a = math.pi / 2 * i / 18
            yy = h * math.sin(a)
            prof.append((r * math.cos(a), yy + (h * 0.18 * (i / 18) ** 6 if pointed else 0)))
        self.poly([(cx - hw, y + yy) for hw, yy in prof] + [(cx, y)], left)
        self.poly([(cx + hw, y + yy) for hw, yy in prof] + [(cx, y)], right)
        if self.snow:                                          # it slides off the steep sides
            on = [(hw, yy) for hw, yy in prof if hw <= r * (0.6 + 0.3 * self.snow)]
            hw, yy = on[0]
            edge = [(cx + hw * t, y + yy + (0.05 * h if i % 2 else -0.03 * h) * (abs(t) < 1)) for i, t in enumerate((1, 0.7, 0.4, 0.1, -0.2, -0.55, -0.8, -1))]
            self.poly([(cx - a, y + b) for a, b in on] + [(cx + a, y + b) for a, b in on[::-1]] + edge[1:-1], self.white())
        if finial:
            top = y + prof[-1][1]
            self.line([(cx, top), (cx, top + max(1.6, r * 0.3))], 0.35, self.cap)

    def ribs(self, x, y, r, h, color, at=(-0.72, -0.36, 0, 0.36, 0.72), width=0.3):
        """Lines running up a round dome; at places them across it, from -1 to 1."""
        for a in at:
            self.line([(x + a * r * (1 - (t / 9) ** 2) ** 0.5, y + h * t / 9) for t in range(9)], width, self.mat(color))

    def minaret(self, cx, h, w=2.6, y=0, color=None, pencil=False):
        """Minaret of total height h. pencil=True is the slim Ottoman kind with a cone on top."""
        if pencil:
            self.block(cx - w / 2, w, h * 0.78, y, color)
            for f in (0.42, 0.60):
                self.rect(cx - w * 0.85, y + h * f, w * 1.7, 0.9)
            self.poly([(cx - w * 0.6, y + h * 0.78), (cx, y + h), (cx + w * 0.6, y + h * 0.78)])
        else:
            self.block(cx - w / 2, w, h * 0.55, y, color)
            self.block(cx - w * 0.36, w * 0.72, h * 0.28, y + h * 0.55, color)
            for f in (0.55, 0.80):
                self.rect(cx - w * 0.8, y + h * f, w * 1.6, 1.0)
            self.dome(cx, y + h * 0.83, w * 0.42, h * 0.09, color, finial=False)
            self.line([(cx, y + h * 0.92), (cx, y + h)], 0.35, self.cap)
        self.glow(cx, y + h * 0.62, 0.7)

    def arch(self, cx, y, w, h, fill=None):
        """Dark pointed doorway or window; glows warm at night."""
        if self.painted: fill = fill or lerp(self.mat((104, 84, 78)), (255, 196, 110), 0.8 * self.night)
        fill = fill or lerp(lerp(self.shade, (10, 14, 28), 0.35), (255, 196, 110), 0.55 * self.night)
        self.poly([(cx - w / 2, y), (cx - w / 2, y + h * 0.6), (cx - w * 0.3, y + h * 0.85), (cx, y + h),
                   (cx + w * 0.3, y + h * 0.85), (cx + w / 2, y + h * 0.6), (cx + w / 2, y)], fill)

    def arcade(self, x, w, h, n, y=0, color=None):
        """Long wall pierced by n arches."""
        self.rect(x, y, w, h, self.tint(color) if color else self.lit)
        bay = w / n
        for i in range(n):
            self.arch(x + bay * (i + 0.5), y, bay * 0.55, h * 0.72)
        self.rect(x, y + h, w, 0.8)
        self.snowcap(x, w, y + h + 0.8)

    def battlement(self, x, w, h, y=0, tooth=1.6, color=None, split=0.72):
        """Fortress wall with crenellations. Give it the split of the block() it stands on."""
        self.block(x, w, h, y, color, split=split)
        left, right = self.faces(color)
        n = int(w / (tooth * 2))
        for i in range(n):
            tx = x + (w - tooth * (2 * n - 1)) / 2 + i * tooth * 2
            self.rect(tx, y + h, tooth, tooth, left if (tx - x) / w < (split if self.sun_left else 1 - split) else right)
            self.snowcap(tx, tooth, y + h + tooth)

    # ----- surroundings -----
    def houses(self, x0, x1, lo, hi, seed=1, windows=True, color=(206, 186, 158)):
        """Row of ordinary buildings between x0 and x1, lo..hi units tall."""
        rnd = random.Random(seed)
        x = x0
        while x < x1:
            w = min(rnd.uniform(7, 15), x1 - x)
            self.block(x, w, rnd.uniform(lo, hi), color=color, windows=windows)
            x += w + rnd.choice([0, 0, 1.5])

    def ridge(self, x0, x1, h, seed=1, rough=0.35, fade=0.55, snow=0):
        """Mountain range. fade 0..1 pushes it into the haze; snow is the depth of the white caps."""
        rnd = random.Random(seed)
        pts = [0.0, 0.0]
        amp = 1.0
        for _ in range(6):                                     # midpoint displacement
            new = []
            for a, b in zip(pts, pts[1:]):
                new += [a, (a + b) / 2 + rnd.uniform(0.25, 1.0) * amp if amp == 1.0 else (a + b) / 2 + rnd.uniform(-1, 1) * amp * rough]
            pts = new + [pts[-1]]
            amp *= 0.5
        top = max(pts)
        n = len(pts) - 1
        line = [(x0 + (x1 - x0) * i / n, max(0.0, p) / top * h) for i, p in enumerate(pts)]
        col = lerp(self.snowed(self.shade, 0.6), self.hor, fade)
        self.poly([(x0, 0)] + line + [(x1, 0)], col)
        if snow:
            white = lerp(col, (245, 246, 252), 0.35 + 0.35 * self.day)
            for (xa, ya), (xb, yb) in zip(line, line[1:]):
                if min(ya, yb) > h - snow:
                    self.poly([(xa, ya), (xb, yb), (xb, yb - (yb - h + snow) * 0.6), (xa, ya - (ya - h + snow) * 0.6)], white)

    def palm(self, x, h=6.0):
        k = h / 6
        self.line([(x, 0), (x + 0.4 * k, h)], 0.45 * k)
        for dx, dy in ((-4, -1.2), (-2.5, -2.6), (0, -3), (2.5, -2.6), (4, -1.2)):
            self.line([(x + 0.4 * k, h), (x + (0.4 + dx) * k, h - dy * k)], 0.45 * k)

    def cypress(self, x, h=9.0):
        self.poly([(x - h * 0.11, 0), (x - h * 0.13, h * 0.35), (x, h), (x + h * 0.13, h * 0.35), (x + h * 0.11, 0)], self.snowed(self.shade, 0.5))

    def water(self, x0=0, bend=0, boats=()):
        """Water from x0 to the right edge. Call it from foreground(). boats: (x, size) sails."""
        W, H, u, hor = self.W, self.H, self.u, self.hor
        X0, y0, y1 = int(x0 * u), self.horizon + 2, self.horizon + int(H * 0.03)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.polygon([(X0, y0), (W, y0), (W, y1), (X0 + bend * u, y1)], fill=lerp(hor, (18, 26, 50), 0.22) + (235,))
        ld.line([(X0, y0), (W, y0)], fill=lerp(hor, (255, 235, 200), 0.5) + (150,), width=max(1, int(u * 0.6)))
        if -3 < self.sun_alt < 25 and self.sun_x > X0:         # sun glint, widest at the horizon
            k = max(0.0, min(1.0, 1 - self.sun_alt / 25)) * (1.0 if self.sun_alt > -1 else 0.5)
            for i in range(8):
                gy = y0 + (y1 - y0) * i / 8
                gw = u * (3 + 2 * i) * (0.6 + 0.4 * k)
                ld.ellipse([self.sun_x - gw, gy, self.sun_x + gw, gy + (y1 - y0) / 8 + 1],
                           fill=(255, 220, 160, int(170 * k * (1 - i / 9))))
        for bx, sz in boats:                                   # hull + triangular sail
            b = bx * u
            ld.polygon([(b - sz * u, y0 - 0.2 * u), (b + sz * u, y0 - 0.2 * u), (b + sz * 0.6 * u, y0 + 0.9 * u),
                        (b - sz * 0.6 * u, y0 + 0.9 * u)], fill=self.shade + (255,))
            ld.polygon([(b - 0.2 * u, y0 - 0.4 * u), (b - 0.2 * u, y0 - sz * 2.2 * u), (b + sz * 0.9 * u, y0 - 0.4 * u)],
                       fill=self.shade + (235,))
        self.img.paste(layer, (0, 0), layer)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    # ----- painted scenes -----
    # A city with paint(s) fills the whole width and its own ground. Colours are daylight
    # colours; the hour changes them. Work from far to near, calling depth() on the way.
    LIGHT = [(-14, (0.27, 0.32, 0.50)), (-5, (0.42, 0.38, 0.52)), (1, (0.80, 0.60, 0.56)),
             (6, (0.96, 0.78, 0.66)), (14, (1.0, 0.92, 0.82)), (30, (1.0, 0.99, 0.96))]

    def start_painting(self):
        self.painted = True
        self.depth(0)

    def depth(self, haze):
        """How far away the next shapes are: 0 is near, 0.7 almost melts into the sky."""
        self.haze = haze
        self.shade, self.cap = self.mat((122, 102, 94)), self.mat((236, 196, 110))

    def mat(self, color):
        """A daylight colour under the present light, at the present depth()."""
        alt = max(self.LIGHT[0][0], min(self.LIGHT[-1][0], self.sun_alt))
        for (a0, l0), (a1, l1) in zip(self.LIGHT, self.LIGHT[1:]):
            if alt <= a1:
                t = (alt - a0) / (a1 - a0)
                light = [p + (q - p) * t for p, q in zip(l0, l1)]
                break
        if self.gloom:                                         # greyer, darker light without the sun
            grey = sum(light) / 3 * 0.68
            light = [p + (grey - p) * self.gloom for p in light]
        seen = [c * k for c, k in zip(color, light)]
        if self.flood and self.night:                          # warm floodlights on a monument
            seen = lerp(seen, [c * k for c, k in zip(color, (1.0, 0.80, 0.54))], self.flood * self.night)
        return lerp(seen, self.hor, self.haze)

    def floodlight(self, strength=0.5):
        """Light up what comes next after sunset; 0 switches it off again."""
        self.flood = strength
        self.depth(self.haze)

    def curve(self, x, y, rx, ry, a0, a1, n=16):
        """Points of an elliptical arc, in degrees, anticlockwise from the right."""
        return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 y + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

    def ground(self, y0, y1, near, far=None):
        """Strip of land from height y0 down to y1, shading from `far` to `near`."""
        top, bottom = int(self.pt(0, y0)[1]), int(self.pt(0, y1)[1])
        bare = self.mat(near)
        far, near = self.land(far or near), self.land(near)
        for y in range(top, bottom):
            self.d.line([(0, y), (self.W, y)], fill=lerp(far, near, (y - top) / max(1, bottom - top)))
        if 0 < self.snow < 0.5:                                # bare patches in thin snow
            rnd = random.Random(23)
            for _ in range(int(150 * (1 - 2 * self.snow) * (y0 - y1) / 100)):
                k = rnd.random() ** 1.5
                x, y, w = rnd.uniform(0, 1000), y0 + (y1 - y0) * k, rnd.uniform(6, 20) * (0.5 + 1.6 * k)
                self.poly(self.curve(x, y, w, min(w * 0.12, y0 - y), 0, 360), bare + (90,))

    def dim_bottom(self, y0=-30, strength=0.6):
        """Darken towards the bottom edge, so the prayer times stay readable. Call it last."""
        top = int(self.pt(0, y0)[1])
        for y in range(top, self.H):
            self.d.line([(0, y), (self.W, y)], fill=(12, 14, 32, int(255 * strength * ((y - top) / (self.H - top)) ** 0.7)))

    def river(self, y0, tint=(74, 118, 142), seed=3):
        """Open water from y0 to the bottom edge, mirroring what is painted so far."""
        W, H, u = self.W, self.H, self.u
        top = int(self.pt(0, y0)[1])
        h = H - top
        shore = int(self.base)
        mirror = self.img.crop((0, shore - int(h * 1.7), W, shore)).transpose(Image.FLIP_TOP_BOTTOM).resize((W // 4, h // 4))
        wavy = mirror.copy()
        for y in range(0, h // 4, 2):                          # ripples: rows slide sideways, more when nearer
            k = y / (h / 4)
            wavy.paste(mirror.crop((0, y, W // 4, y + 2)), (int((1 + 7 * k) * math.sin(y * 0.9 + 3 * math.sin(y * 0.21))), y))
        wavy = wavy.filter(ImageFilter.GaussianBlur(1.6)).resize((W, h), Image.BICUBIC)
        fade = Image.linear_gradient("L").resize((W, h)).point(lambda v: min(255, 95 + int(v * 1.5)))
        body = Image.composite(Image.new("RGB", (W, h), self.mat(tint)), wavy, fade)   # mirror near the shore only
        self.img.paste(body, (0, top))
        rnd = random.Random(seed)
        for _ in range(420):                                   # wave crests
            k = rnd.random() ** 1.5
            y, x, w = y0 - 2 - k * 128, rnd.uniform(0, 1000), rnd.uniform(3, 9) * (0.5 + 1.6 * k)
            light = rnd.random() < 0.55
            self.line([(x, y), (x + w, y)], 0.3 + 0.35 * k,
                      lerp(self.hor, (255, 255, 255), 0.35) + (62,) if light else (14, 24, 48, 46))
        if -4 < self.sun_alt < 22 and self.gloom < 0.4:        # broken glitter under a low sun
            for i in range(60):
                k = i / 60
                x, w = self.sun_x / u + rnd.gauss(0, 5 + 16 * k), rnd.uniform(3, 9) * (0.6 + k)
                self.line([(x - w, y0 - 1 - 74 * k), (x + w, y0 - 1 - 74 * k)], 0.6, (255, 226, 168, int(165 * (1 - k))))

    def flats(self, x0, x1, lo, hi, seed=1, colors=((206, 176, 146), (222, 200, 170), (190, 150, 124), (212, 190, 172)), y=0):
        """Rows of apartment blocks, with windows, balconies and roof tanks."""
        rnd = random.Random(seed)
        x = x0
        while x < x1:
            w, h, c = min(rnd.uniform(9, 19), x1 - x), rnd.uniform(lo, hi), rnd.choice(colors)
            if w < 4: break
            self.block(x, w, h, y, c, split=rnd.choice([0.72, 0.8]))
            pane, slab = self.mat(lerp(c, (56, 52, 78), 0.5)), self.mat(lerp(c, (255, 250, 240), 0.3))
            for j in range(int((h - 2) / 3.4)):
                yy = y + 1.6 + j * 3.4
                for i in range(int((w - 1.2) / 2.5)):
                    on = rnd.random() < 0.42 and self.night > 0
                    fill = lerp(pane, (255, 208, 132), 0.85 * self.night * (1 - self.haze)) if on else pane
                    self.rect(x + 1 + i * 2.5, yy, 1.15, 1.7, fill)
                self.rect(x, yy - 0.8, w, 0.3, slab)
            self.rect(x - 0.3, y + h, w + 0.6, 0.7, slab)
            self.snowcap(x - 0.3, w + 0.6, y + h + 0.7)
            if rnd.random() < 0.6: self.rect(x + w * rnd.uniform(0.15, 0.6), y + h, 2.6, rnd.uniform(1.6, 3))
            x += w + rnd.choice([0, 0, 0.8, 2.5])

    def tree(self, x, h, y=0, color=(92, 116, 74), seed=0):
        """Round leafy tree: dark below, lit on the sunny side."""
        rnd = random.Random(seed or int(x * 13))
        self.rect(x - h * 0.04, y, h * 0.08, h * 0.45, self.mat((92, 72, 62)))
        side = -1 if self.sun_left else 1
        for tone, n, spread, off in ((lerp(color, (30, 36, 60), 0.42), 8, 0.36, 0), (color, 7, 0.28, 0.08), (lerp(color, (236, 226, 150), 0.3), 5, 0.18, 0.17)):
            fill = self.mat(tone)
            for _ in range(n):
                cx, cy = x + (rnd.uniform(-spread, spread) + side * off) * h, y + h * (0.62 + off * 0.7 + rnd.uniform(-0.16, 0.16))
                r = h * rnd.uniform(0.13, 0.2)
                (a, b), (c, d) = self.pt(cx - r, cy + r * 0.85), self.pt(cx + r, cy - r * 0.85)
                self.d.ellipse([a, b, c, d], fill=fill)
        if self.snow:
            flakes, fill = random.Random(int(x * 13) + 1), self.white()
            for _ in range(int(5 + 11 * self.snow)):           # on the upper side of the crown
                a, r = math.radians(flakes.uniform(15, 165)), h * flakes.uniform(0.08, 0.12 + 0.05 * self.snow)
                cx, cy = x + math.cos(a) * h * 0.4 * flakes.uniform(0.3, 1), y + h * (0.62 + 0.27 * math.sin(a) * flakes.uniform(0.6, 1))
                (a, b), (c, d) = self.pt(cx - r, cy + r * 0.6), self.pt(cx + r, cy - r * 0.6)
                self.d.ellipse([a, b, c, d], fill=fill)

    def trees(self, x0, x1, lo, hi, y=0, seed=1, gap=5):
        rnd = random.Random(seed)
        x = x0
        while x < x1:
            self.tree(x, rnd.uniform(lo, hi), y, seed=int(x * 31) + seed)
            x += rnd.uniform(0.6, 1.4) * gap

    def date_palm(self, x, h, y=0, lean=0.0):
        """Date palm with arching fronds."""
        top = x + lean * h
        w = h * 0.032
        self.poly([(x - w * 1.3, y), (top - w * 0.8, y + h), (top + w * 0.8, y + h), (x + w * 1.3, y)], self.mat((118, 90, 72)))
        rnd = random.Random(int(x * 7 + h))
        for tone in ((52, 74, 58), (88, 116, 72)):
            fill = self.land(tone, 0.7 if tone[0] > 60 else 0.2)
            for i in range(11):
                a = math.radians(-28 + 236 * i / 10 + rnd.uniform(-7, 7))
                reach = h * rnd.uniform(0.34, 0.42)
                pts = []
                for k in range(7):                             # each frond rises, then bends over
                    t = k / 6
                    pts.append((top + math.cos(a) * reach * t, y + h + math.sin(a) * reach * t * 0.75 - reach * 0.62 * t * t))
                low = [(px, py - h * 0.05 * math.sin(math.pi * min(1, k / 6 + 0.08))) for k, (px, py) in enumerate(pts)]
                self.poly(pts + low[::-1], fill)
        self.ball(top, y + h * 0.95, h * 0.035, (176, 96, 48))

    def person(self, x, y, h=4.0, color=(64, 66, 96)):
        self.poly([(x - h * 0.15, y), (x - h * 0.12, y + h * 0.74), (x + h * 0.12, y + h * 0.74), (x + h * 0.17, y)], self.mat(color))
        self.poly(self.curve(x, y + h * 0.87, h * 0.1, h * 0.12, 0, 360), self.mat((150, 108, 86)))
        self.poly([(x - h * 0.1, y), (x + h * 0.15, y), (x + h * (0.6 if self.sun_left else -0.6), y - h * 0.12)], (20, 20, 44, 50))

    def lamp(self, x, h, y=0, r=0.8):
        self.rect(x - 0.22, y, 0.44, h, self.mat((74, 70, 82)))
        self.glow(x, y + h, r)
        if not self.night: self.poly(self.curve(x, y + h, r * 0.8, r * 0.8, 0, 360), self.mat((240, 236, 220)))

    def felucca(self, x, y, size, flip=False):
        """Nile sailing boat; size is the height of its sail."""
        k, f = size, -1 if flip else 1
        P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
        for i in range(9):                                     # broken reflection of the sail
            w = 0.24 * (1 - i / 10)
            self.poly(P((-0.12 - w, -0.07 - i * 0.055), (0.05 + w, -0.07 - i * 0.055), (0.05 + w, -0.095 - i * 0.055), (-0.12 - w, -0.095 - i * 0.055)),
                      self.mat((250, 240, 222)) + (105 - i * 10,))
        self.poly(P((-0.44, 0.09), (-0.34, -0.045), (0.32, -0.045), (0.48, 0.12), (0.3, 0.055), (-0.3, 0.055)), self.mat((112, 74, 62)))
        self.poly(P((-0.40, 0.075), (0.42, 0.095), (0.3, 0.055), (-0.3, 0.055)), self.mat((236, 224, 204)))
        self.line(P((0.1, 0.05), (0.1, 0.72)), 0.028 * k, self.mat((96, 68, 58)))
        sail = [(-0.34, 0.13)] + [(-0.34 + 0.34 * t + 0.09 * math.sin(math.pi * t), 0.13 + 0.87 * t) for t in (0.2, 0.4, 0.6, 0.8)] + [(0.0, 1.0)]
        self.poly(P(*sail, (0.26, 0.2)), self.mat((252, 244, 228)))
        self.poly(P((0.0, 1.0), (0.26, 0.2), (0.04, 0.17)), self.mat((214, 196, 186)))
        self.line(P((0.0, 1.02), (0.29, 0.15)), 0.022 * k, self.mat((96, 68, 58)))

    # ----- shapes shared by the painted cities -----
    def solid(self, cx, y, prof, color=None):
        """Anything symmetrical, from its outline: prof is [(half width, height above y), ...] from the bottom up."""
        left, right = self.faces(color)
        a, b = prof[0][1], prof[-1][1]
        self.poly([(cx - hw, y + h) for hw, h in prof] + [(cx, y + b), (cx, y + a)], left)
        self.poly([(cx + hw, y + h) for hw, h in prof] + [(cx, y + b), (cx, y + a)], right)
        self.drift(cx, y, prof)

    def panes(self, x, y, w, h, step=2.7, chance=0.42, color=(255, 214, 140)):
        """Lit office windows, only at night; they dim with depth()."""
        if self.night <= 0: return
        rnd = random.Random(int(x * 97 + w * 13 + h * 7))
        for j in range(1, int(h / step)):
            for i in range(int((w - 0.8) / step)):
                if rnd.random() < chance:
                    self.rect(x + 0.6 + (i + 0.2) * step, y + j * step, step * 0.55, step * 0.4,
                              color + (int(rnd.uniform(90, 215) * self.night * (1 - 0.8 * self.haze)),))

    def glass(self, x, w, h, y=0, color=(136, 172, 204), slant=0.0, split=0.6, chance=0.42):
        """Glass tower with floors and mullions. slant raises the roof to the right, or to the left if negative."""
        left, right = self.faces(color)
        f = split if self.sun_left else 1 - split
        top = lambda t: y + h + (slant * t if slant > 0 else -slant * (1 - t))
        self.poly([(x, y), (x + w * f, y), (x + w * f, top(f)), (x, top(0))], left)
        self.poly([(x + w * f, y), (x + w, y), (x + w, top(1)), (x + w * f, top(f))], right)
        sheen, seam = lerp(self.mat(color), (255, 255, 255), 0.4 * (0.35 + 0.65 * self.day)) + (84,), (24, 34, 66, 40)
        for j in range(1, int(h / 3.4)):
            self.line([(x, y + j * 3.4), (x + w, y + j * 3.4)], 0.28, sheen)
        n = max(2, int(w / 3.6))
        for i in range(1, n):
            self.line([(x + w * i / n, y), (x + w * i / n, top(i / n))], 0.28, seam)
        self.panes(x, y, w, h, chance=chance)
        self.snowcap(x, w, top(0), top(1))

    def skyline(self, x0, x1, lo, hi, seed=1, colors=((136, 172, 204), (164, 190, 208), (112, 146, 184), (196, 200, 204), (212, 196, 172)), y=0):
        """Row of modern towers with different roofs."""
        rnd = random.Random(seed)
        x = x0
        while x < x1 - 6:
            w, h, c = min(rnd.uniform(10, 19), x1 - x), rnd.uniform(lo, hi), rnd.choice(colors)
            kind = rnd.randrange(5)
            self.glass(x, w, h, y, c, slant=(0, 0, 5, -5, 0)[kind], split=rnd.choice([0.55, 0.65, 0.75]))
            if kind == 0:
                self.glass(x + w * 0.2, w * 0.6, h * 0.12, y + h, c)
                self.line([(x + w / 2, y + h * 1.12), (x + w / 2, y + h * 1.25)], 0.4)
            elif kind == 4: self.rect(x - 0.4, y + h, w + 0.8, 1, self.mat(lerp(c, (255, 255, 255), 0.4))); self.snowcap(x - 0.4, w + 0.8, y + h + 1)
            x += w + rnd.choice([0, 1.5, 4, 7])

    def mountain(self, x0, x1, h, y=0, seed=1, color=(178, 142, 116), rough=0.42, peak=0.5, snow=0.0):
        """Rocky range with lit and shaded slopes. peak (0..1) is where the summit is; snow is the white share."""
        rnd = random.Random(seed)
        n = 128
        pts = [0.0] * (n + 1)
        pts[int(n * peak)] = 1.0
        def split(a, b, amp):
            if b - a < 2: return
            m = (a + b) // 2
            pts[m] = max(0.0, (pts[a] + pts[b]) / 2 + rnd.uniform(-0.6, 1) * amp)
            split(a, m, amp * 0.52)
            split(m, b, amp * 0.52)
        split(0, int(n * peak), rough)
        split(int(n * peak), n, rough)
        top = max(pts)
        ridge = [(x0 + (x1 - x0) * i / n, y + h * p / top) for i, p in enumerate(pts)]
        self.poly([(x0, y)] + ridge + [(x1, y)], self.land(color, 0.85))
        away = -1 if self.sun_left else 1                      # shaded slopes face away from the sun
        dark = self.mat(lerp(color, (52, 50, 88), 0.5)) + (120,)
        for i in range(0, n, 4):
            (xa, ya), (xb, yb) = ridge[i], ridge[i + 4]
            if (yb - ya) * away > 0 and max(ya, yb) > y + 2:
                drop = (max(ya, yb) - y) * rnd.uniform(0.45, 0.85)
                lean = away * drop * -0.22
                self.poly([ridge[k] for k in range(i, i + 5)] + [(xb + lean, max(y, yb - drop)), ((xa + xb) / 2 + lean, max(y, yb - drop * 0.6)), (xa + lean * 0.4, max(y, ya - drop * 0.35))], dark)
        if snow:
            line, white = y + h * (1 - snow), self.mat(lerp(color, (246, 248, 252), 0.88))
            for (xa, ya), (xb, yb) in zip(ridge, ridge[1:]):
                if max(ya, yb) > line:
                    cut = lambda yy: min(yy, max(line + rnd.uniform(-0.05, 0.09) * h, yy - (yy - line) * 0.9))
                    self.poly([(xa, ya), (xb, yb), (xb, cut(yb)), (xa, cut(ya))], white)
        return ridge

    def plaza(self, x, color=(222, 206, 180), near=None, joints=34, y0=0.4):
        """Paved square down to the lower edge, its joints running towards (x, horizon)."""
        self.ground(y0, self.bottom, near or lerp(color, (90, 76, 88), 0.34), color)
        joint = self.mat(lerp(color, (84, 70, 84), 0.42)) + (150,)
        for i in range(-int(900 / joints), int(900 / joints) + 1):
            self.line([(x + i * joints, y0), (x + i * joints * (1 - 0.018 * self.bottom), self.bottom)], 0.3, joint)
        y = 1.0
        while y < -self.bottom:
            self.line([(0, -y), (1000, -y)], 0.25 + y / 260, joint)
            y *= 1.42

    def crowd(self, n, x0, x1, y0=-3, y1=-42, seed=1, colors=((66, 68, 98), (236, 230, 220), (126, 152, 176), (58, 52, 62), (150, 92, 84), (112, 122, 92))):
        """People on open ground between heights y0 and y1; near ones are bigger."""
        rnd = random.Random(seed)
        for y, x in sorted(((rnd.uniform(y1, y0), rnd.uniform(x0, x1)) for _ in range(n)), reverse=True):
            self.person(x, y, 4.0 - y * 0.075, rnd.choice(colors))

    def cypress_tree(self, x, h, y=0, color=(66, 92, 68)):
        prof = [(h * 0.02, 0), (h * 0.09, h * 0.08), (h * 0.12, h * 0.3), (h * 0.09, h * 0.62), (h * 0.04, h * 0.88), (0, h)]
        self.solid(x, y, prof, color)
        self.drift(x, y, prof, 0.05)

    def flag(self, x, y, h, bands, w=None, hoist=None):
        """Flagpole of height h; bands are colours from the top, hoist an optional upright band at the pole."""
        w = w or h * 0.42
        self.line([(x, y), (x, y + h)], 0.45, self.mat((196, 194, 190)))
        k = w * 0.6 / len(bands)
        for i, c in enumerate(bands):
            b = y + h - (i + 1) * k
            self.poly([(x, b), (x + w * 0.5, b - 0.5), (x + w, b + 0.3), (x + w, b + 0.3 + k), (x + w * 0.5, b - 0.5 + k), (x, b + k)], self.mat(c))
        if hoist: self.poly([(x, y + h), (x + w * 0.3, y + h - 0.3), (x + w * 0.3, y + h - w * 0.6 - 0.3), (x, y + h - w * 0.6)], self.mat(hoist))

    def dhow(self, x, y, k, flip=False, sail=True, color=(126, 82, 58)):
        """Wooden Gulf dhow; k is its length."""
        f = -1 if flip else 1
        P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
        self.poly(P((-0.5, -0.04), (0.44, -0.04), (0.3, -0.12), (-0.4, -0.12)), (10, 24, 52, 90))
        self.poly(P((-0.52, 0.24), (-0.46, -0.05), (0.32, -0.05), (0.62, 0.27), (0.56, 0.26), (0.34, 0.11), (-0.18, 0.1), (-0.24, 0.2)), self.mat(color))
        self.poly(P((-0.52, 0.24), (-0.51, 0.19), (-0.2, 0.09), (0.36, 0.08), (0.6, 0.25), (0.56, 0.26), (0.34, 0.11), (-0.18, 0.115), (-0.24, 0.2)), self.mat((226, 196, 150)))
        self.line(P((0.04, 0.1), (0.1, 0.86)), 0.022 * k, self.mat((96, 70, 58)))
        if sail:
            self.poly(P((-0.36, 0.22), (-0.24, 0.48), (-0.02, 0.76), (0.3, 1.04), (0.44, 0.62), (0.48, 0.2), (0.1, 0.27)), self.mat((248, 238, 218)))
            self.poly(P((0.3, 1.04), (0.44, 0.62), (0.48, 0.2), (0.32, 0.23), (0.32, 0.62)), self.mat((216, 200, 186)))
        self.line(P((-0.38, 0.2), (0.32, 1.06)) if sail else P((-0.34, 0.62), (0.44, 0.94)), 0.018 * k, self.mat((96, 70, 58)))
        self.glow(*P((-0.42, 0.28))[0], 0.026 * k)

    def rocks(self, x0, x1, y, seed, lo=2.0, hi=5.5):
        rnd = random.Random(seed)
        for tone in ((128, 112, 104), (164, 146, 128)):
            x = x0
            while x < x1:
                w, h = rnd.uniform(5, 11), rnd.uniform(lo, hi) * (1 if tone[0] < 150 else 0.65)
                self.poly([(x, y - 1), (x + w * 0.12, y + h * 0.7), (x + w * 0.45, y + h), (x + w * 0.85, y + h * 0.6), (x + w, y - 1)], self.land(tone, 0.8))
                x += w * 0.72

    def boat(self, x, y, k, color, flip=False):
        """Painted wooden fishing boat; k is its length."""
        f = -1 if flip else 1
        P = lambda *pts: [(x + a * k * f, y + b * k) for a, b in pts]
        self.poly(P((-0.5, -0.05), (0.44, -0.05), (0.3, -0.13), (-0.4, -0.13)), (10, 24, 52, 90))
        self.poly(P((-0.5, 0.12), (-0.42, -0.06), (0.34, -0.06), (0.56, 0.24), (0.3, 0.12)), self.mat(color))
        self.poly(P((-0.5, 0.12), (-0.485, 0.07), (0.45, 0.085), (0.56, 0.24), (0.3, 0.12)), self.mat((250, 246, 236)))
        self.poly(P((-0.44, 0.0), (-0.42, -0.06), (0.34, -0.06), (0.39, 0.0)), self.mat((174, 62, 54)))
        self.rect(*P((-0.3 if not flip else -0.04, 0.12))[0], 0.26 * k, 0.17 * k, self.mat((248, 242, 226)))
        self.rect(*P((-0.34 if not flip else 0.0, 0.29))[0], 0.34 * k, 0.035 * k, self.mat(color))
        self.line(P((0.08, 0.12), (0.08, 0.62)), 0.022 * k, self.mat((112, 82, 66)))
        self.line(P((0.08, 0.6), (0.54, 0.22)), 0.01 * k, self.mat((112, 82, 66)))
        self.glow(*P((0.08, 0.62))[0], 0.03 * k)

    def surf(self, seed=5):
        """Long broken swells rolling in, so it reads as open sea and not as a river."""
        rnd = random.Random(seed)
        rows = max(6, round(-self.bottom / 12))
        for i in range(rows):
            k = i / (rows - 1)
            y = -15 + (self.bottom + 43) * k ** 1.25
            x = rnd.uniform(-60, 0)
            while x < 1000:
                w = rnd.uniform(26, 70) * (0.7 + 0.9 * k)
                h = 0.7 + 1.9 * k
                crest = [(x + w * t / 10, y + h * math.sin(math.pi * t / 10)) for t in range(11)]
                self.poly(crest + [(x + w * t / 10, y + h * 0.45 * math.sin(math.pi * t / 10)) for t in range(10, -1, -1)],
                       self.mat((232, 246, 248)) + (int(120 - 50 * k),))
                self.poly([(px, py - h * 0.5) for px, py in crest] + [(x + w * t / 10, y - h * 0.9) for t in range(10, -1, -1)], self.mat((12, 70, 112)) + (60,))
                x += w + rnd.uniform(30, 110)

    def gull(self, x, y, k):
        self.line([(x - k, y + k * 0.3), (x - k * 0.45, y + k * 0.5), (x, y), (x + k * 0.45, y + k * 0.5), (x + k, y + k * 0.3)], 0.45, self.mat((250, 250, 250)))
