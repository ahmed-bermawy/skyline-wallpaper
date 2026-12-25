# skyline-wallpaper

A live sky wallpaper for Linux (GNOME), with your city's skyline. The sun, moon phase,
stars and twilight colours are calculated for your city, the clouds, rain and snow follow
its present weather, and everything is redrawn every minute.
The five prayer times sit on the sun's path, with a countdown to the next one.

![Every landmark city at sunset](preview/gallery.jpg)

## The sky

![Cairo by night, with clouds, in rain and in a storm](preview/sky.jpg)

- **Stars:** the 2,851 brightest stars, plus Venus, Mars, Jupiter and Saturn, where they really
  stand above your city at that minute. The picture faces south, with east on the left;
  a moon behind you waits at the edge.
- **Weather:** real cloud cover, rain, snow, fog and thunder, with the temperature at the top.

The weather is the only thing that uses the network. About every half hour, the wallpaper asks the
Norwegian Meteorological Institute for the forecast at your city's coordinates, rounded to
0.1 degree (about 10 km). No name, account or exact location is sent. `skyline-wallpaper weather off` stops it completely.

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
skyline-wallpaper weather off        # clear skies and no network; `on` brings it back
skyline-wallpaper preview --city mecca --at 2026-12-14T17:00 --out mecca.png
skyline-wallpaper preview --city london --weather rain --out rain.png
./setup.sh --uninstall               # remove it and restore your old wallpaper
```

Settings are in `~/.config/skyline-wallpaper/config.json`. Add `"size": "2560x1440"` to match
a larger screen, or `"interval": 300` to redraw less often.

## Prayer times

They use the Muslim World League angles (Fajr 18°, Isha 17°) and the standard (Shafi'i) Asr
everywhere. Local authorities may use another method, for example in Egypt and Saudi Arabia,
so times can differ from your mosque by several minutes, and more for Isha. Follow your local timetable.

## Credits

- Inspired by [samakum.app](https://samakum.app).
- Weather data from [MET Norway](https://api.met.no), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
  simplified for the picture.
- Star positions from [d3-celestial](https://github.com/ofrohn/d3-celestial) by Olaf Frohn (BSD 3-Clause, see `stars.LICENSE`).
- Planet positions from the JPL approximate orbital elements by E. M. Standish.

MIT licence.
