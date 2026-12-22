"""
Hand-built The Ashvent, 30-32: a lava tube in the flank of Stonetalon Peak (docs/stonetalon_brief.md). A cave, not a dungeon: two bosses
pinned by the map, trash rolled from the cave's own table. Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

THE BRAIDED TUBE. One very wide tube winding down into the mountain, and twice the flow split round something harder and left a pillar you
can go either side of. The Skylight's halfway, where the roof came in; the Ash Mother's hollow is off it; the Crust is at the end, with the
lava still showing. What you remember: the Ash Mother's hollow is full of people made of ash, and they're all stood facing the way in.

HARD CONTRACTS (world/portal_manager.py): the door and the start. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, room

NAME, PARENT = "The Ashvent", "Stonetalon West"
BAKED = "assets/tiles/stonetalon/baked_ashvent"
STM, CS = "stonetalon/materials/st_", "caves/seamless/"

_ROCK = [("st_obsidian_boulder", 4), ("st_pumice_pile", 3), ("st_fumarole", 4), ("st_steam_vents", 4), ("rf_obsidian_spikes", 4), ("st_cinder_cone", 4)]
#: hers, and every one of them's looking at the door
_people = [("ud_statue_armless", x, y, 4, "core") for x, y in ((12, 32), (20, 26), (29, 24), (38, 27), (14, 44), (24, 36), (34, 38), (20, 52))]
PLAN = dict(
    region=PARENT, slug="ashvent", baked=BAKED, seed=1231, size=(148, 136), door=(74, 135), start=(74, 131),
    desc="A lava tube in the flank of the peak, wide enough to drive a kodo down. It gets warmer the further in you go, and ash comes down through a hole in the "
         "roof like snow. There are people stood about in the side cave. They aren't people.",
    rooms={
        "The Upper Tube": room(lobes((74, 116, 24, 13)), "basalt"),
        "The First Braid": room(lobes((36, 92, 26, 20)), "basalt"),
        "The Skylight": room(lobes((76, 62, 28, 18)), "ash", edge=[("st_giant_snag", 5), ("st_pumice_pile", 3), ("st_obsidian_boulder", 4)]),
        "The Ash Mother's Hollow": room(lobes((25, 40, 21, 18)), "dunes", "wall_ash", []),
        "The Second Braid": room(lobes((120, 78, 22, 21)), "basalt"),
        "The Crust": room(lobes((110, 28, 33, 19)), "crust", "wall_hot", []),
    },
    links=[([(60, 112), (46, 100)], 15, "basalt"), ([(48, 80), (62, 68)], 15, "ash"), ([(94, 66), (108, 72)], 15, "basalt"), ([(120, 62), (116, 44)], 14, "crust"), ([(56, 54), (40, 46)], 12, "dunes"), ([(88, 108), (112, 92)], 9, "basalt")],
    floors={"basalt": (STM + "basalt", .78), "ash": (STM + "ash_plain", .80), "dunes": (STM + "ash_dunes", .76), "crust": (STM + "obsidian", .80)},
    walls={"wall": (STM + "basalt_cliff", .66), "wall_ash": (STM + "basalt_cliff", .54), "wall_hot": (CS + "rf_lava_wall_a", .62)},
    rocks=[(31, 87, 41, 97), (33, 84, 39, 100), (115, 73, 125, 83), (117, 70, 123, 86)],
    solid_pools=True, pools=[(94, 24, 10, 6, 0), (128, 26, 10, 7, 0)], water=(STM + "obsidian", .58, CS + "rf_lava_floor_a", 1.05), glows=[("pool", (255, 125, 40), 3.6, .42)],
    bosses=[(111, 29, "Magmacore"), (26, 42, "The Ash Mother")], final="Magmacore", chests=[(12, 90), (138, 80), (90, 52)],
    edge=_ROCK, bits=[("den_rock_rubble", 1)],
    dressing=_people + [
        ("st_scout_camp", 90, 74, 4, "core"), ("asp_snag_charred", 68, 56, 5, "core"), ("asp_snag_charred", 86, 58, 5, "core"), ("st_giant_snag", 76, 66, 5, "core"),
        ("st_cinder_cone", 111, 16, 7, "core"), ("rf_lava_stalagmite", 98, 37, 4, "core"), ("rf_lava_stalagmite", 125, 38, 4, "core"), ("rf_golem_husk", 112, 40, 3, "core"), ("rf_obsidian_spikes", 84, 30, 5, "core"), ("rf_obsidian_spikes", 137, 34, 5, "core"),
        ("st_ore_cart", 80, 112, 3, "core"), ("den_torch", 66, 110, 3, "core"),
    ])

KIT = CaveKit("ashvent", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL = PLAN["door"]
BOSSES, CHESTS = KIT.BOSSES[NAME], KIT.CHESTS[NAME]


def build_ashvent():
    return KIT.build(NAME)


def generate_ashvent():
    return KIT.generate(NAME)
