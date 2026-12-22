"""
Hand-built underground of the Coffer Ring (docs/coffer_ring_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE UNDERHANG       under the Gnawed Rim (16,112), 19-20. THE DROP. The rock's a shell over open sky, and the Gnawers have chewed through
                      it. A wide ledge runs right round the hole and a neck of rock crosses the middle, where the rope goes down to
                      the Rootdark. What you remember: you look down through the floor and there's sky, and somebody's put a chair by it.
  THE BONDED VAULTS   under the Tithe Yards (48,160), 21-22. THE AISLES. The Ascendancy's bonded store: a Tally Hall, two long aisles of
                      bays, and the Strongroom at the end. What you remember: what's in the bays. They've booked in a whole cottage, and
                      a windmill, and somebody's boat, and every one of them's got a number on it.

The Underhang has two ways in, the rim's and the rope's (HANG_ROPE).

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

PARENT = "The Coffer Ring"
UNDERHANG, VAULTS = "The Underhang", "The Bonded Vaults"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


#: the rope down to the Rootdark, in the middle of the neck, and where you stand when you've climbed it
HANG_ROPE, HANG_ROPE_START = (72, 62), (72, 67)
_LEDGE = [("cs_gnawer_burrow", 3), ("cs_root_crystal", 4), ("cs_split_outcrop", 4), ("cs_gnawed_root", 3), ("cs_heaved_slab", 3), ("cs_crystal_dark", 3), ("cs_wind_pine", 4)]
P_HANG = _plan(
    "underhang", 1123, size=(146, 132), door=(72, 131), start=(72, 127),
    desc="The hollow under the Coffer Ring's west rim. The wind comes up through the floor, because there's a hole in it, and there's nothing under the "
         "hole but sky. Somebody's put a chair by the edge.",
    rooms={
        "The Shelf": room(lobes((72, 112, 30, 12)), "rock"),
        "The Drop": room(poly((22, 60), (34, 36), (56, 24), (90, 24), (112, 36), (124, 60), (112, 86), (90, 100), (56, 100), (34, 86)), "rock", edge=[]),
        "The West Pockets": room(lobes((18, 74, 14, 16)), "bored"),
        "The Roost": room(lobes((34, 20, 19, 12)), "rock", edge=[("cs_bird_nest", 4), ("cs_sky_roost", 5), ("sk_wind_tuft", 2), ("cs_wind_pine", 4)]),
        "The East Hollows": room(lobes((122, 30, 19, 17)), "bored", "wall_bored", []),
        "The Gnawing": room(lobes((126, 90, 15, 13)), "bored"),
    },
    links=[([(72, 106), (72, 96)], 16, "rock"), ([(26, 68), (32, 64)], 10, "bored"), ([(42, 28), (52, 32)], 12, "rock"), ([(112, 40), (104, 44)], 13, "bored"), ([(116, 84), (108, 78)], 11, "bored")],
    floors={"rock": (SK + "sk_storm_rock", .74), "bored": (CS + "cs_bored_rock", .70)},
    walls={"wall": (CS + "cs_wall_crystal_vault", .52), "wall_bored": (CS + "cs_tooth_etched_stone", .54)},
    pools=[(51, 62, 16, 24, 0), (95, 62, 16, 24, 0)], water=(SK + "sk_cloud_thin", .92, SK + "sk_cloud_thin", .78), solid_pools=0.96, glows=[("pool", (150, 200, 255), 2.4, .30)],
    effects=_air(0.40, 0.24, 0.30, ["p_mote_arcane"], 7, 0.4, -10, 8, 6),
    bosses=[(122, 32, "The Rim-Eater")], final="The Rim-Eater", chests=[(12, 78), (26, 18), (132, 92)],
    edge=_LEDGE, bits=[("den_rock_rubble", 1)],
    dressing=[
        # the chair, and the rope
        ("ab_officer_chair", 72, 90, 3, "core"), ("cs_lamp_sign", 77, 91, 4, "core"), ("cs_camp_kettle", 67, 92, 3, "core"), ("cs_lens_telescope", 81, 93, 3, "core"), ("cs_rope_ladder", 72, 61, 4, False), ("cs_rope_rail_lantern", 78, 58, 4, "core"),
        ("sk_trailing_roots", 34, 78, 4, "core"), ("sk_trailing_roots", 112, 62, 4, "core"), ("cs_chain_anchor", 66, 30, 5, "core"), ("cs_chain_anchor", 80, 30, 5, "core"),
        # what chewed it
        ("cs_gnawer_burrow", 122, 18, 6, "core"), ("cs_gnawed_crystal_boulder", 108, 24, 4, "core"), ("cs_gnawed_crystal_boulder", 136, 26, 4, "core"), ("cs_gnawed_root", 134, 38, 4, "core"), ("cs_mite_eggs", 112, 18, 3, "core"), ("cs_mite_eggs", 131, 17, 3, "core"),
    ])

_CRATE = [("ae_supply_crates", 3), ("cs_tarp_crates", 3), ("cs_trunk_stack", 3), ("ae_deck_cargo", 3), ("ae_crystal_crates", 3)]
#: what they took: the bays off the two aisles, and the ticket by each
_took = [("cs_cottage_flowerbox", 50, 14, 8), ("cs_windmill", 74, 14, 9), ("ae_skiff_small", 98, 15, 8), ("cs_bakery_cart", 50, 94, 6), ("cs_crystal_tree_blue", 74, 95, 8), ("cs_open_shrine", 98, 95, 7)]
P_VAULTS = _plan(
    "bonded_vaults", 1129, size=(156, 122), door=(18, 121), start=(18, 117),
    desc="The Ascendancy's bonded store under the Tithe Yards. Everything they've ever taken is down here, on two long aisles, with a number on it. "
         "There are crates. There's also a cottage, and it's still got flowers in the window box.",
    rooms={
        "The Loading Stair": room(rect(8, 98, 28, 112, 1), "yard"),
        "The Tally Hall": room(rect(8, 32, 32, 88, 1), "yard", edge=[]),
        "The Upper Aisle": room(rect(28, 24, 122, 40, 1), "flags", edge=[]),
        "The Lower Aisle": room(rect(28, 68, 122, 84, 1), "flags", edge=[]),
        **{f"_bay{i}": room(rect(x - 10, y0, x + 10, y1, 1), "vault", edge=[]) for i, (x, y0, y1) in enumerate([(x, a, b) for a, b in ((5, 26), (82, 104)) for x in (50, 74, 98)])},
        "The Strongroom": room(rect(116, 32, 146, 76, 3), "vault", "wall_strong", []),
    },
    links=[([(18, 104), (18, 84)], 12, "yard"), ([(50, 36), (50, 72)], 9, "flags"), ([(98, 36), (98, 72)], 9, "flags")],
    floors={"yard": (CS + "cs_garrison_yard", .74), "flags": (CS + "cs_cellar_flags", .74), "vault": (CS + "cs_vault_floor", .80)},
    walls={"wall": (CS + "cs_wall_vault", .58), "wall_strong": (CS + "cs_wall_marble_gold", .54)},
    effects=_air(0.40, 0.26, 0.20, ["p_mote_arcane"], 4, 0.4, -3, 0, 6),
    bosses=[(132, 54, "Depot-Marshal Hadria Vence")], final="Depot-Marshal Hadria Vence", chests=[(105, 9), (43, 101), (140, 70)],
    edge=_CRATE, bits=[],
    dressing=[(n, x, y, h, "core") for n, x, y, h in _took] + [("cs_signpost", x + 7, y + 6, 2, "core") for _n, x, y, _h in _took] + [
        # the tally hall
        ("cs_notetaking_desk", 20, 42, 4, "core"), ("cs_note_board", 12, 38, 4, "core"), ("ab_plate_shelves", 14, 52, 4, "core"), ("ab_plate_shelves", 14, 64, 4, "core"), ("cs_scroll_crate", 26, 56, 2, "core"), ("cs_quiet_lens_banner", 28, 37, 4, "core"), ("cs_tarp_crates", 14, 78, 3, "core"),
        # the aisles
        *[("ae_lamp_post", x, y, 4, "core") for x in (38, 62, 86, 110) for y in (30, 81)], *[(n, x, y, 3, "core") for n, x, y in (("ae_supply_crates", 40, 37), ("cs_trunk_stack", 64, 37), ("ae_deck_cargo", 84, 37), ("cs_tarp_crates", 112, 29),
                                                                                                                              ("ae_crystal_crates", 40, 72), ("cs_haystack", 66, 72), ("ae_supply_crates", 86, 73), ("cs_trunk_stack", 112, 82))],
        # the strongroom: she's shut the door behind her, and slept there
        ("ab_vault_door", 131, 37, 6, "core"), ("ab_command_seat", 140, 44, 5, "core"), ("dh_bedrolls", 141, 58, 2, "core"), ("cs_camp_kettle", 139, 64, 3, "core"), ("ae_guard_statue", 121, 46, 5, "core"), ("ae_guard_statue", 121, 64, 5, "core"),
        ("cs_hidden_instruments", 130, 70, 5, "core"), ("cs_tarp_crates", 124, 38, 3, "core"),
    ])

KIT = CaveKit("caelora_coffer_ring", {UNDERHANG: P_HANG, VAULTS: P_VAULTS})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


HANG_SIZE, HANG_PORTAL, HANG_BAKED, HANG_BOSSES, HANG_CHESTS, HANG_ROOMS, build_underhang_full, generate_underhang = _exports(UNDERHANG)
VAULTS_SIZE, VAULTS_PORTAL, VAULTS_BAKED, VAULTS_BOSSES, VAULTS_CHESTS, VAULTS_ROOMS, build_vaults_full, generate_vaults = _exports(VAULTS)
CAVES = {UNDERHANG: generate_underhang, VAULTS: generate_vaults}
