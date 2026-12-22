"""
Hand-built underground of the Stormbelt (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  STRIKEGLASS HOLLOW  off the Glass Fields, 30. THE STARBURST. A crater where the bolt landed, and cracks running out from it.
                      What you remember: there's a grove at the end of every crack, and the trees in it are glass. The bolt's
                      been walking about down here, and that's what comes up where it's been.
  THE FLOODED ADIT    off the Press Yards, 31. THE INCLINE. One wide slope down to the pumps, drifts either side, and a gallery
                      that's been let go under water. What you remember: the wheel that opens the sluice is next to the
                      overseer's desk, where she can reach it without getting up. She's got her tea on it.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

PARENT = "The Stormbelt"
GLASS, ADIT = "Strikeglass Hollow", "The Flooded Adit"
CS, UD, SK, GZ = "caelora/ground/", "underdark/materials/", "sky/ground/", "gallery_zero/ground/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/sky/baked_{slug}", seed=seed, **kw)


#: the groves: (where, how big, the tree, the crystal under it)
GROVES = [((108, 26), "cs_crystal_tree_blue", "cs_crystal_burst"), ((114, 70), "cs_aquamarine_sapling", "ud_crystal_cyan"),
          ((100, 112), "cs_amethyst_tree", "ud_crystal_violet"), ((54, 114), "cs_rose_sapling", "sk_crystal_dim"),
          ((18, 94), "cs_sapphire_tree", "cs_crystal_burst"), ((20, 42), "cs_crystal_tree_violet", "ud_crystal_violet")]
_trees = []
for (_x, _y), _t, _c in GROVES:
    _trees += [(_t, _x - 7, _y - 1, 5, "core"), (_t, _x + 7, _y - 2, 5, "core"), (_t, _x + 1, _y - 6, 6, "core"), (_c, _x - 4, _y + 7, 3, "core"),
               (_c, _x + 6, _y + 6, 3, "core")]
P_GLASS = _plan(
    "strikeglass_hollow", 971, size=(134, 130), door=(66, 1), start=(66, 6),
    desc="A hole in the Glass Fields where the biggest bolt anyone's seen came down. The cracks run out from it in every direction, and at "
         "the end of each one there's a stand of small bright trees. They ring if you brush past them.",
    rooms={
        "The Bolt's Hole": room(lobes((66, 14, 14, 11)), "storm"),
        "The Crater": room(lobes((66, 68, 23, 18)), "glass", "wall_glass", []),
        **{f"The {n} Grove": room(lobes((x, y, 16, 13)), f, "wall_glass", []) for (n, f), ((x, y), _t, _c) in
           zip((("Blue", "blue"), ("Sea", "sea"), ("Violet", "violet"), ("Rose", "rose"), ("Night", "blue"), ("Weeping", "violet")), GROVES)},
    },
    links=[([(66, 20), (66, 54)], 9, "storm"), *[([(66, 68), g[0]], 8, "storm") for g in GROVES],
           ([(78, 14), (96, 22)], 7, "storm"), ([(110, 36), (114, 60)], 7, "storm"), ([(112, 80), (104, 102)], 7, "storm"),
           ([(88, 114), (68, 114)], 7, "storm"), ([(42, 110), (28, 102)], 7, "storm"), ([(18, 82), (18, 54)], 7, "storm"), ([(32, 34), (54, 18)], 7, "storm")],
    floors={"storm": (SK + "sk_storm_rock", .78), "glass": (SK + "vy_lightning_glass_clean", .74),
            "blue": (CS + "cs_sapphire_grass", .74), "sea": (CS + "cs_aquamarine_bed", .66), "violet": (CS + "cs_amethyst_gravel", .74),
            "rose": (CS + "cs_rose_pebble_grass", .74)},
    walls={"wall": (SK + "sk_storm_rock", .46), "wall_glass": (CS + "cs_wall_sapphire", .50)},
    pools=[(50, 76, 4.5, 3, 0), (82, 76, 4.5, 3, 0)], water=(SK + "vy_lightning_glass_clean", 1.1, SK + "sk_crystal_glass", 1.2),
    glows=[("pool", (150, 200, 255), 3.4, .60)],
    bosses=[(66, 67, "The Fulgurite")], final="The Fulgurite", chests=[(116, 24), (20, 100), (104, 118)],
    edge=[("cs_storm_boulder", 3), ("cs_split_outcrop", 3), ("sk_lightning_breach", 3)], bits=[("den_rock_rubble", 1), ("ff_dim_shards", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.34},
                 particles={"sprites": ["p_spark_lightning"], "count": 4, "size": 0.35, "fall": 0, "wind": 2, "sway": 6, "spin": 30}),
    dressing=_trees + [
        ("sk_lightning_breach", 54, 60, 4, "core"), ("sk_lightning_breach", 78, 60, 4, "core"), ("sk_rune_circle_storm", 66, 70, 6, False),
        ("cs_storm_rod", 58, 14, 4, "core"), ("cs_storm_rod", 75, 14, 4, "core"), ("cs_broken_lens", 66, 82, 4, "core"),
    ])

P_ADIT = _plan(
    "flooded_adit", 977, size=(148, 124), door=(1, 14), start=(6, 14),
    desc="A mine the Ascendancy says is played out. The slope's been swept, the lamps are lit, and you can hear the pumps from the top of it. "
         "One of the galleries has been let go under water, and there's washing hung up along it.",
    rooms={
        "The Adit Mouth": room(rect(6, 6, 30, 24, 2), "gravel"),
        "The Tally House": room(rect(46, 5, 74, 21, 1), "boards", edge=[]),
        "The Upper Drift": room(rect(92, 26, 132, 42, 1), "gravel"),
        "The Lower Drift": room(rect(12, 50, 42, 66, 1), "gravel"),
        "The Flooded Gallery": room(rect(12, 82, 86, 106, 2), "wet", "wall_wet", []),
        "The Dry Shelf": room(rect(8, 110, 40, 120, 1), "boards", "wall_wet", []),
        "The Pump Chamber": room(rect(102, 78, 142, 114, 3), "plates", edge=[]),
    },
    links=[([(20, 16), (62, 52), (108, 88)], 11, "gravel"), ([(28, 14), (48, 14)], 7, "gravel"), ([(72, 16), (94, 32)], 7, "gravel"),
           ([(64, 52), (94, 38)], 8, "gravel"), ([(116, 40), (122, 82)], 8, "gravel"), ([(50, 44), (38, 56)], 8, "gravel"),
           ([(27, 64), (27, 86)], 8, "wet"), ([(84, 96), (106, 98)], 8, "wet"), ([(24, 102), (24, 114)], 6, "boards")],
    floors={"gravel": (GZ + "gz_dig_gravel", 1.0), "boards": (GZ + "gz_dig_boards", .80), "wet": (CS + "cs_wet_stone", .84),
            "plates": (SK + "ab_iron_plates", 1.05)},
    walls={"wall": (CS + "cs_wall_cut_face", .50), "wall_wet": (CS + "cs_wet_blue_rock", .52)},
    pools=[(48, 94, 14, 6, 0), (72, 95, 10, 5.5, 0), (134, 106, 5, 4, 0)], water=(SK + "sk_lake_deep", .9, SK + "sk_lake_deep", .62),
    bosses=[(121, 97, "Overseer Kalla Venn")], final="Overseer Kalla Venn", chests=[(126, 32), (16, 56), (34, 115)],
    edge=[("cs_cutters_rack", 3), ("cs_salvage_pile", 3), ("ab_ore_cart", 3), ("cs_spoil_pile", 3), ("cs_rope_ladder", 4), ("ud_dig_scaffold", 4)],
    bits=[("den_rock_rubble", 1), ("ab_chain_coil", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.16, "breathe": 0.12},
                 particles={"sprites": ["p_raindrop"], "count": 4, "size": 0.32, "fall": 14, "wind": 0, "sway": 1, "spin": 0}),
    dressing=[
        # her corner: the wheel, the desk, the tea
        ("cs_valve_wheel", 129, 89, 4, "core"), ("cs_scholar_desk", 123, 88, 3, "core"), ("cs_tea_kiosk", 135, 89, 4, "core"), ("ab_officer_chair", 118, 89, 3, "core"),
        ("cs_pump_stone", 108, 92, 5, "core"), ("cs_pump_stone", 108, 104, 5, "core"), ("sk_buried_machine", 121, 109, 5, "core"), ("cs_sluice_gate", 138, 100, 4, "core"),
        ("sk_lantern_pillar", 113, 85, 4, "core"), ("sk_lantern_pillar", 139, 84, 4, "core"),
        # the tally
        ("cs_chalkboard", 54, 11, 4, "core"), ("cs_note_board", 62, 11, 4, "core"), ("cs_scholar_desk", 69, 13, 3, "core"), ("cs_lamp_sign", 50, 17, 4, "core"),
        # the gallery they lived in, and the shelf the water doesn't reach
        ("cs_washing_line", 20, 88, 4, "core"), ("cs_washing_line", 80, 88, 4, "core"), ("cs_washing_line", 58, 87, 4, "core"), ("cs_trunk_stack", 18, 101, 3, "core"),
        ("wt_hammock", 34, 86, 3, "core"), ("wt_hammock", 80, 102, 3, "core"), ("cs_name_memorial", 14, 115, 4, "core"), ("cs_branch_shrine", 33, 116, 3, "core"),
        ("cs_mismatched_chairs", 25, 117, 3, "core"),
        # the slope
        ("cs_lamp_sign", 34, 24, 4, "core"), ("cs_lamp_sign", 58, 44, 4, "core"), ("cs_lamp_sign", 84, 66, 4, "core"), ("cs_crystal_winch", 14, 11, 4, "core"),
        ("cs_crystal_haul_cart", 98, 32, 3, "core"), ("cs_crystal_haul_cart", 34, 57, 3, "core"),
    ])

KIT = CaveKit("stormbelt", {GLASS: P_GLASS, ADIT: P_ADIT})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


GLASS_SIZE, GLASS_PORTAL, GLASS_BAKED, GLASS_BOSSES, GLASS_CHESTS, GLASS_ROOMS, build_glass_full, generate_glass = _exports(GLASS)
ADIT_SIZE, ADIT_PORTAL, ADIT_BAKED, ADIT_BOSSES, ADIT_CHESTS, ADIT_ROOMS, build_adit_full, generate_adit = _exports(ADIT)
CAVES = {GLASS: generate_glass, ADIT: generate_adit}
