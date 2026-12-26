"""
Hand-built Winterspring's three caves (docs/winterspring_brief.md, "Caves"). Caves, not dungeons: bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Kyle, 4 Dec 2026: "About 1 cave per east, west, and 2 in the
north", then "Have the northern cave have 2 entrances to one large cave system", and "make it have a few boss spawns". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  THE FROSTFIRE GROTTO   under Frostfire Hot Springs, Winterspring West (130,152), 55-57. THE BATHS. Five hot basins on a wide steaming
                         floor under the vent. What you remember: the Winterfall have made it a bath-house. There are hides hung up to
                         dry and a rack of herbs, and each bath's hotter than the last, and somebody's still sat in the fifth one.
  THE ICE THISTLE CAVES  under the Ice Thistle Hills, Winterspring East (170,140), 56-58. THE PAW. The heel, the great pad, and four toes
                         above it. What you remember: there's a merchant's cart parked in the middle of the pad with nothing on it.
                         Icemaw had it dragged in so the young ones could practise.
  THE WINTERFALL DEEPS   under Winterspring North, two doors (44,148) and (156,148), 58-60. THE ARCH. A big den up from each door, the Rot
                         Hollow where they meet, the Throat, and the Ice Cavern. Come in one door and out the other. What you remember:
                         the cups. They're set out in a line from both dens to Grumbar's pot, and every one's been filled for whoever's next.
  THE LONG THAW          in the bowl of Frostsaber Rock, Winterspring North (45,29). Nobody fights in here. Atlas lives in it, with Helada
                         (world/prestige.py). What you remember: the pool. It's frozen hard and as clear as glass, and there are stars in
                         it, and they aren't the ones that are over your head. And the far corner.

HARD CONTRACTS (world/portal_manager.py): the doors and the starts in each plan, and the Deeps' second door (EAST_DOOR).
THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

GROTTO, THISTLE, DEEPS, THAW = "The Frostfire Grotto", "The Ice Thistle Caves", "The Winterfall Deeps", "The Long Thaw"
CAVES = (GROTTO, THISTLE, DEEPS, THAW)
SLUG = {GROTTO: "frostfire_grotto", THISTLE: "ice_thistle_caves", DEEPS: "winterfall_deeps", THAW: "long_thaw"}
BAKED = {n: f"assets/tiles/winterspring/baked_{SLUG[n]}" for n in CAVES}
PARENT = {GROTTO: "Winterspring West", THISTLE: "Winterspring East", DEEPS: "Winterspring North", THAW: "Winterspring North"}
#: the Deeps' second way in, and where you stand
EAST_DOOR, EAST_START = (146, 143), (146, 139)
STM, UD, CS, AZ = "stonetalon/materials/st_", "underdark/materials/ud_", "caves/seamless/", "azshara/ground/az_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_STEAM = [("st_steam_vents", 4), ("tm_herb_rack", 3), ("st_fumarole", 4), ("tm_supply_cache", 4), ("fr_spore_vent", 3), ("tm_woodpile", 3), ("tm_smoke_pot", 3)]
P_GROTTO = _plan(
    GROTTO, 1171, size=(140, 130), door=(70, 129), start=(70, 125),
    desc="Steam caves under the hot springs, warm and dripping in the middle of the snow. There are hides hung up to dry, and somebody's put herbs in "
         "the water. The baths get hotter the further round you go.",
    rooms={
        "The Middle Basin": room(lobes((70, 104, 22, 15)), "gravel"),
        "The Western Basins": room(lobes((30, 88, 19, 16), (24, 54, 17, 15)), "steam"),
        "The Eastern Basins": room(lobes((110, 88, 19, 16), (116, 54, 17, 15)), "steam"),
        "The Bath House": room(lobes((70, 66, 27, 19)), "gravel", edge=[]),
        "The Vent": room(lobes((70, 24, 31, 16)), "sulphur", "wall_crust", []),
    },
    links=[([(56, 102), (42, 94)], 12, "gravel"), ([(84, 102), (98, 94)], 12, "gravel"), ([(70, 94), (70, 80)], 13, "gravel"), ([(28, 76), (26, 66)], 13, "steam"), ([(112, 76), (114, 66)], 13, "steam"),
           ([(38, 56), (50, 62)], 10, "steam"), ([(102, 56), (90, 62)], 10, "steam"), ([(70, 52), (70, 34)], 13, "sulphur"), ([(28, 44), (34, 30), (48, 26)], 10, "sulphur"), ([(112, 44), (106, 30), (92, 26)], 10, "sulphur")],
    floors={"gravel": (STM + "creek_gravel", .76), "steam": (STM + "steaming_ground", .78), "sulphur": (STM + "pumice_gravel", .68)},
    walls={"wall": (STM + "basalt_cliff", .70), "wall_crust": (STM + "sandstone_cliff", .60)},
    pools=[(70, 107, 9, 5.5, 0), (28, 90, 9, 6.5, 0), (22, 53, 8, 6.5, 0), (112, 90, 9, 6.5, 0), (118, 52, 9, 7, 0)], water=(UD + "pool_shallow", .94, UD + "pool_deep", .90), glows=[("pool", (160, 235, 230), 3.0, .34)],
    bosses=[(70, 24, "Ragepaw the Steam-Mad"), (106, 58, "The Scalding Spring")], final="Ragepaw the Steam-Mad", chests=[(12, 50), (126, 92), (92, 16)],
    edge=_STEAM, bits=[("den_rock_rubble", 1)],
    dressing=[
        # the bath-house
        *[("ps_hide_rack", x, y, 3, "core") for x, y in ((50, 56), (62, 52), (80, 52), (91, 56))], ("tm_bonfire_pit", 70, 66, 6, "core"), ("tm_herb_rack", 54, 76, 3, "core"), ("tm_herb_rack", 86, 76, 3, "core"), ("tm_honey_store", 48, 68, 5, "core"),
        ("tm_market_stall", 92, 69, 5, "core"), ("tm_candle_stand", 62, 78, 3, "core"), ("tm_candle_stand", 79, 78, 3, "core"),
        # the fifth bath, and who's in it
        ("den_dead_recruit", 124, 48, 2, "core"), ("den_leg_bones", 112, 46, 2, False), ("den_leg_bones", 126, 58, 2, False), ("st_steam_vents", 128, 46, 4, "core"), ("st_steam_vents", 108, 46, 4, "core"),
        # the vent
        ("st_fumarole", 70, 13, 7, "core"), ("st_fumarole", 52, 18, 5, "core"), ("st_fumarole", 89, 18, 5, "core"), ("fr_corrupt_totem", 58, 30, 5, "core"), ("fr_corrupt_totem", 83, 30, 5, "core"), ("fw_deadwood_totem", 46, 24, 5, "core"),
        ("fw_deadwood_totem", 95, 26, 5, "core"), ("tm_war_banner", 63, 14, 4, "core"), ("tm_war_banner", 78, 14, 4, "core"),
    ])

_YETI = [("ps_snow_boulder", 4), ("ps_bone_heap_snow", 3), ("ud_ice_stalagmites", 4), ("ps_glacier_seracs", 5), ("den_nest_mound", 3), ("ps_frozen_dead_tree", 5)]
P_THISTLE = _plan(
    THISTLE, 1181, size=(144, 138), door=(72, 137), start=(72, 133),
    desc="The yetis' cave under the Ice Thistle Hills. It's the shape of a very big foot, if you could see it from above, and something's trodden the snow "
         "flat in the middle of it, round and round a cart.",
    rooms={
        "The Heel": room(lobes((72, 118, 19, 13)), "snow"),
        "The Pad": room(lobes((72, 82, 40, 24)), "snow", edge=[]),
        "The First Toe": room(lobes((18, 54, 14, 17)), "ice", "wall_ice"),
        "The Second Toe": room(lobes((52, 30, 15, 18)), "ice", "wall_ice"),
        "The Big Toe": room(lobes((94, 28, 19, 20)), "ice", "wall_ice", []),
        "The Far Toe": room(lobes((128, 58, 13, 16)), "ice", "wall_ice"),
    },
    links=[([(72, 110), (72, 96)], 16, "snow"), ([(42, 74), (26, 62)], 12, "ice"), ([(58, 64), (54, 44)], 12, "ice"), ([(86, 64), (92, 44)], 13, "ice"), ([(104, 74), (120, 66)], 12, "ice"),
           ([(22, 42), (40, 30)], 9, "ice"), ([(64, 24), (80, 24)], 9, "ice"), ([(110, 36), (124, 46)], 9, "ice")],
    floors={"snow": (UD + "snow_pack", .72), "ice": (UD + "ice_floor", .72)},
    walls={"wall": (UD + "frost_wall", .66), "wall_ice": (UD + "ice_wall", .70)},
    pools=[(48, 88, 7, 4.5, 0), (52, 32, 5, 4, 0)], water=(UD + "frozen_water", .92, UD + "frozen_water", .70), glows=[("pool", (150, 205, 255), 2.2, .24)],
    bosses=[(95, 28, "Matriarch Icemaw"), (127, 57, "Old Shatterhide")], final="Matriarch Icemaw", chests=[(12, 50), (48, 18), (106, 18)],
    edge=_YETI, bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
    dressing=[
        # the practice cart, and what's left of the practising
        ("vot_broken_cart", 72, 82, 5, "core"), ("ps_snow_boulder", 58, 76, 2, "core"), ("ps_snow_boulder", 87, 77, 2, "core"), ("ps_snow_boulder", 60, 92, 2, "core"), ("ps_snow_boulder", 86, 92, 2, "core"), ("cs_overturned_cart", 98, 86, 4, "core"),
        ("ps_painted_cave", 72, 63, 6, "core"), ("ud_frozen_crate", 38, 78, 3, "core"), ("ps_ice_boulder_frozen", 104, 94, 5, "core"), ("ps_mammoth_skull", 44, 98, 4, "core"), ("ps_stone_hearth", 72, 100, 3, "core"),
        # hers
        ("ps_mammoth_skull", 95, 13, 6, "core"), ("den_nest_mound", 84, 20, 4, "core"), ("den_nest_mound", 105, 26, 3, "core"), ("den_nest_mound", 84, 34, 3, "core"), ("cs_trunk_stack", 104, 36, 3, "core"), ("ps_bone_hut", 108, 14, 5, "core"),
        ("ud_ice_stalagmites", 80, 14, 5, "core"), ("ps_frozen_waterfall", 128, 45, 5, "core"),
    ])

_DEN = [("den_nest_mound", 3), ("tm_supply_cache", 4), ("tm_smoke_pot", 3), ("fw_deadwood_totem", 5), ("tm_woodpile", 3), ("ps_hide_rack", 3), ("fw_corrupted_log", 3), ("den_glow_mushrooms", 2)]
_ICE = [("ud_ice_stalagmites", 4), ("ps_glacier_seracs", 5), ("ps_snow_boulder", 3), ("ps_ice_boulder_frozen", 5)]
#: his cups, from both dens up to the pot
_cups = [("cs_offering_bowl", x, y, 2, "core") for x, y in ((46, 98), (53, 92), (60, 86), (66, 80), (134, 98), (127, 92), (120, 86), (114, 80))]
P_DEEPS = _plan(
    DEEPS, 1187, size=(180, 144), more_doors=[EAST_DOOR], door=(34, 143), start=(34, 139),
    desc="The Winterfall's deep dens, where the rot started. It's earth and roots down here, and warm, until you get past the hollow and it's ice. There's a "
         "line of cups on the floor, and somebody's filled every one.",
    rooms={
        "The West Dens": room(lobes((36, 118, 24, 17), (28, 88, 20, 17)), "earth"),
        "The East Dens": room(lobes((144, 118, 24, 17), (152, 88, 20, 17)), "earth"),
        "The Rot Hollow": room(lobes((90, 84, 32, 20)), "rot", "wall_rot", []),
        "The Warden's Burrow": room(lobes((30, 54, 17, 14)), "earth"),
        "The Thaw-Mother's Den": room(lobes((150, 54, 18, 14)), "frost", "wall_ice", _ICE),
        "The Low Road": room(lobes((90, 122, 26, 10)), "earth"),
        "The Throat": room(rect(76, 42, 104, 64, 3), "frost", "wall_ice", _ICE),
        "The Ice Cavern": room(lobes((90, 22, 44, 17)), "ice", "wall_ice", []),
    },
    links=[([(146, 143), (146, 139), (144, 118)], 6, "earth"), ([(44, 104), (66, 88)], 12, "rot"), ([(136, 104), (114, 88)], 12, "rot"), ([(28, 74), (30, 64)], 12, "earth"), ([(152, 74), (150, 64)], 12, "frost"),
           ([(56, 122), (70, 122)], 10, "earth"), ([(124, 122), (110, 122)], 10, "earth"), ([(90, 114), (90, 100)], 11, "rot"), ([(90, 68), (90, 34)], 15, "frost"), ([(42, 50), (54, 32)], 10, "frost"), ([(138, 50), (126, 32)], 10, "frost")],
    floors={"earth": ("silverpine/materials/sp_root_earth", .70), "rot": (AZ + "felrot_soil", .72), "ice": (UD + "ice_floor", .72), "frost": (UD + "frost_rock", .74)},
    walls={"wall": (UD + "rock_wall", .60), "wall_rot": (UD + "rock_wall", .46), "wall_ice": (UD + "ice_wall", .70)},
    pools=[(66, 20, 9, 6, 0), (114, 20, 9, 6, 0)], water=(UD + "frozen_water", .92, UD + "frozen_water", .68), glows=[("pool", (150, 205, 255), 2.2, .24)],
    bosses=[(90, 20, "High Chieftain Snowmaw"), (90, 82, "Grumbar the Rot-Speaker"), (90, 53, "Rimecaller Vosh"), (29, 54, "Den-Warden Ursok"), (151, 54, "The Thaw-Mother")], final="High Chieftain Snowmaw",
    chests=[(20, 48), (160, 92), (122, 14)],
    edge=_DEN, bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
    dressing=_cups + [
        # the pot
        ("dw_ooze_cauldron", 90, 74, 6, "core"), ("fr_corrupt_totem", 72, 76, 5, "core"), ("fr_corrupt_totem", 109, 76, 5, "core"), ("fw_fel_crystals", 66, 92, 4, "core"), ("fw_fel_crystals", 115, 92, 4, "core"), ("fw_corrupted_tree", 78, 70, 6, "core"), ("fw_corrupted_tree", 103, 70, 6, "core"),
        ("tm_drum_circle", 36, 116, 6, "core"), ("tm_bonfire_pit", 144, 116, 6, "core"), ("tm_great_totem", 26, 78, 5, "core"), ("tm_great_totem", 155, 78, 5, "core"),
        # the warden's
        ("tm_gate_guard_post", 20, 60, 4, "core"), ("tm_war_banner", 38, 46, 4, "core"), ("den_dead_recruit", 38, 60, 2, "core"),
        # the thaw-mother's
        ("ps_ice_hole", 150, 46, 5, "core"), ("ps_mammoth_skull", 162, 56, 4, "core"), ("ps_bone_heap_snow", 140, 60, 3, "core"),
        # the ice, and the ones it was called down on
        ("fz_bone_altar", 90, 11, 5, "core"), *[("ps_ice_boulder_frozen", x, y, 5, "core") for x, y in ((56, 26), (124, 27), (78, 12), (103, 12))], ("ps_glacier_seracs", 50, 16, 6, "core"), ("ps_glacier_seracs", 130, 16, 6, "core"), ("tm_war_banner", 84, 11, 4, "core"),
        ("tm_war_banner", 97, 11, 4, "core"),
    ])

_NIGHT = "winterspring/materials/ws_night_ice"
P_THAW = _plan(
    THAW, 1193, size=(104, 92), door=(30, 91), start=(30, 87),
    desc="A cave in the bowl of Frostsaber Rock, with a fire going. There's a pool in the middle that's frozen as clear as glass, and it's got more stars in it than the sky has.",
    rooms={
        "The Way In": room(lobes((31, 78, 11, 9), (38, 70, 9, 8)), "snow", "wall_ice", []),
        "The Still Pool": room(lobes((46, 46, 24, 17), (64, 40, 19, 17)), "ice", "wall_ice", []),
        "The Far Corner": room(lobes((24, 22, 14, 10), (36, 28, 11, 9)), "ice", "wall_ice", []),
        "By the Fire": room(lobes((86, 60, 12, 10), (78, 53, 9, 8)), "earth", "wall", []),
    },
    links=[([(38, 70), (43, 58)], 13, "snow"), ([(36, 30), (44, 38)], 14, "ice"), ([(78, 54), (68, 46)], 12, "earth")],
    floors={"earth": ("silverpine/materials/sp_root_earth", .92), "ice": (UD + "ice_floor", .52), "snow": (UD + "frost_rock", .80)},
    walls={"wall": (UD + "rock_wall", .66), "wall_ice": (UD + "ice_wall", .64)},
    pools=[(55, 42, 15, 9.5, 0)], water=(_NIGHT, 1.0, _NIGHT, 1.0), glows=[("pool", (120, 150, 255), 3.0, .30)],
    bosses=[], final=None, chests=[], edge=[("ud_ice_stalagmites", 4), ("ps_ice_boulder_frozen", 3)], bits=[],
    dressing=[
        # the far corner: the ring, and the bottles, stood up in rows
        ("na_shackle_stake", 24, 16, 6, "core"), ("ws_bottle_rows", 20, 19, 2, "core"), ("ws_bottle_rows", 27, 19, 2, "core"), ("ws_bottle_rows", 23, 20, 2, False),
        ("ps_glacier_seracs", 16, 17, 6, "core"), ("ps_glacier_seracs", 30, 17, 5, "core"), ("ps_ice_boulder_frozen", 13, 25, 4, "core"), ("ps_ice_boulder_frozen", 29, 30, 3, "core"),
        # where they live
        ("tm_bonfire_pit", 87, 59, 5, "core"), ("ps_hide_rack", 94, 55, 3, "core"), ("tm_woodpile", 82, 53, 3, "core"), ("tm_supply_cache", 94, 64, 4, "core"), ("den_nest_mound", 80, 64, 4, False),
        ("ud_ice_stalagmites", 74, 28, 4, "core"), ("ud_ice_stalagmites", 27, 52, 4, "core"), ("ps_mammoth_skull", 24, 76, 4, "core"),
    ])

KIT = CaveKit("winterspring", {GROTTO: P_GROTTO, THISTLE: P_THISTLE, DEEPS: P_DEEPS, THAW: P_THAW})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] + ([EAST_DOOR] if n == DEEPS else []) for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
