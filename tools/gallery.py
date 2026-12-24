#!/usr/bin/env python3
"""Render preview images for the README.

    tools/gallery.py              every city, plus the contact sheet preview/gallery.jpg
    tools/gallery.py cairo tanta  only these cities, as preview/<city>-{sunset,day,night}.jpg
"""
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import skyline_wallpaper as sw  # noqa: E402

def shot(city, moment="sunset", size=(1280, 720)):
    day = datetime(2026, 3, 24, 12, tzinfo=ZoneInfo(city.TZ))
    sunset = sw.solar_events(day, city.LAT, city.LON)["sunset"]
    at = {"sunset": sunset - timedelta(minutes=25), "day": day, "night": sunset + timedelta(hours=3)}[moment]
    return sw.render(at, city.LAT, city.LON, *size, city)

def main():
    out = ROOT / "preview"
    out.mkdir(exist_ok=True)
    if sys.argv[1:]:
        for name in sys.argv[1:]:
            key, city = sw.find_city(name)
            for moment in ("sunset", "day", "night"):
                shot(city, moment).save(out / f"{key}-{moment}.jpg", quality=88)
                print(out / f"{key}-{moment}.jpg")
        return
    cities = [(k, c) for k, c in sw.load_cities().items() if "Landmark wanted" not in (c.__doc__ or "")]
    cols, tw, th = 3, 640, 360
    sheet = Image.new("RGB", (cols * tw, -(-len(cities) // cols) * th))
    for i, (key, city) in enumerate(cities):
        img = shot(city)
        img.save(out / f"{key}.jpg", quality=86)
        sheet.paste(img.resize((tw, th), Image.LANCZOS), (i % cols * tw, i // cols * th))
        print(key)
    sheet.save(out / "gallery.jpg", quality=86)

if __name__ == "__main__":
    main()
