"""Run with: python3 -m unittest discover tests"""
import functools, os, subprocess, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from email.message import Message
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import skyline_wallpaper as app, weather
from cities import hamburg, moscow, oslo
from weather import EXAMPLES, Weather
from words import can_draw

NOW = datetime(2026, 1, 20, 12, tzinfo=timezone.utc)
CLEAR = EXAMPLES["clear"]

def brightness(color):
    r, g, b = (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (c / 255 for c in color[:3]))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def picture(city, wx, at="2026-01-20T12:00", code="en", size=(960, 540)):
    """The wallpaper without its random grain and falling flakes, so that only the lying snow differs."""
    tz, lat, lon = (ZoneInfo(city.TZ), city.LAT, city.LON) if city else (timezone.utc, 59.33, 18.07)
    with mock.patch.object(app.Image, "effect_noise", lambda size, sigma: Image.new("L", size, 128)), mock.patch.object(app.sky, "draw_weather"):
        return app.render(datetime.fromisoformat(at).replace(tzinfo=tz), lat, lon, *size, city, wx, code)

def changed(a, b):
    """How many pixels differ clearly."""
    return ImageChops.difference(a, b).convert("L").point(lambda v: 255 * (v > 12)).histogram()[255]

def forecast(start, *hours):
    """A forecast from (temperature, symbol) for each hour."""
    return [{"time": (start + timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "data": {"instant": {"details": {"cloud_area_fraction": 50, "air_temperature": t}},
                      "next_1_hours": {"summary": {"symbol_code": symbol}, "details": {"precipitation_amount": 0}}}}
            for i, (t, symbol) in enumerate(hours)]

class SnowIsRemembered(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def look(self, now, series, when=None, old=None, place=(59.91, 10.75)):
        """The snow on the ground at `now`, when the server sends `series` and `old` was saved before."""
        if old is not None: (self.folder / "weather_59.9_10.8.json").write_text(weather.json.dumps({"series": old, "expires": 0}))
        with mock.patch.object(weather, "refresh", lambda *a: series), mock.patch.object(weather.time, "time", now.timestamp):
            w = weather.current(self.folder, *place, when or now, pretend=bool(when))
        return w and w.lying

    def test_stays_in_the_frost_and_melts_in_the_warmth(self):
        self.assertEqual(self.look(NOW, forecast(NOW, (-3, "heavysnow"), (-3, ""))), 1.0)
        later = NOW + timedelta(minutes=30)
        for temp, lying in ((-3, 1.0), (0, 1.0), (4, 0.0), (-3, 0.0)):     # once gone, frost does not bring it back
            self.assertEqual(self.look(later, forecast(later, (temp, "clearsky_day"), (temp, "clearsky_day"))), lying, temp)
            later += timedelta(minutes=1)

    def test_light_snow_does_not_thin_deep_snow(self):
        self.look(NOW, forecast(NOW, (-3, "heavysnow"), (-3, "")))
        self.assertEqual(self.look(NOW + timedelta(minutes=5), forecast(NOW, (-3, "lightsnow"), (-3, ""))), 1.0)

    def test_white_while_it_snows_above_zero(self):
        self.assertGreater(self.look(NOW, forecast(NOW, (1, "snow"), (1, ""))), 0)

    def test_only_snow_settles(self):
        for symbol in ("rain", "sleet", "fog", "cloudy"):
            self.assertEqual(self.look(NOW, forecast(NOW, (-1, symbol), (-1, ""))), 0, symbol)

    def test_snow_that_fell_while_the_computer_slept(self):
        frost = [(-3, "clearsky_night")] * 8
        old = forecast(NOW, *frost[:3], (-3, "snow"), *frost)
        self.look(NOW, old, old=old)
        now = NOW + timedelta(hours=8)
        self.assertEqual(self.look(now, forecast(now, *frost), old=old), 0.55)

    def test_thaw_while_the_computer_slept(self):
        old = forecast(NOW, (-3, "snow"), (-3, ""), (5, ""), (5, ""), *[(-3, "")] * 8)
        self.look(NOW, old, old=old)
        now = NOW + timedelta(hours=8)
        self.assertEqual(self.look(now, forecast(now, (-3, ""), (-3, "")), old=old), 0)

    def test_forgotten_after_a_gap_without_forecast(self):
        old = forecast(NOW, (-3, "snow"), (-3, ""), (-3, ""))
        self.look(NOW, old, old=old)
        now = NOW + timedelta(days=20)
        self.assertEqual(self.look(now, forecast(now, (-3, ""), (-3, "")), old=old), 0)

    def test_a_pretended_time_is_not_remembered(self):
        series = forecast(NOW, (-3, ""), (-3, ""), (-3, "snow"), (-3, ""), (-3, ""), (-3, ""))
        self.assertEqual(self.look(NOW, series, when=NOW + timedelta(hours=4)), 0.55)
        self.assertEqual(list(self.folder.glob("snow_*")), [])

    def test_a_pretended_time_does_not_lose_the_snow(self):
        """With the real refresh(), which replaces the old forecast."""
        frost = [(-3, "clearsky_night")] * 20
        def look(now, pretend=False):
            body = weather.json.dumps({"properties": {"timeseries": forecast(now, *([(-3, "heavysnow")] if now == NOW else []), *frost)}}).encode()
            answer = mock.MagicMock(headers=Message())
            answer.__enter__.return_value, answer.__exit__.return_value = answer, False
            answer.read.return_value = body
            with mock.patch.object(weather.urllib.request, "urlopen", return_value=answer), mock.patch.object(weather.time, "time", now.timestamp), \
                 mock.patch.object(weather, "datetime", mock.Mock(wraps=datetime, now=lambda tz: now)):
                return weather.current(self.folder, 59.91, 10.75, now + timedelta(hours=2 * pretend), pretend=pretend).lying
        self.assertEqual(look(NOW), 1.0)
        later = NOW + timedelta(hours=8)
        self.assertEqual(look(later, pretend=True), 1.0)
        self.assertEqual(look(later + timedelta(minutes=1)), 1.0)

    def test_a_pretended_present_or_recent_past_shows_the_snow(self):
        old = forecast(NOW, (-3, "heavysnow"), *[(-3, "clearsky_day")] * 4)
        self.look(NOW, old, old=old)
        now = NOW + timedelta(minutes=90)
        for minutes, lying in ((0, 1.0), (1, 1.0), (59, 1.0), (80, 0.0)):      # nobody knows what lay there long ago
            series = forecast(NOW, *[(-3, "clearsky_day")] * 4)
            self.assertEqual(self.look(now, series, when=now - timedelta(minutes=minutes)), lying, minutes)
        thaw = forecast(NOW, *[(3, "clearsky_day")] * 4)
        self.assertEqual(self.look(now, thaw, when=now - timedelta(minutes=1)), 0)

    def leave(self, gap):
        """Snow in Oslo, then a look at Moscow after `gap`. Returns the time of that look and the forecast for Oslo."""
        frost = forecast(NOW, (-3, "heavysnow"), *[(-3, "clearsky_day")] * 300)
        self.look(NOW, frost, old=frost)
        for file in self.folder.iterdir(): os.utime(file, (NOW.timestamp(),) * 2)
        now = NOW + gap
        self.look(now, forecast(now, (5, ""), (5, "")), place=(55.75, 37.62))
        return now, frost

    def test_a_look_at_another_city_does_not_forget_the_snow(self):
        now, frost = self.leave(timedelta(hours=30))
        self.assertEqual(self.look(now + timedelta(minutes=1), frost), 1.0)

    def test_places_long_out_of_use_are_cleaned_up(self):
        self.leave(timedelta(days=12))
        self.assertEqual(list(self.folder.glob("*_59.9_10.8.json")), [])

    def test_a_broken_file_is_no_snow(self):
        for text in ("", "[]", "{}", '{"lying": "x", "seen": 1}', '{"lying": NaN, "seen": 1}', '{"lying": null, "seen": null}',
                     '{"lying": 1, "seen": -1e300}', '{"lying": 1, "seen": 1' + "0" * 400 + "}"):
            (self.folder / "snow_59.9_10.8.json").write_text(text)
            self.assertEqual(self.look(NOW, forecast(NOW, (-3, ""), (-3, ""))), 0, text)

class SnowInThePicture(unittest.TestCase):
    def test_more_snow_covers_more(self):
        for city in (oslo, moscow, None):
            bare, light, heavy = (picture(city, CLEAR._replace(lying=n)) for n in (0, 0.2, 1))
            self.assertGreater(changed(bare, light), 2000)
            total = lambda img: sum(v * n for v, n in enumerate(ImageChops.difference(bare, img).convert("L").histogram()))
            self.assertGreater(total(heavy), 1.3 * total(light))

    def test_water_stays_free(self):
        bare, snowy = (picture(hamburg, CLEAR._replace(lying=n)) for n in (0, 1))
        water = 0, int(540 * 0.86), 960, 540                # below the reflections of the bank
        lighter = ImageChops.subtract(snowy.crop(water), bare.crop(water)).convert("L")     # texts may get a darker shade
        self.assertLess(lighter.getextrema()[1], 12)

    def test_dim_and_bluish_at_night(self):
        seen = []
        real = app.Scene.white
        def spy(scene):
            seen.append(real(scene))
            return seen[-1]
        with mock.patch.object(app.Scene, "white", spy): picture(moscow, EXAMPLES["heavy-snow"], "2026-01-20T22:00")
        for r, g, b in seen:
            self.assertGreater(b, r)
            self.assertLess(max(r, g, b), 140)

    def test_white_in_the_winter_sun(self):
        """Not the colour of sand, even in the far north where the sun stays low."""
        seen, real = [], app.Scene.white
        def spy(scene):
            if scene.haze < 0.1: seen.append(real(scene))
            return real(scene)
        for city in (oslo, moscow, None):
            with mock.patch.object(app.Scene, "white", spy): picture(city, CLEAR._replace(lying=1))
        for color in seen:
            self.assertLess(max(color) - min(color), 16)
            self.assertGreater(min(color), 190)

class Uninstall(unittest.TestCase):
    def test_leaves_no_cache(self):
        with tempfile.TemporaryDirectory() as home:
            home = Path(home)
            tools, cache = home / "tools", home / "cache/skyline-wallpaper"
            tools.mkdir(), cache.mkdir(parents=True)
            for name in ("systemctl", "gsettings"):     # never touch the real desktop
                (tools / name).write_text("#!/bin/sh\n")
                (tools / name).chmod(0o755)
            for name in ("weather_59.9_10.8.json", "snow_59.9_10.8.json", "snow_59.9_10.8.7.tmp"): (cache / name).touch()
            env = {"HOME": str(home), "PATH": f"{tools}:{os.environ['PATH']}", "XDG_CACHE_HOME": str(home / "cache"),
                   "XDG_CONFIG_HOME": str(home / "config"), "XDG_DATA_HOME": str(home / "data")}
            subprocess.run(["bash", str(Path(app.__file__).with_name("setup.sh")), "--uninstall"], env=env, check=True, capture_output=True)
            self.assertFalse(cache.exists())

class TextOnSnow(unittest.TestCase):
    def worst(self, city, code, wx):
        """The least contrast between white letters and the middle of what is behind each text."""
        found, real = [], app.shade_snow
        def spy(img, texts, land=None, **more):
            real(img, texts, land, **more)
            for xy, text, how in texts:
                letters = Image.new("L", img.size, 0)
                ImageDraw.Draw(letters).text(xy, text, fill=255, **how)
                if land: letters = ImageChops.multiply(letters, land)      # under a blue sky, only the snow counts
                box = letters.getbbox()
                if not box: continue
                pixels = zip(img.crop(box).getdata(), letters.crop(box).getdata())
                behind = sorted(brightness(c) for c, on in pixels if on > 150)
                if not behind: continue
                found.append((1.05 / (behind[int(len(behind) * 0.95)] + 0.05), text))
        with mock.patch.object(app, "shade_snow", spy): picture(city, wx, code=code, size=(640, 360))
        return min(found)

    def test_easy_to_read_in_every_city(self):
        for name, city in [*app.load_cities().items(), ("coordinates", None)]:
            for code in ("en", "ar") if can_draw("ar") else ("en",):
                for wx in (EXAMPLES["heavy-snow"], CLEAR._replace(lying=1)):
                    if code == "ar" and wx.kind != "snow": continue
                    with self.subTest(city=name, code=code, weather=wx.label): self.assertGreaterEqual(self.worst(city, code, wx)[0], 4.5)

class Countdown(unittest.TestCase):
    def contrast(self, city, wx, at="2026-01-20T12:00"):
        """The contrast between the countdown as it is drawn, in its own see-through colour, and what is behind it."""
        found, real = [], ImageDraw.ImageDraw.text
        @functools.wraps(real)
        def spy(draw, xy, text, *args, **how):
            if draw.mode != "RGBA" or not text.startswith("in "): return real(draw, xy, text, *args, **how)
            img = draw._image
            letters = Image.new("L", img.size, 0)
            real(ImageDraw.Draw(letters), xy, text, fill=255, font=how["font"], anchor=how["anchor"])
            box = letters.getbbox()
            *ink, alpha = how["fill"]
            ratios = []
            for ground, on in zip(img.crop(box).getdata(), letters.crop(box).getdata()):
                if on <= 150: continue
                drawn = [g + (i - g) * alpha / 255 for g, i in zip(ground, ink)]
                dark, light = sorted((brightness(ground), brightness(drawn)))
                ratios.append((light + 0.05) / (dark + 0.05))
            found.append(sorted(ratios)[len(ratios) // 20])     # leave out a few odd pixels
            real(draw, xy, text, *args, **how)
        with mock.patch.object(ImageDraw.ImageDraw, "text", spy): picture(city, wx, at, size=(640, 360))
        self.assertEqual(len(found), 1)
        return found[0]

    def test_easy_to_read_in_every_city(self):
        for name, city in [*app.load_cities().items(), ("coordinates", None)]:
            for wx in (CLEAR, CLEAR._replace(lying=1), EXAMPLES["heavy-snow"]):
                with self.subTest(city=name, weather=wx.label, lying=wx.lying): self.assertGreaterEqual(self.contrast(city, wx), 4.5)

if __name__ == "__main__":
    unittest.main()
