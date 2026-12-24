"""
Hand-built The Moon Road (220x160), level 60: the second map of the Night Before (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE CALENDAR. The road up to the capital was built to be walked in one night, and it's laid out as a month. There are nine round
plazas on it. The first's all black stone, and each one after it has a little more white let into it, until the fifth's a
full moon you could hold a wedding on, and then it goes away again. The ninth, under the city wall, should be black. It's
cracked right across, and there's a green light coming up through it, and the soldiers have been told to say it's for the festival.

    The Moon Road ........ west (4,96) to east (212,60), broad enough for forty abreast
    The Nine Plazas ...... along it, new moon to new moon
    The Villas ........... the north: people who can afford to live near the noise
    The Moon Guard's Camp  the south (120,132)
    The Pilgrims' Rest ... the south-west (44,128)
    The Quarantine ....... the north-east (182,24): a white tent, a long way from anybody
    The Capital's Gate ... the east wall (212,56): shut. "It's nothing. It's for the festival."

HARD CONTRACTS (world/portal_manager.py)
  (4, 96) <-> The Lantern Provinces
  (214, 104) <-> The Long Burning (later)       (104, 20) <-> The Festival House (later)
"""
import math

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_moonroad"
NAME = "The Moon Road"
W, H = 220, 160
DOORS = {(4, 96): ("The Lantern Provinces", (10, 96)), (214, 104): ("The Long Burning", (208, 104)), (104, 20): ("The Festival House", (104, 25))}
#: a dungeon's front stands on its door (tools/handbuilt_caverns_deeps.py)
CAVES = {(104, 20): ('ent_gate_ae_marble_arch', 7, 7)}
START = (10, 96)
_M, _D = "moonglade/ground/", "dire_maul/ground/"
NIGHT = (0.90, 0.94, 1.14)
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g2_01.png", 0.80, 1.0, (1.02, 0.98, 1.02)), forest_grass=(_M + "mg_silver_meadow.png", 1.05, 0.9, (0.94, 0.96, 1.1)), fern_floor=(_M + "mg_silver_meadow.png", 0.96, 0.9, (0.94, 0.96, 1.1)),
    root_earth=(_M + "mg_grass_long.png", 0.94, 0.55, NIGHT), needle_mulch=("caverns/ground/cv_g2_01.png", 0.75, 1.0, (1.02, 0.98, 1.02)), bluebell=(_M + "mg_petal_carpet.png", 1.05, 0.95, (1.0, 0.96, 1.06)),
    road_centre=("caverns/ground/cv_g2_07.png", 0.88, 1.0, (1.01, 0.99, 1.00)), road_edge=("caverns/ground/cv_g2_02.png", 0.82, 1.0, (0.99, 0.99, 1.03)), plaza_stone=("caverns/ground/cv_g2_07.png", 1.03, 1.0, (1.00, 0.98, 1.02)),
    rocky_ground=(_M + "mg_pale_stone.png", 1.0, 0.7, NIGHT), cliff_a=(_D + "dm_wall_w.png", 0.8, 0.45, (0.94, 0.95, 1.08)), cliff_b=(_D + "dm_wall_w.png", 0.75, 0.45, (0.94, 0.95, 1.08)),
    lake_shallow=(_D + "dm_pond_w.png", 0.98, 0.75, (0.86, 0.94, 1.2)), lake_deep=(_M + "mg_lake_mid.png", 0.66, 0.85, (0.9, 0.94, 1.14)), satyr_earth=(_D + "dm_soil_w.png", 1.05, 0.6, NIGHT))
S = Shapes(W, H, 181)
#: new moon, all the way round to new moon again: where each plaza is, how big, and how much of it's white
PLAZAS = [(26, 95, 8.5, 0), (48, 86, 9, .25), (71, 82, 9.5, .5), (94, 84, 10, .8), (119, 86, 14, 1), (145, 82, 10, -.8), (167, 74, 9.5, -.5), (186, 65, 9, -.25), (204, 57, 9, 0)]
WAY = [(2, 96)] + [(x, y) for x, y, _r, _p in PLAZAS] + [(218, 54)]
ROADS = {
    "way": (WAY, 5.2),
    "villa_w": ([(48, 86), (46, 60), (52, 36), (76, 28), (104, 32)], 2.2), "villa_e": ([(104, 32), (132, 30), (150, 44), (145, 82)], 2.2), "party": ([(104, 32), (104, 18)], 2.4),
    "camp": ([(94, 84), (98, 108), (118, 126), (146, 124), (160, 104), (167, 74)], 2.4), "rest": ([(48, 86), (42, 108), (44, 126), (72, 134), (98, 126), (118, 126)], 2.0),
    "white": ([(186, 65), (190, 46), (182, 28)], 1.8), "east": ([(160, 104), (186, 108), (206, 104)], 2.0),
}
DISC = S.many([S.ell(x, y, r, r * 0.92) for x, y, r, _p in PLAZAS])
RIM = S.many([S.ring(x, y, r + 0.7, 1.4, 0, 90 + i, 0.92) for i, (x, y, r, _p) in enumerate(PLAZAS)])


def _lit(x, y, r, p):
    """The white part of a plaza: how much of the month's gone by, and which side it's on."""
    if p == 1:
        return S.ell(x, y, r * 0.94, r * 0.86)
    side, k = (1 if p > 0 else -1), abs(p)
    disc = S.ell(x, y, r * 0.94, r * 0.86)
    half = S.rect(x, y - r, x + r, y + r) if side > 0 else S.rect(x - r, y - r, x, y + r)
    if k == .5:
        return disc & half
    lens = S.ell(x, y, r * 0.94 * abs(1 - 2 * k), r * 0.86)
    return (disc & half) - lens if k < .5 else (disc & half) + lens


LIT = S.many([_lit(*pl) for pl in PLAZAS if pl[3]])
#: the capital's wall, down the whole east side, and the villas' garden walls
WALL = S.many([S.poly([(208, -4), (224, -4), (224, 46), (216, 46), (213, 40), (208, 40)], 0), S.poly([(213, 68), (216, 64), (224, 64), (224, 94), (208, 94), (208, 72)], 0), S.rect(208, 114, 224, 164)]
              + [S.rect(208 - 5, y, 209, y + 8) for y in (6, 24, 122, 140)])
GARDEN = S.many([S.poly(p, 0) for p in ([(28, 24), (44, 24), (44, 26), (30, 26), (30, 48), (28, 48)], [(62, 40), (84, 40), (84, 42), (62, 42)], [(84, 42), (86, 42), (86, 60), (84, 60)], [(118, 12), (146, 12), (146, 14), (118, 14)],
                                          [(120, 44), (138, 44), (138, 46), (122, 46), (122, 60), (120, 60)], [(62, 10), (84, 10), (84, 12), (62, 12)], [(160, 34), (162, 34), (162, 58), (160, 58)])])
HEDGE = S.many([S.poly(p, 0) for p in ([(18, 112), (32, 112), (32, 114), (20, 114), (20, 134), (18, 134)], [(56, 112), (76, 112), (76, 114), (56, 114)], [(58, 146), (84, 146), (84, 148), (58, 148)])])
#: the green light, and the cracks it's coming up through
CRACK = S.many([S.stroke(p, w, 0.5, True, 120 + i) for i, (p, w) in enumerate((
    ([(216, 50), (207, 55), (200, 60), (194, 58)], [1.2, 1.0, 0.7, 0.3]), ([(206, 56), (204, 64), (198, 70), (190, 74)], [0.9, 0.8, 0.6, 0.3]), ([(204, 57), (198, 50), (194, 42)], [0.8, 0.6, 0.3]),
    ([(190, 74), (180, 84), (178, 94)], [0.4, 0.5, 0.3]), ([(210, 56), (212, 72)], [0.6, 0.3]), ([(218, 104), (206, 102), (196, 108), (186, 118), (184, 130)], [1.2, 1.0, 0.8, 0.6, 0.3]), ([(196, 108), (188, 104), (178, 106)], [0.6, 0.5, 0.3])))])
SICK = S.many([S.ell(206, 58, 13, 11, 0, 2.6, 130), S.ell(208, 104, 13, 9, 0, 2.6, 131)])
POOLS = S.many([S.ell(36, 38, 5.4, 3.6, 0, 0.3, 140), S.ell(72, 50, 5, 3.4, 0, 0.3, 141), S.ell(132, 22, 6, 3.4, 0, 0.3, 142), S.ell(130, 54, 4.6, 3.2, 0, 0.3, 143)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 3, "south": 4, "west": 4},
                gaps=[("ell", 4, 96, 9, 9), ("ell", 214, 104, 8, 9), ("ell", 104, 18, 8, 8)] + [("ell", x, y, r + 2, r + 1) for x, y, r, _p in PLAZAS], fords=[], thicket=None,
                rock=WALL + GARDEN + HEDGE, water=POOLS, water_deep=1.2)
CLEARINGS = [(119, 86, 18, 15), (120, 132, 24, 13), (44, 128, 14, 10), (182, 24, 10, 9)]
TRODDEN = [(120, 132, 18, 9), (44, 128, 9, 6)]
LIFT, TINT = (1.02, 1.38), (0.95, 0.96, 1.08)
NPC_POSITIONS = {"cvm_pilgrim": (40, 122), "cvm_calendar": (119, 96), "cvm_quartermaster": (122, 130), "cvm_soldier": (194, 72), "cvm_nurse": (182, 32), "cvm_hunter": (30, 104), "cvm_lady": (76, 34)}
SUBZONES = [
    ("The First Dark", 14, 84, 26, 22, None), ("The Waxing", 40, 70, 66, 28, None), ("The Full Moon", 104, 70, 32, 32, None), ("The Waning", 136, 58, 60, 34, None), ("The Last Dark", 192, 44, 28, 28, None),
    ("The Villas", 24, 4, 136, 62, None), ("The Moon Guard's Camp", 92, 108, 74, 46, None), ("The Pilgrims' Rest", 12, 108, 76, 44, None), ("The Quarantine", 164, 6, 40, 38, None), ("The Green Light", 168, 96, 50, 58, None),
]
NO_TREES = [(119, 86, 18, 16), (120, 132, 26, 12), (44, 128, 14, 9), (182, 26, 14, 11), (206, 56, 16, 14), (204, 104, 18, 12)] + [(x, y, r + 5, r + 4) for x, y, r, _p in PLAZAS]
CHEST_SPOTS = [(16, 40), (66, 22), (92, 50), (142, 18), (156, 60), (196, 14), (150, 144), (90, 146), (24, 146), (198, 146)]
TREES = {"big": [(K.MG + "mg_violet_tree.png", 11), (K.SK + "sk_silver_tree.png", 12), (K.MG + "mg_silver_birch.png", 11)], "mid": [(K.MG + "mg_silver_birch.png", 9), (K.MG + "mg_blossom_tree.png", 9)],
         "small": [(K.DM + "dm_planter_w.png", 4), (K.MG + "mg_flower_hedge.png", 3)], "woods": [(K.MG + "mg_violet_tree.png", 11)]}
CLUTTER = [(0.010, 22, "mg_star_flowers", 3, K.MG), (0.018, 20, "mg_moon_lilies", 3, K.MG), (0.025, 14, "mg_nightbloom", 3, K.MG)]


def dress(L):
    # ---- lamps down both sides of the road, between the plazas
    lamps = []
    for (x0, y0, r0, _a), (x1, y1, r1, _b) in zip(PLAZAS, PLAZAS[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        lamps += [("dm_lamp_w", round(mx + nx * 8), round(my + ny * 8), 5), ("dm_lamp_w", round(mx - nx * 8), round(my - ny * 8), 5)]
    K.put(L, lamps, nudge=3)
    # ---- something on each plaza that has room for it
    K.put(L, [("mg_moonwell", 119, 82, 7), ("ash_elune_statue", 119, 71, 8), ("dm_column_w", 107, 75, 7), ("dm_column_w", 131, 75, 7), ("dm_column_w", 107, 98, 7), ("dm_column_w", 131, 98, 7)], nudge=3, road_ok=True)
    # ---- the Villas
    K.put(L, [("cv_elf_mansion", 36, 34, 12), ("mg_druid_treehouse", 58, 28, 12), ("cv_elf_mansion", 74, 24, 12), ("mg_circle_hall", 104, 14, 14), ("cv_elf_mansion", 138, 24, 12), ("cv_elf_farmhouse", 128, 40, 9),
              ("dm_fountain_w", 92, 34, 6), ("dm_bench_w", 40, 44, 3), ("dm_harp", 80, 34, 4), ("mg_elf_cottage", 154, 28, 8), ("dm_planter_w", 96, 22, 4), ("dm_planter_w", 112, 22, 4)])
    # ---- the Moon Guard's Camp: rows, because they're the kind of army that has rows
    K.put(L, [("ash_sentinel_tent", x, y, 7) for y in (124, 138) for x in (102, 112, 132, 142, 152)] + [("ash_sentinel_weapon_rack", 122, 138, 4), ("ash_glaive_thrower", 160, 132, 6), ("ash_glaive_thrower", 160, 142, 6),
              ("ash_sentinel_banner", 118, 120, 5), ("ash_archery_butts", 108, 148, 4), ("ash_archery_butts", 114, 148, 4), ("ash_supply_crates", 128, 128, 4), ("ash_nightsaber_stall", 146, 148, 6)], nudge=4)
    # ---- the Pilgrims' Rest
    K.put(L, [("mg_longhouse", 36, 128, 9), ("ash_travel_trunks", 44, 134, 4), ("mg_bench_shelter", 54, 126, 5), ("stv_cookfire_orc", 46, 124, 3), ("ash_hay_pile", 30, 138, 4), ("ash_moon_lantern", 50, 116, 4)])
    # ---- the Quarantine: one white tent, and a rope a long way back from it
    K.put(L, [("dw_canvas_tent", 182, 20, 8), ("dw_quarantine_fence", 172, 30, 4), ("dw_quarantine_fence", 192, 30, 4), ("dw_stretchers", 190, 20, 4), ("dw_scrub_station", 174, 22, 4)])
    # ---- the Capital's Gate, shut
    L.deco("mg_elven_pillar", 210, 44, 9, path_dir=K.where("mg_elven_pillar"))
    L.deco("mg_elven_pillar", 210, 72, 9, path_dir=K.where("mg_elven_pillar"))
    K.put(L, [("ash_glaive_barricade", 200, 72, 4), ("ash_glaive_barricade", 206, 74, 4), ("ash_glaive_barricade", 198, 44, 4), ("ash_sentinel_banner", 192, 58, 5)])


dress_module(globals(), SPEC, rock_h=4.0,
             ground=[("sick", ("deadwind/ground/dw_dead_grass.png", 0.95, 0.5, (0.94, 1.0, 1.0)), SICK, 3.4, 5.0),
                     ("dark", (_D + "dm_marble_w.png", 0.36, 0.6, (0.9, 0.94, 1.14)), DISC, 9.0, 0.2, True), ("white", (_D + "dm_marble_w.png", 0.88, 0.45, (0.98, 0.98, 1.05)), LIT, 18.0, 0.15, True),
                     ("rim", (_M + "mg_moon_flags.png", 1.3, 0.3, (0.96, 0.98, 1.1)), RIM, 24.0, 0.15, True), ("crack", ("deadwind/ground/dw_seep_cracks.png", 1.2, 1.3), CRACK, 40.0, 0.2, True)],
             glows=[(LIT, (190, 210, 255), 3.0, 0.14), (CRACK, (120, 255, 110), 4.0, 0.55)])
K.install(globals(), SPEC, "The road up to the capital, broad and white and laid out like a month. There's a noise from behind the gate, and nobody'll say what it is.", 9331,
          TREES, CLUTTER, spacing=7.6, grove_keep=0.5)
