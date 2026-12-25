"""Sun and prayer times, by the calculation method each country uses, and the Hijri date."""
import math
from collections import namedtuple
from datetime import date, datetime, timedelta, timezone

RAD = math.pi / 180
PRAYERS = ("fajr", "dhuhr", "asr", "maghrib", "isha")

# fajr, isha, maghrib: how far the sun is below the horizon, in degrees (maghrib 0: at sunset)
# wait: minutes from Maghrib to Isha, for authorities that use a fixed time instead of an angle
# add: minutes the authority adds as a precaution. Dhuhr is a minute after the sun's highest point anyway
Method = namedtuple("Method", "name fajr isha wait maghrib add", defaults=(0, 0, {}))
METHODS = {
    "egypt": Method("Egyptian General Authority of Survey", 19.5, 17.5),
    "makkah": Method("Umm al-Qura University, Makkah", 18.5, 0, 90),        # 120 minutes in Ramadan
    "mwl": Method("Muslim World League", 18, 17),
    "kuwait": Method("Kuwait", 18, 17.5),
    "qatar": Method("Qatar", 18, 0, 90),
    "dubai": Method("Dubai", 18.2, 18.2, add={"dhuhr": 3, "maghrib": 3}),
    "jordan": Method("Ministry of Awqaf, Jordan", 18, 18, add={"maghrib": 5}),
    "turkey": Method("Diyanet, Turkiye", 18, 17, add={"sunrise": -7, "dhuhr": 5, "asr": 4, "maghrib": 7}),
    "tehran": Method("Institute of Geophysics, Tehran", 17.7, 14, 0, 4.5),
    "morocco": Method("Ministry of Habous, Morocco", 19, 17, add={"dhuhr": 5, "maghrib": 5}),
    "algeria": Method("Ministry of Religious Affairs, Algeria", 18, 17),
    "tunisia": Method("Ministry of Religious Affairs, Tunisia", 18, 18),
    "karachi": Method("University of Islamic Sciences, Karachi", 18, 18),
    "singapore": Method("MUIS Singapore", 20, 18),
    "indonesia": Method("Ministry of Religious Affairs, Indonesia", 20, 18),
    "russia": Method("Spiritual Administration of Muslims of Russia", 16, 15),
    "france": Method("Muslims of France", 12, 12),
    "isna": Method("Islamic Society of North America", 15, 15),
}

# hanafi: Asr when a shadow has grown by twice the object's height instead of once
# adjust: minutes to add to a prayer; "hijri" there means days to add to the Hijri date
Rules = namedtuple("Rules", "method hanafi adjust", defaults=("mwl", False, {}))

def rules_for(city, cfg=None):
    """The user's own choices, and for the rest the method of the city's country."""
    cfg = cfg or {}
    return Rules(cfg.get("method") or getattr(city, "METHOD", "mwl"), cfg.get("asr") == "hanafi", cfg.get("adjust") or {})

# ---------- the sun ----------
def jd(dt):  # Julian date from aware datetime
    return dt.astimezone(timezone.utc).timestamp() / 86400 + 2440587.5

def sun_decl_eot(j):
    """Solar declination (deg) and equation of time (minutes), low-precision."""
    d = j - 2451545.0
    g = (357.529 + 0.98560028 * d) % 360
    q = (280.459 + 0.98564736 * d) % 360
    L = (q + 1.915 * math.sin(g * RAD) + 0.020 * math.sin(2 * g * RAD)) % 360
    e = 23.439 - 0.00000036 * d
    ra = math.degrees(math.atan2(math.cos(e * RAD) * math.sin(L * RAD), math.cos(L * RAD))) / 15 % 24
    decl = math.degrees(math.asin(math.sin(e * RAD) * math.sin(L * RAD)))
    eot = (q / 15 - ra + 12) % 24 - 12
    return decl, eot * 60

def nearest_minute(t):
    return (t + timedelta(seconds=30)).replace(second=0, microsecond=0)

def solar_events(day, lat, lon, rules=Rules()):
    """Sun/prayer times for the solar day at `lon` that contains `day`, given in day's time zone.

    A time is None where the sun does not reach that height on that day."""
    tz, method = day.tzinfo, METHODS[rules.method]
    # The date comes from the Sun, not the clock: the PC may be many time zones away from the place
    solar = day.astimezone(timezone.utc) + timedelta(hours=lon / 15)
    noon = datetime(solar.year, solar.month, solar.day, 12, tzinfo=timezone.utc) - timedelta(hours=lon / 15)
    transit = noon - timedelta(minutes=sun_decl_eot(jd(noon))[1])

    def at(height, sign):
        """When the sun stands at `height(declination)` degrees, before (-1) or after (1) noon."""
        t = transit
        for _ in range(3):                              # the sun moves on meanwhile: aim again from the time found
            decl, eot = sun_decl_eot(jd(t))
            c = (math.sin(height(decl) * RAD) - math.sin(lat * RAD) * math.sin(decl * RAD)) / (
                math.cos(lat * RAD) * math.cos(decl * RAD))
            if abs(c) > 1: return None
            t = noon + timedelta(minutes=sign * math.degrees(math.acos(c)) * 4 - eot)
        return t

    shadow = 2 if rules.hanafi else 1
    rise, sunset = at(lambda _: -0.833, -1), at(lambda _: -0.833, 1)
    asr = at(lambda decl: math.degrees(math.atan(1 / (shadow + math.tan(abs(lat - decl) * RAD)))), 1)
    if abs(lat - sun_decl_eot(jd(transit))[0]) >= 90: asr = None     # polar night: no sun, no shadow
    fajr, isha = at(lambda _: -method.fajr, -1), at(lambda _: -method.isha, 1)
    maghrib = at(lambda _: -method.maghrib, 1) if method.maghrib else sunset
    if rise and sunset:
        # Far north the twilight lasts all night in summer. Then an angle of 18 degrees stands for
        # 18/60 of the night, the "angle-based" rule; elsewhere the real twilight is shorter than that.
        night = timedelta(days=1) - (sunset - rise)
        fajr = max(filter(None, (fajr, rise - night * (method.fajr / 60))))
        isha = min(filter(None, (isha, sunset + night * (method.isha / 60))))
        maghrib = min(maghrib or isha, isha) if not method.wait else maghrib
    if method.wait:
        wait = method.wait + (30 if rules.method == "makkah" and hijri(day, rules)[1] == 9 else 0)
        isha = maghrib and maghrib + timedelta(minutes=wait)
    times = {"fajr": fajr, "sunrise": rise, "dhuhr": transit, "asr": asr, "maghrib": maghrib, "isha": isha}
    add = {k: {"dhuhr": 1, **method.add}.get(k, 0) + rules.adjust.get(k, 0) for k in times}
    times = {k: t and t + timedelta(minutes=add[k]) for k, t in times.items()}
    times.update(rise=rise, set=sunset)                 # the sun itself, for the drawing
    return {k: t and nearest_minute(t).astimezone(tz) for k, t in times.items()}

def next_prayer(now, lat, lon, rules=Rules()):
    """(prayer, time) of the first one after `now`. Yesterday counts too: in northern summers Isha falls after midnight."""
    times = []
    for d in (-1, 0, 1):
        ev = solar_events(now + timedelta(days=d), lat, lon, rules)
        times += [(ev[k], k) for k in PRAYERS if ev[k] and ev[k] > now]
    if not times: return None
    t, name = min(times)
    return name, t

# ---------- the Hijri date ----------
# Umm al-Qura calendar of 1447 to 1500: one number a year, whose bits 0 to 11 say which months have 30 days
FIRST_DAY, FIRST_YEAR = date(2025, 6, 26), 1447
LONG_MONTHS = [int(y, 16) for y in """
55d ada 6d4 6a5 b27 a4d 4ad 56d b5a 754 f49 e92 d26 a56 356 6b5 baa b92 b25 68b a9b 55a ada 5b4 da9 b52 a9a
536 276 575 af2 6d4 6a9 555 2ad 4bd 9ba 574 b69 b52 a95 52d a5d 4da ad9 6b2 e95 e2a c96 92e aad 56a d65 d4a""".split()]

def hijri(day, rules=Rules()):
    """(day, month, year) of the Hijri calendar, or (0, 0, 0) outside the years above."""
    left = (day.date() - FIRST_DAY).days + rules.adjust.get("hijri", 0)
    if left < 0: return 0, 0, 0
    for year, bits in enumerate(LONG_MONTHS, FIRST_YEAR):
        for month in range(12):
            length = 29 + (bits >> month & 1)
            if left < length: return left + 1, month + 1, year
            left -= length
    return 0, 0, 0
