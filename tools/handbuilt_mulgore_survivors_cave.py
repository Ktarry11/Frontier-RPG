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

The map is in tools/handbuilt_last_caves.py (rebuilt on the cave kit, 22 Dec 2026); who stands where is here.
"""
import types

from tools.handbuilt_last_caves import GULLET, KIT


NAME = "The Survivors' Cave"
REGION = "Narache"
W, H = 90, 80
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
ROOM_NAMES = KIT.ROOM_NAMES[GULLET]


def build():
    zone, b = KIT.build(GULLET)
    seen = KIT.E._reach(zone, START)
    lost = [n for n, p in NPC_POSITIONS.items() if p not in seen]
    assert not lost, (NAME, "somebody's standing where nobody can get to them", lost)
    return zone, b


def build_layout():
    """For the quest audit's reachability walk."""
    return types.SimpleNamespace(z=build()[0])


def generate():
    build()                                                  # everybody has to be reachable before it goes in the game
    return KIT.generate(GULLET)


def build_baked():
    return build()


if __name__ == "__main__":
    z, _b = build()
    print(NAME, z.width, "x", z.height, {n: z.is_walkable(*p) for n, p in NPC_POSITIONS.items()})
