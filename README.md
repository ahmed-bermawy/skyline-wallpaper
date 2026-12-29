# skyline-wallpaper

A live sky wallpaper for Linux (GNOME), with your city's skyline. The sun, moon phase,
stars and twilight colours are calculated for your city, the clouds, rain and snow follow
its present weather, and everything is redrawn every minute.
The five prayer times sit on the sun's path, with a countdown to the next one, and the Hijri date
is at the top. The wallpaper is in English or Arabic.

![Every landmark city at sunset](preview/gallery.jpg)

## The sky

![Cairo by night, with clouds, in rain and in a storm](preview/sky.jpg)

- **Stars:** the 2,851 brightest stars, plus Venus, Mars, Jupiter and Saturn, where they really
  stand above your city at that minute. The picture faces south, with east on the left;
  a moon behind you waits at the edge.
- **Weather:** real cloud cover, rain, snow, fog and thunder, with the temperature at the top.
- **Snow on the ground:** when it snows, the ground, roofs and trees turn white, more in heavy snow. It stays in the frost
  and goes when the temperature is above 0 °C.

![Moscow in heavy snow, by day and at night](preview/snow.jpg)

The weather is the only thing that uses the network. About every half hour, the wallpaper asks the
Norwegian Meteorological Institute for the forecast at your city's coordinates, rounded to
0.1 degree (about 10 km). No name, account or exact location is sent. `skyline-wallpaper weather off` stops it completely.

## Ramadan and Eid

![Cairo on a Ramadan night, and on Eid with an Arabic greeting](preview/ramadan-eid.jpg)

In Ramadan, lanterns and strings of lights hang above every city, and glow after sunset. On Eid al-Fitr
(1 to 3 Shawwal) and Eid al-Adha (10 to 13 Dhu al-Hijjah) there are flags, stars and a greeting in the wallpaper's language.
They follow the Hijri date on the wallpaper, so `skyline-wallpaper prayer hijri=-1` moves them too.
`skyline-wallpaper decorations off` removes them.

## Install

```bash
git clone https://github.com/ahmed-bermawy/skyline-wallpaper.git
cd skyline-wallpaper
./setup.sh
```

It asks for the wallpaper's language and your city, then starts now and at every login. If Pillow is missing, it
installs it with your package manager. You can delete the cloned folder
afterwards; to uninstall, clone it again.

Needs GNOME (the default on Ubuntu and Fedora), systemd and Python 3.9+.

## Cities

| | Each with its own landmarks |
|---|---|
| Egypt | Cairo, Giza, Alexandria, Marsa Matrouh, Tanta, Mansoura, Zagazig, Port Said, Luxor, Aswan |
| Arabian Peninsula | Mecca, Medina, Riyadh, Kuwait City, Manama, Doha, Abu Dhabi, Dubai, Muscat, Sanaa |
| Levant and Iraq | Jerusalem, Amman, Beirut, Damascus, Baghdad |
| Türkiye and Iran | Istanbul, Tehran |
| Morocco | Casablanca |
| Asia | Jakarta, Tokyo |
| Europe | London, Paris, Berlin, Hamburg, Oslo, Moscow |
| America | New York |

**Your city is not here?** Choose `0` in the setup and enter its coordinates: the sky is
just as exact, above a generic skyline, with times in your computer's time zone. Or [add your city](CONTRIBUTING.md). It is one
small file, and an AI assistant such as Claude can draw it for you.

## Use

```bash
skyline-wallpaper                    # change city: pick from the list
skyline-wallpaper use alexandria     # or name it directly
skyline-wallpaper times              # sun and prayer times
skyline-wallpaper cities             # list the cities
skyline-wallpaper language ar        # Arabic wallpaper; `language en` for English. The terminal stays English
skyline-wallpaper prayer             # see or change how prayer times are calculated
skyline-wallpaper notify on          # a desktop notification at each prayer time; `off` stops it
skyline-wallpaper weather off        # clear skies and no network; `on` brings it back
skyline-wallpaper decorations off    # no lanterns in Ramadan or flags on Eid; `on` brings them back
skyline-wallpaper preview --city mecca --at 2026-12-14T17:00 --out mecca.png
skyline-wallpaper preview --city london --weather rain --out rain.png
skyline-wallpaper preview --city oslo --weather heavy-snow --out snow.png    # or light-snow, snow
./setup.sh --uninstall               # remove it and restore your old wallpaper
```

Settings are in `~/.config/skyline-wallpaper/config.json`. Add `"size": "2560x1440"` to match
a larger screen, or `"interval": 300` to redraw less often.

## Prayer times

![Cairo with the wallpaper in Arabic](preview/arabic.jpg)

Each city starts with the method that is usual in its country or region:

| Method | Cities |
|---|---|
| `egypt` Egyptian General Authority of Survey | Egypt, Damascus, Beirut |
| `makkah` Umm al-Qura | Mecca, Medina, Riyadh, Manama, Muscat, Sanaa |
| `kuwait`, `qatar`, `dubai`, `jordan` | Kuwait City; Doha; Dubai and Abu Dhabi; Amman |
| `turkey`, `tehran`, `morocco`, `indonesia` | Istanbul; Tehran; Casablanca; Jakarta |
| `russia`, `france`, `isna` | Moscow; Paris; New York |
| `mwl` Muslim World League | the other cities, and your own coordinates |

`algeria`, `tunisia`, `karachi` and `singapore` are there too. Your own choice comes first:

```bash
skyline-wallpaper prayer egypt         # the Egyptian method, whatever the city
skyline-wallpaper prayer hanafi        # the later, Hanafi Asr; `standard` for the usual one
skyline-wallpaper prayer fajr=2 isha=-1    # add or take away minutes, to match your mosque
skyline-wallpaper prayer hijri=-1      # move the Hijri date by a day
skyline-wallpaper prayer fajr=0        # remove a correction
skyline-wallpaper prayer auto          # back to the city's own method; Asr and corrections stay
```

- Dhuhr is about a minute after the sun's highest point, or a few minutes where the method adds
  them (Dubai, Turkey, Morocco).
- In the far north, summer twilight can last all night. Fajr and Isha then come from a share of the
  night (the "angle-based" rule). Many mosques there use other rules.
- The Hijri date follows the Umm al-Qura calendar. Countries that sight the moon can differ by a day.

These are calculations. Where they differ from your local timetable, follow the timetable.

### Notifications

```bash
skyline-wallpaper notify on            # at Fajr, Dhuhr, Asr, Maghrib and Isha
skyline-wallpaper notify 10            # 10 minutes before each prayer instead
skyline-wallpaper notify off           # none, as after the installation
skyline-wallpaper notify               # show the present choice
```

They use the wallpaper's times and language, and make no sound of their own. A prayer that passed while the
computer slept is not announced late. They need `notify-send`. If it is missing, the command says what to install.

## Credits

- Inspired by [samakum.app](https://samakum.app).
- Weather data from [MET Norway](https://api.met.no), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
  simplified for the picture.
- Prayer methods as listed by the [Aladhan API](https://aladhan.com/calculation-methods).
- Star positions from [d3-celestial](https://github.com/ofrohn/d3-celestial) by Olaf Frohn (BSD 3-Clause, see `stars.LICENSE`).
- Planet positions from the JPL approximate orbital elements by E. M. Standish.

MIT licence.
