"""
Hand-built THE HOLLOW BELOW, level 60, heroic only: under the Bone Fields in Desolace Middle (claude/hollow_below_brief.md).

Kyle, 20 Dec 2026: "I kind of want a kodo graveyard one too. This one can be lvl 60 + heroic one only", and his spec: three
layers under the oldest part of the graveyard, four bosses each, older, stranger and more corrupted the deeper the party goes.
"No spirals or half spirals", "Try some more creative builds", and "each layer looks same???", so each has a shape of its own.
Rebuilt 22 Dec 2026 on tools/cave_kit.py (it had sixteen things in it a floor). Same rooms, bosses, fights and loot.

THE ANCIENT BURIAL GROUNDS (150x130): the whole layer is the inside of one kodo, the size of a town. You come in at the hips (the Bone Gate, 1
    Gravemaw), the Burial Gallery is its spine, and the ways off it are its ribs: west to the Ossuary Field (2 The Bone Collector) and the Calf
    Graves, east to the Warlord's Barrow (3 Kharzul the Unburied) and the Old Kraal Tombs. The Spirit Well is its skull (4 Spiritcaller Yorga): one
    eye's full of blue light, the other's empty, and the way down goes out through its mouth.
THE HIDDEN DEPTHS (160x140): one great cavern round the spring lake. The kodo's hoofprints go down to the water and into it, and there aren't any
    coming out. The Spring Shrine's on its island (6 High Shaman Tharok), the Root Hall's west (5 The Deep Tangle), the Crystal Gallery's
    east (7 The Crystal Devourer), and the Warden's Gate is north (8 Stonewarden Korgath).
THE FORGOTTEN SANCTUARY (160x150): the old centaur city, straight streets and halls, split by a green crack. A chain runs through every hall in it, and
    they all go to the same pit in the middle (11 The Chained Abomination). The Throne of Tharaz is west (9), the Oracle's Temple east (10),
    and the Heart's Chamber north (12), the one place the city broke open into cave.

HARD CONTRACTS (world/portal_manager.py): the Burial Grounds' door <-> Desolace Middle's Bone Fields (DOOR_IN); each layer's DOWN <-> the next
one's DOOR; and the Forgotten Sanctuary's DOWN is a way up, out beside the first door (WAY_UP_ARRIVE).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

BURIAL = "The Hollow Below: The Ancient Burial Grounds"
DEPTHS = "The Hollow Below: The Hidden Depths"
SANCTUARY = "The Hollow Below: The Forgotten Sanctuary"
FLOORS = (BURIAL, DEPTHS, SANCTUARY)
REGION = "Desolace Middle"
SLUG = {BURIAL: "hollow_below_burial", DEPTHS: "hollow_below_depths", SANCTUARY: "hollow_below_sanctuary"}
BAKED = {f: f"assets/tiles/desolace/baked_{SLUG[f]}" for f in FLOORS}
LEVELS = {f: (60, 60) for f in FLOORS}
DESC = {
    BURIAL: "Under the oldest part of the Bone Fields: natural caverns and burial chambers, with the bones of kodo set "
            "into the walls and pale blue spirit lights drifting through the dark.",
    DEPTHS: "A world under the world: springs, roots as thick as towers, crystal in violet and amber, and old centaur "
            "shrines built into all of it.",
    SANCTUARY: "The deepest layer, the ruins of a centaur city older than any clan. The stone is blackened, the crystals "
               "have gone dark, and a sickly green light comes up from underneath.",
}
#: each floor's door, on its bottom edge; and its way on, on its top edge
DOOR = {BURIAL: (75, 129), DEPTHS: (84, 139), SANCTUARY: (78, 149)}
START = {BURIAL: (75, 123), DEPTHS: (84, 132), SANCTUARY: (78, 143)}
DOWN = {BURIAL: (75, 0), DEPTHS: (80, 0), SANCTUARY: (80, 0)}
#: Desolace Middle's door into the Burial Grounds, and where the last layer's way up comes out (both on the Bone Fields)
DOOR_IN = (156, 58)
DOOR_IN_ARRIVE = (156, 61)
WAY_UP_ARRIVE = (161, 61)
DS, DW, CS = "desolace/ground/ds_", "deadwind/ground/dw_", "caelora/ground/cs_"
EFFECTS = {
    BURIAL: dict(shade={"layer": "shade_cave_vignette", "strength": 0.30}, light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.35},
                 particles={"sprites": ["p_mote_arcane"], "count": 8, "size": 0.35, "fall": -2, "wind": 0, "sway": 6, "spin": 0}),
    DEPTHS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26}, light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
                 particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.35, "fall": -3, "wind": 0, "sway": 6, "spin": 0}),
    SANCTUARY: dict(shade={"layer": "shade_cave_vignette", "strength": 0.32}, light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.4},
                    particles={"sprites": ["p_spore_fel"], "count": 6, "size": 0.35, "fall": -1, "wind": 0, "sway": 6, "spin": 0}),
}
_quiet = dict(edge=[], bits=[])


def _pack(level, *packs):
    """(middle, who): the members stand in a loose knot round it"""
    ring = [(0, 0), (3, 1), (-3, 1), (1, -3), (-1, 3)]
    who = {"K": "Bone-Kept Kodo", "W": "Burial Spirit-Light", "R": "Unburied Rider", "G": "Grave-Singer", "L": "Deep Root Lasher", "C": "Spring-Fed Crawler", "A": "Amberglass Stalker", "S": "Shrinekeeper Sentinel",
           "l": "Sanctuary Lancer", "a": "Blackened Acolyte", "s": "Blackstone Sentinel", "t": "Throne Courtier"}
    return [(level, [(x + dx, y + dy, who[c]) for c, (dx, dy) in zip(mix, ring)]) for (x, y), mix in packs]


def _along(prop, h, pts, step=3.0, how=False):
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / step))
        out += [(prop, round(ax + (bx - ax) * i / n), round(ay + (by - ay) * i / n), h, how) for i in range(n)]
    return out


# ------------------------------------------------------------------------------------------------ the kodo
def _both(pts):
    return pts, [(150 - x, y) for x, y in pts]


_RIBS = [r for pts in ([(70, 101), (54, 103), (40, 98), (28, 86)], [(70, 85), (56, 86), (40, 78)], [(70, 65), (56, 62), (40, 64)], [(70, 48), (54, 44), (36, 32)]) for r in _both(pts)]
_HORNS = [r for r in _both([(58, 22), (47, 17), (42, 9), (46, 4)])]
_TAIL = [(56, 114), (40, 120), (22, 116), (12, 108)]
_BONE = [("ds_kodo_ribcage", 5), ("sn_kodo_skull", 3), ("ds_burial_marker", 5), ("dw_bone_heap", 3), ("ds_spirit_cairn", 4)]
_GRAVE = [("ds_burial_marker", 5), ("ds_spirit_cairn", 4), ("dw_open_grave", 4), ("ds_jars_baskets", 3)]

# ------------------------------------------------------------------------------------------------ the lake
_LAKE = (80, 80, 36, 19)
_ROOTS = [("cs_root_wall", 7), ("cs_root_arch", 6), ("cs_root_knot", 4), ("wd_wall_root", 6), ("cs_root_cocoon", 5)]
_SHORE = [("wd_wall_root", 7), ("ud_shroom_cluster_blue", 4), ("cs_glow_mushrooms", 4), ("cs_root_arch", 5), ("ds_gelkis_stones", 4), ("cs_root_wall", 8)]

# ------------------------------------------------------------------------------------------------ the city
_CITY = [("ud_statue_armless", 6), ("ud_broken_column", 6), ("fw_fel_brazier", 4), ("ud_masonry_rubble", 3)]
#: a link every three tiles: one lying flat, the next on its edge
_CHAINS = [("hb_link_%s_%s" % ("flat" if i % 2 else "edge", t), x, y, 5, "wall") for t, pts in (("h", [(x, 86) for x in range(14, 68, 3)]), ("h", [(146 - x, 86) for x in range(0, 54, 3)]), ("v", [(80, y) for y in range(91, 113, 3)]), ("v", [(80, y) for y in range(34, 66, 3)])) for i, (x, y) in enumerate(pts)]
_CRACKS = [((62, 14), (70, 17), (73, 13), (82, 15), (90, 12), (97, 16), (91, 15), (82, 18), (74, 16), (70, 20)),
           ((122, 95), (127, 92), (132, 96), (138, 94), (133, 99), (128, 95), (125, 98)),
           ((90, 113), (95, 117), (93, 121), (99, 127), (95, 127), (90, 121), (92, 117)),
           ((16, 40), (22, 43), (27, 41), (33, 46), (27, 44), (22, 46))]

PLANS = {
    BURIAL: dict(
        seed=1201, size=(150, 130),
        rooms={"The Bone Gate": room(lobes((75, 111, 26, 12), (75, 119, 14, 8)), "bone", edge=_BONE),
               "The Burial Gallery": room(poly((67, 106), (66, 92), (68, 76), (66, 60), (68, 44), (67, 34), (83, 34), (82, 44), (84, 60), (82, 76), (84, 92), (83, 106)), "earth", edge=[]),
               "The Hall of Lights": room(lobes((75, 66, 14, 10)), "earth", edge=[]),
               **{f"_vert_{i}": room(lobes((75, y, 5, 2)), "pale", **_quiet) for i, y in enumerate(range(40, 104, 7))},
               "The Ossuary Field": room(lobes((25, 70, 20, 20), (18, 82, 13, 10)), "crust", edge=[("ds_kodo_ribcage", 6), ("dw_ossuary", 5), ("dw_bone_heap", 3), ("vot_beast_ribcage", 5), ("ds_kodo_skull_giant", 5)]),
               "The Warlord's Barrow": room(rect(104, 56, 136, 88, 3), "flag", edge=[("ashx_burial_niche_wall", 5), ("ds_magram_banner", 5), ("ds_magram_trophies", 4), ("ds_burial_marker", 5)]),
               "The Calf Graves": room(lobes((25, 27, 16, 13)), "earth", edge=[("ds_spirit_cairn", 3), ("ds_burial_marker", 3), ("sn_kodo_skull", 2), ("ds_jars_baskets", 2)]),
               "The Old Kraal Tombs": room(lobes((125, 27, 16, 13)), "flag", edge=[("sm_sarcophagus", 3), ("ds_magram_stakes", 4), ("ds_gelkis_totem", 5), ("dw_open_grave", 4)]),
               "The Spirit Well": room(lobes((75, 23, 24, 13), (75, 10, 14, 9)), "pale", edge=[("ds_spirit_cairn", 4), ("dw_bone_nest", 3)]),
               "_eye": room(lobes((63, 21, 6, 4)), "well", **_quiet), "_socket": room(lobes((87, 21, 6, 4)), "socket", **_quiet)},
        links=[(r, 8, "bone") for r in _RIBS] + [(h, 6, "pale") for h in _HORNS] + [(_TAIL, 6, "bone"), ([(24, 38), (24, 54)], 7, "earth"), ([(125, 38), (122, 58)], 7, "earth"), ([(75, 8), (75, 0)], 7, "pale")],
        solid_floors=("well", "socket"), glows=[("well", (110, 175, 255), 5.0, .55), ("pale", (150, 180, 230), 1.6, .07)],
        floors={"bone": (DS + "bone_dust", .74), "earth": (DW + "grave_earth", .84), "pale": (DS + "ash_pale", .92), "crust": (DW + "bone_crust", .78), "flag": (DW + "grave_flags", .86), "well": (DS + "spring_water", 1.0), "socket": (DW + "black_pond", .7)},
        walls={"wall": (DS + "grey_cliff", .50)}, cfg=dict(ao=0.45, lip_col=(0.62, 0.64, 0.68), deep_dark=0.36, foam_col=(170, 200, 230)),
        bosses=[(75, 103, "Gravemaw"), (24, 68, "The Bone Collector"), (120, 73, "Kharzul the Unburied"), (75, 27, "Spiritcaller Yorga")], final="Spiritcaller Yorga", chests=[(46, 5), (104, 5), (12, 109)],
        bits=[("dw_bone_heap", 1), ("den_rock_rubble", 1), ("pl_skull_pile", 1)],
        dressing=[*[("ds_kodo_ribcage", x, y, 7, "core") for y in (94, 76, 57, 41) for x in (69, 81)], *[("ds_spirit_cairn", x, y, 4, "core") for x, y in ((66, 62), (84, 62), (66, 71), (84, 71), (75, 58))], ("ds_kodo_spine", 63, 114, 8, "core"), ("ds_kodo_spine", 89, 114, 8, "core"), ("ds_kodo_skull_giant", 56, 108, 6, "core"),
                  ("ds_kodo_skull_giant", 95, 107, 6, "core"), ("ds_horn_ring", 25, 62, 6, "core"), ("den_leg_bones", 30, 78, 4, "core"), ("dw_many_ribs", 14, 74, 6, "core"), ("na_sorted_bones", 34, 68, 3, "core"), ("na_sorted_bones", 34, 74, 3, "core"), ("na_sorted_bones", 18, 64, 3, "core"),
                  *[("sm_sarcophagus", x, y, 4, "core") for x in (111, 129) for y in (66, 74, 82)], ("sarcophagus", 120, 63, 5, "core"), ("ds_gelkis_drum", 114, 60, 3, "core"), ("ds_gelkis_drum", 126, 60, 3, "core"), *[("ds_magram_banner", x, 58, 6, "core") for x in (108, 132)],
                  *[("ds_spirit_cairn", x, y, 2, "core") for x, y in ((18, 24), (23, 21), (29, 22), (33, 27), (20, 31), (27, 33))], ("sm_sarcophagus", 120, 23, 3, "core"), ("sm_sarcophagus", 129, 23, 3, "core"), ("ashx_burial_niche_wall", 125, 17, 5, "core"),
                  ("ds_earthmother_shrine", 75, 18, 4, "core"), ("ds_gelkis_totem", 70, 35, 6, "core"), ("ds_gelkis_totem", 80, 35, 6, "core"), ("ds_spirit_cairn", 52, 26, 4, "core"), ("ds_spirit_cairn", 98, 26, 4, "core"), ("ds_kodo_spine", 34, 117, 6, "core")],
        packs=_pack(60, ((60, 112), "RRGW"), ((91, 113), "KRGW"), ((75, 91), "KWRW"), ((74, 77), "KWGRW"), ((50, 102), "RGRW"), ((50, 62), "KRGW"), ((20, 84), "KWRW"), ((100, 102), "WWGR"), ((99, 63), "KRWG"), ((75, 52), "RGWRW"), ((50, 41), "KWRG"), ((100, 41), "KGRW"), ((125, 29), "KWRW"), ((25, 28), "RGWW"))),
    DEPTHS: dict(
        seed=1301, size=(160, 140),
        rooms={"The Spring Stair": room(lobes((84, 121, 17, 13)), "mud", edge=_SHORE), "The Spring Shrine": room(lobes((80, 80, 52, 31), (54, 62, 22, 15), (108, 101, 23, 14), (50, 100, 19, 12), (110, 59, 20, 13)), "soil", edge=_SHORE), "_lake": room(lobes(_LAKE), "lake", **_quiet), "_deep": room(lobes((80, 80, 26, 13)), "deep", **_quiet), "_island": room(lobes((80, 78, 15, 9)), "mud", **_quiet),
               "_rootw": room(poly((40, 82), (68, 76), (68, 82), (40, 89)), "roots", **_quiet), "_roote": room(poly((92, 74), (120, 68), (121, 75), (92, 80)), "roots", **_quiet), "_track": room(poly((79, 118), (75, 104), (76, 95), (84, 95), (84, 104), (88, 118)), "hoof", **_quiet),
               "The Root Hall": room(lobes((25, 84, 20, 16), (19, 99, 16, 12)), "roots", edge=_ROOTS), "The Crystal Gallery": room(lobes((138, 55, 18, 12), (143, 71, 14, 12)), "gem", edge=[("ud_crystal_violet", 6), ("cs_root_crystal", 6), ("sk_crystal_gold", 5), ("ud_geode_open", 5), ("ud_crystal_spire", 6)]),
               "The Warden's Gate": room(rect(60, 6, 100, 34, 3), "flag", edge=[("ud_statue_armless", 6), ("ds_gelkis_stones", 4), ("ud_crystal_violet", 4), ("ud_broken_column", 6)]), "The Amber Seep": room(lobes((20, 40, 15, 12), (32, 31, 12, 9)), "amber", edge=[("cs_sap_column", 6), ("cs_amber_sap_pool", 3), ("cs_root_cocoon", 5), ("cs_sap_crystal_cluster", 4)]),
               "The Mineral Shelf": room(lobes((136, 106, 14, 11), (147, 115, 11, 9)), "gem", edge=[("ud_lattice_growth", 4), ("ud_crystal_cyan", 5), ("ud_stalagmites", 5), ("sk_crystal_boulder", 3)])},
        links=[([(80, 50), (80, 32)], 9, "soil"), ([(84, 114), (82, 104)], 14, "mud"), ([(22, 48), (22, 72)], 7, "amber"), ([(32, 42), (50, 60)], 7, "soil"), ([(128, 105), (114, 98)], 7, "soil"), ([(140, 98), (140, 78)], 7, "gem"), ([(80, 8), (80, 0)], 7, "flag")],
        solid_floors=("lake", "deep"), glows=[("lake", (110, 215, 205), 3.2, .24), ("gem", (160, 120, 255), 2.0, .12), ("amber", (255, 180, 80), 1.8, .12)],
        floors={"soil": (DW + "root_soil", .86), "mud": (DS + "spring_mud", .80), "lake": (DS + "spring_water", .92), "deep": (DS + "spring_water", .58), "hoof": (DS + "hoof_trail", .62), "roots": (CS + "woven_roots", .62), "gem": (CS + "amethyst_gravel", .74), "amber": (CS + "amber_litter", .66), "flag": (DW + "grave_flags", .96)},
        walls={"wall": (CS + "wall_lichen_drip", .52)}, cfg=dict(ao=0.42, lip_col=(0.5, 0.65, 0.6), deep_dark=0.34, foam_col=(190, 225, 215)),
        bosses=[(24, 90, "The Deep Tangle"), (80, 80, "High Shaman Tharok"), (140, 60, "The Crystal Devourer"), (80, 22, "Stonewarden Korgath")], final="Stonewarden Korgath", chests=[(12, 34), (148, 114), (96, 10)],
        bits=[("den_rock_rubble", 1), ("ud_shroom_small", 1)],
        dressing=[("ds_earthmother_shrine", 80, 73, 6, "core"), ("ds_gelkis_totem", 71, 75, 6, "core"), ("ds_gelkis_totem", 89, 75, 6, "core"), ("ds_spirit_cairn", 73, 84, 3, "core"), ("ds_spirit_cairn", 87, 84, 3, "core"), ("vot_beast_ribcage", 76, 96, 5, "wall"), ("ds_kodo_ribcage", 66, 92, 6, "wall"), ("ds_kodo_skull_giant", 97, 92, 6, "wall"),
                  ("ds_kodo_ribcage", 104, 86, 5, "wall"), ("ds_kodo_spine", 57, 72, 6, "wall"), ("sn_kodo_skull", 60, 90, 3, "wall"), ("sn_kodo_skull", 88, 96, 3, "wall"), ("ds_kodo_skull_giant", 90, 65, 5, "wall"), ("ds_kodo_ribcage", 70, 66, 5, "wall"), ("cs_glow_lilies", 52, 80, 3, "wall"), ("cs_glow_lilies", 108, 78, 3, "wall"), ("cs_glow_lilies", 80, 63, 3, "wall"),
                  ("cs_colossal_trunk", 46, 66, 12, "core"), ("cs_colossal_trunk", 112, 97, 11, "core"), ("wd_wall_root", 60, 106, 9, "core"), ("cs_travertine_lip", 96, 118, 7, "core"), ("cs_travertine_lip", 73, 126, 6, "core"), ("cs_glow_moss_curtain", 60, 53, 6, "core"), ("cs_glow_moss_curtain", 100, 53, 6, "core"),
                  ("cs_root_heart", 24, 78, 9, "core"), ("fr_root_cage", 14, 90, 5, "core"), ("fr_root_cage", 35, 94, 5, "core"), ("wt_root_offerings", 24, 100, 4, "core"), ("cs_colossal_trunk", 14, 102, 8, "core"), ("ud_crystal_violet", 131, 56, 8, "core"), ("cs_root_crystal", 148, 68, 7, "core"), ("sk_crystal_gold", 133, 70, 6, "core"), ("cs_gnawed_crystal_boulder", 144, 51, 5, "core"), ("cs_gnawed_crystal_boulder", 128, 66, 4, "core"),
                  ("ud_fallen_arch", 80, 30, 8, False), ("ds_gelkis_totem", 73, 32, 7, "core"), ("ds_gelkis_totem", 87, 32, 7, "core"), ("ud_statue_armless", 70, 14, 7, "core"), ("ud_statue_armless", 90, 14, 7, "core"), ("cs_sap_column", 22, 32, 8, "core"), ("ud_glow_pool", 139, 108, 5, "core")],
        packs=_pack(60, ((84, 118), "CCSC"), ((62, 104), "LLCL"), ((100, 102), "CCSS"), ((40, 76), "LLCSL"), ((122, 84), "AACS"), ((100, 56), "SCSC"), ((62, 57), "SCSS"), ((36, 100), "LLCL"), ((122, 62), "AASA"), ((80, 42), "SLACA"), ((22, 42), "LCLS"), ((138, 104), "AACS"))),
    SANCTUARY: dict(
        seed=1401, size=(160, 150),
        rooms={"The Sanctuary Steps": room(rect(64, 134, 92, 148, 2), "flag", edge=_CITY), "The Grand Plaza": room(rect(54, 106, 104, 132, 3), "flag", edge=_CITY), "The Throne of Tharaz": room(rect(10, 70, 50, 106, 2), "black", edge=[("ds_magram_banner", 5), ("ds_water_trough", 3), ("ds_jars_baskets", 3), ("fw_fel_brazier", 4)]),
               "The Oracle's Temple": room(rect(110, 70, 150, 106, 2), "black", edge=[("fw_fel_brazier", 4), ("dw_candle_shrine", 4), ("dw_slag_crystals", 4), ("ud_rune_stone", 5)]), "The Chained Pit": room(rect(55, 58, 105, 94, 5), "vein", edge=[]), "_pit": room(lobes((80, 76, 18, 11)), "hole", **_quiet), "_stand": room(lobes((80, 76, 10, 6)), "vein", **_quiet),
               "_bs": room(rect(77, 80, 83, 90), "vein", **_quiet), "_bn": room(rect(77, 62, 83, 72), "vein", **_quiet),
               "The Royal Tombs": room(rect(8, 32, 40, 58, 2), "flag", edge=[("ashx_burial_niche_wall", 5), ("sm_sarcophagus", 4), ("ud_statue_armless", 5)]), "The Blackened Library": room(rect(120, 32, 152, 58, 2), "flag", edge=[("vz_drowned_shelf", 5), ("ud_rune_stone", 5)]),
               "The Heart's Chamber": room(lobes((80, 23, 28, 16), (58, 22, 11, 9), (102, 22, 11, 9)), "glass", "rock", edge=[("rf_void_crystals", 5), ("dw_slag_crystals", 5), ("dw_hand_roots", 5), ("dw_flesh_mass", 5)]),
               "_c1": room(rect(4, 118, 20, 132, 1), "flag", **_quiet), "_c2": room(rect(140, 118, 156, 132, 1), "flag", **_quiet), "_c3": room(rect(32, 4, 48, 16, 1), "flag", **_quiet), **{f"_crack_{i}": room(poly(*c), "crack", **_quiet) for i, c in enumerate(_CRACKS)}},
        links=[([(78, 136), (78, 128)], 12, "flag"), ([(80, 108), (80, 90)], 12, "flag"), ([(80, 62), (80, 34)], 11, "flag"), ([(56, 122), (30, 122), (30, 102)], 8, "flag"), ([(102, 122), (130, 122), (130, 102)], 8, "flag"), ([(46, 84), (62, 84)], 7, "black"), ([(114, 84), (98, 84)], 7, "black"), ([(24, 74), (24, 54)], 7, "flag"), ([(136, 74), (136, 54)], 7, "flag"),
               ([(36, 42), (54, 28)], 7, "flag"), ([(124, 42), (106, 28)], 7, "flag"), ([(32, 124), (16, 125)], 6, "flag"), ([(128, 124), (144, 125)], 6, "flag"), ([(54, 18), (44, 10)], 6, "flag"), ([(80, 8), (80, 0)], 7, "glass")],
        solid_floors=("hole", "crack"), glows=[("crack", (120, 240, 90), 3.6, .50), ("hole", (110, 220, 90), 2.4, .16)],
        floors={"flag": (DW + "grave_flags", .92), "black": (DW + "black_rock", .96), "vein": (DW + "black_veins", 1.0), "glass": (DW + "black_glass", .92), "hole": (DS + "fel_basin", .50), "crack": ("ashenvale_corruption/fel_pool_water", 1.0)},
        walls={"wall": (CS + "wall_ruined_marble", .46), "rock": (DW + "black_rock", .60)}, cfg=dict(ao=0.42, lip_col=(0.5, 0.56, 0.5), deep_dark=0.34, foam_col=(130, 220, 110)),
        bosses=[(30, 80, "King Tharaz"), (130, 78, "The Blackened Oracle"), (80, 77, "The Chained Abomination"), (80, 25, "The Heart Below")], final="The Heart Below", chests=[(11, 125), (149, 125), (39, 9)],
        bits=[("ud_masonry_rubble", 2), ("den_rock_rubble", 1)],
        dressing=_CHAINS + [*[("sm_stone_column", x, y, 8, "core") for x in (20, 40) for y in (79, 92, 101)], *[("sm_stone_column", x, y, 8, "core") for x in (120, 140) for y in (79, 92, 101)], ("dm_ogre_throne", 30, 75, 9, "core"), ("ds_magram_banner", 22, 73, 7, "core"), ("ds_magram_banner", 38, 73, 7, "core"), ("ds_horn_ring", 30, 96, 5, "core"),
                            ("ashx_demon_skull_altar", 130, 74, 7, "core"), ("dw_candle_shrine", 122, 73, 5, "core"), ("dw_candle_shrine", 138, 73, 5, "core"), *[("ud_statue_armless", x, y, 7, "core") for x in (72, 88) for y in (102, 54, 44)], *[("fw_fel_brazier", x, y, 5, "core") for x, y in ((62, 64), (98, 64), (62, 88), (98, 88))],
                            *[("kh_chain_anchor", x, y, 4, "core") for x, y in ((70, 60), (90, 60), (60, 72), (100, 72))], ("cs_empty_basin", 80, 119, 7, "core"), ("dw_stable_ruin", 9, 122, 6, "core"), ("dw_stable_ruin", 151, 122, 6, "core"), ("dw_stable_ruin", 36, 119, 5, "core"), ("ud_masonry_rubble", 26, 126, 3, "core"), ("ud_masonry_rubble", 134, 126, 3, "core"), ("dw_stable_ruin", 124, 119, 5, "core"), ("ds_jars_baskets", 17, 129, 3, "core"), ("ds_water_trough", 144, 130, 3, "core"), ("ds_jars_baskets", 45, 125, 2, "core"), ("ds_water_trough", 114, 125, 3, "core"), *[("ud_broken_column", x, y, 7, "core") for x, y in ((62, 112), (98, 111), (62, 126), (70, 112), (90, 110), (70, 126), (88, 128))], *[("ud_broken_column", x, y, 6, "core") for x, y in ((16, 38), (32, 38), (16, 52), (32, 52))],
                            ("sarcophagus", 24, 48, 5, "core"), ("vz_drowned_shelf", 130, 44, 5, "core"), ("vz_drowned_shelf", 142, 44, 5, "core"), ("vz_drowned_shelf", 130, 50, 5, "core"), ("vz_drowned_shelf", 142, 50, 5, "core"), ("rf_void_crystals", 66, 30, 7, "core"), ("rf_void_crystals", 95, 30, 7, "core"),
                            ("dw_tumour_growth", 60, 18, 8, "core"), ("dw_tumour_growth", 101, 18, 8, "core"), ("dw_hand_roots", 72, 34, 5, "core")],
        packs=_pack(60, ((78, 138), "llsa"), ((64, 119), "latl"), ((92, 122), "aasat"), ((30, 112), "tlsl"), ((130, 112), "asaa"), ((80, 99), "ssal"), ((30, 90), "ttls"), ((130, 94), "aasat"), ((62, 77), "lsat"), ((80, 50), "lsalt"), ((22, 44), "tlst"), ((136, 40), "asaa"), ((56, 26), "lsat"))),
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], door=DOOR[_n], start=START[_n], more_doors=[DOWN[_n]], desc=DESC[_n], effects=EFFECTS[_n])
KIT = CaveKit("hollow_below", PLANS)
#: what tools/build_hollow_below_content.py asks
FLOOR = PLANS
BOSSES = {}
SKIPPED = KIT.E.SKIPPED


def build_floor(name):
    zone, b = KIT.build(name)
    BOSSES.update({n: (name, x, y) for (x, y, n) in zone.boss_positions})
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate_floor(name):
    return KIT.generate(name)


def trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
