"""Paris: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "Paris", 48.8566, 2.3522, "Europe/Paris"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
