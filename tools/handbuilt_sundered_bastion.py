"""
Hand-built THE SUNDERED BASTION, levels 39-43: the Veyrward March's dungeon, two wings, filling Caelora's 40-42 gap
(Kyle, 17 Dec 2026: "Gap first", "The fallen bastion", "Two wings").

The canon: the wall's south bastion broke off when the Veyr took its undercroft, and dropped a hand's width below the
rest of the wall. Ysolde's people took the Undercroft back (the March's story cave, 38-39) and stand on the bastion
again, but not in its keep. When the bastion broke, its own garrison was sealed inside, and they've held the keep all
season against everyone, Veyr and Wardenrise alike, sure that Ysolde left them to die. Underneath, in the footings,
is why it broke: the Ascendancy's engineers cut them, to drop the bastion before the Veyr could use it, and never
told the wall.

THE SUNDERED BASTION: THE KEEP (160x130, 39-41), in at the bastion's north end
    the Gatehouse ............. 1 Sergeant-at-Arms Brunn Halloway      holds the gate against the wall it belongs to
    the Bailey ................ the yard, split by the Sundering, crossed only by the Span
    the Kennels, the Stores ... 2 Quartermaster Wynne Harrow           has rationed a garrison for a season
    the Chapel Tower .......... Brother Anselm Croy (heroic only)      keeps the infirmary nobody leaves
    the Great Hall
    the Broken Tower .......... 3 Skyreaver Talvesh                    a Veyr war-chief who came in with the fall
    the Solar ................. 4 Castellan Odo Brevard                the bastion's commander, who won't surrender
                                then the fast exit, east, out onto the bastion
THE SUNDERED BASTION: THE FOOTINGS (150x150, 41-43), in by the stair at the bastion's middle
    the Stair Foot -> the Sappers' Gallery
                                1 Chief Sapper Maudie Renn             still cutting
    the Cistern ............... 2 The Cistern Keeper                   what the flooded cistern woke
    the Brink ................. the ledge along the open crack; the Windward Ledge beyond it
                                The Wind in the Crack (heroic only)
    the Keystone Vault ........ 3 The Cracked Keystone                 the bastion's own anchor stone, split and angry
    the Demolition Works ...... 4 Engineer-Commander Lysander Quell    who gave the order
                                then the fast exit, east, out past the crack

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the keep's been torn in half, and the halves don't line up any more. The carpet
stops at the edge and carries on eight paces to the left. Underneath, half the piers that held it up are standing over open sky.

HARD CONTRACTS (world/portal_manager.py)
  the Keep's DOOR (80,0) <-> the March (139,150); the Keep's FAST_EXIT (159,118) -> the March
  the Footings' DOOR (75,0) <-> the March (131,178); the Footings' FAST_EXIT (149,128) -> the March
The wings are separate runs: no portal joins them.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Sundered Bastion"
KEEP = "The Sundered Bastion: The Keep"
FOOTINGS = "The Sundered Bastion: The Footings"
FLOORS = (KEEP, FOOTINGS)
REGION = "The Veyrward March"
SLUG = {KEEP: "sundered_keep", FOOTINGS: "sundered_footings"}
BAKED = {KEEP: "assets/tiles/sky/baked_sundered_keep", FOOTINGS: "assets/tiles/sky/baked_sundered_footings"}
DESC = {
    KEEP: "The south bastion's keep, sealed since the bastion broke off the wall. A crack runs right through it, and the "
          "garrison that was shut in with it has held it all season against everyone who came.",
    FOOTINGS: "The footings the whole bastion stands on: great square piers, a flooded cistern, and the vault where its "
              "anchor stone sits. The stone is split, and the piers on the east side are cut clean through.",
}

DOOR = {KEEP: (80, 0), FOOTINGS: (75, 0)}
FAST_EXIT = {KEEP: (159, 118), FOOTINGS: (149, 128)}

EFFECTS = {
    KEEP: dict(shade={"layer": "shade_cave_vignette", "strength": 0.22},
               light={"layer": "light_crystal_cave", "strength": 0.08, "breathe": 0.2},
               particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 1, "sway": 4,
                          "spin": 0}),
    FOOTINGS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
                   light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.3},
                   particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 2, "wind": 2,
                              "sway": 3, "spin": 0}),
}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


_GARRISON = [("dh_weapon_rack", 4), ("sm_supply_crates", 4), ("crate_stack", 4), ("dh_barrels", 4)]
_SAP = [("st_powder_kegs", 4), ("gob_dynamite_crate", 3), ("na_tool_table", 4), ("gob_explosive_barrels", 4)]
PLANS = {
    KEEP: dict(
        seed=1391, size=(160, 130), door=DOOR[KEEP], start=(80, 5), more_doors=[FAST_EXIT[KEEP]], levels=(39, 41),
        rooms={"_under_sky": room(poly((1, 52), (24, 60), (40, 56), (58, 64), (78, 58), (98, 66), (118, 58), (136, 64), (158, 54), (158, 74), (138, 80), (116, 74), (98, 82), (76, 74), (56, 80), (38, 72), (22, 78), (1, 70)), "sky", **_quiet), "The Gatehouse": room(rect(60, 3, 100, 22, 3), "stone", edge=_GARRISON), "The Bailey": room(poly((34, 28), (126, 28), (130, 32), (130, 57), (118, 55), (98, 63), (78, 55), (58, 61), (40, 53), (30, 56), (30, 32)), "yard", edge=[]),
               "The Kennels": room(poly((3, 28), (24, 28), (26, 32), (26, 56), (14, 53), (3, 50)), "yard", edge=[]), "The Stores": room(poly((3, 74), (20, 80), (34, 76), (36, 80), (36, 104), (3, 104)), "boards", edge=_GARRISON + [("mail_sacks", 3), ("goods_table", 4)]), "The Chapel Tower": room(poly((138, 12), (150, 12), (157, 19), (157, 37), (150, 44), (138, 44), (133, 38), (133, 18)), "stone", edge=[]),
               "The Great Hall": room(poly((44, 80), (56, 83), (76, 77), (98, 85), (116, 77), (120, 80), (120, 106), (44, 106)), "stone", edge=[]), "The Broken Tower": room(poly((128, 82), (138, 83), (156, 77), (156, 98), (150, 105), (134, 105), (126, 98)), "stone", edge=[("tiragarde_rubble_pile", 4), ("tiragarde_rubble_beam", 4), ("bbc_rubble", 4)]), "The Solar": room(rect(54, 113, 106, 127, 3), "boards", edge=[]),
               "_run1": room(rect(77, 4, 83, 58, 0), "carpet", **_quiet), "_run2": room(rect(69, 78, 75, 122, 0), "carpet", **_quiet), "_hall2": room(rect(56, 92, 110, 96, 0), "carpet", **_quiet),
               "_c1": room(rect(8, 112, 19, 120, 2), "boards", **_quiet), "_c2": room(rect(126, 112, 136, 114, 0), "stone", **_quiet), "_c3": room(rect(110, 4, 121, 13, 2), "stone", **_quiet)},
        links=[([(80, 3), (80, 0)], 7, "stone"), ([(80, 18), (80, 32)], 11, "stone"), ([(32, 42), (22, 42)], 9, "yard"), ([(14, 50), (14, 80)], 8, "span"), ([(32, 92), (48, 92)], 9, "stone"), ([(80, 54), (73, 82)], 9, "span"), ([(126, 34), (138, 30)], 9, "stone"), ([(116, 94), (130, 94)], 9, "stone"), ([(124, 52), (134, 86)], 8, "span"), ([(74, 104), (74, 116)], 11, "stone"), ([(102, 119), (159, 118)], 7, "stone"), ([(12, 100), (13, 114)], 5, "boards"), ([(131, 118), (131, 112)], 5, "stone"), ([(96, 10), (114, 9)], 5, "stone")],
        solid_floors=("sky",), glows=[("sky", (160, 195, 255), 2.4, .22)],
        floors={"sky": (SK + "sk_cloud_shadow", .88), "stone": ("deadwind/ground/dw_forsaken_path", 1.30), "yard": (CG + "garrison_yard", .72), "boards": (CG + "library_wood", .78), "carpet": ("frontier_town/interiors/floor_carpet_red", .74), "span": (CG + "platform_planks", .78)}, walls={"wall": (CG + "wall_ivory_brick", .46)}, cfg=dict(ao=0.40, lip_col=(0.72, 0.66, 0.56), deep_dark=0.40, foam_col=(180, 190, 215)),
        bosses=[(80, 12, "Sergeant-at-Arms Brunn Halloway"), (20, 92, "Quartermaster Wynne Harrow"), (142, 92, "Skyreaver Talvesh"), (80, 120, "Castellan Odo Brevard")], heroic_bosses=[(145, 30, "Brother Anselm Croy")], final="Castellan Odo Brevard", chests=[(13, 116), (131, 113), (116, 8)],
        dressing=[("ab_lance_rack", 68, 7, 5, "core"), ("uf_shield_rack", 92, 7, 5, "core"), ("tiragarde_scaffold", 40, 36, 7, "core"), ("dh_camp_hearth", 58, 44, 6, "core"), ("dh_camp_hearth", 104, 44, 6, "core"), *_rows("ab_knight_statue", 7, (70, 90), (36, 50)), ("sm_weapon_rack", 52, 34, 4, "core"), ("ab_war_table", 112, 36, 5, "core"), ("dh_training_dummy", 46, 50, 5, "core"), ("dh_training_dummy", 118, 48, 5, "core"), *_rows("hg_kennel", 5, (7, 19), (33,)), ("kennel_cage_worg", 7, 45, 4, "core"), ("kennel_cage_worg", 20, 48, 4, "core"),
                  ("sm_altar", 145, 19, 6, "core"), *_rows("wm_bunks", 5, (138, 152), (27, 35)), ("sm_saint_statue", 138, 18, 6, "core"), *_rows("ab_banquet_table", 6, (60, 88, 102), (90, 101)), ("uc_royal_banner", 48, 88, 6, "core"), ("uc_royal_banner", 116, 88, 6, "core"), ("vy_talon_arch", 141, 85, 7, "core"), ("vy_rune_pillar_broken", 150, 96, 6, "core"), ("na_torn_banner", 131, 100, 5, "core"), ("hg_throne", 80, 116, 6, "core"), ("hg_war_table", 64, 119, 5, "core"), ("sm_bookshelf", 96, 116, 6, "core"), ("sm_candelabra", 72, 116, 5, "core"), ("sm_candelabra", 88, 116, 5, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("tiragarde_rubble_pile", 48, 70, 4), ("ab_knight_statue", 108, 72, 6), ("sm_pew", 64, 72, 4), ("dw_floating_rock", 148, 66, 5), ("cs_floating_chunk", 30, 70, 6), ("cs_floating_chunk", 92, 74, 5))]]),
    FOOTINGS: dict(
        seed=1411, size=(150, 150), door=DOOR[FOOTINGS], start=(75, 5), more_doors=[FAST_EXIT[FOOTINGS]], levels=(41, 43),
        rooms={"_under_sky": room(poly((104, 44), (148, 40), (148, 118), (122, 112), (108, 104), (112, 90), (104, 76), (110, 60)), "sky", **_quiet), "The Stair Foot": room(rect(58, 3, 92, 19, 3), "flags", edge=_SAP), "The Sappers' Gallery": room(rect(8, 23, 138, 49, 3), "earth", edge=[]), "The Cistern": room(rect(5, 57, 51, 103, 5), "wet", edge=[]), "The Keystone Vault": room(poly((68, 58), (86, 58), (100, 70), (100, 90), (86, 102), (68, 102), (56, 90), (56, 70)), "stone", edge=[]),
               "The Brink": room(poly((106, 54), (118, 54), (116, 66), (120, 78), (116, 90), (118, 108), (106, 108), (104, 90), (106, 78), (104, 66)), "stone", edge=[]), "The Windward Ledge": room(lobes((134, 80, 11, 9)), "stone", edge=[]), "The Demolition Works": room(rect(22, 112, 132, 144, 4), "earth", edge=_SAP), "_cist": room(rect(15, 67, 41, 93, 3), "water", **_quiet), "_cw": room(rect(24, 63, 31, 97, 0), "wet", **_quiet), "_cc": room(rect(20, 74, 36, 86, 2), "wet", **_quiet), "_key": room(lobes((78, 80, 10, 8)), "rift", **_quiet),
               "_c1": room(rect(3, 112, 12, 120, 1), "wet", **_quiet), "_c2": room(rect(139, 28, 147, 35, 0), "earth", **_quiet), "_c3": room(rect(136, 134, 146, 143, 1), "earth", **_quiet)},
        links=[([(75, 3), (75, 0)], 7, "flags"), ([(75, 16), (75, 27)], 11, "flags"), ([(28, 45), (28, 62)], 10, "wet"), ([(111, 45), (111, 58)], 9, "stone"), ([(48, 80), (60, 80)], 9, "stone"), ([(108, 80), (96, 80)], 9, "stone"), ([(77, 98), (77, 116)], 11, "stone"), ([(30, 100), (34, 116)], 8, "wet"), ([(111, 104), (111, 116)], 9, "stone"), ([(116, 80), (128, 80)], 7, "span"), ([(128, 128), (149, 128)], 7, "earth"), ([(8, 98), (7, 116)], 5, "wet"), ([(134, 32), (142, 32)], 5, "earth"), ([(128, 138), (140, 138)], 5, "earth")],
        solid_floors=("sky", "water", "rift"), glows=[("sky", (160, 195, 255), 3.0, .26), ("rift", (120, 160, 255), 4.0, .42), ("water", (90, 170, 200), 2.0, .18)],
        floors={"sky": (SK + "sk_cloud_shadow", .88), "flags": (CG + "cellar_flags", .82), "earth": ("deadwind/ground/dw_gorge_floor", 1.15), "wet": (CG + "wet_stone", .80), "stone": (CG + "vault_floor", .80), "water": (CG + "wellstone_dim", .56), "rift": (SK + "ae_gravity_well", 1.2), "span": (CG + "platform_planks", .78)}, walls={"wall": (CG + "wall_cellar", .56)}, cfg=dict(ao=0.42, lip_col=(0.66, 0.62, 0.56), deep_dark=0.40, foam_col=(180, 200, 225)),
        bosses=[(75, 37, "Chief Sapper Maudie Renn"), (28, 80, "The Cistern Keeper"), (78, 94, "The Cracked Keystone"), (77, 130, "Engineer-Commander Lysander Quell")], heroic_bosses=[(135, 80, "The Wind in the Crack")], final="Engineer-Commander Lysander Quell", chests=[(7, 116), (143, 31), (141, 138)],
        dressing=[*_rows("kh_quarry_blocks", 7, (20, 36, 52, 98, 114, 130), (31, 45)), *_rows("kh_quarry_blocks", 7, (40, 60, 94, 114), (120, 138)), ("na_scaffold_tower", 28, 38, 7, "core"), ("wm_dig_scaffold", 122, 38, 7, "core"), ("st_powder_kegs", 66, 45, 4, "core"), ("gob_explosive_barrels", 86, 45, 4, "core"), ("na_cable_winch", 106, 38, 5, "core"), ("cs_pump_stone", 11, 63, 6, "core"), ("uc_pipe_cluster", 44, 63, 6, "core"), ("kf_air_pump", 44, 97, 5, "core"), ("cs_valve_wheel", 11, 97, 4, "core"),
                  ("cs_wellstone_cracked", 78, 81, 13, "wall"), *_ring("cs_chain_anchor", 7, 78, 80, 18, 16, (45, 135, 225, 315)), *_ring("cracked_pillar", 6, 78, 80, 17, 17, (0, 180)), *[(n, x, y, h, "wall") for n, x, y, h in (("kh_quarry_blocks", 128, 58, 7), ("kh_quarry_blocks", 140, 66, 9), ("kh_quarry_blocks", 128, 100, 9), ("kh_quarry_blocks", 142, 106, 9), ("cs_floating_chunk", 140, 52, 6), ("dw_floating_rock", 134, 94, 5))], ("wm_broken_winch", 138, 76, 5, "core"), ("rf_fallen_pillar", 111, 98, 4, "core"), ("ff_command_table", 77, 120, 5, "core"), ("uf_blueprint_lectern", 86, 119, 5, "core"), ("na_drafting_table", 68, 119, 5, "core"), ("sn_scaffold", 50, 130, 7, "core"), ("sn_scaffold", 104, 130, 7, "core")]),
}
PACKS = {
    KEEP: [
            (39, [(47, 39, "Bastion Holdout"), (49, 41, "Holdout Crossbowman"), (46, 43, "Bastion Holdout"), (50, 45, "Holdout Crossbowman")]),
            (39, [(113, 38, "Bastion Holdout"), (115, 41, "Hungry War-Hound"), (111, 44, "Holdout Crossbowman"), (117, 45, "Hungry War-Hound"), (114, 43, "Bastion Holdout")]),
            (40, [(12, 41, "Hungry War-Hound"), (15, 41, "Hungry War-Hound"), (12, 42, "Bastion Holdout"), (17, 44, "Hungry War-Hound")]),
            (40, [(54, 94, "Bastion Holdout"), (56, 93, "Holdout Hedge-Priest"), (54, 98, "Holdout Crossbowman"), (51, 95, "Holdout Hedge-Priest")]),
            (40, [(130, 95, "Trapped Veyr Raider"), (132, 94, "Trapped Veyr Raider"), (137, 96, "Trapped Veyr Raider"), (138, 99, "Trapped Veyr Raider")]),
            (41, [(102, 94, "Bastion Holdout"), (104, 93, "Holdout Hedge-Priest"), (103, 98, "Holdout Crossbowman"), (107, 95, "Bastion Holdout")]),
    ],
    FOOTINGS: [
            (41, [(38, 36, "Ascendancy Sapper"), (42, 37, "Ascendancy Demolitionist"), (37, 40, "Ascendancy Sapper"), (43, 38, "Ascendancy Sapper")]),
            (41, [(100, 36, "Ascendancy Sapper"), (104, 37, "Ascendancy Demolitionist"), (105, 35, "Ascendancy Sapper"), (109, 37, "Ascendancy Demolitionist"), (102, 40, "Ascendancy Sapper")]),
            (42, [(22, 62, "Cistern Seep"), (26, 59, "Cistern Seep"), (34, 62, "Cistern Seep"), (30, 72, "Footing Golem")]),
            (42, [(109, 51, "Wind Shrike"), (113, 57, "Wind Shrike"), (109, 80, "Footing Golem"), (114, 84, "Wind Shrike")]),
            (42, [(62, 73, "Footing Golem"), (70, 73, "Footing Golem"), (62, 83, "Cistern Seep"), (70, 83, "Footing Golem")]),
            (43, [(40, 126, "Ascendancy Sapper"), (44, 129, "Ascendancy Demolitionist"), (40, 134, "Ascendancy Sapper"), (47, 135, "Ascendancy Demolitionist"), (49, 126, "Ascendancy Sapper")]),
            (43, [(110, 125, "Ascendancy Demolitionist"), (114, 128, "Ascendancy Sapper"), (109, 133, "Footing Golem"), (116, 134, "Ascendancy Sapper")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("sundered_bastion", PLANS)
SKIPPED = KIT.E.SKIPPED
FLOOR = PLANS
BOSSES = {}

def build_floor(name):
    zone, b = KIT.build(name)
    BOSSES.update({n: (name, x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def build_all():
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
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
