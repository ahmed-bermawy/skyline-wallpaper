# Add your city

One city is one file: `cities/<your_city>.py`. Nothing else needs to change; the setup
menu and the `cities` command find it by themselves.

## The easy way: ask Claude

Open the cloned folder in [Claude Code](https://claude.com/claude-code), or another coding
assistant, and paste this with your city filled in:

> Read CONTRIBUTING.md, scene.py, cities/cairo.py and cities/tanta.py. Then add
> **[city, country]** as a new file in cities/, showing **[its most famous landmark]**.
> Run `tools/gallery.py [city]`, look at the images it makes, and improve the drawing
> until the landmark is recognisable at sunset, by day and at night.

## By hand

```python
"""Tanta: the Mosque of Ahmad al-Badawi."""

NAME, LAT, LON, TZ = "Tanta", 30.7865, 31.0004, "Africa/Cairo"
NAME_AR, METHOD = "طنطا", "egypt"      # the Arabic name, for typing it in `use`, and the prayer method
ALIASES = ("tantah",)                  # optional other spellings, lower case

STONE = (232, 212, 178)                # the colour in full daylight


def draw(s):                           # behind the first dune
    s.minaret(612, 84, 5, color=STONE)
    s.arcade(600, 164, 22, 11, color=STONE)
    s.dome(682, 34, 14, 18, STONE, pointed=True)


def foreground(s):                     # optional: sea or river
    s.water(0, boats=((560, 3),))
```

- `METHOD` is one of the names in `METHODS` in `prayer.py`. Use `"mwl"` if your country has none.
- `x` runs from 0 to 1000 across the screen, `y` is the height above the horizon. In Cairo the
  Great Pyramid is 75 tall.
- With this short `draw(s)` style, keep the landmark between x = 480 and 860, and below about
  150. The sun rises near x = 115 and sets near x = 885.
- `scene.py` has the shapes: `block`, `dome`, `minaret`, `arcade`, `battlement`, `ball`,
  `ridge`, `houses`, `palm`, `cypress`, `water`, `glow`, and `poly` for anything else.
- Pass colours to the shapes as `color=`, or through `s.tint()`, so they follow the light.

### A full scene

`cities/cairo.py` and `cities/tanta.py` show the richer style, and new cities should use it.
Write `paint(s)` instead of `draw(s)` and fill the whole width, from the horizon (0) down to
`s.bottom`, which depends on the screen shape:

- Paint from far to near. `s.depth(0.6)` is hazy distance, `s.depth(0)` is right in front.
- Colours are the daylight ones. Shapes follow the hour by themselves; elsewhere use `s.mat(color)`.
- City: `ribs` (lines on a dome), `flats`, `skyline`, `glass`, `panes`, `solid` (any round tower, from its profile), `lamp`, `flag`, `beam` (a searchlight).
- Snow lies on the shapes by itself. For ground that you draw with `poly` or `rect`, use `s.land(color)` instead of `s.mat(color)`,
  but never for water. `s.roof(points, color)` draws a sloping roof, and `s.snowcap(x, width, y)` puts snow on any flat edge.
  Check it with `skyline-wallpaper preview --city tanta --weather heavy-snow`.
- Nature: `mountain`, `trees`, `date_palm`, `cypress_tree`, `rocks`, `gull`.
- Ground and water: `ground`, `plaza`, `crowd`, `person`, `river`, `surf`, `boat`, `dhow`, `felucca`.
- Keep boats and people away from the "Sunrise" label, near x = 85 to 147 just below the horizon.
- `s.floodlight(0.5)` lights a monument at night; `s.floodlight(0)` ends it.
- Finish with `s.dim_bottom()`, so the prayer times stay readable.

Draw from photos or your own knowledge of the place. Do not copy another artist's picture.

## Check it and send it

```bash
tools/gallery.py tanta     # writes preview/tanta-{sunset,day,night}.jpg
```

Look at all three, then open a pull request with your city file and paste the three images in
the description. Leave the images themselves out of the commit.
