"""
Hand-built: Dustwallow Marsh's dungeon, on three floors, and its two caves (docs/dustwallow_brief.md, 24 Dec 2026).

THE FOUNDATIONS, level 41-45. The city went, and what was under it stayed. Four hundred people were down there that morning, and nobody up above has ever thought to look, because it's a hole.
    THE CELLARS (164x136) ..... one long street of wine vaults, and along the north side they've been cut clean through, so the back wall of every one's the sky
        The Stair Foot (south)     The Cooperage (west)  1 Cooper Hask, Who Drinks With His Work     The Long Rack (the middle)
        The Speaker's Vault (east) 2 Madam Speaker, Who Has the Floor                                 Open to the Sky (north)       the trapdoor (north-west)
    THE LOCK-UP (152x152) ..... a wheel. The turnkey sat in the middle, and he could see down all four spokes
        The Turnkey's Ring (the middle)   The Kennels (west)  3 Good Dog       The Yard (east)  4 Prisoner Eleven       The Soft Cells (south, the way in)      The Water Gate (north)
    THE DEEP MOORINGS (176x140) ... a harbour with a roof on: a black dock down the middle, a quay on each side of it, and a ship that was never finished
        The Near Quay (south)    The Slip (the middle)  5 What Came Up the Chain     The Far Quay (north)     The Harbor Office (east)  6 The Harbormaster, Still Signing Them In
        The Sailors' Chapel (west, heroic only)  The Bell Under the Harbor
THE HAG'S LARDER (116x112), level 38-40 ... a mangrove's roots from the inside, with shelves
THE EMBERDEN (124x116), level 42-44 ....... three round nests, and the fire's under the floor

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_dustwallow_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and BELOW.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

CELLARS, LOCKUP, MOORINGS = "The Foundations", "The Foundations: The Lock-Up", "The Foundations: The Deep Moorings"
LARDER, EMBER = "The Hag's Larder", "The Emberden"
FLOORS = (CELLARS, LOCKUP, MOORINGS, LARDER, EMBER)
RIM = "Where Theramore Was"
REGION = {CELLARS: RIM, LOCKUP: RIM, MOORINGS: RIM, LARDER: "The Drowned Road", EMBER: "The Wyrmbog"}
SIZE = {CELLARS: (164, 136), LOCKUP: (152, 152), MOORINGS: (176, 140), LARDER: (116, 112), EMBER: (124, 116)}
DOOR = {CELLARS: (82, 135), LOCKUP: (76, 151), MOORINGS: (88, 139), LARDER: (58, 111), EMBER: (62, 115)}
START = {CELLARS: (82, 127), LOCKUP: (76, 143), MOORINGS: (88, 131), LARDER: (58, 103), EMBER: (62, 107)}
OUTSIDE = {CELLARS: (128, 150), LARDER: (178, 24), EMBER: (18, 78)}
#: a floor under a floor: {it: (the one above, the hole in that one's floor, where you stand when you come back up)}
BELOW = {LOCKUP: (CELLARS, (24, 14), (24, 21)), MOORINGS: (LOCKUP, (76, 6), (76, 13))}
FAST = (150, 2)                                             # behind the Harbormaster's desk: back up to the daylight
DESC = {
    CELLARS: "It smells of wine and candles, and there's washing hung up. You'd thought that it'd be empty. Somebody's scratched the days on the wall, in fives, and they've gone round the corner and started on the next one.",
    LOCKUP: "There's a round room with a stool in the middle of it, and a corridor going off each way. All of the cell doors are open. All of the bolts have been moved round to the outside of the turnkey's.",
    MOORINGS: "You can hear water, and it's a big, slow sound. There's a ship down here on the slip, with half of her planks on, and past her there's a lamp in a window, and somebody's writing.",
    LARDER: "It's a kitchen, if you're not fussy. Everything's hanging up, and it's all been labelled, and one or two of the labels say 'Tuesday'.",
    EMBER: "The floor's hot enough to feel through your boots. There are eggs all over it, tucked in like rolls in a basket, and a good many of them are rocking.",
}
CS, PL, DW, DM, FE, FT = "caelora/ground/cs_", "plaguelands/ground/pl_", "deadwind/ground/dw_", "dire_maul/ground/dm_", "feralas/ground/fe_", "frontier_town/ground/ft_"
_bare = dict(edge=[], bits=[])
_CASKS = [("ip_barrel_stack", 4), ("ip_goods_barrel", 3), ("dh_barrels", 4), ("ip_crates", 3)]
_BUNKS = [("ip_bed_bunk", 5), ("ip_chair", 3), ("ip_trunk", 3)]
_QUAY = [("stv_barrel_stack", 4), ("ip_crates", 3), ("sn_rope_coil", 3), ("stv_crate_stack", 4)]

PLANS = {}
PLANS[CELLARS] = dict(
    seed=3101,
    rooms={
        "The Stair Foot": room(rect(66, 104, 98, 130, 3), "flags", edge=[("ip_crates", 3), ("gs_lantern_post", 5)]), "The Long Rack": room(rect(14, 62, 150, 84, 4), "flags", edge=_CASKS),
        "The Cooperage": room(rect(10, 92, 50, 124, 4), "planks", edge=[("ip_barrel_stack", 4), ("dh_barrels", 4), ("ip_ledger", 3)]), "The Speaker's Vault": room(rect(114, 92, 154, 124, 4), "rugs", edge=[("ip_bench", 3), ("ip_bench", 3), ("dm_candelabrum", 4)]),
        "The Mushroom Rows": room(rect(116, 28, 152, 54, 3), "loam", edge=[("cs_glow_mushrooms", 3), ("ip_crates", 3)]), "Open to the Sky": room(rect(44, 10, 108, 52, 6), "flags", edge=_BUNKS), "The Schoolroom": room(rect(10, 28, 38, 54, 3), "planks", edge=[("ip_bench", 3), ("ip_desk", 4), ("ip_bookcase", 4)]),
        "The Trapdoor": room(rect(12, 8, 38, 24, 3), "flags", edge=[("ip_crates", 3), ("ip_barrel_stack", 4)]), "_sky": room(rect(48, 8, 104, 22, 1), "sky", **_bare),
    },
    links=[([(82, 108), (82, 78)], 11, "flags"), ([(30, 96), (30, 78)], 9, "planks"), ([(134, 96), (134, 78)], 9, "flags"), ([(134, 66), (134, 50)], 9, "loam"), ([(24, 66), (24, 50)], 8, "planks"), ([(76, 66), (76, 48)], 11, "flags"), ([(24, 32), (24, 14)], 7, "flags"), ([(34, 40), (50, 40)], 7, "flags"), ([(102, 40), (120, 40)], 7, "flags")],
    pools=[], more_doors=[(24, 14)],
    floors={"flags": (CS + "cellar_flags", .66), "planks": (CS + "inn_planks", .75), "rugs": (CS + "patchwork_rugs", .46), "loam": (FT + "cavern_loam", .95), "sky": ("sky/ground/sk_cloud_sun", .74)}, solid_floors=("sky",),
    walls={"wall": (DW + "rock_wall", .55)}, glows=[("sky", (200, 218, 255), 8.0, .13)],
    bosses=[(30, 108, "Cooper Hask, Who Drinks With His Work"), (134, 108, "Madam Speaker, Who Has the Floor")], final="Madam Speaker, Who Has the Floor",
    dressing=[*each(5, ("gs_lantern_post", 40, 72), ("gs_lantern_post", 66, 72), ("gs_lantern_post", 98, 72), ("gs_lantern_post", 124, 72)), *each(4, ("ip_barrel_stack", 52, 66), ("dh_barrels", 56, 81), ("ip_barrel_stack", 110, 66), ("dh_barrels", 112, 81), ("cv_court_desk", 134, 98), ("na_clothes_nest", 60, 44), ("na_clothes_nest", 92, 44)),
              *each(3, ("ip_bench", 124, 114), ("ip_bench", 144, 114), ("ip_table_round", 70, 34), ("ip_table_round", 88, 36), ("ip_chair", 66, 36), ("ip_rocking_chair", 94, 34), ("ip_bench", 20, 40), ("ip_bench", 28, 40))],
    bits=[], chests=[(18, 116), (146, 34), (102, 46)],
)
PLANS[LOCKUP] = dict(
    seed=3102,
    rooms={
        "The Turnkey's Ring": room(poly((62, 50), (90, 50), (104, 64), (104, 92), (90, 106), (62, 106), (48, 92), (48, 64)), "flags", edge=[("gs_lantern_post", 5), ("cv_court_cage", 4)]), "The Soft Cells": room(rect(60, 116, 92, 146, 3), "flags", edge=_BUNKS),
        "The Kennels": room(rect(6, 60, 38, 98, 4), "straw", edge=[("cv_court_cage", 4), ("dw_bone_heap", 3), ("cv_court_cage", 4)]), "The Yard": room(rect(114, 58, 146, 100, 5), "dirt", edge=[("cv_court_cage", 4), ("ip_bench", 3)]),
        "The Water Gate": room(rect(58, 10, 94, 40, 4), "wet", edge=[("stv_barrel_stack", 3), ("sn_rope_coil", 3)]), "Solitary": room(rect(14, 14, 40, 40, 3), "flags", edge=[("cv_court_cage", 4)]), "The Governor's Room": room(rect(112, 14, 140, 40, 3), "planks", edge=[("ip_bookcase", 5), ("ip_desk", 4), ("dm_candelabrum", 4)]),
        "The Laundry": room(rect(110, 114, 140, 138, 3), "wet", edge=[("na_clothes_nest", 4), ("ip_crates", 3)]), "The Kitchen": room(rect(12, 114, 42, 138, 3), "flags", edge=[("dm_ogre_cookpot", 4), ("ip_barrel_stack", 3), ("ip_table_round", 3)]), "_eye": room(lobes((76, 78, 9, 9)), "dirt", **_bare),
    },
    links=[([(76, 120), (76, 100)], 11, "flags"), ([(34, 78), (54, 78)], 11, "straw"), ([(98, 78), (118, 78)], 11, "dirt"), ([(76, 56), (76, 34)], 11, "wet"), ([(28, 36), (28, 66)], 7, "flags"), ([(126, 36), (126, 62)], 7, "flags"), ([(28, 94), (28, 118)], 7, "straw"), ([(126, 96), (126, 118)], 7, "dirt"), ([(76, 14), (76, 6)], 6, "wet")],
    pools=[(66, 18, 4, 3, 0), (86, 18, 4, 3, 0)], more_doors=[(76, 6)], water=(DW + "brackish", 1.0, DW + "brackish", .7),
    floors={"flags": (PL + "cobble_road", .85), "straw": (DM + "ogre_straw", .7), "dirt": (PL + "farm_earth", .92), "wet": (PL + "mossy_flag", .74), "planks": (CS + "inn_planks", .7)}, walls={"wall": (DW + "rock_wall", .42)},
    bosses=[(22, 78, "Good Dog"), (130, 78, "Prisoner Eleven")], final="Prisoner Eleven",
    dressing=[*each(4, ("ip_chair", 76, 76), ("cv_court_cage", 60, 60), ("cv_court_cage", 92, 60), ("cv_court_cage", 60, 96), ("cv_court_cage", 92, 96), ("cv_court_cage", 66, 128), ("cv_court_cage", 86, 128)), *each(5, ("gs_lantern_post", 70, 86), ("gs_lantern_post", 82, 86)), *each(3, ("ip_bench", 122, 88), ("ip_bench", 138, 88), ("ip_ledger", 126, 24))],
    bits=[], chests=[(20, 20), (134, 132), (18, 132)],
)
PLANS[MOORINGS] = dict(
    seed=3103,
    rooms={
        "The Near Quay": room(rect(14, 100, 162, 128, 4), "quay", edge=_QUAY), "The Far Quay": room(rect(30, 12, 134, 38, 4), "quay", edge=_QUAY), "The Slip": room(rect(66, 46, 112, 96, 3), "boards", edge=[("ip_crates", 3), ("stv_barrel_stack", 3), ("sn_rope_coil", 3)]),
        "The Harbor Office": room(rect(132, 34, 168, 74, 4), "planks", edge=[("ip_bookcase", 5), ("ip_ledger", 3), ("ip_bookcase", 5), ("cs_scroll_crate", 3)]), "The Sailors' Chapel": room(rect(8, 44, 44, 82, 5), "wet", edge=[("ip_bench", 3), ("dm_candelabrum", 4)]), "_under_dock": room(rect(46, 34, 130, 108, 6), "black", **_bare),
        "The Rope Walk": room(rect(144, 82, 166, 104, 3), "boards", edge=[("sn_rope_coil", 3), ("stv_rope_coil", 3)]),
    },
    links=[([(89, 104), (89, 88)], 11, "boards"), ([(89, 52), (89, 32)], 11, "boards"), ([(26, 106), (26, 74)], 9, "quay"), ([(36, 50), (40, 30)], 9, "quay"), ([(128, 26), (146, 26), (146, 42)], 9, "quay"), ([(152, 70), (152, 110)], 9, "boards"), ([(150, 40), (150, 2)], 6, "planks")],
    pools=[], more_doors=[FAST], solid_floors=("black",),
    floors={"quay": (PL + "mossy_flag", .72), "boards": ("moonglade/ground/mg_boardwalk", .75), "planks": (CS + "inn_planks", .72), "wet": (PL + "mossy_flag", .5), "black": (FE + "river_deep", .5)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("black", (70, 120, 140), 3.0, .16)],
    bosses=[(89, 70, "What Came Up the Chain"), (152, 52, "The Harbormaster, Still Signing Them In")], heroic_bosses=[(26, 60, "The Bell Under the Harbor")], final="The Harbormaster, Still Signing Them In",
    dressing=[("ab_ship_ribs", 89, 60, 12, "core"), *each(4, ("cv_court_desk", 152, 44), ("stv_anchor", 60, 112), ("stv_dock_crane", 116, 114), ("stv_dock_crane", 60, 24), ("stv_anchor", 104, 24)), *each(5, ("stv_dock_lantern", 40, 104), ("stv_dock_lantern", 76, 104), ("stv_dock_lantern", 104, 104), ("stv_dock_lantern", 136, 104), ("stv_dock_lantern", 74, 34), ("stv_dock_lantern", 104, 34)),
              *each(3, ("ip_bench", 18, 68), ("ip_bench", 34, 68), ("stv_buoy", 48, 110), ("stv_rope_coil", 124, 108))],
    bits=[], chests=[(154, 122), (20, 122), (36, 20), (160, 90)],
)
PLANS[LARDER] = dict(
    seed=3104,
    rooms={"The Way In": room(lobes((58, 98, 13, 10)), "mud", edge=[("wt_root_knuckle", 4)]), "The Shelves": room(lobes((58, 62, 26, 20), (40, 70, 14, 12)), "mud", edge=[("ip_bookcase", 4), ("wt_rope_hooks", 4), ("ip_barrel_stack", 3), ("wt_root_knuckle", 4)]), "Tuesday": room(lobes((22, 34, 16, 14)), "moss", edge=[("egg_cocoon_hanging", 4), ("dw_bone_heap", 3)]),
           "The Pot": room(lobes((86, 34, 22, 18)), "moss", edge=[("dw_bone_heap", 3), ("fe_ogre_skull_totem", 4), ("wt_rope_hooks", 4)]), "The Wet End": room(lobes((96, 80, 14, 12)), "moss", edge=[("wt_mangrove_roots", 5)])},
    links=[([(58, 96), (58, 74)], 9, "mud"), ([(42, 60), (28, 42)], 8, "mud"), ([(72, 52), (82, 40)], 9, "mud"), ([(76, 70), (92, 78)], 8, "mud"), ([(34, 30), (54, 22), (72, 28)], 7, "moss")], pools=[(98, 82, 7, 5, 0), (18, 30, 5, 4, 0)], water=(FE + "reed_water", .7, FE + "river_deep", .5),
    floors={"mud": (FE + "river_mud", 1.05), "moss": (FT + "algae_mud", .92)}, walls={"wall": (DM + "wall_roots", .7)}, bosses=[(88, 32, "Grandmother Sedge")], final="Grandmother Sedge", fixed_spawns=False,
    dressing=[("dm_ogre_cookpot", 86, 24, 5, "core"), *each(4, ("wt_rope_hooks", 50, 58), ("wt_rope_hooks", 66, 60), ("ip_table_round", 58, 66)), *each(5, ("ps_bog_lantern_post", 48, 90), ("ps_bog_lantern_post", 72, 44))], bits=[], chests=[(16, 26), (104, 76), (32, 72)],
)
PLANS[EMBER] = dict(
    seed=3105,
    rooms={"The Way In": room(lobes((62, 102, 13, 10)), "ash", edge=[("dw_bone_heap", 3)]), "The First Nest": room(lobes((36, 68, 22, 18)), "ash", edge=[("den_egg_cluster", 4), ("den_eggshell_pile", 3), ("fe_egg_cluster", 4)]), "The Second Nest": room(lobes((92, 72, 20, 17)), "ash", edge=[("den_egg_cluster", 4), ("den_eggshell_pile", 3)]),
           "The Warm One": room(lobes((62, 30, 32, 19)), "ember", edge=[("fe_egg_cluster", 5), ("den_egg_cluster", 5), ("den_eggshell_pile", 3)])},
    links=[([(58, 98), (44, 78)], 9, "ash"), ([(68, 98), (84, 82)], 9, "ash"), ([(40, 56), (48, 40)], 9, "ember"), ([(88, 60), (78, 40)], 9, "ember"), ([(54, 70), (76, 72)], 8, "ash")], pools=[(34, 66, 7, 5, 0), (94, 72, 6, 5, 0), (40, 24, 5, 4, 0), (86, 24, 5, 4, 0)], water=("searing_gorge/materials/sg_molten", .9, "searing_gorge/materials/sg_molten", 1.0), solid_pools=True,
    floors={"ash": (DW + "ash_floor", .8), "ember": (DM + "ogre_ash", .95)}, walls={"wall": (DW + "rock_wall", .4)}, glows=[("pool", (255, 130, 50), 6.0, .4)], bosses=[(62, 28, "The Broody One")], final="The Broody One", fixed_spawns=False,
    dressing=[*each(5, ("fe_egg_cluster", 52, 22), ("fe_egg_cluster", 74, 22)), *each(4, ("den_eggshell_pile", 62, 60), ("dw_bone_heap", 62, 84))], bits=[], chests=[(22, 60), (106, 66)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
CM, RK, CR, SC = "Cellar Militia", "Rat-Keeper", "Cask Rat", "Seconder of Motions"
TR, HD, LF, PG = "Trusty With a Club", "Lock-Up Hound", "Lifer", "Warder on the Wrong Side"
MC, DS, TC, BE = "Mooring Crab", "Drowned Stevedore", "Tide-Clerk", "Bilge Lurker"
TRASH = {
    CELLARS: [(82, 96, 41, (CM, CM, RK, CR)), (58, 74, 41, (RK, CR, CR, CR)), (36, 72, 41, (CM, RK, CR, SC)), (106, 74, 41, (SC, CM, CM, RK)), (132, 72, 42, (SC, SC, CM, CM)), (134, 40, 42, (RK, CR, CR, CM, RK)), (24, 42, 42, (SC, SC, CM, RK)), (62, 40, 42, (CM, CM, SC, SC)), (92, 40, 42, (CM, RK, SC, CR, CR)), (26, 18, 42, (CM, CM, CM, SC))],
    LOCKUP: [(76, 128, 42, (TR, LF, LF, HD)), (76, 100, 42, (TR, TR, LF, PG)), (56, 76, 43, (HD, HD, TR, LF)), (96, 76, 43, (LF, LF, PG, TR)), (28, 48, 43, (PG, PG, LF, TR)), (28, 124, 42, (LF, TR, TR, HD)), (126, 126, 42, (LF, LF, PG, HD)), (126, 32, 43, (PG, PG, TR, TR, LF)), (76, 60, 43, (HD, HD, HD, TR)), (76, 28, 43, (PG, LF, LF, TR, HD))],
    MOORINGS: [(60, 118, 43, (DS, DS, MC, BE)), (30, 114, 43, (MC, MC, DS, DS)), (118, 118, 43, (DS, TC, TC, MC)), (148, 116, 43, (BE, BE, DS, TC)), (89, 92, 43, (MC, BE, DS, DS)), (26, 88, 44, (TC, DS, DS, BE)), (56, 24, 44, (DS, DS, TC, TC, MC)), (89, 26, 44, (BE, BE, MC, TC)), (120, 24, 44, (TC, TC, DS, DS)), (154, 90, 44, (TC, DS, MC, DS))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": 5, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {CELLARS: "cellars", LOCKUP: "lockup", MOORINGS: "moorings", LARDER: "larder", EMBER: "emberden"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="dustwallow_" + _s, baked=f"assets/tiles/dustwallow/baked_{_s}",
              packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .24}, particles=_DUST))
KIT = CaveKit("dustwallow_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
