"""
Hand-built the Venture Co. Mine (84x70), under Western Mulgore's mountains (docs/mulgore_act6_plan.md, The people).

Gazzik Sparkvein's crew held this mine for three years: 31 goblins and 14 Earthborn, the only pocket in the west that
never lost anyone to a raid. Gazzik paid for that with one person every new moon, and wrote every name down. Nothing
here is said out loud: it's the ledger on his desk, the bunks stripped bare, the iron door at the end of the deepest
tunnel, barred from this side. A safe map: nobody fights in here (its encounter row in
tools/build_west_mulgore_creatures.py is marked safe).

Not a blob (Kyle: "You default to blobs"): a working mine.

    The Adit ............. in from the door (40,68), the rails running north.
    The Goblin Hall ...... the big gallery off the rails: the goblins' bunks and the cookfire.
    Gazzik's Office ...... a pocket east of the hall, up three steps: the desk and the ledger.
    The Miners' Gallery .. far west down a side drift: the Earthborn's corner, the bunks with nobody in them.
    The Deep Face ........ north, the rails' end, and the iron door.

HARD CONTRACT (world/portal_manager.py): (40,68) <-> Western Mulgore (14,78)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

MU = "assets/tiles/mulgore/props/"

NAME = "The Venture Co. Mine"
REGION = "Western Mulgore"
W, H = 84, 70
BAKED = "assets/tiles/mulgore/baked_venture_mine"
DESC = ("A goblin mine in the western mountains, barricaded from the inside. It's warm, and well lit, and nobody in it "
        "has been hurt in three years.")
DOOR = (40, 68)
PORTALS = [DOOR]
START = (40, 66)

HALL = (40, 44)
OFFICE = (66, 38)
GALLERY = (14, 26)
FACE = (44, 10)

#: where people stand (tools/build_mulgore_people.py MAPS["mine"]). Gazzik's at his desk until the choice; the miners in
#: their gallery until they come home.
NPC_POSITIONS = {
    "vm_gazzik": (OFFICE[0] - 2, OFFICE[1] + 2),
    "vm_goblin_1": (HALL[0] - 7, HALL[1] + 3), "vm_goblin_2": (HALL[0] + 6, HALL[1] - 3),
    "vm_goblin_3": (HALL[0] + 2, HALL[1] + 6),
    "vm_ines": (GALLERY[0] + 3, GALLERY[1] + 2),
    "vm_miner_1": (GALLERY[0] - 3, GALLERY[1] - 2), "vm_miner_2": (GALLERY[0] + 6, GALLERY[1] - 1),
    "vm_miner_3": (GALLERY[0] + 1, GALLERY[1] + 5),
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
    # the adit, straight as a mine's, the rails running north to the hall
    tube(b, [DOOR, (40, 60), (41, 52)], 4.0, 3.6, ph=0.4)
    cavern(b, HALL[0], HALL[1], 13, 7.5, 0, 0.8)
    # Gazzik's office, up and east off the hall: a tight square pocket
    tube(b, [(52, 42), (58, 40), OFFICE], 2.6, 2.4, ph=1.3)
    cavern(b, OFFICE[0], OFFICE[1], 6.0, 4.4, 0, 1.6)
    # the side drift west, long and low, to the miners' gallery: as far from the hall as the mine goes
    tube(b, [(28, 42), (22, 38), (18, 32), GALLERY], 2.6, 2.2, ph=2.1)
    cavern(b, GALLERY[0], GALLERY[1], 8.5, 6.0, 0, 2.5)
    # north up the rails to the deep face, and the iron door at its end
    tube(b, [(41, 37), (42, 28), (43, 18), FACE], 3.2, 2.6, ph=3.0)
    cavern(b, FACE[0], FACE[1], 7.0, 4.0, 0, 3.3)
    # a played-out stub east of the face, where the vein ran thin
    tube(b, [(50, 12), (60, 16), (68, 18)], 2.0, 1.4, ph=3.9)

    for (px, py) in PORTALS:
        zone.collision_layer[py][px] = None
        L.mark("portal", px, py)
    zone.add_subzone(NAME, 0, 0, W, H)
    rooms = {"The Adit": (32, 50, 18, 20), "The Goblin Hall": (26, 35, 28, 18), "Gazzik's Office": (56, 31, 18, 14),
             "The Miners' Gallery": (2, 16, 26, 20), "The Deep Face": (34, 2, 40, 20)}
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

    hx, hy = HALL
    P("wm_bunks", hx - 8, hy - 4, 3, solid="core")
    P("wm_bunks", hx + 8, hy - 4, 3, solid="core")
    P("wm_ore_cart", hx + 1, hy + 4, 3, solid="core")
    P("wm_scrap_shack", hx + 9, hy + 3, 4, solid="core")            # the cook shack, under the rock
    P("na_barrel_brazier", hx - 3, hy - 1, 3, solid="core")
    P("wm_gazziks_desk", OFFICE[0] + 1, OFFICE[1] - 2, 3, solid="core")
    P("wm_miners_corner", GALLERY[0] - 2, GALLERY[1] - 4, 4, solid="core")
    P("wm_bunks", GALLERY[0] + 5, GALLERY[1] - 4, 3, solid="core")
    P("wm_bunks", GALLERY[0] - 5, GALLERY[1] + 3, 3, solid="core")
    P("wm_ore_cart", FACE[0] - 4, FACE[1] + 3, 3, solid="core")
    P("wm_iron_door", FACE[0], FACE[1] - 3, 4, solid="core")
    P("wm_drill_rig", FACE[0] + 5, FACE[1], 5, solid="core")


def build_layout():
    """For the quest audit's reachability walk (tools/build_mulgore_act6_quests.py)."""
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
    for n, p in NPC_POSITIONS.items():
        print(n, p, z.is_walkable(*p))
