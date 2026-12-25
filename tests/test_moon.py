"""Run with: python3 -m unittest discover tests"""
import sys, unittest
from datetime import datetime
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import skyline_wallpaper as app
from cities import berlin, kuwait_city, paris
from weather import EXAMPLES
from words import can_draw

WHITE = 255, 255, 255

def brightness(color):
    """Relative luminance, as in the contrast rule of WCAG."""
    r, g, b = (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (c / 255 for c in color[:3]))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    a, b = sorted((brightness(a), brightness(b)))
    return (b + 0.05) / (a + 0.05)

def picture(city, at, code="en"):
    """The wallpaper without its random grain, so that two of them can be compared."""
    with mock.patch.object(app.Image, "effect_noise", lambda size, sigma: Image.new("L", size, 128)):
        return app.render(datetime.fromisoformat(at).replace(tzinfo=ZoneInfo(city.TZ)), city.LAT, city.LON, 960, 540, city, EXAMPLES["clear"], code)

class TextOverTheMoon(unittest.TestCase):
    CASES = ((kuwait_city, "2027-02-15T19:00"),     # behind the date and the weather
             (berlin, "2027-02-15T19:00"),          # behind the time of Dhuhr
             (berlin, "2027-02-15T19:20"),          # behind it in Arabic too, where it is narrower
             (kuwait_city, "2027-03-12T15:00"))     # behind the date, by day

    def letters_and_ground(self, city, at, code):
        """The worst contrast between white letters and the moon right behind them, with and without the shade."""
        seen, real = [], app.shade_moon
        def spy(img, place, seen_part, texts):
            letters = Image.new("L", img.size, 0)
            d = ImageDraw.Draw(letters)
            for xy, text, how in texts: d.text(xy, text, fill=255, **how)
            disc = Image.new("L", img.size, 0)
            disc.paste(seen_part, place)
            letters = ImageChops.multiply(letters, disc)
            before = img.copy()
            real(img, place, seen_part, texts)
            for ground in (before, img):
                pixels = zip(ground.convert("RGB").getdata(), letters.getdata())
                seen.append(min(contrast(WHITE, color) for color in {c for c, on in pixels if on == 255}))
        with mock.patch.object(app, "shade_moon", spy): picture(city, at, code)
        return seen

    def test_easy_to_read(self):
        for city, at in self.CASES:
            for code in ("en", "ar") if can_draw("ar") else ("en",):
                if code == "ar" and (city, at) == (berlin, "2027-02-15T19:00"): continue    # does not reach the moon yet
                before, after = self.letters_and_ground(city, at, code)
                self.assertLess(before, 1.2, (city.NAME, at, code))     # the moon really is behind the text
                self.assertGreater(after, 4.5, (city.NAME, at, code))

    def shaded(self, city, at):
        """Where the shade changed the picture, and the moon's disc, both in the size it is drawn in."""
        found, real = [], app.shade_moon
        def spy(img, place, seen, texts):
            before = img.copy()
            real(img, place, seen, texts)
            whole = Image.new("L", img.size, 0)
            ImageDraw.Draw(whole).ellipse([*place, place[0] + seen.width - 1, place[1] + seen.height - 1], fill=255)
            found.extend((ImageChops.difference(before, img).convert("L").point(lambda v: 255 * (v > 0)), whole))
        with mock.patch.object(app, "shade_moon", spy): picture(city, at)
        return found

    def test_only_the_moon_is_shaded(self):
        for city, at in self.CASES:
            shade, disc = self.shaded(city, at)
            self.assertIsNotNone(shade.getbbox(), (city.NAME, at))
            self.assertIsNone(ImageChops.subtract(shade, disc).getbbox(), (city.NAME, at))

    def test_what_hides_the_moon_is_not_shaded(self):
        at = "2027-08-04T20:11"                     # the moon stands behind a mosque, next to the Maghrib label
        shade, disc = self.shaded(kuwait_city, at)
        grounds, real = [], app.Scene
        def scene(img, *args): grounds.extend((img, img.copy())); return real(img, *args)
        paint = kuwait_city.paint
        def painted(s): paint(s); grounds.append(grounds[0].copy())
        with mock.patch.object(app, "Scene", scene), mock.patch.object(kuwait_city, "paint", painted): picture(kuwait_city, at)
        city = ImageChops.difference(grounds[1], grounds[2]).convert("L").point(lambda v: 255 * (v > 0))
        self.assertIsNotNone(ImageChops.multiply(city, disc).getbbox())
        self.assertIsNone(ImageChops.multiply(city, shade).getbbox())

    @unittest.skipUnless(can_draw("ar"), "this Pillow cannot join Arabic letters")
    def test_a_beam_of_light_does_not_hide_the_moon(self):
        seen, real = [], app.shade_moon                 # the beam of the Eiffel Tower crosses the moon and the Asr label
        def spy(img, place, part, texts): seen.append(part.copy()); real(img, place, part, texts)
        with mock.patch.object(app, "shade_moon", spy):
            picture(paris, "2027-03-20T02:17", "ar")
            with mock.patch.object(app.Scene, "beam", lambda *args: None): picture(paris, "2027-03-20T02:17", "ar")
        self.assertIsNone(ImageChops.difference(*seen).getbbox())

    def test_no_shade_when_the_moon_is_elsewhere(self):
        at, calls, real = "2027-02-15T19:00", [], app.shade_moon
        def spy(*args): calls.append(args); real(*args)
        with mock.patch.object(app, "shade_moon", spy): shaded = picture(paris, at)
        with mock.patch.object(app, "shade_moon", lambda *args: None): plain = picture(paris, at)
        self.assertEqual(len(calls), 1)                 # the moon is up
        self.assertIsNone(ImageChops.difference(shaded, plain).getbbox())

if __name__ == "__main__":
    unittest.main()
