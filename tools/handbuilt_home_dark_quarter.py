"""
Hand-built The Dark Quarter (220x188), level 45-48, the bottom of the same lake (docs/low_sky_brief.md, 24 Dec 2026).

THE DRAWING. The stars went out over here first, a quarter of the sky at a time, and the lake's gone with them. So it's a dry shore, and then an older one below it, and then an older one,
in rings, going down to the south-west, and at the middle of them all there's a dome with every one of its lamps lit. It's a quarter of a circle, like a slice out of a clock.
There's silk coming down from the roof in ropes, and lying about on the ground in drifts, and nobody in Lampblack will tell you what that means.

    The First Shore ...... the outside ring: the way in from the north (112,8), the way out to the Gorge Rim in the east (214,128)
    The Drifts ........... the second ring: silk, knee deep        The Nursery .......... its east end (176,58): the Spinning Room
    The Last Water ....... the third ring: what's left of the lake        Counting House Yard ...... the middle (34,152): the Cabinet of Stars

HARD CONTRACTS (world/homebrew_zones.py)
  (112, 4) <-> The Low Sky   (216, 128) <-> The Gorge Rim   (24, 146) <-> The Cabinet of Stars   (180, 40) <-> The Spinning Room
"""
import math

from tools import lowsky_kit as D
from tools.lowsky_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/lowsky/baked_quarter"
NAME, REGION = "The Dark Quarter", D.REGION
W, H = 220, 188
ABOVE, CABINET, SPIN = "The Low Sky", "The Cabinet of Stars", "The Spinning Room"
DOORS = {(112, 4): (ABOVE, (112, 11)), (216, 128): ("The Gorge Rim", (209, 129)), (24, 146): (CABINET, (24, 153)), (180, 40): (SPIN, (180, 47))}
CAVES = {(112, 4): ("ent_exit_salt_shaft", 7, 8), (216, 128): ("ent_exit_salt_shaft_b", 7, 8), (24, 146): ("ent_door_ae_stair_down", 9, 8), (180, 40): ("ent_exit_root_hollow", 7, 8)}
START = (112, 12)
SHEET = D.dark(forest_floor=(D.DW + "dw_dead_streambed.png", 0.86, 0.6, (0.9, 0.98, 1.12)), forest_grass=(D.DW + "dw_cracked_earth.png", 0.8, 0.55, (0.9, 0.98, 1.12)), fern_floor=(D.DW + "dw_scree.png", 1.05, 0.6, (0.9, 1.0, 1.12)),
               cliff_a=(D.DW + "dw_rock_wall.png", 0.92, 0.45, (0.9, 0.98, 1.16)), cliff_b=(D.DW + "dw_rock_wall.png", 0.8, 0.45, (0.9, 0.98, 1.16)))
S = Shapes(W, H, 739)
AX, AY = 12, 176


def at(r, deg):
    """A spot in the slice: how far out from the dome, and which way (0 is east, 90 is straight up)."""
    return AX + r * math.cos(math.radians(deg)), AY - r * math.sin(math.radians(deg))


def arc(r, a, b, n=16):
    return [at(r, a + (b - a) * i / n) for i in range(n + 1)]


def taper(*ws, n=16):
    """A width for each point of an arc, thin at both ends."""
    return [ws[int(i / n * (len(ws) - 1))] + (ws[min(len(ws) - 1, int(i / n * (len(ws) - 1)) + 1)] - ws[int(i / n * (len(ws) - 1))]) * (i / n * (len(ws) - 1) % 1) for i in range(n + 1)]


#: the old shores: a low step down at each, with the ways through that the water cut
STEPS = [(58, [(4, 34), (46, 66), (78, 96)]), (102, [(-2, 18), (28, 50), (60, 86)]), (150, [(2, 20), (29, 52), (62, 80)])]
SHORES = S.many([S.stroke(arc(r, a, b), taper(1.4, 2.6, 2.8, 2.4, 1.2), 0.5, seed=10 + 7 * i + j) for i, (r, gaps) in enumerate(STEPS) for j, (a, b) in enumerate(gaps)])
EDGE = S.rect(-20, -20, W + 20, H + 20) - S.poly([(-20, 210), (-20, -4)] + [at(196 + 5 * math.sin(k * 1.7), 92 - k * 4.2) for k in range(24)] + [(240, 210)], 2.4, seed=40)
RIM = S.many([S.rect(-20, -20, 4, 210, 2.0, 41), S.rect(-20, 183, 240, 210, 2.0, 42)])
WAYS = S.many([S.stroke([(112, 1), (112, 18), (106, 34)], 5.0, 0.4, seed=43), S.stroke([(219, 128), (204, 129), (190, 126)], 5.0, 0.4, seed=44), S.rect(20, 142, 28, 158, 0.2, 45), S.rect(176, 38, 184, 52, 0.2, 46)])
ROCK = SHORES + EDGE + RIM + S.many([S.ell(24, 138, 15, 7, 0, 1.4, 47), S.ell(180, 34, 12, 6, 0, 1.4, 48)]) - WAYS
WATER = S.many([S.stroke(arc(80, 6, 34), taper(1.0, 4.4, 5.4, 3.0, 1.0), 1.4, seed=50), S.stroke(arc(82, 52, 80), taper(1.0, 3.6, 4.6, 4.0, 1.0), 1.4, seed=51), S.ell(150, 150, 6, 3.6, 0, 1.0, 52), S.ell(64, 40, 5, 3.4, 0, 1.0, 53)])
SILK = S.many([S.ell(*at(126, d), 11 + 3 * (i % 2), 7, 0, 2.6, 60 + i) for i, d in enumerate((8, 22, 38, 54, 70, 84))] + [S.ell(180, 56, 17, 11, 0, 2.6, 70), S.ell(*at(172, 20), 10, 6, 0, 2.2, 71), S.ell(*at(172, 66), 10, 6, 0, 2.2, 72)])
#: the tide marks: a white line for every place that it stopped at on the way down, and the thick ones are where it stopped for a thousand years
TIDES = S.many([S.stroke(arc(r, -6, 98, 40), w, 0.4, seed=90 + k) for k, (r, w) in enumerate(((46, 0.9), (70, 0.5), (75, 1.0), (108, 0.8), (134, 0.5), (139, 1.1), (143, 0.4), (176, 0.9)))])
SHELVES = S.many([S.stroke(arc(r, -6, 98, 40), 6.5, 0.8, seed=120 + k) for k, r in enumerate((49, 85, 121, 157))])
YARD = S.ell(30, 158, 22, 13, 0, 1.0, 80) & S.rect(4, 142, 70, 183, 0)
ROADS = {"down": ([(112, 12), (106, 40), (88, 72), (66, 112), (44, 140), (32, 154)], 2.0), "out": ([(208, 129), (176, 130), (140, 138), (96, 148), (58, 156), (34, 158)], 2.0), "nursery": ([(106, 40), (140, 58), (178, 50)], 1.7)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 112, 6, 8, 9), ("ell", 214, 128, 9, 8), ("ell", 24, 150, 8, 7), ("ell", 180, 44, 8, 7)], fords=[], thicket=None,
                rock=ROCK, water=WATER, water_deep=2.6, clear=YARD.grow(1))
CLEARINGS = [(112, 12, 9, 8), (208, 129, 9, 7), (28, 158, 16, 9), (180, 50, 9, 7)]
TRODDEN = [(28, 158, 14, 8)]
LIFT, TINT = (1.08, 1.18), (0.98, 1.0, 1.05)
NPC_POSITIONS = {}
SUBZONES = [("Counting House Yard", 4, 138, 60, 46, None), ("The Nursery", 154, 34, 48, 40, None), ("The Last Water", 64, 84, 44, 54, None), ("The Drifts", 88, 46, 62, 56, None), ("The First Shore", 72, 0, 90, 44, None), ("The Far Rim", 150, 96, 70, 60, None), ("The Low Shelf", 4, 60, 56, 60, None)]
NO_TREES = [(112, 12, 12, 10), (208, 129, 12, 10), (28, 158, 24, 14), (180, 48, 12, 10)]
CHEST_SPOTS = [(70, 30), (150, 26), (192, 90), (120, 170), (180, 172), (18, 78), (56, 84), (132, 104), (104, 118)]


def dress(L):
    # ---- the yard: every lamp that they could buy, and all of them lit
    K.put(L, [(n, x, y, 5) for n, x, y in (("sf_lamp_post", 14, 156), ("sf_lamp_post", 34, 150), ("sf_lamp_post", 46, 158), ("sf_lamp_post", 40, 170), ("sf_lamp_post", 22, 172))] + [("cs_orrery", 40, 162, 6), ("cs_lens_telescope", 12, 166, 5), ("na_drafting_table", 48, 168, 4), ("cs_quiet_lens_banner", 16, 150, 5), ("cs_quiet_lens_banner", 33, 145, 5)], nudge=5)
    # ---- silk, off the roof
    K.put(L, [("ud_cocooned_shape", *map(round, at(126, d)), 6) for d in (8, 22, 38, 54, 70, 84)] + [("dw_web_cocoon", *map(round, at(r, d)), 5) for r, d in ((118, 14), (134, 30), (120, 46), (134, 62), (118, 76), (170, 24), (172, 60), (168, 72))], nudge=6)
    K.put(L, [("egg_cocoon_hanging", 172, 54, 4), ("egg_cocoon_hanging", 188, 56, 4), ("ud_cocooned_shape", 166, 60, 6), ("ud_cocooned_shape", 194, 62, 6), ("web_tangle", 176, 64, 4)], nudge=5)
    # ---- what was on the bottom of the lake
    K.put(L, [("stv_boat_wreck", 96, 92, 6), ("dh_wrecked_skiff", 150, 120, 6), ("stv_rowboat", 74, 128, 4), ("stv_anchor", 124, 84, 4), ("dw_bone_heap", 60, 56, 3), ("ps_bog_lantern_post", 118, 24, 5), ("ps_bog_lantern_post", 196, 124, 5), ("ek_signpost", 104, 22, 4), ("cs_broken_lens", 132, 146, 5), ("cs_star_ring", 90, 162, 6),
              ("ff_fallen_lantern", 156, 100, 4), ("ps_fallen_lantern", 52, 104, 3), ("stv_dock_crane", 190, 140, 7), ("ip_crates", 186, 134, 3)], nudge=6)


dress_module(globals(), SPEC, rock_h=2.0,
             ground=[("setts", D.SETTS, YARD, 11.0, 1.4, True), ("shelf", (D.DW + "dw_cave_floor.png", 0.7, 0.6, (0.86, 0.98, 1.2)), SHELVES, 6.0, 5.0), ("tide", ("desolace/ground/ds_borax_crust.png", 0.5, 0.35, (0.9, 0.98, 1.12)), TIDES, 9.5, 0.9), ("silk", (D.DW + "dw_web_floor.png", 1.12, 0.35, (0.96, 1.0, 1.1)), SILK, 9.0, 3.4, True)],
             glows=[(YARD, (255, 196, 110), 16.0, 0.16), (S.many([S.ell(x, y, 1, 1) for x, y in ((14, 157), (34, 151), (46, 159), (40, 171), (22, 173), (118, 25), (196, 125))]), (255, 196, 110), 7.0, 0.3), (SILK, (190, 214, 255), 4.0, 0.08)])
K.install(globals(), SPEC, "You look up out of habit, and there's nothing there. You can hear water, a long way off, going down. There's one light in the whole place, and it's a big one, and somebody's walking about in front of it with a notebook.", 7321,
          {**D.TREES, "big": [D._T("cs_crystal_dark", 5)], "mid": [D._T("cs_crystal_dark", 4)], "small": [D._T("dw_bone_heap", 2)], "woods": [D._T("cs_crystal_dark", 5)]}, [(0.004, 40, "dw_bone_heap", 2, K.where("dw_bone_heap"))], spacing=11.0, grove_keep=0.3)
