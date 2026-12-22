"""
Hand-built underground of the Shardcut (docs/shardcut_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE OLD WORKINGS   off the North Shardcut's haul road (26,160), 12-13. THE MINE PLAN. The first workings in the Brightvein: a main adit
                     you could drive a cart down, drifts across it, the Back Gallery at the top, and the Flooded Level past the
                     winze, where "Crowbar" Dunn sits. What you remember: the crews' meeting room. There's a ring of odd chairs and a
                     blackboard with a show of hands on it, and they've voted him in every single time.
  THE SEAM HEART     off the South Shardcut's Brightvein (186,96), 16-17. THE VEIN. One long diagonal of crystal running down into the
                     island with geodes hanging off it. What you remember: the line across the floor. It's all lit up on this side of
                     it, and on the other side the colour's been eaten.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

NORTH, SOUTH = "The North Shardcut", "The South Shardcut"
PARENT = NORTH
WORKINGS, HEART = "The Old Workings", "The Seam Heart"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, region=PARENT, **kw):
    return dict(region=region, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


_MINE = [("cs_cutters_rack", 3), ("cs_crystal_haul_cart", 3), ("cs_spoil_pile", 3), ("cs_crystal_saw_frame", 3), ("cs_cut_block_stack", 3), ("cs_lamp_sign", 4), ("cs_crystal_winch", 3)]
P_WORK = _plan(
    "old_workings", 1101, size=(150, 130), door=(30, 129), start=(30, 125),
    desc="The first workings in the Brightvein, abandoned when the seam ran out up here and dug out again since. Somebody's hung lamps, and swept, "
         "and chalked the shifts up on a board. You can hear water a long way off.",
    rooms={
        "The Main Adit": room(rect(18, 40, 42, 118, 1), "spoil"),
        "The Back Gallery": room(rect(12, 8, 104, 26, 1), "sawn"),
        "The Middle Drift": room(rect(58, 46, 100, 66, 1), "spoil"),
        "The Meeting Room": room(rect(60, 86, 98, 110, 2), "sawn", edge=[]),
        "The Winze Head": room(rect(112, 8, 138, 40, 2), "spoil"),
        "The Flooded Level": room(lobes((124, 84, 21, 30)), "wet", "wall_wet", [("cs_crystal_burst", 4), ("cs_mite_eggs", 2), ("cs_crystal_dark", 3), ("cs_spoil_pile", 2)]),
    },
    links=[([(30, 46), (30, 20)], 13, "spoil"), ([(38, 56), (64, 56)], 10, "spoil"), ([(80, 24), (80, 50)], 10, "spoil"), ([(100, 17), (118, 20)], 10, "sawn"), ([(125, 34), (125, 64)], 11, "wet"),
           ([(38, 100), (64, 98)], 9, "spoil"), ([(80, 62), (80, 90)], 9, "sawn"), ([(94, 98), (110, 94)], 9, "wet")],
    floors={"spoil": (CS + "cs_quarry_spoil", .72), "sawn": (CS + "cs_blue_slate", .74), "wet": (CS + "cs_wet_blue_rock", .74)},
    walls={"wall": (CS + "cs_wall_cut_face", .60), "wall_wet": (CS + "cs_wall_sapphire", .56)},
    pools=[(118, 72, 8, 6, 0), (132, 88, 8, 8, 0), (118, 104, 9, 5, 0)], water=(CS + "cs_cyan_pool", .90, CS + "cs_cyan_pool", .62), glows=[("pool", (100, 215, 245), 2.6, .34)],
    effects=_air(0.44, 0.26, 0.25, ["p_mote_arcane"], 4, 0.4, 3, 0, 4),
    bosses=[(121, 88, '"Crowbar" Dunn')], final='"Crowbar" Dunn', chests=[(18, 14), (94, 52), (136, 62)],
    edge=_MINE, bits=[("cs_spoil_pile", 1), ("den_rock_rubble", 1)],
    dressing=[
        # the crews' meeting room
        ("cs_mismatched_chairs", 78, 99, 7, "core"), ("cs_chalkboard", 78, 90, 4, "core"), ("cs_note_board", 66, 91, 4, "core"), ("cs_felling_banner", 62, 98, 4, "core"), ("cs_felling_banner", 96, 91, 4, "core"),
        ("cs_cider_barrel", 92, 108, 3, "core"), ("cs_tea_kiosk", 66, 107, 4, "core"), ("dh_bedrolls", 88, 107, 2, "core"),
        # the rails down the adit, and what's stood on them
        *[("ab_ore_cart", x, y, 3, "core") for x, y in ((36, 72), (24, 88), (36, 108))], *[("cs_lamp_sign", x, y, 4, "core") for x, y in ((21, 64), (39, 84), (21, 104))],
        # the back gallery's half come down
        ("cs_heaved_slab", 56, 13, 4, "core"), ("cs_split_outcrop", 64, 21, 4, "core"), ("cs_crashed_walkway", 46, 21, 4, "core"), ("den_rock_rubble", 60, 17, 2, False), ("ps_fallen_lantern", 50, 13, 2, "core"),
        ("ae_chain_hoist", 125, 30, 6, "core"), ("cs_lift_tower", 116, 14, 6, "core"), ("cs_pump_stone", 134, 14, 4, "core"),
        ("cs_notetaking_desk", 112, 86, 3, "core"), ("cs_trunk_stack", 110, 80, 3, "core"), ("cs_crystal_haul_cart", 126, 100, 3, "core"),
    ])

_LIT = [("cs_crystal_burst", 4), ("ud_crystal_cyan", 4), ("ud_geode_open", 4), ("cs_amethyst_tree", 4), ("ud_crystal_violet", 3), ("cs_sapphire_tree", 4)]
_GREY = [("cs_crystal_dark", 4), ("sk_crystal_dim", 4), ("cs_gnawed_crystal_boulder", 3), ("cs_gnawer_burrow", 3), ("cs_crystal_grey_core", 4), ("cs_mite_eggs", 2)]
P_HEART = _plan(
    "seam_heart", 1103, region=SOUTH, size=(148, 144), door=(124, 0), start=(124, 5),
    desc="The Brightvein, running down into the island, bright enough to read by. It hums, and you can feel it in your teeth. A long way down there's "
         "a line across the floor, and past it there isn't any colour at all.",
    rooms={
        "The Mouth of the Vein": room(lobes((120, 16, 18, 10)), "blue"),
        "The Vein": room(poly((112, 16), (134, 26), (74, 86), (52, 74)), "blue", edge=[]),
        "The Upper Geode": room(lobes((126, 58, 15, 13)), "rose", "wall_rose", _LIT),
        "The Twin Geodes": room(lobes((60, 30, 14, 12), (40, 40, 14, 12)), "violet", "wall_rose", _LIT),
        "The Rose Geode": room(lobes((112, 98, 17, 13)), "rose", "wall_rose", _LIT),
        "The Hollow": room(lobes((24, 80, 14, 13)), "grey", "wall_grey", _GREY),
        "The Heart": room(lobes((54, 118, 32, 19)), "grey", "wall_grey", []),
    },
    links=[([(66, 78), (56, 104)], 17, "grey"), ([(112, 44), (122, 54)], 10, "blue"), ([(96, 34), (70, 30)], 10, "blue"), ([(44, 48), (58, 70)], 10, "violet"), ([(124, 68), (116, 88)], 9, "rose"), ([(82, 76), (100, 92)], 10, "rose"),
           ([(102, 106), (82, 114)], 10, "grey"), ([(50, 78), (34, 80)], 10, "grey"), ([(28, 90), (38, 108)], 10, "grey")],
    floors={"blue": (CS + "cs_sapphire_veins", .80), "violet": (CS + "cs_amethyst_veins", .80), "rose": (CS + "cs_mixed_geode_floor", .80), "grey": (SK + "ff_dim_crystal", .62)},
    walls={"wall": (CS + "cs_wall_sapphire", .60), "wall_rose": (CS + "cs_wall_amethyst", .60), "wall_grey": (CS + "cs_wall_cut_face", .44)},
    glows=[("blue", (90, 150, 255), 1.0, .16)], effects=_air(0.40, 0.34, 0.40, ["p_mote_arcane"], 7, 0.4, -6, 0, 6),
    bosses=[(52, 118, "The Seam-Eater")], final="The Seam-Eater", chests=[(132, 56), (34, 36), (18, 82)], bits=[("den_rock_rubble", 1)],
    dressing=[
        ("cs_crystal_grey_core", 54, 104, 7, "core"), ("cs_gnawer_burrow", 34, 112, 5, "core"), ("cs_gnawer_burrow", 74, 112, 5, "core"), ("cs_gnawer_burrow", 54, 133, 4, "core"), *[("sk_crystal_dim", x, y, 5, "core") for x, y in ((42, 106), (66, 106), (30, 122), (78, 122))],
        ("cs_gnawed_crystal_boulder", 44, 130, 4, "core"), ("cs_gnawed_crystal_boulder", 64, 130, 4, "core"),
        # the vein: the brightest things in it, down both sides
        *[("cs_crystal_burst", x, y, 5, "core") for x, y in ((106, 25), (90, 41), (74, 57), (120, 38), (104, 54), (88, 70))], ("ud_crystal_float", 112, 34, 4, "core"), ("ud_crystal_float", 84, 60, 4, "core"),
        # the last person who came down with a cart
        ("cs_crystal_haul_cart", 98, 50, 3, "core"), ("cs_cutters_rack", 114, 14, 3, "core"), ("cs_lamp_sign", 128, 14, 4, "core"),
    ])

KIT = CaveKit("caelora_shardcut", {WORKINGS: P_WORK, HEART: P_HEART})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


WORK_SIZE, WORK_PORTAL, WORK_BAKED, WORK_BOSSES, WORK_CHESTS, WORK_ROOMS, build_workings_full, generate_workings = _exports(WORKINGS)
HEART_SIZE, HEART_PORTAL, HEART_BAKED, HEART_BOSSES, HEART_CHESTS, HEART_ROOMS, build_heart_full, generate_heart = _exports(HEART)
CAVES = {WORKINGS: generate_workings, HEART: generate_heart}
