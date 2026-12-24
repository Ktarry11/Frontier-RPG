"""The Storykeeper's reading house, the same one in each capital (Kyle, 24 Dec 2026: "Let's give him a building he stands next to as well", "he will only ever be in
capital cities. Org, UC, Aurelion").

HOUSES is {map: (left tile, the row its steps are on)}. It's put up after the maps are built, like the dungeons' furniture (world/dungeon_dressing.py), so no city's
own builder has to know about it. tools/place_storykeeper.py stands him by the door.
"""
ART = "assets/buildings/reading_house.png"
WIDE, TALL, DEEP = 7, 13, 4
HOUSES = {"Orgrimmar": (68, 81), "Undercity": (85, 84), "Aurelion": (160, 202)}


def by_the_door(name):
    """Where he stands: just to the right of the steps, in front of the wall."""
    x, y = HOUSES[name]
    return x + WIDE, y + 1


def put_up(zones):
    for name, (x, y) in HOUSES.items():
        zone = zones.get(name)
        if zone is None or getattr(zone, "_reading_house", False):
            continue
        zone.add_landmark(ART, x, y - TALL + 1, WIDE, TALL, solid=False)
        for row in range(y - DEEP + 1, y + 1):
            for col in range(x, x + WIDE):
                if row == y and x + 2 <= col <= x + 4:          # the steps
                    continue
                zone.collision_layer[row][col] = "landmark"
        zone._reading_house = True
