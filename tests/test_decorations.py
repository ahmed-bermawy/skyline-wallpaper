"""Run with: python3 -m unittest discover tests"""
import contextlib, io, json, sys, tempfile, unittest
from datetime import datetime
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import decorations, skyline_wallpaper as app
from cities import berlin, cairo, dubai, mecca, paris, tehran
from scene import Scene
from prayer import hijri, rules_for
from words import can_draw

TZ = ZoneInfo(cairo.TZ)
RULES = rules_for(cairo)
SIZE = 480, 270

def picture(at, rules=RULES, code="en", decorated=True):
    """The wallpaper of Cairo without its random grain, so that two of them can be compared."""
    with mock.patch.object(app.Image, "effect_noise", lambda size, sigma: Image.new("L", size, 128)):
        return app.render(datetime.fromisoformat(at).replace(tzinfo=TZ), cairo.LAT, cairo.LON, *SIZE, cairo, None, code, rules, decorated)

def changed(a, b, box=None):
    return ImageChops.difference(a, b).crop(box or (0, 0, *a.size)).getbbox() is not None

class Season(unittest.TestCase):
    def test_every_day_of_the_year(self):
        found = {(m, d): decorations.season(d, m) for m in range(1, 13) for d in range(1, 31) if decorations.season(d, m)}
        eids = {(10, 1), (10, 2), (10, 3), (12, 10), (12, 11), (12, 12), (12, 13)}
        self.assertEqual({k for k, v in found.items() if v == "ramadan"}, {(9, d) for d in range(1, 31)})
        self.assertEqual({k for k, v in found.items() if v == "eid"}, eids)

    def test_none_outside_the_calendar(self):
        self.assertIsNone(decorations.season(0, 0))

    def test_lamps_only_after_sunset(self):
        self.assertEqual(decorations.lamplight(5), 0)
        self.assertEqual(decorations.lamplight(-0.5), 0)
        self.assertGreater(decorations.lamplight(-2), 0)
        self.assertEqual(decorations.lamplight(-18), 1)

class Picture(unittest.TestCase):
    def test_ramadan_and_eid_differ_from_the_plain_picture(self):
        for at in ("2027-02-15T19:00", "2027-02-15T13:00", "2027-03-10T19:00", "2027-05-17T13:00"):
            self.assertTrue(changed(picture(at), picture(at, decorated=False)), at)

    def test_lanterns_and_strings_are_both_drawn(self):
        for part in ("lantern", "string"):
            with mock.patch.object(decorations.Decorations, part, lambda *args: None):
                without = picture("2027-02-15T19:00")
            self.assertTrue(changed(picture("2027-02-15T19:00"), without), part)

    def test_the_picture_glows_only_after_sunset(self):
        for at, glows in (("2027-02-15T13:00", False), ("2027-02-15T19:00", True)):
            with mock.patch.object(decorations, "lamplight", lambda sun_alt: 0.0):
                unlit = picture(at)
            self.assertEqual(changed(picture(at), unlit), glows, at)

    def test_other_days_do_not_change(self):
        for at in ("2027-02-07T19:00", "2027-03-12T19:00", "2027-05-20T19:00"):
            self.assertFalse(changed(picture(at), picture(at, decorated=False)), at)

    def test_follows_the_users_hijri_correction(self):
        late = RULES._replace(adjust={"hijri": -1})
        self.assertEqual(hijri(datetime(2027, 2, 8, 19, tzinfo=TZ), RULES)[:2], (1, 9))
        for at, shown in (("2027-02-08T19:00", False), ("2027-02-09T19:00", True)):
            self.assertEqual(changed(picture(at, late), picture(at, late, decorated=False)), shown, at)

    @unittest.skipUnless(can_draw("ar"), "this Pillow cannot join Arabic letters")
    def test_greeting_in_the_chosen_language(self):
        for code, words in (("en", "Eid Mubarak"), ("ar", "عيد مبارك")):
            written, real = [], app.ImageDraw.ImageDraw.text
            def text(self, xy, said, *args, **kw): written.append(said); return real(self, xy, said, *args, **kw)
            with mock.patch.object(app.ImageDraw.ImageDraw, "text", text):
                picture("2027-03-09T19:00", code=code)
                self.assertIn(words, written)
                written.clear(); picture("2027-02-15T19:00", code=code)
                self.assertNotIn(words, written)

class RoomForOthers(unittest.TestCase):
    W, H = 480, 270

    def test_never_over_the_moon_or_the_middle(self):
        r = self.H * 0.034
        for kind in ("ramadan", "eid"):
            for x in range(39, 442, 15):
                for y in range(25, 130, 11):
                    moon = x - r * 1.4, y - r * 1.4, x + r * 1.4, y + r * 1.4
                    plain = Image.new("RGB", (self.W, self.H), (8, 12, 34))
                    img = plain.copy()
                    decorations.Decorations(img, -18, 0, [moon]).draw(kind)
                    disc = tuple(int(v) for v in (x - r, y - r, x + r, y + r))
                    self.assertFalse(changed(img, plain, disc), (kind, x, y))
                    self.assertFalse(changed(img, plain, (int(self.W * 0.42), 0, int(self.W * 0.58), self.H)), (kind, x, y))
                    self.assertFalse(changed(img, plain, (0, int(self.H * 0.33), self.W, self.H)), (kind, x, y))
                    self.assertTrue(changed(img, plain), (kind, x, y))

    def test_the_picture_tells_where_the_moon_is(self):
        boxes, real = [], decorations.Decorations
        def spy(img, sun_alt, day, busy): boxes.extend(busy); return real(img, sun_alt, day, busy)
        with mock.patch.object(decorations, "Decorations", spy):
            img = picture("2027-02-15T20:30")           # the moon stands high, among the lanterns on the right
        (x0, y0, x1, y1), = [[v / 2 for v in box] for box in boxes]
        self.assertGreater(x0, SIZE[0] * 0.5)
        self.assertLess(y0, SIZE[1] * 0.1)
        # its bright half is on the right
        self.assertGreater(min(img.getpixel((int((x0 + x1) / 2) + 3, int((y0 + y1) / 2)))), 200)

    def test_the_greeting_steps_aside_for_the_moon(self):
        for x in range(39, 442, 5):
            moon = x - 13, 30, x + 13, 56
            box = decorations.greeting_place(self.W, self.H, 75, 15, moon)
            self.assertFalse(decorations.overlap(box, moon), x)
            self.assertLess(abs((box[0] + box[2]) / 2 - self.W / 2), 55)
        self.assertEqual(decorations.greeting_place(self.W, self.H, 75, 15, None)[0], self.W / 2 - 37.5)

    def test_the_greeting_stays_on_a_portrait_screen(self):
        W, H, width, height = 2160, 3840, 1084, 162     # the real sizes of "Eid Mubarak" and the moon at 1080x1920
        smaller = 0
        for x in range(173, 1988, 8):
            for y in range(346, 840, 26):
                moon = x - 183, y - 183, x + 183, y + 183
                box = decorations.greeting_place(W, H, width, height, moon)
                self.assertGreaterEqual(box[0], -0.01, (x, y))
                self.assertLessEqual(box[2], W + 0.01, (x, y))
                self.assertFalse(decorations.overlap(box, moon), (x, y))
                size = (box[2] - box[0]) / width
                self.assertGreater(size, 0.8, (x, y))
                smaller += size < 0.999
        self.assertGreater(smaller, 0)

    def test_all_of_the_greeting_is_written_on_a_portrait_screen(self):
        drawn, real = [], app.ImageDraw.ImageDraw.text
        def text(self, xy, said, *args, **kw):
            if said == "Eid Mubarak": drawn.append((self.im.size, self.textbbox(xy, said, font=kw["font"], anchor=kw["anchor"])))
            return real(self, xy, said, *args, **kw)
        with mock.patch.object(app.ImageDraw.ImageDraw, "text", text):
            at = datetime(2027, 3, 9, 13, tzinfo=ZoneInfo(mecca.TZ))    # the moon stands near the middle
            app.render(at, mecca.LAT, mecca.LON, 270, 480, mecca)
        ((W, _), (x0, _, x1, _)), = drawn
        self.assertGreater(abs((x0 + x1) / 2 - W / 2), W * 0.1)     # it did step aside
        self.assertGreaterEqual(x0, 0)
        self.assertLessEqual(x1, W)

class RoomForTowers(unittest.TestCase):
    """On a screen of 32:9 the tallest towers reach up to the decorations."""
    RAMADAN, EID = "2027-02-15T19:00", "2027-05-17T13:00"

    def wide(self, city, at, decorated=True, size=(1280, 360)):
        with mock.patch.object(app.Image, "effect_noise", lambda size, sigma: Image.new("L", size, 128)):
            return app.render(datetime.fromisoformat(at).replace(tzinfo=ZoneInfo(city.TZ)), city.LAT, city.LON, *size, city, decorated=decorated)

    def covered(self, city, at):
        """Where a decoration changed the city in the upper part of the picture."""
        plain = self.wide(city, at, False)
        with mock.patch.object(city, "paint", lambda s: None): empty = self.wide(city, at, False)
        solid = lambda a, b: ImageChops.difference(a, b).crop((0, 0, 1280, 108)).convert("L").point(lambda v: 255 * (v > 8))
        return ImageChops.multiply(solid(plain, empty), solid(plain, self.wide(city, at))).getbbox()

    def test_no_decoration_covers_a_tower(self):
        for city in (mecca, tehran, berlin, dubai):
            for at in (self.RAMADAN, self.EID):
                self.assertIsNone(self.covered(city, at), (city.NAME, at))

    def test_they_would_be_covered_otherwise(self):
        with mock.patch.object(decorations, "towers", lambda *args: []):
            for city, at in ((mecca, self.RAMADAN), (tehran, self.RAMADAN), (berlin, self.EID)):
                self.assertIsNotNone(self.covered(city, at), city.NAME)

    def test_a_beam_of_light_is_no_tower(self):
        at, places = "2027-02-15T20:00", []
        with mock.patch.object(decorations.Decorations, "lantern", lambda self, x, *args: places.append(x)):
            self.wide(paris, at)
            with_beam = places[:]; places.clear()
            with mock.patch.object(Scene, "beam", lambda *args: None): self.wide(paris, at)
        self.assertEqual(with_beam, places)
        self.assertTrue(any(x > 1280 for x in places))              # on the right half too, where the beam shines

    def test_the_greeting_steps_aside_for_a_tower(self):
        W, H, tower = 1280, 360, (600, 20, 610, 108)
        box = decorations.greeting_place(W, H, 100, 20, None, [tower])
        self.assertFalse(decorations.overlap(box, tower))
        self.assertLess(abs((box[0] + box[2]) / 2 - W / 2), 25)
        moon = 611, 30, 680, 80                                     # and for a moon right beside it
        box = decorations.greeting_place(W, H, 100, 20, moon, [tower])
        self.assertFalse(decorations.overlap(box, tower) or decorations.overlap(box, moon))

    def test_the_greeting_stays_when_towers_fill_the_width(self):
        box = decorations.greeting_place(1280, 360, 100, 20, None, [(0, 0, 1280, 108)])
        self.assertEqual((box[0] + box[2]) / 2, 640)
        moon = 600, 30, 680, 80                                     # it may step aside for the moon, but never grows
        box = decorations.greeting_place(1280, 360, 100, 20, moon, [(0, 0, 1280, 108)])
        self.assertLessEqual(box[2] - box[0], 100)
        self.assertFalse(decorations.overlap(box, moon))

class Command(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for name, value in (("OUT", Path(folder.name)), ("CFG", Path(folder.name) / "config.json")):
            patch = mock.patch.object(app, name, value)
            patch.start(); self.addCleanup(patch.stop)

    def run_app(self, *words):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["x", *words]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            app.main()
        return out.getvalue()

    def test_on_and_off_are_saved(self):
        self.assertIn("are on", self.run_app("decorations"))
        self.assertIn("are off", self.run_app("decorations", "off"))
        self.assertIs(json.loads(app.CFG.read_text())["decorations"], False)
        self.assertIn("are off", self.run_app("decorations"))
        self.assertIn("are on", self.run_app("decorations", "on"))
        with self.assertRaises(SystemExit): self.run_app("decorations", "maybe")

    def test_the_picture_obeys(self):
        for state in ("off", "on"):
            self.run_app("decorations", state)
            with mock.patch.object(app, "render") as render:
                self.run_app("preview", "--city", "cairo", "--weather", "clear", "--at", "2027-02-15T19:00")
            self.assertIs(render.call_args.args[-1], state == "on")

    def test_the_live_wallpaper_obeys(self):
        for state in ("off", "on"):
            self.run_app("decorations", state)
            with mock.patch.object(app, "render") as render, mock.patch.object(app, "set_wallpaper") as shown:
                self.run_app("once", "--city", "cairo", "--weather", "clear", "--at", "2027-02-15T19:00")
            shown.assert_called_once()
            self.assertIs(render.call_args.args[-1], state == "on")

if __name__ == "__main__":
    unittest.main()
