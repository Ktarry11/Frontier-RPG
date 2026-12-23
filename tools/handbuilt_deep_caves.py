"""
Hand-built: the last thirteen of the old caves, on tools/cave_kit.py (23 Dec 2026; Kyle, the day before: "Eventually go through each one please bro"). Same names, rooms, bosses,
loot, quests and people.

HOWLING BARROWS (95x80), Ashenvale East: it howls because it's a horn. The whole barrow's one, mouthpiece to bell, and the wind's blowing it.
MOONWELL HOLLOW (85x70), Ashenvale West: a flower with five petals round the silver, and each petal's further gone than the last. One of them's still fine.
BOULDER LODE MINE (100x80), Northern Barrens: they dug it in the shape of a pickaxe. Delvik's fenced off his own claim in the middle of it and planted a garden.
ROTVINE HOLLOW (110x90), Northern Stranglethorn: it's a heart, roots for veins and all, and it's what pumps the bad water down the hill.
VEILFALL CAVE (120x95), Central Stranglethorn: a splash, with every drop of it a room, and the spray off the pool goes up and doesn't come down.
THE DROWNED SHRINE (115x100), Southern Stranglethorn: the wall-tops you're walking on make a face. Down in the eyes there are rooms, and somebody's table's still laid.
THE DROWNBELL (96x80), Northern Tanaris: the cave's a bell on its side, and the diving bell's where the clapper would be.
THE DRY DEEP (108x96), the Abyssal Sands: there's a ship down there, upright, at the bottom of a desert. Under each hole there's a heap of whatever's fallen in.
THE UNDERCRUST (120x110), the Shimmering Flats: the crust's that thin the light comes through where people have trodden, so there's a line of bootprints going over your head and you can
    follow it from one way in to the other.
THE HOLLOW GEODE (110x110), the Crystalline Underdark: six sides inside six sides. One face in the core's grown flat as a mirror, and your reflection's a bit late.
THE WEEPING ICE (96x132), the Aspen Wilderness: it's an eye, and it's crying. There's somebody frozen in the middle of it with a lantern, and the lantern's lit.
THE DROWNING FLOOR (132x112), Southern Thousand Needles: twelve pillars in a ring, one for every month, and a rowing boat tied up in the middle of a dry floor on a very long rope.
THE FROSTWARD DESCENT (120x140), Eastern Hillsbrad: a snowflake at the top of it and a cut stone at the bottom. The Cartographer's scratched the map of it on the floor, and his goes on
    further than the cave does.

HARD CONTRACTS (world/portal_manager.py): every door. data/npcs/recruits.json: whoever's stood in the Lode, the Shrine, the Drownbell, the Undercrust, the Drowning Floor and the Descent.
data/npcs/vendors.json: the seller by the Weeping Ice's shaft.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

BARROWS, MOONWELL, LODE, ROTVINE, VEILFALL, SHRINE, BELL, DEEP, CRUST, GEODE, WEEPING, DROWNING, DESCENT = (
    "Howling Barrows", "Moonwell Hollow", "Boulder Lode Mine", "Rotvine Hollow", "Veilfall Cave", "The Drowned Shrine", "The Drownbell", "The Dry Deep", "The Undercrust",
    "The Hollow Geode", "The Weeping Ice", "The Drowning Floor", "The Frostward Descent")
SM, UD, SN, SF, BR, ASH, STV, TF, ASP = ("caves/seamless/", "underdark/materials/", "southern_needles/materials/", "shimmering_flats/materials/", "broodspiral/materials/", "ashenvale/materials/av_", "stranglethorn/materials/stv_",
                                      "tirisfal/materials/", "aspen/materials/asp_")
_quiet = dict(edge=[], bits=[])


def _rows(prop, h, spots, how="core"):
    return [(prop, x, y, h, how) for x, y in spots]


def _at(cx, cy, rx, ry, deg):
    return (round(cx + rx * math.cos(math.radians(deg))), round(cy + ry * math.sin(math.radians(deg))))


def _ribbon(pts, widths):
    """A strip along a line, as wide as it says at each point: a horn, a stem, a stream."""
    P, out_l, out_r = [], [], []
    n = len(pts)
    for i in range(n - 1):                                             # eased between the points, so it bends and doesn't fold
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        for k in range(8):
            t = k / 8
            P.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)) +
                     (widths[i] + (widths[i + 1] - widths[i]) * t,))
    P.append((*pts[-1], widths[-1]))
    for i, (x, y, w) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        out_l.append((x + nx * w / 2, y + ny * w / 2))
        out_r.append((x - nx * w / 2, y - ny * w / 2))
    return poly(*(out_l + out_r[::-1]))


def _drop(cx, cy, r, tx, ty):
    """A drop of water flung out from (tx, ty): round at the far end, a tail back towards where it came from."""
    a = math.degrees(math.atan2(ty - cy, tx - cx))
    ring = [(cx + r * math.cos(math.radians(a + d)), cy + r * 0.86 * math.sin(math.radians(a + d))) for d in range(50, 311, 20)]
    return poly((cx + (tx - cx) * 0.62, cy + (ty - cy) * 0.62), *ring)


def _disc(cx, cy, r, k=0.84):
    return poly(*[(cx + r * math.cos(math.radians(a)), cy + r * k * math.sin(math.radians(a))) for a in range(0, 360, 15)])


def _petal(cx, cy, deg, r0, r1, w):
    a = math.radians(deg)
    ux, uy = math.cos(a), math.sin(a)
    return poly(*[(cx + ux * r - uy * w * k, cy + uy * r + ux * w * k) for r, k in ((r0, .45), (r0 + (r1 - r0) * .35, .95), (r0 + (r1 - r0) * .65, 1), (r0 + (r1 - r0) * .88, .6), (r1, 0), (r0 + (r1 - r0) * .88, -.6), (r0 + (r1 - r0) * .65, -1), (r0 + (r1 - r0) * .35, -.95), (r0, -.45))])


def _hex(cx, cy, r, k=0.94, turn=30):
    return [(cx + r * math.cos(math.radians(turn + 60 * i)), cy + r * k * math.sin(math.radians(turn + 60 * i))) for i in range(6)]


_AIR = dict(shade={"layer": "shade_cave_vignette", "strength": 0.24}, light={"layer": "light_crystal_cave", "strength": 0.10, "breathe": 0.3})
_DUST = {"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 1, "sway": 5, "spin": 0}

# ---------------------------------------------------------------------------------------------- the horn
_HORN = [(47, 78), (45, 68), (34, 62), (22, 54), (17, 42), (24, 29), (40, 20), (58, 16), (76, 20)]
_HORN_W = [7, 7, 8, 10, 13, 16, 19, 23, 34]
_BAND = lambda i, w: _ribbon([_HORN[i], ((_HORN[i][0] * 4 + _HORN[i + 1][0]) / 5, (_HORN[i][1] * 4 + _HORN[i + 1][1]) / 5)], [w, w])      # noqa: E731
# ---------------------------------------------------------------------------------------------- the geode
_GX, _GY = 55, 52
_OUT, _IN = _hex(_GX, _GY, 43), _hex(_GX, _GY, 23)
_ring6 = lambda P: [([P[i], P[(i + 1) % 6]]) for i in range(6)]                                               # noqa: E731
# ---------------------------------------------------------------------------------------------- the bootprints: from one way in to the other, a bit off straight, as people walk
_STEPS = []
for _i in range(27):
    _t = _i / 26
    _x, _y = 21 + 78 * _t, 64 - 9 * _t + 5.0 * math.sin(_t * 9)
    _STEPS.append((_x, _y + (1.6 if _i % 2 else -1.6)))
_YEAR = [_at(68, 52, 31, 22, d) for d in range(15, 375, 30)]

PLANS = {
    BARROWS: dict(
        seed=211, slug="howling_barrows", size=(95, 80), region="Ashenvale East", baked="assets/tiles/howling_barrows/baked", door=(47, 76), start=(47, 72), desc="A frozen long barrow where the wind never stops howling; the Wild Hunt is buried here, and has not finished hunting.",
        rooms={"The Frost Gate": room(lobes((47, 71, 11, 6)), "ice", edge=[("ashx_ice_stalagmites", 4), ("ashx_icicle_pillar", 6)]), "_horn": room(_ribbon(_HORN, _HORN_W), "ice", **_quiet), "The Cairn Heart": room(lobes((19, 43, 11, 10)), "stone", edge=[("ashx_frozen_warrior", 4), ("ashx_ice_stalagmites", 4)]),
               "The Howling Gallery": room(poly((20, 34), (30, 40), (44, 32), (46, 14), (34, 16), (22, 26)), "ice", edge=[]), "Hall of the Hunt-King": room(poly((56, 4), (76, 2), (92, 6), (90, 20), (88, 36), (74, 39), (58, 28), (52, 16)), "stone", edge=[]),
               "The Houndkeepers' Crypt": room(lobes((49, 49, 12, 8)), "stone", edge=[("ashx_frost_sarcophagus", 4), ("hg_kennel", 4), ("den_leg_bones", 2)]), "The Hunters' Ossuary": room(lobes((76, 57, 12, 9)), "stone", edge=[("ashx_frost_sarcophagus", 4), ("skull_pile", 3), ("ashx_burial_niche_wall", 5)]),
               "The Winter Niche": room(lobes((9, 64, 6, 5)), "snow", edge=[]), "The Rimed Niche": room(lobes((8, 20, 6, 5)), "snow", edge=[]), **{f"_band{i}": room(_BAND(i, w), "band", **_quiet) for i, w in ((3, 11), (5, 17), (6, 20))}},
        links=[([(28, 50), (40, 49)], 6, "stone"), ([(58, 51), (68, 55)], 6, "stone"), ([(54, 70), (72, 62)], 6, "stone"), ([(78, 50), (80, 34)], 7, "stone"), ([(18, 56), (12, 62)], 5, "snow"), ([(20, 32), (12, 23)], 5, "snow")],
        glows=[("stone", (120, 180, 255), 1.4, .10), ("snow", (170, 210, 255), 1.8, .16)], floors={"ice": (UD + "ud_ice_floor", .84), "stone": (UD + "ud_frost_rock", .84), "snow": (UD + "ud_snow_pack", .82), "band": (UD + "ud_rune_floor", .98)}, walls={"wall": (UD + "ud_frost_wall", .62)},
        cfg=dict(ao=0.42, lip_col=(0.62, 0.74, 0.90), deep_dark=0.40, foam_col=(190, 220, 240)), bosses=[(76, 13, "Hunt-King Valorin"), (49, 48, "Wintermaw the Howling")], final="Hunt-King Valorin", chests=[(88, 10), (62, 8), (9, 64), (8, 20), (82, 60)],
        dressing=[("uf_horn_stand", 76, 7, 7, "core"), *_rows("ashx_howling_standard", 6, ((66, 9), (86, 9))), *_rows("ashx_spirit_brazier", 4, ((68, 20), (84, 22), (42, 69), (52, 69))), *_rows("ashx_frozen_warrior", 4, ((31, 21), (38, 27), (43, 18), (28, 31))), *_rows("ashx_frost_sarcophagus", 4, ((72, 28), (80, 29))), ("sn_cairn", 19, 40, 6, "core"), *_rows("ashx_spirit_brazier", 4, ((13, 40), (25, 46))),
                  ("bbc_chains", 49, 43, 4, "core"), ("ashx_ice_stalagmites", 6, 61, 4, "core"), ("ashx_ice_stalagmites", 5, 18, 4, "core")],
        bits=[("den_leg_bones", 1)]),
    MOONWELL: dict(
        seed=212, slug="moonwell_hollow", size=(85, 70), region="Ashenvale West", baked="assets/tiles/moonwell_hollow/baked", door=(42, 66), start=(42, 62), desc="Roots as thick as houses hang over a flooded cellar of silver light, the Moonwell's drain, going wrong from the bottom up.",
        rooms={"The Hollow Mouth": room(lobes((42, 62, 11, 5)), "fern", edge=[("fern_cluster", 3), ("ash_glow_mushroom_ring", 3)]), "The Dripping Grotto": room(lobes((42, 33, 16, 13)), "moss", edge=[]), "The Moonwell Sanctum": room(_petal(42, 33, -90, 12, 31, 13), "rot4", edge=[]), "Lantern Hollow": room(_petal(42, 33, -18, 13, 38, 11), "bloom", edge=[]),
               "_p2": room(_petal(42, 33, 48, 13, 36, 9), "rot1", **_quiet), "_p3": room(_petal(42, 33, 132, 13, 36, 9), "rot2", **_quiet), "The Druids' Alcove": room(_petal(42, 33, 198, 13, 38, 11), "rot3", edge=[])},
        links=[([(42, 60), (42, 42)], 8, "fern")],
        pools=[(42, 33, 8.5, 6, 0)], water=(ASH + "moon_water", 1.0, ASH + "moon_water", .86), glows=[("pool", (150, 200, 255), 4.0, .50), ("rot4", (120, 200, 80), 1.4, .10), ("bloom", (190, 210, 255), 1.4, .12)],
        floors={"fern": (ASH + "fern_floor", .92), "moss": (ASH + "mossy_cobble", .86), "bloom": (ASP + "wildflower", .74), "rot1": (ASH + "forest_floor", .86), "rot2": (ASH + "root_earth", .92), "rot3": (STV + "rot", .84), "rot4": (TF + "tf_blight_soil", .90)}, walls={"wall": (ASH + "rock_wall", .62)},
        cfg=dict(ao=0.42, lip_col=(0.60, 0.72, 0.70), deep_dark=0.40, foam_col=(200, 220, 250)), bosses=[(42, 11, "Maelwyn Blightbloom"), (15, 25, "Mosshide the Gloomcap Elder")], final="Maelwyn Blightbloom", chests=[(48, 14), (74, 23), (62, 54), (22, 54), (9, 22)],
        dressing=[("ashx_corrupt_moonwell", 42, 7, 6, "core"), ("dead_corrupted_tree", 34, 15, 6, "core"), ("dead_corrupted_tree", 50, 18, 5, "core"), ("ash_elune_statue", 68, 25, 6, "core"), *_rows("ash_nightbloom_bush", 3, ((62, 21), (64, 32))), *_rows("ash_moon_lantern", 4, ((60, 27), (74, 27))), ("ash_silver_saplings", 60, 46, 5, "core"), ("ash_ivy_pillar", 52, 48, 6, "core"),
                  ("fallen_log", 28, 50, 4, "core"), ("ash_elven_ruin_wall", 32, 46, 5, "core"), *_rows("den_glow_mushrooms", 4, ((20, 19), (24, 32), (10, 27))), ("ash_glow_mushroom_ring", 18, 30, 4, "core"), *_rows("ash_moon_rune_stone", 4, ((29, 27), (55, 27), (30, 41), (54, 41)))],
        bits=[("fern_cluster", 2)]),
    LODE: dict(
        seed=213, slug="boulder_lode_mine", size=(100, 80), region="Northern Barrens", baked="assets/tiles/boulder_lode_mine/baked", door=(50, 76), start=(50, 72), desc="A Venture Co. claim cut into the hillside, one long haft of a tunnel with a great curved gallery across the top of it. Somebody's got a garden.",
        rooms={"The Adit": room(lobes((50, 72, 11, 5)), "floor", edge=[("vot_crate_stack", 3), ("rf_supply_crates", 3)]), "The Lower Gallery": room(poly((43, 74), (43, 58), (20, 62), (18, 70), (30, 71), (36, 68), (42, 74), (58, 74), (64, 68), (70, 71), (82, 70), (80, 62), (57, 58), (57, 74)), "dirt", edge=[]),
               "The Timbered Gallery": room(poly((10, 46), (90, 46), (92, 50), (90, 53), (10, 53), (8, 50)), "board", edge=[]), "The Upper Gallery": room(poly((2, 42), (8, 30), (20, 22), (36, 18), (50, 17), (64, 18), (80, 22), (92, 30), (98, 42), (86, 36), (72, 31), (60, 30), (50, 30), (40, 30), (28, 31), (14, 36)), "pick", edge=[]), "_haft": room(poly((44, 74), (46, 50), (45, 20), (55, 20), (54, 50), (56, 74)), "pick", **_quiet),
               "Delvik's Claim": room(rect(23, 35, 39, 42, 1), "garden", edge=[]), "The Collapsed Gallery": room(lobes((70, 38, 10, 5)), "dirt", edge=[("den_rock_rubble", 3), ("den_stalagmites", 4)]), "The Crystal Vein": room(poly((38, 16), (42, 4), (50, 2), (58, 4), (62, 16), (56, 20), (44, 20)), "vein", "wall_x", [])},
        links=[([(50, 72), (50, 12)], 9, "pick"), ([(12, 48), (8, 36)], 7, "dirt"), ([(88, 48), (92, 36)], 7, "dirt"), ([(28, 64), (24, 50)], 7, "dirt"), ([(72, 64), (76, 50)], 7, "dirt"), ([(31, 40), (31, 48)], 5, "board"), ([(70, 39), (70, 48)], 6, "dirt"), ([(76, 37), (84, 31)], 6, "dirt")],
        glows=[("vein", (170, 120, 255), 2.6, .30), ("garden", (255, 210, 140), 1.6, .16)], floors={"floor": ("boulder_lode_mine/materials/floor", .92), "dirt": ("boulder_lode_mine/materials/floor", .72), "board": ("gallery_zero/ground/gz_dig_boards", .58), "pick": ("gallery_zero/ground/gz_dig_gravel", 1.25), "vein": ("boulder_lode_mine/materials/floor_crystal", 1.0), "garden": (ASP + "grass_summer", .72)},
        walls={"wall": ("boulder_lode_mine/materials/wall", .72), "wall_x": ("boulder_lode_mine/materials/wall_crystal", .80)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.56, 0.54), deep_dark=0.40, foam_col=(170, 160, 170)),
        bosses=[(50, 11, "Foreman Grills"), (31, 39, "Prospector Delvik")], final="Foreman Grills", chests=[(44, 7), (6, 36), (94, 36), (74, 37), (22, 66), (78, 66)],
        dressing=[*_rows("gob_claim_marker", 4, ((23, 37), (39, 37), (23, 43), (39, 43))), ("fe_garden_bed", 27, 38, 3, "core"), ("fe_garden_bed", 35, 38, 3, "core"), ("cs_mismatched_chairs", 36, 42, 3, "wall"), *_rows("rf_void_crystals", 5, ((41, 13), (59, 13), (46, 5), (55, 5))), ("gob_steam_drill", 58, 9, 5, "core"), *_rows("gob_mine_frame", 7, ((50, 66), (50, 34), (30, 26), (70, 26)), False), *_rows("gob_ore_cart", 4, ((44, 52), (64, 51), (18, 50), (22, 27))),
                  *_rows("gob_rail_stack", 3, ((58, 48), (82, 50))), *_rows("den_torch", 4, ((42, 62), (58, 62), (42, 44), (58, 44), (14, 34), (86, 34), (42, 22), (58, 22))), ("gob_boiler_tank", 28, 66, 6, "core"), ("gob_pipe_tangle", 34, 64, 4, "core"), ("gob_dynamite_crate", 74, 67, 3, "core"), ("rf_tool_rack", 66, 65, 4, "core"), *_rows("gob_ore_pile", 3, ((38, 24), (76, 28), (12, 40)))],
        bits=[("den_rock_rubble", 1)]),
    ROTVINE: dict(
        seed=214, slug="rotvine_hollow", size=(110, 90), region="Eastern Kingdoms - Stranglethorn", baked="assets/tiles/stranglethorn_caves/rotvine_hollow/baked", door=(32, 10), start=(32, 14), desc="A flooded root cavern under the Zul'Marosh crag: standing water, hanging roots and the start of the river that rots the fen downhill. There's a beat to it.",
        rooms={"The Rotvine Mouth": room(lobes((32, 10, 11, 6)), "moss", edge=[("stv_liana_arch", 5), ("stv_mushroom_ring", 3)]), "The Root Floor": room(poly((50, 34), (42, 26), (30, 24), (20, 31), (17, 43), (22, 56), (34, 68), (50, 78), (58, 80), (68, 72), (80, 58), (86, 44), (83, 31), (73, 24), (60, 26)), "flesh", edge=[]),
               "The Drowned Shelf": room(lobes((8, 40, 6, 11)), "moss", edge=[("stv_mangrove", 5), ("grotto_kelp_stalks", 4)]), "The Outflow Sink": room(lobes((92, 74, 14, 10)), "rot", edge=[("stv_mangrove", 6), ("den_stalagmites", 4), ("grotto_kelp_stalks", 4)]), "_far": room(lobes((99, 16, 8, 7)), "moss", **_quiet)},
        links=[([(32, 14), (35, 30)], 9, "root"), ([(12, 40), (24, 40)], 8, "root"), ([(66, 30), (70, 14), (84, 8), (98, 14)], 9, "root"), ([(56, 74), (70, 80), (90, 76)], 9, "root"), ([(100, 22), (103, 46), (96, 66)], 8, "root"), ([(10, 50), (12, 66), (28, 78), (50, 77)], 7, "root")],
        rocks=[(49, 40, 53, 50), (51, 56, 55, 66), (30, 48, 42, 51), (64, 47, 76, 50)], pools=[(33, 39, 6, 4, 0), (68, 36, 7, 4.4, 0), (40, 60, 5, 3.4, 0), (66, 60, 6, 3.8, 0), (92, 73, 6, 4, 0)], water=(SM + "wc_water_a", .92, SM + "gro_deep_floor_a", .74),
        glows=[("pool", (150, 190, 60), 2.0, .22), ("root", (220, 80, 70), 1.6, .12)], floors={"moss": (SM + "mossy_cave_floor_a", .92), "flesh": (STV + "root", .84), "root": (STV + "rot", .86), "rot": (STV + "swamp", .84)}, walls={"wall": (SM + "wc_wall_a", .62)},
        cfg=dict(ao=0.42, lip_col=(0.62, 0.68, 0.44), deep_dark=0.40, foam_col=(170, 190, 120)), bosses=[(92, 68, "Rootmaw"), (9, 38, "Hap'ka the Drowned")], final="Rootmaw", chests=[(6, 47), (101, 13), (103, 78), (25, 34), (78, 34)],
        dressing=[*_rows("den_stalactites", 5, ((50, 36), (56, 68))), *_rows("stv_mangrove", 7, ((26, 30), (77, 30), (44, 70))), *_rows("stv_liana_arch", 6, ((22, 50), (80, 48))), *_rows("stv_mushroom_ring", 3, ((44, 44), (60, 44), (60, 74))), ("stv_troll_totem", 26, 11, 5, "core"), ("stv_troll_idol_head", 38, 12, 4, "core"), ("den_glow_mushrooms", 8, 46, 3, "core"), ("grotto_kelp_stalks", 84, 70, 5, "core"), ("stv_troll_obelisk", 95, 18, 5, "core"), *_rows("skull_pile", 3, ((87, 79), (74, 58)))],
        bits=[("den_leg_bones", 1), ("stv_stone_pile", 1)]),
    VEILFALL: dict(
        seed=215, slug="veilfall_cave", size=(120, 95), region="Eastern Kingdoms - Stranglethorn", baked="assets/tiles/stranglethorn_caves/veilfall_cave/baked", door=(32, 10), start=(32, 14), desc="Wet limestone behind the Veilfall, with the plunge pool at the heart of it and halls flung out all round like drops off a dropped stone. The spray goes up. It doesn't come back down.",
        rooms={"The Veil": room(_drop(32, 13, 11, 62, 46), "lime", edge=[]), "_ring": room(lobes((62, 46, 24, 18)), "wet", **_quiet), "The Plunge": room(lobes((62, 46, 18, 13)), "sand", edge=[]), "The Hollow Hall": room(_drop(20, 50, 15, 62, 46), "lime", edge=[]), "The Dripstone Gallery": room(_drop(98, 18, 14, 62, 46), "lime", edge=[]), "The Font": room(_drop(104, 66, 13, 62, 46), "sand", edge=[]), "Shrine of the Mist": room(_drop(56, 82, 11, 62, 46), "shrine", "wall_t", []), "_d1": room(_drop(66, 10, 7, 62, 46), "lime", **_quiet), "_d2": room(_drop(86, 86, 7, 62, 46), "wet", **_quiet)},
        links=[([(32, 14), (50, 34)], 8, "lime"), ([(26, 50), (44, 47)], 8, "lime"), ([(92, 22), (76, 34)], 8, "lime"), ([(98, 63), (80, 53)], 8, "sand"), ([(57, 76), (59, 60)], 8, "shrine"), ([(65, 14), (63, 32)], 6, "lime"), ([(83, 81), (74, 60)], 6, "wet"), ([(24, 60), (36, 71), (48, 82)], 9, "wet"), ([(108, 56), (112, 38), (104, 24)], 6, "wet")],
        pools=[(66, 42, 7, 5.4, 0), (106, 67, 5, 3.4, 0)], water=(SM + "gro_tidepool_a", 1.0, SM + "gro_deep_floor_a", 1.0), glows=[("pool", (150, 220, 230), 3.4, .34)], floors={"wet": (SM + "mossy_cave_floor_a", .86), "sand": (SM + "gro_sand_a", .70), "lime": (SM + "cave_floor_rock_1_a", .92), "shrine": (SM + "bfd_temple_floor_a", .96)}, walls={"wall": (SM + "cave_wall_1_b", .72), "wall_t": (SM + "bfd_temple_wall_a", .72)},
        cfg=dict(ao=0.42, lip_col=(0.66, 0.76, 0.74), deep_dark=0.40, foam_col=(220, 235, 235)), bosses=[(62, 56, "Veilspeaker Zul'Rath"), (99, 64, "Sheetfall")], final="Veilspeaker Zul'Rath", chests=[(12, 46), (104, 13), (112, 70), (56, 88), (66, 8), (88, 89)],
        dressing=[*_rows("stv_troll_brazier", 3, ((52, 54), (72, 54), (48, 40), (76, 40))), *_rows("stv_troll_column", 7, ((49, 80), (63, 80))), ("stv_troll_altar", 56, 78, 5, "core"), ("stv_troll_idol_head", 50, 87, 5, "core"), *_rows("den_stalagmites", 6, ((14, 56), (24, 42), (104, 22), (94, 12), (90, 20))), ("ash_waterfall_pool", 20, 47, 7, "core"), *_rows("den_glow_mushrooms", 3, ((16, 60), (100, 27))), *_rows("stv_troll_steps", 5, ((60, 63),), False),
                  *_rows("stv_troll_totem", 5, ((26, 11), (39, 16))), ("stv_moss_curtain", 32, 8, 5, "wall"), ("stv_troll_offering_bowl", 103, 72, 3, "core"), ("stv_tide_pool", 87, 84, 3, "core")],
        bits=[("stv_stone_pile", 1)], effects=dict(particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 12, "size": 0.30, "fall": -7, "wind": 0, "sway": 5, "spin": 0})),
    SHRINE: dict(
        seed=216, slug="drowned_shrine", size=(115, 100), region="Eastern Kingdoms - Stranglethorn", baked="assets/tiles/stranglethorn_caves/drowned_shrine/baked", door=(32, 10), start=(32, 14), desc="The lowest terrace of Zul'Kundaraz, taken by the tide: cut stone halls under salt water and the tops of the walls to walk on. If you could get up high enough it'd be looking at you.",
        rooms={"_under_halls": room(rect(14, 20, 104, 94, 4), "deep", **_quiet), **{f"_under_w{i}": room(rect(*r, 1), "sunk", **_quiet) for i, r in enumerate(((32, 41, 46, 53), (72, 41, 86, 53), (20, 66, 34, 84), (84, 66, 98, 84), (54, 36, 57, 58), (62, 36, 65, 58)))}, "The Sea Mouth": room(lobes((32, 10, 11, 6)), "silt", edge=[("grotto_kelp_stalks", 4), ("grotto_barnacle_pillar", 5)]),
               "The Pillar Court": room(rect(44, 14, 74, 30, 2), "stone", edge=[]), "The Sunken Sanctum": room(rect(38, 76, 80, 92, 3), "pearl", edge=[])},
        links=[([(32, 14), (32, 24), (18, 26), (18, 90), (42, 90)], 7, "stone"), ([(70, 24), (100, 26), (100, 90), (76, 90)], 7, "stone"), ([(28, 24), (50, 24)], 7, "stone"),
               ([(28, 37), (50, 37), (50, 57), (28, 57), (28, 37)], 6, "stone"), ([(68, 37), (90, 37), (90, 57), (68, 57), (68, 37)], 6, "stone"), ([(59, 26), (59, 66)], 6, "stone"), ([(46, 66), (72, 66)], 6, "stone"), ([(59, 66), (59, 80)], 6, "stone"), ([(18, 47), (30, 47)], 6, "stone"), ([(88, 47), (100, 47)], 6, "stone"), ([(48, 47), (59, 47)], 6, "stone"), ([(59, 47), (70, 47)], 6, "stone")],
        areas={"The Flooded Halls": (14, 20, 104, 94)}, solid_floors=("deep", "sunk"), glows=[("deep", (60, 190, 180), 1.8, .14), ("pearl", (200, 230, 235), 1.2, .10)],
        floors={"deep": (SM + "gro_deep_floor_a", .92), "sunk": (SM + "bfd_temple_floor_a", .34), "stone": (SM + "gro_temple_floor_a", .98), "silt": (SM + "gro_sand_a", .62), "pearl": (SM + "gro_pearl_floor_a", .74)}, walls={"wall": (SM + "gro_cave_wall_a", .62)},
        cfg=dict(ao=0.42, lip_col=(0.56, 0.76, 0.74), deep_dark=0.40, foam_col=(170, 230, 225)), bosses=[(59, 84, "Tide-Priestess Myzrai"), (62, 23, "Saltgorge")], final="Tide-Priestess Myzrai", chests=[(18, 60), (100, 60), (42, 80), (76, 80), (70, 17), (28, 47)],
        dressing=[("dh_inn_table", 39, 48, 4, "wall"), ("dh_bedrolls", 43, 52, 2, "wall"), ("dm_chair", 35, 47, 3, "wall"), ("dh_inn_table", 79, 48, 4, "wall"), *_rows("temple_column", 7, ((47, 19), (53, 19), (65, 19), (71, 19), (71, 28))), ("grotto_naga_throne", 59, 79, 6, "core"), *_rows("naga_statue", 5, ((48, 80), (70, 80))), *_rows("grotto_blue_brazier", 4, ((52, 88), (66, 88), (28, 58), (90, 58), (28, 37), (90, 37))), ("stv_troll_idol_head", 27, 78, 6, "wall"), ("stv_troll_idol_head", 91, 78, 6, "wall"),
                  *_rows("grotto_giant_clam", 3, ((44, 88), (74, 88))), ("grotto_anchor", 38, 12, 4, "core")],
        bits=[("den_rock_rubble", 1)]),
    BELL: dict(
        seed=217, slug="drownbell", size=(96, 80), region="Northern Tanaris", baked="assets/tiles/drownbell/baked", door=(16, 12), start=(18, 14), desc="A sea cave the pirates took off whoever was salvaging it. It steps down, and it gets wider as it goes, and at the bottom there is water, and in the water there is a bell.",
        rooms={"_bell": room(poly((12, 5), (22, 8), (34, 13), (46, 20), (58, 25), (70, 27), (83, 24), (90, 28), (84, 40), (74, 52), (62, 65), (52, 76), (45, 77), (43, 66), (38, 56), (30, 47), (21, 38), (14, 28), (8, 17), (7, 9)), "dry", **_quiet), "The Mouth": room(lobes((16, 13, 9, 7)), "dry", edge=[]), "The Dry Gallery": room(poly((22, 14), (38, 18), (44, 26), (32, 38), (22, 32), (16, 22)), "dry", edge=[]),
               "The Stair": room(poly((44, 26), (52, 24), (40, 48), (32, 44), (32, 38)), "step", edge=[]), "The Wet Gallery": room(poly((52, 24), (72, 28), (80, 28), (74, 40), (60, 46), (48, 40)), "wet", edge=[]), "The Careenage": room(poly((40, 50), (48, 42), (60, 48), (62, 62), (51, 73), (46, 72), (44, 62)), "deck", edge=[]), "The Bell": room(lobes((79, 63, 14, 11)), "wet", edge=[("grotto_barnacle_pillar", 5), ("grotto_kelp_stalks", 4), ("sn_driftwood_salt", 3)])},
        links=[([(66, 50), (76, 60)], 9, "wet"), ([(54, 68), (68, 68)], 7, "deck")],
        pools=[(79, 62, 9, 6.4, 0), (70, 34, 4, 2.6, 0)], water=(SF + "cen_water_shallow", .80, SF + "cen_water_deep", .74), glows=[("pool", (90, 190, 210), 2.6, .26)],
        floors={"dry": (SF + "tan_wadi_gravel", .66), "step": (SF + "tan_sandstone_floor", .74), "wet": (SF + "sf_mud_curled", .62), "deck": (SF + "tan_plank_bleached", .66)}, walls={"wall": (SF + "tan_sandstone_floor", .46)},
        cfg=dict(ao=0.44, lip_col=(0.72, 0.84, 0.94), deep_dark=0.40, foam_col=(170, 210, 215)), bosses=[(80, 53, "Captain Vaile Drownbell"), (50, 58, "The Bellwarden")], final="Captain Vaile Drownbell", chests=[(24, 32), (84, 30), (48, 70), (90, 64), (70, 70)],
        dressing=[("sk_ancient_bell", 79, 64, 9, "core"), ("sf_hand_winch", 70, 60, 4, "core"), ("sn_rope_coil", 73, 57, 2, "core"), ("stv_wreck_hull", 56, 66, 9, "core"), ("bs_water_barrel", 48, 52, 3, "core"), *_rows("sf_crate_stack", 3, ((28, 18), (36, 34), (44, 50))), *_rows("den_torch", 4, ((12, 18), (24, 13), (38, 22), (32, 34), (52, 46))), ("sf_signboard", 22, 22, 3, "core"), *_rows("bs_powder_barrels", 3, ((26, 28), (58, 29))), ("vot_fire_pit", 56, 56, 3, "core"), ("wt_pirate_tent", 64, 30, 6, "core"), ("sn_driftwood_salt", 76, 32, 3, "core"), ("stv_anchor", 60, 42, 5, "core"), ("sf_fuel_drums", 66, 46, 3, "core")],
        bits=[("den_rock_rubble", 1)]),
    DEEP: dict(
        seed=218, slug="dry_deep", size=(108, 96), region="The Abyssal Sands", baked="assets/tiles/dry_deep/baked", door=(37, 40), start=(37, 42), more_doors=[(26, 20), (62, 29), (22, 55), (50, 67), (89, 70), (98, 40), (3, 37)],
        desc="The cavern the desert fell into. Six shafts of daylight, a long way apart, and between them the bed of a sea that drained before anything was written down. There's a ship on it.",
        rooms={"Under the Wide Sink": room(poly((28, 36), (37, 32), (46, 37), (45, 47), (35, 49), (28, 44)), "bed", edge=[]), "Under the First Hole": room(poly((18, 14), (28, 12), (35, 17), (34, 26), (26, 29), (18, 24)), "bed", edge=[]), "Under Nineteen Mile": room(poly((54, 23), (64, 21), (71, 26), (69, 35), (60, 37), (54, 32)), "bed", edge=[]), "Under the Throat": room(poly((13, 51), (22, 48), (31, 52), (30, 61), (21, 64), (13, 59)), "bed", edge=[]),
               "Under the Long Collapse": room(poly((40, 63), (52, 60), (61, 65), (58, 74), (46, 75), (40, 71)), "bed", edge=[]), "Under the Underlight": room(poly((80, 66), (90, 62), (99, 68), (97, 77), (87, 79), (80, 74)), "bed", edge=[]), "The Drained Sea": room(poly((48, 44), (56, 37), (68, 37), (77, 43), (78, 53), (70, 60), (57, 61), (48, 55)), "sea", edge=[]), "The Glass Roots": room(lobes((85, 53, 8, 7)), "glass", edge=[("rf_void_crystals", 4), ("cs_crystal_grey_core", 4)]),
               "The Old Shoreline": room(poly((28, 76), (38, 72), (48, 77), (47, 85), (36, 87), (28, 83)), "sea", edge=[]), "The Last Descent": room(lobes((95, 40, 8, 6)), "bed", edge=[("den_stalagmites", 4)]), "The Salt Galleries": room(poly((3, 4), (14, 3), (18, 9), (15, 15), (6, 15), (2, 10)), "salt", edge=[]), "The Brine Seep": room(lobes((8, 37, 6, 7)), "salt", edge=[("den_stalagmites", 4)]), "The Whispering Fault": room(poly((36, 5), (46, 3), (57, 4), (57, 9), (46, 11), (37, 10)), "bed", edge=[]),
               "The Fossil Shelf": room(poly((84, 10), (94, 7), (101, 12), (100, 20), (90, 22), (83, 18)), "bone", edge=[]), "The Brood Shelf": room(poly((3, 81), (12, 78), (21, 82), (20, 91), (9, 93), (3, 89)), "bone", edge=[]), "The Black Pool": room(lobes((74, 86, 10, 7)), "bed", edge=[]), "The Glass Seam": room(lobes((102, 56, 5, 5)), "glass", edge=[]), **{f"_day{i}": room(_disc(x + .5, y + 2.5, 5.4), "day", **_quiet) for i, (x, y) in enumerate(((37, 40), (26, 20), (62, 29), (22, 55), (50, 67), (89, 70)))}},
        links=[([(30, 20), (44, 18), (60, 27)], 7, "sea"), ([(26, 24), (34, 38)], 7, "sea"), ([(34, 44), (24, 54)], 7, "sea"), ([(24, 60), (36, 76)], 6, "sea"), ([(42, 80), (48, 70)], 6, "sea"), ([(56, 70), (70, 72), (84, 72)], 7, "sea"), ([(90, 66), (87, 56)], 6, "bed"), ([(84, 49), (76, 38), (66, 32)], 6, "bed"), ([(42, 41), (54, 47)], 7, "sea"), ([(63, 32), (62, 42)], 7, "sea"), ([(52, 64), (58, 55)], 7, "sea"), ([(80, 53), (70, 50)], 6, "bed"),
               ([(22, 18), (12, 10)], 5, "salt"), ([(8, 12), (8, 34)], 5, "salt"), ([(10, 40), (20, 52)], 5, "salt"), ([(28, 16), (40, 8)], 5, "bed"), ([(54, 7), (62, 25)], 5, "bed"), ([(20, 61), (12, 82)], 5, "bone"), ([(18, 86), (32, 82)], 5, "bone"), ([(54, 72), (68, 84)], 5, "bed"), ([(80, 85), (88, 76)], 5, "bed"), ([(68, 26), (86, 15)], 5, "bone"), ([(90, 54), (100, 56)], 5, "glass"), ([(74, 45), (84, 41), (94, 40)], 6, "sea"),
               ([(40, 84), (46, 92)], 5, "sea"), ([(15, 57), (5, 63)], 5, "bed"), ([(95, 74), (103, 84)], 5, "bed"), ([(8, 37), (3, 37)], 5, "salt")],
        pools=[(74, 86, 6, 3.6, 0)], water=(UD + "ud_pool_shallow", .70, UD + "ud_pool_deep", .60), glows=[("day", (255, 206, 130), 3.6, .34), ("glass", (150, 200, 255), 1.6, .16), ("pool", (40, 60, 90), 1.6, .10)],
        floors={"bed": (SF + "sf_mud_curled", .62), "sea": (SF + "tan_dune_ripple", .58), "salt": (SF + "sf_salt_gravel", .72), "bone": (SF + "tan_wadi_gravel", .60), "glass": (SF + "sf_salt_glazed", .66), "day": (SF + "tan_sand_gold", .74)}, walls={"wall": (SF + "tan_sandstone_floor", .46)},
        cfg=dict(ao=0.42, lip_col=(1.0, 0.86, 0.66), deep_dark=0.40, foam_col=(170, 210, 215)), bosses=[(63, 54, "The Weight of the Floor"), (38, 79, "Old Dry-Eye"), (8, 8, "The Salt Widow"), (93, 14, "Coil of the Old Sea"), (11, 86, "Mother of Crawlers")], final=None, chests=[(20, 17), (80, 58), (27, 58), (78, 88), (103, 56), (40, 6), (46, 92), (103, 84), (5, 63)],
        dressing=[("shipwreck_full", 68, 45, 13, "core"), ("stv_anchor", 53, 56, 5, "core"), ("dw_wagon_wreck", 31, 24, 5, "core"), ("sn_kodo_skull", 21, 22, 4, "core"), ("sn_hide_tent", 67, 33, 5, "core"), ("sn_rope_coil", 58, 33, 2, "core"), ("sf_wrecked_racer", 41, 45, 5, "core"), ("sf_wheel_stack", 32, 40, 3, "core"), ("sn_toppled_column", 27, 58, 5, "core"), ("sn_toppled_column", 17, 57, 4, "core"), ("dw_wagon_wreck", 46, 72, 5, "core"), ("ek_farm_well", 56, 70, 4, "core"), ("bd_boat_shed", 94, 75, 6, "core"), ("sf_crate_stack", 84, 74, 3, "core"),
                  *_rows("stv_rowboat", 4, ((33, 82), (44, 80))), ("ds_kodo_spine", 90, 18, 7, "core"), ("vot_beast_ribcage", 97, 16, 6, "core"), *_rows("den_egg_cluster", 4, ((6, 84), (16, 83), (7, 90), (16, 89))), ("ds_salt_pinnacles", 13, 8, 5, "core"), ("sf_hand_winch", 91, 38, 3, "core"), ("ash_signal_horn", 46, 7, 4, "core"), *_rows("sn_rib_bones", 3, ((72, 57), (50, 48), (62, 74)))],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)]),
    CRUST: dict(
        seed=219, slug="undercrust", size=(120, 110), region="The Shimmering Flats", baked="assets/tiles/undercrust/baked", door=(16, 66), start=(20, 66), more_doors=[(104, 54)], desc="A hive eating the underside of the salt pan. Two holes in the crust let you in, at opposite ends and very different depths. Look up and you can see where people have been walking.",
        rooms={"The Crustfall": room(lobes((22, 62, 15, 13), (32, 48, 9, 8)), "salt", edge=[("sf_egg_cluster", 3), ("sn_stone_pile", 3), ("resin_pillar", 5)]), "The Queen's Chamber": room(lobes((61, 58, 17, 13)), "resin", edge=[("egg_sac_cluster", 4), ("resin_pillar", 6), ("carapace_pile", 3), ("egg_sac_cluster", 4)]), "The Deep Shaft": room(lobes((99, 54, 14, 12)), "salt", edge=[("resin_pillar", 6), ("carapace_pile", 4), ("egg_sac_cluster", 4)]),
               "_g1": room(lobes((40, 86, 12, 8)), "resin", **_quiet), "_g2": room(lobes((84, 84, 12, 8)), "resin", **_quiet), "_n1": room(lobes((44, 24, 11, 8)), "resin", **_quiet), "_n2": room(lobes((80, 26, 11, 8)), "resin", **_quiet), **{f"_s{i}": room(lobes((round(x), round(y), 1, 1)), "print", **_quiet) for i, (x, y) in enumerate(_STEPS)}},
        links=[([(28, 58), (40, 62), (50, 59)], 9, "hive"), ([(72, 57), (84, 54), (92, 54)], 9, "hive"), ([(24, 72), (30, 84), (44, 90), (62, 80), (62, 66)], 9, "hive"), ([(100, 64), (94, 82), (80, 90), (62, 80)], 9, "hive"), ([(32, 44), (36, 28), (48, 20), (62, 34), (62, 50)], 9, "hive"), ([(98, 44), (92, 26), (78, 20), (62, 34)], 9, "hive")],
        areas={"The Lower Gallery": (26, 76, 98, 98)}, glows=[("print", (255, 240, 200), 1.5, .42), ("resin", (255, 170, 60), 1.8, .20)], floors={"hive": (SF + "sf_hive_floor", .86), "salt": (SF + "sf_salt_gravel", .76), "resin": (BR + "resin_floor", .78), "print": (SF + "sf_salt_white", .92)}, walls={"wall": (BR + "chitin_wall", .50)},
        cfg=dict(ao=0.44, lip_col=(0.90, 0.66, 0.40), deep_dark=0.40, foam_col=(200, 180, 140)), bosses=[(61, 56, "The Hollow Queen"), (34, 46, "Saltback"), (92, 78, "Riftjaw")], final="The Hollow Queen", chests=[(44, 20), (80, 22), (38, 90), (86, 88), (108, 48), (14, 56)],
        dressing=[("den_nest_mound", 61, 50, 8, "core"), *_rows("egg_sac_cluster", 5, ((40, 84), (84, 82), (46, 24), (82, 26))), *_rows("resin_pillar", 6, ((34, 84), (48, 86), (78, 82), (90, 86), (38, 24), (74, 26))), *_rows("carapace_pile", 4, ((44, 80), (88, 90))), ("sn_rib_bones", 26, 70, 4, "core"), ("sn_kodo_skull", 12, 68, 4, "core"), ("dw_wagon_wreck", 28, 66, 5, "core")],
        bits=[("den_leg_bones", 1)]),
    GEODE: dict(
        seed=220, slug="hollow_geode", size=(110, 110), region="The Crystalline Underdark", baked="assets/tiles/hollow_geode/baked", door=(55, 104), start=(55, 100), desc="A cavity in the Underdark's eastern wall that crystal has spent an age filling, and has nearly finished. Everything in it has six sides.",
        rooms={"_gate": room(lobes((55, 98, 7, 7)), "floor", **_quiet), **{f"_bay{i}": room(poly(*_hex(x, y, 11, 0.9, 0)), "violet" if i % 2 else "floor", "wall_x", [], []) for i, (x, y) in enumerate(_OUT)}, **{f"_inn{i}": room(poly(*_hex(x, y, 7.5, 0.9, 0)), "cyan" if i % 2 else "floor", "wall_x", [], []) for i, (x, y) in enumerate(_IN)}, "The Core": room(poly(*_hex(_GX, _GY, 13, 0.92, 0)), "core", "wall_x", []), "_seed": room(poly(*_hex(_GX, _GY - 3, 5, 0.8, 0)), "lattice", **_quiet)},
        links=[([a, b], 9, "floor") for a, b in _ring6(_OUT)] + [([a, b], 7, "floor") for a, b in _ring6(_IN)] + [([(55, 14), (55, 32)], 5, "lattice"), ([_OUT[0], _IN[0]], 5, "lattice"), ([_OUT[2], _IN[2]], 5, "lattice"), ([(55, 74), (55, 60)], 5, "lattice"), ([(55, 100), (55, 90)], 8, "floor")],
        areas={"The Druse Gallery": (6, 8, 104, 98), "The Inner Cavity": (26, 26, 84, 78)}, glows=[("core", (200, 150, 255), 2.6, .30), ("violet", (170, 110, 255), 2.0, .22), ("cyan", (110, 210, 255), 2.0, .24), ("lattice", (150, 190, 255), 1.4, .20)],
        floors={"floor": (UD + "ud_geode_floor", .92), "violet": (UD + "ud_crystal_floor_v", .86), "cyan": (UD + "ud_crystal_floor_c", .86), "core": (UD + "ud_geode_core", .96), "lattice": (UD + "ud_lattice_floor", 1.0)}, walls={"wall": (UD + "ud_geode_wall", .66), "wall_x": (UD + "ud_crystal_wall_v", .66)},
        cfg=dict(ao=0.42, lip_col=(0.76, 0.66, 0.96), deep_dark=0.40, foam_col=(200, 200, 240)), bosses=[(92, 72, "Shardmaw"), (55, 31, "The Prism Warden"), (55, 55, "Heartgrown")], final="Heartgrown", chests=[(18, 30), (92, 30), (18, 72), (55, 90), (55, 12), (35, 62)],
        dressing=[("gz_mirror_monolith", 55, 47, 8, "core"), *_rows("ud_crystal_float", 4, ((47, 50), (63, 50))), *_rows("ud_crystal_spire", 8, ((87, 26), (22, 26), (99, 76), (12, 76))), *_rows("ud_crystal_violet", 6, ((98, 32), (13, 34), (84, 78), (26, 78), (50, 8), (60, 92))), *_rows("ud_crystal_cyan", 5, ((75, 38), (35, 38), (77, 66), (33, 67), (60, 78), (49, 27))), ("ud_geode_open", 62, 10, 5, "core"), ("ud_geode_open", 48, 94, 5, "core"), ("ud_codex_crates", 63, 97, 3, "core"), *_rows("ud_glow_pool", 4, ((74, 86), (36, 18), (74, 18)))],
        bits=[("den_rock_rubble", 1)]),
    WEEPING: dict(
        seed=221, slug="weeping_ice", size=(96, 132), region="The Aspen Wilderness", baked="assets/tiles/weeping_ice/baked", door=(48, 126), start=(48, 122), desc="A piece of glacier that came across with the mountains and has been melting ever since. Its meltwater carved the passages, and they get wider every year. From inside it's hard to say what it looks like, and then you see the light in the middle.",
        rooms={"The Moulin": room(lobes((48, 120, 13, 11)), "wet", edge=[("ud_ice_stalagmites", 4), ("ud_frozen_crate", 3)]), "The Cistern": room(poly((4, 62), (16, 51), (32, 43), (48, 40), (64, 43), (80, 51), (92, 62), (80, 71), (64, 78), (48, 80), (32, 78), (16, 71)), "ice", edge=[]), "_iris": room(lobes((48, 60, 17, 15)), "blue", **_quiet), "The Sink": room(lobes((48, 12, 15, 9)), "ice", edge=[("ud_ice_stalagmites", 5), ("ps_ice_boulder_frozen", 4)]),
               "_brow": room(_ribbon([(6, 48), (24, 32), (48, 26), (72, 32), (90, 48)], [6, 9, 11, 9, 6]), "frost", **_quiet), "_snow": room(lobes((14, 98, 9, 9)), "frost", **_quiet), "_last": room(lobes((82, 98, 9, 9)), "frost", **_quiet)},
        links=[([(48, 76), (46, 92), (50, 104), (48, 116)], 9, "wet"), ([(28, 74), (24, 90), (32, 106), (42, 116)], 8, "wet"), ([(68, 74), (72, 90), (64, 106), (54, 116)], 8, "wet"), ([(48, 26), (48, 14)], 9, "ice"), ([(34, 30), (38, 46)], 7, "frost"), ([(62, 30), (58, 46)], 7, "frost"), ([(24, 94), (16, 97)], 6, "frost"), ([(72, 94), (80, 97)], 6, "frost"), ([(26, 100), (48, 98), (70, 100)], 6, "wet")],
        areas={"The Upper Braid": (8, 80, 90, 110), "The Lower Braid": (6, 20, 90, 42)}, pools=[(48, 60, 11, 8.6, 0)], water=(UD + "ud_frozen_water", 1.0, UD + "ud_pool_deep", .74), solid_pools=False, glows=[("pool", (255, 200, 120), 2.6, .34), ("blue", (120, 190, 255), 2.0, .24)],
        floors={"ice": (UD + "ud_ice_floor", .90), "blue": (UD + "ud_ice_cracked", .92), "wet": (UD + "ud_wet_rock", .92), "frost": (UD + "ud_snow_pack", .84)}, walls={"wall": (UD + "ud_ice_wall", .62)},
        cfg=dict(ao=0.42, lip_col=(0.66, 0.82, 0.96), deep_dark=0.40, foam_col=(200, 230, 245)), bosses=[(48, 11, "Rimehowl"), (14, 96, "Snowmaw"), (82, 96, "The Last Drift")], final="Rimehowl", chests=[(38, 9), (58, 9), (10, 60), (86, 62), (10, 103), (87, 103)],
        dressing=[("ashx_frozen_warrior", 48, 62, 6, "wall"), ("dw_iron_lamp", 52, 63, 3, "wall"), *_rows("ud_ice_stalagmites", 5, ((20, 58), (76, 58), (26, 70), (70, 70), (36, 46), (60, 46))), *_rows("ps_ice_boulder_frozen", 5, ((22, 36), (74, 36), (10, 92), (88, 92))), ("ps_frozen_waterfall", 48, 112, 7, "wall"), ("ud_frozen_crate", 56, 124, 3, "core"), ("vot_beast_ribcage", 54, 14, 4, "core"), ("vot_beast_ribcage", 18, 101, 4, "core"), *_rows("ashx_ice_stalagmites", 4, ((44, 100), (54, 88)))],
        bits=[("den_rock_rubble", 1)]),
    DROWNING: dict(
        seed=222, slug="drowning_floor", size=(132, 112), region="Southern Thousand Needles", baked="assets/tiles/drowning_floor/baked", door=(66, 104), start=(66, 100), desc="A bedding plane under the mesas, hollowed out by water and held up by what the water did not take. It fills to the roof once a year, and somebody's been keeping count.",
        rooms={"The Soak": room(poly((52, 94), (66, 88), (84, 88), (104, 86), (112, 92), (106, 101), (86, 103), (72, 108), (60, 108), (52, 102)), "silt", edge=[]), "_hall": room(poly((20, 52), (28, 30), (48, 18), (72, 14), (96, 20), (112, 36), (116, 54), (108, 72), (90, 84), (66, 88), (42, 84), (26, 72)), "dry", **_quiet), "The Drowned Aisle": room(lobes((68, 52, 22, 15)), "salt", edge=[]), "The Sump": room(poly((4, 26), (14, 14), (28, 14), (38, 24), (36, 38), (22, 44), (8, 38)), "silt", edge=[]),
               "The Far Bays": room(poly((104, 24), (120, 18), (129, 32), (127, 48), (129, 64), (118, 76), (104, 70), (108, 48)), "gravel", edge=[]), "_soak2": room(lobes((22, 88, 13, 9)), "moss", **_quiet)},
        links=[([(66, 98), (66, 84)], 11, "silt"), ([(34, 32), (44, 40)], 9, "silt"), ([(30, 82), (40, 74)], 8, "moss"), ([(32, 92), (56, 98)], 7, "moss"), ([(14, 40), (10, 62), (16, 82)], 7, "gravel")],
        rocks=[r for x, y in _YEAR for r in ((x - 3, y - 2, x + 3, y + 1), (x - 2, y - 3, x + 2, y + 2))], pools=[(20, 28, 9, 6.6, 0)], water=(SN + "sn_pool_shallow", .84, SN + "sn_pool_deep", .74), glows=[("pool", (255, 150, 60), 1.8, .16)],
        floors={"dry": (SN + "sn_dry_mud", .70), "silt": (SN + "sn_damp_soil", .86), "salt": (SN + "sn_salt_rime", .62), "gravel": (SN + "sn_wash_gravel", .72), "moss": (SN + "sn_mossy_stone", .76)}, walls={"wall": (SN + "sn_layered_stone", .58)},
        cfg=dict(ao=0.42, lip_col=(0.88, 0.66, 0.50), deep_dark=0.42, foam_col=(200, 200, 190)), bosses=[(28, 35, "Yearmaw"), (120, 48, "The Leavings"), (72, 20, "Old Saltbed")], final="Yearmaw", chests=[(10, 34), (122, 24), (120, 70), (18, 90), (34, 60), (108, 92)],
        dressing=[("stv_rowboat", 68, 52, 6, "core"), ("sn_anchor_post", 60, 55, 4, "core"), ("sn_rope_coil", 63, 54, 2, False), *_rows("cs_gold_log_stack", 5, ((44, 26), (92, 28), (98, 74), (36, 74), (84, 92))), *_rows("sn_driftwood_salt", 4, ((56, 24), (112, 60), (24, 62), (58, 80))), *_rows("sn_layered_stack", 6, ((114, 30), (124, 58), (12, 20))), *_rows("sn_rib_bones", 4, ((82, 22), (28, 46), (110, 40))), ("sn_kodo_skull", 66, 22, 4, "core"), *_rows("sn_cairn", 4, ((48, 66), (90, 40))), ("den_torch", 60, 98, 4, "core"), ("den_torch", 72, 98, 4, "core"),
                  *_rows("sn_clay_vessel", 3, ((14, 86), (26, 84))), ("sn_split_stone", 100, 56, 4, "core"), ("ud_frozen_crate", 116, 72, 3, "core")],
        bits=[("den_rock_rubble", 1), ("sn_stone_pile", 1)]),
    DESCENT: dict(
        seed=223, slug="frostward_descent", size=(120, 140), region="Eastern Hillsbrad", baked="assets/tiles/frostward_descent/baked", door=(60, 134), start=(60, 130), more_doors=[(58, 8)], desc="A cave system under the Alterac range. It begins as glacier ice and ends as something that makes its own light.",
        rooms={"_flake": room(poly(*_hex(60, 112, 13, 0.9, 0)), "ice", **_quiet), **{f"_arm{i}": room(poly(*_hex(*_at(60, 112, 38, 21, d), 10, 0.86, 0)), "frost" if i % 2 else "ice", **_quiet) for i, d in enumerate((205, 155, 335, 25))}, "_entry": room(lobes((60, 130, 13, 6)), "frost", **_quiet), "The Seam": room(poly((12, 72), (30, 62), (60, 60), (92, 62), (110, 72), (104, 86), (82, 92), (60, 92), (36, 92), (16, 86)), "rock", edge=[]), "_vein": room(_ribbon([(14, 82), (36, 72), (60, 78), (84, 70), (108, 78)], [2, 4, 5, 4, 2]), "seam", **_quiet),
               "_stone": room(poly((58, 58), (34, 44), (24, 30), (36, 14), (58, 5), (80, 14), (94, 30), (84, 44)), "crystal", "wall_x", [], []), "_table": room(poly((58, 46), (40, 34), (44, 20), (58, 14), (74, 20), (78, 34)), "lattice", **_quiet), "_vw": room(poly(*_hex(12, 28, 9, 0.9, 0)), "crystal", "wall_x", [], []), "_ve": room(poly(*_hex(107, 26, 9, 0.9, 0)), "crystal", "wall_x", [], [])},
        links=[([(60, 134), (60, 90)], 10, "ice"), ([(60, 112), _at(60, 112, 38, 21, 205)], 7, "ice"), ([(60, 112), _at(60, 112, 38, 21, 155)], 7, "ice"), ([(60, 112), _at(60, 112, 38, 21, 335)], 7, "ice"), ([(60, 112), _at(60, 112, 38, 21, 25)], 7, "ice"), ([_at(60, 112, 38, 21, 205), (28, 90)], 7, "frost"), ([_at(60, 112, 38, 21, 335), (92, 90)], 7, "frost"), ([(60, 64), (58, 50)], 11, "rock"), ([(58, 50), (58, 8)], 9, "lattice"), ([(18, 74), (12, 34)], 7, "rock"), ([(20, 28), (34, 29)], 7, "crystal"), ([(104, 74), (107, 32)], 7, "rock"), ([(98, 27), (84, 29)], 7, "crystal")],
        areas={"The Frozen Course": (8, 92, 112, 138), "The Lattice Deeps": (2, 4, 118, 58)}, glows=[("crystal", (170, 120, 255), 2.2, .24), ("lattice", (120, 200, 255), 2.0, .28), ("seam", (150, 160, 255), 2.0, .30), ("ice", (150, 200, 255), 1.4, .10)],
        floors={"ice": (UD + "ud_ice_floor", .88), "frost": (UD + "ud_snow_pack", .82), "rock": (UD + "ud_wet_rock", .94), "seam": (UD + "ud_seam_floor", 1.0), "crystal": (UD + "ud_crystal_floor_v", .84), "lattice": (UD + "ud_lattice_floor", .98)}, walls={"wall": (UD + "ud_frost_wall", .56), "wall_x": (UD + "ud_crystal_wall_v", .62)},
        cfg=dict(ao=0.42, lip_col=(0.68, 0.78, 0.98), deep_dark=0.40, foam_col=(200, 220, 245)), bosses=[(25, 103, "Hoarfang"), (32, 78, "The Frozen Cartographer"), (74, 27, "Latticeborn")], final="Latticeborn", chests=[(22, 122), (97, 122), (97, 102), (10, 26), (110, 24), (14, 80), (104, 82)],
        dressing=[("na_scratched_map", 38, 73, 6, "core"), ("dw_map_table", 26, 70, 4, "core"), ("ff_patched_tent", 44, 68, 6, "core"), ("den_campfire_ashes", 40, 84, 2, "core"), *_rows("ud_frozen_crate", 3, ((22, 76), (28, 88), (48, 86))), ("den_backpack", 36, 86, 2, "core"), *_rows("den_torch", 4, ((52, 129), (68, 129))), *_rows("ud_ice_stalagmites", 5, ((52, 104), (70, 106), (90, 124), (30, 118), (100, 98))), *_rows("ud_crystal_violet", 6, ((32, 32), (86, 34), (44, 13), (72, 13))), *_rows("ud_crystal_cyan", 5, ((46, 42), (70, 42), (104, 22), (14, 22))), *_rows("ud_crystal_spire", 8, ((30, 24), (87, 22))),
                  ("ud_geode_open", 90, 68, 5, "core"), ("ud_lichen_boulder", 76, 86, 4, "core"), ("ud_lattice_growth", 80, 66, 5, "core"), *_rows("ud_crystal_float", 4, ((50, 24), (66, 22)))],
        bits=[("den_rock_rubble", 1)]),
}
KIT = CaveKit("deep_caves", PLANS)
BOSSES = KIT.BOSSES
#: what the content builders check their creatures against (tools/build_tanaris_content.py, tools/build_undercrust_content.py)
TRASH = {CRUST: ["Undercrust Swarmer", "Undercrust Ripper", "Hive Excavator", "Salt-Crusted Drone"], BELL: ["Drownbell Cutthroat", "Drownbell Bosun", "Cove Tidecaller", "Bilge Crawler"]}


def roster(name):
    """Everybody a cave's meant to have in it: its trash and its bosses."""
    return set(TRASH[name]) | {b[2] for b in PLANS[name]["bosses"]}


def build(name):
    return KIT.build(name)


def generate(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for n in PLANS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
