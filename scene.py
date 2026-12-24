"""Drawing kit handed to every city file.

Coordinates are layout units, not pixels: x runs 0..1000 across the screen and y is
the height above the horizon. The Great Pyramid in cities/cairo.py is 56 units tall.
"""
import math, random

from PIL import Image, ImageDraw


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Scene:
    def __init__(self, img, W, H, horizon, hor, sun_x, sun_alt, shade, lit, cap, sun_left):
        self.img, self.W, self.H, self.horizon = img, W, H, horizon
        self.hor, self.sun_x, self.sun_alt = hor, sun_x, sun_alt
        self.shade, self.lit, self.cap, self.sun_left = shade, lit, cap, sun_left
        self.u = W / 1000.0                                    # pixels per layout unit
        self.base = horizon + 2
        self.day = max(0.0, min(1.0, (sun_alt + 4) / 14))      # 0 at night .. 1 in full sun
        self.night = max(0.0, min(1.0, (2 - sun_alt) / 8))     # how strongly lamps glow
        self.d = ImageDraw.Draw(img, "RGBA")

    # ----- colour -----
    def tint(self, color, k=1.0):
        """`color` as it looks in the current light: vivid by day, sunk into the dusk by night."""
        return lerp(self.lit, color, (0.22 + 0.5 * self.day) * k)

    def faces(self, color=None):
        """(left, right) colours of a solid: the side facing the sun is the bright one."""
        lit = self.tint(color) if color else self.lit
        shade = lerp(lit, self.shade, 0.6) if color else self.shade
        return (lit, shade) if self.sun_left else (shade, lit)

    # ----- basic shapes -----
    def pt(self, x, y):
        return x * self.u, self.base - y * self.u

    def poly(self, pts, fill=None):
        self.d.polygon([self.pt(x, y) for x, y in pts], fill=fill or self.shade)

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

    # ----- architecture -----
    def block(self, x, w, h, y=0, color=None, windows=False, split=0.6):
        """Box with a lit and a shaded face. windows=True adds lights after sunset."""
        left, right = self.faces(color)
        f = split if self.sun_left else 1 - split
        self.rect(x, y, w * f, h, left)
        self.rect(x + w * f, y, w * (1 - f), h, right)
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
        if finial:
            top = y + prof[-1][1]
            self.line([(cx, top), (cx, top + max(1.6, r * 0.3))], 0.35, self.cap)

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

    def battlement(self, x, w, h, y=0, tooth=1.6, color=None):
        """Fortress wall with crenellations."""
        self.block(x, w, h, y, color, split=0.72)
        left, right = self.faces(color)
        n = int(w / (tooth * 2))
        for i in range(n):
            tx = x + (w - tooth * (2 * n - 1)) / 2 + i * tooth * 2
            self.rect(tx, y + h, tooth, tooth, left if (tx - x) / w < (0.72 if self.sun_left else 0.28) else right)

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
        col = lerp(self.shade, self.hor, fade)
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
        self.poly([(x - h * 0.11, 0), (x - h * 0.13, h * 0.35), (x, h), (x + h * 0.13, h * 0.35), (x + h * 0.11, 0)])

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
