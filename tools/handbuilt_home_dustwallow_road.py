"""
Hand-built The Drowned Road (232x184), level 36-39, the west of Dustwallow Marsh (docs/dustwallow_brief.md, 24 Dec 2026).

THE DRAWING. A mangrove swamp with a great stone causeway going through it. Theramore built it, dead straight, to march an army to the Barrens on. The marsh has had it back in three
places, and that's where you get your feet wet: the way round each gap is over a hummock with somebody on it.

    The First Arch .......... the west (20,92)              Witch Hill .......... the north-east (170,40): the Hag's Larder
    Darkmist ................ the north-west (62,40)        The Bluefen ......... the middle north (112,44)
    Blackhoof Stand ......... the south (112,148)           The Ogre Gate ....... the south-west (44,150): Brackenwall Village
    The Last Watch .......... the east (200,122): the way to where Theramore was

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 91) <-> Southern Barrens   (44, 168) <-> Brackenwall Village   (228, 119) <-> Where Theramore Was   (178, 24) <-> The Hag's Larder
"""
from tools import dustwallow_kit as D
from tools.dustwallow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/dustwallow/baked_road"
NAME, REGION = "The Drowned Road", D.REGION
W, H = 232, 184
BARRENS, TOWN, RIM, LARDER = "Southern Barrens", "Brackenwall Village", "Where Theramore Was", "The Hag's Larder"
DOORS = {(4, 91): (BARRENS, (11, 92)), (44, 168): (TOWN, (44, 158)), (228, 119): (RIM, (221, 120)), (178, 24): (LARDER, (178, 31))}
CAVES = {(4, 91): ("ent_town_tauren_totems", 8, 8), (44, 168): ("ent_ogre_mound", 10, 9), (228, 119): ("ent_gate_wall_breach", 9, 8), (178, 24): ("ent_mangrove_cave", 10, 9)}
START = (11, 92)
SHEET = D.marsh()
S = Shapes(W, H, 701)
#: dry ground. Everything else is wet, and the edges of everything are up to your knees
HUMMOCKS = {"arch": (18, 92, 24, 17), "darkmist": (62, 40, 38, 25), "bluefen": (112, 48, 17, 13), "blue2": (92, 66, 12, 8), "blue3": (130, 62, 11, 9), "witch": (172, 46, 34, 27), "watch": (206, 120, 26, 20), "field": (170, 146, 22, 15),
            "blackhoof": (112, 150, 30, 19), "ogre": (46, 150, 32, 21), "mid": (76, 104, 20, 13), "mid2": (138, 104, 19, 12), "reed": (22, 128, 12, 8)}
DRY = S.many([S.ell(*v, 0, 3.6, 10 + i) for i, v in enumerate(HUMMOCKS.values())])
#: the causeway, in the four lengths of it that are left
CAUSEWAY = S.many([S.stroke(p, 3.4, 0.15, smooth=False, seed=40 + i) for i, p in enumerate(([(-6, 91), (52, 91)], [(66, 93), (104, 97)], [(122, 100), (164, 107)], [(180, 111), (238, 120)]))])
#: what people have put down since: the ways round
BOARDS = S.many([S.stroke(p, 2.6, 0.3, seed=50 + i) for i, p in enumerate((
    [(50, 90), (56, 80), (66, 92)], [(104, 97), (112, 86), (122, 100)], [(164, 107), (170, 124), (182, 112)], [(44, 74), (40, 62)], [(84, 50), (98, 50)], [(126, 52), (142, 50)], [(100, 70), (110, 62)], [(136, 72), (138, 94)],
    [(172, 72), (166, 104)], [(74, 116), (62, 134)], [(76, 150), (86, 150)], [(140, 150), (150, 148)], [(190, 138), (184, 142)], [(96, 134), (88, 112)], [(20, 108), (22, 122)], [(30, 132), (34, 140)]))])
CRAG = S.many([S.stroke([(142, 26), (152, 18), (168, 15)], 4, 1.8, seed=70), S.stroke([(188, 15), (202, 24), (206, 40)], 4, 1.8, seed=71), S.ell(152, 40, 4, 3, 0, 1.2, 72), S.ell(196, 52, 5, 3, 0, 1.2, 73)])
WET = S.rect(-20, -20, 260, 210) - DRY - CAUSEWAY - BOARDS
ROADS = {"ogre": ([(40, 92), (34, 108), (30, 126), (40, 142), (44, 160)], 2.0), "witch": ([(166, 104), (170, 84), (174, 60), (178, 34)], 2.0), "south": ([(94, 112), (96, 134), (112, 150)], 1.8)}
WOODS = S.many([S.ell(48, 28, 16, 8, 0, 3, 80), S.ell(78, 34, 12, 8, 0, 3, 81), S.ell(56, 54, 12, 5, 0, 2, 82), S.ell(152, 58, 7, 7, 0, 2, 83), S.ell(124, 160, 12, 5, 0, 2, 84), S.ell(98, 160, 9, 5, 0, 2, 85), S.ell(66, 160, 8, 6, 0, 2, 86), S.ell(26, 148, 7, 8, 0, 2, 87), S.ell(212, 134, 10, 5, 0, 2, 88), S.ell(176, 154, 10, 5, 0, 2, 89)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 3, "south": 3}, gaps=[("ell", 4, 91, 9, 8), ("ell", 228, 119, 9, 8), ("ell", 44, 168, 9, 9), ("ell", 178, 24, 8, 7)],
                fords=[], thicket=None, rock=CRAG, water=WET, water_deep=4.2, wood=WOODS, clear=CAUSEWAY.grow(2) + BOARDS.grow(1.5))
CLEARINGS = [(11, 92, 10, 8), (44, 160, 9, 8), (221, 120, 10, 8), (178, 32, 9, 7), (206, 120, 10, 8), (112, 148, 10, 7)]
TRODDEN = [(206, 122, 8, 6)]
LIFT, TINT = (1.04, 1.18), (0.98, 1.0, 0.96)
#: tools/dustwallow_data.py MORE_TOWNS and ELSEWHERE stand them here
NPC_POSITIONS = {"dwm_road_scout": (24, 96), "dwm_seer": (112, 146), "dwm_sergeant": (208, 124), "dwm_hermit": (164, 62)}
SUBZONES = [("The First Arch", 0, 72, 50, 40, None), ("Darkmist", 22, 14, 80, 54, None), ("The Bluefen", 82, 30, 62, 46, None), ("Witch Hill", 140, 10, 72, 66, None), ("The Last Watch", 178, 98, 54, 46, None), ("Blackhoof Stand", 78, 128, 66, 42, None), ("The Ogre Gate", 10, 126, 68, 50, None)]
NO_TREES = [(11, 92, 14, 10), (44, 164, 13, 11), (221, 120, 13, 10), (178, 30, 13, 11), (206, 122, 12, 9), (112, 147, 12, 8)]
CHEST_SPOTS = [(34, 34), (86, 40), (116, 42), (198, 34), (204, 136), (170, 150), (132, 156), (24, 160), (78, 100)]


def dress(L):
    # ---- the First Arch: a gate in a road that nobody's marched down since
    K.put(L, [("ek_signpost", 22, 86, 4), ("dw_wagon_wreck", 34, 98, 4), ("ip_crates", 28, 84, 3), ("ps_bog_lantern_post", 44, 86, 5), ("ps_bog_lantern_post", 18, 98, 5)], nudge=4)
    # ---- lamps along the causeway, about half of them standing
    K.put(L, [("ps_bog_lantern_post", x, y, 5) for x, y in ((72, 89), (96, 92), (128, 97), (152, 102), (190, 108), (214, 113))] + [("ps_fallen_lantern", 84, 99, 3), ("ps_fallen_lantern", 142, 107, 3)], solid=False, nudge=3)
    # ---- Darkmist: spiders, and what they've put by
    K.put(L, [("egg_cocoon_hanging", 52, 38, 4), ("egg_cocoon_hanging", 72, 44, 4), ("egg_cluster_a", 44, 44, 4), ("egg_cluster_b", 82, 30, 4), ("dw_ogre_cocoon", 64, 24, 5), ("dw_wagon_wreck", 60, 46, 4), ("ps_bog_oak_stump", 36, 46, 4)], nudge=5)
    # ---- the Bluefen: nets, and a boat that they won't give back
    K.put(L, [("stv_rowboat", 104, 44, 4), ("wt_rope_hooks", 118, 42, 4), ("stv_boat_wreck", 128, 58, 5), ("dw_bone_heap", 110, 54, 3), ("stv_barrel_stack", 92, 62, 3), ("stv_buoy", 134, 64, 3)], nudge=5)
    # ---- Witch Hill
    K.put(L, [("bd_boat_shed", 162, 52, 8)], road_ok=True, nudge=5)
    K.put(L, [("dm_ogre_cookpot", 184, 44, 4), ("fe_ogre_skull_totem", 188, 34, 4), ("fe_ogre_skull_totem", 168, 34, 4), ("wt_root_arch", 178, 56, 6), ("dw_bone_heap", 192, 42, 3), ("ip_bench", 170, 56, 3), ("ps_bog_lantern_post", 158, 60, 5)], nudge=5)
    # ---- Blackhoof Stand: a tauren camp that burned, and the one who came back to it
    K.put(L, [("fe_ogre_tent", 100, 144, 6), ("fe_ogre_tent", 126, 146, 6), ("fe_ogre_bonfire", 112, 154, 4), ("ds_kodo_ribcage", 92, 154, 6), ("dw_wagon_wreck", 122, 156, 4), ("ps_troll_idol", 106, 140, 5)], nudge=5)
    # ---- the Ogre Gate
    K.put(L, [("dw_ogre_palisade", 32, 160, 5), ("dw_ogre_palisade", 56, 160, 5), ("dw_ogre_banner", 36, 154, 5), ("dw_ogre_banner", 52, 154, 5), ("fe_ogre_skull_totem", 60, 146, 4), ("dm_ogre_keg", 30, 146, 4)], nudge=5)
    # ---- the Last Watch: the end of the road, and the soldiers who were on it that morning
    K.put(L, [("ek_border_watchtower", 200, 112, 11)], road_ok=True, nudge=5)
    K.put(L, [("campfire_ring", 206, 128, 3), ("fe_ogre_tent", 196, 128, 5), ("ip_crates", 214, 126, 3), ("ip_barrel_stack", 194, 118, 3), ("ip_bench", 212, 130, 3)], nudge=5)
    K.put(L, [("ek_cemetery_fence", 162, 142, 3), ("ek_cemetery_fence", 168, 142, 3), ("ek_cemetery_fence", 174, 142, 3), ("dw_bone_heap", 180, 148, 3)], nudge=4)


dress_module(globals(), SPEC, rock_h=2.4, ground=[("flags", D.FLAGS, CAUSEWAY, 11.0, 0.5, True), ("boards", D.PLANKS, BOARDS, 10.0, 0.4, True)],
             glows=[(S.many([S.ell(206, 128, 1, 1), S.ell(112, 154, 1, 1), S.ell(184, 44, 1, 1)]), (255, 180, 100), 6.0, 0.3)])
K.install(globals(), SPEC, "There's a road, and it's a good one, and it goes straight out into the swamp and under it. It comes up again further on. You can see a lamp still lit on the second bit.", 7101, D.TREES, D.CLUTTER, spacing=8.0, grove_keep=0.5)
