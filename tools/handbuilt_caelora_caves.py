"""
Hand-built White Expanse caves (claude/white_expanse_brief.md: "Two: the wellstone cistern under the town (the story's cave) and a
crystal grotto under the terraces"). Caves, not dungeons: one boss pinned by the map, trash rolled from the cave's own table
(zone.fixed_spawns = False). Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE WELLSTONE CISTERN   off the White Expanse (112,52), 5-6. THE WATERWORKS. A sluice hall, three channels side by side with wide marble
                          walks between them and bridges across, the gauge room off to the east, and the heart at the head, where the
                          wellstone's root comes down into the deep pool. What you remember: the gauges. The Lens has put a cloth
                          over every single one of them, so nobody has to see what they say.
  THE SHARDLIGHT GROTTO   off the White Expanse (22,124), 3-5. THE GEODES. Bubbles in the rock where the crystal grew, each a different
                          colour. What you remember: the queen's collection. The mites have been stealing lamps off the island for a
                          year, and she's got them all stood round her, lit.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

CISTERN, GROTTO = "The Wellstone Cistern", "The Shardlight Grotto"
CAVES = (CISTERN, GROTTO)
SLUG = {CISTERN: "wellstone_cistern", GROTTO: "shardlight_grotto"}
BAKED = {n: f"assets/tiles/caelora/baked_{SLUG[n]}" for n in CAVES}
PARENT = "The White Expanse"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


P_CISTERN = _plan(
    "wellstone_cistern", 1093, size=(130, 126), door=(56, 125), start=(56, 121),
    desc="The Aetherian waterworks under Lumen Reach: three channels climbing to the heart, where the wellstone's root comes down into the deep "
         "pool. The water's lower than it should be. Somebody's been round and hung a cloth over every gauge.",
    rooms={
        "The Sluice Hall": room(rect(22, 102, 90, 116, 2), "slabs", edge=[]),
        "The Works": room(rect(12, 42, 100, 96, 2), "marble", edge=[]),
        "The Gauge Room": room(rect(106, 58, 125, 84, 1), "rune", edge=[]),
        "The Heart": room(lobes((56, 22, 28, 16)), "heart", "wall_heart", []),
    },
    links=[([(36, 106), (36, 90)], 11, "marble"), ([(76, 106), (76, 90)], 11, "marble"), ([(56, 46), (56, 30)], 13, "heart"), ([(96, 70), (110, 70)], 9, "rune"),
           ([(22, 48), (20, 36), (36, 26)], 8, "marble"), ([(90, 48), (92, 36), (76, 26)], 8, "marble")],
    floors={"slabs": (SK + "sk_ancient_slabs", .76), "marble": (SK + "ae_marble_cobbles", .72), "rune": (SK + "ae_rune_floor", .76), "heart": (CS + "cs_silver_marble", .74)},
    walls={"wall": (SK + "ae_pipe_wall", .66), "wall_heart": (CS + "cs_wall_crystal_vault", .62)},
    pools=[(x, y, 5.5, 9.5, 0) for x in (26, 56, 86) for y in (56, 82)] + [(56, 17, 15, 6.5, 0)], water=(CS + "cs_wellstone_dim", .86, CS + "cs_wellstone_water", .66),
    glows=[("pool", (110, 190, 255), 2.6, .34)], effects=_air(0.40, 0.28, 0.3, ["p_mote_arcane", "p_bubble"], 5, 0.4, -8, 0, 10),
    bosses=[(56, 31, "The Wellstone's Warden")], final="The Wellstone's Warden", chests=[(121, 80), (16, 92), (80, 18)], bits=[("den_rock_rubble", 1)],
    dressing=[
        ("cs_wellstone_dim", 56, 12, 6, "core"), *[("cs_crystal_lantern", x, y, 4, "core") for x, y in ((38, 14), (74, 14), (34, 26), (78, 26))], ("ae_guard_statue", 46, 34, 5, "core"), ("ae_guard_statue", 67, 34, 5, "core"),
        # every gauge with its cloth on
        *[("cs_hidden_instruments", x, y, 3, "core") for x, y in ((41, 50), (71, 50), (41, 92), (71, 92), (16, 69), (110, 62), (121, 62), (110, 82))], ("ab_lectern", 116, 66, 3, "core"), ("ae_gauge_panel", 116, 78, 4, "core"),
        *[("cs_lamp_sign", x, y, 4, "core") for x, y in ((41, 70), (71, 70))], ("cs_valve_wheel", 33, 69, 3, "core"), ("cs_valve_wheel", 79, 69, 3, "core"), ("ae_crystal_boiler", 95, 88, 5, "core"), ("ae_crystal_boiler", 17, 50, 5, "core"),
        ("cs_sluice_gate", 28, 107, 4, "core"), ("cs_sluice_gate", 85, 107, 4, "core"), ("cs_pump_stone", 48, 107, 4, "core"), ("cs_pump_stone", 65, 107, 4, "core"), ("cs_water_channel", 45, 114, 3, "core"), ("cs_water_channel", 68, 114, 3, "core"),
        ("ab_broken_construct", 96, 48, 3, "core"), ("ae_gear_bank", 30, 45, 3, "core"), ("ae_gear_bank", 82, 45, 3, "core"),
    ])

_CYAN = [("ud_crystal_cyan", 4), ("sk_crystal_blue", 3), ("ud_lattice_growth", 3), ("cs_mite_eggs", 2)]
_VIOLET = [("ud_crystal_violet", 4), ("ud_geode_open", 4), ("ud_crystal_spire", 5), ("cs_mite_eggs", 2)]
_GOLD = [("sk_crystal_gold", 4), ("cs_root_crystal", 3), ("sk_crystal_gold", 3), ("cs_mite_eggs", 2)]
P_GROTTO = _plan(
    "shardlight_grotto", 1097, size=(128, 124), door=(62, 123), start=(62, 119),
    desc="Bubbles in the rock under the Glasswater Terraces where the crystal grew, every one a different colour and all of them lit from inside. "
         "Some of the light isn't crystal, though. Some of it's lamps.",
    rooms={
        "The Mouth": room(lobes((62, 106, 17, 10)), "geode", edge=_CYAN),
        "The Middle Geode": room(lobes((62, 74, 21, 16)), "lattice", edge=_CYAN),
        "The West Bubble": room(lobes((22, 70, 14, 15)), "violet", "wall_violet", _VIOLET),
        "The East Bubble": room(lobes((104, 74, 15, 15)), "gold", "wall_gold", _GOLD),
        "The Queen's Geode": room(lobes((62, 26, 32, 18)), "geode", "wall_violet", []),
    },
    links=[([(62, 100), (62, 84)], 11, "geode"), ([(50, 104), (28, 80)], 9, "geode"), ([(74, 104), (98, 84)], 9, "geode"), ([(34, 72), (44, 74)], 9, "violet"), ([(80, 74), (92, 74)], 9, "gold"),
           ([(62, 62), (62, 38)], 12, "lattice"), ([(22, 58), (36, 34)], 9, "violet"), ([(104, 62), (90, 34)], 9, "gold")],
    floors={"geode": (UD + "ud_geode_rubble", .92), "lattice": (UD + "ud_lattice_floor", .84), "violet": (UD + "ud_crystal_floor_v", .84), "gold": (CS + "cs_amber_litter", .70)},
    walls={"wall": (UD + "ud_geode_wall", .70), "wall_violet": (UD + "ud_crystal_wall_v", .72), "wall_gold": (SK + "sk_gold_cliff", .56)},
    pools=[(54, 74, 6, 4.5, 0), (108, 78, 6, 4, 0)], water=(UD + "ud_lumen_shallow", .92, UD + "ud_lumen_deep", .86), glows=[("pool", (110, 225, 255), 3.0, .44)],
    effects=_air(0.32, 0.42, 0.25, ["p_shard_crystal", "p_mote_arcane"], 7, 0.4, -6, 2, 12, 40),
    bosses=[(62, 24, "The Crystal Queen")], final="The Crystal Queen", chests=[(14, 66), (112, 68), (38, 22)], bits=[("ud_shroom_small", 1)],
    dressing=[
        ("cs_crystal_burst", 62, 13, 7, "core"),
        # every lamp off the island, one of each
        *[(n, x, y, h, "core") for n, x, y, h in (("cs_crystal_lantern", 44, 14, 4), ("ae_lamp_post", 50, 12, 4), ("cs_cut_crystal_lantern", 74, 12, 4), ("cs_lamp_sign", 80, 14, 4), ("cs_branch_lantern", 86, 20, 5), ("sk_stone_lantern", 38, 28, 4),
                                                   ("cs_rope_rail_lantern", 88, 30, 4), ("ae_triple_lamp", 48, 36, 5), ("dh_street_lamp", 77, 36, 5), ("ae_orb_lantern", 40, 20, 3), ("ae_candelabra", 54, 39, 4))],
        ("cs_mite_eggs", 56, 15, 3, "core"), ("cs_mite_eggs", 69, 15, 3, "core"), ("cs_mite_eggs", 84, 25, 2, "core"),
        # one that didn't make it
        ("ps_fallen_lantern", 70, 58, 2, "core"), ("ud_crystal_float", 62, 72, 5, "core"), ("ud_crystal_float", 22, 68, 5, "core"), ("sk_crystal_gold", 100, 68, 6, "core"),
    ])

KIT = CaveKit("caelora_expanse", {CISTERN: P_CISTERN, GROTTO: P_GROTTO})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
