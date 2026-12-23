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

The map is in tools/handbuilt_last_caves.py (rebuilt on the cave kit, 22 Dec 2026); who stands where is here.
"""
import types

from tools.handbuilt_last_caves import VENTURE, KIT


NAME = "The Venture Co. Mine"
REGION = "Western Mulgore"
W, H = 84, 70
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
ROOM_NAMES = KIT.ROOM_NAMES[VENTURE]


def build():
    zone, b = KIT.build(VENTURE)
    seen = KIT.E._reach(zone, START)
    lost = [n for n, p in NPC_POSITIONS.items() if p not in seen]
    assert not lost, (NAME, "somebody's standing where nobody can get to them", lost)
    return zone, b


def build_layout():
    """For the quest audit's reachability walk."""
    return types.SimpleNamespace(z=build()[0])


def generate():
    build()                                                  # everybody has to be reachable before it goes in the game
    return KIT.generate(VENTURE)


def build_baked():
    return build()


if __name__ == "__main__":
    z, _b = build()
    print(NAME, z.width, "x", z.height, {n: z.is_walkable(*p) for n, p in NPC_POSITIONS.items()})
