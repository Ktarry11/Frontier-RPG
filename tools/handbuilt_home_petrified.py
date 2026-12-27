"""
Hand-built: the Petrified Sea (236x212), level 51-54, prestige 1 (docs/petrified_sea_brief.md, 26 Dec 2026).

THE PLACE. A sea with a storm on it, all of it stone. The swells run from the north to the south, each a hill of malachite with white quartz along the top, and you walk in the troughs. They all bend round the Eye, which is a whirlpool with a hole down the middle.

    Dead Reckoning ..... the town, three ships in a trough, in the south (118,170)    The Eye .......... the whirl, in the north (122,54)
    The Long Swell ..... south-west (54,168)                                          The Kelp Stand ... north-east (196,44)
    The Wreck Field .... west (36,104)                                                The High Reef .... east (190,110)
    The Flat Calm ...... north-west, black and smooth (40,38)                         The Pod .......... south-east, seven whales (190,176)

HARD CONTRACTS (world/homebrew_zones.py)
  (118, 207) <-> East Azshara   (122, 50) <-> Full Fathom Five   (220, 22) <-> the Air Pocket   (222, 118) <-> the Swim-Through
"""
from tools import petrified_kit as D
from tools.petrified_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/petrified/baked"
NAME, REGION = "The Petrified Sea", D.REGION
W, H = 236, 212
FATHOM, POCKET, SWIM = "Full Fathom Five", "The Air Pocket", "The Swim-Through"
HOST = ("East Azshara", (0, 0))
DOORS = {(118, 207): ("East Azshara", (118, 199)), (122, 50): (FATHOM, (122, 58)), (220, 22): (POCKET, (213, 25)), (222, 118): (SWIM, (214, 118))}
CAVES = {(118, 207): ("ent_pt_hull", 9, 8), (122, 50): ("ent_pt_shaft", 9, 9), (220, 22): ("ent_pt_pocket", 7, 7), (222, 118): ("ent_pt_swim", 8, 8)}
START = (118, 199)
SHEET = D.sea()
S = Shapes(W, H, 1701)


def _swell(pts, widths, seed):
    """One wave: a hill you go round, its foam along the top of it, the long pale slope at its back, and the blue trough in front of it."""
    hill = S.stroke(pts, [w * 1.15 for w in widths], 0.9, seed=seed)
    top = S.stroke([(x + 0.6, y) for x, y in pts], [max(0.7, w * 0.42) for w in widths], 1.0, seed=seed + 1)
    up = abs(pts[-1][1] - pts[0][1]) > abs(pts[-1][0] - pts[0][0])           # it runs north to south, so its back's to the west
    dx, dy = (1, 0) if up else (0, 1)
    back = S.stroke([(x - dx * w * 1.25, y - dy * w * 1.25) for (x, y), w in zip(pts, widths)], [w * 2.3 for w in widths], 1.6, seed=seed + 100)
    face = S.stroke([(x + dx * w * 1.35, y + dy * w * 1.35) for (x, y), w in zip(pts, widths)], [w * 2.0 for w in widths], 1.6, seed=seed + 200)
    return hill, top, back, face


_SWELLS = [_swell(p, w, 40 + 2 * i) for i, (p, w) in enumerate((
    ([(24, 126), (30, 142), (28, 160), (32, 178)], [1.6, 4.2, 5.0, 2.0]), ([(50, 132), (57, 150), (56, 168)], [1.6, 4.6, 2.0]), ([(46, 184), (56, 192), (72, 194)], [1.8, 3.8, 1.8]), ([(78, 140), (82, 158), (79, 178), (84, 192)], [1.8, 5.2, 5.2, 2.0]),
    ([(100, 134), (118, 140), (136, 136)], [1.8, 4.4, 1.8]), ([(152, 150), (156, 166), (152, 184)], [1.8, 5.0, 2.2]), ([(66, 76), (72, 94), (70, 112)], [1.8, 4.8, 2.0]), ([(18, 74), (30, 80), (44, 78)], [1.6, 3.8, 1.8]), ([(92, 100), (108, 110), (128, 110)], [1.8, 4.2, 1.8]),
    ([(150, 84), (158, 98), (156, 116)], [1.8, 4.6, 2.0]), ([(164, 18), (172, 32), (170, 50)], [1.8, 4.2, 2.0]), ([(76, 18), (80, 32), (74, 48)], [1.8, 4.4, 2.0]), ([(150, 126), (166, 134), (184, 136)], [1.6, 3.8, 1.6])))]
SWELLS, TOPS, BACKS, FACES = (S.many([row[i] for row in _SWELLS]) for i in range(4))
# the Eye: three broken walls going round, each lower than the one outside it
EYE = S.ell(122, 54, 33, 27, 0, 1.6, 2)
EYE_IN, EYE_MID, EYE_CORE = S.ell(122, 54, 24, 19, 0, 1.4, 3), S.ell(122, 54, 15, 12, 0, 1.2, 4), S.ell(122, 52, 8, 6, 0, 0.8, 5)


def _arc(rx, ry, a, b, w, seed):
    import math
    n = 12
    return S.stroke([(122 + rx * math.cos(math.radians(a + (b - a) * i / n)), 54 + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)], [w * (0.45 + 0.55 * math.sin(math.pi * (i + 0.6) / (n + 1.2))) for i in range(n + 1)], 0.5, seed=seed)


_ARCS = [(33, 27, 100, 200, 3.4), (33, 27, 225, 330, 3.4), (33, 27, 352, 440, 3.0), (23, 18, 150, 262, 2.4), (23, 18, 292, 410, 2.4)]
WHIRL = S.many([_arc(*r, 70 + i) for i, r in enumerate(_ARCS)])
WHIRL_TOPS = S.many([_arc(a, b, c + 6, d - 6, w * 0.34, 80 + i) for i, (a, b, c, d, w) in enumerate(_ARCS)])
# the reef: hills of it, and the ground round each is its own color
ROSE, RED, AMBER = S.ell(182, 94, 17, 13, 10, 2.4, 10), S.ell(206, 110, 16, 15, 0, 2.4, 11), S.ell(186, 122, 13, 9, -10, 2.2, 12)
REEF_HILLS = S.many([S.ell(178, 88, 6, 5, 0, 1.6, 13), S.ell(210, 98, 6, 5, 0, 1.6, 14), S.ell(212, 128, 7, 5, 0, 1.6, 15), S.ell(192, 108, 4, 3, 0, 1.0, 16)])
KELP = S.ell(196, 46, 25, 21, 0, 2.4, 17)
CALM = S.ell(40, 40, 27, 20, 8, 2.2, 18)
CALM_IN = S.ell(40, 39, 17, 12, 8, 2.0, 19)
WRECKS = S.ell(36, 104, 24, 16, 0, 2.4, 20)
POD = S.poly([(166, 158), (186, 150), (212, 154), (224, 172), (216, 192), (192, 198), (170, 190)], 3.0, 5, seed=21)
WHALES = S.many([S.ell(182, 164, 9, 3.6, -20, 0.6, 22), S.ell(206, 166, 8, 3.2, 14, 0.6, 23), S.ell(196, 184, 10, 4.0, -8, 0.6, 24), S.ell(176, 182, 5, 2.2, 30, 0.4, 25), S.ell(214, 182, 5, 2.2, 60, 0.4, 26)])
TOWN = S.ell(118, 170, 25, 17, 0, 1.6, 27)


def _hull(cx, cy, long, wide, turn, seed):
    """A ship's deck from above: square at the stern, and a point at the bow."""
    import math
    c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = [(-.5, -.34), (-.42, -.46), (-.1, -.5), (.2, -.44), (.38, -.24), (.5, 0), (.38, .24), (.2, .44), (-.1, .5), (-.42, .46), (-.5, .34)]
    return S.poly([(cx + u * long * c - v * wide * d, cy + u * long * d + v * wide * c) for u, v in pts], 0.2, seed=seed)


DECKS = S.many([_hull(108, 164, 38, 13, -6, 28), _hull(131, 173, 32, 12, 168, 29), _hull(107, 180, 28, 10, 8, 30), S.stroke([(112, 164), (114, 182)], 2.0, seed=31), S.stroke([(114, 172), (124, 172)], 2.0, seed=32), S.stroke([(118, 178), (118, 188)], 2.0, seed=33)])
SPRAY = S.many([S.stroke(p, w, 0.8, seed=140 + i) for i, (p, w) in enumerate((     # foam that had come off the tops, lying in streaks
    ([(62, 128), (66, 146), (64, 160)], [0.5, 1.6, 0.4]), ([(88, 120), (102, 124), (116, 122)], [0.4, 1.5, 0.4]), ([(134, 118), (146, 116), (152, 120)], [0.4, 1.3, 0.4]), ([(90, 64), (94, 78), (92, 92)], [0.4, 1.6, 0.5]), ([(160, 62), (164, 78)], [0.6, 1.2]), ([(14, 176), (20, 190), (34, 194)], [0.4, 1.4, 0.4]),
    ([(142, 188), (152, 196), (162, 194)], [0.4, 1.4, 0.4]), ([(54, 62), (58, 72), (56, 84)], [0.4, 1.4, 0.4]), ([(226, 62), (224, 76), (226, 90)], [0.4, 1.5, 0.4]), ([(38, 150), (42, 162), (40, 176)], [0.4, 1.4, 0.4]), ([(106, 88), (118, 92), (128, 90)], [0.4, 1.2, 0.4]), ([(180, 144), (196, 142), (212, 144)], [0.4, 1.4, 0.4]))) ])
ROADS = {"in": ([(118, 211), (118, 182)], 2.4), "north": ([(118, 158), (142, 144), (142, 126), (138, 104), (126, 90), (122, 78), (122, 60)], 2.0), "west": ([(98, 170), (92, 150), (92, 130), (76, 122), (54, 116), (36, 108)], 2.0), "calm": ([(34, 100), (50, 88), (54, 70), (46, 54)], 1.6),
         "swell": ([(92, 166), (68, 176), (44, 170), (42, 144), (44, 120)], 1.7), "east": ([(142, 126), (160, 122), (178, 110)], 2.0), "swim": ([(194, 116), (214, 118)], 1.5), "kelp": ([(170, 104), (164, 76), (180, 60), (192, 48), (210, 28)], 1.7), "pod": ([(138, 172), (146, 190), (166, 186), (188, 174)], 1.8), "over": ([(188, 160), (192, 142), (190, 126)], 1.6)}
WOODS = S.many([S.ell(184, 34, 9, 6, 0, 1.8, 90), S.ell(208, 44, 8, 8, 0, 1.8, 91), S.ell(190, 58, 6, 4, 0, 1.6, 92), S.ell(204, 60, 7, 4, 0, 1.6, 93), S.ell(178, 46, 4, 6, 0, 1.4, 94), S.ell(222, 52, 5, 9, 0, 1.6, 95)])
RIM = (S.poly([(-20, -20), (256, -20), (256, 10), (214, 8), (176, 5), (140, 10), (104, 5), (66, 9), (30, 6), (10, 14), (-20, 16)], 3.0, 5, seed=96) + S.poly([(-20, 0), (8, 14), (4, 50), (9, 86), (4, 124), (10, 160), (4, 200), (-20, 230)], 3.0, 5, seed=97)
       + S.poly([(256, 0), (230, 20), (234, 60), (228, 96), (233, 140), (227, 176), (232, 230), (256, 230)], 2.4, 5, seed=98) + S.poly([(-20, 230), (-20, 204), (30, 201), (70, 206), (106, 202), (108, 230)], 2.4, 5, seed=99) + S.poly([(128, 230), (130, 202), (160, 206), (200, 203), (256, 206), (256, 230)], 2.4, 5, seed=100))
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 118, 204, 9, 9)], fords=[], thicket=None, chasm=None, water=None,
                wood=WOODS, clear=TOWN.grow(1) + EYE + CALM + WRECKS + POD + ROSE + RED + AMBER, rock=RIM + SWELLS + WHIRL + REEF_HILLS + WHALES)
CLEARINGS = [(118, 199, 8, 7), (122, 58, 7, 5), (213, 25, 6, 5), (214, 118, 6, 5), (118, 170, 22, 13), (40, 40, 18, 13), (196, 48, 8, 6)]
BLUEBELL_PATCHES = [(110, 92, 8, 5), (150, 176, 5, 7), (60, 100, 6, 5)]
TRODDEN = []
LIFT, TINT = (1.2, 1.2), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"pts_innkeeper": (106, 168), "pts_shop": (128, 168), "pts_smith": (134, 172), "pts_mayor": (118, 164), "pts_fisher": (98, 178), "pts_troll": (110, 178), "pts_tauren": (124, 184), "pts_undead": (100, 164), "pts_orc": (138, 180), "pts_goblin": (130, 180), "pts_ines": (112, 172)}
SUBZONES = [("Dead Reckoning", 92, 154, 54, 34, None), ("The Eye", 88, 26, 70, 56, None), ("The High Reef", 164, 80, 66, 56, None), ("The Kelp Stand", 168, 18, 62, 54, None), ("The Flat Calm", 10, 18, 60, 46, None), ("The Wreck Field", 8, 84, 58, 38, None), ("The Long Swell", 10, 124, 80, 74, None), ("The Pod", 160, 146, 68, 54, None)]
NO_TREES = [(118, 170, 29, 20), (122, 54, 38, 32), (40, 40, 30, 23), (36, 104, 28, 20), (194, 108, 36, 30), (194, 176, 34, 27), (118, 200, 10, 12), (213, 25, 8, 7)]
CHEST_SPOTS = [(16, 24), (92, 14), (226, 66), (18, 196), (150, 60), (222, 198), (64, 134), (100, 90)]
NPCS = {"wrecks": (46, 112), "reef": (174, 114), "kelp": (184, 62), "pod": (166, 176), "calm": (56, 52)}
SPOTS = {"hole": [70, 164], "calm": [40, 40], "whale": [190, 172], "whale_small": [178, 188], "whale_eye": [204, 174], "deck": [116, 164], "nets": [96, 176], "reef_top": [198, 100], "eye_edge": [122, 74], "square": [118, 174], "pump": [122, 62]}


def dress(L):
    # ---- Dead Reckoning: three ships in the trough, with planks between them, and all the houses that would fit on
    K.put(L, [("pt_ship_human", 100, 154, 16), ("pt_ship_orc", 136, 160, 15), ("pt_ship_troll", 90, 176, 11), ("troll_stilt_hut", 92, 164, 8), ("cs_patched_shelter", 122, 164, 6), ("cs_patched_shelter", 140, 176, 6)], road_ok=True, nudge=5)
    K.put(L, [("signal_tower", 118, 156, 9), ("pw_drying_net", 104, 178, 5), ("fish_drying_rack", 126, 174, 5), ("pw_lobster_pots", 136, 176, 4), ("fish_crates_traps", 114, 180, 4), ("dock_lantern_post", 108, 184, 5), ("dock_lantern_post", 128, 186, 5), ("pt_buoy", 122, 190, 4), ("pt_posts", 110, 190, 4), ("bs_mess_table", 118, 178, 4),
              ("bs_barrel_cluster", 102, 164, 4), ("bs_ships_bell", 118, 168, 4), ("bs_crate_stack", 138, 168, 4), ("bs_chart_table", 122, 164, 4), ("bs_sail_bundle", 100, 180, 3), ("bs_hanging_lantern", 112, 174, 3), ("pt_splash", 142, 184, 4), ("pt_cluster_white", 94, 186, 4), ("pt_canoe", 88, 180, 5)], road_ok=True, nudge=5)
    # ---- the Wreck Field: everybody who came in at nine knots
    K.put(L, [("pt_galleon", 27, 92, 21), ("pt_raider", 50, 98, 17), ("pt_ship_undead", 18, 112, 16), ("pt_ship_elf", 42, 86, 16), ("pt_ship_human", 38, 108, 15), ("pt_ship_orc", 58, 112, 14), ("pt_wreck_prow", 14, 100, 8), ("pt_ship_troll", 28, 120, 11), ("bs_rope_coil", 44, 118, 3), ("pt_wreck_prow", 34, 114, 8), ("pt_wreck_prow", 58, 106, 7), ("pt_rowboat", 28, 104, 4), ("pt_figurehead", 50, 114, 5), ("bs_cannon_deck", 24, 116, 4), ("pt_buoy", 42, 104, 4), ("bs_powder_barrels", 54, 92, 4), ("pt_canoe", 16, 98, 5)], nudge=5)
    # ---- the Flat Calm: nearly nothing
    K.put(L, [("pt_rowboat", 40, 34, 5), ("pt_statue", 26, 40, 7), ("pt_splash", 58, 34, 4), ("pt_cluster_white", 20, 28, 4), ("pt_obelisk", 48, 48, 7)], nudge=4)
    # ---- the Eye
    K.put(L, [("pt_spire", 104, 66, 9), ("pt_wreck_prow", 142, 46, 8), ("pt_splash", 112, 40, 5), ("pt_splash", 134, 66, 5), ("pt_ship_human", 146, 76, 11), ("bs_crate_stack", 130, 58, 4), ("bs_powder_barrels", 114, 58, 4), ("pw_brass_heap", 132, 52, 5), ("cs_lift_pulley", 114, 50, 6)], nudge=5)
    # ---- the High Reef
    K.put(L, [("pt_fan_rose", 172, 98, 9), ("pt_pillars_rose", 188, 88, 8), ("pt_worms", 180, 102, 6), ("pt_reef_rock", 194, 94, 6), ("pt_fan_rose", 192, 100, 7), ("pt_tubes_carnelian", 202, 104, 9), ("pt_coral_arch", 206, 114, 10), ("pt_cluster_mixed", 214, 108, 7), ("pt_tubes_carnelian", 200, 122, 7), ("pt_cluster_mixed", 198, 114, 6),
              ("pt_barrel_amber", 182, 120, 8), ("pt_brain_ring", 190, 126, 7), ("pt_barrel_amber", 176, 126, 6), ("pt_fan_amethyst", 220, 104, 8), ("pt_outcrop", 170, 88, 7), ("pt_glass_blue", 216, 126, 7), ("pt_clam", 186, 112, 5)], nudge=5)
    # ---- the Kelp Stand
    K.put(L, [("pt_holdfast", 196, 40, 6), ("pt_holdfast", 188, 52, 5), ("pt_bladders", 202, 52, 6), ("pt_clam", 200, 34, 5), ("kf_murloc_hut", 212, 36, 7), ("pt_kelp", 186, 42, 11), ("pt_kelp", 200, 46, 12), ("pt_rowboat", 180, 66, 5)], nudge=5)
    # ---- the Pod
    K.put(L, [("pt_ribs", 194, 158, 9), ("pt_skull", 184, 172, 8), ("pt_spine", 172, 172, 7), ("pt_ribs", 210, 176, 8), ("pt_claw_arch", 198, 172, 8), ("pt_splash", 190, 194, 5), ("pt_cluster_white", 170, 164, 4), ("pt_clam", 218, 190, 4)], nudge=5)
    # ---- the Long Swell, and by the roads
    K.put(L, [("pt_stack", 66, 150, 9), ("pt_stack", 40, 186, 8), ("pt_statue", 70, 182, 7), ("pt_splash", 40, 134, 5), ("pt_buoy", 72, 166, 4), ("pt_canoe", 18, 150, 5), ("pt_splash", 90, 118, 4), ("pt_figurehead", 146, 112, 5), ("pt_stack", 136, 92, 8), ("pt_buoy", 160, 128, 4), ("pt_tree_jet", 62, 82, 7), ("pt_obelisk", 88, 88, 7), ("cs_signpost", 114, 192, 4)], nudge=5)


dress_module(globals(), SPEC, rock_h=4.6, dark=0.0, floor=[("whales", D.WHALE, WHALES.grow(0.6)), ("reef_hills", D.ROSE, REEF_HILLS.grow(0.6)), ("white_tops", D.FOAM, TOPS + WHIRL_TOPS)],
             ground=[("backs", D.SHALLOW, BACKS, 3.0, 3.4, False), ("faces", D.TROUGH, FACES, 3.4, 3.2, False), ("spray", D.FOAM, SPRAY, 3.8, 1.6, True), ("wreck", D.CHIPS, WRECKS, 3.0, 3.4, True), ("calm", D.TROUGH, CALM, 3.0, 2.6, True), ("calm_in", D.DEEP, CALM_IN, 6.0, 3.0, True), ("kelp", D.KELP, KELP, 3.0, 2.8, True), ("pod", D.CREST, POD, 3.0, 2.8, True),
                     ("rose", D.ROSE, ROSE, 4.0, 1.8, True), ("red", D.RED, RED, 5.0, 1.8, True), ("amber", D.AMBER, AMBER, 4.6, 1.8, True),
                     ("eye", D.SURF, EYE, 3.0, 2.4, True), ("eye_in", D.CREST, EYE_IN, 5.0, 2.0, True), ("eye_mid", D.TROUGH, EYE_MID, 7.0, 1.8, True), ("eye_core", D.DEEP, EYE_CORE, 9.0, 1.4, True), ("decks", D.DECK, DECKS, 4.0, 0.7, True)],
             glows=[(TOPS + WHIRL_TOPS, (225, 245, 255), 3.0, 0.10), (EYE_CORE, (80, 150, 255), 7.0, 0.22), (ROSE, (255, 150, 180), 3.0, 0.08), (RED, (255, 130, 80), 3.0, 0.08), (AMBER, (255, 205, 100), 3.0, 0.10), (DECKS, (255, 205, 140), 5.0, 0.14)])
K.install(globals(), SPEC, "You come up over the side, and it's the sea. There's a storm on it. The waves are as high as houses, and they're green, and they've got white tops, and not one of them's moving. You put your foot out, and it's stone. Then a fin goes by.", 17011, D.TREES, D.CLUTTER, spacing=8.5, grove_keep=0.6)
