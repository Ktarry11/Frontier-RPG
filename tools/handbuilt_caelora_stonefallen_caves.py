"""
Hand-built underground of the Stonefallen (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE SLEEPING TOMB  off the Giants' Steps, 33. THE WARD. Three long landings of the giants' dead, one above the other, and the ice
                     broken in down the east side. What you remember: they're beds. They're made, and turned down, and as long as
                     carts, and at the end of the top row there's a small one with a lamp by it.
  THE RIME CELLARS   under the Rimefields, 34. THE LADDER. Two long barrel cellars with the herb store between them, and a nest
                     at the bottom that's got nothing square left in it. What you remember: there's an egg behind every barrel,
                     and they've been put there as carefully as the barrels were.
  THE SNAPPED CHAIN  under the Chainfall, 35-36. THE ICE RIVER. One wide river of ice with rocks standing in it. What you
                     remember: he's laid the broken links out in a line down the middle of it, in the order that he broke them.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

PARENT = "The Stonefallen"
TOMB, CELLARS, CHAIN = "The Sleeping Tomb", "The Rime Cellars", "The Snapped Chain"
CS, UD, SK, CL = "caelora/ground/", "underdark/materials/", "sky/ground/", "cold_lands/ground/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/sky/baked_{slug}", seed=seed, **kw)


_beds = [("sm_sarcophagus", x, y, 6, "core") for y in (43, 77, 111) for x in (24, 40, 88, 104)]
P_TOMB = _plan(
    "sleeping_tomb", 981, size=(152, 140), door=(64, 139), start=(64, 135),
    desc="The tomb under the Giants' Steps, where the Kharad laid the ones who sang the chains. There are three long landings, and everything on "
         "them is twice the size that you expect it to be. Somebody's been round and straightened the covers.",
    rooms={
        "The Door Stone": room(rect(50, 124, 78, 134, 1), "stone"),
        "The First Landing": room(rect(12, 102, 116, 119, 1), "stone", edge=[]),
        "The Second Landing": room(rect(12, 68, 116, 85, 1), "stone", edge=[]),
        "The Third Landing": room(rect(12, 34, 116, 51, 1), "stone", edge=[]),
        "The Sleeping Chamber": room(rect(36, 5, 92, 25, 3), "temple", edge=[]),
        "The Ice Breach": room(lobes((134, 60, 13, 22), (136, 94, 12, 20)), "ice", "wall_ice"),
    },
    links=[([(64, 128), (64, 114)], 10, "stone"), ([(106, 106), (106, 80)], 10, "stone"), ([(22, 72), (22, 46)], 10, "stone"), ([(64, 40), (64, 20)], 10, "temple"),
           ([(112, 110), (128, 104)], 8, "ice"), ([(112, 42), (128, 48)], 8, "ice"), ([(112, 76), (128, 76)], 7, "ice"), ([(22, 106), (22, 80)], 8, "stone")],
    floors={"stone": (CL + "cl_stone_frost", .78), "temple": (SK + "kh_temple_floor_clean", .72), "ice": (UD + "ud_ice_floor", .74)},
    walls={"wall": (SK + "sk_ancient_wall", .44), "wall_ice": (UD + "ud_ice_wall", .58)},
    bosses=[(64, 15, "Tombwarden Askar")], final="Tombwarden Askar", chests=[(16, 114), (140, 100), (138, 48)],
    edge=[("ud_ice_stalagmites", 4), ("ps_glacier_seracs", 4), ("ps_snow_boulder", 3), ("ud_frozen_crate", 3)], bits=[("den_rock_rubble", 1), ("ud_ice_stalagmites", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_winter_sun", "strength": 0.14, "breathe": 0.10},
                 particles={"sprites": ["p_snow_soft"], "count": 3, "size": 0.3, "fall": 4, "wind": 1, "sway": 4, "spin": 10}),
    dressing=_beds + [
        # the small one, at the end of the top row
        ("sm_sarcophagus", 64, 48, 2, "core"), ("ps_bog_lantern_post", 60, 47, 3, "core"), ("ps_ivory_figurine", 68, 48, 2, "core"),
        # his end of the ward: the chair, the lamp and the list
        ("cs_guardian_statue", 46, 14, 6, "core"), ("cs_guardian_statue", 82, 14, 6, "core"), ("ab_command_seat", 64, 11, 5, "core"), ("ab_lectern", 56, 13, 3, "core"),
        ("sk_stone_lantern", 72, 13, 4, "core"), ("sk_stone_lantern", 42, 22, 4, "core"), ("sk_stone_lantern", 87, 22, 4, "core"),
        *[("sk_stone_lantern", x, y, 4, "core") for y in (40, 74, 108) for x in (54, 76)], *[("cs_monument_stone", x, y + 10, 4, "core") for y in (38, 72, 106) for x in (32, 96)],
        ("cs_chain_anchor", 55, 130, 4, "core"), ("cs_chain_anchor", 74, 130, 4, "core"),
    ])

_barrels = []
for _x0 in (17, 30, 101, 114):
    for _y in range(34, 88, 8):
        _barrels += [("cs_cider_barrel", _x0, _y, 4, "core"), ("cs_mite_eggs", _x0 + (4 if _x0 in (17, 101) else -4), _y + 2, 2, False)]
P_CELLARS = _plan(
    "rime_cellars", 987, size=(136, 126), door=(66, 1), start=(66, 6),
    desc="The giants' grain cellars under the Rimefields: two long rows of barrels as tall as a house, and the herb store in between. It's very "
         "tidy, for somewhere that's been shut for a thousand years. Something's been putting things away.",
    rooms={
        "The Granary Hall": room(rect(10, 9, 122, 23, 1), "granary"),
        "The West Cellar": room(rect(10, 28, 38, 92, 1), "stone", edge=[]),
        "The East Cellar": room(rect(94, 28, 122, 92, 1), "stone", edge=[]),
        "The Herb Store": room(rect(50, 36, 82, 70, 2), "granary", edge=[]),
        "The Bored Warren": room(lobes((66, 100, 29, 18), (26, 108, 14, 11), (106, 108, 14, 11)), "ice", "wall_ice"),
    },
    links=[([(24, 20), (24, 32)], 10, "stone"), ([(108, 20), (108, 32)], 10, "stone"), ([(66, 20), (66, 40)], 9, "granary"),
           ([(36, 48), (54, 48)], 8, "stone"), ([(80, 48), (98, 48)], 8, "stone"), ([(66, 68), (66, 86)], 9, "ice"),
           ([(24, 90), (24, 104)], 9, "ice"), ([(108, 90), (108, 104)], 9, "ice"), ([(34, 78), (48, 92)], 7, "ice"), ([(98, 78), (84, 92)], 7, "ice"),
           ([(36, 108), (44, 104)], 8, "ice"), ([(96, 108), (88, 104)], 8, "ice")],
    floors={"granary": (CS + "cs_vault_floor", .74), "stone": (CL + "cl_stone_frost", .76), "ice": (UD + "ud_ice_floor", .76)},
    walls={"wall": (CS + "cs_wall_cellar", .50), "wall_ice": (UD + "ud_frost_wall", .58)},
    bosses=[(66, 101, "The Cellar Queen")], final="The Cellar Queen", chests=[(24, 88), (108, 88), (20, 110)],
    edge=[("cs_wheat_stook", 3), ("ud_frozen_crate", 3), ("cs_mite_eggs", 3), ("ud_ice_stalagmites", 4), ("cs_tarp_crates", 3)],
    bits=[("cs_mite_eggs", 1), ("ud_ice_stalagmites", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.12},
                 particles={"sprites": ["p_dust_mote"], "count": 3, "size": 0.3, "fall": 2, "wind": 1, "sway": 3, "spin": 0}),
    dressing=_barrels + [
        *[("cs_herb_drying_rack", x, y, 4, "core") for x in (55, 77) for y in (43, 56, 65)], ("cs_herb_stall", 60, 54, 4, "core"), ("cs_herb_stall", 73, 54, 4, "core"),
        *[("cs_mite_eggs", x, y, 5, "core") for x, y in ((50, 94), (82, 94), (54, 111), (78, 111), (66, 114))], ("cs_gnawer_burrow", 44, 102, 4, "core"), ("cs_gnawer_burrow", 88, 102, 4, "core"),
        *[("sk_stone_lantern", x, 15, 4, "core") for x in (40, 54, 78, 92)],
    ])

#: the links, in the order he broke them: small ones at the mouth, and the last ones as big as a man
_links = [(("cs_chain_pile", "ab_chain_coil")[i % 2], 14 + 9 * i, 57 + (1 if i % 2 else 0), 2 + i // 4, "core") for i in range(12)]
P_CHAIN = _plan(
    "snapped_chain", 991, size=(160, 116), door=(1, 58), start=(6, 58),
    desc="A river of ice under the Chainfall, frozen where it poured in. There's a line of iron down the middle of it, one piece after another, "
         "and each one's a bit bigger than the last. You can hear a hammer.",
    rooms={
        "The Mouth": room(poly((4, 48), (22, 42), (22, 72), (4, 68)), "river"),
        "The Ice River": room(poly((20, 42), (52, 34), (86, 40), (118, 34), (122, 80), (88, 84), (54, 76), (20, 72)), "river"),
        "The Blue Grotto": room(lobes((46, 16, 18, 11)), "grotto"),
        "The Frozen Falls": room(lobes((92, 15, 18, 10)), "grotto"),
        "The Low Grotto": room(lobes((72, 102, 22, 10)), "grotto"),
        "The Torn Anchor": room(lobes((138, 58, 18, 22)), "anchor", "wall_stone", []),
    },
    links=[([(118, 58), (128, 58)], 14, "river"), ([(48, 22), (46, 42)], 8, "grotto"), ([(90, 20), (92, 44)], 8, "grotto"), ([(60, 16), (78, 15)], 7, "grotto"),
           ([(56, 98), (46, 70)], 8, "grotto"), ([(88, 98), (98, 78)], 8, "grotto"), ([(108, 18), (130, 26), (136, 42)], 7, "anchor")],
    rocks=[(38, 47, 46, 49), (40, 45, 44, 50), (62, 65, 72, 67), (64, 64, 70, 69), (90, 48, 99, 50), (92, 46, 97, 51), (104, 66, 110, 68)],
    floors={"river": (CL + "cl_glacier_ice", .76), "grotto": (UD + "ud_ice_cracked", .74), "anchor": (SK + "kh_gravity_cracks", .74)},
    walls={"wall": (UD + "ud_ice_wall", .58), "wall_stone": (SK + "sk_ancient_wall", .48)},
    pools=[(46, 15, 5, 3, 0), (72, 103, 6, 3, 0)], water=(CL + "cl_glacier_ice", .9, SK + "sk_sky_pool", .9), glows=[("pool", (120, 190, 255), 2.6, .36)],
    bosses=[(138, 58, "Linkbreaker")], final="Linkbreaker", chests=[(38, 14), (100, 13), (84, 104)],
    edge=[("ps_glacier_seracs", 5), ("ud_ice_stalagmites", 4), ("ps_snow_boulder", 3), ("ps_ice_boulder_frozen", 4)], bits=[("ud_ice_stalagmites", 1), ("den_rock_rubble", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.18},
                 particles={"sprites": ["p_snowflake", "p_snow_soft"], "count": 5, "size": 0.32, "fall": 6, "wind": 6, "sway": 6, "spin": 20}),
    dressing=_links + [
        ("ps_frozen_waterfall", 92, 9, 6, "wall"), ("ps_frozen_waterfall", 82, 10, 5, "wall"), ("cs_chain_anchor", 130, 46, 6, "core"), ("cs_chain_anchor", 146, 46, 6, "core"),
        ("cs_chain_pile", 128, 68, 5, "core"), ("cs_chain_pile", 148, 68, 5, "core"), ("sk_sky_chain", 138, 42, 6, "core"), ("sk_sky_chain", 151, 58, 6, "core"),
        ("ff_cold_forge", 139, 75, 4, "core"), ("ps_glacier_seracs", 60, 40, 5, "core"), ("ps_glacier_seracs", 78, 78, 5, "core"), ("ps_glacier_seracs", 116, 42, 5, "core"),
    ])

KIT = CaveKit("stonefallen", {TOMB: P_TOMB, CELLARS: P_CELLARS, CHAIN: P_CHAIN})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


TOMB_SIZE, TOMB_PORTAL, TOMB_BAKED, TOMB_BOSSES, TOMB_CHESTS, TOMB_ROOMS, build_tomb_full, generate_tomb = _exports(TOMB)
CELLARS_SIZE, CELLARS_PORTAL, CELLARS_BAKED, CELLARS_BOSSES, CELLARS_CHESTS, CELLARS_ROOMS, build_cellars_full, generate_cellars = _exports(CELLARS)
CHAIN_SIZE, CHAIN_PORTAL, CHAIN_BAKED, CHAIN_BOSSES, CHAIN_CHESTS, CHAIN_ROOMS, build_chain_full, generate_chain = _exports(CHAIN)
CAVES = {TOMB: generate_tomb, CELLARS: generate_cellars, CHAIN: generate_chain}
