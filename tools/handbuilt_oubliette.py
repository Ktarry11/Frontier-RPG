"""
Hand-built THE OUBLIETTE, levels 52-56: the second of Aurelion's three dungeons (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). Two floors (Kyle, 17 Dec:
"make bigger dungeons multi-floor"), six bosses and one heroic-only.

The canon: the High Houses' hidden prison under the Council Ring, where the houses put whoever they want forgotten.
The scholar houses kept the Earthborn who woke on sky islands here to be "studied" (sky canon, 20 Nov 2026). An
oubliette is a pit you're dropped into and forgotten, and this one is exactly that: a cell gaol built round the mouth of
a shaft, and at the bottom of the shaft, the Forgetting. Ascendancy agents broke in from outside to free their own and
opened every cell on the way, so the place is mid-breakout. Down at the bottom, the Gnawers have chewed in from below
and found the forgotten.

THE OUBLIETTE (170x130, 52-54), in at the top by the stair beside the Council Hall
    the Receiving Hall ........ where prisoners are signed in
        1 Head Turnkey Jory Crask           keeps the keys, and the cells shut
    the Galleries ............. a walkway all the way round the open shaft, the Oubliette's mouth
    the West Block ............ a comb of cells off one spine, and the Quiet Cell at its far end (heroic only)
        Lieutenant Kessa Marrak             the Breaker-Captain's sister, holding the west block for him
    the East Block, the Breach  a comb of cells, then the hole the Ascendancy blew through the outer wall
        2 Breaker-Captain Isolf Marrak      came in to free the Ascendancy's own, and opened everything
    the Study ................. where the scholar houses "studied" what they kept
        3 Proctor Aldine Sere               the house scholar who studied the Earthborn
    the Chain Lift ............ the cage down the shaft to the floor below
THE OUBLIETTE: THE FORGETTING (170x140, 54-56), the bottom of the shaft
    the Landing -> the Sorting, where the dropped were sorted and stored
        4 The Hollow Warden                 the construct that keeps the forgotten forgotten
    -> the Pit Floor, where everything dropped down the shaft landed -> the Gnawed Warren, south-east
        5 The Bone-Sow                      a Gnawer brood-mother who found the forgotten, and fed on them
    -> back north to the Chamber of Silences
        6 Lord-Keeper Aubrec Thrane         the council's keeper of the Oubliette, who decides who's forgotten
    then the fast exit, one way, back up to the Council Ring

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: every cell looks out on the drop, so everyone in here could see
where they'd be sent. Downstairs you walk out into the one patch of light, under that same hole, on a hill of everything that was ever thrown in.

HARD CONTRACTS (world/portal_manager.py)
  the Gaol's DOOR (85,0) <-> Aurelion (115,62), beside the Council Hall; the Gaol's STAIR_DOWN (0,114) <-> the
  Forgetting's STAIR_UP (0,22); the Forgetting's FAST_EXIT (169,26) -> Aurelion
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Oubliette"
GAOL = NAME
FORGETTING = "The Oubliette: The Forgetting"
FLOORS = (GAOL, FORGETTING)
REGION = "Aurelion"
SLUG = {GAOL: "oubliette", FORGETTING: "oubliette_forgetting"}
BAKED = {GAOL: "assets/tiles/sky/baked_oubliette", FORGETTING: "assets/tiles/sky/baked_oubliette_forgetting"}
DESC = {
    GAOL: "The High Houses' gaol under the Council Ring: cells round the mouth of a shaft, and a study where the scholar "
          "houses kept what they wanted to understand. Every cell door is open now. The Ascendancy blew a hole in the "
          "outer wall to fetch its own and left the rest to run.",
    FORGETTING: "The bottom of the shaft, where the houses dropped whoever they wanted forgotten. It was a store room "
                "once, with a hall for sorting what came down. The Gnawers have since chewed in from below.",
}

DOOR = {GAOL: (85, 0)}
STAIR_DOWN = {GAOL: (0, 114)}
STAIR_UP = {FORGETTING: (0, 22)}
FAST_EXIT = {FORGETTING: (169, 26)}
EFFECTS = {
    GAOL: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
               light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.2},
               particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0, "sway": 4,
                          "spin": 0}),
    FORGETTING: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34},
                     light={"layer": "light_crystal_cave", "strength": 0.1, "breathe": 0.3},
                     particles={"sprites": ["p_dust_puff"], "count": 3, "size": 0.3, "fall": 2, "wind": 0,
                                "sway": 3, "spin": 0}),
}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_CELL = [("na_clothes_nest", 3), ("na_shackle_stake", 3)]
_YS = (34, 47, 74, 87)
#: the shaft, the same eight sides on both floors
_HOLE = ((70, 42), (100, 42), (115, 54), (115, 71), (100, 83), (70, 83), (55, 71), (55, 54))
PLANS = {
    GAOL: dict(
        seed=1552, size=(170, 130), door=DOOR[GAOL], start=(85, 5), more_doors=[STAIR_DOWN[GAOL]], levels=(52, 54),
        rooms={"The Receiving Hall": room(rect(60, 3, 110, 19, 4), "hall", edge=[("cs_scroll_crate", 4), ("ab_plate_shelves", 5), ("ae_bench", 4), ("ae_candelabra", 4)]),
               "The Galleries": room(poly((62, 27), (108, 27), (133, 46), (133, 79), (108, 97), (62, 97), (37, 79), (37, 46)), "flags", edge=[]),
               "The Quiet Cell": room(poly((4, 56), (16, 56), (22, 61), (22, 71), (16, 76), (4, 76)), "slate", edge=[]), "The Breach": room(lobes((156, 62, 13, 12), (162, 78, 7, 8), (160, 48, 8, 7)), "rubble", edge=[("ae_rubble", 5), ("di_rubble", 4), ("cs_salvaged_blocks", 5)]),
               "The Study": room(rect(58, 104, 114, 126, 4), "lab", edge=[("cs_specimen_case", 5), ("scholo_specimen_jars", 5), ("cs_scroll_crate", 4), ("sm_bookshelf", 6)]), "The Chain Lift": room(rect(4, 102, 32, 126, 4), "deck", edge=[("na_chain_heap", 3), ("az_relic_crate", 4), ("ae_deck_cargo", 5)]),
               **{f"_w{i}": room(rect(18, y, 29, y + 8, 1), "slate", **_quiet) for i, y in enumerate(_YS)}, **{f"_e{i}": room(rect(141, y, 152, y + 8, 1), "slate", **_quiet) for i, y in enumerate((22, 34, 88, 101))},
               "_c1": room(rect(124, 110, 135, 119, 2), "lab", **_quiet), "_c2": room(rect(40, 104, 50, 109, 1), "slate", **_quiet), "_c3": room(rect(156, 116, 166, 124, 2), "rubble", **_quiet), "_pit": room(poly(*_HOLE), "drop", **_quiet)},
        links=[([(85, 16), (85, 30)], 11, "hall"), *[([(26, y + 4), (47, y + 4)], 6, "flags") for y in _YS], ([(20, 66), (42, 66)], 6, "slate"), ([(144, 27), (118, 42)], 6, "flags"), ([(144, 39), (124, 48)], 6, "flags"), ([(144, 92), (122, 80)], 6, "flags"), ([(144, 105), (114, 86)], 6, "flags"), ([(130, 62), (146, 62)], 11, "rubble"), ([(85, 94), (85, 108)], 11, "flags"), ([(60, 116), (30, 114)], 9, "flags"), ([(8, 114), (0, 114)], 7, "deck"), ([(112, 115), (126, 115)], 5, "lab"), ([(45, 113), (45, 107)], 5, "slate"), ([(162, 82), (161, 118)], 5, "rubble")],
        solid_floors=("drop",), glows=[("rubble", (190, 215, 255), 2.0, .14)],
        floors={"hall": (CG + "vault_floor", .84), "flags": (CG + "cellar_flags", .80), "slate": (CG + "blue_slate", .84), "lab": (CG + "lab_tile", .62), "rubble": (CG + "paving_cracked", .66), "deck": (CG + "crystal_decking", .78), "drop": (CG + "blue_slate", .07)},
        walls={"wall": (CG + "wall_cellar", .54)}, cfg=dict(ao=0.44, lip_col=(0.62, 0.62, 0.68), deep_dark=0.40, foam_col=(36, 38, 48)),
        bosses=[(85, 12, "Head Turnkey Jory Crask"), (155, 63, "Breaker-Captain Isolf Marrak"), (85, 118, "Proctor Aldine Sere")], heroic_bosses=[(13, 67, "Lieutenant Kessa Marrak")], final="Proctor Aldine Sere", chests=[(130, 114), (45, 106), (161, 120)],
        dressing=[("cs_notetaking_desk", 76, 9, 5, "core"), ("ab_officer_chair", 94, 9, 4, "core"), ("na_tally_wall", 66, 9, 5, "core"), *_ring("cs_chain_anchor", 5, 85, 62, 36, 26, (22, 67, 112, 157, 202, 247, 292, 337)), *[("rf_prison_cage", x, y, 7, "wall") for x, y in ((72, 56), (98, 56), (85, 68), (68, 74), (103, 74))], ("ae_chain_hoist", 85, 91, 7, "core"), ("ae_chain_hoist", 46, 62, 7, "core"),
                  *[(n, 22, y + 4, 3, "core") for n, y in zip(("na_clothes_nest", "na_shackle_stake", "uc_cage_cell", "na_clothes_nest"), _YS)], *[(n, 148, y + 4, 3, "core") for n, y in zip(("na_shackle_stake", "na_clothes_nest", "na_iron_cage", "na_clothes_nest"), (22, 34, 88, 101))], ("na_tally_wall", 13, 60, 6, "core"), ("na_clothes_nest", 8, 70, 3, "core"),
                  ("ae_rubble", 141, 57, 5, "core"), ("ae_rubble", 142, 68, 4, "core"), ("ab_ore_cart", 160, 72, 4, "core"), ("ab_interrogation_chair", 85, 112, 5, "core"), ("cs_lab_bench", 72, 112, 5, "core"), ("cs_lab_bench", 98, 112, 5, "core"), ("cs_assay_table", 72, 120, 4, "core"), ("cs_scholar_desk", 98, 120, 4, "core"), ("uc_elevator", 16, 110, 9, "core"), ("na_cable_winch", 24, 119, 5, "core")]),
    FORGETTING: dict(
        seed=1553, size=(170, 140), door=STAIR_UP[FORGETTING], start=(5, 22), more_doors=[FAST_EXIT[FORGETTING]], levels=(54, 56),
        rooms={"The Landing": room(lobes((12, 22, 12, 11), (18, 34, 8, 7)), "wet", edge=[("na_chain_heap", 3), ("cs_salvaged_blocks", 4)]), "The Sorting": room(rect(30, 6, 92, 34, 3), "slate", edge=[]),
               "The Pit Floor": room(lobes((85, 72, 40, 27), (58, 82, 16, 13), (116, 82, 15, 12)), "rock", edge=[("bone_pile", 3), ("uc_bone_heap", 4), ("cs_heaved_slab", 5)]), "_lit": room(poly(*[(x, y + 10) for x, y in _HOLE]), "lit", **_quiet),
               "The Gnawed Warren": room(lobes((126, 106, 16, 11), (146, 118, 18, 14), (120, 126, 15, 10)), "slime", edge=[("cs_gnawer_burrow", 4), ("cs_mite_eggs", 4), ("cs_gnawed_crystal_boulder", 4), ("cs_gnawed_root", 5)]), "The Chamber of Silences": room(rect(112, 6, 162, 46, 7), "vault", edge=[]),
               "_c1": room(lobes((20, 56, 8, 6)), "wet", **_quiet), "_c2": room(rect(152, 58, 162, 66, 2), "vault", **_quiet), "_c3": room(lobes((36, 110, 9, 7)), "rock", **_quiet)},
        links=[([(20, 22), (34, 22)], 9, "wet"), ([(62, 30), (68, 54)], 11, "slate"), ([(112, 88), (122, 104)], 10, "slime"), ([(108, 60), (124, 42)], 11, "rock"), ([(158, 26), (169, 26)], 7, "vault"), ([(19, 36), (20, 52)], 5, "wet"), ([(148, 44), (156, 60)], 5, "vault"), ([(52, 90), (40, 106)], 6, "rock")],
        glows=[("lit", (190, 205, 245), 4.0, .22)],
        floors={"wet": (CG + "wet_stone", .74), "slate": (CG + "blue_slate", .82), "rock": (CG + "fissured_rock", .54), "lit": (CG + "fissured_rock", .78), "slime": (CG + "gnawer_slime", .84), "vault": (CG + "vault_floor", .82)}, walls={"wall": (CG + "wall_cellar", .48)}, cfg=dict(ao=0.46, lip_col=(0.58, 0.58, 0.66), deep_dark=0.36),
        bosses=[(60, 20, "The Hollow Warden"), (146, 118, "The Bone-Sow"), (137, 24, "Lord-Keeper Aubrec Thrane")], heroic_bosses=[], final="Lord-Keeper Aubrec Thrane", chests=[(19, 57), (157, 62), (35, 111)],
        dressing=[*_rows("cs_trunk_stack", 4, (40, 48, 74, 82), (12, 28)), *_rows("na_sorted_bones", 3, (56, 66), (11,)), ("ab_lectern", 60, 28, 4, "core"), ("na_register_stone", 46, 20, 4, "core"),
                  # the hill of everything that was thrown in
                  ("cs_mismatched_chairs", 85, 70, 7, "core"), ("cs_overturned_cart", 95, 74, 6, "core"), ("cs_tarp_crates", 75, 74, 6, "core"), ("ae_belongings", 85, 79, 5, "core"), ("cs_trunk_stack", 92, 65, 5, "core"), ("cs_broken_lens", 77, 65, 5, "core"), ("ae_captain_chair", 100, 66, 4, "core"), ("dh_wrecked_skiff", 68, 67, 6, "core"), ("cs_washing_line", 102, 82, 5, "core"), ("dh_toppled_ranger", 66, 80, 6, "core"), ("cs_crystal_birdcage", 90, 85, 4, "core"), ("na_old_backpack", 79, 86, 3, "core"), ("sm_interrogation_chair", 110, 73, 4, "core"),
                  *_rows("cs_scholar_statue", 7, (118, 128, 146, 156), (16, 36)), ("ab_command_seat", 137, 12, 7, "core"), ("sm_lectern", 137, 34, 4, "core"), ("dw_bone_nest", 146, 108, 7, "core"), ("dw_egg_sacs", 158, 122, 5, "core"), ("dw_egg_sacs", 134, 122, 5, "core")],
        bits=[("bones_1", 1), ("bones_3", 1), ("bones_4", 1)]),
}
PACKS = {
    GAOL: [
            (52, [(83, 29, "Gaol Turnkey"), (87, 29, "Council Gaoler"), (84, 31, "Gaol Turnkey"), (86, 27, "Council Gaoler")]),
            (52, [(57, 38, "Council Gaoler"), (60, 34, "Loosed Convict"), (55, 43, "Loosed Convict"), (62, 36, "Gaol Turnkey"), (57, 49, "Loosed Convict")]),
            (53, [(45, 61, "Loosed Convict"), (44, 66, "Council Gaoler"), (47, 75, "Loosed Convict"), (44, 79, "Loosed Convict")]),
            (53, [(113, 40, "Ascendancy Breaker"), (108, 36, "Ascendancy Lockbreaker"), (115, 47, "Ascendancy Breaker"), (112, 36, "Ascendancy Lockbreaker")]),
            (53, [(125, 46, "Ascendancy Breaker"), (123, 55, "Ascendancy Lockbreaker"), (127, 69, "Ascendancy Breaker"), (125, 77, "Loosed Convict"), (121, 73, "Ascendancy Lockbreaker")]),
            (54, [(87, 90, "Study Attendant"), (91, 91, "Specimen Warden"), (105, 90, "Study Attendant"), (109, 89, "Specimen Warden")]),
            (54, [(42, 116, "Study Attendant"), (46, 117, "Specimen Warden"), (48, 116, "Study Attendant"), (40, 116, "Specimen Warden"), (44, 115, "Study Attendant")]),
    ],
    FORGETTING: [
            (54, [(36, 17, "Hollow Turnkey"), (36, 23, "Forgotten Prisoner"), (35, 20, "Forgotten Prisoner"), (41, 20, "Hollow Turnkey")]),
            (55, [(70, 52, "Forgotten Prisoner"), (75, 52, "Forgotten Prisoner"), (74, 56, "Hollow Turnkey"), (77, 56, "Silence-Keeper")]),
            (55, [(55, 83, "Gnawer Bonegnasher"), (59, 81, "Gnawer Brood-Runner"), (63, 84, "Gnawer Bonegnasher"), (58, 86, "Gnawer Brood-Runner"), (65, 87, "Gnawer Brood-Runner")]),
            (55, [(114, 99, "Gnawer Bonegnasher"), (118, 101, "Gnawer Brood-Runner"), (121, 103, "Gnawer Bonegnasher"), (119, 105, "Gnawer Brood-Runner")]),
            (56, [(109, 65, "Silence-Keeper"), (113, 61, "Hollow Turnkey"), (115, 59, "Silence-Keeper"), (111, 63, "Forgotten Prisoner")]),
            (56, [(131, 34, "Silence-Keeper"), (144, 35, "Hollow Turnkey"), (132, 44, "Silence-Keeper"), (142, 44, "Hollow Turnkey"), (136, 42, "Silence-Keeper")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("oubliette", PLANS)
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
