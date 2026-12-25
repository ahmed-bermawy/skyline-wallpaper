"""Run with: python3 -m unittest discover tests"""
import contextlib, io, json, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import notify, skyline_wallpaper as app
from cities import cairo, new_york
from prayer import PRAYERS, Rules, rules_for, solar_events
from words import LANGUAGES

TZ = ZoneInfo(cairo.TZ)
DAY = datetime(2026, 12, 14, 12, tzinfo=TZ)
RULES = rules_for(cairo)
TIMES = solar_events(DAY, cairo.LAT, cairo.LON, RULES)

def due(now, lead=0, rules=RULES):
    return notify.due(now, lead, cairo.LAT, cairo.LON, rules)

class Due(unittest.TestCase):
    def test_each_prayer_at_its_time_and_not_a_second_early(self):
        for key in PRAYERS:
            self.assertEqual(due(TIMES[key]), (key, TIMES[key]))
            self.assertIsNone(due(TIMES[key] - timedelta(seconds=1)))

    def test_not_late(self):
        self.assertIsNotNone(due(TIMES["dhuhr"] + timedelta(seconds=59)))
        self.assertIsNone(due(TIMES["dhuhr"] + timedelta(seconds=60)))
        self.assertIsNone(due(TIMES["dhuhr"] + timedelta(hours=1)))

    def test_sunrise_has_none(self):
        self.assertIsNone(due(TIMES["sunrise"]))

    def test_ahead_of_time(self):
        self.assertEqual(due(TIMES["asr"] - timedelta(minutes=10), 10), ("asr", TIMES["asr"]))
        self.assertIsNone(due(TIMES["asr"], 10))

    def test_follows_the_users_corrections(self):
        rules = RULES._replace(adjust={"fajr": 2})
        self.assertIsNone(due(TIMES["fajr"], rules=rules))
        self.assertEqual(due(TIMES["fajr"] + timedelta(minutes=2), rules=rules)[0], "fajr")

    def test_same_times_as_the_wallpaper_across_a_clock_change(self):
        tz, rules = ZoneInfo(new_york.TZ), Rules("isna")
        for day in (datetime(2026, 3, 8, 12, tzinfo=tz), datetime(2026, 11, 1, 12, tzinfo=tz)):
            for key in PRAYERS:
                t = solar_events(day, new_york.LAT, new_york.LON, rules)[key]
                now = (t.astimezone(timezone.utc) - timedelta(minutes=60)).astimezone(tz)
                self.assertEqual(notify.due(now, 60, new_york.LAT, new_york.LON, rules), (key, t))

class Message(unittest.TestCase):
    def test_english(self):
        t = DAY.replace(hour=17, minute=2)
        self.assertEqual(notify.message(LANGUAGES["en"], "maghrib", t, 0, "Cairo"), ("Maghrib", "5:02 PM, Cairo"))
        self.assertEqual(notify.message(LANGUAGES["en"], "asr", t, 10, None), ("Asr in 10 min", "5:02 PM"))

    def test_arabic(self):
        t = DAY.replace(hour=17, minute=2)
        self.assertEqual(notify.message(LANGUAGES["ar"], "maghrib", t, 0, "القاهرة"), ("المغرب", "٥:٠٢ م، القاهرة"))

class Service(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for name, value in (("OUT", self.folder), ("CFG", self.folder / "config.json")):
            patch = mock.patch.object(app, name, value)
            patch.start(); self.addCleanup(patch.stop)

    def announce_at(self, now, code="en", lead=0):
        with mock.patch.object(app, "datetime", wraps=datetime) as clock, mock.patch.object(notify, "show") as show:
            clock.now.return_value = now.astimezone(timezone.utc)
            app.announce({"notify": lead}, cairo.LAT, cairo.LON, cairo, TZ, LANGUAGES[code], RULES)
        return [c.args for c in show.call_args_list]

    def test_once_also_after_a_restart(self):
        self.assertEqual(len(self.announce_at(TIMES["maghrib"])), 1)
        self.assertEqual(self.announce_at(TIMES["maghrib"] + timedelta(seconds=30)), [])
        self.assertEqual(len(self.announce_at(TIMES["isha"])), 1)

    def test_the_same_prayer_again_the_next_day(self):
        tomorrow = solar_events(DAY + timedelta(days=1), cairo.LAT, cairo.LON, RULES)
        self.assertEqual(len(self.announce_at(TIMES["fajr"])), 1)
        self.assertEqual(len(self.announce_at(tomorrow["fajr"])), 1)

    def test_another_city_is_announced_too(self):
        self.assertTrue(notify.first_time(app.OUT / "announced.json", "dhuhr", TIMES["dhuhr"], [30.0, 31.2]))
        self.assertTrue(notify.first_time(app.OUT / "announced.json", "dhuhr", TIMES["dhuhr"] + timedelta(hours=2), [51.5, -0.1]))
        self.assertFalse(notify.first_time(app.OUT / "announced.json", "dhuhr", TIMES["dhuhr"] + timedelta(hours=2), [51.5, -0.1]))

    def test_refuses_another_city(self):
        with mock.patch.object(sys, "argv", ["x", "notify", "on", "--city", "mecca"]), contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit): app.main()
        self.assertFalse(app.CFG.exists())

    def test_a_damaged_memory_is_replaced(self):
        for damage in ("", "[]", "{}", '{"prayer": "maghrib", "time": 5}'):
            (self.folder / "announced.json").write_text(damage)
            self.assertEqual(len(self.announce_at(TIMES["maghrib"])), 1)

    def test_city_in_arabic(self):
        (title, text), = self.announce_at(TIMES["maghrib"], "ar")
        self.assertEqual(title, "المغرب")
        self.assertIn(cairo.NAME_AR, text)

    def test_off(self):
        self.assertEqual(self.announce_at(TIMES["maghrib"], lead=None), [])

    def test_checked_during_a_long_wait(self):
        clock, checks = iter(range(1000)), []
        with mock.patch.object(app.time, "monotonic", lambda: next(clock)), mock.patch.object(app.time, "sleep"):
            app.wait_for_redraw(900, app.cfg_stamp(), lambda: checks.append(1))
        self.assertGreater(len(checks), 890)

    def command(self, *words, program="/usr/bin/notify-send"):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(notify.shutil, "which", lambda name: program if name == "notify-send" else name == "apt-get"):
            app.choose_notify(words)
        return out.getvalue()

    def test_command(self):
        self.assertIn("off", self.command())
        self.assertIn("at each prayer time", self.command("on"))
        self.assertIn("10 min before", self.command("10"))
        self.assertIn("10 min before", self.command())
        self.assertIn("off", self.command("off"))
        for wrong in ("61", "-5", "soon"):
            with self.assertRaises(SystemExit): self.command(wrong)

    def test_true_and_false_written_by_hand(self):
        for value, answer, shown in ((False, "off", 0), (True, "at each prayer time", 1)):
            app.CFG.write_text(json.dumps({"notify": value}))
            self.assertIn(answer, self.command())
            self.assertEqual(len(self.announce_at(TIMES["maghrib"], lead=value)), shown)

    def test_says_what_to_install(self):
        self.assertIn("libnotify-bin", self.command("on", program=None))
        self.assertEqual(json.loads(app.CFG.read_text())["notify"], 0)

    def test_a_failing_program_does_not_stop_the_wallpaper(self):
        for error in (FileNotFoundError("notify-send"), notify.subprocess.TimeoutExpired("notify-send", 10),
                      notify.subprocess.CalledProcessError(1, "notify-send", stderr="no server")):
            with mock.patch.object(notify.subprocess, "run", side_effect=error), contextlib.redirect_stderr(io.StringIO()) as err:
                notify.show("Maghrib", "5:02 PM")
            self.assertIn("cannot show", err.getvalue())

if __name__ == "__main__":
    unittest.main()
