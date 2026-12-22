"""
Hand-built underground of the Tilting Fields (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE SEEDVAULT    under the Long Furrows, 24-25. THE STACKS. Five aisles of drawer-walls, a cross-aisle through them, the Cold Store
                   off one corner and the Sprouting Room off the other. What you remember: the thing in the Sprouting Room has been
                   eating a thousand years of farming, and it's learned how. It's planted rows. It's put up a scarecrow.
  SLIP HOLLOW      in the Leaning Acre's tear, 26. THE TEAR. One long wide crack with a ledge above it. What you remember: the
                   Fallen Acre, which dropped in whole. The trees are still in blossom, and there's a swing on one of them, and
                   somebody's washing is still out.
  THE ANCHOR PIT   under the Anchor Yards, 28-29. THE TERRACES. Two square terraces cut down round the root, one inside the other, with
                   ramps between them. What you remember: the board in the canteen. It's a list of islands, and most of them have
                   been crossed off, and there's money on the rest.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. Slip Hollow's Fallen Acre has to keep (52, 30) clear
(tools/tilting_fields_quests.py). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

PARENT = "The Tilting Fields"
SEEDVAULT, SLIP, PIT = "The Seedvault", "Slip Hollow", "The Anchor Pit"
CS, SK, CL, FT, TN, MU = ("caelora/ground/", "sky/ground/", "cold_lands/ground/", "frontier_town/ground/", "shimmering_flats/materials/",
                          "mulgore/ground/")


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


#: its farm: wheat, cabbages and stooks, in rows
_rows = [(n, x, y, 3, "core") for y, n in ((14, "cs_sky_wheat"), (21, "cs_sky_cabbage"), (29, "cs_sky_wheat")) for x in (13, 20, 27, 41, 48, 55)]
P_SEED = _plan(
    "seedvault", 961, size=(130, 116), door=(64, 115), start=(64, 111),
    desc="The Fields' seed bank, with a thousand years of seed in drawers. It's dark, and it's cold at the back, and most of the drawers along "
         "the north side have been pulled out and emptied. Something smells of turned earth.",
    rooms={
        "The Receiving Hall": room(rect(44, 94, 84, 109, 1), "hall", edge=[("cs_tarp_crates", 3), ("cs_scholar_desk", 3), ("cs_wheelbarrow", 2), ("cs_lamp_sign", 4)]),
        "The Stacks": room(rect(18, 44, 110, 88, 1), "flags", edge=[]),
        "The Sprouting Room": room(rect(7, 6, 61, 36, 2), "furrows", "wall_root", []),
        "The Cold Store": room(rect(74, 7, 122, 36, 2), "snow", "wall_ice", []),
        "The Borers' Hole": room(lobes((9, 66, 7, 9)), "loam", "wall_root", [("cs_mite_eggs", 2), ("cs_gnawer_burrow", 3)]),
    },
    links=[([(64, 98), (64, 84)], 9, "hall"), ([(34, 48), (34, 32)], 9, "furrows"), ([(96, 48), (96, 32)], 9, "snow"), ([(58, 20), (78, 20)], 8, "flags"),
           ([(12, 66), (22, 66)], 7, "loam")],
    rocks=[(x, y0, x + 2, y1) for x in (34, 52, 74, 92) for y0, y1 in ((49, 62), (70, 83))],
    floors={"hall": (CS + "cs_vault_floor", .76), "flags": (CS + "cs_cellar_flags", .78), "furrows": (CS + "cs_sprout_furrows", .74),
            "snow": (FT + "ft_snow_powder", .74), "loam": (CS + "cs_rootlet_loam", .78)},
    walls={"wall": (CS + "cs_wall_cellar", .52), "wall_root": (CS + "cs_wall_deep_bark", .56), "wall_ice": (CL + "cl_glacier_wall", .60)},
    bosses=[(34, 23, "The Pale Shoot")], final="The Pale Shoot", chests=[(116, 14), (104, 82), (10, 70)], bits=[("wt_fallen_leaf", 1), ("wt_lichen_tuft", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.12},
                 particles={"sprites": ["p_petal_gold"], "count": 3, "size": 0.3, "fall": 1, "wind": 0, "sway": 6, "spin": 10}),
    dressing=_rows + [
        ("cs_scarecrow", 34, 14, 5, "core"), ("cs_farm_gate", 26, 34, 3, "core"), ("cs_wheelbarrow", 44, 34, 2, "core"), ("cs_hay_cart", 54, 34, 3, "core"),
        # the stacks: a lamp and a ladder at the ends of the aisles
        *[("cs_lamp_sign", x, 67, 4, "core") for x in (27, 45, 82, 101)], *[("cs_scroll_crate", x, y, 3, "core") for x in (24, 63, 104) for y in (55, 79)],
        ("cs_specimen_case", 63, 50, 4, "core"),
        # the cold store
        *[("cs_specimen_case", x, y, 3, "core") for x in (82, 98, 114) for y in (16, 27)], ("ud_ice_stalagmites", 90, 13, 4, "core"), ("ud_frozen_crate", 107, 13, 3, "core"),
        ("ud_frozen_crate", 90, 29, 3, "core"), ("ps_glacier_seracs", 118, 32, 4, "core"),
    ])

P_SLIP = _plan(
    "slip_hollow", 967, size=(150, 106), door=(1, 54), start=(6, 54),
    desc="The crack that the Leaning Acre tore open as it tipped. There's a ledge along the top of it, and a long way in there's a slab of "
         "somebody's orchard, sat on the bottom as if it had always been there. There's a swing on it, and it's still going.",
    rooms={
        "The Mouth of the Tear": room(lobes((15, 54, 13, 11)), "rock"),
        "The Fallen Acre": room(lobes((56, 31, 22, 14)), "acre", edge=[]),
        "The High Ledge": room(rect(26, 5, 104, 12, 1), "rock", edge=[]),
        "The Low Tear": room(lobes((84, 58, 18, 12)), "rock"),
        "The Crystal Seam": room(lobes((58, 86, 26, 13)), "seam", "wall_seam"),
        "The Sapper's Post": room(rect(112, 34, 142, 66, 1), "cut", "wall_cut", []),
    },
    links=[([(18, 58), (34, 64), (48, 40)], 11, "rock"), ([(64, 40), (74, 56)], 11, "rock"), ([(94, 54), (104, 44), (116, 48)], 10, "rock"),
           ([(16, 46), (18, 20), (30, 9)], 8, "rock"), ([(100, 9), (120, 18), (126, 36)], 8, "rock"), ([(56, 10), (56, 22)], 7, "acre"),
           ([(34, 66), (44, 80)], 8, "seam"), ([(74, 80), (84, 66)], 8, "seam"), ([(84, 86), (112, 80), (124, 64)], 7, "seam")],
    floors={"rock": (CS + "cs_fissured_rock", .78), "acre": (MU + "na_orchard_earth", .86), "seam": (CS + "cs_sapphire_veins", .80), "cut": (CS + "cs_sawn_crystal_floor", .74)},
    walls={"wall": (SK + "sk_island_underside", .58), "wall_seam": (CS + "cs_wall_sapphire", .54), "wall_cut": (CS + "cs_wall_cut_face", .58)},
    bosses=[(127, 50, "Sapper-Sergeant Rook Hallam")], final="Sapper-Sergeant Rook Hallam", chests=[(98, 9), (40, 88), (76, 92)],
    edge=[("cs_heaved_slab", 3), ("cs_split_outcrop", 3), ("cs_crystal_burst", 3), ("cs_gnawed_root", 3)], bits=[("wt_fallen_leaf", 1), ("den_rock_rubble", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.2},
                 particles={"sprites": ["p_mote_arcane"], "count": 3, "size": 0.35, "fall": 3, "wind": 0, "sway": 4, "spin": 0}),
    dressing=[
        # the acre
        ("sk_fruit_tree", 42, 27, 6, "core"), ("sk_fruit_tree", 70, 27, 6, "core"), ("sk_blossom_tree", 63, 25, 6, "core"), ("sk_blossom_tree", 45, 38, 6, "core"),
        ("cs_bough_swing", 61, 35, 5, "core"), ("cs_washing_line", 70, 37, 4, "core"), ("cs_fruit_baskets", 46, 31, 2, "core"), ("cs_wheelbarrow", 58, 42, 2, "core"),
        ("cs_farm_wall", 40, 34, 3, "core"),
        # the ledge
        ("cs_rope_rail_lantern", 38, 10, 4, "core"), ("cs_rope_rail_lantern", 72, 10, 4, "core"), ("cs_rope_rail_lantern", 90, 10, 4, "core"),
        # the seam, half cut
        ("cs_gnawed_crystal_boulder", 50, 82, 4, "core"), ("cs_crystal_burst", 66, 80, 5, "core"), ("cs_crystal_saw_frame", 58, 92, 4, "core"), ("cs_cut_block_stack", 46, 93, 3, "core"),
        # the post: everything square, everything in its place
        *[("cs_cut_block_stack", 117, y, 3, "core") for y in (41, 47, 57)], ("cs_crystal_saw_rig", 136, 43, 5, "core"), ("cs_crystal_saw_rig", 136, 60, 5, "core"),
        ("cs_cutters_rack", 124, 39, 4, "core"), ("cs_chalkboard", 130, 39, 4, "core"), ("cs_cut_crystal_lantern", 121, 62, 4, "core"), ("cs_cut_crystal_lantern", 130, 62, 4, "core"),
        ("cs_crystal_haul_cart", 125, 58, 3, "core"),
    ])

P_PIT = _plan(
    "anchor_pit", 971, size=(142, 142), door=(70, 1), start=(70, 6),
    desc="The works under the Anchor Yards: a square cut down round the fallen farm's anchor, one terrace inside another, and the root of it at the "
         "bottom with a saw on either side. There's a canteen. They've been running a book.",
    rooms={
        "The Head of the Works": room(rect(54, 5, 86, 16, 1), "earth"),
        "The Outer Terrace": room(rect(14, 16, 126, 28, 1), "earth"),
        "_the west side": room(rect(14, 28, 26, 126, 1), "earth"), "_the east side": room(rect(114, 28, 126, 126, 1), "earth"),
        "_the south side": room(rect(14, 114, 126, 126, 1), "earth"),
        "The Canteen": room(rect(104, 10, 134, 34, 1), "bay", edge=[]),
        "The Saw Gallery": room(rect(6, 10, 36, 34, 1), "cut", edge=[("cs_cut_block_stack", 3), ("cs_cutters_rack", 3), ("cs_crystal_saw_frame", 4)]),
        "The Hauling Bay": room(rect(6, 106, 36, 132, 1), "bay", edge=[("cs_crystal_haul_cart", 3), ("cs_tarp_crates", 3), ("cs_lift_tower", 5)]),
        "The Spoil Bank": room(rect(104, 106, 134, 132, 1), "earth", edge=[("cs_spoil_pile", 3), ("cs_salvage_pile", 3), ("cs_wheelbarrow", 2)]),
        "The Inner Terrace": room(rect(42, 42, 98, 52, 1), "cut", "wall_grav"),
        "_the inner west": room(rect(42, 52, 52, 98, 1), "cut", "wall_grav"), "_the inner east": room(rect(88, 52, 98, 98, 1), "cut", "wall_grav"),
        "_the inner south": room(rect(42, 88, 98, 98, 1), "cut", "wall_grav"),
        "The Anchor Root": room(rect(58, 58, 82, 82, 4), "root", "wall_grav", []),
    },
    links=[([(70, 24), (70, 46)], 9, "earth"), ([(22, 70), (46, 70)], 9, "earth"), ([(118, 70), (94, 70)], 9, "earth"), ([(70, 118), (70, 94)], 9, "earth"),
           ([(70, 48), (70, 62)], 8, "root"), ([(70, 92), (70, 78)], 8, "root"), ([(48, 70), (62, 70)], 7, "root"), ([(92, 70), (78, 70)], 7, "root")],
    floors={"earth": (TN + "tan_hardpan_orange", .72), "bay": (TN + "tan_sand_pebble", .76), "cut": (CS + "cs_sawn_crystal_floor", .74), "root": (SK + "kh_gravity_paving_clean", .80)},
    walls={"wall": (CS + "cs_wall_cut_face", .56), "wall_grav": (SK + "kh_gravity_cracks", .60)},
    bosses=[(70, 73, "Master Sapper Venna Crale")], final="Master Sapper Venna Crale", chests=[(12, 14), (12, 128), (128, 128)],
    edge=[("cs_cutters_rack", 3), ("cs_lamp_sign", 4), ("cs_crystal_winch", 4), ("cs_cut_block_stack", 3)], bits=[("den_rock_rubble", 1), ("ab_chain_coil", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.18},
                 particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.35, "fall": 4, "wind": 2, "sway": 4, "spin": 0}),
    dressing=[
        # the book
        ("cs_chalkboard", 119, 15, 5, "core"), ("cs_note_board", 112, 16, 4, "core"), ("cs_mismatched_chairs", 118, 24, 4, "core"), ("cs_mismatched_chairs", 128, 26, 4, "core"),
        ("cs_cider_barrel", 129, 16, 3, "core"), ("cs_camp_kettle", 110, 28, 3, "core"),
        # the root, and what they've got on it
        ("sk_float_crystal", 70, 66, 8, "core"), ("cs_crystal_saw_rig", 62, 69, 5, "core"), ("cs_crystal_saw_rig", 79, 69, 5, "core"), ("cs_chain_anchor", 63, 79, 4, "core"),
        ("cs_chain_anchor", 78, 79, 4, "core"), ("cs_toppled_crane", 45, 94, 5, "core"), ("cs_lift_tower", 95, 48, 6, "core"),
        *[("cs_cut_crystal_lantern", x, y, 4, "core") for x, y in ((56, 47), (84, 47), (56, 95), (84, 95), (47, 60), (93, 80))], ("cs_crystal_haul_cart", 40, 21, 3, "core"),
        ("cs_crystal_haul_cart", 96, 121, 3, "core"),
    ])

KIT = CaveKit("tilting_fields", {SEEDVAULT: P_SEED, SLIP: P_SLIP, PIT: P_PIT})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


SEED_SIZE, SEED_PORTAL, SEED_BAKED, SEED_BOSSES, SEED_CHESTS, SEED_ROOMS, build_seedvault_full, generate_seedvault = _exports(SEEDVAULT)
SLIP_SIZE, SLIP_PORTAL, SLIP_BAKED, SLIP_BOSSES, SLIP_CHESTS, SLIP_ROOMS, build_slip_full, generate_slip = _exports(SLIP)
PIT_SIZE, PIT_PORTAL, PIT_BAKED, PIT_BOSSES, PIT_CHESTS, PIT_ROOMS, build_pit_full, generate_pit = _exports(PIT)
CAVES = {SEEDVAULT: generate_seedvault, SLIP: generate_slip, PIT: generate_pit}
