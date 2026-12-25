"""
Hand-built The Low Sky (232x188), level 43-46, a long way under the Badlands (docs/low_sky_brief.md, 24 Dec 2026).

THE DRAWING. There's a black lake down here, and it's as flat as a plate, and there are stars in it. They're the roof's: ten thousand years of small blue lights, and the people who came down
here learned to steer by them. The islands are laid out the way that a star chart is, dots and lines, because it's the dots that they built on and the lines that they wanted. It's the Heron:
two wings, a long neck and two feet.

    Lampblack ............ the middle (112,98), the Heron's body: the town           The Landing .......... the west (20,120): up to the Badlands
    The Kettle ........... the left wingtip (28,42): the Flue goes up from here       The Good Spoon ....... the left wing (66,72)
    Old Nan .............. the head (124,18)      The Neck (118,54)                   The Two Boots ........ the feet (86,168) and (144,168)
    The Plough ........... the right wing (162,64)      The Hook ........ the right wingtip (206,40)      The Far Light ........ the east (212,122): to the Dark Quarter

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 119) <-> Badlands South   (228, 121) <-> The Dark Quarter   (28, 30) <-> The Flue
"""
from tools import lowsky_kit as D
from tools.lowsky_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/lowsky/baked_sky"
NAME, REGION = "The Low Sky", D.REGION
W, H = 232, 188
QUARTER, FLUE = "The Dark Quarter", "The Flue"
DOORS = {(4, 119): ("Badlands South", (11, 120)), (228, 121): (QUARTER, (221, 122)), (28, 30): (FLUE, (28, 37))}
CAVES = {(4, 119): ("ent_exit_salt_shaft", 7, 8), (228, 121): ("ent_exit_salt_shaft", 7, 8), (28, 30): ("ent_root_cave", 7, 8)}
START = (11, 120)
SHEET = D.dark()
S = Shapes(W, H, 733)
ISLES = [(112, 98, 32, 22), (20, 120, 19, 15), (66, 72, 17, 13), (28, 42, 18, 15), (118, 54, 14, 10), (124, 19, 18, 12), (162, 64, 17, 13), (206, 40, 18, 15), (212, 122, 20, 15), (104, 138, 13, 10), (86, 168, 18, 12), (144, 168, 18, 12)]
_BODY, _LAND, _SPOON, _KETTLE, _NECK, _NAN, _PLOUGH, _HOOK, _FAR, _TAIL, _B1, _B2 = [(a, b) for a, b, _c, _d in ISLES]
LINES = [(_BODY, _LAND), (_BODY, _SPOON), (_SPOON, _KETTLE), (_BODY, _NECK), (_NECK, _NAN), (_BODY, _PLOUGH), (_PLOUGH, _HOOK), (_BODY, _FAR), (_BODY, _TAIL), (_TAIL, _B1), (_TAIL, _B2), (_KETTLE, _LAND), (_HOOK, _FAR), (_B1, _LAND), (_B2, _FAR)]
LAND = S.many([S.ell(a, b, rx, ry, 0, 2.4, 10 + i) for i, (a, b, rx, ry) in enumerate(ISLES)] + [S.rect(-10, 110, 12, 130, 1.4, 40), S.rect(220, 112, 242, 132, 1.4, 41)])
CAUSEWAYS = S.many([S.stroke([p, q], 3.0, 0.15, smooth=False, seed=50 + i) for i, (p, q) in enumerate(LINES)])
DRY = LAND + CAUSEWAYS
WET = S.rect(-20, -20, W + 20, H + 20) - DRY
YARD = S.ell(112, 100, 17, 9, 0, 1.0, 60)
MOSS = S.many([S.ell(66, 72, 12, 8, 0, 2, 61), S.ell(28, 48, 12, 7, 0, 2, 62), S.ell(162, 64, 12, 8, 0, 2, 63), S.ell(86, 168, 12, 7, 0, 2, 64), S.ell(212, 124, 12, 8, 0, 2, 65), S.ell(124, 16, 12, 6, 0, 2, 66)])
ROADS = {"landing": ([(11, 120), (34, 116)], 1.8), "far": ([(198, 119), (221, 122)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 4, 119, 9, 8), ("ell", 228, 121, 9, 8), ("ell", 28, 31, 8, 7)], fords=[], thicket=None,
                rock=S.many([S.ell(28, 25, 11, 5, 0, 1.4, 70), S.ell(-3, 119, 5, 14, 0, 1.0, 71), S.ell(235, 121, 5, 14, 0, 1.0, 72)]) - S.many([S.rect(24, 28, 32, 40, 0.2, 73), S.rect(1, 116, 14, 126, 0.2, 74), S.rect(218, 118, 231, 128, 0.2, 75)]), water=WET, water_deep=2.4, clear=CAUSEWAYS.grow(1) + YARD.grow(2))
CLEARINGS = [(11, 120, 9, 7), (221, 122, 9, 7), (28, 36, 8, 6), (112, 100, 20, 11)]
TRODDEN = [(112, 100, 16, 8)]
LIFT, TINT = (1.1, 1.2), (0.96, 1.0, 1.06)
NPC_POSITIONS = {"lsk_innkeeper": (100, 94), "lsk_shop": (124, 92), "lsk_smith": (130, 102), "lsk_chart": (112, 90), "lsk_ferry": (92, 104), "lsk_lamps": (118, 106), "lsk_caver": (104, 108), "lsk_cook": (108, 98), "lsk_moss": (136, 96), "lsk_count": (96, 100), "lsk_owl": (88, 96), "lsk_glass": (122, 98), "lsk_bones": (128, 110)}
SUBZONES = [("Lampblack", 80, 78, 66, 44, None), ("The Landing", 0, 104, 42, 34, None), ("The Good Spoon", 48, 58, 36, 28, None), ("The Kettle", 8, 24, 42, 36, None), ("Old Nan", 104, 4, 40, 30, None), ("The Plough", 144, 50, 36, 28, None), ("The Hook", 186, 24, 40, 34, None),
            ("The Far Light", 190, 104, 42, 36, None), ("The Two Boots", 66, 152, 98, 34, None)]
NO_TREES = [(11, 120, 13, 10), (221, 122, 13, 10), (28, 36, 10, 8), (112, 100, 30, 18)]
CHEST_SPOTS = [(18, 50), (60, 78), (132, 14), (214, 34), (168, 58), (80, 172), (152, 172), (206, 130), (24, 128)]
STARS = D.stars(ISLES, LINES, 400, 907, W, H, 2.6)


def dress(L):
    # ---- Lampblack: one street and a jetty, and everybody's lamp has got a lid on it
    K.put(L, [("bd_boat_shed", 90, 90, 7), ("ek_boathouse", 134, 86, 8), ("gob_houseboat", 104, 82, 8), ("ek_granary", 138, 112, 7), ("bd_boat_shed", 90, 114, 7), ("uc_lantern_post", 102, 88, 5), ("uc_lantern_post", 122, 86, 5), ("ps_bog_lantern_post", 96, 110, 5), ("ps_bog_lantern_post", 126, 112, 5)], road_ok=True, nudge=5)
    K.put(L, [("cs_silk_stall", 126, 89, 5), ("na_drafting_table", 114, 86, 4), ("cs_lens_telescope", 106, 84, 5), ("campfire_ring", 110, 101, 3), ("ip_bench", 104, 102, 3), ("ip_bench", 116, 102, 3), ("ip_crates", 88, 102, 3), ("ip_barrel_stack", 134, 106, 3), ("wt_rope_hooks", 86, 108, 4), ("goods_table", 98, 91, 3), ("stv_dock_winch", 138, 100, 4), ("ip_bookcase", 118, 86, 4)], nudge=4)
    K.put(L, [("stv_rowboat", 78, 112, 4), ("stv_rowboat", 146, 108, 4), ("stv_raft", 96, 122, 4), ("ash_canoe_jetty", 74, 92, 7)], solid=False, nudge=4)
    # ---- the Landing: what they came down with
    K.put(L, [("ip_crates", 26, 112, 3), ("campfire_ring", 30, 126, 3), ("ek_signpost", 18, 113, 4), ("sn_rope_coil", 14, 127, 3), ("ps_bog_lantern_post", 34, 116, 5)], nudge=4)
    # ---- the wingtips and the feet
    K.put(L, [("cs_glow_moss_curtain", 18, 36, 5), ("cs_glow_moss_curtain", 40, 40, 5), ("dw_web_cocoon", 36, 50, 4), ("wt_glow_tree", 58, 80, 8), ("wt_glow_tree", 78, 66, 7), ("wt_glow_tree", 110, 52, 7), ("wt_glow_tree", 172, 70, 8), ("wt_glow_tree", 12, 48, 8), ("wt_glow_tree", 218, 34, 8), ("wt_glow_tree", 110, 142, 7), ("wt_glow_tree", 98, 164, 8), ("wt_glow_tree", 134, 164, 8), ("wt_glow_tree", 30, 110, 8), ("cs_star_ring", 206, 34, 6), ("cs_broken_lens", 214, 44, 4), ("cs_lens_telescope", 198, 44, 5), ("cs_star_bench", 124, 24, 4), ("cs_magister_lens_statue", 124, 12, 7),
              ("dh_wrecked_skiff", 80, 164, 6), ("stv_boat_wreck", 150, 162, 5), ("dw_bone_heap", 94, 172, 3), ("ud_cocooned_shape", 138, 172, 4), ("cs_star_fountain", 162, 60, 6), ("cs_glow_lilies", 66, 66, 3), ("ps_bog_lantern_post", 204, 116, 5), ("ps_bog_lantern_post", 220, 116, 5), ("sf_lamp_post", 212, 130, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("setts", D.SETTS, YARD, 11.0, 1.4, True), ("boards", D.PLANKS, CAUSEWAYS - LAND.grow(-2.5), 11.0, 0.3, True), ("moss", (D.CS + "cs_glow_moss.png", 0.62, 0.62, (0.88, 1.0, 1.1)), MOSS, 8.0, 3.0)],
             decals=[(f"lowsky/star_{n}.png", x - s / 2, y - s / 2, s, s, 0.0) for i, (x, y) in enumerate(STARS) for n, s in [("big", 3.0) if i % 19 == 0 else ("mid", 1.7) if i % 4 == 0 else ("small", 0.7 + 0.2 * (i % 3))]],
             glows=[(MOSS, (90, 200, 210), 4.0, 0.07), (S.many([S.ell(110, 101, 1, 1), S.ell(102, 90, 1, 1), S.ell(122, 88, 1, 1), S.ell(96, 112, 1, 1), S.ell(126, 114, 1, 1), S.ell(34, 118, 1, 1)]), (255, 196, 110), 7.0, 0.34)])
K.install(globals(), SPEC, "You come out at the bottom of the shaft, and it's night. There are stars. You look down, and there are stars there too, and there's a long line of planks going out between them. You're four thousand feet under the Badlands.", 7311, D.TREES, D.CLUTTER, spacing=8.0, grove_keep=0.3)
