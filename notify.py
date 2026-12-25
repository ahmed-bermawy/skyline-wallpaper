"""Desktop notifications at prayer time, shown with notify-send."""
import json, shutil, subprocess, sys
from datetime import datetime, timedelta, timezone

from prayer import next_prayer

ON_TIME = timedelta(minutes=1)      # later than this, after sleep for example, a prayer is not announced any more
SAME = timedelta(hours=3)           # a prayer that moved by less, through a correction for example, is still the same one
MAX_LEAD = 60
PACKAGES = {"apt-get": "libnotify-bin", "dnf": "libnotify", "pacman": "libnotify", "zypper": "libnotify-tools"}

def due(now, lead, lat, lon, rules):
    """(prayer, time) to announce at `now`, `lead` minutes ahead of the prayer, or None."""
    # Shifted in UTC: adding to a local time goes wrong across a clock change
    since = (now.astimezone(timezone.utc) + timedelta(minutes=lead) - ON_TIME).astimezone(now.tzinfo)
    found = next_prayer(since, lat, lon, rules)
    if found and found[1].timestamp() <= now.timestamp() + lead * 60: return found
    return None

def message(lang, key, t, lead, place):
    """(title, text) in the wallpaper's language. `place` is empty for bare coordinates."""
    title = lang.prayers[key] + (f" {lang.left(lead)}" if lead else "")
    return title, lang.time(t) + (f"{lang.comma} {place}" if place else "")

def first_time(path, key, t, where):
    """Whether this prayer has not been announced yet at `where`, [lat, lon]. Remembers it in `path`, also for after a restart."""
    try:
        last = json.loads(path.read_text())
        if last["prayer"] == key and last["where"] == where and abs(t - datetime.fromisoformat(last["time"])) < SAME: return False
    except (OSError, ValueError, KeyError, TypeError): pass     # nothing announced yet, or an unreadable file
    path.write_text(json.dumps({"prayer": key, "time": t.isoformat(), "where": where}))
    return True

def show(title, text):
    """Show it. A computer that cannot must not stop the wallpaper."""
    try:
        subprocess.run(["notify-send", "--app-name=Skyline Wallpaper", "--", title, text],
                       check=True, timeout=10, capture_output=True, text=True)
    except (OSError, subprocess.SubprocessError) as e:
        print("cannot show the notification:", (getattr(e, "stderr", None) or str(e)).strip(), file=sys.stderr, flush=True)

def missing():
    """What to install before notifications can appear, or None if nothing is missing."""
    if shutil.which("notify-send"): return None
    package = next((f"sudo {tool} {'-S' if tool == 'pacman' else 'install'} {name}" for tool, name in PACKAGES.items() if shutil.which(tool)), None)
    return "notify-send is missing, so no notification can appear. Install it" + (f" with: {package}" if package else ": it is part of libnotify")
