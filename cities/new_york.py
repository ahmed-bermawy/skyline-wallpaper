"""New York: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "New York", 40.7128, -74.006, "America/New_York"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
