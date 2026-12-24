"""London: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "London", 51.5072, -0.1276, "Europe/London"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
