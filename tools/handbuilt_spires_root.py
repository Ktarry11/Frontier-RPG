"""
Hand-built THE SPIRE'S ROOT, level 60: the third of Aurelion's three dungeons, the pure-60 one (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). Three floors (Kyle: "make
bigger dungeons multi-floor"), six bosses and one heroic-only.

The canon: under the Spire Palace is the crystal anchor that holds Aurelion in the sky, and the Ascendancy has made
its last push to seize it, and the city with it. THE MYSTERY PIECE (Kyle's pick, "One small piece"): the anchor is held
by three great braces, one cut for a Kharad's hands, one bored with a Veyr's wind-channels, one Aetherian. Only two
still hold. The third was cut away long ago, on purpose. Nothing more is said: no boss in the cut hall, no lore in it,
no quest about it, only the cut.

THE SPIRE'S ROOT: THE UNDERVAULTS (170x124), in at the top from the palace isle, where the Ascendancy came down
    the Breach Stair -> the Long Undervault, a nave with vaults off both sides
        1 Siege-Marshal Helmund Bramm       leads the push down through the palace's foundations
    the East Vaults (heroic only)
        Halverd, the Last Spireguard        the palace's last guard, holding the treasury vault against everyone
    -> the Foundation Gate
        2 The Root Sentinel                 the palace's oldest guardian, woken by the siege, and trusting nobody
THE SPIRE'S ROOT: THE BRACE HALLS (180x150)
    the Rotunda round the anchor's shaft, and the three brace halls off it
        3 The Stone Hand                    in the Kharad brace: the guardian made for the brace's giant hands
        4 Grand Artificer Isembard Tolle     in the Aetherian brace: cutting it, to take the anchor
    the Veyr brace's hall ends in the cut. Nothing is there.
THE SPIRE'S ROOT: THE ANCHOR HEART (170x150)
    the Long Bridge over the drop -> the Choir Ledge
        5 Cutter-General Odalys Vantren      the Ascendancy's crews at the anchor itself
    -> the Anchor Heart, a diamond of crystal round the anchor
        6 Hierarch Cassius Morvaine          leads the push, and has bound himself to the anchor to take it
    then the fast exit, one way, back up to the palace isle

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible") on
tools/cave_kit.py: the same rooms, bosses, fights, loot, quests and the same silence about the cut. What you remember: up top there's a vault with
all the old thrones in it, five of them, and each one's bigger than the last. And at the bottom you walk out over nothing on a bridge, and the thing at
the far end's what's holding the city up.

HARD CONTRACTS (world/portal_manager.py)
  the Undervaults' DOOR (85,0) <-> Aurelion (112,112); STAIR_DOWN (85,123) <-> the Brace Halls' STAIR_UP (90,0);
  the Brace Halls' STAIR_DOWN (179,71) <-> the Anchor Heart's STAIR_UP (0,20); FAST_EXIT (169,95) -> Aurelion
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Spire's Root"
VAULTS = NAME
BRACES = "The Spire's Root: The Brace Halls"
HEART = "The Spire's Root: The Anchor Heart"
FLOORS = (VAULTS, BRACES, HEART)
REGION = "Aurelion"
BAKED = {VAULTS: "assets/tiles/sky/baked_spires_root", BRACES: "assets/tiles/sky/baked_spires_root_braces",
         HEART: "assets/tiles/sky/baked_spires_root_heart"}
DESC = {
    VAULTS: "The Spire Palace's foundations, older than the palace on top of them: a long vaulted nave with treasuries "
            "and record vaults off both sides. The Ascendancy came down the palace's own stair, and its banners are "
            "already up.",
    BRACES: "The anchor's shaft runs straight down through a rotunda here, and off the rotunda three great halls lead "
            "to the braces that hold it. Two of the braces are still there.",
    HEART: "A long bridge over the drop, and at the end of it the anchor that holds Aurelion in the sky, in a chamber "
           "of crystal grown round it over more years than anyone has counted.",
}

DOOR = {VAULTS: (85, 0)}
STAIR_DOWN = {VAULTS: (85, 123), BRACES: (179, 71)}
STAIR_UP = {BRACES: (90, 0), HEART: (0, 20)}
FAST_EXIT = {HEART: (169, 95)}

SK, CG = "sky/ground/", "caelora/ground/cs_"
EFFECTS = {
    VAULTS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
                 light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.2},
                 particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0, "sway": 4,
                            "spin": 0}),
    BRACES: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
                 light={"layer": "light_crystal_cave", "strength": 0.16, "breathe": 0.25},
                 particles={"sprites": ["p_dust_puff"], "count": 3, "size": 0.3, "fall": 1, "wind": 1, "sway": 4,
                            "spin": 0}),
    HEART: dict(shade={"layer": "shade_cave_vignette", "strength": 0.2},
                light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.35},
                particles={"sprites": ["p_mote_holy"], "count": 5, "size": 0.3, "fall": 0, "wind": 0, "sway": 6,
                           "spin": 0}),
}

_STONE = [("sk_ancestor_pillar", 5), ("sk_broken_column", 4), ("sk_fallen_column", 3), ("sk_cold_brazier", 3)]
_CRYS = [("sk_crystal_blue", 4), ("sk_crystal_spire", 5), ("sk_crystal_slab", 4), ("sk_crystal_dim", 4)]
_nave = [("sk_ancestor_pillar", x, y, 7, "core") for x in (69, 101) for y in (24, 38, 52, 66, 80)] + [("ae_candelabra", x, y, 4, "core") for x in (69, 101) for y in (31, 59, 73)]
#: the old thrones, in order
_thrones = [("dm_chair", 41, 25, 2, "core"), ("dm_throne", 44, 26, 3, "core"), ("ae_golden_throne", 48, 26, 4, "core"), ("ab_command_seat", 53, 27, 5, "core"), ("ae_golden_throne", 45, 36, 6, "core")]
#: what hangs over nothing: every platform's own rock, showing underneath it
_BRIDGE, _DIAMOND = (0, 13, 60, 27), ((115, 58), (158, 95), (115, 132), (72, 95))
_drop = lambda d: tuple((x, y + d) for x, y in _DIAMOND)
PLANS = {
    VAULTS: dict(
        region=REGION, slug="spires_root", baked=BAKED[VAULTS], seed=1060, size=(170, 124), door=DOOR[VAULTS], start=(85, 6), more_doors=[STAIR_DOWN[VAULTS]], desc=DESC[VAULTS], effects=EFFECTS[VAULTS],
        rooms={"The Breach Stair": room(rect(69, 2, 101, 16, 2), "slabs", edge=[]), "The Long Undervault": room(rect(64, 17, 106, 90, 2), "slabs", edge=[]), "The West Vaults": room(rect(38, 19, 57, 38, 1), "silver", edge=[]),
               "The Record Vault": room(rect(38, 46, 57, 63, 1), "carpet", edge=[]), "The East Vaults": room(rect(113, 19, 132, 38, 1), "silver", edge=[]), "The Treasury Vault": room(rect(134, 44, 158, 63, 2), "gold", edge=[]),
               "The Foundation Gate": room(rect(55, 95, 115, 118, 3), "temple", edge=_STONE), "The Old Cistern": room(rect(9, 40, 31, 86, 2), "wet", edge=[("sk_ruin_corner", 4), ("sk_rubble_flowers", 3), ("sk_vine_column", 5)]),
               "_c1": room(rect(38, 69, 56, 79, 1), "slabs", edge=[]), "_c2": room(rect(114, 69, 131, 80, 1), "slabs", edge=[]), "_c3": room(rect(148, 71, 164, 83, 1), "gold", edge=[])},
        links=[([(85, 6), (85, 24)], 17, "slabs"), ([(48, 28), (68, 28)], 9, "slabs"), ([(48, 55), (68, 55)], 9, "slabs"), ([(102, 28), (118, 28)], 9, "slabs"), ([(128, 30), (146, 30), (146, 50)], 9, "slabs"), ([(42, 30), (20, 30), (20, 46)], 9, "slabs"),
               ([(20, 80), (30, 86), (68, 86)], 7, "slabs"), ([(85, 84), (85, 100)], 15, "temple"), ([(85, 112), (85, 123)], 11, "temple"), ([(50, 75), (68, 75)], 6, "slabs"), ([(102, 74), (118, 74)], 6, "slabs"), ([(152, 58), (156, 76)], 6, "gold")],
        pools=[(20, 63, 5.5, 15, 0)], solid_pools=True, water=(SK + "vy_wet_flags", .60, SK + "ae_reflecting_pool", .92), glows=[("pool", (70, 140, 220), 2.4, .34)],
        floors={"slabs": (SK + "sk_ancient_slabs", .66), "silver": (CG + "silver_marble", .60), "carpet": (SK + "ab_blue_carpet", .74), "gold": (SK + "ab_gold_black_marble", .84), "temple": (SK + "kh_temple_floor_clean", .66), "wet": (SK + "vy_wet_flags", .66)},
        walls={"wall": (SK + "sk_ancient_wall", .48)}, cfg=dict(ao=0.42, lip_col=(0.6, 0.56, 0.5), deep_dark=0.34),
        bosses=[(85, 48, "Siege-Marshal Helmund Bramm"), (85, 106, "The Root Sentinel")], heroic_bosses=[(145, 53, "Halverd, the Last Spireguard")], final="The Root Sentinel", chests=[(43, 73), (126, 74), (156, 78)], bits=[("den_rock_rubble", 1)],
        packs=[
            (60, [(80, 10, "Ascendancy Vanguard"), (90, 10, "Ascendancy Vanguard"), (84, 13, "Ascendancy Vault-Sapper"), (88, 7, "Ascendancy Vault-Sapper")]),
            (60, [(78, 26, "Ascendancy Vanguard"), (90, 28, "Ascendancy Vault-Sapper"), (84, 24, "Ascendancy Vanguard"), (86, 36, "Undervault Warden"), (80, 32, "Ascendancy Vault-Sapper")]),
            (60, [(52, 28, "Undervault Warden"), (58, 32, "Undervault Warden"), (50, 34, "Ascendancy Vault-Sapper"), (60, 26, "Ascendancy Vanguard")]),
            (60, [(112, 28, "Ascendancy Vanguard"), (118, 30, "Ascendancy Vault-Sapper"), (114, 34, "Ascendancy Vanguard"), (120, 26, "Undervault Warden")]),
            (60, [(80, 66, "Undervault Warden"), (90, 64, "Undervault Warden"), (84, 72, "Ascendancy Vanguard"), (86, 78, "Ascendancy Vault-Sapper"), (78, 76, "Undervault Warden")]),
            (60, [(24, 52, "Undervault Warden"), (28, 64, "Undervault Warden"), (22, 72, "Ascendancy Vault-Sapper"), (30, 76, "Ascendancy Vanguard")]),
        ],
        dressing=_nave + _thrones + [("ab_standard", 74, 8, 5, "core"), ("ab_standard", 96, 8, 5, "core"), ("sk_rubble_flowers", 72, 14, 3, "core"), ("ab_war_table", 85, 31, 4, "core"), ("ab_standard", 78, 40, 5, "core"), ("ab_standard", 92, 40, 5, "core"), ("ab_armour_rack", 78, 60, 4, "core"),
                                     *[("ab_plate_shelves", x, 50, 4, "core") for x in (41, 47, 53)], *[("cs_scroll_crate", x, 61, 3, "core") for x in (41, 46)], ("ab_lectern", 52, 59, 3, "core"), *[("ab_armour_rack", x, 23, 4, "core") for x in (117, 123, 129)], *[("ab_lance_rack", x, 36, 4, "core") for x in (117, 128)],
                                     ("ab_vault_door", 146, 48, 5, "core"), *[("vz_treasure_pile", x, y, 4, "core") for x, y in ((138, 50), (154, 50), (138, 60))], *[("dm_tribute_chest", x, y, 3, "core") for x, y in ((138, 55), (145, 61), (154, 55))], ("sk_dry_fountain", 20, 45, 5, "core"),
                                     ("ab_vault_door", 85, 98, 8, "wall"), ("sk_dormant_golem", 62, 113, 5, "core"), ("sk_dormant_golem", 108, 113, 5, "core"), ("sk_lantern_pillar", 74, 113, 6, "core"), ("sk_lantern_pillar", 96, 113, 6, "core"), ("sk_lantern_pillar", 74, 101, 6, "core"), ("sk_lantern_pillar", 96, 101, 6, "core")]),
    BRACES: dict(
        region=REGION, slug="spires_root_braces", baked=BAKED[BRACES], seed=1061, size=(180, 150), door=STAIR_UP[BRACES], start=(90, 6), more_doors=[STAIR_DOWN[BRACES]], desc=DESC[BRACES], effects=EFFECTS[BRACES],
        rooms={"_way_down": room(rect(83, 0, 97, 46), "slabs", edge=[]), "The Rotunda": room(rect(60, 40, 120, 100, 16), "gravity", edge=[]), "_lip": room(rect(79, 59, 101, 81, 7), "inlay", edge=[]), "_shaft": room(rect(82, 62, 98, 78, 6), "void", edge=[]),
               "The Kharad Brace": room(rect(2, 50, 54, 92, 3), "kharad", edge=[("kh_obelisk", 5), ("kh_quarry_blocks", 4), ("sk_ancestor_pillar", 6)]), "The Aetherian Brace": room(rect(126, 53, 176, 89, 3), "white", edge=[("ab_crane", 5), ("ab_crystal_lathe", 4), ("ab_rivet_bin", 3), ("ae_crystal_stand", 4)]),
               "The Veyr Brace": room(rect(72, 106, 108, 134, 2), "slate", edge=[]), "The Cut": room(rect(66, 134, 114, 148, 1), "slate", edge=[]), "_gone": room(rect(66, 141, 114, 148, 0), "void", edge=[]),
               "_c1": room(rect(16, 16, 34, 32, 1), "kharad", edge=[]), "_c2": room(rect(146, 26, 164, 41, 1), "white", edge=[]), "_c3": room(rect(16, 108, 34, 122, 1), "kharad", edge=[])},
        links=[([(90, 2), (90, 48)], 14, "slabs"), ([(48, 71), (68, 71)], 13, "slabs"), ([(112, 71), (132, 71)], 13, "slabs"), ([(90, 92), (90, 112)], 13, "slate"), ([(172, 71), (179, 71)], 11, "white"), ([(25, 28), (25, 56)], 6, "kharad"), ([(155, 38), (155, 60)], 6, "white"), ([(25, 86), (25, 114)], 6, "kharad")],
        solid_floors=("void",), glows=[("void", (70, 130, 255), 3.0, .30)],
        floors={"slabs": (SK + "sk_ancient_slabs", .62), "gravity": (SK + "kh_gravity_paving_clean", .72), "inlay": (SK + "sk_ancient_inlay", .84), "void": (SK + "sk_cloud_shadow", .58), "kharad": (SK + "kh_temple_floor_clean", .68), "white": (SK + "sk_white_stone", .66), "slate": (SK + "vy_slate_gravel_clean", .66)},
        walls={"wall": (SK + "sk_ancient_wall", .46)}, cfg=dict(ao=0.44, lip_col=(0.55, 0.6, 0.75), deep_dark=0.34),
        bosses=[(28, 71, "The Stone Hand"), (150, 71, "Grand Artificer Isembard Tolle")], final="Grand Artificer Isembard Tolle", chests=[(25, 21), (155, 31), (25, 118)], bits=[],
        packs=[
            (60, [(88, 20, "Ascendancy Brace-Cutter"), (92, 26, "Ascendancy Lens-Adept"), (88, 32, "Ascendancy Brace-Cutter"), (92, 40, "Ascendancy Lens-Adept")]),
            (60, [(80, 54, "Brace-Stone Golem"), (100, 54, "Ascendancy Brace-Cutter"), (74, 86, "Ascendancy Lens-Adept"), (104, 86, "Brace-Stone Golem"), (90, 52, "Ascendancy Brace-Cutter")]),
            (60, [(48, 64, "Brace-Stone Golem"), (52, 76, "Brace-Stone Golem"), (40, 70, "Brace-Stone Golem"), (56, 70, "Ascendancy Brace-Cutter")]),
            (60, [(126, 70, "Ascendancy Brace-Cutter"), (136, 74, "Ascendancy Lens-Adept"), (132, 78, "Ascendancy Brace-Cutter"), (138, 70, "Ascendancy Lens-Adept"), (128, 66, "Ascendancy Brace-Cutter")]),
            (60, [(86, 104, "Brace-Stone Golem"), (94, 110, "Brace-Stone Golem"), (88, 118, "Ascendancy Brace-Cutter"), (92, 124, "Ascendancy Lens-Adept")]),
        ],
        dressing=[*[("sk_gravity_cradle", x, y, 6, "core") for x, y in ((72, 58), (108, 58), (72, 90), (108, 90))], *[("sk_lantern_pillar", x, y, 6, "core") for x, y in ((80, 48), (100, 48), (68, 80), (112, 80))], ("sk_lantern_pillar", 82, 20, 6, "core"), ("sk_lantern_pillar", 98, 20, 6, "core"), ("sk_lantern_pillar", 82, 34, 6, "core"), ("sk_lantern_pillar", 98, 34, 6, "core"),
                  # the brace cut for a giant's hands
                  ("ff_giant_hand", 10, 72, 11, "core"), ("sk_giant_stair", 46, 60, 6, "core"), ("sk_giant_head", 16, 88, 6, "core"),
                  # the one they're cutting
                  ("ae_crystal_engine", 166, 70, 9, "core"), ("sk_crystal_spire", 140, 60, 7, "core"), ("ab_crane", 158, 84, 7, "core"), ("ab_crystal_lathe", 144, 84, 5, "core"), ("ab_standard", 132, 60, 5, "core"), ("ab_standard", 132, 82, 5, "core"),
                  # and the one that isn't there
                  ("vy_rune_pillar_broken", 78, 124, 6, "core"), ("vy_rune_pillar_broken", 102, 124, 6, "core")]),
    HEART: dict(
        region=REGION, slug="spires_root_heart", baked=BAKED[HEART], seed=1062, size=(170, 150), door=STAIR_UP[HEART], start=(5, 20), more_doors=[FAST_EXIT[HEART]], desc=DESC[HEART], effects=EFFECTS[HEART],
        rooms={"_under_void": room(rect(0, 0, 169, 149), "void", edge=[]), "_under_a": room(rect(0, 18, 60, 31), "rock", edge=[]), "_under_b": room(lobes((68, 36, 18, 13.5), (81, 50, 12, 9.5)), "rock", edge=[]), "_under_c": room(poly(*_drop(6)), "rock", edge=[]),
               "_under_d": room(rect(34, 57, 50, 68, 1), "rock", edge=[]), "_under_e": room(rect(136, 40, 152, 54, 1), "rock", edge=[]),
               "The Long Bridge": room(rect(0, 14, 60, 26), "bronze", edge=[]), "The Choir Ledge": room(lobes((68, 32, 18, 13.5), (81, 46, 12, 9.5)), "temple", edge=[]), "The Anchor Heart": room(poly(*_DIAMOND), "glass", edge=[], bits=[]),
               "_heart": room(lobes((115, 95, 20, 16)), "veins", edge=[]), "_core": room(lobes((115, 95, 6.5, 5)), "core", edge=[]), "_c1": room(rect(34, 52, 50, 64, 1), "temple", edge=[]), "_c2": room(rect(136, 36, 152, 50, 1), "glass", edge=[]), "_c3": room(rect(94, 134, 110, 147, 1), "glass", edge=[])},
        links=[([(54, 20), (68, 30)], 11, "temple"), ([(82, 50), (100, 78)], 9, "bronze"), ([(148, 95), (169, 95)], 9, "bronze"), ([(60, 40), (44, 56)], 6, "bronze"), ([(130, 78), (144, 46)], 6, "bronze"), ([(110, 122), (102, 140)], 6, "bronze")],
        solid_floors=("void", "rock", "core"), glows=[("core", (110, 190, 255), 6.0, .55), ("veins", (70, 140, 255), 2.6, .22)],
        floors={"void": (SK + "sk_cloud_shadow", .62), "rock": (SK + "sk_island_underside", .50), "bronze": (SK + "sk_ancient_bronze", .72), "temple": (SK + "kh_temple_floor_clean", .70), "glass": (SK + "sk_crystal_glass", .66), "veins": (SK + "sk_crystal_veins", .66), "core": (SK + "wt_prism_shards", .9)},
        walls={"wall": (CG + "sapphire_veins", .3)}, cfg=dict(ao=0.30, lip_col=(0.6, 0.75, 1.0), deep_dark=0.5),
        bosses=[(68, 30, "Cutter-General Odalys Vantren"), (115, 80, "Hierarch Cassius Morvaine")], final="Hierarch Cassius Morvaine", chests=[(38, 58), (148, 42), (98, 142)], bits=[],
        packs=[
            (60, [(10, 20, "Ascendancy Anchor-Binder"), (18, 19, "Ascendancy Anchor-Binder"), (26, 21, "Choir Shard"), (34, 20, "Choir Shard")]),
            (60, [(60, 26, "Ascendancy Anchor-Binder"), (72, 34, "Choir Shard"), (58, 34, "Ascendancy Anchor-Binder"), (70, 38, "Choir Shard"), (66, 38, "Ascendancy Anchor-Binder")]),
            (60, [(100, 94, "Heart-Crystal Elemental"), (104, 88, "Choir Shard"), (102, 100, "Choir Shard"), (106, 92, "Heart-Crystal Elemental")]),
            (60, [(130, 90, "Heart-Crystal Elemental"), (136, 96, "Choir Shard"), (128, 100, "Heart-Crystal Elemental"), (122, 108, "Choir Shard"), (140, 94, "Ascendancy Anchor-Binder")]),
            (60, [(104, 112, "Heart-Crystal Elemental"), (110, 118, "Choir Shard"), (118, 114, "Ascendancy Anchor-Binder"), (112, 106, "Heart-Crystal Elemental")]),
        ],
        dressing=[("sk_float_crystal", 115, 98, 17, "wall"), *[("sk_lantern_pillar", x, y, 5, "core") for x in (12, 28, 44) for y in (16, 26)], ("ab_crane", 58, 26, 6, "core"), ("ab_crystal_lathe", 76, 26, 4, "core"), ("ab_standard", 60, 40, 5, "core"), ("ab_standard", 78, 38, 5, "core"), ("ab_war_table", 70, 42, 3, "core"),
                  *[("sk_crystal_spire", x, y, 6, "core") for x, y in ((98, 82), (133, 82), (98, 110), (133, 110))], *[("sk_crystal_blue", x, y, 5, "core") for x, y in ((84, 96), (146, 97), (115, 70), (115, 124))], *[("sk_crystal_gold", x, y, 4, "core") for x, y in ((104, 72), (126, 72), (104, 120), (126, 120))],
                  # the chains it's hung on
                  *[("sk_float_rock", x, y, 6, "wall") for x, y in ((24, 100), (40, 120), (158, 130), (152, 20), (104, 18), (18, 60))], ("sk_float_cluster", 60, 92, 7, "wall"), ("sk_float_cluster", 124, 26, 6, "wall"), ("sk_cloud_bank", 26, 130, 8, "wall"), ("sk_cloud_bank", 150, 66, 7, "wall"), ("sk_cloud_wisp", 60, 116, 6, "wall"), ("sk_cloud_wisp", 100, 44, 6, "wall"), ("sk_cloud_bank", 86, 10, 7, "wall")]),
}
KIT = CaveKit("spires_root", PLANS)
BOSSES = {}
SKIPPED = KIT.E.SKIPPED


def build_floor(name):
    zone, b = KIT.build(name)
    BOSSES.update({n: (name, x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate_floor(name):
    build_floor(name)
    return KIT.generate(name)


def trash(name):
    """The packs as (x, y, creature, level), for tools/build_spires_root_content.py."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| heroic", len(z.heroic_boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
