"""
Hand-built: the Crown's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE NEXT ONE ALONG (188x176). Out through the back of the Blossom, and along a bough. Trees that grow down have got to meet somewhere, and this is where. It's a room made of the tops of four trees, and a garden that somebody's kept in secret.
    The Long Bough    The Potting Shed    The Rows (1 the Gardener's Shadow)    The Compost (off to the side)    Where Four Trees Meet (2 the Seed, Which Has Its Own Ideas)
"""
from tools.cave_kit import lobes, poly, rect, room

NEXT = "The Crown: The Next One Along"
FLOORS = (NEXT,)
OUTSIDE = {"The Crown": ("The Crown", (92, 9), (92, 16))}
SLUG = {NEXT: "nextone"}
SIZE = {NEXT: (188, 176)}
DOOR = {NEXT: (24, 175)}
START = {NEXT: (24, 167)}
DESC = {NEXT: "You come out along a bough, and there are leaves on both sides of you, and it's green on the left and gold on the right. Somebody's hung up a trowel. There are rows, very straight, and they've been watered this morning. Nobody's supposed to have been down here for eighty years."}
WT, MG, FE, AZ = "worldtree/ground/wt_", "moonglade/ground/mg_", "feralas/ground/fe_", "azshara/ground/az_"
_bare = dict(edge=[], bits=[])
_BOUGH = [("wt_side_branch", 5), ("wt_ferns", 3), ("wt_seed_pod", 4)]


def build(ring, grid, each):
    rows = {f"_row{i}": room(rect(132, 92 + i * 7, 172, 95 + i * 7, 1), "loam", **_bare) for i in range(5)}
    return {NEXT: dict(
        seed=1801,
        rooms={"The Long Bough": room(poly((12, 148), (32, 142), (44, 150), (40, 168), (16, 170)), "mossy", edge=_BOUGH), "The Potting Shed": room(rect(76, 132, 112, 160, 3), "bark", edge=[("cs_herb_drying_rack", 5), ("cs_pruner_gear", 4), ("cs_trunk_stack", 4)]),
               "The Rows": room(rect(126, 84, 178, 130, 6), "soft", edge=[("fe_garden_bed", 4), ("mg_flower_hedge", 4), ("cs_scarecrow", 5)]), **rows, "The Compost": room(lobes((74, 96, 18, 14)), "litter", edge=[("wt_pale_mushrooms", 4), ("wt_shelf_fungus", 4)]),
               "Where Four Trees Meet": room(poly((30, 34), (52, 12), (110, 8), (138, 26), (136, 52), (108, 68), (54, 68), (32, 54)), "mossy", edge=[("fe_bigleaf_bush", 4), ("az_gold_tree", 6), ("mg_blossom_tree", 7), ("az_autumn_tree", 7)]),
               "_q_green": room(poly((36, 34), (54, 16), (82, 13), (82, 37), (36, 40)), "leaf", **_bare), "_q_gold": room(poly((86, 13), (108, 12), (133, 28), (132, 40), (86, 37)), "gold", **_bare), "_q_red": room(poly((86, 41), (132, 44), (131, 50), (106, 64), (86, 64)), "red", **_bare),
               "_q_pink": room(poly((82, 41), (82, 64), (56, 64), (37, 52), (36, 44)), "pink", **_bare), "_bed": room(lobes((84, 39, 13, 9)), "loam", **_bare), "_heart": room(lobes((84, 39, 6, 4)), "dappled", **_bare)},
        links=[([(26, 162), (24, 172)], 13, "mossy"), ([(38, 156), (58, 150), (80, 146)], 13, "mossy"), ([(106, 144), (128, 134), (144, 124)], 13, "bark"), ([(88, 136), (78, 106)], 9, "bark"), ([(142, 88), (134, 74), (118, 58)], 13, "soft")],
        pools=[(156, 88, 5, 2, 0), (58, 24, 5, 3, 0)], water=(MG + "lake_mid", 1.0, MG + "lake_mid", .8), solid_pools=0.6,
        floors={"mossy": (WT + "bark_moss", .95), "bark": (WT + "root_moss", .9), "dappled": (WT + "dappled_bark", 1.15), "soft": (FE + "sorrel_moss", 1.0), "loam": (FE + "loam_roots", 1.15), "litter": (FE + "leaf_litter", 1.0), "leaf": (FE + "fern_floor", 1.05), "gold": (AZ + "leaf_gold", 1.0), "red": (AZ + "leaf_floor", 1.0), "pink": ("upside/ground/ud_petal", .7)},
        walls={"wall": (WT + "bark_moss", .4)},
        glows=[("mossy", (200, 255, 150), 4.0, .14), ("soft", (190, 255, 160), 5.0, .18), ("leaf", (160, 255, 140), 4.0, .16), ("gold", (255, 220, 110), 4.0, .2), ("red", (255, 140, 100), 4.0, .16), ("pink", (255, 170, 215), 4.0, .14), ("dappled", (255, 230, 150), 6.0, .3)],
        dressing=[*each(4, ("fe_garden_bed", 88, 140), ("fe_garden_bed", 100, 152)), *each(5, ("cs_camp_kettle", 94, 146)), *each(4, *((("cs_sky_cabbage", x, 91 + i * 7)) for i in range(5) for x in (136 + (i % 2) * 5, 150, 164 - (i % 2) * 4))), *each(9, ("ud_tree_old", 66, 92)), *each(5, ("ud_pool_small", 162, 84), ("cs_field_wellstone", 131, 104))],
        chests=[(66, 104), (106, 136), (124, 26)], bosses=[(151, 108, "The Gardener's Shadow"), (84, 42, "The Seed, Which Has Its Own Ideas")], final="The Seed, Which Has Its Own Ideas", bits=[],
    )}


CB, SC, WB = "Cabbage, Unattended", "Scarecrow Who Took It Up", "Weed With a Lawyer"
TRASH = {NEXT: [(50, 154, (WB, CB, WB, CB)), (94, 150, (SC, WB, CB, WB)), (120, 136, (WB, SC, WB, CB)), (134, 124, (CB, CB, SC, CB)), (168, 96, (SC, CB, CB, CB)), (74, 98, (WB, WB, WB)), (126, 66, (SC, WB, SC, CB)), (104, 54, (WB, CB, SC, WB, CB))]}
SHADES = {NEXT: 0.08}
