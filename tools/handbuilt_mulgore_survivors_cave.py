"""
Hand-built the Survivors' Cave (90x80), under Narache's Southern Shelf (docs/mulgore_act3_plan.md, The five survivors).

Kyle, 5 Dec 2026: five Earthborn who arrived in the Integration with no idea what was going on, "murdered non stop and
revived and went kind of batshit crazy". "These 5 must be batshit. thats important, there will be canabalism
strongly....suggested", "but not outright stated". Nothing lives here but the five. No fights, no services, no
respawn: a safe map (its encounter row in tools/build_narache_creatures.py is marked safe).

THE GULLET. Not a blob (Kyle: "You default to blobs"): one throat in from the door, swallowing down to the hearth, and
the pockets the five have made their own off it.

    The Throat ........ in from the door (45,77), north to the hearth. Joel's corner is off it, near the way out.
    The Hearth ........ the fire in the middle. The cookfire with no animals anywhere near.
    Ruth's Wall ....... the west pocket: the tally wall, in two columns, and the register stone.
    Noor's Ward ....... the east pocket: where she dresses wounds that close on their own.
    The Chapel ........ the north-west pocket: Augie's grace, said at every meal, by name.
    The Larder ........ the deepest pocket, north past the fire, narrow: the bones, sorted by who they belonged to.
    The Edge .......... the long tunnel north-east that Dev is mapping. It goes nowhere.

The dressing is the suggestion. Nothing in it is gore; all of it is wrong.

HARD CONTRACT (world/portal_manager.py): (45,77) <-> Narache (66,166)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

MU = "assets/tiles/mulgore/props/"
DP = "assets/tiles/dungeon_props/"

NAME = "The Survivors' Cave"
REGION = "Narache"
W, H = 90, 80
BAKED = "assets/tiles/mulgore/baked_survivors_cave"
DESC = ("A cave in the mountains under Red Cloud Mesa, warm from a fire that never goes out. Five people live here, and "
        "they've been expecting company for three years.")
DOOR = (45, 77)
PORTALS = [DOOR]
START = (45, 75)

HEARTH = (45, 42)
RUTH = (16, 38)
NOOR = (74, 46)
CHAPEL = (22, 16)
LARDER = (46, 12)
EDGE = [(58, 34), (66, 26), (74, 18), (82, 10), (84, 4)]
JOEL = (60, 64)

#: where the five stand (tools/build_mulgore_people.py MAPS["cave"]); Joel is gone from here once you take him
NPC_POSITIONS = {
    "na_ruth": (RUTH[0] + 4, RUTH[1] + 1),
    "na_noor": (NOOR[0] - 3, NOOR[1] + 1),
    "na_augie": (CHAPEL[0] + 2, CHAPEL[1] + 3),
    "na_dev": (EDGE[2][0] - 1, EDGE[2][1] + 1),
    "na_joel": (JOEL[0] + 2, JOEL[1]),
}
ROOM_NAMES = {}


def _near_walkable(zone, x, y, rad=4):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            xx, yy = int(x) + dx, int(y) + dy
            if 0 <= xx < zone.width and 0 <= yy < zone.height and zone.is_walkable(xx, yy):
                d = dx * dx + dy * dy
                if best is None or d < best[0]:
                    best = (d, xx, yy)
    return None if best is None else (best[1], best[2])


def build():
    zone = Tilemap(NAME, W, H, DESC)
    zone.is_cave = True
    zone.region = REGION
    zone.fixed_spawns = False
    L = CaveLayout(zone, (DOOR[0], DOOR[1] - 2))
    b = L.b
    # the throat, narrowing as it swallows, then the hearth
    tube(b, [DOOR, (44, 68), (47, 58), (45, 50)], 4.6, 3.4, ph=0.6)
    cavern(b, HEARTH[0], HEARTH[1], 12, 8, 0, 0.9)
    # Joel's corner, off the throat near the way out: as far from the fire as he can get and still be inside
    tube(b, [(46, 64), (54, 64), JOEL], 2.4, 2.2, ph=1.7)
    cavern(b, JOEL[0], JOEL[1], 4.2, 3.2, 0, 1.9)
    # Ruth's wall, west
    tube(b, [(35, 41), (26, 39), RUTH], 3.0, 3.4, ph=2.2)
    cavern(b, RUTH[0], RUTH[1], 7.5, 6.0, 0, 2.4)
    # Noor's ward, east
    tube(b, [(56, 43), (66, 45), NOOR], 3.0, 3.4, ph=2.9)
    cavern(b, NOOR[0], NOOR[1], 7.0, 5.5, 0, 3.1)
    # the chapel, north-west, up from Ruth's
    tube(b, [(38, 36), (30, 26), CHAPEL], 2.8, 2.6, ph=3.5)
    cavern(b, CHAPEL[0], CHAPEL[1], 6.0, 4.6, 0, 3.7)
    # the larder: narrow, deepest, straight on past the fire
    tube(b, [(45, 35), (46, 24), LARDER], 2.0, 2.2, ph=4.1)
    cavern(b, LARDER[0], LARDER[1], 5.5, 3.8, 0, 4.3)
    # the edge: Dev's tunnel, long and thin, and nothing at the end of it
    tube(b, [(54, 38)] + EDGE, 2.6, 1.6, ph=4.8)

    for (px, py) in PORTALS:
        zone.collision_layer[py][px] = None
        L.mark("portal", px, py)
    zone.add_subzone(NAME, 0, 0, W, H)
    rooms = {"The Throat": (36, 50, 20, 30), "The Hearth": (32, 32, 26, 20), "Ruth's Wall": (6, 30, 20, 18),
             "Noor's Ward": (64, 38, 20, 16), "The Chapel": (14, 9, 18, 14), "The Larder": (38, 4, 16, 14),
             "The Edge": (56, 0, 34, 38)}
    for rname, (x, y, w, h) in rooms.items():
        zone.add_subzone(rname, x, y, w, h)
    ROOM_NAMES.clear()
    ROOM_NAMES.update(rooms)
    dress(zone, L)
    L.finish(list(PORTALS) + list(NPC_POSITIONS.values()))
    return zone, L


def dress(zone, L):
    def P(name, x, y, h, where=MU, **kw):
        p = _near_walkable(zone, x, y)
        if p is None or p in NPC_POSITIONS.values():
            L.skipped.append((name, x, y, "no floor near"))
            return False
        return L.prop(name, p[0], p[1], h, where=where, **kw)

    hx, hy = HEARTH
    P("na_spiral_firepit", hx, hy, 3, solid="core")
    P("na_wired_drum", hx + 6, hy - 3, 3, solid="core")            # the pot on the fire, kept full
    P("na_clothes_nest", hx - 7, hy + 3, 2, solid=False)            # where they sleep, round the warmth
    P("na_clothes_nest", hx + 6, hy + 4, 2, solid=False)
    P("na_tally_wall", RUTH[0] - 4, RUTH[1] - 3, 5, solid="core")
    P("na_register_stone", RUTH[0] + 1, RUTH[1] + 3, 3, solid="core")
    P("na_nurse_rock", NOOR[0] + 2, NOOR[1] - 2, 3, solid="core")
    P("na_clothes_nest", NOOR[0] + 3, NOOR[1] + 3, 2, solid=False)
    P("na_bundle_sapling", CHAPEL[0] - 3, CHAPEL[1] - 1, 3, solid="core")   # Augie's cross, of a kind
    P("na_chained_log", CHAPEL[0] + 3, CHAPEL[1] + 1, 2, solid="core")      # the pew
    P("na_sorted_bones", LARDER[0], LARDER[1] - 1, 3, solid="core")
    P("na_covered_body", LARDER[0] + 3, LARDER[1] + 2, 2, solid=False)
    P("na_scratched_map", EDGE[1][0], EDGE[1][1], 3, solid=False)
    P("na_old_backpack", JOEL[0] - 2, JOEL[1] + 1, 2, solid=False)
    P("na_bundle_tree", 40, 70, 3, solid="core")                    # a wall of brush across the throat, opened


def build_layout():
    """For the quest audit's reachability walk (tools/build_mulgore_act3_quests.py)."""
    return build()[1]


def generate():
    zone, _L = build()
    register_baked(zone, BAKED)
    return zone


def build_baked():
    return build()


if __name__ == "__main__":
    z, L = build()
    walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| skipped", L.skipped)
