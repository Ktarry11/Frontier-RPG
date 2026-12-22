"""
Hand-built The Zukk'ash Hive, 47-49: the hive under the High Wilderness, Feralas (docs/feralas_brief.md). Kyle, 19 Nov 2026: "A hive cave,
tunnel at the back", and the tunnel comes out in the Dry Deep under the Abyssal Sands, "Since the silithids are digging". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

THE DIG. The Gallery under the mouth, brood cells either side of it, the Deep Mother's chamber in the middle, and past her the Dig, where the
wet earth turns to dark sand. What you remember: the dirt. They've put it all in heaps, and the heaps are in rows, and every one of them's
exactly the same size.

HARD CONTRACTS (world/portal_manager.py): the door(s) and the start(s). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "The Zukk'ash Hive", "The High Wilderness"
BAKED = BAKED_DIR = "assets/tiles/feralas/baked_zukkash_hive"
#: on through the tunnel to the Dry Deep, and where you stand when you've come back up it
THROUGH, THROUGH_START = (74, 145), (74, 141)
WD = "feralas/writhing_deep/wd_"

#: the spoil, and nobody's let any of it get out of line
_heaps = [("wd_dirt_heap", x, y, 3, "core") for y in (112, 120, 128) for x in (34, 44, 54, 94, 104, 114)]
_BROOD = [("wd_egg_cluster", 3), ("wd_glow_egg", 3), ("wd_resin_column", 5), ("wd_cocoon", 4), ("wd_larva_basin", 3), ("wd_resin_mound", 3)]
PLAN = dict(
    region=PARENT, slug="zukkash_hive", baked=BAKED, seed=1259, size=(148, 146), more_doors=[THROUGH], door=(74, 0), start=(74, 5),
    desc="The Zukk'ash hive under Feralas. It's warm, and it's all right angles where you'd expect it not to be. Somewhere below you there's digging, and it "
         "doesn't stop, and it's in time.",
    rooms={
        "The Gallery": room(lobes((74, 24, 34, 15)), "earth", edge=[("wd_wall_root", 4), ("wd_root_curtain", 4), ("wd_resin_pillar", 5), ("wd_blue_mushrooms", 3), ("wd_scored_boulder", 3)]),
        "The Brood Cells": room(lobes((24, 44, 17, 14), (24, 80, 17, 14), (124, 44, 17, 14), (124, 80, 17, 14)), "egg", "wall_comb", _BROOD),
        "The Deep Mother's Chamber": room(lobes((74, 68, 32, 21)), "resin", "wall_resin", []),
        "The Dig": room(rect(22, 104, 126, 134, 4), "sand", edge=[]),
    },
    links=[([(50, 28), (34, 38)], 12, "earth"), ([(98, 28), (114, 38)], 12, "earth"), ([(74, 34), (74, 54)], 14, "chitin"), ([(24, 54), (24, 70)], 12, "egg"), ([(124, 54), (124, 70)], 12, "egg"), ([(36, 76), (48, 72)], 10, "chitin"),
           ([(112, 76), (100, 72)], 10, "chitin"), ([(74, 84), (74, 110)], 14, "sand"), ([(26, 90), (36, 110)], 11, "sand"), ([(122, 90), (112, 110)], 11, "sand"), ([(74, 145), (74, 130)], 7, "sand")],
    floors={"earth": (WD + "root_earth", .80), "egg": (WD + "egg_floor", .80), "chitin": (WD + "chitin_floor", .78), "resin": (WD + "resin", .52), "sand": (WD + "dark_sand", .84)},
    walls={"wall": (WD + "root_wall", .62), "wall_comb": (WD + "honeycomb_wall", .68), "wall_resin": (WD + "resin_wall", .66)},
    glows=[("resin", (255, 170, 60), 1.2, .16)],
    bosses=[(74, 66, "The Deep Mother"), (74, 122, "Tunnelmaster Zix'tal")], final="The Deep Mother", chests=[(16, 80), (132, 44), (28, 122)], bits=[("wd_sand_drift", 1)],
    dressing=_heaps + [
        ("wd_egg_throne", 74, 54, 8, "core"), *[("wd_resin_column", x, y, 7, "core") for x, y in ((52, 60), (96, 60), (54, 80), (94, 80))], *[("wd_egg_cluster", x, y, 3, "core") for x, y in ((62, 58), (86, 58), (62, 80), (86, 80))],
        ("wd_tunnel_mouth", 74, 139, 6, False), ("wd_tunnel_support", 64, 112, 5, "core"), ("wd_tunnel_support", 85, 112, 5, "core"), ("wd_digging_limb", 82, 128, 4, "core"), ("wd_dug_boulder", 65, 130, 4, "core"), ("wd_buried_block", 122, 112, 4, "core"),
        ("wd_chitin_totem", 26, 112, 5, "core"),
    ])

KIT = CaveKit("zukkash", {NAME: PLAN})
W, H = PLAN["size"]
DESC, PORTAL = PLAN["desc"], PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
PORTALS = {PORTAL: "The High Wilderness", THROUGH: "The Dry Deep"}
ARRIVALS = {PORTAL: PLAN["start"], THROUGH: THROUGH_START}


def build_zukkash_hive_baked():
    return KIT.build(NAME)


def generate_zukkash_hive():
    return KIT.generate(NAME)
