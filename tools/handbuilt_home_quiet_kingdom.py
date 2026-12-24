"""
Hand-built The Quiet Kingdom (208x164), level 12-16, in a fold of the hills between Silverpine and Tirisfal (docs/quiet_kingdom_brief.md, 24 Dec 2026).

THE DRAWING. It's a crown lying on its side in the hills, seen from above. The band runs right across the south, and it's a road, and the road is full: there's a queue
on it three hundred years long. Everybody in it is dead, and they've all come to see the king. Five valleys go up off the band like the points of the crown, and each one
has a round garden at the top of it where the jewel would be.

    The Back of the Queue ... the west end (6,112): out to Silverpine by a lychgate
    The Front of the Queue .. the east end (202,112): out to Tirisfal the same way
    Kingswake ............... the middle of the band (104,134): a wake that nobody's been brave enough to end, and the village that grew up round it
    The Cheap Seats ......... the first point (28,58): paupers, three to a bed, and the way into their vault
    The Weeping Garden ...... the second (64,44): professional mourners, and what they cry into
    The King's Door ......... the middle point, the tallest (104,24)
    The Last Stables ........ the fourth (144,44): the horses that pulled the hearses
    The Crow Court .......... the fifth (180,58)

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 112) <-> Silverpine North      (204, 112) <-> Eastern Tirisfal
  (104, 14) <-> The King's Second Funeral      (28, 48) <-> The Paupers' Vault
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/quiet_kingdom/baked"
NAME = "The Quiet Kingdom"
REGION = "The Eastern Kingdoms - The Quiet Kingdom"
W, H = 208, 164
DOORS = {(4, 112): ("Silverpine North", (10, 113)), (204, 112): ("Eastern Tirisfal", (198, 113)), (104, 14): ("The King's Second Funeral", (104, 21)), (28, 48): ("The Paupers' Vault", (28, 55))}
CAVES = {(4, 112): ("ent_gate_lychgate", 8, 8), (204, 112): ("ent_gate_lychgate", 8, 8), (104, 14): ("ent_crypt_mausoleum", 12, 11), (28, 48): ("ent_iron_crypt_gate", 8, 8)}
START = (10, 113)
_M, _P, _D = "moonglade/ground/", "plaguelands/ground/", "deadwind/ground/"
SHEET = K.sheet(
    forest_floor=(_M + "mg_silver_meadow.png", 1.0, 0.9, (0.98, 0.98, 1.04)), forest_grass=(_P + "pl_grass_violet.png", 0.95, 0.9, (0.96, 0.98, 1.06)), fern_floor=(_M + "mg_grass_long.png", 0.86, 0.9, (0.92, 0.98, 1.06)),
    root_earth=(_D + "dw_grave_earth.png", 1.0, 0.9, (1.0, 0.98, 1.0)), needle_mulch=(_M + "mg_deep_shade.png", 0.95, 0.9, (0.96, 0.98, 1.06)), bluebell=(_M + "mg_petal_carpet.png", 1.0, 0.9, (1.0, 0.96, 1.04)),
    road_centre=(_P + "pl_cobble_road.png", 1.06, 0.9, (1.0, 0.98, 1.0)), road_edge=(_P + "pl_sorrow_gravel.png", 1.05, 0.9, (1.0, 0.98, 1.0)),
    lake_shallow=(_M + "mg_lake_mirror.png", 0.9, 1.0, (0.92, 0.98, 1.08)), lake_deep=(_M + "mg_black_pool.png", 1.0, 1.0, (0.94, 0.98, 1.1)),
    stream_bed=_M + "mg_river_stones.png", beach=(_P + "pl_sorrow_gravel.png", 1.0, 0.9, (1.0, 1.0, 1.04)), wet_sand=(_P + "pl_grey_shore.png", 0.95, 0.9, (1.0, 1.0, 1.04)),
    rocky_ground=(_M + "mg_scree.png", 0.9, 0.9, (0.98, 0.98, 1.04)), cliff_a=(_M + "mg_cliff_wall.png", 0.62, 0.9, (0.98, 0.96, 1.06)), cliff_b=(_M + "mg_mountain_rock.png", 0.55, 0.9, (0.98, 0.96, 1.06)),
    satyr_earth=(_P + "pl_mossy_flag.png", 0.98, 0.9, (1.0, 0.98, 1.02)))
POINTS = {"cheap": (28, 58, 104), "weep": (64, 44, 116), "door": (104, 28, 122), "stable": (144, 44, 116), "crow": (180, 58, 104)}
ROADS = {"queue": ([(-2, 113), (24, 116), (56, 126), (84, 133), (104, 135), (124, 133), (152, 126), (184, 116), (210, 113)], 3.4)}
ROADS.update({k: ([(x + (104 - x) * 0.06, by + 10), (x + (104 - x) * 0.03, (by + ty) / 2 + 6), (x, ty - (12 if k == "door" else 8))], 2.0) for k, (x, ty, by) in POINTS.items()})
S = Shapes(W, H, 307)
BAND = S.stroke([(-10, 113), (24, 114), (56, 124), (84, 131), (104, 133), (124, 131), (152, 124), (184, 114), (218, 113)], [12, 15, 16, 18, 21, 18, 16, 15, 12], 1.6, seed=1)
SPIKES = S.many([S.poly([(x - w, by + 6), (x - 5.5, ty), (x + 5.5, ty), (x + w, by + 6)], 1.6, seed=3 + i) for i, (w, (x, ty, by)) in enumerate(zip((15, 17, 19, 17, 15), POINTS.values()))])
JEWELS = S.many([S.ell(x, ty, r, r * 0.86, 0, 1.2, 20 + i) for i, (r, (x, ty, _b)) in enumerate(zip((17, 18, 21, 18, 17), POINTS.values()))])
LAND = BAND + SPIKES + JEWELS + S.rect(-10, 104, 16, 121) + S.rect(192, 104, 220, 121)
ROCK = S.rect(-20, -20, 230, 184) - LAND
#: the mourners' garden keeps what they cry in three round ponds; the stables have a trough of a pool
TEARS = S.many([S.ell(56, 46, 4.6, 3.6, 0, 0.5, 30), S.ell(72, 46, 4.6, 3.6, 0, 0.5, 31), S.ell(64, 34, 5.4, 3.8, 0, 0.5, 32)])
TROUGH = S.ell(152, 36, 6, 3.4, 15, 0.5, 33)
WATER = TEARS + TROUGH
GRAVEL = S.many([S.ring(x, ty, r, 1.5, 0.2, 40 + i, 0.86) for i, (r, (x, ty, _b)) in enumerate(zip((11, 13, 15, 13, 11), POINTS.values()))])
DUG = S.many([S.ell(20, 62, 8, 6, 0, 1.0, 50), S.ell(36, 62, 7, 6, 0, 1.0, 51), S.ell(28, 82, 8, 9, 0, 1.4, 52), S.ell(182, 78, 7, 8, 0, 1.2, 53)])
FLAGS = S.many([S.ell(104, 134, 19, 12, 0, 1.2, 54), S.ell(104, 26, 12, 9, 0, 0.8, 55)])
HOOVES = S.many([S.ell(144, 50, 12, 8, 0, 1.4, 56), S.ell(146, 74, 7, 14, 0, 1.4, 57)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2},
                gaps=[("ell", 4, 112, 9, 9), ("ell", 204, 112, 9, 9), ("ell", 104, 15, 8, 7), ("ell", 28, 49, 7, 7)], fords=[], thicket=None, rock=ROCK, water=WATER, water_deep=2.0)
CLEARINGS = [(10, 113, 10, 8), (198, 113, 10, 8), (104, 134, 24, 14), (104, 26, 12, 10)]
BLUEBELL_PATCHES = [(64, 60, 7, 8), (64, 84, 6, 9), (104, 60, 7, 10), (104, 92, 8, 9), (180, 60, 6, 5)]
TRODDEN = [(104, 134, 18, 11), (64, 44, 6, 5)]
LIFT, TINT = (1.12, 1.3), (0.97, 0.96, 1.06)
NPC_POSITIONS = {
    "qk_innkeeper": (104, 126), "qk_shop": (92, 131), "qk_smith": (118, 129), "qk_toast": (104, 139), "qk_warden": (20, 110), "qk_king": (62, 121), "qk_place": (70, 131), "qk_pusher": (138, 124), "qk_front": (188, 110),
    "qk_mourner": (64, 52), "qk_groom": (138, 50), "qk_crowman": (180, 66), "qk_digger": (32, 66), "qk_verger": (100, 34), "qk_cook": (96, 138), "qk_widow": (112, 138), "qk_piper": (112, 124),
}
SUBZONES = [
    ("The Back of the Queue", 0, 98, 46, 34, None), ("The Front of the Queue", 162, 98, 46, 34, None), ("Kingswake", 82, 118, 44, 34, None), ("The Long Wait", 46, 106, 36, 40, None), ("The Short Wait", 126, 106, 36, 40, None),
    ("The Cheap Seats", 8, 38, 40, 60, None), ("The Weeping Garden", 48, 24, 32, 82, None), ("The King's Door", 82, 4, 44, 114, None), ("The Last Stables", 128, 24, 32, 82, None), ("The Crow Court", 162, 38, 40, 60, None),
]
NO_TREES = [(10, 113, 12, 9), (198, 113, 12, 9), (104, 134, 26, 16), (104, 26, 14, 12), (28, 52, 9, 10)]
CHEST_SPOTS = [(18, 60), (38, 58), (76, 42), (92, 26), (156, 44), (190, 56), (104, 84), (146, 88), (64, 92)]
_DW = K.K.T + "deadwind/props/"
TREES = {"big": [(_DW + "dw_dead_tree.png", 8), (_DW + "dw_rotted_angel.png", 6)], "mid": [(_DW + "dw_gravestone.png", 3), (_DW + "dw_graves.png", 4)], "small": [(_DW + "dw_gravestone.png", 3)],
         "woods": [(_DW + "dw_dead_tree.png", 7)]}
CLUTTER = [(0.020, 14, "dw_gravestone", 3, _DW), (0.030, 13, "dw_graves", 4, _DW), (0.012, 20, "dw_iron_lamp", 5, _DW)]
#: who's in the queue: the pictures of the dead, one at a time, all facing the same way
QUEUE = ("scholo_ghost_servant", "pl_darrowshire_ghost", "spectre_1", "az_ghost_noble", "pl_silver_hand_ghost", "spectre_2", "az_ghost_handmaiden", "scholo_boss_ghost_lady", "az_ghost_hound")


def _queue_y(x):
    pts = ROADS["queue"][0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return 113


def dress(L):
    # ---- the queue, two hundred tiles of it, with a rope to stand behind and a gap for the village
    n = 0
    for x in range(14, 196, 3):
        if 84 <= x <= 124 or any(abs(x - (px + (104 - px) * 0.06)) < 3 for px in (28, 64, 144, 180)) or any(abs(x - q[0]) < 3 and abs(_queue_y(x) - 5 - q[1]) < 5 for q in NPC_POSITIONS.values()):
            continue
        L.z.add_landmark(f"assets/creatures/{QUEUE[(n * 5 + n // 4) % len(QUEUE)]}.png", x, int(_queue_y(x)) - 6, 3, 3, solid=False)
        n += 1
    K.put(L, [("wt_rope_post", x, int(_queue_y(x)) + 5, 2) for x in (22, 40, 54, 76, 132, 156, 170, 188)], solid=False, nudge=3)
    # ---- the back and the front of it
    K.put(L, [("uf_warden_statue", 14, 106, 5), ("uf_warden_statue", 194, 106, 5), ("cv_burn_toll_gate", 178, 106, 4)], nudge=5)
    # ---- Kingswake: black awnings, long tables, and a barrel for every year
    K.put(L, [("ek_village_inn", 104, 123, 11)], road_ok=True, nudge=4)
    K.put(L, [("uc_stall_goods", 90, 128, 5), ("uc_stall_bottles", 120, 128, 5)], nudge=5)
    K.put(L, [("goods_table", 98, 142, 3), ("goods_table", 108, 143, 3), ("stv_barrel_stack_orc", 88, 137, 3), ("ip_keg_rack", 120, 137, 3), ("stv_barrel_stack_orc", 122, 125, 3), ("gs_lantern_post", 94, 123, 5), ("gs_lantern_post", 114, 134, 5),
              ("gs_lantern_post", 92, 143, 5), ("gs_lantern_post", 118, 142, 5), ("ip_brazier", 104, 144, 3), ("uc_coffin_stack", 124, 131, 4), ("ip_lute_stand", 114, 121, 3)], nudge=5)
    # ---- the Cheap Seats: open graves, close together
    K.put(L, [("dw_open_grave", 18, 60, 3), ("ek_open_grave", 24, 66, 3), ("dw_open_grave", 38, 60, 3), ("ek_grave_hand", 38, 68, 3), ("dw_graves", 20, 72, 4), ("dw_graves", 34, 78, 4), ("dw_open_grave", 24, 84, 3), ("dw_graves", 38, 88, 4),
              ("dw_gravestone", 20, 92, 3), ("uc_coffin_stack", 14, 56, 4), ("gs_lantern_post", 34, 56, 5)], nudge=5)
    # ---- the Weeping Garden: stone ladies round three round ponds
    K.put(L, [("ek_angel_statue", 52, 38, 6), ("az_noble_statue", 76, 38, 5), ("ip_statue", 54, 54, 5), ("ip_statue", 74, 54, 5), ("dw_rotted_angel", 64, 28, 6), ("mg_flower_hedge", 58, 62, 3), ("mg_flower_hedge", 71, 62, 3),
              ("mg_flower_hedge", 58, 76, 3), ("mg_flower_hedge", 72, 80, 3), ("dh_hedge", 57, 90, 3), ("cv_burn_bench", 64, 60, 3)], nudge=5)
    # ---- the King's Door: an avenue of kings, and nobody's put his up yet
    for i, y in enumerate((38, 52, 66, 80, 94)):
        K.put(L, [("uf_warden_statue", 96 - i, y, 5), ("uf_warden_statue", 112 + i, y, 5)], nudge=3)
    K.put(L, [("spirit_brazier", 95, 22, 4), ("spirit_brazier", 113, 22, 4), ("dw_open_grave", 118, 30, 3)], nudge=5)
    # ---- the Last Stables: hearses
    K.put(L, [("nb_corral", 136, 40, 5), ("nb_corral", 150, 52, 5), ("nb_cart", 132, 56, 4), ("ek_farm_cart", 154, 60, 4), ("nb_cart", 140, 74, 4), ("tb_cart_charred", 150, 84, 4), ("uc_coffin_stack", 138, 62, 4)], nudge=6)
    # ---- the Crow Court: everything they've taken
    K.put(L, [("dw_dead_tree", 174, 44, 8), ("dw_dead_tree", 189, 48, 8), ("dw_dead_tree", 184, 82, 7)], nudge=5)
    K.put(L, [("ip_trunk", 172, 56, 3), ("ip_globe", 188, 58, 3), ("ip_music_box", 176, 50, 2), ("sun_crown_mould", 180, 47, 4), ("ip_chest_small", 186, 66, 2), ("gz_bronze_urn", 170, 64, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.8,
             ground=[("dug", (_D + "dw_grave_earth.png", 1.0, 0.9, (1.0, 0.98, 1.0)), DUG, 3.0, 2.4, True), ("flags", (_P + "pl_mossy_flag.png", 1.0, 0.9, (1.0, 0.98, 1.04)), FLAGS, 3.0, 2.0, True),
                     ("hooves", (_P + "pl_cart_ruts.png", 0.9, 0.9, (1.0, 0.98, 1.02)), HOOVES, 3.0, 2.4, True), ("rings", (_P + "pl_uther_marble.png", 0.92, 0.9, (0.98, 0.98, 1.04)), GRAVEL, 5.0, 0.8, True)],
             glows=[(TEARS, (170, 190, 255), 4.0, 0.34), (S.many([S.ell(x, int(_queue_y(x)) - 5, 1.4, 1) for x in range(16, 194, 8) if not 84 <= x <= 124]), (150, 190, 255), 4.0, 0.2),
                    (S.many([S.ell(94, 125, 1, 1), S.ell(114, 135, 1, 1), S.ell(92, 144, 1, 1), S.ell(118, 143, 1, 1), S.ell(104, 144, 1.4, 1)]), (255, 190, 110), 7.0, 0.42)])
K.install(globals(), SPEC, "There's a queue. It goes down the road and round the hill and out of sight, and nobody in it's alive. Somebody turns round and says, 'I don't suppose you know what this is for?'", 9417, TREES, CLUTTER, spacing=9.0, grove_keep=0.4)
