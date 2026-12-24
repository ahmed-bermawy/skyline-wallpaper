"""Tokyo: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "Tokyo", 35.6762, 139.6503, "Asia/Tokyo"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
