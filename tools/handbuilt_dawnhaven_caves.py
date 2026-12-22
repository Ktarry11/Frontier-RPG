"""
Hand-built Dawnhaven's four caves (docs/dawnhaven_brief.md), two in each zone. Caves, not dungeons: one or two bosses pinned by the
map, trash rolled from the cave's own table (zone.fixed_spawns = False). Kyle, 21 Nov 2026: "2 caves in each zone". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  BRINECOIL GROTTO     off Amberleaf Glade (126,94), 3-5. THE INLET. An arm of the sea running up the cave with a bank down each side,
                       and the altar at its head. What you remember: the glade's own mailbox, stood at the edge of the tide. Somebody
                       told Tidecaller Sszelith what it was for, and she's been posting things in it ever since.
  THE QUIET VAULT      off Amberleaf Glade (34,20), 5-6. THE CLOISTER. The garrison's crypt under the Silent Barrow: four walks round the
                       ossuary, burial halls either side, and the warden's tomb at the head. What you remember: there are fresh red
                       leaves on every grave, and there isn't a tree in the place.
  SALTSPINE HOLLOW     off Duskfall Woods (20,32), 7-9. THE TERRACES. Wide shelves stepping down into the sea, each a bit deeper, with
                       the throne pool at the bottom. What you remember: Old Saltspine's shells. The naga have kept every one he's
                       grown out of, in a row, and the last one's bigger than you are.
  THE LIGHTWELL DEEP   off Duskfall Woods (124,44), 8-9. THE UNDERWORKS. Square elven works under the well: a cistern gallery one side, the
                       archive the other, the conduit hall across, and the font at the head. What you remember: the archive's full
                       of book stands, and they're all open at the same page, and he's still writing it.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

GROTTO, VAULT, HOLLOW, DEEP = "Brinecoil Grotto", "The Quiet Vault", "Saltspine Hollow", "The Lightwell Deep"
CAVES = (GROTTO, VAULT, HOLLOW, DEEP)
SLUG = {GROTTO: "brinecoil_grotto", VAULT: "quiet_vault", HOLLOW: "saltspine_hollow", DEEP: "lightwell_deep"}
BAKED = {n: f"assets/tiles/dawnhaven/baked_{SLUG[n]}" for n in CAVES}
PARENT = {GROTTO: "Amberleaf Glade", VAULT: "Amberleaf Glade", HOLLOW: "Duskfall Woods", DEEP: "Duskfall Woods"}
AZ, CS, DH = "azshara/ground/az_", "caves/seamless/", "dawnhaven/ground/dh_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


def _air(layer, k, **parts):
    return dict(shade={"layer": "shade_cave_vignette", "strength": 0.28}, light={"layer": layer, "strength": k, "breathe": 0.2}, particles=parts)


_BUBBLES = dict(sprites=["p_bubbles", "p_bubble"], count=6, size=0.4, fall=-14, wind=0, sway=10, spin=0)
_SHORE = [("grotto_kelp_stalks", 3), ("grotto_barnacle_pillar", 4), ("az_coral_cluster", 3), ("grotto_tide_pool", 2), ("vot_reeds", 3), ("grotto_crab_nest", 2)]
P_GROTTO = _plan(
    GROTTO, 1021, size=(116, 114), door=(58, 113), start=(58, 109),
    desc="A sea cave under the glade. The tide runs a long way up the middle of it, and there's a bank on either side and a light at the far end. "
         "There's a mailbox by the water. It looks a lot like the one from town.",
    rooms={
        "The Landing": room(lobes((58, 98, 20, 12)), "silt"),
        "The West Bank": room(lobes((26, 80, 15, 12), (22, 54, 14, 14)), "silt"),
        "The East Bank": room(lobes((92, 78, 15, 12), (94, 52, 14, 14)), "kelp"),
        "The Inlet": room(poly((44, 90), (72, 90), (78, 34), (38, 34)), "silt", edge=[]),
        "The Tide Altar": room(lobes((58, 20, 26, 15)), "mosaic", "wall_coral", []),
    },
    links=[([(46, 96), (32, 86)], 8, "silt"), ([(70, 96), (86, 84)], 8, "kelp"), ([(24, 74), (22, 62)], 9, "silt"), ([(94, 72), (94, 62)], 9, "kelp"),
           ([(26, 44), (40, 26)], 8, "silt"), ([(92, 42), (76, 26)], 8, "kelp"), ([(28, 64), (46, 64)], 7, "silt"), ([(70, 64), (90, 64)], 7, "kelp"), ([(58, 38), (58, 28)], 12, "mosaic")],
    floors={"silt": (AZ + "shell_silt", .82), "kelp": (AZ + "kelp_floor", .80), "mosaic": (AZ + "drowned_mosaic", .82)},
    walls={"wall": (CS + "gro_cave_wall_a", .74), "wall_coral": (CS + "gro_coral_wall_a", .76)},
    pools=[(58, 81, 8, 8, 0), (57, 67, 7.5, 10, 0), (59, 51, 9, 10, 0)], water=(CS + "gro_tidepool_a", .82, CS + "gro_deep_floor_a", .86), glows=[("pool", (110, 210, 220), 2.4, .30)],
    bosses=[(58, 21, "Tidecaller Sszelith")], final="Tidecaller Sszelith", chests=[(16, 52), (102, 50), (22, 84)],
    edge=_SHORE, bits=[("grotto_tide_pool", 1), ("den_rock_rubble", 1)], effects=_air("light_cave_skylight", 0.26, **_BUBBLES),
    dressing=[
        # the post
        ("dh_mailbox", 50, 87, 3, "core"), ("dh_rowboat", 70, 98, 3, "core"), ("dh_naga_totem", 44, 100, 4, "core"), ("dh_naga_totem", 73, 91, 4, "core"),
        # the altar
        ("az_tide_altar", 58, 12, 5, "core"), ("grotto_naga_priestess_statue", 44, 16, 5, "core"), ("grotto_naga_priestess_statue", 73, 16, 5, "core"),
        ("grotto_shell_altar", 48, 26, 3, "core"), ("grotto_shell_altar", 69, 26, 3, "core"), ("az_naga_banner", 38, 21, 4, "core"), ("az_naga_banner", 79, 21, 4, "core"),
        ("dh_book_stand", 64, 14, 2, "core"),
        ("grotto_fishing_net", 20, 82, 3, "core"), ("grotto_barrel_stack", 98, 80, 3, "core"), ("grotto_glow_coral", 16, 58, 4, "core"), ("grotto_glow_coral", 100, 58, 4, "core"),
        ("dh_wrecked_skiff", 92, 48, 4, "core"), ("grotto_naga_warrior_statue", 28, 50, 5, "core"),
    ])

#: every grave has its leaves
_graves = []
for _x, _y in [(x, y) for x in (14, 24) for y in (44, 58, 72, 86)] + [(x, y) for x in (96, 106) for y in (44, 58, 72, 86)]:
    _graves += [("sm_sarcophagus", _x, _y, 3, "core"), ("dh_leaf_pile", _x, _y + 3, 2, False)]
P_VAULT = _plan(
    VAULT, 1023, size=(120, 124), door=(60, 123), start=(60, 119),
    desc="The garrison's crypt under the Silent Barrow, laid out like a cloister. It's clean, and the lamps are lit, and somebody's put fresh red "
         "leaves on every grave. You didn't pass any trees on the way down.",
    rooms={
        "The Stair Foot": room(rect(50, 106, 70, 118, 1), "paving", edge=[]),
        "The Nave": room(rect(52, 88, 68, 106), "paving", edge=[]),
        "The South Walk": room(rect(36, 80, 84, 90, 1), "paving", edge=[]), "The North Walk": room(rect(36, 40, 84, 50, 1), "paving", edge=[]),
        "The West Walk": room(rect(36, 48, 46, 82, 1), "paving", edge=[]), "The East Walk": room(rect(74, 48, 84, 82, 1), "paving", edge=[]),
        "The West Hall": room(rect(7, 38, 30, 92, 1), "moss", edge=[]), "The East Hall": room(rect(90, 38, 113, 92, 1), "moss", edge=[]),
        "The Ossuary": room(lobes((60, 65, 11, 11)), "moon", edge=[]),
        "The Warden's Tomb": room(rect(40, 8, 80, 32, 3), "marble", "wall_tomb", []),
    },
    links=[([(60, 44), (60, 24)], 9, "marble"), ([(26, 44), (42, 44)], 7, "paving"), ([(26, 86), (42, 86)], 7, "paving"), ([(78, 44), (94, 44)], 7, "paving"),
           ([(78, 86), (94, 86)], 7, "paving"), ([(60, 82), (60, 72)], 7, "moon"), ([(60, 58), (60, 48)], 7, "moon"), ([(44, 65), (52, 65)], 6, "moon"), ([(68, 65), (76, 65)], 6, "moon")],
    floors={"paving": (AZ + "highborne_paving", .76), "moss": (AZ + "mossy_flag", .78), "moon": (AZ + "moon_mosaic", .78), "marble": (AZ + "marble_terrace", .80)},
    walls={"wall": (AZ + "lichen_stone", .58), "wall_tomb": (CS + "gro_temple_wall_a", .76)},
    bosses=[(60, 20, "Warden Isilien")], final="Warden Isilien", chests=[(12, 90), (108, 90), (108, 40)],
    effects=_air("light_cave_skylight", 0.22, sprites=["p_wisp_light"], count=5, size=0.45, fall=-8, wind=3, sway=14, spin=0),
    dressing=_graves + [
        ("dh_toppled_ranger", 60, 13, 4, "core"), ("dh_founder_statue", 47, 14, 5, "core"), ("dh_founder_statue", 74, 14, 5, "core"), ("dh_leaf_pile", 60, 16, 2, False),
        ("dh_memorial_stone", 49, 28, 3, "core"), ("dh_memorial_stone", 72, 28, 3, "core"), ("dh_weapon_rack", 44, 22, 3, "core"), ("dh_conclave_banner", 77, 21, 4, "core"),
        ("dh_rune_circle", 60, 66, 5, False),
        *[("dh_spirit_lantern", x, y, 4, "core") for x, y in ((40, 47), (80, 47), (40, 84), (80, 84), (54, 92), (67, 92), (19, 65), (101, 65), (53, 112), (67, 112))],
        *[("dh_bench", x, 65, 3, "core") for x in (40, 80)], ("dh_handcart", 28, 40, 3, "core"), ("dh_leaf_pile", 28, 42, 2, False),
    ])

#: every shell he's grown out of, smallest first
_molts = [("grotto_crab_molt", 22 + 13 * i, 60, h, "core") for i, h in enumerate((2, 3, 4, 5, 6, 7))]
P_HOLLOW = _plan(
    HOLLOW, 1027, size=(130, 132), door=(65, 131), start=(65, 127),
    desc="The naga's hold under the shore: one wide shelf after another, going down into the sea, and every one of them's a bit wetter than the last. "
         "Somebody's lined up a row of crab shells along the second, and they get bigger.",
    rooms={
        "The Dry Shelf": room(rect(30, 106, 100, 120, 2), "silt"),
        "The Second Shelf": room(rect(12, 50, 106, 72, 3), "kelp", edge=[]),
        "The First Shelf": room(rect(18, 80, 112, 98, 3), "silt"),
        "The Crab's Pool": room(lobes((116, 60, 11, 15)), "kelp", "wall_coral", []),
        "The Throne Pool": room(lobes((62, 24, 34, 18)), "throne", "wall_coral", []),
    },
    links=[([(36, 112), (30, 90)], 10, "silt"), ([(94, 112), (100, 90)], 10, "silt"), ([(24, 92), (22, 64)], 10, "kelp"), ([(98, 92), (96, 66)], 10, "kelp"),
           ([(26, 56), (38, 32)], 10, "kelp"), ([(94, 54), (84, 34)], 10, "kelp"), ([(104, 60), (112, 60)], 9, "kelp"), ([(62, 108), (62, 92)], 8, "silt"), ([(62, 84), (62, 66)], 8, "kelp")],
    floors={"silt": (AZ + "shell_silt", .80), "kelp": (CS + "gro_kelp_floor_a", .86), "throne": (CS + "gro_temple_floor_a", .84)},
    walls={"wall": (CS + "gro_cave_wall_a", .72), "wall_coral": (CS + "gro_coral_wall_a", .76)},
    pools=[(46, 88, 9, 4, 0), (80, 88, 9, 4, 0), (42, 67, 10, 3, 0), (78, 67, 10, 3, 0), (42, 22, 9, 7, 0), (82, 22, 9, 7, 0)],
    water=(CS + "gro_tidepool_a", .80, CS + "gro_deep_floor_a", .84), glows=[("pool", (100, 200, 230), 2.4, .32)],
    bosses=[(62, 24, "Sea-Witch Ilthessa"), (116, 60, "Old Saltspine")], final="Sea-Witch Ilthessa", chests=[(40, 114), (18, 54), (106, 84)],
    edge=_SHORE, bits=[("grotto_tide_pool", 1), ("den_rock_rubble", 1)], effects=_air("light_crystal_cave", 0.26, **_BUBBLES),
    dressing=_molts + [
        ("grotto_naga_throne", 62, 12, 6, "core"), ("dh_lightwell_dark", 62, 33, 3, "core"), ("grotto_naga_warrior_statue", 52, 14, 5, "core"), ("grotto_naga_warrior_statue", 73, 14, 5, "core"),
        ("grotto_blue_brazier", 53, 33, 3, "core"), ("grotto_blue_brazier", 71, 33, 3, "core"), ("grotto_naga_rune_stone", 34, 30, 4, "core"), ("grotto_naga_rune_stone", 90, 30, 4, "core"),
        ("grotto_crab_nest", 111, 50, 3, "core"), ("grotto_crab_nest", 121, 68, 3, "core"), ("grotto_fishing_net", 108, 68, 3, "core"),
        ("dh_naga_totem", 40, 112, 4, "core"), ("dh_naga_totem", 88, 112, 4, "core"), ("grotto_ship_bow", 65, 112, 4, "core"), ("grotto_glow_coral", 24, 84, 4, "core"),
        ("grotto_glow_coral", 106, 92, 4, "core"), ("az_naga_banner", 18, 60, 4, "core"), ("az_naga_banner", 62, 54, 4, "core"),
    ])

#: the same page, over and over
_pages = [("dh_book_stand", x, y, 3, "core") for x in (90, 98, 106) for y in (52, 60, 68, 76, 84)]
P_DEEP = _plan(
    DEEP, 1031, size=(124, 126), door=(62, 125), start=(62, 121),
    desc="The old works under the Lightwell, square and white and very quiet. There's water down one side and an archive down the other, and all "
         "the books in it are open. The light's coming from the wrong direction.",
    rooms={
        "The Undercroft": room(rect(42, 100, 82, 116, 2), "marble"),
        "The Cistern Gallery": room(rect(10, 44, 42, 94, 2), "paving", edge=[("temple_column", 4), ("vz_drowned_shelf", 3), ("az_glow_shrooms", 2)]),
        "The Archive": room(rect(82, 44, 114, 94, 2), "violet", edge=[]),
        "The Middle Works": room(rect(52, 58, 72, 84, 2), "paving", edge=[]),
        "The Conduit Hall": room(rect(10, 28, 114, 40, 1), "marble", edge=[]),
        "The Font": room(lobes((62, 14, 26, 11)), "glass", "wall_font", []),
    },
    links=[([(48, 104), (28, 90)], 9, "marble"), ([(76, 104), (96, 90)], 9, "marble"), ([(26, 48), (26, 36)], 9, "paving"), ([(98, 48), (98, 36)], 9, "violet"),
           ([(62, 34), (62, 18)], 11, "glass"), ([(62, 104), (62, 80)], 9, "paving"), ([(62, 62), (62, 38)], 9, "paving"), ([(40, 71), (54, 71)], 7, "paving"), ([(70, 71), (84, 71)], 7, "violet")],
    floors={"marble": (AZ + "marble_terrace", .78), "paving": (AZ + "highborne_paving", .78), "violet": (AZ + "violet_tile", .76), "glass": (AZ + "crystal_glass", .78)},
    walls={"wall": (CS + "gro_temple_wall_a", .70), "wall_font": (CS + "bfd_temple_wall_a", .76)},
    pools=[(26, 58, 7, 6, 0), (26, 80, 7, 6, 0)], water=(AZ + "arcane_water", .90, AZ + "arcane_water", .66), glows=[("pool", (130, 170, 255), 2.8, .40)],
    bosses=[(62, 15, "The Starved Light"), (102, 68, "Archivist Lorethas")], final="The Starved Light", chests=[(14, 90), (110, 34), (14, 34)], bits=[("den_rock_rubble", 1)],
    effects=_air("light_arcane_shimmer", 0.3, sprites=["p_mote_arcane", "p_mana_spark"], count=7, size=0.4, fall=-10, wind=2, sway=12, spin=30),
    dressing=_pages + [
        ("wizard_desk", 102, 64, 4, "core"), ("vz_drowned_shelf", 88, 48, 4, "core"), ("vz_drowned_shelf", 109, 48, 4, "core"), ("dh_spirit_lantern", 111, 60, 4, "core"), ("dh_spirit_lantern", 111, 80, 4, "core"),
        # the font: the well's root, gone out, with every lamp in the place turned to it
        ("dh_lightwell_dark", 62, 11, 5, "core"), *[("dh_spirit_lantern", x, y, 4, "core") for x, y in ((44, 11), (50, 20), (75, 20), (81, 11))],
        ("dh_wardstone_broken", 42, 34, 4, "core"), ("dh_wardstone_broken", 82, 34, 4, "core"), ("dh_wardstone_lit", 22, 33, 4, "core"), ("dh_wardstone_lit", 104, 33, 4, "core"),
        ("az_leyline_node", 62, 72, 6, "core"), ("az_mana_tower", 48, 108, 6, "core"), ("az_mana_tower", 77, 108, 6, "core"), ("vz_fallen_chandelier", 62, 88, 3, "core"),
        ("dh_runed_obelisk", 55, 104, 4, "core"), ("dh_runed_obelisk", 69, 104, 4, "core"),
    ])

KIT = CaveKit("dawnhaven", {GROTTO: P_GROTTO, VAULT: P_VAULT, HOLLOW: P_HOLLOW, DEEP: P_DEEP})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
