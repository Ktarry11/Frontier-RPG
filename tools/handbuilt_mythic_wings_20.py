"""
Hand-built: the Long Bone's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE DREAM (208x164). In through a small round hole in the bone, and it's a beach, and it's evening. He's dreaming. There are two sets of footprints, each of them as big as a room, and they go along next to each other by the water.
    The Small Round Hole    The First Few Steps    Where They Stopped to Look (1 the Hand That's Still Holding On)    The Rock Pools (off to the side)    Where She Went On (2 What He's Dreaming About)
"""
from tools.cave_kit import lobes, poly, room

DREAM = "The Long Bone: The Dream"
FLOORS = (DREAM,)
OUTSIDE = {"The Long Bone": ("The Long Bone", (176, 28), (176, 36))}
SLUG = {DREAM: "hisdream"}
SIZE = {DREAM: (208, 164)}
DOOR = {DREAM: (22, 163)}
START = {DREAM: (22, 155)}
DESC = {DREAM: "You come out onto sand, and it's still warm from the day. The sky's gone the color of a peach. The sea's coming in a very little way and going out again. There's a hollow in the sand in front of you, as long as a house, with four smaller ones along the top of it. There's another one next to it. They're walking together."}
AZ, SEA, BN, MG = "azshara/ground/az_", "sea/ground/sea_", "bone_country/ground/bn_", "moonglade/ground/mg_"
_bare = dict(edge=[], bits=[])
_DUNE = [("bn_tree_thread", 8), ("bn_salt", 3), ("cv_driftwood", 4)]
_SHORE = [("bn_salt", 3), ("az_coral_cluster", 4), ("sea_barnacle_rock", 4)]


def _foot(x, y, left, i):
    """A footprint with four toes, heading east."""
    s = -1 if left else 1
    toes = [(x + 13.4, y - 5.0 * s, 1.7, 1.4), (x + 14.4, y - .8 * s, 1.1, .9), (x + 13.2, y + 2.6 * s, 1.0, .8), (x + 11.2, y + 5.8 * s, .9, .7)]
    return {f"_foot{i}": room(lobes((x - 7, y + 1.0 * s, 3.8, 2.9), (x - .5, y + 1.6 * s, 4.4, 1.9), (x + 6.4, y - .2 * s, 3.2, 4.6)), "wet", **_bare), **{f"_toe{i}_{k}": room(lobes(t), "wet", **_bare) for k, t in enumerate(toes)}}


def build(ring, grid, each):
    walk, on = {}, {}
    for i, (x, y) in enumerate(((44, 112), (72, 105), (100, 91))):
        walk.update(_foot(x, y, True, i))
        walk.update(_foot(x + 13, y + 18 - i * 2, False, i + 10))
    on.update(_foot(158, 63, False, 30))
    on.update(_foot(166, 42, True, 31))
    return {DREAM: dict(
        seed=2001,
        rooms={"The Small Round Hole": room(poly((8, 142), (20, 134), (36, 138), (40, 152), (30, 160), (12, 158)), "sand", edge=_DUNE),
               "The First Few Steps": room(poly((28, 108), (50, 100), (78, 96), (100, 82), (124, 78), (128, 96), (118, 118), (92, 132), (62, 142), (36, 140), (26, 126)), "sand", edge=_DUNE), **walk,
               "_shore": room(poly((60, 141), (92, 131), (117, 117), (126, 97), (131, 100), (122, 124), (96, 138), (64, 147)), "shallow", **_bare),
               "Where They Stopped to Look": room(poly((92, 44), (108, 32), (130, 34), (138, 50), (130, 66), (108, 70), (94, 60)), "gold", edge=_DUNE), "_stop": room(lobes((115, 51, 13, 10)), "wet", **_bare),
               "The Rock Pools": room(lobes((52, 58, 22, 15)), "reef", edge=_SHORE), "Where She Went On": room(poly((144, 24), (162, 10), (190, 12), (200, 30), (196, 62), (178, 76), (154, 74), (142, 56)), "sand", edge=_DUNE), **on, "_sea": room(poly((168, 12), (189, 13), (199, 30), (196, 52), (184, 46), (174, 28)), "shallow", **_bare), "_glow": room(lobes((180, 26, 7, 5)), "gold", **_bare)},
        links=[([(22, 150), (22, 162)], 13, "sand"), ([(34, 142), (42, 132)], 16, "sand"), ([(116, 86), (114, 66)], 14, "sand"), ([(98, 50), (72, 56)], 10, "sand"), ([(132, 54), (150, 54)], 14, "sand")],
        pools=[(44, 54, 7, 4, 0), (60, 62, 6, 4, 0), (192, 24, 5, 6, 0)], water=(MG + "lake_mid", 1.0, MG + "lake_mid", .85), solid_pools=0.6,
        floors={"sand": ("caelora/ground/cs_gold_sand", .9), "wet": ("caelora/ground/cs_gold_sand", .52), "gold": ("caelora/ground/cs_rose_sand", .95), "shallow": (AZ + "drowned_mosaic", .95), "reef": (BN + "salt", .8)},
        walls={"wall": (MG + "lake_mid", .55)},
        glows=[("sand", (255, 190, 120), 5.0, .2), ("gold", (255, 160, 130), 6.0, .28), ("shallow", (255, 170, 150), 5.0, .26), ("reef", (255, 150, 150), 4.0, .16), ("wet", (120, 90, 140), 3.0, .1)],
        dressing=[*each(8, ("bn_tree_thread", 106, 38), ("bn_tree_thread", 126, 40)), *each(5, ("az_giant_clam", 50, 68), ("sea_barnacle_rock", 66, 52))],
        chests=[(36, 60), (124, 40), (188, 66)], bosses=[(115, 60, "The Hand That's Still Holding On"), (180, 30, "What He's Dreaming About")], final="What He's Dreaming About", bits=[],
    )}


WG, TI, GO = "Wave That Comes Back", "Footstep, Still Walking", "Gull He Remembers"
TRASH = {DREAM: [(48, 112, (TI, GO, TI, GO)), (62, 134, (WG, WG, GO, WG)), (84, 108, (TI, GO, TI, TI)), (104, 114, (WG, TI, WG, WG)), (116, 82, (TI, GO, TI, WG)), (52, 58, (WG, GO, WG)), (144, 54, (TI, WG, TI, GO)), (162, 40, (TI, GO, WG, TI, WG))]}
SHADES = {DREAM: 0.05}
