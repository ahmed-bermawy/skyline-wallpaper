# Add your city

One city is one file: `cities/<your_city>.py`. Nothing else needs to change; the setup
menu and the `cities` command find it by themselves.

## The easy way: ask Claude

Open the cloned folder in [Claude Code](https://claude.com/claude-code), or another coding
assistant, and paste this with your city filled in:

> Read CONTRIBUTING.md, scene.py and two or three files in cities/. Then add
> **[city, country]** as a new file in cities/, showing **[its most famous landmark]**.
> Run `tools/gallery.py [city]`, look at the images it makes, and improve the drawing
> until the landmark is recognisable at sunset, by day and at night.

## By hand

```python
"""Tanta: the Mosque of Ahmad al-Badawi."""

NAME, LAT, LON, TZ = "Tanta", 30.7865, 31.0004, "Africa/Cairo"
ALIASES = ("tantah",)                  # optional other spellings, lower case

STONE = (232, 212, 178)                # the colour in full daylight


def draw(s):                           # behind the first dune
    s.minaret(612, 84, 5, color=STONE)
    s.arcade(600, 164, 22, 11, color=STONE)
    s.dome(682, 34, 14, 18, STONE, pointed=True)


def foreground(s):                     # optional: sea or river
    s.water(0, boats=((560, 3),))
```

- `x` runs from 0 to 1000 across the screen, `y` is the height above the horizon. The Great
  Pyramid is 56 tall.
- Keep the landmark between x = 480 and 860, and below about 150. The sun rises near
  x = 115 and sets near x = 885.
- `scene.py` has the shapes: `block`, `dome`, `minaret`, `arcade`, `battlement`, `ball`,
  `ridge`, `houses`, `palm`, `cypress`, `water`, `glow`, and `poly` for anything else.
- Pass colours to the shapes as `color=`, or through `s.tint()`, so they follow the light.

## Check it and send it

```bash
tools/gallery.py tanta     # writes preview/tanta-{sunset,day,night}.jpg
```

Look at all three, then open a pull request with your city file and paste the three images in
the description. Leave the images themselves out of the commit.
