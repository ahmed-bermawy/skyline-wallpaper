"""Casablanca: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "Casablanca", 33.5731, -7.5898, "Africa/Casablanca"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
