"""Lanterns and lights in Ramadan, bunting and a greeting on both Eids.

They hang from the upper edge in front of any city, above its landmarks and the sun's path. They
leave the middle free for the date, and make way for the real moon and
for towers that reach up to them. A crescent here is always an ornament on a string.
Lengths are parts of the screen height H.
"""
import functools, math

from PIL import Image, ImageChops, ImageDraw

from scene import lerp

GOLD, DARK = (222, 172, 78), (44, 32, 40)
GLASS = ((214, 52, 58), (40, 128, 196), (44, 156, 96), (236, 150, 44), (150, 70, 170))
FLAGS = ((226, 74, 82), (250, 196, 84), (52, 160, 150), (244, 240, 228), (92, 112, 196))
# (place from the outer edge 0 to the inner end 1, length of the cord, size)
HANGING = ((0.14, 0.105, 0.130), (0.40, 0.045, 0.095), (0.66, 0.085, 0.115), (0.91, 0.035, 0.085))
SAG = 0.085
REACH = 0.30           # nothing here hangs lower than this

def season(day, month):
    """"ramadan", "eid" or None for a day of the Hijri calendar."""
    if month == 9: return "ramadan"
    if (month == 10 and 1 <= day <= 3) or (month == 12 and 10 <= day <= 13): return "eid"
    return None

def lamplight(sun_alt):
    """How strongly the lamps glow: 0 until the sun has set, 1 in the dark."""
    return max(0.0, min(1.0, (-0.8 - sun_alt) / 5))

def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

def upper_part(img):
    """A copy of the part of the picture that decorations can reach."""
    return img.crop((0, 0, img.width, int(img.height * REACH)))

def towers(before, after, beams=()):
    """Boxes around whatever the city drew between these two upper parts, in narrow strips that follow its outline.

    The outlines in `beams` are only light, and do not count."""
    drawn = ImageChops.difference(before, after)
    for beam in beams: ImageDraw.Draw(drawn).polygon(beam, fill=(0, 0, 0))
    W, H = drawn.size
    if not drawn.getbbox(): return []
    step, boxes = max(1, W // 400), []
    for x in range(0, W, step):
        box = drawn.crop((x, 0, min(W, x + step), H)).getbbox()
        if box: boxes.append((x + box[0], box[1], x + box[2], box[3]))
    return boxes

@functools.lru_cache(maxsize=1)
def halo_mask():
    """A soft round light: bright in the middle, nothing at the edge."""
    return Image.radial_gradient("L").point(lambda v: int(255 * max(0.0, 1 - v / 180) ** 2))

def halo(img, x, y, r, color, strength):
    r = int(r)
    if r < 1 or strength <= 0: return
    mask = halo_mask().resize((2 * r, 2 * r), Image.BILINEAR).point(lambda v: int(v * strength))
    img.paste(color, (int(x) - r, int(y) - r), mask)

class Decorations:
    def __init__(self, img, sun_alt, day, busy=()):
        """`day` is the daylight, 0 to 1. Nothing is drawn over the boxes in `busy`."""
        self.img, self.busy = img, busy
        self.W, self.H = img.size
        self.unit = min(self.H, self.W * 9 / 16)                # so that they also fit a narrow screen
        self.lamps, self.day = lamplight(sun_alt), day
        self.d = ImageDraw.Draw(img, "RGBA")

    def paint(self, color):
        """A daylight colour under the present light."""
        return lerp(lerp(DARK, color, 0.52), color, self.day)

    def free(self, box):
        return not any(overlap(box, b) for b in self.busy)

    def draw(self, kind):
        inner = self.W / 2 - max(0.10 * self.W, 0.15 * self.H)  # the date and the weather stand in between
        for side in (0, 1):
            across = lambda part: self.W - part * inner if side else part * inner
            for n, (a, b) in enumerate(((0, 0.53), (0.53, 1))): self.string(across(a), across(b), kind, n + side)
            for n, (at, cord, size) in enumerate(HANGING):
                x, top, size = across(at), cord * self.unit, size * self.unit
                if kind == "eid": size *= 0.5
                if not self.free((x - size * 0.87, 0, x + size * 0.87, top + size * 1.42)): continue   # with its glow
                self.d.line([(x, 0), (x, top)], fill=self.paint((120, 96, 70)), width=max(1, int(self.unit * 0.0016)))
                if kind == "ramadan": self.lantern(x, top, size, n + side)
                elif n % 2: self.crescent(x, top + size / 2, size / 2)      # on the string, so that it is no second moon
                else: self.star(x, top + size / 2, size / 2)

    # ----- strings -----
    def string(self, x0, x1, kind, seed):
        """A string of lights from x0 to x1, with little flags for Eid. It hangs less where something is behind it."""
        flag, n = self.unit * (0.030 if kind == "eid" else 0), max(4, round(abs(x1 - x0) / (self.unit * 0.030)))
        r = self.unit * 0.0042
        for sag in (SAG, 0.06, 0.035, 0.012):
            pts = [(x0 + (x1 - x0) * i / n, 4 * sag * self.unit * (i / n) * (1 - i / n)) for i in range(n + 1)]
            if all(self.free((x - 5 * r, 0, x + 5 * r, y + 5 * r + flag)) for x, y in pts): break
        else: return
        self.d.line(pts, fill=self.paint((92, 76, 66)), width=max(1, int(self.unit * 0.0018)))
        if flag:
            for i, ((xa, ya), (xb, yb)) in enumerate(zip(pts, pts[1:])):
                a, b = (xa + (xb - xa) * 0.12, ya + (yb - ya) * 0.12), (xa + (xb - xa) * 0.88, ya + (yb - ya) * 0.88)
                self.d.polygon([a, b, ((xa + xb) / 2, (ya + yb) / 2 + flag)], fill=self.paint(FLAGS[(i + seed) % len(FLAGS)]))
        for i, (x, y) in enumerate(pts[1:-1]):
            color = lerp(GLASS[(i + seed) % len(GLASS)], (255, 206, 120), 0.45)
            halo(self.img, x, y + r, r * 5, color, 0.75 * self.lamps)
            self.d.ellipse([x - r, y, x + r, y + 2.4 * r], fill=lerp(self.paint(color), lerp(color, (255, 248, 224), 0.6), self.lamps))

    # ----- the lantern -----
    def lantern(self, x, top, h, seed):
        """A fanous of gilded tin and coloured glass: ring, small dome, sloping roof, narrowing body, wide foot."""
        gold, shade = self.paint(GOLD), self.paint(lerp(GOLD, DARK, 0.45))
        halo(self.img, x, top + h * 0.56, h * 0.9, (255, 176, 84), 0.65 * self.lamps)
        def at(half, y): return x + half * h, top + y * h
        def solid(y0, half0, y1, half1):
            """A six-sided piece of metal, whose sides are in the shade."""
            self.d.polygon([at(-half0, y0), at(half0, y0), at(half1, y1), at(-half1, y1)], fill=shade)
            self.d.polygon([at(-half0 / 2, y0), at(half0 / 2, y0), at(half1 / 2, y1), at(-half1 / 2, y1)], fill=gold)
        line = max(1, int(h * 0.014))
        self.d.ellipse([*at(-0.045, 0), *at(0.045, 0.09)], outline=gold, width=line)
        dome = [(0.0, 0.08), (0.02, 0.11), (0.07, 0.15), (0.085, 0.19), (0.07, 0.23)]
        self.d.polygon([at(-a, y) for a, y in dome] + [at(a, y) for a, y in reversed(dome)], fill=gold)
        self.d.polygon([at(a, y) for a, y in dome] + [at(0.035, 0.23), at(0.04, 0.15)], fill=shade)
        solid(0.23, 0.10, 0.255, 0.10)
        solid(0.255, 0.085, 0.375, 0.235)
        solid(0.375, 0.25, 0.405, 0.25)
        # the glass: three of the six sides, the middle one facing us
        y0, y1, w0, w1 = 0.405, 0.80, 0.215, 0.135
        solid(y0, w0, y1, w1)
        for n, (a, b) in enumerate(((-1, -0.5), (-0.5, 0.5), (0.5, 1))):
            glass = GLASS[(seed + (0 if n == 1 else 1)) % len(GLASS)]
            unlit = self.paint(lerp(glass, (255, 255, 255), 0.12 if n == 1 else 0.0))
            lit = lerp(glass, (255, 214, 120), 0.42 if n == 1 else 0.22)
            def pane(u, v):
                """A point of this pane: u across and v down, both 0 to 1."""
                half = w0 + (w1 - w0) * v
                return at(half * (a + (b - a) * u), y0 + (y1 - y0) * v)
            self.d.polygon([pane(0.09, 0.05), pane(0.91, 0.05), pane(0.91, 0.95), pane(0.09, 0.95)], fill=lerp(unlit, lit, self.lamps))
            if n == 1: halo(self.img, *at(0, 0.60), h * 0.15, (255, 244, 200), 0.95 * self.lamps)
            # tin tracery in front of the light: a diamond between two bars
            self.d.line([pane(0.5, 0.22), pane(0.88, 0.5), pane(0.5, 0.78), pane(0.12, 0.5), pane(0.5, 0.22)], fill=shade, width=line)
            for v in (0.16, 0.84): self.d.line([pane(0.09, v), pane(0.91, v)], fill=shade, width=line)
        solid(0.80, 0.15, 0.825, 0.15)
        solid(0.825, 0.12, 0.93, 0.21)
        solid(0.93, 0.225, 0.96, 0.225)
        for n in range(-2, 3): self.d.ellipse([*at(n * 0.1 - 0.014, 0.958), *at(n * 0.1 + 0.014, 0.99)], fill=gold)

    # ----- ornaments for Eid -----
    def star(self, x, y, r):
        """The eight-pointed star of two squares."""
        halo(self.img, x, y, r * 1.75, (255, 196, 100), 0.6 * self.lamps)
        gold = lerp(self.paint(GOLD), (255, 222, 140), self.lamps)
        for size, fill in ((1, gold), (0.62, self.paint(FLAGS[2])), (0.34, gold)):
            for turn in (0, 45):
                self.d.polygon([(x + r * size * math.cos(math.radians(turn + a)), y + r * size * math.sin(math.radians(turn + a)))
                                for a in range(0, 360, 90)], fill=fill)

    def crescent(self, x, y, r):
        """A gilded crescent, open to the top, that holds a star."""
        halo(self.img, x, y, r * 1.75, (255, 196, 100), 0.6 * self.lamps)
        gold = lerp(self.paint(GOLD), (255, 222, 140), self.lamps)
        def arc(cy, radius, a0, a1):
            return [(x + radius * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), cy + radius * math.sin(math.radians(a0 + (a1 - a0) * i / 40)))
                    for i in range(41)]
        # two circles that meet at the tips, 40 degrees above the middle on both sides
        tip = (r * math.cos(math.radians(40)), -r * math.sin(math.radians(40)))
        up = r * 0.32
        inner = math.hypot(tip[0], tip[1] + up)
        lean = math.degrees(math.atan2(tip[1] + up, tip[0]))
        self.d.polygon(arc(y, r, -40, 220) + arc(y - up, inner, 180 - lean, lean), fill=gold)
        self.d.line([(x, y - r), (x, y - r * 0.55)], fill=gold, width=max(1, int(r * 0.05)))
        points = [(x + r * k * math.sin(math.radians(a)), y - r * 0.22 - r * k * math.cos(math.radians(a)))
                  for a, k in zip(range(0, 360, 36), (0.36, 0.15) * 5)]
        self.d.polygon(points, fill=gold)

def greeting_place(W, H, width, height, moon, towers=()):
    """The box of the greeting: under the date in the middle, or just beside the moon or a tower if that stands there.

    It is smaller than asked for where neither side of the moon has room for it, as on a portrait screen."""
    def box(x, size=1):
        return x - width * size / 2, H * 0.135 - height * size / 2, x + width * size / 2, H * 0.135 + height * size / 2
    busy = [*towers, moon] if moon else towers
    beside = [x for b in busy for x in (b[0] - width / 2 - 1, b[2] + width / 2 + 1) if width / 2 <= x <= W - width / 2]
    for x in sorted([W / 2, *beside], key=lambda x: abs(x - W / 2)):
        if not any(overlap(box(x), b) for b in busy): return box(x)
    if not moon or not overlap(box(W / 2), moon): return box(W / 2)     # towers everywhere: in front of them
    left, right = moon[0], W - moon[2]
    return box(left / 2 if left > right else W - right / 2, min(1, max(left, right) / width))
