"""
Hand-built: Silithus's two dungeons (docs/silithus_brief.md). Kyle, 22 Dec 2026: "Two Dungeons. One is 58-60 and one is 60
only", heroic item level 69 "to match water zone".

TIN TAMAT (196x168, 58-60), under the Drowned Dunes. The town that came through from the Sahara and went under the sand the
same night. The hive got to it first, and it's been living there the way it thinks people do. The plan is a real town's:
one long street, a market square off the middle of it, and doors on either side.
    The Broken Roof ......... south: the way in
    The Watch House ......... south-west                       1 The Night Watch
    The Long Street ......... the middle, south to north
    The Salt Market ......... east                             2 Fair Price
    The Schoolroom .......... west                             3 The Teacher
    The Well Yard ........... south-east                       4 The Thing in the Well
    The Tower ............... north-west                       5 Eight O'Clock
    The Mayor's House ....... north                            6 The Mayor of Tin Tamat
    The Guest Room .......... north-east                       The Understudy (heroic only)

THE HIVE'S THROAT (60 only), under the Hivelands, two floors down (Kyle, 22 Dec 2026: "Don't forget Dungeons can be multiple
levels / floors too"). The first floor (200x184) is a throat: a wide mouth, a long swallow with rooms off it like ribs, and a
hole at the end.
    The Lip ................. south
    The Door Chamber ........ south, the first swallow         1 Doorkeeper Ikkat
    The Seed Beds ........... south-west                       2 Amberheart
    The Long Legs' Loft ..... south-east                       3 Aunt Many-Knees
    The Swallow ............. the middle
    The Copying Room ........ west                             4 Clerk Ossik
    The Wasps' Bell ......... east                             5 The Low Note
    The Drop ................ north, and the way down
THE HUNDRED MOUTHS (176x168) is the bottom of it, and it's shaped like what it is: you land on the tongue.
    The Landing ............. south
    The Word Store .......... west                             6 Swallower Uzzit
    The Echo Gallery ........ east, the long way round
    The Hundred Mouths ...... north                            7 The Throat
    The Quiet Cell .......... north-east                       Ninth-of-Many (heroic only)

THE BUILDING is Dire Maul's (tools/handbuilt_dire_maul.py: rooms, links, packs, dressing), run on this file's plans.
HARD CONTRACTS (world/portal_manager.py): DOOR and START below, one door each.
"""
import importlib.util
from pathlib import Path

TOWN, THROAT, MOUTHS = "Tin Tamat", "The Hive's Throat", "The Hive's Throat: The Hundred Mouths"
FLOORS = DUNGEONS = (TOWN, THROAT, MOUTHS)
REGION = {TOWN: "The Drowned Dunes", THROAT: "The Hivelands", MOUTHS: "The Hivelands"}
SLUG = {TOWN: "silithus_tamat", THROAT: "silithus_throat", MOUTHS: "silithus_mouths"}
BAKED = {f: f"assets/tiles/silithus/baked_{SLUG[f][9:]}" for f in FLOORS}
LEVELS = {TOWN: (58, 60), THROAT: (60, 60), MOUTHS: (60, 60)}
SIZE = {TOWN: (196, 168), THROAT: (200, 184), MOUTHS: (176, 168)}
DOOR = {TOWN: (98, 167), THROAT: (100, 183), MOUTHS: (88, 167)}
START = {TOWN: (98, 163), THROAT: (100, 179), MOUTHS: (88, 163)}
#: the hole between the Throat's two floors: where it is, and where you land coming back up it
DROP, DROP_BACK = (100, 44), (100, 50)
DESC = {
    TOWN: "A whole town with sand for a sky. The lamps are lit and the street's been swept, and somebody's put out two chairs "
          "by every door, all facing the wall.",
    THROAT: "It goes down, and it's warm, and the walls have ridges in them. Every sound you make comes back a moment later, "
            "a little better than you said it.",
    MOUTHS: "The bottom of it. The floor gives a little when you walk, and the walls are full of small mouths, and all of them "
            "are practising. They stop when you come in.",
}


def _engine():
    """Dire Maul's builder, as its own copy, so this file's plans never touch Dire Maul's."""
    spec = importlib.util.spec_from_file_location("silithus_dungeon_engine", Path(__file__).with_name("handbuilt_dire_maul.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


DM = _engine()
room, rect, lobes, R = DM.room, DM.rect, DM.lobes, DM.R
PLAN = {}

PLAN[TOWN] = dict(
    rooms={
        "The Broken Roof": room(rect(84, 144, 112, 165, 4), "sand"),
        "_the drift under the hole": room(lobes((98, 158, 9, 6), (91, 151, 5, 4)), "dune"),
        "The Long Street": room(rect(88, 44, 108, 146, 2), "street"),
        "_the swept line": room(rect(95, 44, 101, 146), "flags"),
        "The Watch House": room(rect(34, 118, 72, 146, 2), "floor"),
        "_the watch's yard": room(rect(42, 126, 60, 140, 2), "sand"),
        "The Well Yard": room(rect(126, 116, 172, 150, 5), "sand"),
        "_round the well": room(lobes((150, 133, 11, 9)), "flags"),
        "The Salt Market": room(rect(122, 66, 180, 100, 4), "street"),
        "_the salt on the floor": room(lobes((150, 84, 14, 9), (166, 76, 7, 5)), "salt"),
        "The Schoolroom": room(rect(18, 74, 70, 100, 2), "boards"),
        "_the front of the class": room(rect(18, 78, 32, 96, 1), "flags"),
        "The Tower": room(lobes((36, 38, 18, 17)), "floor"),
        "_the tower's stair": room(lobes((36, 36, 8, 8)), "carved"),
        "The Mayor's House": room(rect(72, 8, 126, 40, 5), "carved"),
        "_the good carpet": room(rect(90, 12, 108, 38, 2), "carpet"),
        "The Guest Room": room(rect(144, 14, 182, 42, 3), "carved"),
        "_the guest's rug": room(rect(154, 20, 174, 36, 3), "carpet"),
    },
    links=[([(98, 167), (98, 160)], 4, "sand", R), ([(90, 132), (70, 132)], 6, "floor", R), ([(106, 132), (128, 132)], 6, "sand", R),
           ([(106, 84), (124, 84)], 8, "street", R), ([(90, 87), (68, 87)], 6, "boards", R), ([(98, 46), (98, 38)], 7, "carved", R),
           ([(90, 58), (64, 54), (48, 46)], 6, "floor", R), ([(124, 26), (146, 28)], 6, "carved", R),
           ([(40, 118), (40, 98)], 5, "floor", R), ([(150, 118), (150, 98)], 6, "street", R)],
    cells=[(8, 128, 16, 136), (184, 128, 192, 136), (60, 14, 67, 22), (184, 78, 192, 86)],
    cell_links=[([(36, 132), (14, 132)], 2), ([(170, 132), (186, 132)], 2), ([(74, 18), (65, 18)], 2), ([(178, 82), (186, 82)], 2)],
    rocks=[(90, 112, 92, 115), (104, 100, 106, 103), (90, 70, 92, 73)], pools=[], pool_kind=None,
    bosses=[(50, 132, "The Night Watch"), (152, 84, "Fair Price"), (30, 87, "The Teacher"), (150, 132, "The Thing in the Well"),
            (36, 38, "Eight O'Clock"), (98, 20, "The Mayor of Tin Tamat")],
    final="The Mayor of Tin Tamat", heroic_bosses=[(164, 28, "The Understudy")],
    dressing=[
        ("si_buried_roof", 90, 151, 4, "core"), ("si_water_skins", 108, 150, 3, "core"),
        ("si_camel_saddle", 40, 124, 3, "core"), ("si_salt_stack", 66, 124, 3, "core"), ("si_rug_cushions", 64, 142, 2, "core"),
        ("si_tent_market", 130, 74, 5, "core"), ("si_tent_market", 146, 72, 5, "core"), ("si_tent_market", 172, 96, 5, "core"),
        ("si_salt_stack", 160, 96, 3, "core"), ("si_salt_stack", 134, 96, 3, "core"), ("si_salt_sledge", 176, 78, 3, "core"),
        ("si_desert_well", 150, 127, 4, "core"), ("si_date_palm", 132, 124, 6, "core"), ("si_date_palm", 168, 124, 6, "core"),
        ("si_water_skins", 134, 146, 3, "core"), ("si_mud_house", 166, 148, 6, "core"),
        *[("si_rug_cushions", x, y, 2, "core") for x in (42, 52, 62) for y in (82, 95)],
        ("si_word_wall", 22, 82, 5, "core"), ("si_word_wall", 22, 99, 5, "core"),
        ("si_hive_crystal", 26, 30, 3, "core"), ("si_hive_crystal", 48, 30, 3, "core"), ("si_hive_chimney", 24, 48, 6, "core"),
        ("si_hive_chimney", 50, 48, 6, "core"),
        ("si_mud_house", 82, 130, 5, "wall"), ("si_mud_house", 114, 112, 5, "wall"), ("si_mud_house_tall", 82, 108, 7, "wall"),
        ("si_mud_house", 114, 62, 5, "wall"), ("si_mud_house", 82, 72, 5, "wall"),
        ("si_tea_fire", 80, 26, 2, "core"), ("si_rug_cushions", 82, 16, 2, "core"), ("si_rug_cushions", 116, 16, 2, "core"),
        ("si_camel_saddle", 118, 34, 3, "core"), ("si_hive_crystal_large", 78, 38, 6, "core"),
        ("si_rug_cushions", 152, 22, 2, "core"), ("si_rug_cushions", 176, 36, 2, "core"), ("si_tea_fire", 176, 22, 3, "core"), ("si_camel_saddle", 150, 38, 3, "core"), ("si_water_skins", 178, 40, 4, "core"),
        ("si_tent_market", 128, 92, 5, "core"), ("si_water_skins", 176, 70, 4, "core"), ("si_camel_resting", 168, 90, 4, "core"),
        ("si_date_palm", 92, 156, 6, "core"), ("si_hive_crystal", 92, 48, 3, "core"), ("si_hive_crystal", 105, 60, 3, "core"),
        ("si_tent_small", 38, 142, 5, "core"), ("si_salt_sledge", 136, 132, 3, "core"),
    ],
)

PLAN[THROAT] = dict(
    rooms={
        "The Lip": room(lobes((100, 170, 22, 13), (84, 162, 10, 8), (116, 162, 10, 8)), "spoil", wall="wall_hive"),
        "The Door Chamber": room(lobes((100, 140, 26, 14)), "chitin", wall="wall_hive"),
        "_the doorsill": room(lobes((100, 132, 14, 5)), "resin", wall="wall_hive"),
        "The Seed Beds": room(lobes((42, 132, 28, 18), (28, 118, 13, 11)), "hive", wall="wall_hive"),
        "_the watered rows": room(lobes((46, 130, 15, 5), (44, 140, 13, 4)), "resin", wall="wall_hive"),
        "The Long Legs' Loft": room(lobes((158, 132, 28, 18), (172, 118, 13, 11)), "spoil", wall="wall_hive"),
        "_the loft's floor": room(lobes((160, 134, 13, 9)), "chitin", wall="wall_hive"),
        "The Swallow": room(lobes((100, 104, 17, 24), (100, 84, 13, 16)), "hive", wall="wall_hive"),
        "_the ridges": room(lobes((100, 112, 12, 4), (100, 99, 12, 4), (100, 86, 10, 4)), "chitin", wall="wall_hive"),
        "The Copying Room": room(lobes((38, 84, 24, 18), (24, 74, 12, 10)), "chitin", wall="wall_hive"),
        "_the spilled ink": room(lobes((32, 88, 8, 6), (44, 80, 6, 4)), "film", wall="wall_hive"),
        "The Wasps' Bell": room(lobes((162, 84, 22, 22)), "spoil", wall="wall_hive"),
        "_under the bell": room(lobes((162, 84, 10, 10)), "resin", wall="wall_hive"),
        "The Drop": room(lobes((100, 48, 24, 16), (84, 56, 10, 8), (116, 56, 10, 8)), "chitin", wall="wall_hive"),
        "_round the hole": room(lobes((100, 45, 12, 8)), "molten", wall="wall_hive"),
    },
    links=[([(100, 183), (100, 174)], 4, "spoil", R), ([(100, 160), (100, 148)], 8, "chitin", R),
           ([(78, 140), (64, 136)], 7, "hive", R), ([(122, 140), (136, 136)], 7, "spoil", R),
           ([(100, 132), (100, 120)], 8, "hive", R), ([(86, 98), (58, 88)], 7, "chitin", R), ([(114, 98), (144, 88)], 7, "spoil", R),
           ([(100, 74), (100, 60)], 9, "chitin", R), ([(34, 118), (34, 100)], 6, "hive", R), ([(166, 118), (164, 102)], 6, "spoil", R)],
    cells=[(4, 138, 12, 146), (188, 138, 196, 146), (188, 58, 196, 66), (52, 40, 60, 48)],
    cell_links=[([(22, 138), (10, 142)], 2), ([(178, 138), (190, 142)], 2), ([(176, 72), (190, 62)], 2), ([(80, 50), (58, 45)], 2)],
    rocks=[], pools=[(56, 118, 6.0, 4.0, 0.2), (146, 118, 5.0, 4.0, -0.2), (24, 92, 5.0, 3.5, 0.0), (176, 98, 5.0, 3.5, 0.0)], pool_kind="resin",
    bosses=[(100, 140, "Doorkeeper Ikkat"), (42, 132, "Amberheart"), (160, 132, "Aunt Many-Knees"), (36, 84, "Clerk Ossik"),
            (162, 84, "The Low Note")],
    final="The Low Note", heroic_bosses=[],
    dressing=[
        ("si_hive_chimney", 82, 160, 6, "core"), ("si_hive_chimney", 118, 160, 6, "core"), ("sf_carapace_heap", 90, 174, 2, "core"),
        ("si_hive_chimney", 80, 146, 6, "core"), ("si_hive_chimney", 120, 146, 6, "core"),
        *[("si_hive_crystal", x, y, 3, "core") for x in (30, 40, 50, 60) for y in (127, 146)], ("si_hive_crystal_large", 24, 122, 6, "core"),
        ("wd_egg_cluster", 146, 142, 3, "core"), ("wd_egg_cluster", 174, 142, 3, "core"), ("wd_resin_column", 178, 122, 5, "core"),
        ("wd_chitin_pile", 150, 124, 3, "core"), ("wd_resin_pillar", 86, 104, 5, "core"), ("wd_resin_pillar", 114, 104, 5, "core"),
        ("si_word_wall", 26, 78, 6, "core"), ("si_word_wall", 38, 74, 6, "core"), ("si_word_wall", 50, 78, 6, "core"),
        ("si_word_wall", 50, 98, 5, "core"),
        ("wd_resin_column", 150, 76, 5, "core"), ("wd_resin_column", 174, 76, 5, "core"), ("wd_resin_column", 150, 98, 5, "core"),
        ("sf_tunnel_mouth", 100, 43, 6, False), ("si_hive_crystal_large", 86, 40, 7, "core"), ("si_hive_crystal_large", 114, 40, 7, "core"),
    ],
)



PLAN[MOUTHS] = dict(
    rooms={
        "The Landing": room(lobes((88, 150, 22, 14), (70, 144, 10, 8), (106, 144, 10, 8)), "molten", wall="wall_hive"),
        "_the edge of the tongue": room(lobes((72, 144, 7, 5), (104, 144, 7, 5)), "chitin", wall="wall_hive"),
        "The Long Tongue": room(rect(78, 84, 98, 140, 6), "molten", wall="wall_hive"),
        "The Word Store": room(lobes((36, 112, 25, 18), (24, 98, 12, 11), (46, 124, 13, 9)), "hive", wall="wall_hive"),
        "_the kept words": room(lobes((34, 112, 12, 8)), "film", wall="wall_hive"),
        "The Echo Gallery": room(lobes((142, 126, 16, 13), (152, 106, 12, 15), (146, 86, 13, 13)), "chitin", wall="wall_hive"),
        "_the worn path": room(lobes((143, 126, 7, 6), (152, 107, 5, 9), (146, 87, 6, 7)), "resin", wall="wall_hive"),
        "The Hundred Mouths": room(lobes((88, 40, 38, 25), (60, 56, 15, 12), (116, 56, 15, 12)), "chitin", wall="wall_hive"),
        "_the root of the tongue": room(lobes((88, 62, 10, 18), (88, 38, 16, 11)), "molten", wall="wall_hive"),
        "The Quiet Cell": room(lobes((152, 34, 16, 14)), "chalk", wall="wall_hive"),
    },
    links=[([(88, 167), (88, 158)], 4, "molten", R), ([(88, 142), (88, 134)], 9, "molten", R), ([(80, 112), (58, 112)], 7, "hive", R),
           ([(96, 128), (128, 128)], 7, "chitin", R), ([(136, 80), (118, 62)], 7, "chitin", R), ([(88, 90), (88, 60)], 9, "molten", R),
           ([(28, 90), (36, 72), (52, 60)], 6, "hive", R), ([(122, 38), (140, 35)], 5, "chalk", R)],
    cells=[(4, 122, 12, 130), (164, 134, 172, 142), (22, 22, 30, 30)],
    cell_links=[([(24, 118), (10, 126)], 2), ([(152, 132), (168, 138)], 2), ([(54, 34), (28, 27)], 2)],
    rocks=[], pools=[(62, 36, 6.0, 5.0, 0.0), (114, 36, 6.0, 5.0, 0.0), (52, 102, 5.0, 3.5, 0.0), (138, 118, 4.0, 3.0, 0.0)],
    pool_kind="resin",
    bosses=[(34, 112, "Swallower Uzzit"), (88, 36, "The Throat")], final="The Throat", heroic_bosses=[(152, 34, "Ninth-of-Many")],
    dressing=[
        ("si_hive_chimney", 74, 152, 6, "core"), ("si_hive_chimney", 102, 152, 6, "core"),
        ("si_word_wall", 20, 102, 6, "core"), ("si_word_wall", 32, 98, 6, "core"), ("si_word_wall", 44, 128, 6, "core"),
        ("wd_egg_cluster", 24, 122, 3, "core"), ("si_hive_crystal_large", 158, 118, 6, "core"), ("si_hive_crystal_large", 136, 92, 6, "core"),
        ("si_hive_chimney", 58, 58, 7, "core"), ("si_hive_chimney", 118, 58, 7, "core"), ("si_hive_crystal_large", 74, 26, 7, "core"),
        ("si_hive_crystal_large", 102, 26, 7, "core"), ("wd_egg_cluster", 66, 62, 3, "core"), ("wd_egg_cluster", 110, 62, 3, "core"),
        ("si_unjoined_mound", 158, 30, 5, "core"), ("si_rug_cushions", 146, 42, 2, "core"),
    ],
)


def _furnish():
    """Fill the edges of the rooms: household things along the town's walls, and what the hive leaves along its own. Each
    thing goes a few tiles in from the wall, clear of the bosses, the doors, the cells' ways in and what's already there."""
    import math
    sets = {TOWN: ("sn_clay_vessel", "si_rug_cushions", "si_salt_stack", "si_water_skins", "sn_drying_rack", "si_camel_saddle",
                   "sn_clay_vessel", "si_tea_fire", "sn_rope_coil", "si_hive_crystal"),
            THROAT: ("wd_egg_cluster", "si_hive_crystal", "wd_resin_mound", "sf_chitin_spire", "wd_chitin_pile", "sf_resin_growth",
                     "wd_dirt_heap", "si_hive_chimney", "sf_egg_cluster", "wd_resin_column")}
    sets[MOUTHS] = sets[THROAT][::-1]
    tall = {"si_salt_stack": 3, "si_water_skins": 4, "sn_drying_rack": 3, "si_camel_saddle": 3, "si_hive_crystal": 3,
            "sf_chitin_spire": 5, "si_hive_chimney": 6, "wd_resin_column": 5, "wd_egg_cluster": 3, "sf_resin_growth": 3,
            "wd_resin_mound": 3, "sf_egg_cluster": 3}
    for f, names in sets.items():
        P = PLAN[f]
        busy = [(d[1], d[2], 6) for d in P["dressing"]] + [(b[0], b[1], 9) for b in P["bosses"] + P["heroic_bosses"]]
        for pts, width, _fl, _w in P["links"]:
            busy += [(x, y, width / 2 + 5) for (x, y) in (pts[0], pts[-1])]
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) // 3))
                busy += [(ax + (bx - ax) * i / n, ay + (by - ay) * i / n, width / 2 + 3) for i in range(n + 1)]
        for pts, _w2 in P["cell_links"]:
            busy += [(pts[0][0], pts[0][1], 6)]
        k = 0
        for rn, r in P["rooms"].items():
            if rn.startswith("_"):
                continue
            sh = r["shape"]
            if sh[0] == "rect":
                _k, x0, y0, x1, y1, _cut = sh
                ring = [(x, y) for y in (y0 + 4, y1 - 2) for x in range(x0 + 5, x1 - 3, 7)] + \
                       [(x, y) for x in (x0 + 3, x1 - 3) for y in range(y0 + 9, y1 - 5, 7)]
            else:
                ring = [(int(cx + (rx - 3.5) * math.cos(t)), int(cy + (ry - 3.0) * math.sin(t)))
                        for (cx, cy, rx, ry) in sh[1] for t in [i * 2 * math.pi / max(6, int((rx + ry) / 3)) + 0.4
                                                                for i in range(max(6, int((rx + ry) / 3)))]]
            shapes = [q["shape"] for q in P["rooms"].values()]
            for (x, y) in ring:
                if any(math.hypot(x - a, y - b) < d for a, b, d in busy):
                    continue
                if sh[0] != "rect" and sum(((x - cx) / (rx - 2)) ** 2 + ((y - cy) / (ry - 2)) ** 2 < 0.72
                                           for (cx, cy, rx, ry) in sh[1]):
                    continue                                    # inside another of the room's lobes: that's its middle
                if any(((x - p[0]) / (p[2] + 2)) ** 2 + ((y - p[1]) / (p[3] + 2)) ** 2 < 1 for p in P["pools"]):
                    continue
                n = names[k % len(names)]
                k += 1
                P["dressing"].append((n, x, y, tall.get(n, 2), "core"))
                busy.append((x, y, 6))


_furnish()
for _k in ("PLAN", "SIZE", "SLUG", "BAKED", "DESC", "DOOR", "START"):
    setattr(DM, _k, globals()[_k])
DM.FLOORS = FLOORS
BOSSES, SKIPPED = DM.BOSSES, DM.SKIPPED
regions = DM.regions


def _props():
    """The desert's own things, by name, for the engine's dressing."""
    import glob
    import os
    for f in glob.glob("assets/tiles/silithus/props/*.png") + glob.glob("assets/tiles/shimmering_flats/props/*.png") \
            + glob.glob("assets/tiles/southern_needles/props/*.png"):
        DM._LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def build_floor(name):
    _props()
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
    """Packs of four and five, each given as a spot and who's in it."""
    TN, WA, SC, PU, HA, DR = ("Tamat Neighbour", "Tamat Watchman", "Floorboard Scuttler", "Prize Pupil", "Tamat Houseguest",
                              "Sand-Drowned Drift")
    TD, TS, TP, TW, TL, TC = ("Throat Digger", "Throat Shieldhead", "Throat Spitter", "Throat Wasp", "Throat Longleg",
                              "Word-Carrier")
    rows = {
        TOWN: [
            (58, 98, 148, (SC, SC, DR, SC)), (58, 98, 126, (TN, TN, WA, TN)), (58, 80, 132, (WA, SC, WA, TN)),
            (58, 62, 128, (WA, WA, TN, WA)), (59, 116, 132, (DR, SC, DR, SC)), (59, 134, 136, (DR, DR, SC, TN)),
            (58, 98, 104, (TN, WA, TN, TN)), (59, 114, 84, (TN, HA, TN, SC)), (59, 134, 86, (HA, TN, WA, TN)),
            (59, 170, 88, (TN, TN, HA, WA)), (59, 80, 87, (PU, PU, SC, PU)), (59, 54, 88, (PU, PU, PU, TN, PU)),
            (59, 98, 66, (WA, HA, WA, HA)), (59, 68, 54, (SC, WA, SC, WA)), (60, 98, 50, (HA, HA, WA, WA)),
            (60, 134, 27, (HA, HA, TN, HA)),
        ],
        THROAT: [
            (60, 100, 166, (TD, TW, TD, TW)), (60, 86, 150, (TS, TD, TP, TD)), (60, 114, 150, (TS, TW, TP, TW)),
            (60, 72, 138, (TD, TP, TD, TP)), (60, 30, 118, (TD, TD, TP, TC)), (60, 130, 138, (TL, TW, TL, TW)),
            (60, 172, 118, (TL, TL, TC, TL)), (60, 100, 116, (TS, TC, TS, TP)), (60, 100, 92, (TS, TS, TC, TL, TW)),
            (60, 72, 93, (TC, TP, TC, TD)), (60, 34, 108, (TD, TC, TD, TC)), (60, 128, 93, (TW, TW, TL, TW)),
            (60, 165, 110, (TW, TL, TW, TW)), (60, 100, 68, (TS, TC, TS, TC)),
        ],
        MOUTHS: [
            (60, 88, 128, (TC, TC, TC, TC, TC)), (60, 70, 146, (TS, TP, TC, TS)), (60, 106, 146, (TL, TW, TC, TL)),
            (60, 88, 104, (TS, TC, TS, TC)), (60, 64, 112, (TP, TC, TP, TD)), (60, 48, 124, (TC, TP, TC, TP)),
            (60, 124, 128, (TW, TL, TW, TC)), (60, 152, 110, (TL, TW, TL, TC, TW)), (60, 144, 84, (TW, TC, TL, TW)),
            (60, 36, 74, (TD, TS, TD, TC)), (60, 88, 74, (TS, TS, TC, TP, TC)), (60, 60, 54, (TC, TS, TL, TP)),
            (60, 116, 54, (TC, TS, TL, TP)), (60, 131, 37, (TS, TS, TC, TS)),
        ],
    }[name]
    return [[(x + dx, y + dy, m, lvl) for m, (dx, dy) in zip(who, DM._SPREAD)] for (lvl, x, y, who) in rows]


def trash_names(floors=FLOORS):
    return {m for f in floors for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    TOWN: dict(shade={"layer": "shade_cave_vignette", "strength": 0.22},
               particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.3, "fall": 3, "wind": 1, "sway": 5, "spin": 0}),
    THROAT: dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
                 particles={"sprites": ["p_ember"], "count": 8, "size": 0.3, "fall": -5, "wind": 0, "sway": 8, "spin": 0}),
}
EFFECTS[MOUTHS] = EFFECTS[THROAT]


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    avoid = [DOOR[name]] + ([DROP] if name == THROAT else []) + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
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
