"""
Hand-built underground of the Lenswold (docs/lenswold_brief.md): Kyle, 28 Nov 2026, "We can still have 2 caves and a dungeon", and
"vaults can be 'man made' and more blocky". Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE SPECIMEN VAULTS  off the Specimen Steps (22,118), 16-18. THE LABS. Square-cut rooms in white stone, every one with two doorways, and
                       the vault at the back they gave a number and not a name. What you remember: the row of nine cases. Eight have been
                       opened from the inside, and the ninth's been opened from the outside.
  THE UNDERCROFT       under the Athenaeum's terrace (58,188), 19-20. THE RIFT. A great crack running down and away, with a measuring
                       station bolted on at every turn and the engine at the end. What you remember: the blackboards. There's one number
                       on each, and it's one less every time.

The Stacks and Specimen Nine's Vault are where Florian's scenes stand (tools/recruit_quests_content.py): keep the names.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, poly, rect, room

PARENT = "The Lenswold"
VAULTS, UNDERCROFT = "The Specimen Vaults", "The Undercroft"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


_LAB = [("cs_lab_bench", 3), ("ud_specimen_rack", 3), ("ae_instrument_shelf", 4), ("cs_assay_table", 3), ("cs_scholar_desk", 3), ("ae_lens_bench", 3)]
#: the nine
_cases = [("cs_specimen_case", 74 + 7 * i, 16, 3, "core") for i in range(4)] + [("cs_specimen_case", 74 + 7 * i, 41, 3, "core") for i in range(4)] + [("ab_shield_dome", 126, 28, 6, "core")]
P_SPEC = _plan(
    "specimen_vaults", 1151, size=(146, 128), door=(72, 127), start=(72, 123),
    desc="The Athenaeum's old specimen labs under the Specimen Steps, square and white, with every door open. The cases are open too. They aren't "
         "broken. They've been unlatched, and the latches are on the inside.",
    rooms={
        "The Receiving Room": room(rect(56, 102, 88, 116, 1), "tile", edge=[]),
        "The Sorting Hall": room(rect(46, 72, 98, 92, 1), "tile", edge=[]),
        "The West Lab": room(rect(8, 70, 36, 96, 1), "tile", edge=_LAB),
        "The East Lab": room(rect(108, 70, 136, 96, 1), "tile", edge=_LAB),
        "The Cell Block": room(rect(8, 12, 36, 56, 1), "vault", edge=[]),
        "The Stacks": room(rect(44, 42, 62, 62, 1), "vault", edge=[]),
        "Specimen Nine's Vault": room(rect(68, 9, 136, 56, 3), "vault", "wall_nine", []),
    },
    links=[([(72, 106), (72, 86)], 12, "tile"), ([(50, 82), (32, 82)], 9, "tile"), ([(94, 82), (112, 82)], 9, "tile"), ([(22, 74), (22, 52)], 9, "vault"), ([(53, 74), (53, 58)], 9, "vault"), ([(32, 50), (48, 50)], 9, "vault"),
           ([(58, 50), (72, 48)], 9, "vault"), ([(122, 74), (122, 52)], 10, "vault"), ([(32, 22), (72, 22)], 9, "vault")],
    floors={"tile": (CS + "cs_lab_tile", .72), "vault": (CS + "cs_vault_floor", .78)},
    walls={"wall": (CS + "cs_wall_vault", .62), "wall_nine": (CS + "cs_wall_crystal_vault", .56)},
    effects=_air(0.42, 0.28, 0.25, ["p_mote_arcane"], 5, 0.4, -5, 0, 8),
    bosses=[(98, 29, "Specimen Nine")], final="Specimen Nine", chests=[(14, 16), (130, 90), (57, 45)], bits=[("den_rock_rubble", 1)],
    dressing=_cases + [
        ("ae_crystal_stand", 70, 28, 4, "core"), ("ab_broken_construct", 112, 38, 4, "core"), ("ab_broken_construct", 84, 28, 3, "core"), ("ud_cocooned_shape", 112, 20, 4, "core"), ("den_leg_bones", 104, 36, 2, False), ("ab_test_core", 128, 48, 5, "core"),
        ("ae_shield_pylon", 78, 28, 5, "core"), ("ab_storm_pillar", 106, 14, 4, "core"), ("ab_storm_pillar", 106, 50, 4, "core"), ("ab_crystal_lathe", 116, 48, 4, "core"), ("ud_specimen_rack", 118, 13, 4, "core"), ("ud_specimen_rack", 130, 13, 4, "core"),
        ("ae_lamp_post", 72, 13, 4, "core"), ("ae_lamp_post", 72, 52, 4, "core"), ("cs_broken_lens", 94, 24, 4, "core"), ("cs_broken_lens", 90, 34, 3, "core"),
        # the cells
        *[("ab_cage", x, y, 4, "core") for y in (17, 28, 39) for x in (13, 31)], ("ab_interrogation_chair", 22, 34, 3, "core"), ("cs_note_board", 22, 14, 4, "core"),
        # the stacks
        *[("ab_plate_shelves", x, y, 4, "core") for x, y in ((48, 45), (58, 57))], ("cs_floating_books", 53, 45, 3, "core"), ("cs_scroll_crate", 47, 58, 2, "core"),
        # the sorting hall and the door
        *[("ae_council_table", x, 78, 4, "core") for x in (58, 86)], *[("ud_specimen_rack", x, 90, 3, "core") for x in (52, 62, 82, 92)], ("ae_lamp_post", 49, 76, 4, "core"), ("ae_lamp_post", 95, 76, 4, "core"),
        ("cs_notetaking_desk", 60, 106, 3, "core"), ("cs_note_board", 84, 105, 4, "core"), ("ae_supply_crates", 60, 113, 3, "core"), ("ae_lamp_post", 85, 113, 4, "core"),
    ])

#: a blackboard at every station, and the number on it
P_UNDER = _plan(
    "undercroft", 1153, size=(150, 146), door=(74, 145), start=(74, 141),
    desc="A crack in the rock that runs down and away under the Athenaeum, with the scholars' measuring stations bolted onto it. There's a blackboard at "
         "the first one with a number on it. There's another at the next, and it's one less.",
    rooms={
        "The Stair Foot": room(rect(58, 120, 90, 134, 1), "star", edge=[("ae_supply_crates", 3), ("cs_scholar_desk", 3), ("ae_lamp_post", 4)]),
        "The Rift": room(poly((64, 126), (52, 104), (72, 84), (54, 62), (72, 36), (94, 36), (82, 62), (100, 84), (80, 104), (88, 126)), "rift", edge=[]),
        "The First Station": room(rect(14, 98, 42, 120, 1), "star", "wall_built", []),
        "The Second Station": room(rect(108, 82, 136, 104, 1), "star", "wall_built", []),
        "The Third Station": room(rect(14, 54, 42, 76, 1), "star", "wall_built", []),
        "The Fourth Station": room(rect(106, 42, 134, 64, 1), "star", "wall_built", []),
        "The Engine": room(rect(46, 7, 104, 34, 5), "obs", "wall_built", []),
    },
    links=[([(38, 108), (60, 106)], 9, "star"), ([(94, 88), (112, 92)], 9, "star"), ([(38, 65), (60, 64)], 9, "star"), ([(84, 56), (110, 53)], 9, "star"), ([(28, 102), (28, 72)], 8, "star"), ([(122, 86), (120, 60)], 8, "star"),
           ([(28, 58), (32, 26), (52, 20)], 8, "star"), ([(120, 46), (116, 24), (98, 20)], 8, "star"), ([(82, 40), (76, 24)], 14, "obs")],
    floors={"rift": (CS + "cs_fissured_rock", .66), "star": (CS + "cs_star_marble", .68), "obs": (SK + "ae_observatory_floor", .78)},
    walls={"wall": (UD + "ud_rock_wall", .54), "wall_built": (CS + "cs_wall_crystal_vault", .58)},
    effects=_air(0.44, 0.30, 0.40, ["p_mote_arcane"], 6, 0.4, 6, 0, 4),
    bosses=[(75, 22, "The Meridian Engine")], final="The Meridian Engine", chests=[(18, 116), (130, 46), (18, 58)], bits=[("den_rock_rubble", 1)],
    dressing=[
        *[("cs_chalkboard", x, y, 4, "core") for x, y in ((28, 103), (122, 87), (28, 59), (120, 47), (62, 12))],
        *[(n, x, y, h, "core") for n, x, y, h in (("ae_astrolabe", 19, 104, 4), ("ae_gauge_panel", 38, 116, 4), ("ae_star_globe", 131, 88, 4), ("ae_gauge_panel", 112, 100, 4), ("ae_armillary", 19, 72, 4), ("ae_gauge_panel", 38, 58, 4),
                                                  ("ae_great_telescope", 129, 60, 5), ("ae_gauge_panel", 110, 47, 4))],
        *[("ab_officer_chair", x, y, 3, "core") for x, y in ((28, 111), (122, 95), (28, 67), (120, 57))], *[("ae_lamp_post", x, y, 4, "core") for x, y in ((37, 102), (113, 86), (37, 74), (111, 62))],
        # the rift, and the cable down it
        *[("ae_engine_pylon", x, y, 5, "core") for x, y in ((62, 112), (86, 96), (64, 72), (84, 50))], ("cs_heaved_slab", 78, 114, 3, "core"), ("cs_split_outcrop", 66, 90, 4, "core"), ("cs_split_outcrop", 90, 78, 4, "core"), ("cs_heaved_slab", 72, 58, 3, "core"),
        # the engine
        ("ae_heart_engine", 75, 12, 9, "core"), ("ae_gear_bank", 56, 14, 4, "core"), ("ae_gear_bank", 94, 14, 4, "core"), ("ae_engine_pylon", 52, 28, 5, "core"), ("ae_engine_pylon", 98, 28, 5, "core"), ("ae_bridge_console", 88, 12, 4, "core"),
    ])

KIT = CaveKit("caelora_lenswold", {VAULTS: P_SPEC, UNDERCROFT: P_UNDER})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


VAULTS_SIZE, VAULTS_PORTAL, VAULTS_BAKED, VAULTS_BOSSES, VAULTS_CHESTS, VAULTS_ROOMS, build_vaults_full, generate_vaults = _exports(VAULTS)
UNDER_SIZE, UNDER_PORTAL, UNDER_BAKED, UNDER_BOSSES, UNDER_CHESTS, UNDER_ROOMS, build_undercroft_full, generate_undercroft = _exports(UNDERCROFT)
CAVES = {VAULTS: generate_vaults, UNDERCROFT: generate_undercroft}
