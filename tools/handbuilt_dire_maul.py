"""
Hand-built DIRE MAUL, levels 58-60: the High Wilderness's great dungeon, behind the gate the Gordunni are digging at
(docs/dire_maul_brief.md; Kyle, 21 Dec 2026: "Three wings plus a deep floor", "All three 58-60", "6 each", the classic
cast plus new ones, and "Time slipped inside"). Built the way Maraudon is: a mouth with no monsters and a door to each
wing, and each wing is a dungeon of its own.

THE IDEA. When the Integration hit, time slipped inside Eldre'Thalas. Most of the city is a ruin. Some of its rooms are
still the last evening before the world broke: whole, polished and lit, with living Highborne in them who don't know it's
over. Every room below says which it is ("when"), and the floor, the walls and the dressing follow from that, so the
party can read it off the ground.

These are BUILT places, not caves: halls, courts, avenues and terraces with square corners, and only the gardens have
gone soft at the edges.

DIRE MAUL (104x84, no monsters) .... the Broken Court, behind the gate. East to the Warpwood Quarter, west to the Capital
                                      Gardens, north to the Gordok Commons, and the great stair down behind the stopped
                                      clock, which opens once all three of its hands are back.

DIRE MAUL: THE WARPWOOD QUARTER (208x164), the gardens, entered from the west
    The Garden Gate ............. the way in
    The Imp's Run ............... north-west                     1 Pusillin
    The Broken Terraces ......... the great sunk garden, the middle west
    The Weaver's Bower .......... north                          2 Lethtendris
    The Flooded Court ........... south                          3 Hydrospawn
    The Whole Glasshouse ........ the middle (evening)           4 Glasskeeper Naevrin
    The Thorned Cloister ........ north-east                     5 Zevrim Thornhoof
    The Shattered Conservatory .. east                           6 Alzzin the Wildshaper
    The Moonlit Walk ............ far north (evening)            Isalien (heroic only)

DIRE MAUL: THE CAPITAL GARDENS (220x160), one long avenue bent round a prison, entered from the east
    The Long Avenue ............. east, south, west and north round the prison, partly evening
    The Warden's Court .......... south-east                     1 Tendris Warpwood
    The Ravens' Colonnade ....... south                          2 Illyanna Ravenoak
    The Shaded Cloister ......... west                           3 Magister Kalendris
    The Long Table .............. north (evening)                4 Chamberlain Ilveran
    The Prison of Immol'thar .... the middle                     5 Immol'thar
    The Prince's Court .......... north-east                     6 Prince Tortheldrin
    The Shen'dralar Library ..... east, no monsters
    The Burned Gallery .......... north-west                     Revanchion (heroic only)

DIRE MAUL: THE GORDOK COMMONS (200x176), ogres in a palace, entered from the south
    The Broken Stair ............ the way in
    The Lower Yard .............. south                          1 Guard Mol'dar
    Kreeg's Taproom ............. west                           2 Stomper Kreeg
    The Kennels ................. east                           3 Guard Fengus
    The Long Barracks ........... the middle
    The Frozen Cellar ........... north-west                     4 Guard Slip'kik
    The Rampart ................. north                          5 Captain Kromcrush
    The Hall of Guests .......... north-east (evening)           Majordomo Saelhir (heroic only)
    The King's Hall ............. the far north                  6 King Gordok

DIRE MAUL: THE EVENING BEFORE (196x168), under the city, and all of it whole; entered from the south
    The Lit Stair ............... the way in
    The Gate of Lamps ........... south                          1 Captain Thalendir of the Eventide Watch
    The Star Gallery ............ west                           2 Starwright Ilthalas
    The Supper Room ............. east                           3 The Host at Supper
    The Moon Garden ............. the middle
    The Evening Throne .......... north                          4 Prince Tortheldrin, the Evening Before
    The Stopped Room ............ north-east                     The Unspent Hour (heroic only)

HARD CONTRACTS (world/portal_manager.py): MOUTH_DOOR, MOUTH_DOORS and DOOR below.
"""
import numpy as np

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder, _aspect
from tools.handbuilt_lapidary import _path, _reach, _seal, _snap  # noqa: F401
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props

MOUTH = "Dire Maul"
EAST = "Dire Maul: The Warpwood Quarter"
WEST = "Dire Maul: The Capital Gardens"
NORTH = "Dire Maul: The Gordok Commons"
DEEP = "Dire Maul: The Evening Before"
WINGS = (EAST, WEST, NORTH, DEEP)
FLOORS = (MOUTH,) + WINGS
REGION = "The High Wilderness"
SLUG = {MOUTH: "dire_maul_mouth", EAST: "dire_maul_warpwood", WEST: "dire_maul_gardens", NORTH: "dire_maul_gordok",
        DEEP: "dire_maul_evening"}
BAKED = {f: f"assets/tiles/dire_maul/baked_{SLUG[f][10:]}" for f in FLOORS}
LEVELS = {MOUTH: (58, 60), EAST: (58, 60), WEST: (58, 60), NORTH: (58, 60), DEEP: (60, 60)}
SIZE = {MOUTH: (104, 84), EAST: (208, 164), WEST: (220, 160), NORTH: (200, 176), DEEP: (196, 168)}
MOUTH_DOOR = (52, 83)
MOUTH_DOORS = {EAST: (103, 44), WEST: (0, 44), NORTH: (30, 0), DEEP: (52, 18)}
DOOR = {EAST: (0, 98), WEST: (219, 128), NORTH: (100, 175), DEEP: (98, 167)}
START = {MOUTH: (52, 79), EAST: (4, 98), WEST: (215, 128), NORTH: (100, 171), DEEP: (98, 163)}
DESC = {
    MOUTH: "The Broken Court, behind Dire Maul's gate: cracked marble under the trees, a dry fountain, and a great clock "
           "with no hands standing over a stair that goes down. There's a door to the gardens, a door to the avenue, and "
           "a door that smells of ogre.",
    EAST: "The Warpwood Quarter was the city's garden. The roots have had ten thousand years at the terraces and the "
          "glasshouses. In a few of the rooms the glass is whole and everything's still in flower.",
    WEST: "The Capital Gardens: one long avenue bent round a prison. The Highborne who stayed behind have lived off "
          "what's in it ever since. Some of the lamps on the avenue are still lit.",
    NORTH: "The Gordok ogres live in what used to be the palace halls, and they've made themselves at home. In one hall "
           "the table's laid and the servants are still waiting on them.",
    DEEP: "There's no ruin down here. The lamps are lit, somebody's playing a harp, and it's the last good evening the "
          "city ever had.",
}

R, E = "ruin", "evening"


def room(shape, floor, when=R, wall=None):
    return dict(shape=shape, floor=floor, when=when, wall=wall or ("wall_w" if when == E else "wall_r"))


def rect(x0, y0, x1, y1, cut=0):
    return ("rect", x0, y0, x1, y1, cut)


def lobes(*e):
    return ("lobes", list(e))


# --------------------------------------------------------------------------------------------- the plans
# rooms:  name -> room(shape, floor, when)      a name starting "_" isn't a subzone
# links:  (points, width, floor, when)
PLAN = {}

PLAN[EAST] = dict(
    rooms={
        "The Garden Gate": room(rect(3, 82, 30, 114, 3), "marble_r"),
        "The Imp's Run": room(lobes((18, 60, 14, 10), (34, 50, 11, 9), (15, 42, 11, 10), (26, 34, 9, 7)), "path_r",
                              wall="wall_roots"),
        "The Broken Terraces": room(rect(36, 68, 92, 124, 6), "path_r"),
        "_the upper bed": room(rect(44, 74, 66, 88, 3), "soil_r"),
        "_the lower bed": room(rect(60, 104, 86, 118, 3), "soil_r"),
        "_the dry channel": room(rect(36, 94, 92, 98), "channel"),
        "The Weaver's Bower": room(lobes((62, 46, 21, 15), (82, 36, 14, 12), (50, 32, 13, 11)), "leaves",
                                   wall="wall_roots"),
        "The Flooded Court": room(rect(98, 106, 148, 150, 5), "marble_r"),
        "_the channel's end": room(rect(92, 116, 106, 120), "channel"),
        "The Whole Glasshouse": room(rect(98, 60, 142, 100, 4), "lawn", E, "hedge"),
        "_the glasshouse walk": room(rect(106, 67, 134, 93, 3), "path_w", E, "hedge"),
        "_the flower beds": room(rect(114, 73, 126, 83, 2), "soil_w", E, "hedge"),
        "The Thorned Cloister": room(rect(150, 28, 196, 68, 3), "checker_r"),
        "_the cloister garth": room(rect(160, 37, 186, 59, 2), "soil_r"),
        "The Shattered Conservatory": room(lobes((174, 108, 26, 25), (158, 124, 14, 14), (188, 90, 13, 13)), "roots",
                                           wall="wall_roots"),
        "_the smashed glass": room(lobes((174, 106, 12, 10)), "glass", wall="wall_roots"),
        "The Moonlit Walk": room(rect(100, 12, 142, 52, 6), "path_w", E, "hedge"),
        "_the moonlit lawn": room(rect(110, 20, 132, 42, 5), "lawn", E, "hedge"),
    },
    links=[([(0, 98), (6, 98)], 4, "marble_r", R),
           ([(28, 98), (40, 98)], 11, "marble_r", R),
           ([(18, 84), (18, 66)], 7, "path_r", R),
           ([(40, 44), (52, 42)], 7, "leaves", R),
           ([(66, 72), (66, 56)], 11, "leaves", R),
           ([(92, 34), (104, 34)], 7, "path_w", E),
           ([(90, 82), (102, 82)], 9, "path_w", E),
           ([(90, 112), (102, 112)], 9, "marble_r", R),
           ([(121, 98), (121, 109)], 11, "marble_r", R),
           ([(121, 50), (121, 64)], 9, "path_w", E),
           ([(140, 70), (154, 62)], 8, "checker_r", R),
           ([(140, 90), (156, 98)], 8, "roots", R),
           ([(146, 130), (156, 128)], 9, "roots", R),
           ([(176, 66), (178, 86)], 11, "roots", R)],
    cells=[(8, 126, 16, 134), (92, 8, 97, 14), (199, 44, 205, 52), (150, 6, 158, 13)],
    cell_links=[([(14, 112), (12, 128)], 2), ([(84, 28), (94, 12)], 2), ([(194, 48), (202, 48)], 2),
                ([(140, 20), (154, 10)], 2)],
    rocks=[(86, 86, 92, 88), (76, 68, 78, 84), (36, 102, 50, 104), (44, 118, 46, 124), (110, 12, 111, 24),
           (131, 12, 132, 24), (110, 45, 111, 52), (131, 45, 132, 52), (98, 88, 104, 89), (138, 106, 140, 114),
           (112, 146, 124, 150), (84, 68, 85, 74)],
    pools=[(122, 132, 16.0, 8.5, 0.5), (55, 81, 6.0, 3.5, 0.0), (180, 124, 7.0, 4.0, 0.2)],
    pool_kind="pond_r",
    bosses=[(26, 36, "Pusillin"), (58, 38, "Lethtendris"), (122, 118, "Hydrospawn"), (120, 87, "Glasskeeper Naevrin"),
            (173, 34, "Zevrim Thornhoof"), (180, 104, "Alzzin the Wildshaper")],
    final="Alzzin the Wildshaper", heroic_bosses=[(121, 30, "Isalien")],
    dressing=[
        ("dm_column_w", 8, 88, 5, "core"), ("dm_column_r", 16, 88, 4, "core"), ("dm_column_r", 8, 110, 4, "core"),
        ("dm_lamp_r", 25, 88, 4, "core"), ("dm_column_r", 25, 111, 4, "core"), ("dm_planter_r", 16, 112, 3, "core"),
        ("dm_bench_r", 10, 104, 2, "core"),
        ("dm_planter_r", 34, 45, 3, "core"), ("dm_bench_r", 24, 64, 2, "core"), ("dm_fountain_r", 32, 55, 5, "core"),
        ("fe_vine_tangle", 10, 48, 3, False), ("dm_column_r", 12, 38, 4, "core"), ("dm_planter_r", 20, 52, 3, "core"),
        ("ek_thorn_bush", 34, 36, 3, "core"),
        ("dm_glasshouse_r", 84, 84, 8, "core"), ("dm_glasshouse_r", 48, 122, 8, "core"), ("dm_planter_r", 40, 74, 3, "core"),
        ("dm_planter_r", 70, 90, 3, "core"), ("dm_bench_r", 72, 76, 2, "core"), ("dm_bench_r", 56, 106, 2, "core"),
        ("dm_column_r", 41, 92, 4, "core"), ("dm_column_r", 88, 104, 4, "core"), ("dm_lamp_r", 58, 72, 4, "core"),
        ("dm_column_r", 41, 107, 4, "core"), ("dm_planter_r", 72, 101, 3, "core"), ("dm_lamp_r", 70, 122, 4, "core"),
        ("dm_planter_r", 82, 122, 3, "core"), ("dm_column_r", 52, 92, 4, "core"), ("fe_vine_tangle", 78, 110, 3, False),
        ("fe_vine_tangle", 48, 28, 3, False), ("ek_thorn_bush", 78, 48, 3, "core"), ("dm_column_r", 74, 32, 4, "core"),
        ("fe_vine_tangle", 58, 56, 3, False), ("dm_bench_r", 54, 28, 2, "core"), ("dm_planter_r", 88, 44, 3, "core"),
        ("ek_thorn_bush", 46, 50, 3, "core"), ("dm_column_r", 66, 36, 4, "core"), ("dm_lamp_r", 80, 28, 4, "core"),
        ("dm_column_r", 102, 113, 4, "core"), ("dm_column_r", 144, 124, 4, "core"), ("dm_column_r", 102, 147, 4, "core"),
        ("dm_column_r", 144, 147, 4, "core"), ("dm_fountain_r", 108, 140, 5, "core"), ("dm_planter_r", 134, 148, 3, "core"),
        ("dm_column_r", 112, 113, 4, "core"), ("dm_column_r", 132, 113, 4, "core"), ("dm_lamp_r", 102, 130, 4, "core"),
        ("dm_glasshouse_r", 138, 144, 8, "core"), ("dm_bench_r", 118, 148, 2, "core"),
        ("dm_glasshouse_w", 109, 76, 8, "core"), ("dm_glasshouse_w", 131, 76, 8, "core"), ("dm_planter_w", 102, 80, 3, "core"),
        ("dm_planter_w", 138, 82, 3, "core"), ("dm_lamp_w", 108, 92, 4, "core"), ("dm_lamp_w", 132, 92, 4, "core"),
        ("dm_bench_w", 114, 96, 2, "core"), ("dm_bench_w", 128, 96, 2, "core"), ("dm_fountain_w", 120, 80, 5, "core"),
        ("dm_planter_w", 113, 88, 3, "core"), ("dm_planter_w", 127, 88, 3, "core"), ("dm_planter_w", 104, 67, 3, "core"),
        ("dm_column_r", 154, 34, 4, "core"), ("dm_column_r", 192, 34, 4, "core"), ("dm_column_r", 154, 65, 4, "core"),
        ("dm_column_r", 192, 65, 4, "core"), ("dm_column_r", 163, 34, 4, "core"), ("dm_column_r", 183, 34, 4, "core"),
        ("dm_column_r", 164, 65, 4, "core"), ("dm_column_r", 154, 50, 4, "core"), ("dm_column_r", 192, 56, 4, "core"),
        ("ek_thorn_bush", 164, 56, 3, "core"), ("ek_thorn_bush", 182, 42, 3, "core"), ("dm_fountain_r", 174, 52, 5, "core"),
        ("fw_fel_mushrooms", 170, 42, 2, False), ("dm_planter_r", 158, 44, 3, "core"), ("dm_bench_r", 190, 46, 2, "core"),
        ("dm_glasshouse_r", 194, 92, 8, "core"), ("dm_glasshouse_r", 158, 110, 8, "core"), ("fr_root_throne", 184, 98, 5, "core"),
        ("twisted_root_arch", 158, 132, 5, False), ("dm_column_r", 194, 114, 4, "core"), ("fe_vine_tangle", 172, 130, 3, False),
        ("ek_thorn_bush", 170, 92, 3, "core"), ("dm_column_r", 162, 118, 4, "core"), ("dm_planter_r", 182, 86, 3, "core"),
        ("fe_vine_tangle", 188, 126, 3, False), ("ek_thorn_bush", 152, 128, 3, "core"),
        ("dm_lamp_w", 105, 20, 4, "core"), ("dm_lamp_w", 137, 20, 4, "core"), ("dm_planter_w", 106, 48, 3, "core"),
        ("dm_planter_w", 136, 48, 3, "core"), ("dm_bench_w", 105, 28, 2, "core"), ("dm_fountain_w", 121, 42, 5, "core"),
        ("dm_column_w", 116, 18, 5, "core"), ("dm_column_w", 126, 18, 5, "core"), ("dm_lamp_w", 105, 40, 4, "core"),
        ("dm_lamp_w", 137, 40, 4, "core"), ("dm_bench_w", 137, 30, 2, "core"), ("dm_planter_w", 113, 24, 3, "core"),
        ("dm_planter_w", 129, 24, 3, "core"),
    ],
)

PLAN[WEST] = dict(
    rooms={
        "The Long Avenue": room(rect(52, 122, 218, 136), "marble_r"),
        "_the west avenue": room(rect(46, 34, 62, 136, 2), "checker_r"),
        "_the north avenue": room(rect(46, 28, 160, 42, 2), "checker_w", E),
        "The Warden's Court": room(rect(160, 114, 196, 146, 5), "marble_r"),
        "The Ravens' Colonnade": room(rect(94, 138, 134, 156, 2), "marble_r"),
        "The Shaded Cloister": room(rect(8, 74, 38, 108, 3), "prison_dead"),
        "The Long Table": room(rect(84, 6, 128, 26, 2), "herringbone", E, "plaster"),
        "_the table carpet": room(rect(94, 10, 120, 22, 1), "carpet_w", E, "plaster"),
        "The Prison of Immol'thar": room(rect(82, 58, 132, 106, 12), "prison_live"),
        "_the prison floor": room(rect(96, 70, 118, 92, 6), "bloodstone"),
        "The Prince's Court": room(rect(166, 10, 212, 50, 4), "teal_r"),
        "_the prince's walk": room(rect(184, 16, 194, 48), "carpet_r"),
        "The Shen'dralar Library": room(rect(156, 66, 198, 98, 2), "herringbone", wall="wall_w"),
        "_the reading floor": room(rect(168, 74, 186, 90, 1), "carpet_r", wall="wall_w"),
        "The Burned Gallery": room(rect(8, 10, 34, 40, 3), "prison_dead"),
    },
    links=[([(219, 128), (212, 128)], 4, "marble_r", R),
           ([(114, 134), (114, 142)], 5, "marble_r", R),
           ([(38, 92), (50, 92)], 5, "checker_r", R),
           ([(106, 24), (106, 32)], 5, "checker_w", E),
           ([(62, 82), (86, 82)], 5, "prison_live", R),
           ([(107, 104), (107, 124)], 5, "prison_live", R),
           ([(107, 40), (107, 62)], 5, "prison_live", R),
           ([(158, 35), (170, 35)], 5, "teal_r", R),
           ([(130, 82), (158, 82)], 4, "herringbone", R),
           ([(176, 98), (176, 116)], 4, "marble_r", R),
           ([(34, 26), (50, 32)], 4, "prison_dead", R)],
    cells=[(66, 60, 74, 68), (142, 52, 150, 59), (12, 122, 22, 130), (204, 74, 212, 82)],
    cell_links=[([(62, 64), (70, 64)], 2), ([(146, 42), (146, 56)], 2), ([(46, 126), (18, 126)], 2),
                ([(208, 122), (208, 78)], 2)],
    rocks=[(82, 134, 84, 136), (140, 134, 142, 136), (118, 122, 120, 124), (158, 122, 160, 125), (104, 151, 105, 156),
           (124, 151, 125, 156), (18, 104, 20, 108), (20, 10, 22, 14), (204, 28, 212, 29)],
    pools=[], pool_kind=None,
    bosses=[(178, 130, "Tendris Warpwood"), (114, 149, "Illyanna Ravenoak"), (18, 90, "Magister Kalendris"),
            (92, 16, "Chamberlain Ilveran"), (107, 80, "Immol'thar"), (189, 22, "Prince Tortheldrin")],
    final="Prince Tortheldrin", heroic_bosses=[(18, 20, "Revanchion")],
    dressing=[
        ("dm_lamp_r", 206, 125, 4, "core"), ("dm_lamp_r", 206, 135, 4, "core"), ("dm_column_r", 200, 125, 4, "core"),
        ("dm_column_r", 200, 135, 4, "core"),
        ("dm_pylon_dead", 150, 126, 6, "core"), ("dm_lamp_r", 142, 125, 4, "core"), ("dm_lamp_r", 128, 125, 4, "core"),
        ("dm_planter_r", 142, 135, 3, "core"), ("dm_planter_r", 86, 135, 3, "core"), ("dm_bench_r", 92, 125, 2, "core"),
        ("dm_lamp_r", 78, 125, 4, "core"), ("dm_pylon_live", 68, 127, 6, "core"), ("dm_fountain_r", 72, 135, 5, "core"),
        ("dm_column_r", 164, 120, 4, "core"), ("dm_column_r", 192, 120, 4, "core"), ("dm_column_r", 164, 143, 4, "core"),
        ("dm_column_r", 192, 143, 4, "core"), ("fe_vine_tangle", 170, 142, 3, False), ("twisted_root_arch", 186, 144, 5, False),
        *[("dm_column_w" if x % 16 else "dm_column_r", x, 143, 5, "core") for x in (98, 104, 124, 130)],
        *[("dm_column_r", x, 155, 4, "core") for x in (98, 106, 122, 130)],
        ("dm_lamp_r", 49, 112, 4, "core"), ("dm_lamp_r", 60, 104, 4, "core"), ("dm_pylon_live", 50, 74, 6, "core"),
        ("dm_planter_r", 60, 72, 3, "core"), ("dm_lamp_r", 49, 60, 4, "core"), ("dm_bench_r", 58, 52, 2, "core"),
        ("dm_column_r", 12, 80, 4, "core"), ("dm_column_r", 34, 80, 4, "core"), ("dm_column_r", 12, 105, 4, "core"),
        ("dm_column_r", 34, 105, 4, "core"), ("dm_bookcase", 22, 78, 4, "core"), ("dm_reading_desk", 14, 98, 3, "core"),
        ("dm_lamp_w", 66, 32, 4, "core"), ("dm_lamp_w", 66, 41, 4, "core"), ("dm_lamp_w", 84, 32, 4, "core"),
        ("dm_lamp_w", 92, 41, 4, "core"), ("dm_lamp_w", 126, 32, 4, "core"), ("dm_lamp_w", 126, 41, 4, "core"),
        ("dm_pylon_live", 76, 34, 6, "core"), ("dm_pylon_live", 140, 35, 6, "core"), ("dm_planter_w", 72, 41, 3, "core"),
        ("dm_planter_w", 116, 32, 3, "core"), ("dm_bench_w", 134, 41, 2, "core"), ("dm_fountain_w", 152, 41, 5, "core"),
        ("dm_banquet_w", 104, 13, 4, "core"), ("dm_banquet_w", 113, 18, 4, "core"), ("dm_chair", 98, 12, 3, "core"),
        ("dm_chair", 119, 13, 3, "core"), ("dm_candelabrum", 88, 10, 3, "core"), ("dm_candelabrum", 124, 10, 3, "core"),
        ("dm_harp", 122, 22, 4, "core"), ("dm_candelabrum", 88, 24, 3, "core"), ("dm_chair", 104, 20, 3, "core"),
        ("dm_pylon_live", 92, 68, 6, "core"), ("dm_pylon_live", 122, 68, 6, "core"), ("dm_pylon_dead", 92, 100, 6, "core"),
        ("dm_pylon_live", 122, 100, 6, "core"), ("dm_pylon_dead", 107, 66, 6, "core"),
        ("dm_throne", 189, 16, 5, "core"), ("dm_column_r", 172, 16, 4, "core"), ("dm_column_r", 206, 16, 4, "core"),
        ("dm_column_r", 180, 30, 4, "core"), ("dm_column_r", 198, 30, 4, "core"), ("dm_column_r", 180, 44, 4, "core"),
        ("dm_column_r", 198, 44, 4, "core"), ("dm_lamp_r", 172, 47, 4, "core"), ("dm_lamp_r", 208, 47, 4, "core"),
        ("dm_banquet_r", 204, 36, 4, "core"), ("dm_stopped_clock", 172, 28, 5, "core"),
        *[("dm_bookcase", x, 70, 4, "core") for x in (160, 165, 171, 177, 183, 189, 194)],
        *[("dm_bookcase", x, 97, 4, "core") for x in (160, 166, 188, 194)],
        ("dm_reading_desk", 170, 86, 3, "core"), ("dm_reading_desk", 184, 86, 3, "core"), ("dm_orrery", 192, 84, 6, "core"),
        ("dm_candelabrum", 166, 76, 3, "core"), ("dm_candelabrum", 188, 76, 3, "core"),
        ("dm_banquet_r", 26, 18, 4, "core"), ("dm_column_r", 12, 34, 4, "core"), ("dm_column_r", 30, 34, 4, "core"),
        ("dm_bookcase", 14, 14, 4, "core"),
    ],
)

PLAN[NORTH] = dict(
    rooms={
        "The Broken Stair": room(rect(84, 154, 116, 173, 2), "ogre_straw"),
        "The Lower Yard": room(rect(60, 110, 140, 149, 6), "ogre_dirt", wall="wall_ogre"),
        "Kreeg's Taproom": room(rect(12, 111, 53, 146, 2), "ogre_planks", wall="wall_ogre"),
        "The Kennels": room(rect(147, 111, 188, 146, 3), "ogre_straw", wall="wall_ogre"),
        "The Long Barracks": room(rect(20, 82, 180, 104, 2), "marble_r"),
        "_the barracks hides": room(rect(60, 88, 96, 98), "ogre_hides"),
        "_the barracks ash": room(rect(118, 88, 140, 98), "ogre_ash"),
        "The Frozen Cellar": room(rect(10, 41, 42, 75, 3), "prison_dead"),
        "The Rampart": room(rect(49, 53, 148, 76, 3), "ogre_planks", wall="wall_ogre"),
        "The Hall of Guests": room(rect(155, 41, 193, 75, 2), "teal_w", E, "plaster"),
        "_the guests' carpet": room(rect(162, 52, 184, 66), "carpet_w", E, "plaster"),
        "The King's Hall": room(rect(62, 7, 138, 47, 5), "marble_r", wall="wall_ogre"),
        "_the king's hides": room(rect(84, 12, 116, 34, 3), "ogre_hides", wall="wall_ogre"),
        "The Observer's Loft": room(rect(16, 9, 55, 34, 2), "checker_r"),
    },
    links=[([(100, 175), (100, 168)], 4, "ogre_straw", R),
           ([(100, 156), (100, 146)], 12, "ogre_straw", R),
           ([(64, 130), (50, 130)], 9, "ogre_planks", R),
           ([(136, 130), (150, 130)], 9, "ogre_straw", R),
           ([(80, 113), (80, 101)], 11, "ogre_dirt", R),
           ([(122, 113), (122, 101)], 11, "ogre_dirt", R),
           ([(30, 114), (30, 101)], 8, "ogre_planks", R),
           ([(168, 114), (168, 101)], 8, "ogre_straw", R),
           ([(28, 85), (28, 72)], 7, "prison_dead", R),
           ([(100, 85), (100, 73)], 13, "ogre_planks", R),
           ([(172, 85), (172, 72)], 7, "teal_w", E),
           ([(40, 60), (52, 62)], 8, "ogre_planks", R),
           ([(146, 62), (158, 60)], 8, "teal_w", E),
           ([(100, 56), (100, 44)], 13, "ogre_hides", R),
           ([(52, 22), (66, 24)], 7, "checker_r", R),
           ([(28, 44), (28, 31)], 7, "checker_r", R)],
    cells=[(8, 152, 16, 160), (180, 154, 190, 162), (150, 14, 158, 22), (4, 90, 12, 97)],
    cell_links=[([(20, 142), (12, 156)], 2), ([(178, 144), (185, 158)], 2), ([(132, 18), (154, 18)], 2),
                ([(26, 93), (8, 93)], 2)],
    rocks=[(48, 82, 50, 90), (48, 97, 50, 104), (108, 82, 110, 88), (108, 98, 110, 104), (146, 82, 148, 90),
           (146, 98, 148, 104), (78, 53, 80, 60), (120, 53, 122, 60), (78, 70, 80, 76), (120, 70, 122, 76),
           (12, 126, 18, 127), (180, 128, 188, 129)], pools=[], pool_kind=None,
    bosses=[(100, 132, "Guard Mol'dar"), (22, 122, "Stomper Kreeg"), (178, 122, "Guard Fengus"),
            (20, 54, "Guard Slip'kik"), (100, 63, "Captain Kromcrush"), (100, 20, "King Gordok")],
    final="King Gordok", heroic_bosses=[(173, 54, "Majordomo Saelhir")],
    dressing=[
        ("dm_column_r", 88, 160, 4, "core"), ("dm_column_r", 112, 160, 4, "core"), ("dm_ogre_barricade", 90, 171, 3, "core"),
        ("dm_ogre_barricade", 110, 171, 3, "core"),
        ("dm_ogre_barricade", 72, 122, 3, "core"), ("dm_ogre_barricade", 128, 122, 3, "core"), ("dm_ogre_cookpot", 78, 140, 3, "core"),
        ("dm_ogre_rack", 124, 142, 3, "core"), ("dm_fountain_r", 70, 134, 5, "core"), ("dm_column_r", 132, 134, 4, "core"),
        ("dm_ogre_rack", 108, 120, 3, "core"),
        ("dm_ogre_keg", 16, 118, 4, "core"), ("dm_ogre_keg", 24, 117, 4, "core"), ("dm_ogre_keg", 40, 117, 4, "core"),
        ("dm_ogre_keg", 46, 122, 4, "core"), ("dm_banquet_r", 34, 128, 4, "core"), ("dm_banquet_r", 22, 134, 4, "core"),
        ("dm_ogre_cookpot", 42, 140, 3, "core"),
        ("dm_ogre_barricade", 156, 118, 3, "core"), ("dm_ogre_barricade", 170, 118, 3, "core"), ("dm_ogre_cookpot", 182, 140, 3, "core"),
        ("dm_ogre_rack", 160, 142, 3, "core"), ("dm_ogre_barricade", 184, 130, 3, "core"),
        ("dm_column_r", 40, 90, 4, "core"), ("dm_column_r", 52, 90, 4, "core"), ("dm_ogre_cookpot", 128, 95, 3, "core"),
        ("dm_ogre_rack", 70, 89, 3, "core"), ("dm_ogre_rack", 90, 89, 3, "core"), ("dm_column_r", 108, 90, 4, "core"),
        ("dm_column_r", 148, 90, 4, "core"), ("dm_column_r", 160, 90, 4, "core"), ("dm_ogre_keg", 142, 100, 4, "core"),
        ("dm_column_r", 14, 50, 4, "core"), ("dm_column_r", 38, 50, 4, "core"), ("dm_ogre_keg", 38, 68, 4, "core"),
        ("dm_ogre_keg", 14, 70, 4, "core"), ("ud_ice_stalagmites", 24, 64, 3, "core"),
        ("dm_ogre_barricade", 66, 60, 3, "core"), ("dm_ogre_barricade", 82, 60, 3, "core"), ("dm_ogre_barricade", 118, 60, 3, "core"),
        ("dm_ogre_barricade", 134, 60, 3, "core"), ("dm_ogre_rack", 72, 71, 3, "core"), ("dm_ogre_rack", 128, 71, 3, "core"),
        ("dm_banquet_w", 173, 62, 4, "core"), ("dm_chair", 165, 60, 3, "core"), ("dm_chair", 181, 60, 3, "core"),
        ("dm_candelabrum", 158, 50, 3, "core"), ("dm_candelabrum", 188, 50, 3, "core"), ("dm_harp", 187, 71, 4, "core"),
        ("dm_column_w", 158, 72, 5, "core"),
        ("dm_ogre_throne", 100, 16, 6, "core"), ("dm_tribute_chest", 112, 17, 3, "core"), ("dm_column_r", 74, 18, 4, "core"),
        ("dm_column_r", 126, 18, 4, "core"), ("dm_column_r", 74, 40, 4, "core"), ("dm_column_r", 126, 40, 4, "core"),
        ("dm_ogre_keg", 82, 16, 4, "core"), ("dm_ogre_cookpot", 84, 40, 3, "core"), ("dm_ogre_cookpot", 116, 40, 3, "core"),
        ("dm_banquet_r", 92, 32, 4, "core"),
        ("dm_bookcase", 24, 15, 4, "core"), ("dm_bookcase", 31, 15, 4, "core"), ("dm_reading_desk", 40, 18, 3, "core"),
        ("dm_orrery", 24, 28, 6, "core"),
    ],
)

PLAN[DEEP] = dict(
    rooms={
        "The Lit Stair": room(rect(86, 146, 110, 165, 2), "marble_w", E),
        "The Gate of Lamps": room(rect(70, 112, 126, 140, 6), "marble_w", E),
        "_the gate walk": room(rect(92, 112, 104, 140), "carpet_w", E),
        "The Star Gallery": room(lobes((34, 96, 23, 23)), "teal_w", E, "plaster"),
        "The Supper Room": room(rect(140, 76, 184, 112, 3), "herringbone", E, "plaster"),
        "_the supper carpet": room(rect(149, 84, 176, 104, 2), "carpet_w", E, "plaster"),
        "The Moon Garden": room(rect(68, 62, 128, 102, 8), "lawn", E, "hedge"),
        "_the garden walk": room(rect(94, 62, 102, 102), "path_w", E, "hedge"),
        "_the garden cross": room(rect(68, 78, 128, 86), "path_w", E, "hedge"),
        "The Music Room": room(rect(20, 34, 52, 60, 3), "herringbone", E, "plaster"),
        "The Evening Throne": room(rect(66, 8, 130, 50, 5), "teal_w", E),
        "_the throne walk": room(rect(92, 12, 104, 50), "carpet_w", E),
        "The Stopped Room": room(rect(150, 16, 184, 48, 6), "checker_w", E, "plaster"),
    },
    links=[([(98, 167), (98, 160)], 4, "marble_w", E),
           ([(98, 148), (98, 138)], 6, "carpet_w", E),
           ([(98, 114), (98, 100)], 6, "path_w", E),
           ([(72, 126), (50, 114)], 5, "marble_w", E),
           ([(124, 126), (150, 110)], 5, "marble_w", E),
           ([(56, 90), (70, 84)], 5, "path_w", E),
           ([(126, 84), (142, 90)], 5, "path_w", E),
           ([(36, 74), (36, 58)], 4, "herringbone", E),
           ([(50, 44), (68, 36)], 4, "herringbone", E),
           ([(98, 64), (98, 48)], 7, "carpet_w", E),
           ([(166, 78), (166, 46)], 4, "checker_w", E)],
    cells=[(8, 126, 16, 134), (180, 130, 188, 138), (54, 14, 60, 20)],
    cell_links=[([(24, 114), (12, 130)], 2), ([(178, 110), (184, 134)], 2), ([(68, 18), (57, 17)], 2)],
    rocks=[(82, 112, 83, 118), (113, 112, 114, 118)], pools=[(80, 71, 6.0, 4.0, 0.0), (116, 71, 6.0, 4.0, 0.0), (80, 94, 6.0, 4.0, 0.0), (116, 94, 6.0, 4.0, 0.0)],
    pool_kind="pond_w",
    bosses=[(98, 122, "Captain Thalendir"), (30, 94, "Starwright Ilthalas"), (164, 90, "The Host at Supper"),
            (98, 22, "Prince Tortheldrin, the Evening Before")],
    final="Prince Tortheldrin, the Evening Before", heroic_bosses=[(168, 30, "The Unspent Hour")],
    dressing=[
        ("dm_lamp_w", 90, 152, 4, "core"), ("dm_lamp_w", 106, 152, 4, "core"), ("dm_planter_w", 90, 163, 3, "core"),
        ("dm_planter_w", 106, 163, 3, "core"),
        *[("dm_lamp_w", x, y, 4, "core") for x in (78, 88, 108, 118) for y in (118, 138)],
        ("dm_fountain_w", 80, 129, 5, "core"), ("dm_fountain_w", 116, 129, 5, "core"),
        ("dm_orrery", 34, 86, 7, "core"), ("dm_orrery", 20, 104, 6, "core"), ("dm_reading_desk", 46, 104, 3, "core"),
        ("dm_bookcase", 24, 80, 4, "core"), ("dm_bookcase", 44, 80, 4, "core"), ("dm_candelabrum", 18, 90, 3, "core"),
        ("dm_candelabrum", 50, 92, 3, "core"),
        ("dm_banquet_w", 162, 98, 4, "core"), ("dm_chair", 153, 98, 3, "core"), ("dm_chair", 162, 92, 3, "core"),
        ("dm_chair", 172, 98, 3, "core"), ("dm_candelabrum", 145, 82, 3, "core"), ("dm_candelabrum", 180, 82, 3, "core"),
        ("dm_harp", 178, 108, 4, "core"), ("dm_candelabrum", 145, 108, 3, "core"), ("dm_stopped_clock", 156, 82, 5, "core"),
        *[("dm_planter_w", x, y, 3, "core") for x in (72, 90, 106, 124) for y in (76, 90)],
        ("dm_bench_w", 80, 78, 2, "core"), ("dm_bench_w", 116, 78, 2, "core"), ("dm_lamp_w", 92, 70, 4, "core"),
        ("dm_lamp_w", 105, 70, 4, "core"), ("dm_lamp_w", 92, 98, 4, "core"), ("dm_lamp_w", 105, 98, 4, "core"),
        ("dm_glasshouse_w", 74, 101, 7, "core"), ("dm_glasshouse_w", 122, 101, 7, "core"),
        ("dm_harp", 26, 42, 4, "core"), ("dm_harp", 44, 42, 4, "core"), ("dm_chair", 32, 50, 3, "core"),
        ("dm_chair", 40, 50, 3, "core"), ("dm_candelabrum", 24, 56, 3, "core"), ("dm_candelabrum", 48, 56, 3, "core"),
        ("dm_throne", 98, 15, 5, "core"), *[("dm_column_w", x, y, 5, "core") for x in (76, 86, 110, 120) for y in (18, 30, 42)],
        ("dm_candelabrum", 91, 15, 3, "core"), ("dm_candelabrum", 105, 15, 3, "core"), ("dm_planter_w", 70, 46, 3, "core"),
        ("dm_planter_w", 126, 46, 3, "core"),
        ("dm_stopped_clock", 168, 22, 6, "core"), ("dm_orrery", 156, 40, 6, "core"), ("dm_stopped_clock", 158, 24, 5, "core"),
        ("dm_stopped_clock", 178, 24, 5, "core"), ("dm_candelabrum", 180, 42, 3, "core"),
    ],
)

PLAN[MOUTH] = dict(
    rooms={
        "The Broken Court": room(rect(14, 26, 90, 68, 8), "marble_r"),
        "_the court's heart": room(rect(38, 36, 66, 58, 5), "teal_r"),
        "The Gate": room(rect(42, 66, 62, 81, 2), "marble_r"),
        "_the clock's stair": room(rect(44, 16, 60, 30, 2), "marble_w", E),
    },
    links=[([(52, 83), (52, 76)], 4, "marble_r", R), ([(88, 44), (103, 44)], 4, "path_r", R),
           ([(16, 44), (0, 44)], 4, "marble_r", R), ([(30, 28), (30, 0)], 4, "ogre_straw", R)],
    cells=[], cell_links=[], rocks=[], pools=[], pool_kind=None, bosses=[], final=None, heroic_bosses=[],
    dressing=[
        ("dm_stopped_clock", 52, 16, 7, "wall"), ("dm_lamp_w", 46, 27, 4, "core"), ("dm_lamp_w", 58, 27, 4, "core"),
        ("dm_fountain_r", 52, 49, 6, "core"), ("dm_column_r", 24, 34, 5, "core"), ("dm_column_w", 80, 34, 5, "core"),
        ("dm_column_r", 24, 60, 5, "core"), ("dm_column_r", 80, 60, 5, "core"), ("dm_lamp_r", 46, 72, 4, "core"),
        ("dm_lamp_r", 58, 72, 4, "core"), ("dm_bench_r", 34, 52, 2, "core"), ("dm_bench_r", 70, 52, 2, "core"),
        ("dm_planter_r", 86, 38, 3, "core"), ("dm_planter_r", 86, 52, 3, "core"), ("fe_vine_tangle", 78, 44, 3, False),
        ("dm_ogre_barricade", 24, 27, 3, "core"), ("dm_ogre_barricade", 37, 27, 3, "core"), ("dm_ogre_rack", 40, 31, 3, "core"),
        ("dm_pylon_dead", 18, 38, 6, "core"), ("dm_pylon_dead", 18, 54, 6, "core"),
    ],
)

BOSSES = {}
SKIPPED = []


def _props():
    import glob
    import os
    _more_props()
    for f in glob.glob("assets/tiles/dire_maul/props/*.png") + glob.glob("assets/tiles/feralas/writhing_deep_props/*.png") \
            + glob.glob("assets/props/interiors/*.png") + glob.glob("assets/tiles/cave_entrances/ent_*.png"):
        _LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def _cells(shape, W, H):
    """The tiles a room's shape covers, as a grid."""
    g = np.zeros((H, W), bool)
    yy, xx = np.mgrid[0:H, 0:W]
    if shape[0] == "rect":
        _k, x0, y0, x1, y1, cut = shape
        ins = (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1)
        g |= ins & (np.minimum(xx - x0, x1 - xx) + np.minimum(yy - y0, y1 - yy) >= cut)
    else:
        for (cx, cy, rx, ry) in shape[1]:
            g |= ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0
    return g


def _link_cells(pts, width, W, H):
    g = np.zeros((H, W), bool)
    yy, xx = np.mgrid[0:H, 0:W]
    r = width / 2 + 0.6
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = max(1e-6, (bx - ax) ** 2 + (by - ay) ** 2)
        t = np.clip(((xx - ax) * (bx - ax) + (yy - ay) * (by - ay)) / L, 0, 1)
        g |= (xx - ax - t * (bx - ax)) ** 2 + (yy - ay - t * (by - ay)) ** 2 <= r * r
    return g


def regions(name):
    """-> (floor grids by material, wall grids by material, the evening's tiles). The baker paints straight from these."""
    from scipy.ndimage import binary_dilation
    P, (W, H) = PLAN[name], SIZE[name]
    owner = np.full((H, W), "", object)
    wall = np.full((H, W), "", object)
    eve = np.zeros((H, W), bool)
    for rn, r in P["rooms"].items():                       # "_under...": a lake, and the shore of what stands in it
        if rn.startswith("_under"):
            g = _cells(r["shape"], W, H)
            owner[g] = r["floor"]
            wall[binary_dilation(g, iterations=6)] = r["wall"]
    for pts, wdt, floor, when in P["links"]:
        g = _link_cells(pts, wdt, W, H)
        owner[g], eve[g] = floor, when == E
        big = binary_dilation(g, iterations=4)
        wall[big & (wall == "")] = "wall_w" if when == E else "wall_r"
    for rn, r in P["rooms"].items():
        if rn.startswith("_under"):
            continue
        g = _cells(r["shape"], W, H)
        owner[g], eve[g] = r["floor"], r["when"] == E
        wall[binary_dilation(g, iterations=6)] = r["wall"]
    floors = {k: owner == k for k in sorted(set(owner.ravel()) - {""})}
    walls = {k: wall == k for k in sorted(set(wall.ravel()) - {""})}
    return floors, walls, eve


def _dress(b, name):
    """The plan's props, each at the nearest spot where its base stands on floor, touches no other prop and leaves the
    doors alone."""
    z, taken = b.zone, []
    wet = PLAN[name].get("wet")                             # lava you can't cross: nothing's stood in it unless it's put there
    keep = [START[name]] + [p for p in ([DOOR[name]] if name in DOOR else [MOUTH_DOOR] + list(MOUTH_DOORS.values()))]
    for (n, x, y, h, solid) in PLAN[name]["dressing"]:
        path = _path(n)
        w = max(1, round(h * _aspect(path)))
        if solid == "wall":                      # stands against a wall, where nobody walks: exactly where it's put
            b.prop(path, x, y, h, solid=False)
            taken.append((x - w // 2, y - h + 1, w, h))
            continue
        best = None
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                cx, by = x + dx, y + dy
                x0, y0 = cx - w // 2, by - h + 1
                base = [(xx, yy) for xx in range(x0, x0 + w) for yy in (by - 1, by)]
                if not all(z.is_walkable(*t) for t in base):
                    continue
                if wet is not None and any(wet[t[1], t[0]] for t in base):
                    continue
                if any(x0 < tx + tw and tx < x0 + w and y0 < ty + th and ty < y0 + h for tx, ty, tw, th in taken):
                    continue
                if any(abs(kx - cx) < w / 2 + 2 and abs(ky - by) < 3 for kx, ky in keep):
                    continue
                d = dx * dx + dy * dy
                if best is None or d < best[0]:
                    best = (d, cx, by, x0, y0)
        if best is None:
            SKIPPED.append((name, n, x, y))
            continue
        b.prop(path, best[1], best[2], h, solid=solid, fraction=0.3)
        taken.append((best[3], best[4], w, h))


def build_floor(name):
    P, (W, H) = PLAN[name], SIZE[name]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = name != MOUTH
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    opened = np.zeros((H, W), bool)
    for pts, wdt, _f, _w in P["links"]:
        opened |= _link_cells(pts, wdt, W, H)
    for r in P["rooms"].values():
        opened |= _cells(r["shape"], W, H)
    for y, x in zip(*np.nonzero(opened)):
        b._open(int(x), int(y))
    for (x0, y0, x1, y1) in P["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in P["cell_links"]:
        b.corridor(pts, width=wdt)
    for (x0, y0, x1, y1) in P["rocks"]:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                zone.collision_layer[y][x] = "rock"
    if P["pools"]:
        from tools.handbuilt_vot_caves import _apply_pools
        _apply_pools(zone, P["pools"], shallow_only=False)
    doors = [MOUTH_DOOR] + list(MOUTH_DOORS.values()) if name == MOUTH else [DOOR[name]]
    for (dx, dy) in doors:
        for d in (-1, 0, 1):
            if 0 <= dy + d < H:
                zone.collision_layer[dy + d][dx] = None
            if 0 <= dx + d < W:
                zone.collision_layer[dy][dx + d] = None
    start = START[name]
    _seal(zone, start)
    _props()
    _dress(b, name)
    _seal(zone, start)
    seen = _reach(zone, start)
    fixed, heroic = [], []
    for out, key in ((fixed, "bosses"), (heroic, "heroic_bosses")):
        for (x, y, n) in P[key]:
            spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-5, 6) for dx in range(-5, 6)
                        if (x + dx, y + dy) in seen), default=None)
            if spot is None:
                raise AssertionError((name, "no floor near", n, x, y))
            out.append((spot[1], spot[2], n))
    zone.boss_positions, zone.heroic_boss_positions = list(fixed), heroic
    for (x, y, n) in fixed + heroic:
        BOSSES[n] = (name, x, y)
    if P["final"]:
        zone.boss_position = next(f for f in fixed if f[2] == P["final"])[:2]
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in P["cells"]]
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(x, y, "door") for (x, y) in doors] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in P["rooms"].items():
        if rname.startswith("_"):
            continue
        s = r["shape"]
        if s[0] == "rect":
            x0, y0, x1, y1 = s[1:5]
        else:
            x0, y0 = min(e[0] - e[2] for e in s[1]), min(e[1] - e[3] for e in s[1])
            x1, y1 = max(e[0] + e[2] for e in s[1]), max(e[1] + e[3] for e in s[1])
        zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


# --------------------------------------------------------------------------------------------- the packs
_SPREAD = ((0, 0), (3, -2), (-3, 1), (1, 3), (-2, -3))


def trash(name):
    """Packs of four and five, each given as a spot and who's in it."""
    CR, TA, BE, HE, WL = ("Warpwood Crusher", "Warpwood Tangler", "Wildspawn Betrayer", "Wildspawn Hellcaller",
                          "Whip Lasher")
    AN, WR, AB, RE = "Shen'dralar Ancient", "Shen'dralar Wraith", "Arcane Aberration", "Mana Remnant"
    GB, GR, GM, MA = "Gordok Brute", "Gordok Reaver", "Gordok Mage-Lord", "Gordok Mastiff"
    EG, EM, LL = "Eventide Guard", "Evening Magister", "Lamplighter"
    rows = {
        MOUTH: [],
        EAST: [
            (58, 36, 98, (WL, WL, WL, TA)), (58, 18, 72, (BE, BE, HE, WL)), (58, 28, 48, (WL, WL, TA, WL, WL)),
            (58, 52, 97, (CR, WL, WL, TA)), (58, 70, 82, (TA, WL, BE, WL)), (59, 74, 112, (CR, CR, WL, WL)),
            (59, 66, 64, (BE, HE, BE, WL)), (59, 80, 38, (BE, HE, BE, TA)), (59, 46, 42, (WL, WL, TA, WL)),
            (59, 94, 112, (TA, WL, WL, CR)), (59, 136, 140, (CR, TA, WL, WL)), (59, 106, 134, (WL, WL, TA, WL)),
            (59, 108, 84, (LL, EG, LL, EM)), (59, 132, 84, (EG, EM, LL, LL)), (59, 121, 57, (EG, LL, EM, LL)),
            (60, 157, 58, (BE, HE, BE, BE)), (60, 188, 52, (HE, BE, HE, WL)), (60, 177, 78, (CR, TA, BE, HE)),
            (60, 156, 122, (CR, WL, TA, WL, WL)), (60, 174, 116, (HE, CR, BE, TA)), (60, 188, 90, (CR, HE, TA, WL)),
            (59, 150, 95, (TA, CR, WL, WL)),
        ],
        WEST: [
            (58, 204, 130, (RE, RE, AB, RE)), (58, 154, 131, (AN, RE, AN, RE)), (58, 134, 130, (AN, WR, AN, AB)),
            (58, 104, 130, (WR, WR, AN, RE)), (58, 80, 130, (AN, AB, RE, RE)), (59, 170, 120, (AB, RE, RE, AN)),
            (59, 100, 150, (AN, WR, RE, AN)), (59, 54, 114, (WR, AN, WR, RE)), (59, 54, 94, (AN, AN, WR, AB)),
            (59, 28, 98, (AN, WR, AN, RE)), (59, 26, 82, (WR, AN, WR, RE)), (59, 54, 64, (AB, RE, RE, AB)),
            (59, 54, 46, (AN, WR, AB, AN)), (59, 72, 36, (EG, EM, LL, LL)), (59, 98, 36, (LL, LL, EM, EG)),
            (59, 120, 36, (EG, EG, EM, LL)), (60, 144, 38, (EM, EG, EM, LL)), (59, 114, 14, (LL, LL, EG, LL)),
            (60, 72, 82, (AB, AB, RE, RE)), (60, 98, 96, (AN, AB, AN, RE)), (60, 118, 96, (AN, WR, AB, AN)),
            (60, 107, 52, (AB, RE, AB, RE)), (60, 176, 40, (AN, WR, AN, AB)), (60, 202, 40, (AN, WR, AN, WR)),
            (60, 202, 24, (AB, AN, WR, AN)),
        ],
        NORTH: [
            (58, 94, 160, (GB, GB, MA, GB)), (58, 78, 128, (GB, GR, GB, MA)), (58, 122, 128, (GB, GM, GB, GB)),
            (58, 86, 142, (MA, MA, GB, GB)), (58, 114, 142, (GR, GB, MA, GB)), (58, 40, 134, (GB, GB, GB, GB)),
            (58, 32, 120, (GB, GR, GB, GB)), (58, 160, 128, (MA, MA, MA, GB, MA)), (58, 174, 134, (MA, GB, MA, MA)),
            (59, 34, 94, (GR, GB, GM, GB)), (59, 58, 94, (GR, GR, GB, GM)), (59, 82, 95, (GB, GB, GR, GB)),
            (59, 110, 95, (GR, GM, GB, GB)), (59, 136, 95, (GB, GR, GB, MA)), (59, 160, 96, (GR, MA, GM, MA)),
            (59, 32, 60, (GB, GM, GB, GR)), (59, 72, 66, (GR, GR, GM, GB)), (60, 124, 66, (GR, GM, GR, GB)),
            (59, 166, 70, (LL, LL, EM, LL)), (60, 180, 58, (LL, EG, LL, LL)), (60, 38, 24, (GM, GM, GR, GM)),
            (60, 78, 28, (GR, GR, GM, GB)), (60, 122, 28, (GR, GM, GR, GB)), (60, 100, 40, (GR, GB, GM, GR, MA)),
        ],
        DEEP: [
            (60, 98, 150, (EG, LL, LL, EG)), (60, 80, 122, (EG, EM, EG, LL)), (60, 116, 122, (EG, EG, EM, LL)),
            (60, 58, 118, (EG, EM, LL, EG)), (60, 138, 118, (LL, LL, EG, EM)), (60, 44, 98, (EM, EM, LL, EG)),
            (60, 24, 88, (EM, LL, EM, LL)), (60, 74, 82, (EG, EM, EG, EM)), (60, 122, 82, (EM, EG, LL, EG)),
            (60, 98, 92, (LL, EM, LL, EG, EM)), (60, 98, 72, (EG, EG, EM, EM)), (60, 152, 90, (LL, LL, LL, EG)),
            (60, 176, 90, (LL, EG, LL, EM)), (60, 36, 46, (LL, EM, LL, EM)), (60, 60, 40, (EG, EG, LL, EM)),
            (60, 80, 36, (EG, EG, EM, EG)), (60, 116, 36, (EG, EM, EG, EM)), (60, 166, 60, (EM, EG, EM, EG)),
        ],
    }[name]
    return [[(x + dx, y + dy, m, lvl) for m, (dx, dy) in zip(who, _SPREAD)] for (lvl, x, y, who) in rows]


def trash_names():
    return {m for f in WINGS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    MOUTH: dict(shade={"layer": "shade_canopy_dapple", "strength": 0.2},
                particles={"sprites": ["p_leaf_green"], "count": 5, "size": 0.4, "fall": 6, "wind": 4, "sway": 8, "spin": 20}),
    EAST: dict(shade={"layer": "shade_canopy_dapple", "strength": 0.24},
               particles={"sprites": ["p_leaf_green"], "count": 6, "size": 0.4, "fall": 6, "wind": 4, "sway": 8, "spin": 20}),
    WEST: dict(shade={"layer": "shade_cave_vignette", "strength": 0.22},
               particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.35, "fall": -2, "wind": 0, "sway": 5, "spin": 0}),
    NORTH: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
                particles={"sprites": ["p_ember"], "count": 5, "size": 0.3, "fall": -3, "wind": 0, "sway": 5, "spin": 0}),
    DEEP: dict(shade={"layer": "shade_cave_vignette", "strength": 0.1},
               light={"layer": "light_dusk", "strength": 0.12, "breathe": 0.2},
               particles={"sprites": ["p_mote_holy"], "count": 6, "size": 0.35, "fall": -2, "wind": 0, "sway": 5, "spin": 0}),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    if name != MOUTH:
        from world.dungeon_packs import attach_packs
        avoid = [DOOR[name]] + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
        attach_packs(zone, [_snap(zone, p) for p in trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in getattr(zone, "chest_spots", []):
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS[name].items():
        setattr(zone, k, dict(v))
    return zone


if __name__ == "__main__":
    for f, z in build_all().items():
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        bad = [(x, y, m) for p in trash(f) for (x, y, m, _l) in p if not z.is_walkable(x, y)]
        print(f, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions), "+",
              len(z.heroic_boss_positions), "| packs", len(trash(f)), "| in walls or props", len(bad))
    print("skipped", SKIPPED)
