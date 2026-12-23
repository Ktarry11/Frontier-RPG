"""
Hand-built: the caves of Durotar, Deathknell and the Echo Isles, on tools/cave_kit.py (23 Dec 2026; Kyle, the day before: "Eventually go through each one please bro").
Same names, rooms, bosses, loot and people. These are the second and third caves anybody ever goes in, so they're short, wide and easy to find the way round.

BURNING BLADE COVEN (100x85), Valley of Trials, 3-6: a star with a pool of fel in the middle. They've been practising: there's a row of chalk circles in the hall, and the last
    one's got a chair in it. That's what they've managed to summon so far.
DUSTWIND CAVE (80x65), Durotar: it's the shape of the thing that dug it, claws and all, and Gorge lives between the claws. There's a skin in the hall the size of a cart, split down
    the back.
THUNDER RIDGE (90x90), Durotar: one bolt of lightning from the door to the top, fused into the rock. The Broodmother's built her nest round an iron rod, and the eggs hatch when it's struck.
TIRAGARDE KEEP (90x80), Durotar: a storm put a ship through the wall of the great hall, and they've left her there and moved the captain's desk in beside her.
SKULL ROCK (110x90), Durotar: it's called that for what it looks like from above. You go in at the teeth, and its eyes are lit.
DRYGULCH RAVINE (95x75), Durotar: a feather. There's a stolen bell on every corner, and the harpies know where you are by which one rings.
SCARLET CRYPT (95x80), Deathknell: a cross. There are eleven stone hands in the reliquary, and all the labels say they're the same saint's.
SUNKEN TEMPLE GROTTO (120x100), Echo Isles: six arms round a drowned hall. There's a ring of statues round the middle, and every one of them has its back to it.
ZALAZANE'S HOLLOW (130x84), Echo Isles: he dug it in the shape of a doll, with the pins still in. You come in along the string.

HARD CONTRACTS (world/portal_manager.py): each door. data/npcs/recruits.json: whoever's stood at (50, 45) in the Coven and at (61, 57) in the Crypt.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

COVEN, DUSTWIND, RIDGE, TIRAGARDE, SKULL, DRYGULCH, CRYPT, GROTTO, DOLL = (
    "Burning Blade Coven", "Dustwind Cave", "Thunder Ridge", "Tiragarde Keep", "Skull Rock", "Drygulch Ravine", "Scarlet Crypt", "Sunken Temple Grotto", "Zalazane's Hollow")
VC, TF, ST, SM, DC, SF = "vot_cluster/", "tirisfal/materials/", "stonetalon/materials/", "caves/seamless/", "durotar_caves/materials/", "shimmering_flats/materials/"
_quiet = dict(edge=[], bits=[])


def _rows(prop, h, spots, how="core"):
    return [(prop, x, y, h, how) for x, y in spots]


def _at(cx, cy, rx, ry, deg):
    return (round(cx + rx * math.cos(math.radians(deg))), round(cy + ry * math.sin(math.radians(deg))))


_AIR = dict(shade={"layer": "shade_cave_vignette", "strength": 0.24}, light={"layer": "light_crystal_cave", "strength": 0.10, "breathe": 0.3})
_DUST = {"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 1, "sway": 5, "spin": 0}
_BLADE = [("bbc_rune_pillar", 5), ("bbc_chains", 4), ("bbc_fel_brazier", 4)]
_NEST = [("nb_harpy_eyrie", 4), ("st_harpy_nest", 4), ("den_eggshell_pile", 2)]

PLANS = {
    COVEN: dict(
        seed=111, slug="bbc", size=(100, 85), region="Valley of Trials", baked="assets/tiles/burning_blade_coven/baked", door=(50, 81), start=(50, 77), desc="A fel-tainted Burning Blade stronghold carved into the rock beneath the Valley of Trials.",
        rooms={"The Vestibule": room(lobes((50, 76, 14, 7)), "slab", edge=[("bbc_rune_pillar", 5), ("bbc_fel_brazier", 4)]), "The Summoning Hall": room(poly((26, 54), (74, 54), (77, 60), (74, 68), (26, 68), (23, 60)), "slab", edge=[]),
               "The Fel Court": room(poly((50, 23), (57, 31), (72, 32), (64, 40), (68, 50), (32, 50), (36, 40), (28, 32), (43, 31)), "crack", edge=[]), "_fel": room(lobes((50, 36, 8, 4)), "fel", **_quiet),
               "The Acolyte Cells": room(rect(5, 50, 21, 70, 2), "bone", edge=[("dh_bedrolls", 2), ("bbc_chains", 4), ("vot_crate_stack", 3)]), "The Ritual Library": room(rect(79, 50, 95, 70, 2), "grate", edge=[("bbc_bookshelf", 5), ("bbc_bookshelf", 5), ("sm_candelabra", 3)]),
               "The Crystal Cavern": room(lobes((17, 24, 13, 11), (10, 17, 6, 6)), "crack", "wall_x", [("vot_fel_crystals", 4), ("vot_fel_crystals", 5), ("den_stalagmites", 4)]), "Yarrog's Sanctum": room(poly((70, 16), (78, 9), (90, 9), (96, 18), (94, 30), (84, 35), (73, 30)), "slab", edge=_BLADE),
               "The Tribute Vault": room(lobes((50, 11, 10, 7)), "grate", edge=[("vot_crate_stack", 3), ("loot_crate_barrel", 3), ("bs_crate_stack", 3)])},
        links=[([(50, 74), (50, 62)], 8, "slab"), ([(50, 58), (50, 46)], 8, "slab"), ([(28, 61), (16, 61)], 7, "bone"), ([(72, 61), (84, 61)], 7, "grate"), ([(34, 34), (24, 27)], 7, "crack"), ([(66, 34), (76, 27)], 7, "crack"), ([(50, 28), (50, 14)], 6, "crack"), ([(13, 54), (14, 32)], 6, "bone"), ([(87, 54), (86, 30)], 6, "grate")],
        solid_floors=("fel",), glows=[("fel", (110, 230, 70), 4.2, .50)],
        floors={"slab": (VC + "bbc_floor_obsidian", .98), "crack": (VC + "bbc_floor_cracks", .96), "bone": (VC + "bbc_floor_bones", .92), "grate": (VC + "bbc_floor_grate", .92), "fel": (VC + "bbc_puddle_fel", 1.1)}, walls={"wall": (VC + "bbc_wall_a", .76), "wall_x": (VC + "bbc_wall_crystal_purple", .60)},
        cfg=dict(ao=0.42, lip_col=(0.66, 0.40, 0.34), deep_dark=0.38, foam_col=(150, 220, 110)), bosses=[(84, 20, "Yarrog Baneshadow")], final="Yarrog Baneshadow", chests=[(50, 7), (9, 16), (90, 66), (9, 66), (91, 14)],
        dressing=[*_rows("ritual_circle", 6, ((30, 63), (41, 63), (59, 63), (70, 63)), False), ("dm_chair", 70, 61, 4, "core"), *_rows("bbc_fel_brazier", 4, ((36, 57), (64, 57), (39, 46), (61, 46))), ("bbc_warlock_desk", 65, 57, 3, "wall"), ("fw_summoning_dais", 84, 14, 7, "core"), ("bbc_warlock_desk", 78, 15, 4, "core"),
                  ("den_campfire_ashes", 13, 60, 2, "core"), ("bbc_warlock_desk", 87, 59, 4, "core"), ("bbc_rune_pillar", 44, 77, 5, "core"), ("bbc_rune_pillar", 56, 77, 5, "core")],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles=dict(_DUST, sprites=["p_spore_fel"], fall=-1))),
    DUSTWIND: dict(
        seed=112, slug="dustwind", size=(80, 65), region="Durotar", baked="assets/tiles/durotar_caves/dustwind/baked", door=(40, 61), start=(40, 57), desc="A sandy scorpid hive burrowed beneath Durotar's red hills, and the shape of the thing that dug it.",
        rooms={"The Burrow Mouth": room(lobes((40, 57, 12, 5)), "sand", edge=[("den_burrow_hole", 4), ("den_stalagmites", 4)]), "The Sandstone Hall": room(lobes((40, 36, 14, 11), (40, 45, 9, 6)), "sand", edge=[("den_stalagmites", 5), ("den_burrow_hole", 4), ("den_chitin_husk", 3)]),
               "The Bone Gallery": room(poly((4, 26), (3, 16), (7, 8), (15, 4), (24, 4), (26, 8), (18, 11), (14, 16), (20, 17), (25, 14), (27, 18), (23, 26), (14, 30)), "bone", edge=[]), "The Egg Chamber": room(poly((76, 26), (77, 16), (73, 8), (65, 4), (56, 4), (54, 8), (62, 11), (66, 16), (60, 17), (55, 14), (53, 18), (57, 26), (66, 30)), "nest", edge=[]),
               "Gorge's Lair": room(lobes((40, 12, 11, 8)), "nest", edge=[("den_leg_bones", 2), ("skull_pile", 3), ("vot_beast_ribcage", 4)]), "The Husk Den": room(lobes((12, 50, 9, 8)), "bone", edge=[("den_chitin_husk", 4), ("den_chitin_husk", 3)]), "The Larder": room(lobes((68, 50, 9, 8)), "clay", edge=[("den_web_cocoon", 4), ("den_leg_bones", 2)])},
        links=[([(40, 54), (40, 46)], 7, "sand"), ([(40, 28), (40, 16)], 7, "sand"), ([(30, 33), (20, 25)], 7, "clay"), ([(50, 33), (60, 25)], 7, "clay"), ([(30, 41), (18, 47)], 6, "clay"), ([(50, 41), (62, 47)], 6, "clay"), ([(24, 7), (32, 10)], 6, "clay"), ([(56, 7), (48, 10)], 6, "clay"), ([(10, 45), (8, 26)], 5, "clay"), ([(70, 45), (72, 26)], 5, "clay")],
        glows=[("nest", (255, 170, 90), 1.8, .16)], floors={"sand": (VC + "den_floor_sand", .82), "clay": (VC + "den_floor_a", .96), "bone": (VC + "vot_bonesand", .74), "nest": (VC + "den_floor_nest", .98)}, walls={"wall": (VC + "den_wall_a", .72)},
        cfg=dict(ao=0.42, lip_col=(0.78, 0.50, 0.34), deep_dark=0.40, foam_col=(200, 180, 140)), bosses=[(40, 13, "Gorge the Corpsegrinder")], final="Gorge the Corpsegrinder", chests=[(40, 6), (9, 21), (71, 21), (7, 54), (73, 54)],
        dressing=[("den_chitin_husk", 40, 37, 10, "core"), ("den_nest_mound", 70, 24, 5, "core"), *_rows("den_egg_cluster", 4, ((63, 25), (74, 13), (62, 7))), ("vot_beast_ribcage", 12, 24, 6, "core"), *_rows("skull_pile", 3, ((6, 13), (18, 7), (22, 21))), ("den_torch", 34, 57, 4, "core"), ("den_torch", 46, 57, 4, "core"), ("den_dead_recruit", 68, 49, 3, "core"), ("den_backpack", 64, 51, 2, "core")],
        bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)], effects=dict(**_AIR, particles=_DUST)),
    RIDGE: dict(
        seed=113, slug="thunder_ridge", size=(90, 90), region="Durotar", baked="assets/tiles/durotar_caves/thunder_ridge/baked", door=(45, 86), start=(45, 82), desc="A storm-wracked crag where the thunder lizards nest above Durotar. Something struck it once, and you can walk the whole length of where it went.",
        rooms={"The Ridge Foot": room(lobes((45, 81, 11, 6)), "gravel", edge=[("den_stalagmites", 4), ("vot_beast_ribcage", 3)]), "The Gravel Basin": room(poly((33, 57), (57, 57), (63, 64), (56, 74), (36, 74), (28, 66)), "gravel", edge=[]), "The Storm Ledge": room(poly((22, 35), (66, 35), (70, 41), (62, 50), (28, 50), (20, 42)), "gravel", edge=[]),
               "_bolt": room(poly((44, 4), (28, 44), (44, 44), (40, 60), (43, 80), (47, 80), (52, 58), (66, 36), (50, 36), (62, 4)), "glass", **_quiet), "The Thunder Pools": room(lobes((14, 58, 11, 10)), "wet", edge=[("den_stalagmites", 4), ("den_glow_mushrooms", 3)]), "The Hatchling Terraces": room(lobes((76, 60, 11, 10)), "nest", edge=[("den_egg_cluster", 4), ("den_eggshell_pile", 2), ("wd_cracked_eggs", 3)]),
               "The Stormbinder Altar": room(lobes((14, 24, 11, 9)), "burnt", edge=[("bbc_rune_pillar", 5), ("ritual_brazier", 3), ("rf_skull_spears", 4)]), "The Broodnest Crown": room(lobes((77, 24, 11, 9)), "nest", edge=[("den_nest_mound", 4), ("den_egg_cluster", 4), ("wd_cracked_eggs", 3)]), "The Broodmother's Eyrie": room(lobes((52, 13, 18, 10)), "nest", edge=[("den_egg_cluster", 4), ("den_nest_mound", 5), ("den_leg_bones", 2)])},
        links=[([(45, 78), (45, 70)], 8, "gravel"), ([(44, 60), (44, 46)], 9, "gravel"), ([(50, 38), (52, 20)], 10, "gravel"), ([(32, 66), (20, 61)], 7, "gravel"), ([(60, 66), (70, 62)], 7, "gravel"), ([(26, 38), (18, 29)], 7, "gravel"), ([(64, 38), (72, 29)], 7, "gravel"), ([(12, 50), (12, 31)], 6, "gravel"), ([(78, 52), (79, 31)], 6, "gravel")],
        pools=[(12, 57, 5, 3.6, 0), (19, 63, 3, 2, 0)], water=(VC + "vot_water_shallow", .92, VC + "vot_water_deep", .84), glows=[("glass", (130, 190, 255), 2.0, .30), ("pool", (120, 190, 255), 2.0, .30)],
        floors={"gravel": (VC + "vot_gravel", .72), "glass": (VC + "vot_limestone", .92), "wet": (VC + "den_floor_damp", .92), "nest": (VC + "den_floor_nest", .92), "burnt": (VC + "vot_cinder", .92)}, walls={"wall": (VC + "vot_rock_dark", .60)},
        cfg=dict(ao=0.40, lip_col=(0.56, 0.60, 0.70), deep_dark=0.42, foam_col=(180, 210, 230)), bosses=[(52, 17, "Thunder Broodmother")], final="Thunder Broodmother", chests=[(40, 9), (8, 20), (83, 20), (6, 62), (84, 65)],
        dressing=[("uf_lightning_rod", 53, 10, 9, "core"), *_rows("wd_cracked_eggs", 3, ((48, 9), (58, 9))), ("vy_lightning_spire", 14, 20, 5, "core"), *_rows("ritual_brazier", 3, ((36, 38), (58, 47))), *_rows("den_torch", 4, ((39, 80), (51, 80))), ("den_dead_recruit", 34, 62, 3, "core"), ("vot_beast_ribcage", 57, 70, 5, "core"), ("vot_beast_ribcage", 26, 46, 4, "core")],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)], effects=dict(**_AIR, particles=dict(_DUST, wind=4))),
    TIRAGARDE: dict(
        seed=114, slug="tiragarde", size=(90, 80), region="Durotar", baked="assets/tiles/durotar_caves/tiragarde/baked", door=(45, 76), start=(45, 72), desc="A storm-wrecked Kul Tiras garrison keep on Durotar's south coast, with one of its own ships in it.",
        rooms={"The Gatehouse Yard": room(rect(35, 66, 55, 77, 2), "cobble", edge=[("bs_crate_stack", 3), ("ek_farm_cart", 4)]), "The Outer Courtyard": room(rect(27, 45, 63, 63, 3), "cobble", edge=[("bs_water_barrel", 3), ("bs_crate_stack", 3), ("bs_cannon_deck", 4)]), "The West Barracks": room(rect(6, 45, 21, 65, 1), "board", edge=[("dh_bedrolls", 2), ("bs_crate_stack", 3), ("dg_wall_torch", 3)]),
               "The East Barracks": room(rect(69, 45, 84, 65, 1), "board", edge=[("dh_bedrolls", 2), ("bs_crate_stack", 3), ("dg_wall_torch", 3)]), "The Armory": room(rect(6, 23, 21, 41, 1), "slab", edge=[("sm_weapon_rack", 4), ("bs_powder_barrels", 3), ("cs_armour_pile", 3)]), "The Ruined Wing": room(poly((66, 22), (78, 19), (86, 24), (85, 36), (88, 42), (74, 43), (67, 39)), "ruin", edge=[]),
               "The Hall of Banners": room(rect(27, 25, 63, 40, 2), "slab", edge=[("dg_wall_torch", 3), ("tiragarde_banner_pole", 5)]), "The Great Hall": room(rect(18, 4, 66, 20, 2), "slab", edge=[]), "_breach": room(poly((48, 1), (88, 1), (88, 18), (76, 20), (62, 18), (50, 12)), "ruin", **_quiet), "_sea": room(poly((62, 1), (89, 1), (89, 17), (78, 13), (66, 9)), "sea", **_quiet),
               **{f"_t{i}": room(lobes((x, y, 7, 6)), "slab", **_quiet) for i, (x, y) in enumerate(((8, 11), (9, 73), (81, 73)))}},
        links=[([(45, 70), (45, 58)], 9, "cobble"), ([(45, 48), (45, 34)], 9, "slab"), ([(45, 28), (45, 15)], 9, "slab"), ([(30, 55), (17, 55)], 7, "cobble"), ([(60, 55), (73, 55)], 7, "cobble"), ([(30, 32), (17, 32)], 7, "slab"), ([(60, 32), (71, 32)], 7, "slab"), ([(13, 49), (13, 37)], 6, "slab"), ([(77, 49), (77, 38)], 6, "ruin"), ([(13, 27), (10, 12)], 6, "slab"), ([(12, 11), (22, 12)], 6, "slab"), ([(76, 24), (72, 14)], 7, "ruin"), ([(12, 62), (10, 72)], 5, "slab"), ([(78, 62), (80, 72)], 5, "slab"), ([(14, 73), (38, 72)], 5, "cobble"), ([(76, 73), (52, 72)], 5, "cobble")],
        solid_floors=("sea",), glows=[("sea", (130, 190, 210), 3.0, .20)], floors={"cobble": (DC + "hg_cobble_dgsl", .76), "board": (DC + "hg_barracks_dgsl", .92), "slab": (SM + "castle_floor_a", .96), "ruin": (SM + "rubble_strewn_floor_a", .92), "sea": (VC + "vot_water_deep", 1.0)}, walls={"wall": (SM + "castle_wall_a", .60)},
        cfg=dict(ao=0.38, lip_col=(0.60, 0.64, 0.70), deep_dark=0.40, foam_col=(190, 210, 220)), bosses=[(36, 12, "Captain Thalenvorde")], final="Captain Thalenvorde", chests=[(22, 8), (7, 9), (82, 37), (9, 62), (82, 74)],
        dressing=[("stv_wreck_hull", 58, 15, 14, "core"), ("tiragarde_war_table", 42, 10, 5, "core"), ("stv_ships_bell", 48, 9, 5, "core"), *_rows("den_rock_rubble", 2, ((52, 18), (67, 19), (70, 26), (83, 28)), False), *_rows("sm_stone_column", 6, ((26, 10), (26, 18), (35, 30), (35, 38), (55, 30), (55, 38))), *_rows("bs_cannon_deck", 4, ((36, 48), (54, 48))), ("stv_wreck_bow", 77, 28, 7, "core"), ("stv_anchor", 82, 34, 4, "core"),
                  ("stv_boat_wreck", 38, 60, 4, "core"), *_rows("den_torch", 4, ((38, 70), (52, 70))), ("bs_powder_barrels", 9, 73, 3, "core"), ("bs_powder_barrels", 7, 12, 3, "core")],
        bits=[("den_rock_rubble", 1)], effects=dict(**_AIR, particles=_DUST)),
    SKULL: dict(
        seed=115, slug="skull_rock", size=(110, 90), region="Durotar", baked="assets/tiles/durotar_caves/skull_rock/baked", door=(55, 86), start=(55, 82), desc="The Burning Blade's cliff-side fel fortress above Durotar's northeast coast. It was a skull before they got here. They only lit it.",
        rooms={"The Cliff Mouth": room(lobes((55, 81, 14, 6)), "slab", edge=[("rf_skull_spears", 4), ("bbc_fel_brazier", 4)]), "The Guard Hall": room(poly((31, 53), (79, 53), (76, 66), (66, 74), (44, 74), (34, 66)), "slab", edge=[]), "The Lava Terrace": room(poly((22, 28), (88, 28), (90, 40), (82, 51), (66, 53), (44, 53), (28, 51), (20, 40)), "crack", edge=[]),
               "Gazz'uz's Sanctum": room(poly((36, 4), (55, 2), (74, 4), (86, 14), (88, 29), (22, 29), (24, 14)), "slab", edge=[]), "_eyew": room(poly((30, 32), (44, 30), (48, 38), (42, 46), (30, 45), (25, 38)), "lava", **_quiet), "_eyee": room(poly((80, 32), (66, 30), (62, 38), (68, 46), (80, 45), (85, 38)), "lava", **_quiet),
               "Neru's Forge": room(lobes((12, 54, 10, 10)), "crack", edge=[("rf_tool_rack", 4), ("di_slag_heap", 3), ("rf_ore_cart", 3)]), "The Kennels": room(lobes((98, 54, 10, 10)), "bone", edge=[("hg_kennel", 4), ("bbc_chains", 4), ("den_leg_bones", 2)]), "The Warlock Library": room(poly((3, 6), (16, 8), (20, 18), (14, 28), (6, 24)), "grate", edge=[]), "The Bone Pit": room(poly((107, 6), (94, 8), (90, 18), (96, 28), (104, 24)), "bone", edge=[])},
        links=[([(55, 78), (55, 68)], 8, "slab"), ([(55, 60), (55, 26)], 8, "slab"), ([(36, 62), (20, 58)], 7, "slab"), ([(74, 62), (90, 58)], 7, "slab"), ([(26, 44), (16, 49)], 7, "crack"), ([(84, 44), (94, 49)], 7, "crack"), ([(28, 16), (14, 17)], 6, "grate"), ([(82, 16), (96, 17)], 6, "bone"), ([(11, 26), (10, 46)], 6, "crack"), ([(99, 26), (100, 46)], 6, "bone")],
        rocks=[(33, 52, 36, 57), (40, 52, 43, 58), (48, 53, 49, 58), (61, 53, 62, 58), (67, 52, 70, 58), (74, 52, 77, 57), (53, 46, 57, 50)], solid_floors=("lava",), glows=[("lava", (255, 120, 40), 4.6, .52)],
        floors={"slab": (VC + "bbc_floor_obsidian", .98), "crack": (VC + "bbc_floor_cracks", .98), "bone": (VC + "bbc_floor_bones", .96), "grate": (VC + "bbc_floor_grate", .92), "lava": (SM + "rf_lava_floor_a", 1.08)}, walls={"wall": (VC + "bbc_wall_a", .84)},
        cfg=dict(ao=0.42, lip_col=(0.74, 0.44, 0.32), deep_dark=0.38, foam_col=(220, 140, 70)), bosses=[(12, 52, "Neru Fireblade"), (55, 13, "Gazz'uz")], final="Gazz'uz", chests=[(28, 24), (6, 10), (103, 10), (6, 60), (104, 60)],
        dressing=[("fw_demon_portal", 55, 9, 8, "core"), *_rows("bbc_fel_brazier", 4, ((40, 10), (70, 10), (34, 22), (76, 22))), *_rows("bbc_rune_pillar", 6, ((42, 20), (68, 20))), ("ek_smithy_forge", 9, 49, 6, "core"), ("di_forge_anvil", 17, 51, 3, "core"), *_rows("bbc_bookshelf", 5, ((7, 13), (13, 13))), ("bbc_warlock_desk", 11, 21, 4, "core"), *_rows("skull_pile", 4, ((98, 13), (102, 19), (95, 23))), ("vot_beast_ribcage", 99, 23, 5, "core"),
                  *_rows("rf_skull_spears", 4, ((38, 64), (72, 64))), *_rows("bbc_chains", 4, ((46, 71), (64, 71))), ("den_campfire_ashes", 62, 68, 2, "core")],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 6, "size": 0.32, "fall": -3, "wind": 1, "sway": 8, "spin": 0})),
    DRYGULCH: dict(
        seed=116, slug="drygulch", size=(95, 75), region="Durotar", baked="assets/tiles/durotar_caves/drygulch/baked", door=(47, 71), start=(47, 67), desc="A red-rock canyon with a gully off it every few yards, first one side and then the other, where the Dustwind harpies keep their roosts. You can hear bells.",
        rooms={"The Canyon Mouth": room(lobes((47, 67, 12, 5)), "sand", edge=[("sn_dead_shrub", 3), ("vot_beast_ribcage", 3)]), "The Dry Wash": room(poly((42, 66), (39, 54), (42, 46), (53, 46), (52, 54), (53, 66)), "sand", edge=[]), "The Gulch Heart": room(poly((40, 47), (41, 36), (44, 26), (54, 26), (54, 36), (54, 47)), "sand", edge=[]),
               "The Harpy Roost": room(poly((42, 48), (42, 38), (30, 30), (16, 26), (6, 27), (8, 34), (18, 41), (30, 47)), "nest", edge=[]), "The Savage Camp": room(poly((52, 50), (52, 40), (64, 32), (78, 28), (89, 29), (87, 36), (77, 43), (64, 49)), "sand", edge=[]),
               "The Storm-Witch Circle": room(poly((45, 31), (45, 22), (34, 14), (22, 9), (11, 8), (12, 14), (20, 21), (32, 28)), "sand", edge=[]), "The Bone Wash": room(poly((52, 32), (52, 23), (62, 15), (74, 10), (85, 9), (84, 15), (76, 22), (64, 29)), "bone", edge=[]),
               "_b1": room(poly((41, 64), (40, 55), (30, 50), (18, 48), (12, 51), (18, 56), (29, 62)), "sand", **_quiet), "_b2": room(poly((52, 65), (52, 56), (62, 51), (74, 48), (82, 51), (76, 57), (64, 63)), "sand", **_quiet), "Vess'ra's Aerie": room(poly((38, 24), (37, 14), (42, 6), (49, 2), (56, 6), (60, 14), (59, 24)), "nest", edge=[]),
               "_quill": room(poly((44, 71), (45, 62), (44, 52), (46, 42), (46, 30), (48, 16), (49, 8), (50, 16), (50, 30), (51, 42), (49, 52), (50, 62), (50, 71)), "wash", **_quiet)},
        links=[([(47, 68), (46, 54), (48, 36), (49, 16)], 9, "sand"), ([(15, 32), (15, 14)], 6, "sand"), ([(81, 34), (80, 14)], 6, "sand")],
        glows=[("nest", (255, 170, 100), 1.6, .12)], floors={"sand": ("southern_needles/materials/sn_red_sand", .56), "wash": ("southern_needles/materials/sn_sandstone_pale", .74), "nest": ("serenas_hollow/materials/floor_nest", .86), "bone": (VC + "vot_bonesand", .72)}, walls={"wall": ("southern_needles/materials/sn_layered_stone", .62)},
        cfg=dict(ao=0.34, lip_col=(0.86, 0.56, 0.38), deep_dark=0.46, foam_col=(200, 180, 160)), bosses=[(49, 12, "Matriarch Vess'ra")], final="Matriarch Vess'ra", chests=[(43, 9), (10, 30), (85, 32), (15, 11), (81, 12), (16, 51)],
        dressing=[*_rows("stv_ships_bell", 5, ((40, 59), (55, 60), (39, 43), (55, 44), (41, 28), (55, 28))), ("nb_harpy_eyrie", 49, 7, 6, "core"), *_rows("nb_harpy_totem", 6, ((41, 15), (57, 15))), *_rows("nb_harpy_eyrie", 4, ((13, 30), (22, 35), (31, 41))), *_rows("nb_guano_ledge", 4, ((26, 32), (62, 38))), ("nb_feather_charms", 73, 34, 5, "core"), ("den_campfire_ashes", 78, 36, 2, "core"), ("dw_wagon_wreck", 68, 42, 5, "core"),
                  ("vy_lightning_spire", 22, 14, 5, "core"), ("ritual_brazier", 29, 20, 3, "core"), ("vot_beast_ribcage", 70, 18, 6, "core"), ("skull_pile", 78, 16, 3, "core"), ("vot_beast_ribcage", 22, 53, 4, "core"), ("dw_wagon_wreck", 74, 53, 5, "core"), ("sn_dead_shrub", 64, 57, 3, "core")],
        bits=[("den_leg_bones", 1), ("den_eggshell_pile", 1)], effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.14}, light={"layer": "light_crystal_cave", "strength": 0.05, "breathe": 0.3}, particles=dict(_DUST, wind=4))),
    CRYPT: dict(
        seed=117, slug="crypt", size=(95, 80), region="Deathknell", baked="assets/tiles/deathknell_caves/crypt/baked", door=(47, 76), start=(47, 72), desc="A Scarlet Crusade crypt-fortress: a great stone cross with a vault under either side of the nave, and an inquisitor at the head of it.",
        rooms={"The Gatehouse": room(poly((33, 79), (61, 79), (54, 66), (40, 66)), "flag", edge=[]), "The Stair of Penitents": room(rect(41, 56, 53, 68), "flag", edge=[]), "The Nave": room(rect(39, 38, 55, 57), "flag", edge=[]), "The Chapel Crossing": room(poly((40, 20), (54, 20), (60, 25), (60, 37), (54, 41), (40, 41), (34, 37), (34, 25)), "marble", edge=[]),
               "The Penitent Cells": room(poly((4, 16), (4, 42), (22, 36), (34, 35), (34, 26), (22, 24)), "bone", edge=[]), "The Scarlet Armoury": room(poly((90, 16), (90, 42), (72, 36), (60, 35), (60, 26), (72, 24)), "scarlet", edge=[]), "The Penitent's Walk": room(rect(41, 15, 53, 24), "flag", edge=[]), "The Inquisitor's Sanctum": room(poly((25, 2), (69, 2), (56, 18), (38, 18)), "scarlet", edge=[]),
               "The Ossuary": room(lobes((21, 57, 13, 10)), "bone", "wall_o", [("uc_coffin_stack", 4), ("skull_pile", 3), ("uc_bone_heap", 3)]), "The Reliquary": room(lobes((73, 57, 14, 10)), "marble", edge=[])},
        links=[([(47, 72), (47, 10)], 7, "red"), ([(42, 50), (28, 55)], 6, "flag"), ([(52, 50), (64, 55)], 6, "flag"), ([(10, 38), (16, 50)], 5, "bone"), ([(84, 38), (78, 50)], 5, "marble")],
        floors={"flag": (TF + "tf_flagstone", .86), "marble": (TF + "tf_mausoleum_marble", .84), "bone": (TF + "tf_bone_dirt", .92), "scarlet": (TF + "tf_crypt_floor", .96), "red": ("frontier_town/interiors/floor_carpet_red", .62)}, walls={"wall": (TF + "tf_crypt_wall", .66), "wall_o": (TF + "tf_ossuary_wall", .66)},
        cfg=dict(ao=0.40, lip_col=(0.62, 0.60, 0.58), deep_dark=0.40, foam_col=(180, 170, 160)), bosses=[(47, 10, "High Inquisitor Fairbanks"), (21, 56, "Valdric Bonewarden"), (73, 57, "Brother Wystan")], final="High Inquisitor Fairbanks", chests=[(33, 5), (61, 5), (7, 20), (87, 38), (12, 60)],
        dressing=[*_rows("ff_giant_hand", 3, [_at(73, 57, 10, 6.6, d) for d in (20, 55, 90, 125, 235, 262, 290, 318, 346)] + [(68, 60), (78, 60)]), *_rows("sm_pew", 3, ((41, 45), (53, 45), (41, 50), (53, 53))), *_rows("sm_stone_column", 7, ((40, 26), (54, 26), (40, 37), (54, 37))), ("sm_altar", 47, 6, 5, "core"), *_rows("sm_candelabra", 4, ((41, 6), (53, 6), (42, 12), (52, 12), (43, 60), (51, 60))),
                  *_rows("ek_scarlet_banner", 5, ((35, 8), (59, 8), (39, 73), (55, 73))), *_rows("rf_prison_cage", 4, ((9, 24), (9, 34), (17, 28))), ("sm_interrogation_chair", 24, 29, 4, "core"), *_rows("sm_weapon_rack", 4, ((85, 23), (85, 35), (76, 27))), ("cs_armour_pile", 72, 32, 3, "core"), ("ek_open_grave", 21, 62, 4, "core"), ("sm_saint_statue", 73, 52, 5, "core")],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles=_DUST)),
    GROTTO: dict(
        seed=118, slug="temple_grotto", size=(120, 100), region="Echo Isles", baked="assets/tiles/echo_caves/temple_grotto/baked", door=(60, 92), start=(60, 88), desc="A naga temple sunk beneath the Echo Isles: a round hall about a moat, half drowned by the tide, with six long arms going off it.",
        rooms={"_under_hall": room(lobes((60, 47, 31, 25)), "temple", **_quiet), "_under_moat": room(lobes((60, 47, 19, 15)), "deep", **_quiet), "Tidewash Landing": room(lobes((60, 88, 12, 6)), "sand", edge=[("grotto_kelp_stalks", 4), ("grotto_tide_pool", 3), ("grotto_barnacle_pillar", 5)]), "The Tidelord's Sanctum": room(lobes((60, 47, 12, 9)), "pearl", edge=[]),
               "The Drowned Crypt": room(lobes((12, 58, 10, 9)), "sand", edge=[("uc_coffin_stack", 4), ("grotto_barnacle_pillar", 5), ("skull_pile", 3)]), "The Murloc Warrens": room(lobes((18, 12, 14, 8), (8, 18, 6, 6)), "sand", edge=[("murloc_hut_net", 5), ("grotto_kelp_stalks", 4), ("den_egg_cluster", 3)]),
               "The Pearl Reliquary": room(lobes((103, 13, 13, 9)), "pearl", edge=[("dc_giant_clam", 3), ("sea_glow_clam", 3), ("grotto_shell_altar", 4)]), "The Elemental Springs": room(lobes((108, 60, 10, 9)), "wade", edge=[("grotto_tide_pool", 4), ("grotto_glow_coral", 4)])},
        links=[([(60, 88), (62, 78), (60, 68)], 9, "temple"), ([(60, 68), (60, 26)], 6, "pearl"), ([(36, 47), (84, 47)], 6, "pearl"), ([(34, 50), (24, 60), (12, 58)], 8, "temple"), ([(86, 50), (96, 58), (108, 60)], 8, "temple"), ([(40, 31), (32, 26), (30, 16), (18, 12)], 8, "temple"), ([(80, 31), (86, 20), (94, 18), (103, 13)], 8, "temple"), ([(38, 62), (28, 72), (22, 82), (10, 86)], 7, "wade"), ([(82, 62), (92, 74), (100, 78), (108, 88)], 7, "wade"),
               ([(10, 52), (6, 38), (8, 20)], 6, "sand"), ([(110, 53), (114, 38), (108, 18)], 6, "temple")],
        areas={"The Rotunda": (29, 22, 91, 72)}, solid_floors=("deep",), glows=[("deep", (70, 210, 200), 3.0, .30), ("pearl", (190, 230, 240), 1.2, .10)],
        floors={"temple": (SM + "gro_temple_floor_a", .92), "deep": (SM + "gro_deep_floor_a", 1.0), "pearl": (SM + "gro_pearl_floor_a", .82), "sand": (SM + "gro_sand_a", .72), "wade": (SM + "gro_tidepool_a", .92)}, walls={"wall": (SM + "gro_temple_wall_a", .58)},
        cfg=dict(ao=0.42, lip_col=(0.52, 0.74, 0.74), deep_dark=0.40, foam_col=(170, 230, 225)), bosses=[(60, 47, "Tidelord Gharesh"), (12, 57, "Moj'bashi the Drowned")], final="Tidelord Gharesh", chests=[(12, 9), (110, 10), (113, 64), (7, 62), (11, 86), (108, 88)],
        dressing=[*_rows("dc_sythara_statue", 6, [_at(60, 48, 24.5, 19.5, d) for d in (30, 60, 120, 150, 210, 240, 300, 330)]), *_rows("grotto_blue_brazier", 4, ((53, 43), (67, 43), (53, 54), (67, 54))), *_rows("dc_giant_clam", 3, ((99, 9), (107, 18))), ("grotto_shell_altar", 103, 11, 5, "core"), ("uc_coffin_stack", 12, 53, 4, "core"), ("grotto_glow_coral", 108, 57, 5, "core"), *_rows("grotto_barnacle_pillar", 6, ((30, 23), (88, 22), (26, 76), (96, 75))), ("grotto_serpent_skeleton", 16, 14, 5, "core")],
        bits=[("den_rock_rubble", 1)], effects=dict(**_AIR, particles={"sprites": ["p_mote_holy"], "count": 6, "size": 0.28, "fall": -3, "wind": 0, "sway": 6, "spin": 0})),
    DOLL: dict(
        seed=119, slug="hollow", size=(130, 84), region="Echo Isles", baked="assets/tiles/echo_caves/hollow/baked", door=(14, 74), start=(14, 70), desc="Zalazane's voodoo warren beneath the Echo Isles. It goes round, and then it's got arms, and then you work out what it's a picture of.",
        rooms={"The Hexed Threshold": room(lobes((14, 70, 11, 7)), "red", edge=[("rf_skull_spears", 4), ("stv_troll_fetish_rack", 4)]), "The Thrall Pens": room(lobes((48, 70, 13, 8)), "bone", edge=[("rf_prison_cage", 4), ("bbc_chains", 4), ("rf_shackle_frame", 4)]), "The Ritual Hall": room(poly((44, 16), (58, 14), (76, 17), (84, 26), (82, 38), (70, 45), (54, 44), (44, 38), (40, 27)), "stitch", edge=[]),
               "Zalazane's Sanctum": room(lobes((22, 22, 15, 13)), "stitch", edge=[("rf_skull_spears", 4), ("stv_troll_hand_drums", 3), ("stv_troll_idol_head", 5)]), "The Witch-Doctor's Den": room(lobes((20, 50, 10, 7)), "red", edge=[("gs_stall_masks", 4), ("uc_jar_shelf", 4), ("skull_pile", 3)]), "The Fetish Workshop": room(lobes((48, 6, 12, 5)), "red", edge=[("na_mask_pile", 3), ("stv_troll_spear_rack", 4)]),
               "The Hound Kennels": room(lobes((96, 46, 11, 9)), "bone", edge=[("hg_kennel", 4), ("den_leg_bones", 2)]), "The Hexed Larder": room(lobes((116, 16, 11, 9)), "red", edge=[("den_web_cocoon", 4), ("uc_jar_shelf", 4), ("vot_beast_ribcage", 4)]), "The Bone Pit": room(lobes((114, 70, 12, 9)), "bone", edge=[("skull_pile", 4), ("uc_bone_heap", 3), ("vot_beast_ribcage", 4)]),
               **{f"_pin{i}": room(lobes((x, y, 6, 5)), "pin", **_quiet) for i, (x, y) in enumerate(((100, 9), (76, 6), (78, 77)))},
               **{f"_shaft{i}": room(poly(*q), "pin", **_quiet) for i, q in enumerate((((99, 6), (62, 34), (60, 37), (64, 36), (101, 12)), ((74, 7), (63, 40), (64, 43), (67, 41), (78, 8)), ((76, 77), (54, 27), (54, 23), (58, 25), (80, 75))))}, "_heart": room(lobes((56, 24, 5, 4)), "heart", **_quiet)},
        links=[([(14, 70), (30, 74), (44, 70)], 7, "red"), ([(56, 70), (88, 62), (106, 70)], 7, "red"), ([(112, 64), (98, 50)], 9, "stitch"), ([(94, 42), (76, 36)], 10, "stitch"), ([(110, 19), (94, 26), (78, 26)], 9, "stitch"), ([(44, 26), (34, 24)], 9, "stitch"), ([(48, 38), (36, 46), (26, 49)], 8, "stitch"), ([(54, 20), (49, 8)], 9, "stitch"), ([(16, 64), (19, 54)], 6, "red"),
               ([(100, 9), (74, 27)], 5, "pin"), ([(76, 6), (70, 24)], 5, "pin"), ([(78, 77), (62, 40)], 5, "pin")],
        glows=[("heart", (255, 50, 60), 4.4, .62), ("stitch", (200, 120, 90), 0.8, .05)], floors={"red": ("echo_caves/materials/zal_floor", .86), "stitch": (VC + "den_floor_sand", .62), "bone": (VC + "bbc_floor_bones", 1.0), "pin": ("sky/ground/ab_iron_plates", 1.12), "heart": (VC + "bbc_floor_lava", 1.0)}, walls={"wall": ("echo_caves/materials/zal_wall", .70)},
        cfg=dict(ao=0.42, lip_col=(0.74, 0.46, 0.36), deep_dark=0.38, foam_col=(180, 160, 140)), bosses=[(21, 20, "Zalazane"), (96, 45, "Houndmaster Gor'tek"), (19, 49, "Mam'toth the Hexweaver")], final="Zalazane", chests=[(101, 8), (76, 5), (78, 78), (120, 12), (119, 74), (11, 15)],
        dressing=[("pl_darrowshire_doll", 46, 29, 6, "core"), *_rows("ritual_brazier", 3, ((50, 20), (76, 22), (74, 40), (52, 40))), *_rows("rf_skull_spears", 5, ((46, 32), (80, 32))), ("rf_sacrificial_altar", 17, 15, 5, "core"), ("bbc_fel_bonfire", 29, 17, 4, "core"), ("den_torch", 9, 70, 4, "core"), ("den_torch", 19, 72, 4, "core"), ("ritual_circle", 21, 23, 7, False), ("na_mask_pile", 14, 47, 3, "core"), ("stv_troll_hand_drums", 45, 34, 3, "core"), ("den_campfire_ashes", 48, 71, 2, "core")],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles=dict(_DUST, sprites=["p_spore_fel"], fall=-1))),
}
KIT = CaveKit("first_caves", PLANS)
BOSSES = KIT.BOSSES


def build(name):
    return KIT.build(name)


def generate(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for n in PLANS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
