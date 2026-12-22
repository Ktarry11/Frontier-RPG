"""
Hand-built Arathi caves: one in each half of the moor and three out in the archipelago (Kyle, 1 Nov 2026: "We can have 1 cave in each
zone... we have an archipelago there as well full of pirates and two sea caves"). Caves, not dungeons: two bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False). Kyle, 10 Nov 2026, on the props: "Keep the ones that tell you where you
are, drop filler". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  BOULDER'GOR          Arathi West (44,34), 28-33. THE PIT, with a lip built round it and room for a crowd. What you remember: he's kept a weapon
                       off everybody he's beaten, and they're racked all the way round.
  BOULDERFIST HALL     Arathi Central (38,40), 33-37. THE HUB. A feast hall with a den at each corner. What you remember: they've sat a stone
                       giant down at the head of the table, and given it the biggest plate.
  THE DROWNED BARROW   Arathi East (34,38), 37-40. THE STAIR. A long tomb going down into the water. What you remember: the lamps are lit all the
                       way down, and they're still lit under the water.
  WRACKLINE HOLD       Arathi East (150,60), 37-40. THE SHELVES. Dock, cargo shelf, crew's quarters. What you remember: the Bloodsail gave Vane a
                       cave instead of a ship, so she's built the front half of one onto the end of it, wheel and all.
  THE TIDEWRACK        Arathi East (160,132), 37-40. THE SUMP. One big flooded round with wreckage in the middle. What you remember: every bell off
                       every ship it's ever pulled down is hung up round the edge.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

GOR, HALL, BARROW, HOLD, WRACK = "Boulder'gor", "Boulderfist Hall", "The Drowned Barrow", "Wrackline Hold", "The Tidewrack"
CAVES = (GOR, HALL, BARROW, HOLD, WRACK)
SLUG = {GOR: "bouldergor", HALL: "boulderfist_hall", BARROW: "drowned_barrow", HOLD: "wrackline_hold", WRACK: "tidewrack"}
BAKED = {n: f"assets/tiles/arathi_caves/{d}/baked" for n, d in
         ((GOR, "bouldergor"), (HALL, "boulderfist"), (BARROW, "barrow"), (HOLD, "wrackline"), (WRACK, "tidewrack"))}
PARENT = {GOR: "Arathi West", HALL: "Arathi Central", BARROW: "Arathi East", HOLD: "Arathi East", WRACK: "Arathi East"}
CS, TF, SP, SN = "caves/seamless/", "tirisfal/materials/tf_", "silverpine/materials/sp_", "southern_needles/materials/sn_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_OGRE = [("fe_ogre_skull_totem", 4), ("fe_bone_pile", 3), ("den_stalagmite_pair", 4), ("vot_hide_rack", 3), ("fe_woodpile", 3), ("den_nest_mound", 3)]
#: a weapon off everybody he's beaten
_racks = [("bbc_weapon_rack", round(70 + 33 * math.cos(math.radians(a))), round(45 + 21 * math.sin(math.radians(a))), 4, "core") for a in (20, 50, 130, 160, 200, 230, 270, 310, 340)]
P_GOR = _plan(
    GOR, 1291, size=(140, 128), door=(70, 127), start=(70, 123),
    desc="The near end of the ogre problem. There's a hall for sleeping in and there's a pit for fighting in, and there's a lip built round the pit so that nobody "
         "in the front row falls into it.",
    rooms={
        "The Mouth": room(lobes((70, 112, 17, 10)), "dirt"),
        "The Sleeping Hall": room(lobes((36, 90, 25, 17)), "nest"),
        "The Larder": room(lobes((108, 92, 21, 15)), "nest"),
        "The Pit": room(lobes((70, 45, 45, 30)), "stone", edge=[]),
        "_sand": room(lobes((70, 45, 25, 15)), "sand", edge=[]),
    },
    links=[([(60, 108), (46, 98)], 12, "dirt"), ([(80, 108), (96, 98)], 12, "dirt"), ([(70, 104), (70, 70)], 14, "dirt"), ([(36, 76), (44, 62)], 12, "stone"), ([(108, 80), (98, 62)], 12, "stone")],
    floors={"dirt": (TF + "graveyard_earth", .66), "nest": (SP + "worgen_den", .74), "stone": (SP + "rocky_ground", .66), "sand": (SN + "camp_dirt", .66)},
    walls={"wall": (SP + "rock_wall", .60)},
    bosses=[(70, 44, "Gor'mok the Pit Chief"), (110, 90, "Gruln Stonejaw")], final="Gor'mok the Pit Chief", chests=[(20, 92), (122, 94), (70, 20)],
    edge=_OGRE, bits=[("den_rock_rubble", 1)],
    dressing=_racks + [
        ("fe_ogre_bonfire", 50, 32, 4, "core"), ("fe_ogre_bonfire", 91, 32, 4, "core"), ("ds_gelkis_drum", 50, 60, 4, "core"), ("ds_gelkis_drum", 91, 60, 4, "core"), ("bbc_throne", 70, 21, 5, "core"), ("skull_pile", 60, 22, 3, "core"), ("skull_pile", 81, 22, 3, "core"),
        ("fe_ogre_bonfire", 36, 90, 4, "core"), ("den_nest_mound", 26, 84, 4, "core"), ("den_nest_mound", 46, 84, 4, "core"), ("den_nest_mound", 28, 100, 4, "core"), ("fe_ogre_spit", 102, 86, 5, "core"), ("dw_carcass_heap", 118, 86, 4, "core"), ("fe_smokehouse", 98, 100, 4, "core"),
    ])

P_HALL = _plan(
    HALL, 1297, size=(148, 138), door=(74, 137), start=(74, 133),
    desc="The Boulderfist's hall, and it's a proper hall, with a table down it. There's somebody very large at the head of the table who hasn't moved since you came in.",
    rooms={
        "The Doorway": room(lobes((74, 122, 18, 9)), "dirt", edge=[]),
        "The Feast Hall": room(rect(40, 44, 108, 96, 7), "stone", edge=[]),
        "The Shamans' Den": room(lobes((22, 34, 17, 17)), "ritual", edge=[("stv_troll_brazier", 4), ("fe_ogre_skull_totem", 4), ("den_stalagmite_pair", 4), ("ds_spirit_cairn", 4)]),
        "The Maulers' Den": room(lobes((126, 34, 17, 17)), "nest", edge=[("bbc_weapon_rack", 4), ("den_nest_mound", 3), ("skull_pile", 3), ("vot_hide_rack", 3)]),
        "The Kitchen": room(lobes((22, 100, 17, 15)), "nest", edge=[("fe_ogre_spit", 4), ("dw_carcass_heap", 3), ("fe_woodpile", 3)]),
        "The Sentinels' Den": room(lobes((126, 100, 17, 15)), "stone", edge=[("sk_dormant_golem", 4), ("kh_quarry_blocks", 3), ("bbc_chains", 4)]),
        "The High End": room(lobes((74, 22, 27, 14)), "stone", edge=[]),
    },
    links=[([(74, 118), (74, 90)], 14, "dirt"), ([(34, 44), (46, 54)], 12, "stone"), ([(114, 44), (102, 54)], 12, "stone"), ([(34, 94), (46, 86)], 12, "stone"), ([(114, 94), (102, 86)], 12, "stone"), ([(74, 50), (74, 28)], 15, "stone"),
           ([(36, 28), (52, 24)], 10, "stone"), ([(112, 28), (96, 24)], 10, "stone")],
    floors={"dirt": (TF + "graveyard_earth", .66), "stone": (SP + "old_cobble", .68), "nest": (SP + "worgen_den", .74), "ritual": (TF + "ritual_floor", .62)},
    walls={"wall": (SP + "rock_wall", .58)},
    bosses=[(74, 20, "Boulderfist Hal'dun"), (74, 88, "Mauler Krakk")], final="Boulderfist Hal'dun", chests=[(14, 104), (134, 104), (134, 28)], bits=[("den_leg_bones", 1)],
    dressing=[
        # the table, and who's at the head of it
        ("sk_dormant_golem", 74, 52, 7, "core"), *[("dw_mess_table", x, y, 6, "core") for x, y in ((74, 61), (74, 70), (74, 79))], ("dw_ogre_cookpot", 62, 56, 4, "core"), ("dw_ogre_cookpot", 87, 56, 4, "core"),
        ("fe_ogre_bonfire", 54, 70, 6, "core"), ("fe_ogre_bonfire", 95, 70, 6, "core"), *[("dw_ogre_banner", x, y, 5, "core") for x, y in ((46, 54), (102, 54), (46, 90), (102, 90))],
        ("bbc_throne", 74, 11, 6, "core"), ("stv_troll_brazier", 60, 16, 4, "core"), ("stv_troll_brazier", 89, 16, 4, "core"), ("fe_ogre_skull_totem", 54, 26, 4, "core"), ("fe_ogre_skull_totem", 95, 26, 4, "core"),
        ("rf_cult_circle", 22, 34, 6, False),
    ])

#: his lamps, down the stair and on under the water
_lamps = [("dh_spirit_lantern", x, y, 4, "core") for y in (112, 98, 84, 70, 56, 42, 30) for x in (58, 83)]
_niches = [("sm_sarcophagus", x, y, 3, "core") for y in (62, 78, 94) for x in (20, 32, 110, 122)]
P_BARROW = _plan(
    BARROW, 1301, size=(142, 134), door=(71, 133), start=(71, 129),
    desc="The old Arathor tomb, going down in long steps until the sea's got it. Every lamp on the stair's lit. You can see them carrying on, down under the "
         "water, still burning.",
    rooms={
        "The Head of the Stair": room(rect(52, 104, 90, 122, 2), "marble", edge=[]),
        "The Long Stair": room(rect(52, 40, 90, 108, 1), "crypt", edge=[]),
        "The West Niches": room(rect(10, 52, 42, 102, 2), "bone", edge=[]),
        "The East Niches": room(rect(100, 52, 132, 102, 2), "bone", edge=[]),
        "The Drowned Vault": room(lobes((71, 26, 44, 19)), "crypt", "wall_deep", []),
    },
    links=[*[([(38, y), (56, y)], 9, "bone") for y in (62, 92)], *[([(86, y), (104, y)], 9, "bone") for y in (62, 92)], ([(24, 56), (34, 34)], 10, "crypt"), ([(118, 56), (108, 34)], 10, "crypt")],
    floors={"marble": (TF + "mausoleum_marble", .70), "crypt": (TF + "crypt_floor", .72), "bone": (TF + "bone_dirt", .66)},
    walls={"wall": (TF + "crypt_wall", .56), "wall_deep": (TF + "ossuary_wall", .52)},
    pools=[(71, 66, 9, 8, 0), (71, 45, 13, 9, 0), (71, 26, 26, 11, 0)], water=(SP + "sea_shallow", .74, SP + "sea_deep", .64), glows=[("pool", (110, 170, 200), 2.0, .22)],
    bosses=[(71, 108, "The Barrow Warden"), (71, 36, "Thane Aldric's Shade")], final="Thane Aldric's Shade", chests=[(16, 98), (126, 98), (34, 24)], bits=[("den_leg_bones", 1)],
    dressing=_lamps + _niches + [
        ("dh_toppled_ranger", 71, 14, 5, "core"), ("temple_column", 40, 20, 5, "core"), ("temple_column", 103, 20, 5, "core"), ("broken_column", 46, 34, 4, "core"), ("broken_column", 97, 34, 4, "core"), ("sm_sarcophagus", 56, 16, 4, "core"), ("sm_sarcophagus", 87, 16, 4, "core"),
        ("dh_memorial_stone", 56, 118, 3, "core"), ("dh_memorial_stone", 86, 118, 3, "core"), *[("grotto_kelp_stalks", x, y, 3, "core") for x, y in ((55, 48), (88, 50), (36, 28), (106, 28))], ("spirit_brazier", 26, 56, 3, "core"), ("spirit_brazier", 116, 56, 3, "core"),
    ])

_SHIP = [("stv_crate_stack", 3), ("stv_barrel_stack", 3), ("stv_rope_coil", 2), ("stv_fish_net", 3), ("stv_dock_lantern", 4), ("stv_crate_tarp", 4), ("stv_lobster_pots", 2)]
P_HOLD = _plan(
    HOLD, 1303, size=(152, 136), door=(30, 135), start=(30, 131),
    desc="Captain Vane's hold: a dock at the bottom, the cargo above it, and the crew above that. They gave her a cave when she'd asked for a ship. You can see "
         "what she's done about it from here.",
    rooms={
        "The Smugglers' Door": room(lobes((30, 118, 18, 11)), "sand"),
        "The Dock": room(rect(14, 78, 100, 110, 3), "deck", edge=[]),
        "The Cargo Shelf": room(rect(104, 56, 142, 112, 2), "deck", edge=_SHIP),
        "The Dry Shelf": room(rect(12, 48, 50, 70, 2), "sand", edge=[]),
        "The Quarterdeck": room(lobes((78, 28, 50, 19)), "deck", "wall_coral", []),
    },
    links=[([(30, 112), (32, 100)], 13, "sand"), ([(96, 94), (110, 90)], 13, "deck"), ([(122, 60), (112, 36)], 13, "deck"), ([(30, 82), (30, 64)], 12, "sand"), ([(38, 52), (50, 34)], 12, "deck"), ([(76, 82), (78, 42)], 13, "deck")],
    floors={"sand": (CS + "gro_sand_a", .72), "deck": (CS + "gro_deck_a", .78)},
    walls={"wall": (CS + "gro_cave_wall_a", .68), "wall_coral": (CS + "gro_coral_wall_a", .66)},
    pools=[(44, 95, 14, 7, 0), (78, 97, 13, 7, 0)], water=(CS + "gro_tidepool_a", .84, CS + "gro_deep_floor_a", .80), glows=[("pool", (110, 205, 220), 2.4, .28)],
    bosses=[(78, 32, "Captain Mory Vane"), (30, 59, "Ledger-Keeper Ashkin")], final="Captain Mory Vane", chests=[(136, 106), (16, 52), (116, 20)], bits=[],
    dressing=[
        # her ship, what there is of it
        ("grotto_ship_bow", 78, 16, 9, "core"), ("grotto_ship_wheel", 78, 25, 4, "core"), ("stv_broken_mast", 62, 18, 7, "core"), ("stv_broken_mast", 95, 18, 7, "core"), *[("grotto_ship_cannon", x, 40, 3, "core") for x in (58, 66, 90, 98)], ("grotto_anchor", 46, 26, 5, "core"), ("stv_ships_bell", 88, 24, 4, "core"),
        ("stv_strongbox", 110, 28, 3, "core"), ("stv_lamp_cluster", 112, 34, 4, "core"), ("stv_lamp_cluster", 48, 36, 4, "core"),
        # the purser's
        ("bbc_warlock_desk", 30, 52, 4, "core"), ("bbc_bookshelf", 20, 52, 4, "core"), ("bbc_bookshelf", 42, 52, 4, "core"), ("stv_strongbox", 18, 64, 2, "core"), ("stv_dock_lantern", 40, 64, 4, "core"), ("dh_bedrolls", 22, 60, 2, "core"),
        # the dock
        ("stv_rowboat", 61, 88, 4, "core"), ("stv_dock_crane", 88, 84, 5, "core"), ("stv_gangplank", 61, 104, 4, "core"), *[("stv_bollard", x, 86, 2, "core") for x in (32, 56, 68, 90)], *[("stv_dock_lantern", x, 82, 4, "core") for x in (22, 48, 76)], ("stv_boat_wreck", 92, 106, 4, "core"), ("stv_fish_rack", 22, 106, 4, "core"),
    ])

#: a bell off everything it's pulled down
_bells = [("stv_ships_bell", round(72 + 47 * math.cos(math.radians(a))), round(52 + 32 * math.sin(math.radians(a))) + 2, 4, "core") for a in range(0, 360, 30) if a != 90]
P_WRACK = _plan(
    WRACK, 1307, size=(144, 126), door=(72, 125), start=(72, 121),
    desc="One great round cave with the tide in it, and in the middle of it a heap of chain and spar and hull that goes up and down as if it was breathing. When it moves, "
         "all the bells ring.",
    rooms={
        "The Sea Door": room(lobes((72, 108, 20, 10)), "sand", edge=[("stv_driftwood", 3), ("stv_sea_stack", 4), ("grotto_kelp_stalks", 3), ("stv_wreck_bow", 4)]),
        "The Sump": room(lobes((72, 52, 56, 40)), "sand", edge=[]),
        "_heap": room(lobes((72, 52, 18, 12)), "wreck", edge=[]),
        "Brinemaw's Pool": room(lobes((22, 104, 17, 13)), "pearl", "wall_coral", [("grotto_giant_clam", 3), ("grotto_glow_coral", 4), ("grotto_crab_nest", 3), ("stv_sea_fans", 3)]),
    },
    links=[([(72, 102), (72, 84)], 15, "sand"), ([(54, 108), (34, 106)], 12, "sand"), ([(22, 94), (32, 74)], 12, "pearl")],
    floors={"sand": (CS + "gro_sand_a", .72), "wreck": (CS + "gro_deck_a", .70), "pearl": (CS + "gro_pearl_floor_a", .70)},
    walls={"wall": (CS + "gro_cave_wall_a", .68), "wall_coral": (CS + "gro_coral_wall_a", .72)},
    pools=[(46, 38, 15, 10, 0), (98, 38, 15, 10, 0), (46, 68, 15, 9, 0), (98, 68, 15, 9, 0)], water=(CS + "gro_tidepool_a", .84, CS + "gro_deep_floor_a", .80), glows=[("pool", (110, 205, 220), 2.6, .30)],
    bosses=[(72, 54, "The Wrack-Drowned"), (22, 104, "Brinemaw")], final="The Wrack-Drowned", chests=[(12, 98), (72, 18), (122, 52)], bits=[("den_leg_bones", 1)],
    dressing=_bells + [
        ("stv_wreck_hull", 62, 47, 6, "core"), ("stv_wreck_bow", 84, 48, 6, "core"), ("stv_chain_heap", 62, 60, 4, "core"), ("stv_anchor", 84, 61, 5, "core"), ("stv_broken_mast", 73, 43, 7, "core"), ("grotto_pirate_skeletons", 72, 24, 3, "core"), ("grotto_serpent_skeleton", 22, 48, 4, "core"), ("stv_boat_wreck", 118, 62, 5, "core"),
        ("stv_boat_wreck", 72, 80, 4, "core"),
    ])

KIT = CaveKit("arathi", {GOR: P_GOR, HALL: P_HALL, BARROW: P_BARROW, HOLD: P_HOLD, WRACK: P_WRACK})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate


def generate_bouldergor():
    return generate(GOR)


def generate_boulderfist_hall():
    return generate(HALL)


def generate_drowned_barrow():
    return generate(BARROW)


def generate_wrackline_hold():
    return generate(HOLD)


def generate_tidewrack():
    return generate(WRACK)
