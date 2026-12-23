"""
Hand-built: the last eight of the old caves, on tools/cave_kit.py (22 Dec 2026; Kyle: "Eventually go through each one please bro"). Same names,
rooms, bosses and people. The first caves a new player sees are here, so they're kept short and gentle.

THE DEN (85x70), Valley of Trials, 3-5: a brood cave round a lake. There's a sword in a stone on an island in the middle of the lake, and you can't get to it.
NIGHT WEB'S HOLLOW (90x75), Deathknell, 4-7: it was a tight spiral. It's a web now: a nest in the middle, a ring, and threads between them with
    nothing under them but more web, and that's what you're walking on.
SCOURGE CAVE (90x75), Eastern Tirisfal, 10-13: a spine, ribs and a skull. The cult aren't digging it up, they're wiring it back together.
SERENA'S HOLLOW (84x78), Northern Barrens, 15-20: a harpy gorge that splits round a pillar of rock and climbs to the roost. There's a whole wagon up on the
    top ledge, and nobody's worked out how they carried it.
AZURELODE MINE (110x90), Western Hillsbrad, 23-26: islands of spoil in a flooded mine. The pump's still running. It's been pumping the water in.
DRYWHISKER DEEPS (150x160), Arathi Central, 37-40: four galleries, each lower than the last, and a shaft down the side that skips them. There's a ring of candles round
    one bigger candle at the top, and the kobolds have worn the floor flat bowing to it.
THE SURVIVORS' CAVE (90x80), Narache: the five, and nobody to fight (docs/mulgore_act3_plan.md). There are five of them, and a lot more chairs than that round the fire.
THE VENTURE CO. MINE (84x70), Western Mulgore: Gazzik's mine, and nobody to fight (docs/mulgore_act6_plan.md). The iron door at the end's barred from this
    side, and somebody's put a chair in front of it.

HARD CONTRACTS (world/portal_manager.py): each door <-> its zone. The people in the last two stand where NPC_POSITIONS in their own modules says
(tools/handbuilt_mulgore_survivors_cave.py, tools/handbuilt_mulgore_venture_mine.py).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

DEN, WEB, SCOURGE, HOLLOW, AZURELODE, DEEPS, GULLET, VENTURE = ("The Den", "Night Web's Hollow", "Scourge Cave", "Serena's Hollow", "Azurelode Mine", "Drywhisker Deeps", "The Survivors' Cave", "The Venture Co. Mine")
VC, TF, ST, MU, SM = "vot_cluster/", "tirisfal/materials/", "stonetalon/materials/", "mulgore/ground/", "caves/seamless/"
_quiet = dict(edge=[], bits=[])


def _rows(prop, h, spots, how="core"):
    return [(prop, x, y, h, how) for x, y in spots]


def _at(cx, cy, rx, ry, deg):
    return (round(cx + rx * math.cos(math.radians(deg))), round(cy + ry * math.sin(math.radians(deg))))


def _pack(level, *packs):
    out = []
    for x, y, who in packs:
        out.append((level, [(x + dx, y + dy, n) for n, (dx, dy) in zip(who, ((0, 0), (4, 1), (-4, 1), (1, -3)))]))
    return out


_AIR = dict(shade={"layer": "shade_cave_vignette", "strength": 0.24}, light={"layer": "light_crystal_cave", "strength": 0.10, "breathe": 0.3})
_DUST = {"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 1, "sway": 5, "spin": 0}

# ------------------------------------------------------------------------------------------------ the web
_WX, _WY = 45, 35
_ring = [_at(_WX, _WY, 28, 22, d) for d in range(0, 361, 30)]
_CORNERS = {"The Hatchery": (12, 12, 11, 9), "The Silk Larder": (78, 12, 11, 9), "The Drained Pit": (12, 60, 11, 9), "The Brood Chamber": (78, 60, 11, 9)}
_DK, _GA, _GE = "Drywhisker Digger", "Drywhisker Tunneler", "Drywhisker Geomancer"
_stopes = [(20, 120), (64, 148), (128, 146), (46, 112), (122, 88), (20, 50), (72, 78), (120, 8)]

PLANS = {
    DEN: dict(
        seed=101, slug="the_den", size=(85, 70), region="Valley of Trials", baked="assets/tiles/the_den/baked", door=(42, 66), start=(42, 62), desc="A scorpid-and-spider brood cave beneath the Valley of Trials.",
        rooms={"The Burrow Mouth": room(lobes((42, 62, 14, 6)), "sand", edge=[("den_web_wall", 4), ("den_stalagmite_pair", 4)]), "The Weeping Pool": room(lobes((42, 38, 20, 14), (25, 34, 9, 8), (59, 33, 9, 8)), "damp", edge=[("den_glow_mushrooms", 3), ("den_stalagmites", 4), ("den_stalagmite_pair", 4)]),
               "_lake": room(lobes((42, 39, 12, 7)), "lake", **_quiet), "_deep": room(lobes((42, 39, 8, 4)), "deep", **_quiet), "_isle": room(lobes((42, 38, 4, 3)), "sand", **_quiet), "The Larder": room(lobes((66, 54, 12, 8), (76, 59, 5, 5)), "silk", edge=[("den_web_cocoon", 4), ("den_web_wall", 4), ("den_web_boulder", 3)]),
               "The Husk Warren": room(lobes((16, 54, 13, 8), (9, 61, 6, 5)), "clay", edge=[("den_chitin_husk", 3), ("den_leg_bones", 2), ("den_burrow_hole", 4)]), "The Mushroom Grotto": room(lobes((14, 22, 12, 9), (8, 29, 6, 6)), "damp", edge=[("den_glow_mushrooms", 4), ("den_glow_mushrooms", 3), ("den_stalagmites", 4)]),
               "The Nursery": room(lobes((70, 23, 12, 9), (77, 30, 6, 6)), "nest", edge=[("den_egg_cluster", 4), ("den_eggshell_pile", 3), ("den_web_boulder", 3)]), "The Brood Throne": room(lobes((42, 11, 18, 9), (27, 12, 7, 6), (57, 12, 7, 6)), "nest", edge=[("den_egg_cluster", 4), ("den_web_wall", 5), ("den_chitin_husk", 3)])},
        links=[([(42, 58), (42, 48)], 8, "sand"), ([(50, 62), (60, 57)], 6, "clay"), ([(24, 40), (18, 50)], 6, "clay"), ([(20, 32), (16, 26)], 6, "damp"), ([(18, 15), (28, 12)], 6, "clay"), ([(62, 30), (68, 26)], 6, "clay"), ([(66, 16), (56, 12)], 6, "clay"), ([(42, 28), (42, 16)], 8, "clay")],
        solid_floors=("lake", "deep"), glows=[("lake", (90, 190, 210), 2.2, .24)],
        floors={"sand": (VC + "den_floor_sand", .74), "clay": (VC + "den_floor_a", .92), "damp": (VC + "den_floor_damp", .92), "lake": (VC + "den_water_shallow", 1.15), "deep": (VC + "den_water_deep", 1.0), "silk": (VC + "den_floor_web", .92), "nest": (VC + "den_floor_nest", .94)}, walls={"wall": (VC + "den_wall_a", .62)},
        cfg=dict(ao=0.42, lip_col=(0.72, 0.46, 0.32), deep_dark=0.40, foam_col=(150, 200, 200)), bosses=[(42, 13, "Nest Guardian")], final="Nest Guardian", chests=[(42, 5), (77, 58), (8, 62)],
        dressing=[("den_sword_stone", 42, 39, 5, "core"), ("den_torch", 36, 62, 4, "core"), ("den_torch", 48, 62, 4, "core"), ("den_nest_mound", 42, 8, 7, "core"), ("den_dead_recruit", 66, 55, 3, "core"), ("den_backpack", 62, 52, 2, "core"), ("den_spring_pool", 14, 21, 5, "core"), ("den_campfire_ashes", 34, 45, 2, "core"), ("den_nest_mound", 71, 22, 5, "core")],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)], effects=dict(**_AIR, particles=_DUST)),
    WEB: dict(
        seed=102, slug="nwh", size=(90, 75), region="Deathknell", baked="assets/tiles/deathknell_caves/nwh/baked", door=(45, 71), start=(45, 67), desc="A spider-infested burrow beneath Deathknell: one web, with the Broodmother in the middle of it, and the threads are what you walk on.",
        rooms={"_under_web": room(lobes((_WX, _WY, 34, 28)), "web", **_quiet), "The Maw": room(lobes((45, 67, 14, 6)), "earth", edge=[("den_web_wall", 5), ("den_glow_mushrooms", 3)]), "Nesh'ka's Nest": room(lobes((_WX, _WY, 14, 10)), "silk", edge=[("den_egg_cluster", 4), ("egg_cluster_a", 4), ("den_web_wall", 5)]),
               **{n: room(lobes(e), "earth" if "Pit" in n or "Maw" in n else "silk", edge=ed) for (n, e), ed in zip(_CORNERS.items(), ([("den_egg_cluster", 4), ("egg_cluster_b", 4), ("den_eggshell_pile", 3)], [("den_web_cocoon", 4), ("cocoon_victim", 4), ("web_tangle", 4)], [("den_chitin_husk", 3), ("spider_husk", 3), ("den_leg_bones", 2)], [("spider_nest", 4), ("den_egg_cluster", 4), ("web_curtain", 4)]))},
               "_alcove": room(lobes((45, 7, 7, 5)), "silk", **_quiet)},
        links=[([a, b], 6, "earth") for a, b in zip(_ring, _ring[1:])] + [([(_WX, _WY), _at(_WX, _WY, 28, 22, d)], 6, "earth") for d in (0, 90, 180, 270)] + [([_at(_WX, _WY, 28, 22, d), (c[0], c[1])], 6, "earth") for d, c in ((210, (12, 12)), (330, (78, 12)), (150, (12, 60)), (30, (78, 60)))] +
              [([(45, 62), (45, 54)], 7, "earth"), ([(18, 63), (36, 67)], 6, "earth"), ([(72, 63), (54, 67)], 6, "earth"), ([(45, 14), (45, 7)], 6, "earth")],
        areas={"The Outer Strand": (15, 11, 75, 59), "The Inner Strand": (29, 22, 61, 48)}, solid_floors=("web",), glows=[("web", (200, 200, 225), 1.6, .10)],
        floors={"web": ("silverpine/materials/sp_web_wall", .62), "earth": (TF + "tf_cave_floor", .96), "silk": (TF + "tf_cobweb_floor", 1.0)}, walls={"wall": (TF + "tf_cave_wall", .78)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.62, 0.60), deep_dark=0.40, foam_col=(190, 190, 200)),
        bosses=[(45, 37, "Broodmother Nesh'ka"), (12, 13, "Hatchery Warden Skrix"), (78, 61, "The Pale Weaver")], final="Broodmother Nesh'ka", chests=[(45, 5), (82, 9), (8, 63)],
        dressing=[("den_nest_mound", 45, 31, 7, "core"), ("spider_nest", 38, 41, 4, "core"), ("spider_nest", 52, 41, 4, "core"), ("den_torch", 38, 67, 4, "core"), ("den_torch", 52, 67, 4, "core"), ("den_dead_recruit", 78, 14, 3, "core"), ("den_backpack", 74, 12, 2, "core"), *_rows("den_web_cocoon", 4, [_at(_WX, _WY, 21, 16, d) for d in (45, 135, 225, 315)], "wall"), *_rows("den_web_boulder", 3, [_at(_WX, _WY, 28, 22, d) for d in (60, 120, 240, 300)])],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles=_DUST)),
    SCOURGE: dict(
        seed=103, slug="scourge_cave", size=(90, 75), region="Eastern Tirisfal", baked="assets/tiles/scourge_cave/baked", door=(45, 68), start=(45, 64), desc="The Cult of the Damned dug into the bones of something huge: a spine of tunnels, ribs looping off it, and a skull at the far end.",
        rooms={"The Charnel Maw": room(lobes((45, 64, 15, 6)), "bone", edge=[("uc_bone_heap", 3), ("skull_pile", 3), ("spirit_brazier", 4)]), "The Spine": room(poly((40, 62), (39, 50), (41, 40), (39, 30), (41, 20), (49, 20), (51, 30), (49, 40), (51, 50), (50, 62)), "earth", edge=[]),
               "The Skull Throne": room(lobes((45, 13, 18, 10), (45, 6, 11, 5)), "ritual", edge=[("rf_skull_spears", 4), ("spirit_brazier", 4), ("uc_bone_heap", 3)]), "_eyew": room(lobes((36, 12, 4, 3)), "pit", **_quiet), "_eyee": room(lobes((54, 12, 4, 3)), "pit", **_quiet),
               "The Bone Pit": room(lobes((11, 41, 10, 9)), "bone", edge=[("den_leg_bones", 2), ("uc_bone_heap", 4), ("ek_open_grave", 3)]), "The Plague Lab": room(lobes((79, 30, 10, 9)), "plague", edge=[("uc_jar_shelf", 4), ("uc_plague_vat", 4), ("uc_cage_cell", 4)]), "The Hollow Alcove": room(lobes((16, 64, 8, 6)), "bone", edge=[("uc_coffin_stack", 4), ("ek_open_grave", 3)])},
        links=[([(45, y), (45 + s * w, y - 1), (45 + s * (w + 5), y - 5), (45 + s * w, y - 9), (45, y - 9)], 5, "bone") for y, w in ((58, 13), (45, 18), (32, 16)) for s in (-1, 1)] + [([(24, 40), (14, 41)], 6, "bone"), ([(66, 27), (76, 30)], 6, "bone"), ([(34, 66), (18, 64)], 6, "bone"), ([(45, 24), (45, 14)], 9, "earth")],
        areas={"The Ribways": (18, 20, 72, 60)}, solid_floors=("pit",), glows=[("plague", (150, 210, 60), 2.0, .26), ("ritual", (140, 90, 220), 1.6, .14), ("pit", (110, 200, 150), 3.0, .55)],
        floors={"bone": (TF + "tf_bone_dirt", .92), "earth": (TF + "tf_scourge_earth", .98), "ritual": (TF + "tf_ritual_floor", 1.0), "pit": (TF + "tf_plague_slime", .80), "plague": (TF + "tf_plague_ground", .84)}, walls={"wall": (TF + "tf_ossuary_wall", .60)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.60, 0.54), deep_dark=0.40, foam_col=(170, 190, 150)),
        bosses=[(45, 17, "Scourge Abomination"), (11, 41, "Ghoulmaster Krag"), (79, 31, "Plaguemaster Orvyn")], final="Scourge Abomination", chests=[(38, 5), (52, 5), (5, 45), (85, 35), (13, 66)],
        dressing=[*[("ud_dig_scaffold", x, y, 6, "wall") for x, y in ((33, 53), (57, 53), (29, 40), (61, 40), (31, 27), (59, 27))], *[("bbc_chains", x, y, 4, "wall") for x, y in ((36, 46), (54, 46), (36, 33), (54, 33))], ("na_cable_winch", 41, 57, 4, "core"), ("na_cable_winch", 49, 26, 4, "core"), ("rf_sacrificial_altar", 45, 8, 5, "core"), ("bbc_rune_pillar", 38, 21, 5, "core"), ("bbc_rune_pillar", 52, 21, 5, "core"),
                  ("vot_beast_ribcage", 8, 38, 6, "core"), ("uc_operating_table", 76, 28, 4, "core"), ("uc_alchemy_table", 82, 27, 3, "core"), ("dw_map_table", 41, 44, 3, "core")],
        bits=[("den_leg_bones", 1), ("pl_skull_pile", 1)], effects=dict(**_AIR, particles=dict(_DUST, sprites=["p_spore_fel"], fall=-1))),
    HOLLOW: dict(
        seed=104, slug="serenas_hollow", size=(84, 78), region="Northern Barrens", baked="assets/tiles/serenas_hollow/baked", door=(42, 77), start=(42, 71), desc="A harpy roost at the head of a winding cliff gorge, thick with old nests.",
        rooms={"The Hollow Mouth": room(lobes((42, 70, 14, 7)), "sand", edge=[("vot_beast_ribcage", 4), ("den_leg_bones", 2), ("sn_dead_shrub", 3)]), "The Lower Nests": room(lobes((66, 58, 13, 9)), "nest", edge=[("nb_harpy_eyrie", 4), ("den_eggshell_pile", 2), ("st_harpy_nest", 4)]), "The Feather Ledge": room(lobes((12, 34, 10, 11)), "nest", edge=[("nb_feather_charms", 5), ("nb_harpy_eyrie", 4), ("wt_harpy_nest", 3)]),
               "Skreeva's Perch": room(lobes((69, 33, 12, 9)), "rock", edge=[("nb_harpy_totem", 6), ("nb_harpy_eyrie", 4), ("nb_guano_ledge", 4)]), "The Roost": room(lobes((42, 14, 27, 11), (22, 19, 10, 8)), "nest", edge=[("nb_harpy_eyrie", 5), ("wt_harpy_nest", 4), ("nb_harpy_totem", 7), ("st_harpy_nest", 5)])},
        links=[([(42, 66), (32, 56)], 10, "sand"), ([(34, 58), (56, 59)], 7, "sand"), ([(31, 58), (20, 46), (18, 32), (28, 22)], 8, "sand"), ([(32, 56), (44, 42), (46, 24)], 10, "sand"), ([(16, 38), (12, 36)], 8, "sand"), ([(46, 38), (62, 34)], 7, "rock"), ([(68, 28), (58, 18)], 7, "rock")],
        floors={"sand": (ST + "st_camp_earth", .80), "nest": ("serenas_hollow/materials/floor_nest", .80), "rock": (ST + "st_pumice_gravel", .66)}, walls={"wall": ("serenas_hollow/materials/wall", .66)}, cfg=dict(ao=0.34, lip_col=(0.80, 0.56, 0.40), deep_dark=0.44, foam_col=(200, 180, 160)),
        bosses=[(42, 14, "Harpy Matriarch"), (69, 33, "Windcaller Skreeva")], final="Harpy Matriarch", chests=[(72, 60), (7, 32), (18, 17), (64, 9)],
        dressing=[("nb_cart", 58, 9, 6, "core"), ("den_nest_mound", 42, 8, 7, "core"), ("nb_guano_needle", 33, 44, 9, "wall"), ("nb_guano_needle", 28, 36, 8, "wall"), ("nb_eagle_perch", 40, 46, 6, "core"), ("vot_beast_ribcage", 28, 53, 4, "core"), ("nb_feather_charms", 50, 26, 6, "core"), ("vot_crate_stack", 54, 11, 3, "core"), ("skull_pile", 30, 17, 2, "core"), ("vot_broken_cart", 37, 68, 3, "core")],
        bits=[("den_leg_bones", 1), ("den_eggshell_pile", 1)], effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.16}, light={"layer": "light_crystal_cave", "strength": 0.06, "breathe": 0.3}, particles=dict(_DUST, wind=3))),
    AZURELODE: dict(
        seed=105, slug="azurelode_mine", size=(110, 90), region="Western Hillsbrad", baked="assets/tiles/azurelode_mine/baked", door=(55, 86), start=(55, 82), desc="A silver mine that cut too deep and struck water: the lower workings are islands of spoil in a standing sump, worked now by kobolds.",
        rooms={"_under_sump": room(lobes((55, 38, 44, 27)), "sump", **_quiet), "The Adit": room(lobes((55, 82, 14, 6)), "gravel", edge=[("vot_crate_stack", 3), ("rf_supply_crates", 3), ("gob_ore_cart", 4)]), "The Haulage Drift": room(poly((14, 58), (24, 62), (40, 67), (55, 68), (70, 67), (86, 62), (96, 57), (98, 66), (84, 73), (62, 77), (48, 77), (26, 73), (12, 66)), "gravel", edge=[]),
               "Spoil Island": room(lobes((55, 47, 13, 8)), "spoil", edge=[("gob_ore_pile", 3), ("rf_supply_crates", 3)]), "The Pump House": room(lobes((29, 37, 13, 9)), "iron", edge=[("gob_pipe_tangle", 4), ("gob_oil_drums", 3), ("uc_pipe_cluster", 4)]), "The Silver Face": room(lobes((56, 17, 17, 9)), "silver", edge=[("rf_tool_rack", 4), ("gob_ore_cart", 4), ("ud_crystal_float", 4)]), "_heap": room(lobes((79, 31, 8, 6)), "spoil", **_quiet),
               "The Kobold Warren": room(lobes((99, 40, 10, 14)), "gravel", edge=[("rf_trogg_tent", 4), ("den_campfire_ashes", 2), ("gob_ore_pile", 3)]), "The Drowned Stope": room(lobes((10, 42, 9, 12)), "gravel", edge=[("den_stalagmites", 4), ("den_rock_rubble", 3), ("gob_mine_frame", 5)])},
        links=[([(55, 78), (55, 72)], 9, "gravel"), ([(55, 68), (55, 52)], 6, "wade"), ([(45, 44), (38, 40)], 6, "wade"), ([(55, 42), (56, 24)], 6, "wade"), ([(65, 43), (76, 34)], 6, "wade"), ([(84, 32), (94, 37)], 6, "wade"), ([(20, 38), (14, 41)], 6, "wade"), ([(16, 60), (11, 50)], 7, "gravel"), ([(93, 60), (99, 50)], 7, "gravel")],
        areas={"The Sump": (11, 11, 99, 65)}, solid_floors=("sump",), glows=[("silver", (150, 180, 255), 2.4, .24), ("sump", (60, 150, 150), 2.0, .12)],
        floors={"sump": (VC + "den_water_deep", .92), "wade": (VC + "den_water_shallow", 1.35), "gravel": ("boulder_lode_mine/materials/floor", .80), "spoil": ("gallery_zero/ground/gz_dig_gravel", .96), "iron": ("sky/ground/ab_iron_plates", 1.05), "silver": ("boulder_lode_mine/materials/floor_crystal", .90)}, walls={"wall": ("boulder_lode_mine/materials/wall", .66)}, cfg=dict(ao=0.42, lip_col=(0.56, 0.60, 0.62), deep_dark=0.40, foam_col=(150, 200, 190)),
        bosses=[(56, 18, "Overseer Ashlan Silvervein"), (30, 39, "Grimewick the Drowned"), (10, 43, "Deepmuck")], final="Overseer Ashlan Silvervein", chests=[(60, 49), (102, 36), (7, 36), (66, 14)],
        dressing=[("gob_mine_frame", 55, 76, 9, False), ("gob_steam_drill", 48, 13, 6, "core"), ("gob_boiler_tank", 26, 32, 8, "core"), ("gob_pipe_tangle", 34, 33, 5, "core"), ("gob_pipe_tangle", 41, 34, 4, "core"), ("gob_pipe_tangle", 40, 28, 4, "wall"), ("gob_cargo_crane", 47, 44, 7, "core"), ("gob_claim_marker", 40, 70, 5, "core"), *_rows("den_torch", 4, ((48, 80), (62, 80), (34, 66), (76, 66))), *_rows("gob_ore_cart", 4, ((44, 72), (68, 73), (24, 67))), ("gob_mine_frame", 30, 26, 6, "wall"), ("gob_wrecked_harvester", 74, 50, 6, "wall"), ("vot_broken_cart", 40, 54, 4, "wall"), ("gob_scrap_heap", 80, 30, 4, "core"), ("rf_trogg_totem", 99, 34, 5, "core")],
        bits=[("den_rock_rubble", 1)], effects=dict(**_AIR, particles=_DUST)),
    DEEPS: dict(
        seed=106, slug="drywhisker_deeps", size=(150, 160), region="Arathi Central", baked="assets/tiles/drywhisker_deeps/baked", door=(76, 154), start=(76, 149), desc="A kobold working dug four levels into the gorge wall, the bottom one below the waterline and filling.",
        rooms={"_mouth": room(lobes((76, 149, 11, 6)), "dirt", **_quiet), "The First Gallery": room(lobes((46, 132, 34, 11), (100, 132, 36, 12)), "dirt", edge=[("rf_ore_cart", 4), ("rf_tool_rack", 4), ("den_torch", 4), ("rf_trogg_tent", 5), ("rf_supply_crates", 3)]), "The Second Gallery": room(lobes((52, 98, 34, 11), (106, 100, 32, 12)), "board", edge=[("rf_ore_cart", 4), ("gob_mine_frame", 6), ("rf_supply_crates", 3), ("rf_trogg_nest", 4), ("den_torch", 4)]),
               "The Third Gallery": room(lobes((44, 64, 32, 12), (98, 66, 32, 12)), "wet", edge=[("den_egg_cluster", 4), ("den_glow_mushrooms", 3), ("rf_trogg_nest", 4), ("den_stalagmites", 5)]), "The Sump": room(lobes((78, 24, 44, 17), (30, 28, 18, 12)), "silt", edge=[("grotto_barnacle_pillar", 6), ("den_stalagmites", 5), ("rf_void_crystals", 4), ("grotto_kelp_stalks", 4)]), "_water": room(lobes((78, 24, 26, 9)), "water", **_quiet), "_shoal": room(lobes((78, 24, 15, 5)), "silt", **_quiet), "_spit": room(rect(75, 26, 81, 40), "silt", **_quiet),
               **{f"_st{i}": room(lobes((x, y, 8, 6)), ("dirt", "dirt", "dirt", "board", "board", "wet", "wet", "silt")[i], **_quiet) for i, (x, y) in enumerate(_stopes)}},
        links=[([(76, 154), (76, 138)], 9, "dirt"), ([(126, 128), (138, 116), (126, 104)], 8, "dirt"), ([(26, 95), (14, 82), (24, 68)], 8, "board"), ([(120, 62), (134, 46), (108, 30)], 8, "wet"), ([(16, 134), (6, 116), (8, 84), (6, 56), (18, 32)], 5, "dirt"), ([(26, 126), (20, 120)], 6, "dirt"), ([(60, 138), (64, 148)], 6, "dirt"), ([(120, 138), (128, 146)], 6, "dirt"), ([(48, 104), (46, 112)], 6, "board"), ([(116, 94), (122, 88)], 6, "board"), ([(28, 58), (20, 50)], 6, "wet"), ([(66, 70), (72, 78)], 6, "wet"), ([(110, 16), (120, 8)], 6, "silt"), ([(78, 38), (78, 26)], 7, "silt")],
        areas={"The Ventilation Shaft": (0, 30, 18, 134)}, solid_floors=("water",), glows=[("water", (70, 180, 180), 2.6, .24), ("wet", (110, 160, 200), 1.4, .06)],
        floors={"dirt": ("gallery_zero/ground/gz_dig_mud", .96), "board": ("gallery_zero/ground/gz_dig_boards", .80), "wet": (SM + "gro_cave_floor_a", .92), "silt": (SM + "bfd_cave_floor_a", .98), "water": (VC + "den_water_deep", 1.05)}, walls={"wall": ("gallery_zero/ground/gz_shored_rock", .58)}, cfg=dict(ao=0.42, lip_col=(0.66, 0.54, 0.42), deep_dark=0.40, foam_col=(150, 200, 190)),
        bosses=[(104, 134, "Grubbis Tallow"), (110, 101, "Overseer Ratch"), (40, 63, "The Pick-Mother"), (78, 23, "What They Dug Into")], final="What They Dug Into", chests=_stopes,
        dressing=[("dm_candelabrum", 104, 128, 8, "core"), *_rows("sm_candelabra", 3, [_at(104, 130, 14, 7, d) for d in (150, 180, 210, 240, 300, 330, 0, 30)]), *_rows("rf_trogg_totem", 6, ((88, 126), (120, 126))), ("gob_steam_drill", 96, 94, 6, "core"), ("rf_trogg_tent", 118, 96, 7, "core"), ("gob_dynamite_crate", 124, 100, 3, "core"), *_rows("gob_rail_stack", 3, ((40, 98), (62, 99), (82, 99)), False), *_rows("rf_ore_cart", 5, ((50, 95), (74, 96))), ("den_nest_mound", 40, 57, 8, "core"), *_rows("den_egg_cluster", 5, ((30, 60), (50, 60), (32, 68), (49, 68))),
                  ("den_spring_pool", 98, 64, 7, "core"), ("grotto_serpent_skeleton", 78, 20, 9, "core"), ("gob_wrecked_harvester", 58, 24, 7, "wall"), ("vot_broken_cart", 98, 24, 4, "wall"), *_rows("gob_mine_frame", 7, ((76, 146), (132, 118), (18, 84), (130, 50)), False), *_rows("grotto_tide_pool", 4, ((30, 28), (110, 32)))],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)], effects=dict(**_AIR, particles=_DUST),
        packs=_pack(37, (68, 136, (_DK, _DK, _GA)), (40, 130, (_DK, _GA, _DK)), (24, 134, (_GA, _DK, _DK))) + _pack(38, (88, 136, (_GA, _DK, _DK, _GE)), (134, 116, (_GA, _DK, _GE)), (72, 98, (_GA, _DK, _DK)), (40, 94, (_GE, _DK, _DK))) + _pack(39, (92, 104, (_GA, _DK, _DK, _GE)), (52, 104, (_DK, _GA, _DK)), (18, 80, (_GA, _GE, _DK)), (60, 64, (_GA, _DK, _DK)), (76, 72, (_GE, _DK, _GA))) +
              _pack(40, (92, 68, (_GA, _DK, _DK, _GE)), (130, 48, (_GA, _GE, _DK)), (112, 24, ("Brine-Choked Digger", "Brine-Choked Digger", "Deep Seep")), (42, 24, ("Brine-Choked Digger", "Deep Seep", "Brine-Choked Digger")))),
    GULLET: dict(
        seed=107, slug="survivors_cave", size=(90, 80), region="Narache", baked="assets/tiles/mulgore/baked_survivors_cave", door=(45, 77), start=(45, 73), desc="A cave in the mountains under Red Cloud Mesa, warm from a fire that never goes out. Five people live here, and they've been expecting company for three years.",
        rooms={"The Throat": room(poly((39, 78), (37, 66), (40, 56), (39, 46), (52, 46), (51, 56), (54, 66), (52, 78)), "red", edge=[]), "The Hearth": room(lobes((45, 41, 17, 11), (36, 36, 8, 7)), "ash", edge=[("na_clothes_nest", 2), ("na_wired_drum", 3), ("na_dry_trough", 3)]), "Ruth's Wall": room(poly((5, 31), (18, 28), (26, 33), (27, 43), (18, 48), (7, 46)), "clay", edge=[("na_tally_wall", 5), ("na_tally_wall", 5), ("na_register_stone", 3)]),
               "Noor's Ward": room(lobes((74, 46, 12, 9), (80, 40, 6, 6)), "clay", edge=[("na_clothes_nest", 2), ("na_covered_body", 2), ("na_nurse_rock", 3)]), "The Chapel": room(poly((14, 8), (30, 8), (33, 16), (29, 24), (15, 24), (11, 16)), "clay", edge=[("na_chained_log", 2), ("na_candle_ring", 3), ("na_bundle_sapling", 4)]), "The Larder": room(lobes((47, 11, 11, 8)), "bone", edge=[("na_sorted_bones", 3), ("na_great_hook", 5), ("na_sorted_bones", 3)]),
               "_joel": room(lobes((61, 64, 8, 6)), "red", **_quiet), "The Edge": room(poly((56, 36), (64, 24), (72, 14), (80, 5), (87, 2), (88, 9), (80, 16), (74, 24), (66, 34), (60, 40)), "red", edge=[])},
        links=[([(32, 40), (22, 39)], 7, "red"), ([(58, 43), (68, 45)], 7, "red"), ([(32, 34), (24, 20)], 6, "red"), ([(46, 32), (47, 16)], 5, "red"), ([(50, 64), (58, 64)], 6, "red"), ([(56, 38), (62, 32)], 6, "red")],
        glows=[("ash", (255, 130, 60), 2.0, .16)],
        floors={"red": (MU + "mu_red_mud", .84), "ash": (MU + "na_pit_ash", 1.1), "clay": (MU + "mu_camp_earth", .88), "bone": (MU + "mu_burial_earth", .80)}, walls={"wall": (MU + "mu_red_cliff", .46)}, cfg=dict(ao=0.42, lip_col=(0.70, 0.44, 0.34), deep_dark=0.38, foam_col=(190, 150, 130)),
        bosses=[], final=None, chests=[],
        dressing=[("cs_mismatched_chairs", 45, 42, 8, "core"), ("na_bundle_tree", 40, 66, 4, "core"), ("na_bundle_tree", 51, 60, 4, "core"), ("na_old_backpack", 58, 65, 2, "core"), ("na_clothes_nest", 63, 60, 2, "core"), ("na_abandoned_goods", 52, 70, 3, "core"), ("na_bone_altar", 21, 12, 3, "core"), ("na_covered_body", 51, 14, 2, "core"), ("na_scratched_map", 66, 26, 3, "core"), ("na_scratched_map", 80, 10, 3, "core"), ("na_rope_cart", 70, 20, 3, "core"), ("na_old_well", 33, 44, 4, "core"), ("mu_qb_chopping_stump", 41, 9, 3, "core")],
        bits=[("den_leg_bones", 1)], effects=dict(**_AIR, particles=dict(_DUST, sprites=["p_mote_holy"], fall=-2))),
    VENTURE: dict(
        seed=108, slug="venture_mine", size=(84, 70), region="Western Mulgore", baked="assets/tiles/mulgore/baked_venture_mine", door=(40, 68), start=(40, 64), desc="A goblin mine in the western mountains, barricaded from the inside. It's warm, and well lit, and nobody in it has been hurt in three years.",
        rooms={"The Adit": room(rect(33, 52, 48, 68, 2), "gravel", edge=[]), "The Goblin Hall": room(poly((22, 38), (30, 33), (50, 33), (58, 38), (58, 49), (50, 54), (30, 54), (22, 49)), "board", edge=[("wm_bunks", 3), ("gob_oil_drums", 3), ("rf_supply_crates", 3), ("wm_dig_tent", 4)]), "Gazzik's Office": room(rect(60, 31, 78, 47, 2), "plank", edge=[("gob_strongbox_safe", 3), ("cs_note_board", 4), ("bs_crate_stack", 3)]),
               "The Miners' Gallery": room(poly((4, 18), (14, 16), (24, 20), (26, 30), (18, 36), (6, 34)), "gravel", edge=[("wm_bunks", 3), ("wm_miners_corner", 4), ("na_old_backpack", 2)]), "The Deep Face": room(lobes((45, 11, 17, 8)), "ore", edge=[("wm_ore_cart", 3), ("wm_spoil_heap", 3), ("wm_dig_scaffold", 5)]), "_stub": room(poly((56, 10), (72, 14), (78, 20), (72, 24), (60, 18)), "ore", **_quiet)},
        links=[([(40, 56), (40, 48)], 9, "gravel"), ([(54, 42), (64, 40)], 7, "board"), ([(28, 38), (18, 28)], 7, "gravel"), ([(43, 38), (44, 14)], 8, "gravel")],
        glows=[("ore", (170, 90, 220), 1.6, .10)],
        floors={"gravel": (MU + "mu_granite", .62), "board": ("gallery_zero/ground/gz_dig_boards", .92), "plank": (MU + "na_ledge_planks", .84), "ore": (MU + "mu_burial_earth", .86)}, walls={"wall": (MU + "mu_granite_cliff", .48)}, cfg=dict(ao=0.42, lip_col=(0.66, 0.54, 0.46), deep_dark=0.38, foam_col=(190, 150, 130)),
        bosses=[], final=None, chests=[],
        dressing=[*_rows("gob_mine_frame", 7, ((40, 60), (43, 28), (22, 33)), False), *_rows("bs_hanging_lantern", 3, ((35, 58), (46, 58), (40, 31), (48, 24)), "wall"), ("wm_gazziks_desk", 69, 36, 4, "core"), ("bs_armchair", 73, 40, 3, "core"), ("gob_scrap_fence", 35, 65, 4, "core"), ("vot_crate_stack", 46, 64, 3, "core"), ("wm_scrap_shack", 51, 48, 6, "core"), ("na_barrel_brazier", 38, 42, 4, "core"), ("bs_mess_table", 45, 47, 4, "core"), ("bs_mess_table", 33, 48, 4, "core"), ("wm_ore_cart", 40, 21, 4, "core"),
                  ("wm_iron_door", 45, 6, 6, "core"), ("bs_armchair", 45, 9, 3, "core"), ("wm_drill_rig", 54, 13, 6, "core"), ("wm_ore_cart", 68, 17, 3, "core"), ("na_barrel_brazier", 12, 28, 3, "core"), ("bs_barrel_cluster", 9, 32, 3, "core")],
        bits=[("den_rock_rubble", 1)], effects=dict(**_AIR, particles=_DUST)),
}
KIT = CaveKit("last_caves", PLANS)
BOSSES = KIT.BOSSES


def generate(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for n in PLANS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
