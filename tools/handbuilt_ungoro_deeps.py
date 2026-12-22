"""
Hand-built: Un'Goro's two dungeons and three caves (docs/ungoro_brief.md). Kyle, 21 Dec 2026: "A Titan ruin" and "one
inside the volcano", "plus smaller caves". Every floor is a different shape, and none of them is a spiral.

THE HALL OF SORTING (208x168, 53-55), off the Understory. The plan is a pair of scales: the way in is the foot, the Long
Count is the post, the Beam runs across the top of it, and a pan hangs off each end. What the Titans kept went west, what
they locked up went east, and what they threw away is at the bottom of the west pan. The hive has come up into the east.
    The Intake .............. south                              1 The Intake Warden
    The Long Count .......... the post
    The Specimen Stacks ..... west                               2 Curator Threnn
    The Reject Pit .......... south-west, under the Stacks       3 The Discard
    The Locked Row .......... east                               4 Specimen Forty-One
    The Breach .............. south-east, under the Row          5 Vanguard Ix'zara
    The Scales .............. the middle of the Beam             6 The Twin Weights
    The Seat of Kinds ....... north                              7 The Arbiter of Kinds
    The Index ............... north-west, no boss
    The Uncounted Room ...... north-east                         The First Entry (heroic only)

THE PLUME'S THROAT (180x176, 52-55), inside the volcano. A ring of ledges round a lake of fire: left or right, it doesn't
matter which, and the ways meet again at the back.
    The Ash Mouth ........... south
    The Vent Rookery ........ south-west                         1 Cindershriek
    The Slag Shelf .......... south-east                         2 Blazerunner
    The Plated Den .......... west                               3 Magmaplate
    The Burning Seep ........ east                               4 Smotherpitch
    The Lake of Fire ........ the middle, with a crust bridge over it
    The Dug Gallery ......... north-west                         5 Hivebreaker Kryzz
    The Heart of the Plume .. north                              6 The Plume
    The Cold Chimney ........ north-east                         The Last Eruption (heroic only)

THE DRIPPING SEEP (112x92, 49-50), off the Basin's tar pits: a forked tunnel round a black pool.
THE STEAMING HOLLOW (112x92, 51-52), behind the Run's hot springs: a stair of warm pools with a room either side.
THE GLASS PIPES (120x84, 53-54), off the Cinder Fields: three lava tubes side by side, knocked through into each other.

THE BUILDING is Dire Maul's (tools/handbuilt_dire_maul.py: rooms, links, packs, dressing), run on this file's plans.
HARD CONTRACTS (world/portal_manager.py): DOOR and START below, one door each.
"""
import importlib.util
from pathlib import Path

HALL, THROAT = "The Hall of Sorting", "The Plume's Throat"
SEEP, HOLLOW, PIPES = "The Dripping Seep", "The Steaming Hollow", "The Glass Pipes"
DUNGEONS = (HALL, THROAT)
CAVES = (SEEP, HOLLOW, PIPES)
FLOORS = DUNGEONS + CAVES
REGION = {HALL: "The Understory", THROAT: "Fire Plume Ridge", SEEP: "The Lakkari Basin", HOLLOW: "The Terror Run",
          PIPES: "Fire Plume Ridge"}
SLUG = {HALL: "ungoro_hall", THROAT: "ungoro_throat", SEEP: "ungoro_seep", HOLLOW: "ungoro_hollow", PIPES: "ungoro_pipes"}
BAKED = {f: f"assets/tiles/ungoro/baked_{SLUG[f][7:]}" for f in FLOORS}
LEVELS = {HALL: (53, 55), THROAT: (52, 55), SEEP: (49, 50), HOLLOW: (51, 52), PIPES: (53, 54)}
SIZE = {HALL: (208, 168), THROAT: (180, 176), SEEP: (112, 92), HOLLOW: (112, 92), PIPES: (120, 84)}
DOOR = {HALL: (104, 167), THROAT: (90, 175), SEEP: (0, 46), HOLLOW: (56, 91), PIPES: (0, 42)}
START = {HALL: (104, 163), THROAT: (90, 171), SEEP: (4, 46), HOLLOW: (56, 87), PIPES: (4, 42)}
DESC = {
    HALL: "The Titans' sorting hall: carved stone, a floor that hums, and a voice in the walls that keeps asking what you "
          "are. It doesn't sound like it minds what the answer is.",
    THROAT: "The inside of the volcano, where it's never properly gone out. The ledges run round a lake of fire, and the "
            "whole place breathes in and out about once a minute.",
    SEEP: "A tunnel behind the tar pits where the tar comes from. It drips off the roof, and it doesn't always stay "
          "where it lands.",
    HOLLOW: "A cave behind the hot springs, warm as a bath and full of steam. Something in here has worked out that "
            "nobody can see it coming.",
    PIPES: "Three lava tubes side by side, with glass for walls. When the wind's right they sing, and when it isn't you "
           "can hear wings.",
}


def _engine():
    """Dire Maul's builder, as its own copy, so this file's plans never touch Dire Maul's."""
    spec = importlib.util.spec_from_file_location("ungoro_dungeon_engine", Path(__file__).with_name("handbuilt_dire_maul.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


DM = _engine()
room, rect, lobes, R = DM.room, DM.rect, DM.lobes, DM.R
PLAN = {}

PLAN[HALL] = dict(
    rooms={
        "The Intake": room(rect(82, 138, 126, 165, 4), "slabs"),
        "_the intake ring": room(lobes((104, 150, 9, 7)), "runes"),
        "The Long Count": room(rect(92, 84, 116, 130, 2), "temple"),
        "_the counting line": room(rect(101, 84, 107, 130), "runes"),
        "The Beam": room(rect(26, 56, 182, 78, 3), "temple"),
        "_the beam's line": room(rect(30, 65, 178, 69), "bronze"),
        "The Scales": room(rect(82, 48, 126, 84, 7), "inlay"),
        "_the balance point": room(lobes((104, 66, 10, 9)), "runes"),
        "The Seat of Kinds": room(rect(78, 6, 130, 36, 7), "inlay"),
        "_the seat's ring": room(lobes((104, 18, 12, 8)), "runes"),
        "The Specimen Stacks": room(rect(22, 86, 62, 114, 3), "slabs"),
        "The Reject Pit": room(lobes((42, 142, 27, 19), (24, 134, 12, 10)), "rubble", wall="wall_rock"),
        "The Locked Row": room(rect(146, 86, 186, 114, 3), "slabs"),
        "The Breach": room(lobes((166, 142, 27, 19), (186, 132, 12, 11)), "resin", wall="wall_hive"),
        "The Index": room(rect(22, 12, 62, 42, 4), "bronze"),
        "The Uncounted Room": room(rect(148, 12, 186, 42, 6), "inlay"),
    },
    links=[([(104, 167), (104, 160)], 4, "slabs", R), ([(104, 138), (104, 130)], 8, "temple", R),
           ([(104, 86), (104, 78)], 8, "temple", R), ([(104, 48), (104, 36)], 7, "inlay", R),
           ([(42, 78), (42, 86)], 7, "slabs", R), ([(42, 114), (42, 126)], 7, "rubble", R),
           ([(166, 78), (166, 86)], 7, "slabs", R), ([(166, 114), (166, 126)], 7, "resin", R),
           ([(42, 56), (42, 42)], 6, "bronze", R), ([(166, 56), (166, 42)], 6, "inlay", R)],
    cells=[(4, 94, 12, 102), (196, 94, 204, 102), (138, 146, 146, 154), (68, 20, 75, 27)],
    cell_links=[([(24, 98), (10, 98)], 2), ([(184, 98), (198, 98)], 2), ([(124, 150), (140, 150)], 2), ([(60, 24), (70, 24)], 2)],
    rocks=[(94, 92, 96, 94), (112, 92, 114, 94), (94, 104, 96, 106), (112, 104, 114, 106), (94, 116, 96, 118), (112, 116, 114, 118),
           (60, 58, 62, 61), (60, 73, 62, 76), (146, 58, 148, 61), (146, 73, 148, 76), (34, 96, 36, 104), (48, 96, 50, 104),
           (158, 96, 160, 104), (172, 96, 174, 104)], pools=[], pool_kind=None,
    bosses=[(104, 150, "The Intake Warden"), (42, 106, "Curator Threnn"), (42, 142, "The Discard"), (166, 106, "Specimen Forty-One"),
            (168, 142, "Vanguard Ix'zara"), (104, 66, "The Twin Weights"), (104, 18, "The Arbiter of Kinds")],
    final="The Arbiter of Kinds", heroic_bosses=[(167, 26, "The First Entry")],
    dressing=[
        *[("vy_rune_pillar_lit", x, y, 6, "core") for x in (88, 120) for y in (146, 160)],
        *[("vy_rune_pillar", x, y, 6, "core") for x in (36, 74, 134, 172) for y in (62, 76)],
        ("ud_specimen_rack", 28, 91, 4, "core"), ("ud_specimen_rack", 42, 91, 4, "core"), ("ud_specimen_rack", 56, 91, 4, "core"),
        ("ud_specimen_rack", 28, 111, 4, "core"), ("ud_specimen_rack", 56, 111, 4, "core"), ("ud_cocooned_shape", 42, 98, 4, "core"),
        ("den_leg_bones", 30, 136, 3, "core"), ("sn_rib_bones", 54, 136, 4, "core"), ("ds_kodo_ribcage", 32, 150, 5, "core"),
        ("fe_bone_pile", 56, 150, 3, "core"), ("ds_kodo_spine", 22, 132, 4, "core"), ("fe_dug_relics", 44, 156, 3, "core"),
        ("rf_prison_cage", 152, 91, 4, "core"), ("rf_prison_cage", 166, 91, 4, "core"), ("rf_prison_cage", 180, 91, 4, "core"),
        ("rf_prison_cage", 152, 111, 4, "core"), ("rf_prison_cage", 180, 111, 4, "core"),
        ("wd_egg_cluster", 150, 138, 3, "core"), ("wd_resin_column", 184, 146, 5, "core"), ("wd_egg_cluster", 176, 152, 3, "core"),
        ("wd_dirt_heap", 156, 152, 3, "core"), ("wd_resin_pillar", 190, 128, 5, "core"), ("ud_masonry_rubble", 160, 130, 4, "core"),
        ("sk_orbiting_ruins", 90, 56, 5, "core"), ("sk_orbiting_ruins", 118, 56, 5, "core"),
        ("vy_rune_pillar_lit", 90, 80, 6, "core"), ("vy_rune_pillar_lit", 118, 80, 6, "core"),
        *[("vy_rune_pillar_lit", x, y, 7, "core") for x in (86, 122) for y in (14, 32)], ("sk_giant_head", 104, 11, 6, "core"),
        ("sk_rune_plate", 30, 20, 3, "core"), ("sk_rune_plate", 42, 20, 3, "core"), ("sk_rune_plate", 54, 20, 3, "core"),
        ("sk_obelisk", 30, 36, 5, "core"), ("sk_obelisk", 54, 36, 5, "core"), ("sk_buried_machine", 42, 32, 4, "core"),
        ("sk_dormant_golem", 154, 22, 5, "core"), ("sk_dormant_golem", 180, 22, 5, "core"), ("sk_golem_core", 154, 38, 3, "core"),
        ("sk_golem_core", 180, 38, 3, "core"),
    ],
)

PLAN[THROAT] = dict(
    rooms={
        "The Ash Mouth": room(lobes((90, 162, 20, 12), (90, 150, 12, 9)), "ash"),
        "The Vent Rookery": room(lobes((38, 146, 26, 18), (24, 132, 14, 12)), "ash"),
        "_the yellow vents": room(lobes((22, 142, 7, 5), (27, 138, 4, 4)), "sulphur"),
        "_the second vent": room(lobes((54, 150, 5, 4)), "sulphur"),
        "_the burned nests": room(lobes((36, 134, 8, 5), (44, 140, 6, 4)), "basalt"),
        "The Slag Shelf": room(lobes((142, 146, 26, 18), (158, 132, 14, 12)), "scoria"),
        "_the slag heap": room(lobes((156, 150, 8, 6), (150, 155, 5, 4)), "basalt"),
        "_the hot slag": room(lobes((136, 140, 9, 6), (128, 146, 6, 5)), "crust"),
        "The Plated Den": room(lobes((28, 92, 20, 22), (38, 108, 14, 10)), "basalt"),
        "_where it sleeps": room(lobes((26, 94, 9, 8), (33, 89, 6, 5)), "crust"),
        "_the den's ash": room(lobes((36, 108, 8, 5), (18, 80, 6, 5)), "ash"),
        "The Burning Seep": room(lobes((152, 92, 20, 22), (142, 108, 14, 10)), "tarmud"),
        "_the seep's scale": room(lobes((160, 102, 7, 6), (142, 108, 7, 4)), "scoria"),
        "The Lake of Fire": room(lobes((90, 98, 38, 30)), "crust"),
        "The Dug Gallery": room(lobes((40, 44, 28, 17), (22, 54, 13, 11)), "resin", wall="wall_hive"),
        "_the broken floor": room(lobes((52, 48, 9, 6), (58, 42, 6, 5)), "scoria", wall="wall_hive"),
        "_the dug dirt": room(lobes((24, 52, 7, 5)), "cavemud", wall="wall_hive"),
        "The Heart of the Plume": room(lobes((92, 28, 27, 20), (92, 44, 16, 10)), "crust"),
        "_the heart's rock": room(lobes((92, 28, 15, 11)), "basalt"),
        "_the heart itself": room(lobes((92, 26, 8, 6)), "molten"),
        "The Cold Chimney": room(lobes((150, 42, 20, 17), (160, 30, 11, 10)), "basalt"),
        "_the old ash": room(lobes((156, 34, 9, 7), (142, 48, 7, 5)), "ash"),
    },
    links=[([(90, 175), (90, 166)], 4, "ash", R), ([(76, 156), (56, 150)], 7, "ash", R), ([(104, 156), (124, 150)], 7, "ash", R),
           ([(90, 146), (90, 122)], 7, "scoria", R), ([(28, 130), (28, 112)], 7, "basalt", R),
           ([(152, 130), (152, 112)], 7, "scoria", R), ([(44, 94), (58, 96)], 7, "basalt", R),
           ([(136, 94), (122, 96)], 7, "scoria", R), ([(28, 74), (30, 58)], 7, "resin", R),
           ([(152, 74), (150, 56)], 6, "basalt", R), ([(62, 42), (72, 34)], 7, "resin", R),
           ([(90, 74), (92, 50)], 7, "crust", R)],
    cells=[(4, 158, 12, 166), (168, 158, 176, 166), (66, 60, 74, 67), (122, 22, 129, 30)],
    cell_links=[([(22, 152), (10, 160)], 2), ([(158, 152), (170, 160)], 2), ([(82, 72), (72, 65)], 2), ([(116, 27), (124, 26)], 2)],
    rocks=[],
    pools=[(71, 86, 15.0, 10.5, 0.25), (109, 86, 15.0, 10.5, -0.25), (71, 111, 15.0, 10.5, -0.25), (109, 111, 15.0, 10.5, 0.25),
           (74, 20, 5.0, 4.0, 0.0), (111, 20, 5.0, 4.0, 0.0), (160, 84, 5.0, 4.0, 0.0), (134, 140, 5.0, 3.5, 0.0)],
    pool_kind="lava",
    bosses=[(36, 146, "Cindershriek"), (146, 148, "Blazerunner"), (28, 94, "Magmaplate"), (150, 94, "Smotherpitch"),
            (40, 44, "Hivebreaker Kryzz"), (92, 26, "The Plume")],
    final="The Plume", heroic_bosses=[(152, 42, "The Last Eruption")],
    dressing=[
        ("st_steam_vents", 78, 164, 4, "core"), ("st_steam_vents", 102, 164, 4, "core"), ("st_obsidian_boulder", 90, 154, 3, "core"),
        ("fe_hippogryph_nest", 24, 128, 5, "core"), ("fe_hippogryph_nest", 48, 138, 5, "core"), ("st_harpy_nest", 30, 156, 4, "core"),
        ("st_fumarole", 20, 142, 4, "core"), ("den_leg_bones", 44, 154, 3, "core"), ("st_fumarole", 54, 150, 4, "core"),
        ("rf_lava_stalagmite", 128, 152, 4, "core"), ("rf_obsidian_spikes", 160, 146, 4, "core"), ("rf_lava_fissure", 152, 158, 3, "core"),
        ("rf_lava_stalagmite", 162, 128, 4, "core"), ("st_pumice_pile", 136, 158, 3, "core"),
        ("ds_kodo_ribcage", 20, 84, 5, "core"), ("sn_rib_bones", 38, 84, 4, "core"), ("st_obsidian_boulder", 16, 100, 4, "core"),
        ("st_obsidian_boulder", 42, 110, 4, "core"), ("rf_obsidian_spikes", 34, 76, 4, "core"),
        ("st_fumarole", 140, 84, 4, "core"), ("den_leg_bones", 164, 98, 3, "core"), ("st_obsidian_boulder", 146, 108, 4, "core"),
        ("rf_lava_fissure", 142, 98, 3, "core"),
        ("rf_lava_stalagmite", 90, 80, 4, "core"), ("rf_lava_stalagmite", 90, 118, 4, "core"), ("st_obsidian_boulder", 58, 100, 3, "core"),
        ("st_obsidian_boulder", 122, 100, 3, "core"),
        ("wd_egg_cluster", 26, 40, 3, "core"), ("wd_resin_column", 54, 34, 5, "core"), ("wd_egg_cluster", 52, 54, 3, "core"),
        ("wd_dirt_heap", 18, 50, 3, "core"), ("wd_resin_mound", 40, 32, 4, "core"), ("wd_chitin_pile", 30, 56, 3, "core"),
        ("rf_lava_stalagmite", 78, 36, 4, "core"), ("rf_lava_stalagmite", 106, 36, 4, "core"), ("st_cinder_cone", 92, 14, 7, "core"),
        ("rf_obsidian_spikes", 84, 48, 4, "core"), ("rf_obsidian_spikes", 101, 48, 4, "core"),
        ("st_obsidian_boulder", 138, 36, 4, "core"), ("st_obsidian_boulder", 164, 48, 4, "core"), ("st_pumice_pile", 142, 52, 3, "core"),
        ("ud_stalagmites", 158, 26, 4, "core"),
    ],
)

PLAN[SEEP] = dict(
    rooms={
        "The Drip": room(lobes((14, 46, 13, 10)), "cavemud"),
        "The Upper Fork": room(lobes((42, 24, 17, 12), (30, 30, 10, 8)), "cavemud"),
        "The Bone Shelf": room(lobes((44, 70, 19, 13), (30, 64, 10, 8)), "wetrock"),
        "The Black Pool": room(lobes((84, 46, 23, 24), (72, 30, 12, 10), (72, 64, 12, 10)), "tarmud"),
    },
    links=[([(0, 46), (8, 46)], 4, "cavemud", R), ([(20, 40), (32, 30)], 6, "cavemud", R), ([(20, 52), (32, 64)], 6, "cavemud", R),
           ([(56, 24), (70, 28)], 6, "cavemud", R), ([(60, 70), (70, 66)], 6, "wetrock", R)],
    cells=[(44, 42, 52, 50), (98, 6, 106, 13)], cell_links=[([(42, 34), (47, 44)], 2), ([(92, 26), (101, 12)], 2)],
    rocks=[(66, 45, 68, 49)], pools=[(86, 38, 9.0, 6.0, 0.2), (40, 24, 4.0, 3.0, 0.0), (90, 60, 6.0, 4.0, 0.0)], pool_kind="tar",
    bosses=[(44, 72, "Old Stickfast"), (98, 50, "The Swallowed")], final="The Swallowed", heroic_bosses=[],
    dressing=[
        ("den_leg_bones", 36, 76, 3, "core"), ("ds_kodo_ribcage", 52, 66, 5, "core"), ("sn_rib_bones", 34, 64, 4, "core"),
        ("ud_stalagmites", 10, 40, 4, "core"), ("ud_stalagmites", 48, 18, 4, "core"), ("st_moss_boulder", 30, 34, 3, "core"),
        ("ds_kodo_spine", 74, 58, 4, "core"), ("stv_tree_dead_giant", 74, 40, 7, "core"), ("ud_stalagmites", 102, 40, 4, "core"),
        ("den_leg_bones", 96, 64, 3, "core"),
    ],
)

PLAN[HOLLOW] = dict(
    rooms={
        "The Warm Mouth": room(lobes((56, 80, 17, 10)), "wetrock"),
        "The Stepped Pools": room(lobes((56, 54, 25, 15), (56, 32, 20, 14), (56, 14, 14, 9)), "travertine"),
        "Simmer's Bath": room(lobes((17, 44, 14, 16)), "glow"),
        "The White Nest": room(lobes((95, 40, 14, 18)), "travertine"),
    },
    links=[([(56, 91), (56, 84)], 4, "wetrock", R), ([(56, 72), (56, 66)], 8, "travertine", R), ([(34, 50), (26, 47)], 6, "glow", R),
           ([(78, 50), (86, 46)], 6, "travertine", R), ([(56, 42), (56, 20)], 8, "travertine", R)],
    cells=[(84, 76, 92, 83), (24, 8, 32, 15)], cell_links=[([(70, 80), (87, 80)], 2), ([(44, 14), (29, 12)], 2)],
    rocks=[], pools=[(46, 56, 7.0, 4.5, 0.2), (68, 52, 6.0, 4.0, 0.0), (48, 33, 6.0, 4.0, 0.0), (65, 30, 5.0, 4.0, 0.0),
                     (56, 11, 6.0, 3.5, 0.0), (12, 38, 5.0, 4.0, 0.0)], pool_kind="spring",
    bosses=[(18, 48, "Grandmother Simmer"), (96, 42, "Whitescald")], final="Whitescald", heroic_bosses=[],
    dressing=[
        ("st_steam_vents", 44, 80, 4, "core"), ("st_steam_vents", 40, 48, 4, "core"), ("st_steam_vents", 74, 58, 4, "core"),
        ("wt_glow_ferns", 14, 56, 3, "core"), ("ud_shroom_cluster_blue", 24, 36, 5, "core"), ("wt_glow_ferns", 26, 54, 3, "core"),
        ("stv_raptor_nest", 96, 32, 4, "core"), ("den_leg_bones", 90, 50, 3, "core"), ("sn_rib_bones", 102, 48, 4, "core"),
        ("ud_stalagmites", 40, 30, 4, "core"), ("ud_stalagmites", 72, 38, 4, "core"),
    ],
)

PLAN[PIPES] = dict(
    rooms={
        "The Long Pipe": room(rect(4, 34, 112, 48, 5), "basalt"),
        "The Singing Pipe": room(rect(22, 8, 114, 24, 6), "glass"),
        "The Broken Pipe": room(rect(14, 58, 104, 76, 6), "scoria"),
    },
    links=[([(0, 42), (8, 42)], 4, "basalt", R), ([(36, 36), (36, 22)], 7, "glass", R), ([(98, 36), (98, 22)], 7, "glass", R),
           ([(26, 46), (26, 60)], 7, "scoria", R), ([(80, 46), (80, 60)], 7, "scoria", R)],
    cells=[(108, 62, 116, 70), (6, 12, 14, 20)], cell_links=[([(102, 67), (110, 67)], 2), ([(24, 16), (12, 16)], 2)],
    rocks=[(60, 40, 64, 42), (68, 12, 71, 15), (54, 66, 57, 70)],
    pools=[(44, 72, 6.0, 3.0, 0.0), (72, 62, 5.0, 3.0, 0.0), (106, 38, 3.0, 3.0, 0.0)], pool_kind="lava",
    bosses=[(86, 16, "The Glasswing Matron"), (96, 68, "Kilnback")], final="Kilnback", heroic_bosses=[],
    dressing=[
        ("st_obsidian_boulder", 18, 38, 3, "core"), ("st_obsidian_boulder", 52, 46, 3, "core"), ("rf_obsidian_spikes", 88, 38, 4, "core"),
        ("rf_obsidian_spikes", 48, 14, 4, "core"), ("rf_obsidian_spikes", 106, 14, 4, "core"), ("wd_egg_cluster", 76, 20, 3, "core"),
        ("wd_egg_cluster", 94, 12, 3, "core"), ("rf_lava_stalagmite", 34, 64, 4, "core"), ("rf_lava_stalagmite", 66, 74, 4, "core"),
        ("st_pumice_pile", 90, 74, 3, "core"), ("st_fumarole", 18, 70, 4, "core"),
    ],
)

for _k in ("PLAN", "SIZE", "SLUG", "BAKED", "DESC", "DOOR", "START"):
    setattr(DM, _k, globals()[_k])
DM.FLOORS = FLOORS
BOSSES, SKIPPED = DM.BOSSES, DM.SKIPPED
regions = DM.regions


def build_floor(name):
    zone, b = DM.build_floor(name)
    zone.region = REGION[name]
    zone.is_cave = True
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


# --------------------------------------------------------------------------------------------- the packs
def trash(name):
    """Packs of four and five in the dungeons, three and four in the caves, each given as a spot and who's in it."""
    DR, AS, ST, SA, CH = "Hall Drone", "Stone Assessor", "Held Stalker", "Held Sailback", "Cast-Off Chimaera"
    BW, BS = "Breach Warrior", "Breach Swarmer"
    CI, SL, FL, TC, PB = "Throat Cinder", "Throat Slagguard", "Vent Fledgling", "Burning Tar Crawler", "Kiln-Plated Beast"
    DW, DS = "Deep-Dug Worker", "Deep-Dug Stinger"
    rows = {
        HALL: [
            (53, 104, 122, (DR, DR, AS, DR)), (53, 104, 100, (AS, DR, AS, DR)), (54, 70, 67, (AS, DR, DR, AS)),
            (54, 136, 67, (AS, DR, DR, AS)), (54, 40, 67, (DR, AS, DR, DR)), (54, 168, 67, (DR, AS, DR, DR)),
            (54, 30, 100, (ST, SA, DR, ST)), (54, 56, 100, (ST, SA, ST, DR)), (54, 30, 132, (CH, ST, CH, ST)),
            (54, 58, 142, (CH, SA, CH, ST)), (54, 152, 100, (ST, ST, SA, AS)), (54, 180, 100, (SA, ST, SA, AS)),
            (54, 156, 144, (BW, BS, BS, BW)), (54, 186, 134, (BS, BW, BS, BS, BS)), (54, 42, 28, (AS, DR, AS, DR)),
            (55, 104, 42, (AS, AS, DR, DR)),
        ],
        THROAT: [
            (52, 90, 158, (CI, CI, SL, CI)), (52, 60, 150, (FL, FL, CI, FL)), (52, 24, 132, (FL, FL, FL, CI)),
            (52, 122, 150, (SL, CI, CI, SL)), (52, 158, 130, (SL, SL, CI, CI)), (53, 90, 130, (CI, SL, CI, CI)),
            (53, 28, 118, (PB, CI, PB, CI)), (53, 38, 106, (PB, PB, CI, CI)), (53, 152, 118, (TC, SL, TC, CI)),
            (53, 142, 106, (TC, TC, CI, TC)), (53, 60, 98, (SL, CI, SL, CI)), (53, 120, 98, (TC, SL, CI, SL)),
            (54, 90, 96, (SL, SL, CI, CI, CI)), (54, 28, 64, (DW, DS, DW, DS)), (54, 56, 46, (DS, DS, DW, DW)),
            (54, 91, 62, (CI, SL, SL, CI)), (55, 151, 66, (SL, CI, SL, CI)),
        ],
        SEEP: [(49, 14, 44, ("Seep Lurker", "Seep Lurker", "Tar-Web Spinner")), (49, 40, 28, ("Seep Lurker", "Seep Crawler", "Tar-Web Spinner")),
               (49, 32, 62, ("Tar-Web Spinner", "Seep Crawler", "Tar-Web Spinner")), (50, 74, 28, ("Seep Crawler", "Seep Lurker", "Seep Lurker")),
               (50, 74, 66, ("Seep Crawler", "Seep Crawler", "Tar-Web Spinner"))],
        HOLLOW: [(51, 56, 76, ("Steam Wisp", "Scald-Shell Crab", "Steam Wisp")), (51, 58, 60, ("Scald-Shell Crab", "Steam Wisp", "Scald-Shell Crab")),
                 (51, 34, 52, ("Hollow Stalker", "Steam Wisp", "Hollow Stalker")), (52, 80, 48, ("Hollow Stalker", "Hollow Stalker", "Steam Wisp")),
                 (52, 56, 36, ("Hollow Stalker", "Scald-Shell Crab", "Steam Wisp"))],
        PIPES: [(53, 22, 42, ("Glass Crawler", "Pipe Sailback", "Glass Crawler")), (53, 50, 41, ("Pipe Sailback", "Pipe Stinger", "Glass Crawler")),
                (53, 38, 16, ("Pipe Stinger", "Pipe Stinger", "Glass Crawler")), (54, 60, 18, ("Pipe Stinger", "Pipe Stinger", "Pipe Stinger")),
                (53, 32, 68, ("Pipe Sailback", "Glass Crawler", "Pipe Sailback")), (54, 66, 68, ("Pipe Sailback", "Pipe Sailback", "Glass Crawler")),
                (54, 90, 43, ("Glass Crawler", "Pipe Stinger", "Pipe Sailback"))],
    }[name]
    return [[(x + dx, y + dy, m, lvl) for m, (dx, dy) in zip(who, DM._SPREAD)] for (lvl, x, y, who) in rows]


def trash_names(floors=FLOORS):
    return {m for f in floors for p in trash(f) for (_x, _y, m, _l) in p}


_HOT = dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
            particles={"sprites": ["p_ember"], "count": 10, "size": 0.35, "fall": -8, "wind": 1, "sway": 8, "spin": 0})
EFFECTS = {
    HALL: dict(shade={"layer": "shade_cave_vignette", "strength": 0.2},
               particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.35, "fall": -2, "wind": 0, "sway": 5, "spin": 0}),
    THROAT: _HOT, PIPES: _HOT,
    SEEP: dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}),
    HOLLOW: dict(shade={"layer": "shade_cave_vignette", "strength": 0.16},
                 weather=[{"layer": "atm_swamp_mist", "strength": 0.2, "floor": 0.3, "tile": 14, "speed": (1, -3)}]),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    avoid = [DOOR[name]] + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
    attach_packs(zone, [DM._snap(zone, p) for p in trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in getattr(zone, "chest_spots", []):
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS[name].items():
        setattr(zone, k, list(v) if isinstance(v, list) else dict(v))
    return zone


if __name__ == "__main__":
    for f, z in build_all().items():
        bad = [(x, y, m) for p in trash(f) for (x, y, m, _l) in p if not z.is_walkable(x, y)]
        print(f, z.width, "x", z.height, "| bosses", len(z.boss_positions), "+", len(z.heroic_boss_positions), "| packs",
              len(trash(f)), "| in walls or props", bad)
    print("skipped", SKIPPED)
