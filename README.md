# skyline-wallpaper

A live sky wallpaper for Linux (GNOME), with your city's skyline. The sun, moon phase
and twilight colours are calculated for your city and redrawn every minute.
The five prayer times sit on the sun's path, with a countdown to the next one.

![Every landmark city at sunset](preview/gallery.jpg)

## Install

```bash
git clone https://github.com/ahmed-bermawy/skyline-wallpaper.git
cd skyline-wallpaper
./setup.sh
```

It asks for your city, then starts now and at every login. If Pillow is missing, it
installs it with your package manager. You can delete the cloned folder
afterwards; to uninstall, clone it again.

Needs GNOME (the default on Ubuntu and Fedora), systemd and Python 3.9+.
Once installed it makes no network requests.

## Cities

| | Each with its own landmarks |
|---|---|
| Egypt | Cairo, Giza, Alexandria, Tanta, Mansoura, Port Said, Luxor, Aswan |
| Arabian Peninsula | Mecca, Medina, Riyadh, Kuwait City, Manama, Doha, Abu Dhabi, Dubai, Muscat, Sanaa |
| Levant and Iraq | Jerusalem, Amman, Beirut, Damascus, Baghdad |
| Türkiye and Iran | Istanbul, Tehran |
| Morocco | Casablanca |
| Asia | Jakarta, Tokyo |
| Europe and America | London, Paris, New York |

**Your city is not here?** Choose `0` in the setup and enter its coordinates: the sky is
just as exact, above a generic skyline, with times in your computer's time zone. Or [add your city](CONTRIBUTING.md). It is one
small file, and an AI assistant such as Claude can draw it for you.

## Use

```bash
skyline-wallpaper                    # change city: pick from the list
skyline-wallpaper use alexandria     # or name it directly
skyline-wallpaper times              # sun and prayer times
skyline-wallpaper cities             # list the cities
skyline-wallpaper preview --city mecca --at 2026-12-14T17:00 --out mecca.png
./setup.sh --uninstall               # remove it and restore your old wallpaper
```

Settings are in `~/.config/skyline-wallpaper/config.json`. Add `"size": "2560x1440"` to match
a larger screen, or `"interval": 300` to redraw less often.

## Prayer times

They use the Muslim World League angles (Fajr 18°, Isha 17°) and the standard (Shafi'i) Asr
everywhere. Local authorities may use another method, for example in Egypt and Saudi Arabia,
so times can differ from your mosque by several minutes, and more for Isha. Follow your local timetable.

## Credits

Inspired by [samakum.app](https://samakum.app). MIT licence.
