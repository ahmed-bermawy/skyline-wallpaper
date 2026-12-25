#!/usr/bin/env bash
# Install skyline-wallpaper for the current user.
#   ./setup.sh                          asks for your city, and the first time for the language
#   ./setup.sh --city cairo             no questions
#   ./setup.sh --city cairo --language ar
#   ./setup.sh --lat 30.79 --lon 31.0   any place on Earth, with a generic skyline
#   ./setup.sh --uninstall              remove it and restore your old wallpaper
set -euo pipefail

APP=skyline-wallpaper
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/$APP"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}/$APP"
CACHE="${XDG_CACHE_HOME:-$HOME/.cache}/$APP"
UNIT="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user/$APP.service"
BIN="$HOME/.local/bin/$APP"
BG=org.gnome.desktop.background

# Installing copies files over; from inside the install folder that would destroy the originals.
if [[ $SRC -ef $DEST ]]; then
    echo "error: this clone sits in the install folder $DEST. Move it somewhere else and run setup again." >&2
    exit 1
fi

say() { printf '\033[1m%s\033[0m\n' "$*"; }
die() { printf 'error: %s\n' "$*" >&2; exit 1; }

uninstall() {
    local restored=""
    systemctl --user disable --now "$APP" 2>/dev/null || true
    if [[ -f "$CONF/previous-wallpaper" ]]; then
        while IFS=$'\t' read -r key value; do
            gsettings set "$BG" "$key" "$value" || true
        done < "$CONF/previous-wallpaper"
        restored=" Your previous wallpaper is back."
    fi
    rm -f "$UNIT" "$BIN" "$CONF/config.json" "$CONF/previous-wallpaper" "$CACHE"/sky-*.png "$CACHE"/{weather,snow}_*.{json,tmp} "$CACHE"/{preview.png,announced.json}
    rm -rf "$DEST/cities" "$DEST/__pycache__"
    rm -f "$DEST/skyline_wallpaper.py" "$DEST"/{scene,sky,weather,prayer,words,notify,decorations}.py "$DEST"/stars.{csv,LICENSE}
    rmdir "$DEST" "$CONF" "$CACHE" 2>/dev/null || true
    systemctl --user daemon-reload || true
    say "Removed.$restored"
    exit 0
}

CHOICE=() SPEAK=() LAT="" LON=""
while (($#)); do
    case "$1" in
        --city) CHOICE=("${2:?--city needs a name}"); shift 2 ;;
        --language) SPEAK=(--language "${2:?--language needs en or ar}"); shift 2 ;;
        --lat) LAT="${2:?--lat needs a number}"; shift 2 ;;
        --lon) LON="${2:?--lon needs a number}"; shift 2 ;;
        --uninstall) uninstall ;;
        -h|--help) sed -n '2,7s/^# \{0,1\}//p' "$0"; exit 0 ;;
        *) die "unknown option $1 (try --help)" ;;
    esac
done
if [[ -n "$LAT$LON" ]]; then
    SPEAK+=("--lat=${LAT:?--lat is missing}" "--lon=${LON:?--lon is missing}")
fi

# ---- requirements ----
[[ $EUID -ne 0 ]] || die "run this as your normal user, not with sudo"
command -v systemctl >/dev/null || die "systemd is required"
command -v gsettings >/dev/null || die "gsettings was not found: only GNOME desktops are supported"
gsettings get "$BG" picture-uri >/dev/null 2>&1 || die "no GNOME background settings found: only GNOME desktops are supported"
PY=/usr/bin/python3                       # the system Python, which is where distro packages of Pillow go
[[ -x $PY ]] || PY="$(command -v python3)" || die "python3 is required"
"$PY" -c 'import sys; sys.exit(sys.version_info < (3, 9))' || die "Python 3.9 or newer is required"

if ! "$PY" -c 'from PIL import Image' 2>/dev/null; then
    if command -v apt-get >/dev/null; then install=(sudo apt-get install -y python3-pil)
    elif command -v dnf >/dev/null; then install=(sudo dnf install -y python3-pillow)
    elif command -v pacman >/dev/null; then install=(sudo pacman -S --needed --noconfirm python-pillow)
    elif command -v zypper >/dev/null; then install=(sudo zypper install -y python3-Pillow)
    else die "please install Pillow for $PY, then run this again"; fi
    say "Pillow (the Python imaging library) is missing. Installing it with: ${install[*]}"
    "${install[@]}"
fi
export PYTHONDONTWRITEBYTECODE=1

# ---- which city? (asks with a menu when none was given) ----
"$PY" "$SRC/skyline_wallpaper.py" use "${CHOICE[@]}" "${SPEAK[@]}"

# ---- install ----
if [[ ! -f "$CONF/previous-wallpaper" ]]; then       # remembered once, for --uninstall
    for key in picture-uri picture-uri-dark picture-options; do
        value="$(gsettings get "$BG" "$key" 2>/dev/null)" && printf '%s\t%s\n' "$key" "$value"
    done > "$CONF/previous-wallpaper" || true
fi
mkdir -p "$DEST/cities" "$(dirname "$BIN")" "$(dirname "$UNIT")"
rm -f "$DEST"/cities/*.py
install -m 644 "$SRC"/{scene,sky,weather,prayer,words,notify,decorations}.py "$SRC"/stars.{csv,LICENSE} "$DEST/"
install -m 755 "$SRC/skyline_wallpaper.py" "$DEST/"
install -m 644 "$SRC"/cities/*.py "$DEST/cities/"
printf '#!/bin/sh\nexec "%s" "%s/skyline_wallpaper.py" "$@"\n' "$PY" "$DEST" > "$BIN"
chmod 755 "$BIN"
cat > "$UNIT" <<UNIT_END
[Unit]
Description=Live sky wallpaper with your city's skyline
PartOf=graphical-session.target
After=graphical-session.target

[Service]
ExecStart="$PY" "$DEST/skyline_wallpaper.py" run
Restart=on-failure
RestartSec=10
Nice=10

[Install]
WantedBy=graphical-session.target
UNIT_END
systemctl --user daemon-reload
systemctl --user enable --quiet "$APP" || die "could not enable the $APP service"
systemctl --user restart "$APP" || die "could not start the $APP service"

say "Done. Your wallpaper now follows the real sky and starts by itself when you log in."
echo "  change city:  $APP     (pick from the list)"
echo "  prayer times: $APP times"
echo "  notify:       $APP notify on     (at each prayer time; off until you turn it on)"
echo "  decorations:  $APP decorations off     (no lanterns in Ramadan or flags on Eid)"
echo "  language:     $APP language     (of the wallpaper: English or Arabic)"
echo "  remove:       ./setup.sh --uninstall"
case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "  note: ~/.local/bin is not on your PATH yet; log out and in, or use $BIN" ;; esac
