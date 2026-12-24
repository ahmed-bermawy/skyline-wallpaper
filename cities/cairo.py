"""Cairo: the Giza plateau and the Nile."""
from scene import lerp

NAME, LAT, LON, TZ = "Cairo", 30.0444, 31.2357, "Africa/Cairo"
ALIASES = ("giza",)


def draw(s):
    """Giza plateau: three great pyramids, three small queens' pyramids, Sphinx, camels, palms.
    Each pyramid has a sunlit face and a shaded face (the lit one faces the sun), with faint
    stone courses and a pale capstone on the tallest."""
    d, u, base = s.d, s.u, s.base
    shade, lit, sun_left, cap = s.shade, s.lit, s.sun_left, s.cap
    mid = lerp(shade, lit, 0.5)

    def pyr(cx, bw, bh, cap_on=False):
        x, hw, ht = cx * u, bw * u / 2, bh * u
        apex = (x, base - ht)
        left_face = [(x - hw, base), apex, (x, base)]
        right_face = [(x, base - ht), (x + hw, base), (x, base)]
        # faces meet on a slightly offset ridge so the lit side is a touch wider (perspective)
        d.polygon(left_face, fill=lit if sun_left else shade)
        d.polygon(right_face, fill=shade if sun_left else lit)
        for i in range(1, 9):                         # stone courses
            f = i / 9
            yy = base - ht * f
            half = hw * (1 - f)
            d.line([(x - half, yy), (x + half, yy)], fill=mid + (70,), width=max(1, int(u * 0.35)))
        if cap_on:                                    # pale capstone (Khufu keeps a trace of casing)
            h2 = ht * 0.13
            d.polygon([(x - hw * 0.13, base - ht + h2), apex, (x + hw * 0.13, base - ht + h2)], fill=cap)

    # distant queens' pyramids, then the three great pyramids (back to front)
    for cx, bw, bh in ((718, 14, 8), (735, 14, 8), (752, 14, 8)):
        pyr(cx, bw, bh)
    pyr(560, 34, 32)                                  # Menkaure (small, left)
    pyr(612, 80, 56, cap_on=True)                     # Khufu
    pyr(690, 72, 50)                                  # Khafre (right)

    # sphinx: crouched body, raised head with nemes
    sx = 650 * u
    d.polygon([(sx - 14 * u, base), (sx - 14 * u, base - 4 * u), (sx - 7 * u, base - 5.5 * u),
               (sx + 8 * u, base - 5 * u), (sx + 14 * u, base - 3 * u), (sx + 14 * u, base)], fill=shade)
    d.ellipse([sx - 11 * u, base - 11 * u, sx - 5 * u, base - 4 * u], fill=shade)
    d.polygon([(sx - 12 * u, base - 8 * u), (sx - 14.5 * u, base - 3.5 * u), (sx - 4 * u, base - 4 * u), (sx - 4.5 * u, base - 8 * u)], fill=shade)

    # camel caravan
    for i in range(4):
        cx = (726 + i * 7) * u
        d.rectangle([cx, base - 3.2 * u, cx + 4.5 * u, base - 1.8 * u], fill=shade)           # body
        d.polygon([(cx + 4 * u, base - 2.2 * u), (cx + 5.2 * u, base - 4.8 * u), (cx + 6 * u, base - 4.4 * u), (cx + 5 * u, base - 1.8 * u)], fill=shade)  # neck
        for lx in (0.5, 1.4, 3.0, 3.9):
            d.rectangle([cx + lx * u, base - 1.8 * u, cx + (lx + 0.45) * u, base], fill=shade)

    # palms on the Nile side
    for x in (768, 777, 793, 803, 815):
        s.palm(x)


def foreground(s):
    s.water(760, bend=70, boats=((830, 4.0), (880, 3.0)))     # the Nile, with two feluccas
