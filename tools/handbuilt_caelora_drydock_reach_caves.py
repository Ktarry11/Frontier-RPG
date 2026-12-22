"""
Hand-built underground of the Drydock Reach (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE HOLLOW BOLE     under the Felling, 41-42. A FALLEN TRUNK. The biggest windwood on the Reach, hollow from end to end, with a
                      chamber at every knot and the root ball at its foot. What you remember: Grandfather Pith has got rows of
                      rot sacs sat round him on stumps, and it's perfectly clear that he's in the middle of a story.
  THE BALLAST HOLD    inside a condemned hull in the Breakers' Yard, 43-44. A HULL ON ITS SIDE. A deck cut up by its bulkheads
                      and the long dark hold under it. What you remember: he's kept the bell off every ship he's stripped, and
                      they're hung in a row down the hold, and you have to walk past all of them.
  THE SLAG RUN        under the Foundry, 44-45. A FAN. Five drains running down into the old casting pit. What you remember: the
                      two drain-keepers. They're sat by their fire with their lunch, and they've been there for a week, and
                      they're made of slag.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, room

PARENT = "The Drydock Reach"
BOLE, HOLD, SLAG = "The Hollow Bole", "The Ballast Hold", "The Slag Run"
WT, SK, UF, GZ = "worldtree/ground/", "sky/ground/", "underforge/ground/", "gallery_zero/ground/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/sky/baked_{slug}", seed=seed, **kw)


# ============================================================================================ THE HOLLOW BOLE
_KNOT = [("wt_shelf_fungus", 3), ("wt_pale_mushrooms", 3), ("wt_root_knuckle", 3), ("wt_sap_drip", 3), ("wt_rot_fungus", 3), ("wt_dead_stub", 4)]
_LISTENERS = [(80, 90), (85, 84), (93, 80), (103, 80), (111, 84), (116, 90)]
P_BOLE = _plan(
    "hollow_bole", 951, size=(136, 124), door=(10, 1), start=(10, 6),
    desc="The inside of the biggest windwood on the Reach, fallen and hollow. It's one long trunk with a room at every knot, and it runs "
         "down to the root ball, where somebody's got the little ones sat round him.",
    rooms={
        "The Broken End": room(lobes((14, 13, 12, 10)), "wood"),
        "The Trunk": room(poly((16, 12), (28, 6), (92, 62), (78, 76)), "wood"),
        "The First Knot": room(lobes((58, 16, 14, 11)), "pith"),
        "The Low Knot": room(lobes((22, 54, 14, 12)), "pith"),
        "The Sap Knot": room(lobes((92, 34, 15, 12)), "sap"),
        "The Dry Stub": room(lobes((42, 88, 16, 11)), "wood"),
        "The Root Ball": room(lobes((98, 94, 28, 21)), "roots", "wall_moss", []),
    },
    links=[([(46, 24), (40, 28)], 8, "wood"), ([(30, 46), (36, 36)], 8, "wood"), ([(80, 42), (70, 50)], 8, "wood"),
           ([(70, 18), (82, 28)], 7, "pith"), ([(28, 64), (36, 80)], 7, "pith"), ([(56, 88), (72, 92)], 8, "roots"),
           ([(96, 46), (112, 62), (112, 76)], 7, "sap"), ([(84, 68), (90, 78)], 9, "roots")],
    floors={"wood": (WT + "wt_heartwood_floor", .74), "pith": (WT + "wt_root_moss", .72), "sap": (WT + "wt_sap_seep", .74),
            "roots": (WT + "wt_root_mat", .74)},
    walls={"wall": (WT + "wt_root_bark", .54), "wall_moss": (WT + "wt_bark_moss", .56)},
    pools=[(97, 32, 5, 3.6, 0)], water=(WT + "wt_sap_seep", .9, WT + "wt_sap_pool", 1.0), glows=[("pool", (255, 186, 70), 3.0, .50)],
    bosses=[(98, 97, "Grandfather Pith")], final="Grandfather Pith", chests=[(62, 12), (36, 92), (18, 58)],
    edge=_KNOT, bits=[("wt_fallen_leaf", 1), ("wt_lichen_tuft", 1), ("wt_pale_mushrooms", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_golden_canopy", "strength": 0.12, "breathe": 0.12}),
    dressing=[
        # story time
        ("wt_root_arch", 98, 105, 5, "core"), ("wt_root_offerings", 88, 104, 3, "core"), ("wt_root_offerings", 108, 104, 3, "core"),
        *[("wt_rot_sac", x, y, 3, "core") for x, y in _LISTENERS], *[("stv_stump_fungus", x + 3, y + 5, 2, "core") for x, y in _LISTENERS[1:5:3]],
        ("wt_rot_pit", 78, 104, 4, "core"), ("wt_rot_pit", 120, 102, 4, "core"), ("wt_vine_curtain", 98, 76, 4, "wall"),
        ("wt_root_coral", 86, 111, 4, "core"), ("wt_root_coral", 110, 111, 4, "core"),
        # along the trunk
        ("wt_sap_tap", 86, 40, 4, "core"), ("wt_sap_barrels", 100, 40, 3, "core"), ("wt_sap_blister", 48, 40, 4, "core"),
        ("wt_sap_blister", 66, 56, 4, "core"), ("wt_glow_ferns", 58, 20, 3, "core"), ("wt_glow_ferns", 22, 60, 3, "core"),
        ("wt_lightning_stump", 32, 20, 4, "core"), ("wt_glow_ferns", 48, 84, 3, "core"),
    ])

# ============================================================================================ THE BALLAST HOLD
_CARGO = [("ff_salvage", 3), ("ab_rivet_bin", 3), ("wt_sap_barrels", 3), ("ab_chain_coil", 2), ("ff_salvage", 4), ("wt_rope_hooks", 3)]
P_HOLD = _plan(
    "ballast_hold", 957, size=(148, 116), door=(74, 1), start=(74, 6),
    desc="A condemned hull in the Breakers' Yard, laid on its keel. The deck's cut up by its bulkheads, and the hold runs the length of "
         "her underneath. Salvagers have taken it over, and somebody's hung up a row of bells.",
    rooms={
        "The Gangway": room(poly((62, 3), (86, 3), (88, 16), (60, 16)), "deck"),
        "The Stern Cabins": room(poly((10, 26), (40, 20), (40, 46), (10, 42)), "deck"),
        "The Mess Deck": room(poly((46, 20), (72, 20), (72, 46), (46, 46)), "deck"),
        "The Chart Deck": room(poly((78, 20), (104, 20), (104, 46), (78, 46)), "pale"),
        "The Bow Lockers": room(poly((110, 21), (140, 32), (110, 45)), "deck"),
        "The Ballast Hold": room(poly((10, 62), (40, 58), (116, 58), (142, 72), (116, 88), (40, 88), (10, 82)), "hold", "wall", []),
        "The Bilge": room(poly((44, 97), (106, 97), (98, 111), (52, 111)), "bilge", edge=[("ab_chain_coil", 2), ("wt_root_driftwood", 2)]),
    },
    links=[([(68, 14), (60, 24)], 7, "deck"), ([(82, 14), (90, 24)], 7, "deck"), ([(38, 33), (48, 33)], 7, "deck"), ([(70, 33), (80, 33)], 7, "deck"),
           ([(102, 33), (112, 33)], 7, "deck"),
           # the hatches
           ([(24, 42), (26, 64)], 7, "hold"), ([(75, 40), (75, 62)], 7, "hold"), ([(118, 40), (116, 64)], 7, "hold"),
           ([(58, 86), (60, 99)], 7, "bilge"), ([(94, 86), (92, 99)], 7, "bilge")],
    floors={"deck": (SK + "sk_deck_planks", .70), "pale": (SK + "sk_deck_pale", .68), "hold": (UF + "uf_soot_stone", .74),
            "bilge": (GZ + "gz_dig_mud", .78)},
    walls={"wall": (UF + "uf_timber_wall", .58)},
    pools=[(75, 104, 9, 3.6, 0)], water=(GZ + "gz_dig_mud", .5, GZ + "gz_black_water", .9),
    bosses=[(118, 73, "Salvage-Master Idris Kade")], final="Salvage-Master Idris Kade", chests=[(16, 32), (134, 33), (52, 108)],
    edge=_CARGO, bits=[("ab_chain_coil", 1), ("wt_root_driftwood", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.32}, light={"layer": "light_ember_underglow", "strength": 0.10, "breathe": 0.16}),
    dressing=[
        # the bells, one off every ship
        *[(n, x, 66, 4, "core") for x, n in zip(range(22, 104, 10), ("sk_ancient_bell", "sk_temple_bell", "sk_ancient_bell") * 3)],
        *[(n, x, 82, 4, "core") for x, n in zip(range(27, 100, 14), ("sk_temple_bell", "sk_ancient_bell", "sk_ancient_bell") * 3)],
        # his end of it: the ledger, the desk, the chain, and a cage for whoever argues
        ("ab_lectern", 126, 68, 3, "core"), ("ab_war_table", 124, 79, 4, "core"), ("ab_plate_shelves", 112, 64, 4, "core"),
        ("ab_cage", 110, 84, 4, "core"), ("ab_chain_coil", 119, 82, 3, "core"), ("ae_candelabra", 131, 74, 3, "core"), ("ae_candelabra", 106, 62, 3, "core"),
        # the decks: the beds are still made
        ("wt_hammock", 18, 30, 3, "core"), ("wt_hammock", 28, 28, 3, "core"), ("wt_hammock", 18, 39, 3, "core"), ("wt_hammock", 30, 41, 3, "core"),
        ("ab_banquet_table", 58, 38, 4, "core"), ("wt_cook_shelter", 66, 25, 4, "core"), ("ab_war_table", 91, 34, 4, "core"), ("ab_lectern", 84, 26, 3, "core"),
        ("ab_ship_ribs", 128, 32, 5, "core"), ("ff_wrecked_skiff", 74, 74, 5, "core"), ("ae_candelabra", 74, 24, 3, "core"),
        ("ff_wrecked_skiff", 88, 107, 4, "core"), ("ff_camp_fire", 46, 74, 3, "core"),
    ])

# ============================================================================================ THE SLAG RUN
_FORGE = [("ab_slag_heap", 3), ("ab_casting_mould", 3), ("ab_ore_cart", 3), ("ab_rivet_bin", 3), ("ff_cold_forge", 4)]
_DRAINS = (18, 45, 72, 99, 126)
P_SLAG = _plan(
    "slag_run", 963, size=(144, 128), door=(72, 1), start=(72, 6),
    desc="The Foundry's slag drains: a gallery of furnace mouths, five channels cut down from it, and all of them running together into the "
         "old casting pit, where the slag never cools. There's somebody sat by a fire, and they don't look round.",
    rooms={
        "The Drain-Keepers' Gallery": room(poly((6, 9), (138, 9), (138, 22), (6, 22)), "brick", "wall_brick"),
        "The West Join": room(lobes((37, 58, 15, 11)), "soot"),
        "The East Join": room(lobes((107, 58, 15, 11)), "soot"),
        "The Keepers' Fire": room(lobes((16, 88, 13, 11)), "soot", edge=[]),
        "The Cold Moulds": room(lobes((128, 88, 13, 11)), "brick", edge=[("ab_casting_mould", 3), ("ab_crane", 5), ("ab_rivet_bin", 3)]),
        "The Broad Run": room(poly((60, 48), (84, 48), (86, 84), (58, 84)), "slag"),
        "The Casting Pit": room(lobes((72, 102, 34, 21)), "slag", "wall_brick", []),
    },
    links=[([(18, 20), (28, 52)], 8, "slag"), ([(45, 20), (42, 50)], 8, "slag"), ([(72, 20), (72, 50)], 9, "slag"),
           ([(99, 20), (102, 50)], 8, "slag"), ([(126, 20), (116, 52)], 8, "slag"),
           ([(48, 60), (62, 66)], 9, "slag"), ([(96, 60), (82, 66)], 9, "slag"), ([(30, 66), (20, 80)], 7, "soot"), ([(114, 66), (124, 80)], 7, "soot"),
           ([(26, 92), (42, 98)], 7, "soot"), ([(118, 92), (102, 98)], 7, "soot")],
    floors={"brick": (UF + "uf_foundry_brick", .72), "soot": (UF + "uf_soot_stone", .80), "slag": (UF + "uf_slag_floor", .86)},
    walls={"wall": (SK + "sk_storm_rock", .46), "wall_brick": (UF + "uf_foundry_brick", .50)},
    pools=[(56, 110, 8, 5, 0), (88, 110, 8, 5, 0), (72, 60, 3.5, 7, 0)], water=(UF + "uf_molten_crust", .85, UF + "uf_hot_iron", 1.05),
    glows=[("pool", (255, 120, 40), 3.6, .66)],
    bosses=[(72, 99, "Clinkerhide")], final="Clinkerhide", chests=[(10, 92), (134, 92), (12, 14)],
    edge=_FORGE, bits=[("ab_chain_coil", 1), ("den_rock_rubble", 1)], cfg=dict(foam_col=(255, 170, 80), lip_col=(0.95, 0.6, 0.35)),
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_ember_underglow", "strength": 0.2, "breathe": 0.24}),
    dressing=[
        *[("ab_crucible", x, 12, 5, "core") for x in _DRAINS if x != 72], *[("ab_furnace", x, 12, 5, "core") for x in (31, 58, 86, 113)],
        # lunch
        ("ff_camp_fire", 16, 89, 3, "core"), ("ab_broken_construct", 11, 87, 3, "core"), ("ab_broken_construct", 21, 87, 3, "core"),
        ("wt_sap_barrels", 11, 95, 2, "core"), ("ab_rivet_bin", 23, 94, 2, "core"), ("sk_stone_lantern", 16, 80, 3, "core"),
        ("ab_quench_tank", 30, 54, 4, "core"), ("ab_quench_tank", 114, 54, 4, "core"), ("ab_gantry_pillar", 62, 52, 5, "core"),
        ("ab_gantry_pillar", 82, 52, 5, "core"), ("ab_crane", 48, 92, 6, "core"), ("ab_crane", 96, 92, 6, "core"),
        ("ab_slag_heap", 60, 88, 4, "core"), ("ab_slag_heap", 84, 88, 4, "core"), ("ab_slag_heap", 72, 118, 4, "core"),
        ("rf_lava_stalagmite", 44, 106, 5, "core"), ("rf_lava_stalagmite", 100, 106, 5, "core"),
    ])

KIT = CaveKit("drydock_reach", {BOLE: P_BOLE, HOLD: P_HOLD, SLAG: P_SLAG})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


BOLE_SIZE, BOLE_PORTAL, BOLE_BAKED, BOLE_BOSSES, BOLE_CHESTS, BOLE_ROOMS, build_bole_full, generate_bole = _exports(BOLE)
HOLD_SIZE, HOLD_PORTAL, HOLD_BAKED, HOLD_BOSSES, HOLD_CHESTS, HOLD_ROOMS, build_hold_full, generate_hold = _exports(HOLD)
SLAG_SIZE, SLAG_PORTAL, SLAG_BAKED, SLAG_BOSSES, SLAG_CHESTS, SLAG_ROOMS, build_slag_full, generate_slag = _exports(SLAG)
CAVES = {BOLE: generate_bole, HOLD: generate_hold, SLAG: generate_slag}
