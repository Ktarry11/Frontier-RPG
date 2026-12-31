"""
Hand-built Brackenwall Village (140x124), the ogres' town in Dustwallow Marsh (docs/dustwallow_brief.md, 24 Dec 2026).

THE DRAWING. One big dry mound with a palisade round it, and the huts in a horseshoe, open to the gate in the north. There's a long table down the middle, laid for forty. They've had a
book off a wreck, and it's about manners.

HARD CONTRACTS (world/homebrew_zones.py): (70, 8) <-> The Drowned Road
"""
from tools import dustwallow_kit as D
from tools.dustwallow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/dustwallow/baked_town"
NAME, REGION = "Brackenwall Village", D.REGION
W, H = 140, 124
ROAD = "The Drowned Road"
DOORS = {(70, 8): (ROAD, (70, 15))}
CAVES = {(70, 8): ("ent_exit_ogre_hall", 9, 8)}
START = (70, 15)
SHEET = D.marsh(root_earth=(D.DM + "dm_ogre_dirt.png", 1.0, 0.7, (1.02, 1.0, 0.94)), road_centre=(D.DM + "dm_ogre_dirt.png", 1.12, 0.75, (1.04, 1.0, 0.92)))
S = Shapes(W, H, 761)
MOUND = S.many([S.ell(70, 66, 54, 44, 0, 3.0, 2), S.ell(70, 16, 17, 14, 0, 2.0, 3), S.ell(24, 92, 14, 11, 0, 2.2, 4), S.ell(118, 88, 13, 12, 0, 2.2, 5)])
YARD = S.many([S.ell(70, 64, 36, 27, 0, 1.6, 6), S.stroke([(70, 6), (70, 42)], 5, 0.8, seed=7)])
WET = S.rect(-20, -20, 170, 150) - MOUND
TABLE = S.rect(66, 52, 74, 84, 0.2, 8)
ROADS = {"gate": ([(70, 4), (70, 40)], 2.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 70, 8, 9, 8)], fords=[], thicket=None, water=WET, water_deep=3.6, wood=S.many([S.ell(20, 94, 8, 6, 0, 2, 9), S.ell(120, 90, 8, 7, 0, 2, 10), S.ell(32, 34, 7, 5, 0, 2, 11), S.ell(110, 34, 7, 5, 0, 2, 12)]))
CLEARINGS = [(70, 16, 10, 8), (70, 64, 30, 22)]
TRODDEN = [(70, 64, 26, 18)]
LIFT, TINT = (1.06, 1.2), (1.0, 1.0, 0.95)
NPC_POSITIONS = {
    "dwm_innkeeper": (44, 56), "dwm_shop": (98, 52), "dwm_smith": (102, 78), "dwm_chief": (70, 90), "dwm_manners": (78, 60), "dwm_cook": (56, 82), "dwm_herbs": (38, 74), "dwm_hides": (90, 92), "dwm_gate": (64, 26), "dwm_poet": (84, 44), "dwm_twins": (60, 58), "dwm_nurse": (46, 90), "dwm_fisher2": (28, 82), "dwm_tauren": (110, 62),
}
SUBZONES = [("The Gate", 50, 4, 40, 32, None), ("Long Table Feast", 52, 46, 36, 44, None)]
NO_TREES = [(70, 16, 15, 12), (70, 66, 46, 36)]
CHEST_SPOTS = [(24, 98), (118, 94), (108, 100)]


def dress(L):
    K.put(L, [("dw_ogre_palisade", 56, 24, 5), ("dw_ogre_palisade", 84, 24, 5), ("dw_ogre_banner", 60, 32, 5), ("dw_ogre_banner", 80, 32, 5)], nudge=4)
    # ---- the huts, in a horseshoe
    K.put(L, [("fe_ogre_hut", 38, 50, 11), ("dw_ogre_hut", 104, 46, 10), ("dw_ogre_hut", 32, 70, 10), ("fe_ogre_hut", 110, 74, 10), ("dw_ogre_hut", 40, 92, 10), ("fe_ogre_hut", 70, 100, 13), ("dw_ogre_hut", 98, 98, 10)], road_ok=True, nudge=5)
    # ---- the long table: laid for forty
    K.put(L, [("ip_table_long", 70, 58, 5), ("ip_table_long", 70, 68, 5), ("ip_table_long", 70, 78, 5)] if "ip_table_long" in K._WHERE else [("goods_table", 70, 56, 4), ("goods_table", 70, 64, 4), ("goods_table", 70, 72, 4), ("goods_table", 70, 80, 4)], nudge=3)
    K.put(L, [("dm_ogre_throne", 70, 87, 5), ("fe_ogre_bonfire", 86, 74, 4), ("fe_ogre_spit", 56, 74, 4), ("dm_ogre_cookpot", 52, 82, 4), ("dm_ogre_keg", 50, 60, 4), ("dm_ogre_keg", 92, 58, 4), ("dm_ogre_rack", 106, 84, 4), ("fe_ogre_skull_totem", 54, 44, 4), ("fe_ogre_skull_totem", 88, 42, 4),
              ("ip_crates", 96, 58, 3), ("ip_barrel_stack", 44, 66, 3), ("ps_hide_rack", 94, 88, 4), ("stv_rowboat", 22, 82, 4), ("wt_rope_hooks", 30, 88, 4), ("ip_bookcase", 84, 60, 4)], nudge=4)


dress_module(globals(), SPEC, rock_h=2.0, ground=[("yard", (D.DM + "dm_ogre_dirt.png", 1.12, 0.75, (1.04, 1.0, 0.92)), YARD, 5.0, 3.0), ("hides", (D.DM + "dm_ogre_hides.png", 0.9, 0.8, (1.0, 1.0, 0.98)), TABLE, 9.0, 0.6, True)],
             glows=[(S.many([S.ell(86, 74, 1, 1), S.ell(56, 74, 1, 1)]), (255, 170, 90), 7.0, 0.34)])
K.install(globals(), SPEC, "There's a very large ogre on the gate. He looks at you, and he looks at a small book, and he moves his lips. Then he says, 'How do you do.'", 7107, D.TREES, D.CLUTTER, spacing=8.0, grove_keep=0.5)
