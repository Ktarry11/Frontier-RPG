"""
Hand-built: the sea's four caves, one off each tier, level 60, not heroic. Caves, not dungeons: bosses pinned by the map, trash
rolled from the cave's own table under its sea map's "caves" (zone.fixed_spawns = False), no set packs.

Kyle, 11 Dec 2026: "yeah bro build some caves", "Ensure good loot distribution and difficulty", "Don't make everything blobs and
spirals. Have variety." Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible",
"keep in mind movement when possible"): bigger, lit, and with something in every room. Same names, bosses, loot and quests.

THE HUMMING HOLE, the Shallows: down a blue hole in the Pearl Lagoon (104,33). THE FAULT. A crack in the limestone, dropping from
    ledge to ledge, left or right. The murlocs who heard the hum came down and stayed, and they've tucked it in: it's got nets for
    blankets and floats for nightlights. Old Bluejaw in the east crack; Mrrgle the Hum-Struck on the west ledge (optional);
    the Sleeping Note at the bottom.
THE BLADDER GROTTO, the Kelp: under the Sunlit Canopy's Bladder Fields (69,29). THE BUNCH. One hollow stem with branches off it,
    and a bladder the size of a hall at the end of every branch, each chewed through into the next. Gaspgill in a top one; Mother
    Swell in a bottom one (optional); the Listener in the stem's heart, in a room full of open shells, all of them turned to it.
THE PALE MEANDER, the Coral: off the Lightless Shelf in the Coral Gardens (127,97). THE FOLDS. The grooves of a brain coral the size
    of a hill, back and forth, with a gap through every ridge. The lights in it go one, two, three, and they keep going. The
    Bleached Matron at the end of the second fold; the Glowing Count in a pocket (optional); the Pallid Heart at the end of the last.
THE WHALE FALL, the Abyss: on the Whispering Ledges of the Lantern Trench (87,105). THE CARCASS. In through the tail and up through
    the ribs to the skull. The whalers who came for its ambergris have moored their boat in its belly and hung up their lamps, and
    they're still clocking on. Gnawmaw the Hagfish Queen among the ribs; Morrow the Last Flenser in the whalers' pocket (optional);
    What Ate the Whale in the skull.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_sea_caves
"""
from tools.cave_kit import CaveKit, lobes, poly, room

HOLE, GROTTO, MEANDER, FALL = "The Humming Hole", "The Bladder Grotto", "The Pale Meander", "The Whale Fall"
CAVES = (HOLE, GROTTO, MEANDER, FALL)
#: the sea map each opens off, its door there, and where you come back out
OUTSIDE = {HOLE: ("The Pearl Lagoon", (104, 33), (104, 30)),
           GROTTO: ("The Sunlit Canopy", (69, 29), (69, 26)),
           MEANDER: ("The Coral Gardens", (127, 97), (127, 94)),
           FALL: ("The Lantern Trench", (87, 105), (87, 102))}
PARENT = {c: OUTSIDE[c][0] for c in CAVES}
TIER = {HOLE: "shallows", GROTTO: "kelp", MEANDER: "coral", FALL: "abyss"}
SLUG = {HOLE: "humming_hole", GROTTO: "bladder_grotto", MEANDER: "pale_meander", FALL: "whale_fall"}
BAKED = {c: f"assets/tiles/sea/baked_{SLUG[c]}" for c in CAVES}
FINAL = {HOLE: "The Sleeping Note", GROTTO: "The Listener in the Stem", MEANDER: "The Pallid Heart", FALL: "What Ate the Whale"}
OPTIONAL = {HOLE: "Mrrgle the Hum-Struck", GROTTO: "Mother Swell", MEANDER: "The Glowing Count", FALL: "Morrow, the Last Flenser"}
G = "sea/ground/"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, final=FINAL[name],
                cfg=dict(lip_col=(0.45, 0.62, 0.72), foam_col=(170, 210, 220)), **kw)


# ============================================================================================ THE HUMMING HOLE
_REEF = [("sea_sea_fan", 4), ("sea_barnacle_rock", 3), ("sea_tube_sponges", 3), ("sea_table_coral", 3), ("sea_anemone_bed", 3),
         ("sea_kelp_clump", 4), ("sea_glow_clam", 3)]
P_HOLE = _plan(
    HOLE, 911, size=(132, 144), door=(64, 1), start=(64, 6),
    desc="A blue hole in the lagoon floor, going down further than the light does. The walls hum, very low, and the murlocs who came "
         "down to listen never went back up. They're being very quiet about something.",
    rooms={
        "The Lip": room(poly((50, 4), (78, 4), (86, 21), (44, 23)), "lit"),
        "The West Ledge": room(poly((14, 34), (50, 27), (60, 45), (24, 55)), "sand", edge=[]),
        "The East Crack": room(poly((78, 40), (114, 33), (122, 58), (86, 64)), "rubble"),
        "The Long Drop": room(poly((50, 52), (74, 48), (84, 82), (56, 88)), "sand"),
        "The Nets": room(poly((12, 68), (40, 65), (48, 93), (18, 98)), "sand", edge=[("pw_lobster_pots", 3), ("sea_kelp_clump", 3)]),
        "The Moray Wall": room(poly((98, 74), (122, 70), (126, 98), (102, 97)), "rubble"),
        "The Bottom of the Hole": room(poly((34, 106), (94, 102), (110, 122), (92, 139), (38, 139), (22, 124)), "lit", "wall_dark", []),
    },
    links=[([(54, 20), (42, 33)], 8, "sand"), ([(76, 19), (94, 40)], 8, "rubble"), ([(52, 44), (60, 58)], 7, "sand"),
           ([(90, 58), (76, 68)], 7, "rubble"), ([(28, 52), (28, 70)], 7, "sand"), ([(36, 92), (46, 110)], 8, "sand"),
           ([(68, 84), (66, 106)], 9, "sand"), ([(108, 58), (111, 75)], 7, "rubble"), ([(108, 94), (94, 110)], 8, "rubble"),
           ([(46, 78), (58, 72)], 6, "sand")],
    floors={"sand": (G + "sea_lagoon_sand", .74), "lit": (G + "sea_lit_sand", .80), "rubble": (G + "sea_coral_rubble", .76)},
    walls={"wall": (G + "sea_reef_rock", .60), "wall_dark": (G + "kf_dark_rock", .84)},
    bosses=[(100, 48, "Old Bluejaw"), (34, 42, "Mrrgle the Hum-Struck"), (66, 122, "The Sleeping Note")],
    chests=[(114, 86), (20, 80), (88, 132)], edge=_REEF,
    bits=[("sea_sea_stars", 1), ("sea_anemone_bed", 1), ("kf_abalone", 1)],
    dressing=[
        # the ones who came down to listen: every door faces the hole
        ("kf_murloc_hut", 20, 40, 5, "core"), ("kf_murloc_hut", 27, 37, 5, "core"), ("kf_murloc_hut", 44, 34, 5, "core"),
        ("kf_murloc_hut", 26, 52, 5, "core"), ("pw_tide_totem", 36, 34, 4, "core"), ("pw_pearl_basket", 41, 46, 2, "core"),
        # somebody's three nets, and what else they've carried down
        ("pw_drying_net", 22, 74, 4, "core"), ("pw_drying_net", 32, 74, 4, "core"), ("pw_drying_net", 24, 92, 4, "core"),
        ("pw_lepa_boat", 36, 86, 4, "core"), ("pw_brass_heap", 18, 87, 3, "core"),
        # tucked in
        ("pw_drying_net", 57, 116, 5, "core"), ("pw_drying_net", 75, 116, 5, "core"), ("pw_drying_net", 57, 130, 5, "core"),
        ("pw_drying_net", 75, 130, 5, "core"), ("pw_float_lantern", 48, 113, 4, "core"), ("pw_float_lantern", 84, 113, 4, "core"),
        ("pw_float_lantern", 44, 128, 4, "core"), ("pw_float_lantern", 88, 127, 4, "core"), ("pw_float_lantern", 66, 136, 4, "core"),
        ("pw_pearl_basket", 62, 113, 2, "core"), ("pw_pearl_basket", 70, 113, 2, "core"), ("pw_clam_basin", 66, 131, 3, "core"),
        ("sea_glow_clam", 34, 120, 3, "core"), ("sea_glow_clam", 98, 120, 3, "core"), ("sea_sea_fan", 62, 62, 5, "core"),
        ("pw_dive_buoy", 58, 11, 3, "core"), ("sea_table_coral", 72, 74, 4, "core"),
    ])

# ============================================================================================ THE BLADDER GROTTO
_KELP = [("kf_gas_bladders", 4), ("kf_kelp_stalk", 6), ("kf_fallen_stalk", 3), ("kf_holdfast", 4), ("kf_abalone", 2), ("kf_coilspawn_nest", 3)]
P_GROTTO = _plan(
    GROTTO, 912, size=(146, 118), door=(1, 58), start=(6, 58),
    desc="A hollow stem under the Sunlit Canopy, with a gas bladder the size of a hall at the end of every branch. The murlocs live in "
         "them, and they talk in whispers. Something in the stem is listening.",
    rooms={
        "The Split": room(lobes((14, 58, 11, 10)), "frond"),
        "The Outer Comb": room(lobes((36, 20, 14, 11), (36, 97, 14, 11)), "bladder"),
        "Gaspgill's Bladder": room(lobes((70, 18, 16, 12)), "bladder"),
        "The Bloated Bladder": room(lobes((70, 99, 16, 12)), "bladder"),
        "The Inner Comb": room(lobes((104, 21, 14, 11), (104, 96, 14, 11)), "bladder"),
        "_the knuckles": room(lobes((36, 58, 9, 9), (70, 58, 10, 10), (103, 58, 9, 9)), "frond"),
        "The Stem's Heart": room(lobes((127, 58, 15, 20)), "sun", "wall_dark", []),
    },
    links=[([(12, 58), (128, 58)], 9, "frond"),
           *[([(x, 58), (x, y)], 7, "frond") for x in (36, 70, 103) for y in (24, 94)],
           ([(46, 19), (60, 18)], 7, "bladder"), ([(82, 18), (94, 20)], 7, "bladder"), ([(46, 98), (60, 99)], 7, "bladder"),
           ([(82, 99), (94, 97)], 7, "bladder"), ([(114, 26), (124, 42)], 7, "sun"), ([(114, 90), (124, 74)], 7, "sun")],
    floors={"frond": (G + "kf_canopy_fronds", .74), "bladder": (G + "kf_canopy_bladders", .78), "sun": (G + "kf_canopy_sunpool", .86)},
    walls={"wall": (G + "kf_kelp_wall", .66), "wall_dark": (G + "kf_dark_rock", .80)},
    bosses=[(70, 17, "Gaspgill, Keeper of the Bladders"), (70, 99, "Mother Swell"), (127, 57, "The Listener in the Stem")],
    chests=[(36, 16), (104, 102), (36, 102)], edge=_KELP, bits=[("kf_abalone", 1), ("kf_fallen_stalk", 1), ("sea_sea_stars", 1)],
    dressing=[
        ("kf_murloc_hut", 28, 18, 5, "core"), ("kf_murloc_hut", 44, 26, 5, "core"), ("kf_murloc_hut", 60, 14, 5, "core"),
        ("kf_murloc_hut", 80, 14, 5, "core"), ("kf_murloc_hut", 28, 96, 5, "core"), ("kf_court_banner", 64, 24, 4, "core"),
        # the bell's spare tanks, where the goblins left them
        ("kf_air_pump", 98, 18, 4, "core"), ("kf_air_bell", 108, 17, 4, "core"), ("kf_supply_platform", 110, 27, 4, "core"),
        ("kf_gas_bladders", 62, 94, 6, "core"), ("kf_gas_bladders", 79, 94, 6, "core"), ("kf_gas_bladders", 70, 107, 5, "core"),
        # a room full of ears
        *[(n, x, y, 3, "core") for n, x, y in (("sea_glow_clam", 117, 46), ("pw_clam_basin", 127, 41), ("sea_glow_clam", 137, 46), ("kf_abalone", 139, 55),
                                               ("sea_glow_clam", 138, 65), ("pw_clam_basin", 134, 73), ("sea_glow_clam", 120, 73), ("kf_abalone", 115, 67),
                                               ("pw_clam_basin", 121, 50), ("pw_clam_basin", 133, 50))],
        ("kf_ancient_column", 24, 52, 4, "core"), ("kf_ancient_column", 24, 65, 4, "core"), ("pw_float_lantern", 53, 53, 4, "core"),
        ("pw_float_lantern", 87, 64, 4, "core"), ("pw_float_lantern", 12, 52, 4, "core"),
    ])

# ============================================================================================ THE PALE MEANDER
_CORAL = [("dc_staghorn_thicket", 3), ("dc_barrel_sponge", 3), ("dc_black_coral_tree", 4), ("dc_anemone_garden", 3), ("dc_brain_coral_ring", 3),
          ("dc_giant_clam", 3)]
_FOLDS = (16, 42, 68, 94)
#: the count: how many pale lights stand together, in the order you come to them
_count, _n = [], 0
for _i, _y in enumerate(_FOLDS):
    _xs = (26, 52, 82, 110)
    for _x in (_xs if _i % 2 == 0 else _xs[::-1]):
        _n += 1
        for _k in range(min(_n, 9)):
            _count.append(("dc_bleached_cluster", _x - 4 + 3 * (_k % 4), _y + 5 - 3 * (_k // 4) - (_k % 2), 2, "core"))
        if _n >= 9:
            break
P_MEANDER = _plan(
    MEANDER, 913, size=(146, 118), door=(12, 1), start=(12, 6),
    desc="The grooves of a brain coral the size of a hill, folding back and forth on themselves, with a gap here and there through the "
         "ridges. There's one pale light at the start of it, and then two, and then three.",
    rooms={
        "The First Fold": room(poly((5, 7), (136, 9), (138, 24), (6, 24)), "groove"),
        "The Second Fold": room(poly((6, 34), (138, 34), (138, 51), (6, 50)), "groove"),
        "The Third Fold": room(poly((6, 60), (138, 60), (138, 77), (6, 76)), "pale"),
        "The Last Fold": room(poly((30, 87), (138, 86), (138, 103), (30, 103)), "pale"),
        "The Counting Pocket": room(lobes((68, 111, 14, 6)), "bleached", edge=[]),
        "The Heart of the Count": room(lobes((20, 97, 17, 16)), "bleached", "wall_pale", []),
    },
    links=[([(130, 16), (133, 29), (130, 42)], 10, "groove"), ([(14, 42), (11, 55), (14, 68)], 10, "groove"),
           ([(130, 68), (133, 81), (130, 94)], 10, "pale"),
           # the gaps through the ridges
           ([(66, 22), (66, 36)], 6, "groove"), ([(98, 48), (98, 62)], 6, "groove"), ([(44, 74), (46, 90)], 6, "pale"),
           ([(68, 100), (68, 110)], 6, "bleached")],
    floors={"groove": (G + "dc_living_coral", .66), "pale": (G + "dc_glow_meadow", .72), "bleached": (G + "dc_bleached_coral", .70)},
    walls={"wall": (G + "dc_black_coral", .74), "wall_pale": (G + "dc_ledge_rock", .72)},
    bosses=[(18, 42, "The Bleached Matron"), (68, 111, "The Glowing Count"), (20, 97, "The Pallid Heart")],
    chests=[(134, 12), (134, 98), (10, 72)], edge=_CORAL, bits=[("sea_sea_stars", 1), ("dc_shell_bed", 1)],
    dressing=_count + [
        *[("dc_bleached_cluster", x, y, 4, "core") for x, y in ((8, 90), (20, 85), (32, 90), (34, 104), (8, 105), (20, 111))],
        ("dc_pillar_coral", 14, 88, 5, "core"), ("dc_pillar_coral", 27, 88, 5, "core"),
        ("dc_brain_coral_ring", 70, 14, 4, "core"), ("dc_coral_overhang", 96, 13, 5, "core"), ("dc_oaren_lightpost", 12, 13, 4, "core"),
        ("dc_giant_clam", 62, 113, 3, "core"), ("dc_giant_clam", 76, 113, 3, "core"), ("dc_spawning_pen", 26, 46, 4, "core"),
    ])

# ============================================================================================ THE WHALE FALL


def _rib(x, y0, y1, lean):
    """One of its ribs: bone across the hall, leaning, in short lengths."""
    n = max(1, (y1 - y0) // 6)
    return [(x + round(lean * i / n), y0 + i * (y1 - y0) // n, x + round(lean * i / n) + 2, y0 + (i + 1) * (y1 - y0) // n) for i in range(n)]


_BONE = [("ab_tube_worms", 4), ("ab_glow_anemones", 3), ("ab_glass_sponge", 4), ("ab_bones_helmet", 2), ("ab_sea_pen", 4), ("ab_deep_clam", 3),
         ("ab_glow_fan", 4)]
P_FALL = _plan(
    FALL, 914, size=(172, 120), door=(1, 58), start=(6, 58),
    desc="A whale that sank to the trench floor before Lastglow was built, and everything in the deep has been eating it since. You walk "
         "in by its tail. There are lamps on, further up, and you can hear somebody sharpening something.",
    rooms={
        "The Flukes": room(poly((4, 38), (18, 48), (26, 54), (26, 63), (18, 70), (4, 80), (9, 58)), "ooze"),
        "The Body": room(poly((40, 52), (56, 30), (90, 18), (122, 28), (132, 56), (122, 84), (90, 94), (56, 84), (40, 66)), "bone", "wall_bone"),
        "The Fin": room(poly((92, 5), (124, 7), (118, 17), (98, 17)), "ooze"),
        "The Skull": room(poly((142, 40), (156, 31), (167, 44), (168, 72), (156, 88), (142, 78)), "whisper", "wall_dark", []),
        "The Whalers' Pocket": room(poly((58, 100), (106, 99), (112, 115), (52, 115)), "planks", edge=[]),
    },
    links=[([(22, 58), (46, 58)], 9, "ooze"), ([(128, 58), (146, 58)], 10, "bone"), ([(100, 24), (106, 12)], 7, "ooze"),
           ([(76, 86), (74, 104)], 7, "planks"), ([(98, 88), (98, 104)], 7, "planks"), ([(116, 12), (136, 24), (150, 40)], 6, "ooze")],
    rocks=_rib(64, 20, 52, -4) + _rib(86, 14, 50, -4) + _rib(108, 16, 50, -4) + _rib(66, 64, 84, 4) + _rib(88, 64, 90, 4),
    floors={"ooze": (G + "ab_bone_ooze", .80), "bone": (G + "ab_glow_silt", .84), "whisper": (G + "ab_whisper_silt", .90),
            "planks": (G + "ab_bacterial_mat", .72)},
    walls={"wall": (G + "ab_trench_rock", .72), "wall_dark": (G + "ab_vent_basalt", .72), "wall_bone": (G + "ab_mineral_crust", .86)},
    bosses=[(54, 48, "Gnawmaw the Hagfish Queen"), (84, 109, "Morrow, the Last Flenser"), (156, 58, "What Ate the Whale")],
    chests=[(120, 9), (118, 40), (104, 111)], edge=_BONE, bits=[("ab_bones_helmet", 1), ("ab_glow_anemones", 1), ("sea_sea_stars", 1)],
    dressing=[
        # the crew: the boat, the lamps, the pots and the tryworks, all of it in its belly
        ("pw_lepa_boat", 62, 109, 5, "core"), ("kf_mooring_post", 69, 112, 3, "core"), ("pw_float_lantern", 56, 105, 4, "core"),
        ("pw_float_lantern", 90, 104, 4, "core"), ("pw_float_lantern", 108, 109, 4, "core"), ("pw_float_lantern", 72, 82, 4, "core"),
        ("pw_float_lantern", 100, 82, 4, "core"), ("pw_lobster_pots", 82, 114, 3, "core"), ("pw_brass_heap", 94, 113, 3, "core"),
        ("dc_weapon_rack", 88, 101, 3, "core"), ("pw_drying_net", 80, 102, 4, "core"), ("ab_figurehead", 57, 113, 4, "core"),
        ("ab_bones_helmet", 100, 105, 2, "core"),
        # the hall
        ("ab_tube_worms", 78, 44, 4, "core"), ("ab_tube_worms", 100, 60, 4, "core"), ("ab_glow_fan", 84, 74, 5, "core"),
        ("ab_glass_sponge", 118, 66, 5, "core"), ("ab_dead_veil", 96, 34, 5, "core"), ("ab_sea_pen", 60, 72, 4, "core"),
        ("ab_glow_fan", 122, 48, 5, "core"),
        # the skull: what's left of what went in
        ("ab_whispering_crack", 162, 54, 4, "core"), ("ab_whispering_crack", 150, 74, 4, "core"), ("ab_bones_helmet", 148, 46, 3, "core"),
        ("ab_bones_helmet", 162, 70, 3, "core"), ("ab_fallen_lightpost", 150, 38, 3, "core"), ("ab_deep_clam", 160, 40, 4, "core"),
        ("ab_deep_clam", 158, 82, 4, "core"), ("ab_glow_fan", 14, 66, 4, "core"),
    ])

KIT = CaveKit("sea", {HOLE: P_HOLE, GROTTO: P_GROTTO, MEANDER: P_MEANDER, FALL: P_FALL})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
DOOR = {n: p["door"] for n, p in KIT.plans.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
