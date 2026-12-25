"""
Hand-built The Wyrmbog (232x180), level 41-44, the south of Dustwallow Marsh (docs/dustwallow_brief.md, 24 Dec 2026).

THE DRAWING. Three gashes, side by side, each of them the best part of a mile long. Something raked its claws across the bog on the way down, and the peat caught, and it's been burning
underneath ever since. The strips in between are still marsh. You cross where the ground's fallen back in.

    The Singe ............... the north (62,24)             The Rake ............ the middle: the three of them
    Stonemaul Hold .......... the east (196,60)             The Ashfen .......... the south-west (40,140)
    The Emberden ............ the west (22,84)              The Shut Den ........ the south-east (192,146): a mound, and a door that's never been opened

HARD CONTRACTS (world/homebrew_zones.py)
  (64, 6) <-> Where Theramore Was   (18, 78) <-> The Emberden
"""
from tools import dustwallow_kit as D
from tools.dustwallow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/dustwallow/baked_wyrmbog"
NAME, REGION = "The Wyrmbog", D.REGION
W, H = 232, 180
RIM, EMBER = "Where Theramore Was", "The Emberden"
DOORS = {(64, 6): (RIM, (64, 13)), (18, 78): (EMBER, (18, 85))}
CAVES = {(64, 6): ("ent_side_charred_a", 7, 8), (18, 78): ("ent_volcanic_fissure", 9, 8)}
START = (64, 13)
FT, DW, DM, FE = D.FT, D.DW, D.DM, D.FE
SHEET = D.marsh(forest_floor=(FT + "ft_peat_moss.png", 1.0, 0.7, (1.02, 0.98, 0.9)), forest_grass=(FT + "ft_marsh_grass.png", 1.02, 0.7, (1.04, 0.98, 0.88)), fern_floor=(DW + "dw_ash_floor.png", 1.0, 0.6, (1.04, 1.0, 0.94)), root_earth=("ungoro/ground/ug_tar_mud.png", 1.7, 0.8, (1.04, 0.98, 0.92)),
                needle_mulch=(DW + "dw_ash_floor.png", 0.86, 0.6, (1.04, 0.98, 0.92)), bluebell=(FT + "ft_peat_moss.png", 0.9, 0.7, (1.0, 1.0, 0.94)), lake_shallow=(DW + "dw_brackish.png", 1.1, 0.7, (1.0, 1.0, 0.92)), lake_deep=(FT + "ft_bog_mud.png", 0.8, 0.6, (0.96, 1.0, 0.98)), stream_bed=DW + "dw_brackish.png",
                beach=("ungoro/ground/ug_tar_mud.png", 1.4, 0.7, (1.0, 1.0, 0.94)), wet_sand=("ungoro/ground/ug_tar_mud.png", 1.1, 0.7, (0.98, 1.0, 0.96)), rocky_ground=(DW + "dw_ash_floor.png", 0.9, 0.5, (1.0, 1.0, 1.0)), cliff_a=(DW + "dw_rock_wall.png", 1.0, 0.5, (1.04, 0.98, 0.94)), cliff_b=(DW + "dw_rock_wall.png", 0.9, 0.5, (1.04, 0.98, 0.94)),
                satyr_earth=(DW + "dw_ash_floor.png", 0.8, 0.5, (1.0, 1.0, 1.0)), road_centre=(DW + "dw_mud_path.png", 1.3, 0.6, (1.06, 1.0, 0.92)))
S = Shapes(W, H, 741)
#: her claws came down in the north-east and went out in the south-west, and they bit deepest in the middle
_G = ([(168, 28), (138, 42), (106, 66), (80, 94), (64, 122)], [(188, 52), (156, 68), (124, 92), (98, 120), (84, 148)], [(196, 84), (168, 100), (142, 122), (122, 146), (114, 164)])
GASH = S.many([S.stroke(p, [2.0, 6.0, 8.0, 6.5, 1.6], 1.2, seed=2 + i) for i, p in enumerate(_G)])
#: where it's fallen back in
CROSS = S.many([S.stroke(p, 3.6, 0.7, seed=10 + i) for i, p in enumerate(([(112, 48), (128, 64)], [(76, 82), (94, 104)], [(144, 62), (160, 82)], [(100, 102), (118, 120)], [(160, 92), (174, 110)], [(118, 130), (138, 142)]))])
FIRE = GASH - CROSS
TAIL = S.stroke([(210, 14), (192, 18), (176, 22)], [1.5, 3, 2], 0.8, seed=20)
POOLS = S.many([S.ell(30, 116, 14, 8, 0, 2.6, 30), S.ell(54, 158, 16, 7, 0, 2.6, 31), S.ell(118, 24, 14, 7, 0, 2.4, 32), S.ell(214, 110, 9, 13, 0, 2.4, 33), S.ell(152, 158, 13, 6, 0, 2.2, 34), S.ell(30, 44, 10, 8, 0, 2.2, 35), S.ell(92, 28, 6, 4, 0, 1.4, 36)])
MOUND = S.many([S.ell(198, 138, 26, 14, 0, 2.0, 40), S.stroke([(172, 150), (180, 142)], 5, 1.4, seed=41), S.stroke([(216, 142), (222, 156)], 5, 1.4, seed=42)]) - S.ell(194, 150, 9, 7, 0, 0.5, 43)
ROCK = MOUND + S.many([S.ell(14, 66, 12, 8, 0, 2, 44), S.ell(10, 94, 8, 6, 0, 1.6, 45)]) - S.ell(18, 82, 8, 8, 0, 0.4, 46)
ROADS = {"north": ([(64, 2), (64, 22), (58, 46), (44, 66), (30, 82), (20, 86)], 2.0), "east": ([(64, 22), (92, 40), (112, 48), (128, 64), (152, 72), (164, 84), (180, 74), (194, 66)], 1.9), "south": ([(164, 84), (174, 110), (188, 126), (194, 150)], 1.9), "ash": ([(44, 66), (48, 96), (42, 134)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 3, "south": 3, "east": 3, "west": 3}, gaps=[("ell", 64, 6, 9, 8)], fords=[], thicket=None, rock=ROCK, chasm=FIRE + TAIL, water=POOLS, water_deep=3.0)
CLEARINGS = [(64, 13, 10, 8), (18, 86, 8, 6), (196, 64, 12, 8), (194, 154, 10, 6), (40, 140, 9, 7)]
TRODDEN = [(196, 64, 10, 7)]
LIFT, TINT = (1.34, 1.5), (1.05, 0.99, 0.90)
NPC_POSITIONS = {"dwm_stonemaul": (190, 68), "dwm_eggman": (52, 34), "dwm_doorwatch": (184, 158)}
SUBZONES = [("The Singe", 24, 4, 96, 50, None), ("The Rake", 74, 40, 104, 110, None), ("Stonemaul Hold", 176, 38, 50, 52, None), ("The Emberfoot", 4, 58, 46, 42, None), ("The Ashfen", 8, 100, 62, 72, None), ("The Shut Den", 160, 118, 66, 54, None)]
NO_TREES = [(64, 13, 14, 11), (18, 84, 13, 10), (196, 62, 20, 14), (194, 154, 16, 9)]
CHEST_SPOTS = [(40, 28), (142, 24), (212, 50), (28, 140), (72, 162), (148, 146), (216, 164), (204, 112), (140, 92)]


def dress(L):
    # ---- the Singe
    K.put(L, [("stv_tree_dead_giant", 40, 24, 10), ("ek_signpost", 72, 20, 4), ("dw_wagon_wreck", 78, 34, 4), ("fe_ogre_tent", 48, 30, 5), ("campfire_ring", 56, 38, 3), ("vot_beast_ribcage", 140, 28, 6)], nudge=5)
    # ---- the Rake: things that were in the way
    K.put(L, [("ds_kodo_ribcage", 128, 76, 6), ("ds_kodo_spine", 146, 92, 6), ("sn_rib_bones", 108, 84, 5), ("ps_bog_oak_stump", 112, 116, 4), ("ps_bog_oak_stump", 90, 74, 4), ("dw_bone_heap", 134, 112, 3)], nudge=5)
    # ---- Stonemaul Hold: ogres' walls, burnt down to about the height of an ogre's knee
    K.put(L, [("fe_ogre_hut", 206, 56, 9), ("dw_ogre_hut", 184, 52, 8)], road_ok=True, nudge=5)
    K.put(L, [("dw_ogre_palisade", 180, 78, 5), ("dw_ogre_palisade", 206, 80, 5), ("dm_ogre_rack", 200, 68, 4), ("fe_ogre_spit", 194, 58, 4), ("dw_ogre_banner", 214, 70, 5), ("dm_ogre_cookpot", 212, 62, 4), ("fe_ogre_skull_totem", 176, 62, 4)], nudge=5)
    # ---- the Emberfoot, and the Ashfen
    K.put(L, [("den_egg_cluster", 32, 88, 4), ("den_eggshell_pile", 28, 74, 4), ("dw_bone_heap", 38, 80, 3), ("fe_egg_cluster", 40, 92, 4)], nudge=5)
    K.put(L, [("mu_strider_skeleton", 50, 144, 4), ("ps_reed_clump", 36, 126, 3), ("ps_reed_clump", 62, 150, 3), ("cv_first_egg", 26, 152, 4), ("dw_bone_heap", 44, 130, 3)], nudge=5)
    # ---- the Shut Den: and nobody's ever seen it open
    K.put(L, [("ent_iron_crypt_gate", 194, 146, 11)], road_ok=True, nudge=3)
    K.put(L, [("ip_dragon_skull", 176, 160, 6), ("dw_bone_heap", 206, 160, 4), ("dw_bone_heap", 182, 150, 3), ("fe_ogre_skull_totem", 206, 152, 4), ("dw_many_ribs", 216, 166, 5)], nudge=4)


dress_module(globals(), SPEC, rock_h=2.6, chasm_d=4.0, dark=0.0, floor=[("fire", ("searing_gorge/materials/sg_molten.png", 0.96, 0.9, (1.0, 0.96, 0.92)), FIRE + TAIL)],
             ground=[("char", (DM + "dm_ogre_ash.png", 1.0, 0.9, (1.0, 0.98, 0.96)), (GASH + TAIL).grow(3.0) + CROSS, 6.0, 2.0, True)],
             glows=[(FIRE + TAIL, (255, 130, 50), 5.0, 0.34)])
K.install(globals(), SPEC, "It's warm underfoot, and it smells like a bonfire that somebody's put out with soup. There are three long red lines on the ground ahead of you, side by side. They're the same distance apart the whole way.", 7105,
          {"big": [(K.where("dw_dead_tree") + "dw_dead_tree.png", 9)], "mid": [(K.where("ps_bog_oak_stump") + "ps_bog_oak_stump.png", 5), (K.where("dw_dead_tree") + "dw_dead_tree.png", 8)], "small": [(K.where("ps_reed_clump") + "ps_reed_clump.png", 3)], "woods": [(K.where("dw_dead_tree") + "dw_dead_tree.png", 8)]},
          [(0.018, 15, "ps_reed_clump", 3, K.where("ps_reed_clump")), (0.012, 19, "asp_dead_scrub", 3, K.where("asp_dead_scrub"))], spacing=8.0, grove_keep=0.45)
