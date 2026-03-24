"""
European Cities Graph Data
--------------------------
Contains city coordinates (approximate lat/lon) and road connections
with realistic distances in kilometers between major European cities.
"""

# City positions (longitude, latitude) for plotting on a 2D map
CITY_POSITIONS = {
    "Lisbon":       (-9.14, 38.74),
    "Madrid":       (-3.70, 40.42),
    "Barcelona":    (2.17, 41.39),
    "Paris":        (2.35, 48.86),
    "London":       (-0.12, 51.51),
    "Brussels":     (4.35, 50.85),
    "Amsterdam":    (4.90, 52.37),
    "Berlin":       (13.40, 52.52),
    "Prague":       (14.42, 50.08),
    "Vienna":       (16.37, 48.21),
    "Zurich":       (8.54, 47.38),
    "Milan":        (9.19, 45.46),
    "Rome":         (12.50, 41.90),
    "Munich":       (11.58, 48.14),
    "Warsaw":       (21.01, 52.23),
    "Budapest":     (19.04, 47.50),
    "Copenhagen":   (12.57, 55.68),
    "Stockholm":    (18.07, 59.33),
}

# Edges: (city_a, city_b, distance_km)
# Distances are approximate real driving/rail distances
CONNECTIONS = [
    ("Lisbon", "Madrid", 623),
    ("Madrid", "Barcelona", 621),
    ("Madrid", "Paris", 1271),
    ("Barcelona", "Paris", 1037),
    ("Barcelona", "Milan", 1015),
    ("Paris", "London", 461),
    ("Paris", "Brussels", 307),
    ("Paris", "Zurich", 607),
    ("London", "Brussels", 370),
    ("London", "Amsterdam", 540),
    ("Brussels", "Amsterdam", 209),
    ("Brussels", "Paris", 307),
    ("Amsterdam", "Berlin", 661),
    ("Amsterdam", "Copenhagen", 904),
    ("Berlin", "Prague", 349),
    ("Berlin", "Warsaw", 573),
    ("Berlin", "Copenhagen", 743),
    ("Berlin", "Munich", 585),
    ("Prague", "Vienna", 333),
    ("Prague", "Munich", 381),
    ("Vienna", "Budapest", 243),
    ("Vienna", "Munich", 402),
    ("Vienna", "Milan", 845),
    ("Vienna", "Zurich", 756),
    ("Zurich", "Milan", 295),
    ("Zurich", "Munich", 315),
    ("Zurich", "Paris", 607),
    ("Milan", "Rome", 572),
    ("Munich", "Milan", 587),
    ("Munich", "Prague", 381),
    ("Warsaw", "Budapest", 879),
    ("Copenhagen", "Stockholm", 657),
    ("Budapest", "Rome", 1137),
    ("Budapest", "Prague", 525),
]


def build_adjacency_list():
    """Build an adjacency list representation of the graph."""
    graph = {city: [] for city in CITY_POSITIONS}
    for city_a, city_b, distance in CONNECTIONS:
        graph[city_a].append((city_b, distance))
        graph[city_b].append((city_a, distance))
    return graph
