"""
The Dry Deep (108x96), under the Abyssal Sands, 45-47: where the ways down are. The cave itself is drawn in tools/handbuilt_deep_caves.py (23 Dec 2026).

Kyle, 13 Nov 2026: "lets actually build an underground that is fully linked by 6 entrances? That'd be super cool." THE MAP IS THE SURFACE AT SIX TENTHS: each
room sits where its sinkhole is on the map above (pit centre x 0.6), so anybody who knows the Sands already knows roughly where they are down here.
world/portal_manager.py holds the same pairs.
"""
from tools.handbuilt_deep_caves import DEEP, PLANS, generate

NAME = DEEP
W, H = PLANS[DEEP]["size"]
SCALE = 0.6
#: (room, the pit it hangs under, the pit's centre on the surface)
SHAFTS = [("Under the First Hole", "The First Hole", (44, 34)), ("Under Nineteen Mile", "Nineteen Mile Pit", (104, 48)), ("Under the Wide Sink", "The Wide Sink", (62, 66)),
          ("Under the Throat", "The Throat", (36, 92)), ("Under the Long Collapse", "The Long Collapse", (84, 112)), ("Under the Underlight", "Underlight", (148, 116))]


def _under(pt):
    return int(round(pt[0] * SCALE)), int(round(pt[1] * SCALE))


#: tile here -> (surface pit name, surface tile)
PORTALS = {_under(c): (pit, c) for (_n, pit, c) in SHAFTS}
PORTAL = _under(SHAFTS[2][2])           # the Wide Sink: the first one anybody could climb down
#: down to The Black Strand (tools/handbuilt_black_strand.py), and where you arrive coming up; and the Zukk'ash tunnel from Feralas
DOWN, DOWN_ARRIVAL = (98, 40), (95, 40)
FERALAS, FERALAS_ARRIVAL = (3, 37), (6, 37)
BOSSES = {n: (x, y) for (x, y, n) in PLANS[DEEP]["bosses"]}
CHESTS = PLANS[DEEP]["chests"]
assert all(p in [PLANS[DEEP]["door"], *PLANS[DEEP]["more_doors"]] for p in [*PORTALS, DOWN, FERALAS]), "the Dry Deep's lost one of its ways in"


def generate_dry_deep():
    return generate(DEEP)


def build_dry_deep_baked():
    return generate(DEEP), None
