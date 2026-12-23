"""
Hand-built MARAUDON, levels 44-52: Desolace South's dungeon, under the ravine where the Maraudine guard the crystal door
(claude/desolace_brief.md; Kyle, 20 Dec 2026: "Maraudon as three wings at 44-52 (Orange, Purple, then Inner Maraudon down
to Princess Theradras), counted separately like Scarlet Monastery"). The way Scarlet Monastery is built: a small mouth with
no monsters and three doors, and each wing behind its own door is a dungeon of its own.

The canon is WoW's. Zaetar, son of Cenarius, loved Theradras, the earth princess, and the centaur were their children.
The centaur killed Zaetar, and Theradras keeps his body under Desolace, in the caves her children call Maraudon. The
Maraudine are the clan that never left her, and the satyrs came down later and poisoned the water. Integration twist
(the brief): the graft's salt and borax are in Maraudon's stone, white seams through the violet and orange crystal.

Kyle, 20 Dec 2026 on caves: "No spirals or half spirals", "Try some more creative builds", and his page of cave maps.
Rebuilt 22 Dec 2026 on tools/cave_kit.py. Each wing was the same round caves on the same thin tunnels; now each has a shape of its own.
What you remember: a wedding laid out in the Satyr Pens, where every guest is a thorn bush. Foulspore is a lake of poison, and you cross it on
mushroom caps. And there's one patch of flowers in the whole of Maraudon, and it's where she keeps him.

Every room here is a cavern: lobed chambers with islands and fingers of rock to go round, narrow necks between them,
side chambers, and the routes loop, so a party can take the first bosses of each wing in more than one order.

MARAUDON (96x72, no monsters) .... the mouth, under the crystal door. The Wicked Grotto's door west, Foulspore Cavern's
                                     east, and the long stair down to Earth Song Falls north.

MARAUDON: THE WICKED GROTTO (210x174 as built, 44-47), the orange wing, where the satyrs twisted the Maraudine's halls
    The Orange Pool ......... the way in
    The Khans' Rest ......... west, the old khans' barrow       1 The Shrouded Khan
    The Old Kraal ........... north-west, above the rest         2 Kolk, the First Khan's Ghost (optional)
    The Harvest Hollow ...... east                               3 Meshlok the Harvester (optional)
    The Satyr Pens .......... north-east, above the hollow       4 Thessala the Thorn-Wed
    Vyletongue's Court ...... the middle, satyr camp            5 Lord Vyletongue
    The Twisted Grove ....... north                              6 Celebras the Cursed
    Maraudos's Barrow ....... north-east, off the grove          Maraudos, Last of the Four Khans (heroic only)

MARAUDON: FOULSPORE CAVERN (210x174 as built, 46-49), the purple wing, where the poison runs
    The Spore Mouth ......... the way in
    The Noxious Pools ....... east                               1 Noxxion
    The Thorn Gallery ....... west                               2 Razorlash
    The Sunken Pool ......... east, above the pools              3 The Sludge Tyrant (optional)
    The Rotting Gallery ..... the middle, every way meets here
    Veshka's Garden ......... north-west                         4 Veshka, the Blighted Daughter
    The Rot Shrine .......... north, between garden and heart   5 Ashkesh the Rot-Shaman
    The Foulspore Heart ..... north-east                         6 The Foulspore Heart
    The Mire ................ far north-west, off the garden     Old Sporethroat (heroic only)

MARAUDON: EARTH SONG FALLS (238x210 as built, 49-52), inner Maraudon, the great cavern
    The Falls Approach ...... the way in
    Gizlock's Camp .......... west                               1 Tinkerer Gizlock
    The Crystal Shelf ....... north-west, above the camp         2 Glimmerback (optional)
    The Stone Deep .......... east                               3 Landslide
    The Weeping Ledge ....... east, above the deep               4 Meliora, Daughter of the Falls (optional)
    Earth Song Falls ........ the great cavern round the lake    5 Rotgrip, on the lake's shore
    The Seat of Theradras ... north                              6 Princess Theradras
    Zaetar's Grave .......... north-east, off the falls          The Echo of Zaetar (heroic only)

HARD CONTRACTS (world/portal_manager.py)
  the mouth's DOOR (48,71) <-> Desolace South (36,34)
  the mouth's west (1,36) <-> the Wicked Grotto (105,173); east (95,36) <-> Foulspore Cavern (105,173);
  north (48,1) <-> Earth Song Falls (119,209)
"""
import glob
import math
import os

from tools import handbuilt_lapidary as _LP
from tools.cave_kit import CaveKit, lobes, poly, rect, room

MOUTH = "Maraudon"
ORANGE = "Maraudon: The Wicked Grotto"
PURPLE = "Maraudon: Foulspore Cavern"
INNER = "Maraudon: Earth Song Falls"
WINGS = (ORANGE, PURPLE, INNER)
FLOORS = (MOUTH,) + WINGS
REGION = "Desolace South"
SLUG = {MOUTH: "maraudon_mouth", ORANGE: "maraudon_wicked_grotto", PURPLE: "maraudon_foulspore",
        INNER: "maraudon_earth_song_falls"}
BAKED = {f: f"assets/tiles/desolace/baked_{SLUG[f]}" for f in FLOORS}
LEVELS = {MOUTH: (44, 52), ORANGE: (44, 47), PURPLE: (46, 49), INNER: (49, 52)}
MOUTH_DOOR = (48, 71)
MOUTH_DOORS = {ORANGE: (1, 36), PURPLE: (95, 36), INNER: (48, 1)}
DOOR = {ORANGE: (105, 173), PURPLE: (105, 173), INNER: (119, 209)}
DESC = {
    MOUTH: "The mouth of Maraudon, under the crystal door: a cavern of violet and orange crystal with white salt seams "
           "through the stone. One way goes down into the Wicked Grotto, one into Foulspore Cavern, and a long stair "
           "goes down to Earth Song Falls.",
    ORANGE: "The orange wing, where the satyrs came down and twisted the Maraudine's halls. Orange crystal, cursed "
            "growth and the barrow where the old khans were laid.",
    PURPLE: "The purple wing, where Maraudon's water was poisoned. Violet crystal, spore and slime, and pools you "
            "shouldn't drink from.",
    INNER: "Inner Maraudon: a cavern so big it has weather, round a lake fed by falls, and at the far end the seat "
           "where Theradras keeps Zaetar's body.",
}

EFFECTS = {
    MOUTH: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
                light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
                particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.35, "fall": -2, "wind": 0,
                           "sway": 5, "spin": 0}),
    ORANGE: dict(shade={"layer": "shade_cave_vignette", "strength": 0.32},
                 light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.3},
                 particles={"sprites": ["p_ember"], "count": 4, "size": 0.3, "fall": -2, "wind": 0, "sway": 5,
                            "spin": 0}),
    PURPLE: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34},
                 light={"layer": "light_crystal_cave", "strength": 0.2, "breathe": 0.3},
                 particles={"sprites": ["p_spore_fel"], "count": 5, "size": 0.35, "fall": -1, "wind": 1,
                            "sway": 6, "spin": 0}),
    INNER: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
                light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.25},
                particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -3, "wind": 0,
                           "sway": 6, "spin": 0}),
}


DS, CG, GV = "desolace/ground/ds_", "caelora/ground/cs_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_AMBER = [("sk_crystal_gold", 6), ("ds_badland_boulder", 5), ("mu_rift_crystal", 5), ("ds_badland_hoodoo", 6)]
_THORN = [("ek_thorn_bush", 4), ("cs_root_arch", 6), ("fe_vine_tangle", 4), ("ashx_nightmare_thorns", 5), ("cs_root_cocoon", 5)]
_CENTAUR = [("ds_burial_marker", 5), ("ds_gelkis_stones", 4), ("ds_kodo_skull_giant", 4), ("ds_magram_banner", 5)]
_SPORE = [("fe_giant_mushrooms", 6), ("ud_shroom_canopy", 7), ("pl_plague_mushrooms", 4), ("ud_shroom_tall_violet", 7), ("fr_spore_vent", 4)]
_STONE = [("mu_rift_crystal", 5), ("sk_crystal_boulder", 5), ("sk_crag", 6), ("ds_salt_pinnacles", 5)]
_WATER = [("mg_lily_cluster", 3), ("tw_reed_marsh", 4), ("sk_crystal_boulder", 5), ("cs_glow_mushrooms", 4), ("st_ferns_big", 4)]
#: the caps you cross on, between the islands
_CROSS = [((105, 146), (105, 98)), ((124, 150), (148, 138)), ((86, 150), (60, 130)), ((94, 84), (70, 66)), ((116, 82), (140, 54)), ((42, 108), (50, 72)), ((170, 120), (168, 60)), ((174, 124), (190, 100)), ((46, 46), (28, 28)), ((66, 48), (94, 32)), ((114, 28), (136, 38))]


def _stepping():
    """Round caps along each crossing, big and small by turns and a little off the line, so they overlap like shelf fungus."""
    out = []
    for i, ((x0, y0), (x1, y1)) in enumerate(_CROSS):
        far = math.hypot(x1 - x0, y1 - y0)
        n = max(2, round(far / 9))
        for k in range(n + 1):
            r, off = (9, 7, 8, 6.5)[(k + i) % 4], (0 if k in (0, n) else (2.5, -2.5, 1.5)[(k + i) % 3])
            out.append((round(x0 + (x1 - x0) * k / n - (y1 - y0) / far * off), round(y0 + (y1 - y0) * k / n + (x1 - x0) / far * off), r, r * .82))
    return out


_CAPS = _stepping() + [(105, 121, 12, 10), (134, 142, 9, 7), (76, 138, 9, 7), (80, 74, 9, 8), (130, 70, 9, 8), (46, 90, 9, 8), (170, 82, 10, 8), (180, 110, 8, 7), (38, 38, 8, 7), (80, 40, 8, 7), (124, 34, 8, 7)]

PLANS = {
    MOUTH: dict(
        seed=901, size=(96, 72), door=MOUTH_DOOR, start=(48, 66), more_doors=list(MOUTH_DOORS.values()),
        rooms={"The Crystal Door": room(lobes((48, 42, 25, 16), (30, 34, 12, 9), (66, 34, 12, 9), (48, 58, 13, 9)), "salt", edge=[("ds_salt_pinnacles", 5), ("sk_crag", 6), ("ds_spirit_cairn", 4)]), "_west": room(poly((2, 32), (22, 30), (34, 34), (34, 40), (22, 42), (2, 40)), "amber", **_quiet), "_east": room(poly((94, 32), (74, 30), (62, 34), (62, 40), (74, 42), (94, 40)), "violet", **_quiet),
               "_north": room(poly((44, 2), (52, 2), (54, 20), (52, 30), (44, 30), (42, 20)), "moss", **_quiet), "_pool": room(lobes((48, 39, 7, 4)), "water", **_quiet)},
        links=[([(8, 36), (1, 36)], 7, "amber"), ([(88, 36), (95, 36)], 7, "violet"), ([(48, 6), (48, 1)], 7, "moss")], solid_floors=("water",), glows=[("amber", (255, 170, 70), 2.4, .30), ("violet", (180, 110, 255), 2.4, .30), ("moss", (130, 230, 170), 2.4, .22), ("water", (170, 220, 255), 2.2, .30)],
        floors={"salt": (DS + "borax_crust", .66), "amber": (DS + "badland_gold", .72), "violet": (CG + "violet_rubble", .74), "moss": (GV + "cen_limestone_moss", .78), "water": (DS + "spring_water", 1.0)}, walls={"wall": (DS + "ridge_stone", .56)}, cfg=dict(ao=0.40, lip_col=(0.66, 0.62, 0.68), deep_dark=0.40, foam_col=(200, 200, 215)),
        bosses=[], final=None, chests=[], bits=[("den_rock_rubble", 1)],
        dressing=[*[("sk_crystal_gold", x, y, h, "core") for x, y, h in ((12, 32, 6), (22, 32, 5), (18, 41, 5))], *[("ud_crystal_violet", x, y, h, "core") for x, y, h in ((84, 32, 6), (74, 32, 5), (78, 41, 5))], *[("cs_root_crystal", x, y, 5, "core") for x, y in ((43, 18), (53, 14))], ("ds_kodo_skull_giant", 36, 54, 5, "core"), ("ds_magram_banner", 40, 58, 5, "core"), ("ds_magram_banner", 56, 58, 5, "core"), ("ds_earthmother_shrine", 48, 33, 5, "core"), ("ds_gelkis_stones", 60, 48, 4, "core")]),
    ORANGE: dict(
        seed=1145, size=(210, 174), door=DOOR[ORANGE], start=(105, 167),
        rooms={"The Orange Pool": room(lobes((105, 151, 34, 17), (78, 157, 16, 11), (132, 157, 16, 11)), "mud", edge=_AMBER), "The Khans' Rest": room(poly((14, 116), (34, 110), (62, 114), (72, 124), (72, 142), (58, 152), (28, 152), (12, 140)), "barrow", edge=_CENTAUR), "The Old Kraal": room(lobes((30, 66, 25, 19), (46, 82, 14, 11)), "red", edge=[("ds_magram_stakes", 4), ("ds_unclaimed_tent", 5), ("ds_gelkis_totem", 6), ("ds_magram_trophies", 4)]),
               "The Harvest Hollow": room(lobes((178, 116, 26, 20), (158, 130, 16, 11)), "root", edge=_THORN), "The Satyr Pens": room(poly((152, 54), (200, 54), (206, 62), (206, 80), (198, 88), (156, 88), (148, 80), (148, 62)), "clay", edge=[("fw_fel_brazier", 4), ("fw_fel_mushrooms", 4), ("ek_thorn_bush", 4)]), "Vyletongue's Court": room(poly((82, 70), (100, 62), (126, 64), (142, 76), (144, 96), (130, 110), (100, 112), (78, 102), (74, 84)), "clay", edge=[("fw_fel_brazier", 5), ("sk_crystal_gold", 6), ("satyr_throne", 5), ("rf_prison_cage", 4)]),
               "The Twisted Grove": room(lobes((100, 32, 42, 21), (56, 28, 19, 15)), "root", edge=_THORN + [("cs_root_wall", 8), ("cs_colossal_trunk", 9)]), "Maraudos's Barrow": room(lobes((180, 27, 20, 15)), "barrow", edge=_CENTAUR), "_c1": room(lobes((9, 92, 7, 6)), "red", **_quiet), "_c2": room(lobes((198, 150, 8, 6)), "root", **_quiet), "_c3": room(lobes((146, 10, 8, 6)), "root", **_quiet)},
        links=[([(78, 148), (62, 138)], 11, "mud"), ([(105, 140), (107, 106)], 15, "red"), ([(66, 124), (86, 98)], 10, "red"), ([(34, 116), (32, 80)], 11, "red"), ([(40, 56), (56, 38)], 11, "red"), ([(108, 68), (102, 46)], 13, "root"), ([(138, 94), (160, 110)], 11, "red"), ([(136, 150), (158, 132)], 11, "mud"), ([(180, 102), (178, 84)], 11, "root"), ([(180, 58), (180, 36)], 9, "clay"), ([(138, 30), (164, 27)], 9, "root"), ([(24, 74), (10, 90)], 6, "red"), ([(190, 128), (197, 148)], 6, "root"), ([(132, 18), (145, 11)], 6, "root")],
        pools=[(76, 158, 10, 5, 0), (134, 158, 10, 5, 0), (88, 20, 11, 5, 0)], water=(CG + "sap_glaze", 1.0, CG + "sap_glaze", .7), glows=[("pool", (255, 190, 110), 2.0, .24), ("clay", (255, 150, 70), 1.4, .07)],
        floors={"red": (DS + "badland_red", .78), "mud": (DS + "spring_mud", .74), "clay": ("azshara/ground/az_honey_clay", .78), "barrow": (DS + "bone_dust", .74), "root": ("deadwind/ground/dw_root_soil", 1.05)}, walls={"wall": (DS + "badland_cliff", .56)}, cfg=dict(ao=0.40, lip_col=(0.78, 0.56, 0.34), deep_dark=0.40, foam_col=(220, 190, 140)),
        bosses=[(40, 134, "The Shrouded Khan"), (30, 66, "Kolk, the First Khan's Ghost"), (178, 114, "Meshlok the Harvester"), (178, 66, "Thessala the Thorn-Wed"), (112, 80, "Lord Vyletongue"), (104, 26, "Celebras the Cursed")], final="Celebras the Cursed", heroic_bosses=[(182, 28, "Maraudos, Last of the Four Khans")], chests=[(8, 92), (199, 151), (146, 9)],
        dressing=[*_rows("ds_spirit_cairn", 4, (26, 54), (122, 132, 142)), ("ds_kodo_ribcage", 40, 122, 9, "core"), ("ps_barrow_mound", 22, 132, 7, "core"), ("ds_horn_ring", 30, 74, 7, "core"), *_ring("ds_magram_stakes", 4, 30, 66, 16, 12, (200, 230, 260, 290, 320, 350)), ("satyr_throne", 112, 71, 8, "core"), ("bbc_fel_bonfire", 108, 94, 6, "core"), *_ring("rf_prison_cage", 5, 108, 88, 26, 16, (150, 180, 20, 0)),
                  # the wedding: an arch, a table, and rows of thorn bushes sat in the guests' places
                  ("cs_root_arch", 178, 60, 8, "core"), ("dm_banquet_r", 196, 72, 5, "core"), ("sm_candelabra", 172, 61, 4, "core"), ("sm_candelabra", 184, 61, 4, "core"), *_rows("ek_thorn_bush", 4, (162, 168, 188), (72, 77, 82)), *_rows("sm_pew", 3, (159, 193), (74, 80)),
                  ("cs_root_heart", 104, 16, 10, "core"), ("twisted_root_arch", 102, 44, 10, False), ("fr_root_throne", 88, 32, 6, "core"), ("cs_colossal_trunk", 56, 24, 11, "core"), ("cs_colossal_trunk", 128, 26, 10, "core"), ("cs_wheat_stook", 166, 122, 4, "core"), ("cs_wheat_stook", 172, 126, 4, "core"), ("cs_hay_cart", 160, 130, 5, "core"), ("ek_scarecrow", 184, 124, 6, "core"), ("ps_barrow_mound", 180, 20, 8, "core"), ("sk_crystal_gold", 105, 148, 8, "core")],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)]),
    PURPLE: dict(
        seed=1146, size=(210, 174), door=DOOR[PURPLE], start=(105, 167),
        rooms={"_under_poison": room(lobes((106, 90, 62, 66), (52, 98, 44, 46), (160, 100, 44, 50), (60, 48, 48, 32), (150, 46, 50, 34), (106, 142, 40, 22)), "ooze", **_quiet), "The Spore Mouth": room(lobes((105, 156, 30, 16)), "moss", edge=_SPORE), "The Noxious Pools": room(lobes((166, 134, 28, 20), (186, 146, 14, 11)), "slime", edge=[("ud_spore_vent", 4), ("pl_plague_mushrooms", 4), ("fr_spore_vent", 4), ("dw_seep_pool", 3)]), "The Thorn Gallery": room(lobes((42, 122, 27, 21), (26, 108, 13, 11)), "root", edge=_THORN + [("mu_bone_thorn_bush", 4)]),
               "The Rotting Gallery": room(lobes((105, 92, 22, 16)), "cap", edge=_SPORE), "Veshka's Garden": room(lobes((54, 58, 28, 21), (34, 66, 13, 11)), "moss", edge=[("cs_crystal_tree_violet", 7), ("cs_glow_mushrooms", 4), ("ash_glow_mushroom_ring", 3), ("cs_mote_bush", 3)]), "The Foulspore Heart": room(lobes((156, 42, 34, 23), (178, 54, 16, 13)), "slime", edge=_SPORE + [("rf_void_crystals", 5)]),
               "The Sunken Pool": room(lobes((192, 92, 14, 15)), "slime", edge=[("bog_reeds_cluster", 4), ("ud_spore_vent", 4), ("pl_plague_mushrooms", 4)]), "The Rot Shrine": room(lobes((104, 27, 20, 14)), "cap", edge=[("ashx_nightmare_thorns", 5), ("pl_plague_mushrooms", 4), ("wd_violet_mushrooms", 3)]), "The Mire": room(lobes((22, 22, 18, 15)), "slime", edge=[("bog_reeds_cluster", 4), ("dw_seep_pool", 3), ("ud_shroom_tall_violet", 6)]),
               **{f"_cap{i}": room(lobes(c), "cap", **_quiet) for i, c in enumerate(_CAPS)}, "_c1": room(lobes((200, 163, 8, 6)), "slime", **_quiet), "_c2": room(lobes((9, 138, 7, 6)), "root", **_quiet), "_c3": room(lobes((196, 18, 8, 7)), "slime", **_quiet)},
        links=[([(105, 146), (105, 98)], 5, "cap"), ([(124, 150), (148, 138)], 5, "cap"), ([(86, 150), (60, 130)], 5, "cap"), ([(94, 84), (70, 66)], 5, "cap"), ([(116, 82), (140, 54)], 5, "cap"), ([(42, 108), (50, 72)], 5, "cap"), ([(170, 120), (168, 60)], 5, "cap"), ([(174, 124), (190, 100)], 5, "cap"), ([(46, 46), (28, 28)], 5, "cap"), ([(66, 48), (94, 32)], 5, "cap"), ([(114, 28), (136, 38)], 5, "cap"), ([(188, 150), (199, 162)], 6, "slime"), ([(24, 128), (10, 137)], 6, "root"), ([(180, 34), (195, 20)], 6, "slime")],
        solid_floors=("ooze",), glows=[("ooze", (150, 90, 220), 3.0, .34), ("cap", (200, 150, 255), 1.6, .10), ("slime", (150, 210, 70), 1.6, .10)],
        floors={"ooze": (DS + "foulspore_poison", .86), "moss": (CG + "lilac_moss", .74), "slime": ("deadwind/ground/dw_ooze_mud", .82), "root": ("deadwind/ground/dw_root_soil", 1.0), "cap": (DS + "foulspore_cap", .82)}, walls={"wall": (CG + "wall_crystal_vault", .50)}, cfg=dict(ao=0.42, lip_col=(0.70, 0.52, 0.84), deep_dark=0.40, foam_col=(200, 160, 230)),
        bosses=[(162, 130, "Noxxion"), (42, 122, "Razorlash"), (192, 92, "The Sludge Tyrant"), (60, 56, "Veshka, the Blighted Daughter"), (104, 27, "Ashkesh the Rot-Shaman"), (152, 42, "The Foulspore Heart")], final="The Foulspore Heart", heroic_bosses=[(22, 22, "Old Sporethroat")], chests=[(201, 164), (8, 138), (197, 17)],
        dressing=[*_ring("ud_shroom_canopy", 9, 156, 44, 24, 15, (200, 240, 300, 340)), ("fe_giant_mushrooms", 154, 32, 11, "core"), ("cs_tree_shrine", 56, 46, 8, "core"), *_ring("cs_crystal_tree_violet", 7, 54, 60, 18, 12, (0, 40, 140)), ("ashx_demon_skull_altar", 104, 21, 6, "core"), ("dw_ooze_cauldron", 92, 27, 5, "core"), ("dw_ooze_cauldron", 116, 26, 5, "core"), ("dw_seep_pool", 160, 142, 5, "core"), ("dw_seep_pool", 176, 126, 5, "core"), ("ud_glow_pool", 188, 144, 5, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("ud_shroom_tall_violet", 74, 108, 9), ("ud_shroom_canopy", 134, 112, 10), ("ud_shroom_canopy", 78, 24, 8), ("ud_shroom_tall_violet", 144, 88, 8), ("ud_shroom_squat_ochre", 22, 88, 7), ("ud_shroom_canopy", 196, 66, 8), ("mg_lily_cluster", 88, 120, 3), ("mg_lily_cluster", 146, 104, 3), ("mg_lily_cluster", 72, 90, 3), ("ud_shroom_tall_violet", 20, 50, 8), ("cs_glow_lilies", 128, 100, 4), ("cs_glow_lilies", 150, 74, 4))]],
        bits=[("wd_violet_mushrooms", 1), ("den_rock_rubble", 1)]),
    INNER: dict(
        seed=1147, size=(238, 210), door=DOOR[INNER], start=(119, 203),
        rooms={"The Falls Approach": room(lobes((119, 186, 30, 18), (96, 178, 14, 11), (142, 178, 14, 11)), "lime", edge=_STONE), "Gizlock's Camp": room(poly((18, 150), (38, 142), (66, 146), (78, 158), (76, 176), (58, 186), (30, 184), (16, 170)), "pebble", edge=[("gob_scrap_heap", 4), ("gob_oil_drums", 3), ("gob_ore_cart", 4), ("gob_tarp_leanto", 5)]), "The Stone Deep": room(lobes((194, 158, 30, 23), (176, 174, 15, 12)), "lime", edge=_STONE + [("ds_badland_boulder", 5)]),
               "Earth Song Falls": room(lobes((119, 104, 66, 40), (76, 84, 24, 20), (164, 82, 24, 20), (84, 130, 26, 17), (156, 130, 26, 17)), "moss", edge=_WATER), "_shore": room(lobes((114, 104, 40, 27), (142, 112, 32, 21), (98, 116, 24, 17)), "wet", **_quiet), "_lake": room(lobes((114, 104, 33, 21), (142, 112, 25, 15), (98, 116, 17, 11)), "lake", **_quiet), "_deep": room(lobes((114, 104, 23, 13), (140, 111, 17, 9)), "deep", **_quiet), "_isle": room(lobes((122, 106, 9, 6)), "moss", **_quiet),
               "The Seat of Theradras": room(poly((86, 16), (100, 6), (138, 6), (152, 16), (154, 36), (140, 48), (98, 48), (84, 36)), "flags", edge=[("mu_rift_crystal", 6), ("ds_gelkis_stones", 5), ("sk_crag", 6)]), "The Crystal Shelf": room(lobes((36, 86, 24, 20), (28, 100, 14, 11)), "gem", edge=[("sk_crystal_gold", 6), ("mu_rift_crystal", 6), ("ud_crystal_violet", 6), ("ds_salt_pinnacles", 5)]), "The Weeping Ledge": room(lobes((212, 116, 19, 18)), "wet", edge=_WATER + [("sk_mist_fountain", 5)]),
               "Zaetar's Grave": room(lobes((206, 54, 22, 17)), "bloom", edge=[("sk_heather_clump", 3), ("cs_mote_bush", 3), ("sk_sun_lilies", 3), ("sk_bellflowers", 3), ("ds_phacelia", 3)]), "_c1": room(lobes((12, 194, 8, 6)), "pebble", **_quiet), "_c2": room(lobes((226, 186, 8, 7)), "lime", **_quiet), "_c3": room(lobes((62, 18, 9, 7)), "flags", **_quiet)},
        links=[([(94, 182), (72, 172)], 12, "lime"), ([(144, 182), (170, 172)], 12, "lime"), ([(119, 172), (119, 138)], 16, "lime"), ([(60, 150), (78, 132)], 11, "pebble"), ([(178, 146), (160, 132)], 11, "lime"), ([(119, 68), (119, 42)], 15, "flags"), ([(170, 74), (190, 60)], 10, "moss"), ([(60, 86), (54, 87)], 14, "moss"), ([(38, 148), (34, 104)], 10, "pebble"), ([(180, 106), (200, 114)], 12, "wet"), ([(210, 130), (200, 142)], 11, "lime"), ([(26, 180), (13, 193)], 6, "pebble"), ([(212, 172), (225, 185)], 6, "lime"), ([(90, 22), (64, 18)], 6, "flags")],
        solid_floors=("lake", "deep"), glows=[("lake", (120, 220, 230), 3.4, .30), ("bloom", (255, 225, 160), 2.6, .24), ("gem", (255, 180, 110), 1.6, .10)],
        floors={"lime": (GV + "cen_limestone_moss", .78), "wet": (GV + "cen_limestone_wet", .84), "moss": ("feralas/ground/fe_moss_stones", .80), "pebble": (DS + "grey_pebbles", .74), "flags": ("mulgore/ground/mu_sacred_flags", .82), "gem": (DS + "borax_crust", .62), "bloom": ("sky/ground/sk_skyflower_meadow", .84), "lake": ("ashenvale/materials/av_lake_shallow", 1.05), "deep": ("ashenvale/materials/av_lake_deep", 1.0)}, walls={"wall": (DS + "grey_cliff", .56)}, cfg=dict(ao=0.36, lip_col=(0.60, 0.70, 0.64), deep_dark=0.42, foam_col=(190, 220, 210)),
        bosses=[(46, 164, "Tinkerer Gizlock"), (36, 86, "Glimmerback"), (194, 156, "Landslide"), (212, 116, "Meliora, Daughter of the Falls"), (70, 104, "Rotgrip"), (119, 24, "Princess Theradras")], final="Princess Theradras", heroic_bosses=[(206, 58, "The Echo of Zaetar")], chests=[(11, 195), (227, 187), (61, 17)],
        dressing=[("tw_stepped_falls", 122, 84, 16, "wall"), ("tw_stepped_falls", 96, 90, 10, "wall"), ("tw_stepped_falls", 148, 90, 10, "wall"), ("st_sequoia_mature", 122, 107, 12, "wall"), *_ring("mg_lily_cluster", 4, 122, 106, 33, 18, (30, 70, 150, 190, 350), "wall"), ("gob_steam_drill", 36, 154, 7, "core"), ("gob_dynamite_crate", 58, 154, 4, "core"), ("gob_wrecked_harvester", 62, 176, 6, "core"), ("sk_buried_machine", 28, 168, 7, "core"), ("na_gear_crate", 52, 178, 3, "core"), ("vot_fire_pit", 48, 172, 3, "core"),
                  *_ring("sk_crag", 9, 194, 156, 22, 15, (200, 240, 300, 340)), ("fr_root_throne", 119, 14, 10, "core"), *_rows("ds_gelkis_totem", 9, (102, 136), (20, 34)), ("ds_earthmother_shrine", 108, 12, 5, "core"), ("ds_earthmother_shrine", 130, 12, 5, "core"), ("ps_barrow_mound", 206, 48, 8, "core"), ("sk_blossom_tree", 194, 48, 8, "core"), ("sk_blossom_tree", 220, 50, 8, "core"), *_ring("sk_sun_lilies", 3, 206, 54, 12, 9, (20, 60, 100, 140, 180, 0)), ("sk_mist_fountain", 214, 104, 7, "core"), ("sk_crystal_gold", 34, 74, 9, "core"), ("ud_crystal_violet", 46, 78, 8, "core")],
        bits=[("den_rock_rubble", 1), ("sk_wind_tuft", 1)]),
}
PACKS = {
    ORANGE: [
            (44, [(102, 151, "Deep Maraudine Raider"), (105, 153, "Deep Maraudine Raider"), (110, 150, "Deep Maraudine Stonecaller"), (103, 146, "Orange Crystal Shardling")]),
            (44, [(63, 123, "Deep Maraudine Raider"), (60, 127, "Deep Maraudine Stonecaller"), (64, 119, "Deep Maraudine Raider"), (59, 118, "Orange Crystal Shardling"), (65, 123, "Deep Maraudine Stonecaller")]),
            (45, [(148, 141, "Cursed Thornlasher"), (146, 143, "Cursed Thornlasher"), (151, 139, "Orange Crystal Shardling"), (143, 144, "Cursed Thornlasher")]),
            (45, [(161, 120, "Cursed Thornlasher"), (164, 128, "Cursed Thornlasher"), (167, 119, "Orange Crystal Shardling"), (159, 126, "Cursed Thornlasher"), (169, 127, "Orange Crystal Shardling")]),
            (45, [(103, 123, "Grotto Satyr"), (108, 122, "Grotto Trickster"), (112, 124, "Grotto Satyr"), (106, 127, "Grotto Satyr")]),
            (46, [(91, 101, "Grotto Satyr"), (89, 96, "Grotto Trickster"), (92, 92, "Grotto Satyr"), (88, 102, "Grotto Trickster"), (90, 99, "Grotto Satyr")]),
            (46, [(133, 87, "Grotto Satyr"), (135, 85, "Grotto Trickster"), (132, 91, "Grotto Satyr"), (136, 89, "Grotto Trickster")]),
            (46, [(77, 111, "Deep Maraudine Raider"), (75, 112, "Deep Maraudine Stonecaller"), (80, 111, "Grotto Trickster"), (73, 114, "Deep Maraudine Raider")]),
            (47, [(68, 33, "Cursed Thornlasher"), (65, 30, "Grotto Trickster"), (69, 26, "Cursed Thornlasher"), (66, 34, "Grotto Satyr"), (62, 27, "Cursed Thornlasher")]),
            (47, [(123, 37, "Grotto Satyr"), (126, 35, "Grotto Trickster"), (125, 39, "Cursed Thornlasher"), (122, 41, "Grotto Satyr")]),
            (45, [(40, 85, "Deep Maraudine Raider"), (47, 85, "Deep Maraudine Stonecaller"), (41, 78, "Deep Maraudine Raider"), (47, 80, "Orange Crystal Shardling")]),
            (46, [(156, 82, "Grotto Satyr"), (163, 82, "Grotto Trickster"), (157, 76, "Grotto Satyr"), (164, 76, "Grotto Trickster"), (160, 84, "Grotto Satyr")]),
    ],
    PURPLE: [
            (46, [(102, 134, "Spore Shambler"), (107, 135, "Spore Shambler"), (110, 130, "Rot Beetle"), (101, 129, "Rot Beetle")]),
            (46, [(140, 138, "Foulspore Ooze"), (142, 135, "Noxious Slime"), (145, 140, "Foulspore Ooze"), (150, 132, "Noxious Slime"), (153, 135, "Foulspore Ooze")]),
            (47, [(184, 145, "Noxious Slime"), (180, 147, "Foulspore Ooze"), (186, 141, "Bloated Mire Toad"), (178, 143, "Bloated Mire Toad")]),
            (47, [(64, 132, "Foulspore Creeper"), (61, 128, "Foulspore Creeper"), (59, 134, "Rot Beetle"), (64, 127, "Foulspore Creeper")]),
            (47, [(27, 113, "Foulspore Creeper"), (25, 109, "Rot Beetle"), (29, 116, "Foulspore Creeper"), (26, 106, "Rot Beetle"), (33, 106, "Foulspore Creeper")]),
            (48, [(103, 96, "Spore Shambler"), (109, 98, "Rot Beetle"), (106, 90, "Spore Shambler"), (102, 92, "Foulspore Ooze")]),
            (48, [(36, 68, "Foulspore Creeper"), (38, 72, "Spore Shambler"), (45, 70, "Foulspore Creeper"), (47, 66, "Spore Shambler"), (34, 64, "Foulspore Creeper")]),
            (48, [(79, 38, "Bloated Mire Toad"), (84, 39, "Spore Shambler"), (76, 39, "Bloated Mire Toad"), (82, 36, "Foulspore Creeper")]),
            (49, [(132, 57, "Foulspore Ooze"), (136, 61, "Noxious Slime"), (130, 53, "Foulspore Ooze"), (134, 48, "Noxious Slime"), (139, 61, "Foulspore Ooze")]),
            (49, [(173, 55, "Spore Shambler"), (177, 52, "Noxious Slime"), (176, 59, "Rot Beetle"), (170, 50, "Spore Shambler")]),
            (47, [(164, 99, "Foulspore Ooze"), (172, 98, "Noxious Slime"), (166, 92, "Noxious Slime"), (173, 95, "Foulspore Ooze")]),
            (48, [(92, 33, "Spore Shambler"), (100, 33, "Foulspore Creeper"), (93, 28, "Rot Beetle"), (99, 36, "Spore Shambler"), (96, 35, "Foulspore Creeper")]),
    ],
    INNER: [
            (49, [(114, 185, "Theradrim Shardling"), (118, 180, "Theradrim Shardling"), (123, 185, "Theradrim Guardian"), (120, 187, "Theradrim Shardling")]),
            (49, [(69, 167, "Gizlock's Digger"), (66, 171, "Gizlock's Digger"), (69, 164, "Gizlock's Digger"), (60, 171, "Gizlock's Digger")]),
            (50, [(31, 159, "Gizlock's Digger"), (35, 156, "Gizlock's Digger"), (30, 163, "Theradrim Shardling"), (40, 156, "Gizlock's Digger"), (34, 156, "Theradrim Shardling")]),
            (50, [(171, 169, "Theradrim Guardian"), (174, 172, "Theradrim Shardling"), (182, 166, "Theradrim Shardling"), (176, 173, "Theradrim Guardian")]),
            (50, [(205, 143, "Deepstone Behemoth"), (209, 150, "Theradrim Shardling"), (201, 144, "Theradrim Shardling"), (210, 146, "Theradrim Guardian")]),
            (51, [(75, 134, "Falls Crocolisk"), (72, 130, "Falls Crocolisk"), (79, 136, "Constrictor Vine"), (70, 128, "Constrictor Vine")]),
            (51, [(161, 135, "Falls Crocolisk"), (165, 131, "Constrictor Vine"), (157, 137, "Falls Crocolisk"), (167, 128, "Constrictor Vine"), (160, 130, "Falls Crocolisk")]),
            (51, [(83, 74, "Theradrim Guardian"), (87, 72, "Theradrim Shardling"), (80, 78, "Constrictor Vine"), (82, 71, "Theradrim Shardling"), (89, 74, "Theradrim Guardian")]),
            (52, [(157, 75, "Deepstone Behemoth"), (154, 79, "Theradrim Guardian"), (160, 77, "Theradrim Shardling"), (153, 73, "Theradrim Shardling")]),
            (52, [(112, 53, "Theradrim Guardian"), (125, 53, "Theradrim Guardian"), (115, 57, "Theradrim Shardling"), (123, 57, "Theradrim Shardling"), (119, 59, "Deepstone Behemoth")]),
            (50, [(32, 125, "Theradrim Shardling"), (42, 125, "Theradrim Guardian"), (34, 118, "Theradrim Shardling"), (40, 120, "Deepstone Behemoth")]),
            (51, [(191, 115, "Constrictor Vine"), (197, 113, "Falls Crocolisk"), (191, 107, "Constrictor Vine"), (197, 109, "Theradrim Shardling"), (194, 116, "Falls Crocolisk")]),
    ]}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS.get(_n, []))
KIT = CaveKit("maraudon", PLANS)
for _f in glob.glob("assets/props/town/tw_*.png"):          # the falls are drawn with the town pieces
    _LP._PROP_INDEX.setdefault(os.path.basename(_f)[:-4], _f)
FLOOR = PLANS
BOSSES = {}
SKIPPED = KIT.E.SKIPPED


def build_floor(name):
    zone, b = KIT.build(name)
    if name == MOUTH:
        zone.is_cave = False                       # no monsters: the Scarlet Monastery grounds' way
    BOSSES.update({n: (name, x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in WINGS for p in trash(f) for (_x, _y, m, _l) in p}


def generate_floor(name):
    zone = KIT.generate(name)
    if name == MOUTH:
        zone.is_cave = False
    return zone


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
