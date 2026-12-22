"""
Hand-built Azshara's two caves (docs/azshara_brief.md). Caves, not dungeons: two bosses pinned by the map, trash rolled from the
cave's own table (zone.fixed_spawns = False), no set packs. Kyle, 18 Nov 2026, picked both names and both rosters. Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  HALDARR DEN        off West Azshara (166,154), 54-56. THE ROOTS. The satyrs dug in under the great cursed tree. The taproot's hall
                     runs straight up from the door to the hollow under the tree, where Haldarr keeps his fire, with two big root
                     halls each side, and you can go round through those instead. What you remember: the Bound Magister's pocket,
                     at the far end of the east side. He's got it set out like a study, desk and books and all, and his chain
                     reaches every bit of it but the door.
  HETAERA'S GROTTO   off Central Azshara (186,58), 56-58. THE DROWNED STREET. A Highborne street the sea brought up with it: the sea
                     mouth at the bottom, a chamber down each side of the ruins, the hall at the head, and the hydra's pool off the
                     west chamber. What you remember: they've laid her table. There's an open clam for every one of her heads.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

DEN, GROTTO = "Haldarr Den", "Hetaera's Grotto"
CAVES = (DEN, GROTTO)
SLUG = {DEN: "haldarr_den", GROTTO: "hetaeras_grotto"}
BAKED = {n: f"assets/tiles/azshara/baked_{SLUG[n]}" for n in CAVES}
PARENT = {DEN: "West Azshara", GROTTO: "Central Azshara"}
#: the way in from the open map: cave -> (parent tile, the mouth's sprite, w, h), drawn by the parent map
MOUTHS = {DEN: ((166, 154), "furbolg_den_entrance", 7, 7), GROTTO: ((186, 58), "ent_sea_cave", 9, 7)}
AZ, CS = "azshara/ground/az_", "caves/seamless/"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_SATYR = [("ashx_skull_fence", 3), ("fr_root_wall", 4), ("rf_shackle_frame", 4), ("ashx_nightmare_thorns", 3), ("ashx_satyr_tent", 5), ("fr_root_cage", 4),
          ("ashx_nightmare_root_pillar", 5)]
P_DEN = _plan(
    DEN, 1041, size=(140, 136), door=(70, 135), start=(70, 131),
    desc="The satyrs' warren under the great cursed tree of Haldarr. The roots go down on both sides of you, and there's a cage or a set of "
         "shackles in the crook of every one. Somebody down the east end is turning pages.",
    rooms={
        "The Taproot": room(lobes((70, 112, 16, 14), (70, 84, 13, 18), (70, 54, 13, 18)), "soil", edge=[]),
        "Haldarr's Hollow": room(lobes((70, 21, 25, 15)), "scorch", "wall_root", []),
        "The West Roots": room(lobes((28, 92, 18, 14), (24, 58, 16, 15)), "fel"),
        "The East Roots": room(lobes((112, 98, 18, 13), (108, 66, 15, 13)), "fel"),
        "The Magister's Chains": room(rect(100, 26, 128, 46, 3), "study", "wall_study", []),
    },
    links=[([(70, 50), (70, 26)], 13, "scorch"), ([(62, 108), (36, 96)], 9, "soil"), ([(78, 110), (104, 100)], 9, "soil"), ([(26, 84), (24, 66)], 11, "fel"),
           ([(111, 92), (109, 74)], 11, "fel"), ([(34, 58), (62, 60)], 8, "soil"), ([(98, 66), (78, 62)], 8, "soil"), ([(28, 48), (40, 34), (56, 26)], 9, "soil"),
           ([(110, 60), (113, 42)], 8, "study"), ([(102, 32), (86, 25)], 7, "scorch")],
    floors={"soil": (AZ + "cursed_soil", .86), "fel": (AZ + "felrot_soil", .84), "scorch": (AZ + "scorched", .84), "study": (AZ + "violet_tile", .74)},
    walls={"wall": (AZ + "lichen_stone", .50), "wall_root": (AZ + "rock_hill", .48), "wall_study": (AZ + "lichen_stone", .62)},
    bosses=[(70, 22, "Haldarr the Hornlord"), (114, 37, "The Bound Magister")], final="Haldarr the Hornlord", chests=[(14, 56), (124, 98), (18, 98)],
    edge=_SATYR, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=[
        ("satyr_throne", 70, 11, 6, "core"), ("az_fel_bonfire", 57, 19, 4, "core"), ("az_fel_bonfire", 83, 19, 4, "core"), ("az_satyr_totem", 62, 11, 5, "core"),
        ("az_satyr_totem", 79, 11, 5, "core"), ("ashx_satyr_weapon_rack", 52, 25, 3, "core"), ("ashx_demon_skull_altar", 60, 31, 4, "core"), ("ashx_satyr_weapon_rack", 80, 31, 3, "core"),
        *[("fel_fire_brazier", x, y, 4, "core") for x, y in ((60, 92), (80, 92), (60, 74), (80, 74), (60, 48), (80, 48))],
        ("rf_shackle_frame", 60, 84, 4, "core"), ("rf_shackle_frame", 80, 84, 4, "core"), ("ashx_skull_fence", 61, 104, 3, "core"), ("ashx_skull_fence", 80, 104, 3, "core"),
        ("ashx_nightmare_root_pillar", 60, 118, 5, "core"), ("ashx_nightmare_root_pillar", 81, 118, 5, "core"), ("az_cursed_tree", 28, 90, 7, "core"), ("az_cursed_tree", 112, 97, 7, "core"),
        ("az_fel_bonfire", 24, 56, 3, "core"), ("az_fel_bonfire", 106, 66, 3, "core"),
        # his study, as far as the chain goes
        ("wizard_desk", 114, 31, 4, "core"), *[("bbc_bookshelf", x, 29, 4, "core") for x in (104, 108, 120, 124)], ("dh_book_stand", 122, 36, 3, "core"),
        ("candelabra", 109, 34, 3, "core"), ("candelabra", 119, 34, 3, "core"), ("bbc_chains", 124, 42, 4, "core"), ("az_arcane_crystal", 105, 42, 3, "core"),
    ])

_SEA = [("az_coral_cluster", 3), ("grotto_kelp_stalks", 3), ("az_toppled_column", 3), ("grotto_barnacle_pillar", 4), ("az_ruin_wall", 4), ("grotto_crab_nest", 2),
        ("grotto_naga_column", 4)]
P_GROTTO = _plan(
    GROTTO, 1047, size=(146, 134), door=(80, 133), start=(80, 129),
    desc="A sea cave under Hetaera's Clutch, with a Highborne street in the middle of it that the sea brought up in one piece. The naga have "
         "been digging it out. Off to the west there's a very big pool with a row of clams round it, all open.",
    rooms={
        "The Sea Mouth": room(lobes((80, 114, 26, 13)), "silt"),
        "The Chambers": room(lobes((54, 82, 17, 17), (54, 52, 17, 16), (112, 84, 17, 17), (112, 54, 17, 16)), "silt"),
        "The Highborne Street": room(rect(74, 40, 92, 102, 1), "paving", edge=[]),
        "Hetaera's Pool": room(lobes((22, 66, 18, 20)), "kelp", "wall_coral", []),
        "The Drowned Hall": room(rect(56, 8, 110, 34, 4), "hall", "wall_hall", []),
    },
    links=[([(66, 108), (56, 92)], 11, "silt"), ([(94, 108), (110, 94)], 11, "silt"), ([(54, 72), (54, 60)], 13, "silt"), ([(112, 74), (112, 62)], 13, "silt"),
           ([(83, 44), (83, 26)], 13, "hall"), ([(56, 42), (66, 26)], 9, "hall"), ([(110, 44), (100, 26)], 9, "hall"), ([(60, 68), (80, 68)], 8, "paving"),
           ([(86, 68), (106, 68)], 8, "paving"), ([(46, 56), (28, 60)], 9, "kelp"), ([(46, 82), (28, 76)], 9, "kelp"), ([(83, 98), (82, 112)], 13, "paving")],
    floors={"silt": (AZ + "shell_silt", .80), "paving": (AZ + "highborne_paving", .74), "kelp": (CS + "gro_kelp_floor_a", .82), "hall": (AZ + "drowned_mosaic", .80)},
    walls={"wall": (CS + "gro_cave_wall_a", .72), "wall_coral": (CS + "gro_coral_wall_a", .74), "wall_hall": (CS + "gro_temple_wall_a", .78)},
    pools=[(20, 64, 9, 10, 0), (66, 116, 8, 4.4, 0), (97, 116, 8, 4.4, 0), (116, 86, 7, 6, 0), (52, 52, 6, 5, 0), (66, 20, 5, 6, 0), (100, 20, 5, 6, 0)],
    water=(CS + "gro_tidepool_a", .80, CS + "gro_deep_floor_a", .84), glows=[("pool", (100, 205, 230), 2.4, .30)],
    bosses=[(83, 19, "Tide-Priestess Sel'thira"), (33, 68, "Hetaera")], final="Tide-Priestess Sel'thira", chests=[(122, 48), (44, 90), (18, 82)],
    edge=_SEA, bits=[("grotto_tide_pool", 1), ("den_rock_rubble", 1)],
    dressing=[
        # her table: an open clam a head, and the bones of the last lot
        *[("az_giant_clam", x, y, 3, "core") for x, y in ((14, 52), (21, 50), (28, 53), (12, 76), (19, 79), (26, 79), (32, 60))], ("grotto_serpent_skeleton", 32, 78, 4, "core"),
        # the hall
        ("vz_coral_throne", 83, 12, 5, "core"), ("grotto_naga_priestess_statue", 73, 13, 5, "core"), ("grotto_naga_warrior_statue", 94, 13, 5, "core"), ("vz_naga_shrine", 61, 13, 5, "core"),
        ("vz_naga_shrine", 105, 13, 5, "core"), ("grotto_blue_brazier", 75, 29, 3, "core"), ("grotto_blue_brazier", 92, 29, 3, "core"), ("az_naga_banner", 60, 29, 4, "core"), ("az_naga_banner", 106, 29, 4, "core"),
        # the street
        ("az_dry_fountain", 83, 68, 6, "core"), *[("az_barnacle_statue", x, y, 5, "core") for x in (76, 91) for y in (50, 92)], *[("ps_elven_lamp_post", x, y, 4, "core") for x in (76, 91) for y in (60, 80)],
        ("az_ruin_wall", 78, 43, 4, "core"), ("az_ruin_wall", 89, 43, 4, "core"),
        # the dig, on the east side, and somebody's boat
        ("az_dig_scaffold", 122, 58, 5, "core"), ("az_dig_cart", 108, 48, 3, "core"), ("az_relic_crate", 118, 64, 3, "core"), ("az_relic_crate", 104, 58, 3, "core"), ("az_survey_stakes", 112, 50, 2, "core"),
        ("az_drowned_obelisk", 106, 92, 5, "core"), ("az_wreck_prow", 94, 107, 5, "core"), ("az_drowned_spire", 54, 80, 6, "core"), ("grotto_glow_coral", 44, 76, 4, "core"),
        ("grotto_glow_coral", 122, 78, 4, "core"), ("grotto_glow_coral", 60, 44, 4, "core"),
    ])

KIT = CaveKit("azshara", {DEN: P_DEN, GROTTO: P_GROTTO})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
