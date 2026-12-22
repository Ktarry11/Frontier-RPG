"""
Hand-built The Stormsplit: the cave into the World Tree's trunk off the Upper Boughs' ring, 47-48 (docs/worldtree_brief.md, "Into
the tree": one cave a tier). Lightning split the trunk here, a long crack running down the grain, and the storm got in and couldn't
get out. Rebuilt 22 Dec 2026 (Kyle: "Make them memorable when possible", "keep in mind movement when possible"; and of this one,
18 Nov: "dont make it too zig-zag as its hard to walk").

THE BOLT: two long straight legs, wide enough to run, with one kink where it first struck, a branch either side, and Thunder Hall at
the bottom with the storm turning over and over in it. What you remember: the nest. There were two of them in it, and the second
strike turned the other one to glass, wings and all. Old Charwing's still sleeping next to it.

    the way in (52,1) <- the Upper Boughs' ring (68,66)
    THE SPLIT, THE FIRST STRIKE (the kink), THE GLASS BRANCH (east), THE SIDE SPLIT and THE SCORCHED NEST (west, Old Charwing,
    optional), THE LOWER SPLIT, THUNDER HALL (the Caught Storm)

THE BUILDING is tools/cave_kit.py. A cave, not a dungeon: trash rolled from the cave's own table, the two bosses pinned by the map.
"""
from tools.cave_kit import CaveKit, lobes, poly, room

NAME = "The Stormsplit"
PARENT = "The Upper Boughs"
BAKED = BAKED_DIR = "assets/tiles/worldtree/baked_stormsplit"
WT, SK = "worldtree/ground/", "sky/ground/"
_BARK = [("wt_lightning_stump", 4), ("wt_dead_stub", 4), ("wt_dark_sap_split", 4), ("wt_shelf_fungus", 3), ("wt_root_driftwood", 3),
         ("sk_lightning_breach", 3)]
PLAN = dict(
    region=PARENT, slug="stormsplit", baked=BAKED, seed=641, size=(116, 140), door=(52, 1), start=(52, 6),
    desc="A lightning split in the World Tree's trunk, running down the grain the way the bolt went. The storm got in and couldn't get "
         "out, and it's still down there, turning over and over.",
    rooms={
        "The Split": room(poly((44, 3), (60, 3), (70, 46), (50, 50)), "bark"),
        "The First Strike": room(poly((36, 48), (76, 42), (82, 62), (42, 68)), "burn"),
        "The Glass Branch": room(poly((86, 34), (106, 28), (111, 52), (90, 56)), "glass"),
        "The Side Split": room(poly((14, 58), (32, 54), (30, 82), (12, 86)), "burn"),
        "The Scorched Nest": room(lobes((22, 104, 17, 13)), "nest", "wall_dark", []),
        "The Lower Split": room(poly((56, 66), (76, 62), (84, 104), (64, 106)), "bark"),
        "Thunder Hall": room(poly((50, 106), (98, 102), (109, 121), (94, 136), (54, 136), (42, 121)), "bolt", "wall_dark", []),
    },
    links=[([(80, 52), (90, 46)], 7, "burn"), ([(40, 58), (28, 64)], 8, "burn"), ([(21, 82), (21, 96)], 8, "burn"),
           ([(36, 108), (52, 118)], 7, "bark"), ([(98, 54), (88, 78), (76, 82)], 7, "glass")],
    floors={"bark": (WT + "wt_storm_bark", .86), "burn": (WT + "wt_scorched_bark", .92), "nest": (WT + "wt_nest_litter", .84),
            "bolt": (SK + "sk_storm_rock", .76), "glass": (SK + "vy_lightning_glass_clean", .66)},
    walls={"wall": (WT + "wt_high_trunk_wall", .62), "wall_dark": (WT + "wt_trunk_wall", .52)},
    bosses=[(76, 119, "The Caught Storm"), (20, 106, "Old Charwing")], final="The Caught Storm",
    chests=[(102, 34), (16, 62), (96, 126)], edge=_BARK, bits=[("wt_fallen_leaf", 1), ("wt_root_driftwood", 1)],
    dressing=[
        # the nest: his side of it, and the other one, in glass, with its wings out
        ("wt_wyvern_nest", 14, 100, 5, "core"), ("wt_glass_pane", 29, 99, 5, "core"), ("wt_glass_pane", 34, 102, 4, "core"),
        ("wt_glow_crystals", 31, 104, 3, "core"), ("wt_wind_branch", 13, 113, 4, "core"), ("wt_wyvern_nest", 30, 113, 4, "core"),
        # where it struck, and struck again
        ("wt_lightning_stump", 58, 56, 6, "core"), ("sk_lightning_breach", 48, 60, 4, "core"), ("sk_lightning_breach", 70, 50, 4, "core"),
        ("wt_glow_crystals", 98, 42, 4, "core"), ("wt_glass_pane", 92, 38, 5, "core"), ("wt_glass_pane", 106, 46, 5, "core"),
        ("wt_glow_crystals", 94, 52, 3, "core"),
        # the hall: the storm going round and round the walls
        ("sk_rune_circle_storm", 76, 121, 7, False), ("lk_storm_wind_30", 58, 112, 5, False), ("lk_storm_wind_150", 95, 112, 5, False),
        ("lk_storm_wind_150", 58, 130, 5, False), ("lk_storm_wind_30", 95, 130, 5, False), ("vy_lightning_spire", 64, 109, 5, "core"),
        ("vy_lightning_spire", 88, 108, 5, "core"), ("vy_lightning_spire", 62, 134, 5, "core"), ("vy_lightning_spire", 90, 134, 5, "core"),
        ("vy_lightning_spire", 47, 121, 5, "core"), ("vy_lightning_spire", 104, 121, 5, "core"),
    ])
KIT = CaveKit("stormsplit", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL, DESC = PLAN["door"], PLAN["desc"]
PORTALS, ARRIVALS = {PORTAL: PARENT}, {PORTAL: PLAN["start"]}
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]


def build_stormsplit_baked():
    return KIT.build(NAME)


def generate_stormsplit():
    return KIT.generate(NAME)
