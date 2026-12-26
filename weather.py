"""The present weather at a place, from the Norwegian Meteorological Institute (MET Norway).

One small request whenever the last forecast expires, about every half hour. It carries the
coordinates rounded to 0.1 degree (some 10 km) and nothing else. Without a connection the
last forecast stays in use, as it covers more than a week.

A forecast says nothing about the past, so the snow that lies on the ground is remembered in a small file.
"""
import gzip, json, math, os, random, time, urllib.error, urllib.request
from collections import namedtuple
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

URL = "https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={}&lon={}"
AGENT = "skyline-wallpaper/1.0"
RETRY = 900                                             # seconds to leave the server alone after a failure
KEEP = 10 * 86400                                       # seconds to keep the files of a place, about as long as a forecast reaches

# cover 0..1, temp in Celsius (None: unknown), kind: "", "rain", "sleet", "snow" or "fog", amount: 0 light .. 1 heavy,
# lying: snow on the ground and roofs, 0 none .. 1 deep
Weather = namedtuple("Weather", "cover temp kind amount thunder label lying", defaults=(0.0,))

EXAMPLES = {                                            # for `preview --weather`
    "clear": Weather(0.0, None, "", 0, False, "Clear"),
    "partly": Weather(0.45, None, "", 0, False, "Partly cloudy"),
    "cloudy": Weather(1.0, None, "", 0, False, "Cloudy"),
    "rain": Weather(0.95, None, "rain", 0.6, False, "Rain"),
    "storm": Weather(1.0, None, "rain", 1.0, True, "Thunderstorm"),
    "light-snow": Weather(0.8, None, "snow", 0.2, False, "Light snow", 0.2),
    "snow": Weather(0.95, None, "snow", 0.6, False, "Snow", 0.6),
    "heavy-snow": Weather(1.0, None, "snow", 1.0, False, "Heavy snow", 1.0),
    "fog": Weather(0.9, None, "fog", 0, False, "Fog"),
}

def describe(cover, temp, symbol="", mm=0.0):
    """Weather from the numbers and the symbol code of one forecast hour."""
    name = symbol.split("_")[0]
    thunder = "thunder" in name
    kind = next((k for k in ("sleet", "snow", "rain", "fog") if k in name), "")
    amount = 0.0
    if kind in ("sleet", "snow", "rain"):
        amount = 0.2 if "light" in name else 1.0 if "heavy" in name else 0.55
        amount = max(amount, min(1.0, mm / 4))
        label = "Light " + kind if amount < 0.4 else "Heavy " + kind if amount > 0.8 else kind.capitalize()
        if thunder: label = "Thunderstorm"
        cover = max(cover, 0.6)
    elif kind == "fog": label = "Fog"
    else: label = "Clear" if cover < 0.13 else "Mostly clear" if cover < 0.35 else "Partly cloudy" if cover < 0.86 else "Cloudy"
    return Weather(cover, temp, kind, amount, thunder, label)

def at(series, when):
    """Weather at a moment, or None outside the forecast. Cloud and temperature glide between the hours."""
    t = when.timestamp()
    hours = [(datetime.fromisoformat(h["time"].replace("Z", "+00:00")).timestamp(), h["data"]) for h in series]
    if hours and hours[0][0] - 7200 < t < hours[0][0]: t = hours[0][0]          # a forecast can start a little ahead
    for (t0, a), (t1, b) in zip(hours, hours[1:]):
        if t0 <= t < t1:
            k = (t - t0) / (t1 - t0)
            now, then = a["instant"]["details"], b["instant"]["details"]
            mix = lambda key: now[key] + (then[key] - now[key]) * k
            span, length = next(((a[s], n) for s, n in (("next_1_hours", 1), ("next_6_hours", 6)) if s in a), ({}, 1))
            return describe(mix("cloud_area_fraction") / 100, mix("air_temperature"),
                            span.get("summary", {}).get("symbol_code", ""),
                            span.get("details", {}).get("precipitation_amount", 0) / length)
    return None

def number(text):
    """For JSON: refuse NaN and Infinity, which cannot be drawn."""
    value = float(text)
    if not math.isfinite(value): raise ValueError(text)
    return value

def load(path):
    try:
        saved = json.loads(path.read_text())
        return saved if isinstance(saved, dict) else {}
    except (OSError, ValueError): return {}

def refresh(path, lat, lon):
    """Forecast hours for a place: the saved ones until they expire, then new ones."""
    saved = load(path)
    if time.time() < saved.get("expires", 0): return saved.get("series", [])
    ask = urllib.request.Request(URL.format(lat, lon), headers={"User-Agent": AGENT, "Accept-Encoding": "gzip"})
    if saved.get("modified"): ask.add_header("If-Modified-Since", saved["modified"])
    until = time.time() + RETRY
    def expiry(headers):                                # a random delay, so that not everybody asks at once
        try: end = parsedate_to_datetime(headers["Expires"]).timestamp()
        except (TypeError, ValueError): end = 0
        return max(until, end) + random.uniform(0, 300)
    try:
        with urllib.request.urlopen(ask, timeout=8) as r:
            body = r.read()
            if r.headers.get("Content-Encoding") == "gzip": body = gzip.decompress(body)
            series = json.loads(body, parse_float=number, parse_int=number, parse_constant=number)["properties"]["timeseries"]
            if not at(series, datetime.now(timezone.utc)): raise ValueError("no forecast for the present")
            saved = {"series": series, "modified": r.headers.get("Last-Modified"), "expires": expiry(r.headers)}
    except urllib.error.HTTPError as e:
        saved["expires"] = expiry(e.headers) if e.code == 304 else until
    except Exception:                                   # whatever goes wrong here, the wallpaper goes on without it
        saved["expires"] = until
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")            # `times` may refresh while the wallpaper does
    tmp.write_text(json.dumps(saved))
    tmp.replace(path)
    return saved.get("series", [])

def settle(lying, w):
    """Snow on the ground after a moment of weather `w`: it grows while it snows, stays in the frost and is gone in the warmth."""
    if w.kind == "snow": return max(lying, w.amount)
    return 0.0 if w.temp is not None and w.temp > 0 else lying

def replay(lying, series, since, until):
    """Snow on the ground at `until`, from what the forecast said for the hours after `since`. Hours without a forecast: none."""
    t = since + 3600
    while t < until:
        w = at(series, datetime.fromtimestamp(t, timezone.utc))
        if not w: return 0.0
        lying = settle(lying, w)
        t += 3600
    return lying

def remembered(path):
    """(snow on the ground, when that was) as last saved, or (0, None)."""
    saved = load(path)
    try: lying, seen = float(saved["lying"]), float(saved["seen"])
    except (KeyError, TypeError, ValueError, OverflowError): return 0.0, None
    return (min(1.0, max(0.0, lying)), seen) if math.isfinite(lying) and math.isfinite(seen) else (0.0, None)

def remember(path, lying, seen):
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps({"lying": lying, "seen": seen}))
    tmp.replace(path)

def current(folder, lat, lon, when, pretend=False):
    """Weather at a place, or None when it is unknown. `pretend`: `when` is not the present, so do not remember its snow."""
    lat, lon = round(lat, 1), round(lon, 1)
    path, snow = folder / f"weather_{lat}_{lon}.json", folder / f"snow_{lat}_{lon}.json"
    now, (saved, seen) = time.time(), remembered(snow)
    lying = saved
    broken = ValueError, KeyError, TypeError, AttributeError, OverflowError, OSError
    if seen is not None:                                # the old forecast knows the hours since the last look
        try: lying = replay(lying, load(path).get("series", []), seen, now)
        except broken: lying = 0.0
        if now - seen >= 3600:                          # save it before the new forecast replaces the old one
            remember(snow, lying, now)
            saved, seen = lying, now
    series = refresh(path, lat, lon)
    for old in (*folder.glob("weather_*.json"), *folder.glob("snow_*.json")):    # places no longer in use
        if old not in (path, snow) and time.time() - old.stat().st_mtime > KEEP: old.unlink(missing_ok=True)
    try:
        w = at(series, when)
        if not w: return None
        if pretend:                                     # what will lie there then
            then = when.timestamp()
            if then > now: lying = replay(settle(lying, at(series, datetime.fromtimestamp(now, timezone.utc))), series, now, then)
            elif now - then > 3600: lying = 0.0         # long ago, only what falls at that time is known
        lying = settle(lying, w)
    except broken: return None
    if not pretend and (seen is None or lying != saved or not 0 <= now - seen < 600): remember(snow, lying, now)
    return w._replace(lying=lying)
