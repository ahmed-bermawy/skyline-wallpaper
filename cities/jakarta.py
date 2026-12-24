"""Jakarta: generic skyline for now. Landmark wanted, see CONTRIBUTING.md."""

NAME, LAT, LON, TZ = "Jakarta", -6.2088, 106.8456, "Asia/Jakarta"


def draw(s):
    s.houses(0, 1000, 5, 40, seed=7)
