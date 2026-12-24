"""
Hand-built The Undelivered (224x168), level 24-29, in the hills between Eastern Hillsbrad and Arathi (docs/undelivered_brief.md, 24 Dec 2026).

THE DRAWING. It's the back of an envelope. Four folds come in from the corners, and they meet at the wax seal in the middle, and that's the town. The folds are banks as high as
a house with a road through each. There's a stamp stuck on the top right-hand corner with a postmark over it, and somebody's knocked the ink over at the bottom left.

    Postmark ................ the wax seal (112,88): the town
    The Flap ................ the north (112,40): the gum along the edge is still wet
    The Small Print ......... the west (44,84)
    The Address ............. the south (112,132): four lines of handwriting, and you can walk along them
    Return to Sender ........ the east (180,92)
    The Stamp ............... the top right corner (190,34): the Dead Letter Office
    The Blot ................ the bottom left corner (36,134): the Inkwell

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 84) <-> Eastern Hillsbrad      (220, 92) <-> Arathi West      (190, 28) <-> The Dead Letter Office      (30, 128) <-> The Inkwell
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/undelivered/baked"
NAME = "The Undelivered"
REGION = "The Eastern Kingdoms - The Undelivered"
W, H = 224, 168
HILLS, ARATHI, OFFICE, INKWELL = "Eastern Hillsbrad", "Arathi West", "The Dead Letter Office", "The Inkwell"
DOORS = {(4, 84): (HILLS, (10, 85)), (220, 92): (ARATHI, (214, 93)), (190, 28): (OFFICE, (190, 35)), (30, 128): (INKWELL, (30, 135))}
CAVES = {(4, 84): ("ent_gate_tollgate", 8, 8), (220, 92): ("ent_gate_tollgate", 8, 8), (190, 28): ("caverns/props/cv_burn_toll_gate", 11, 10), (30, 128): ("ent_sinkhole_stairs", 8, 7)}
START = (10, 85)
_C, _D, _P, _S, _M = "caelora/ground/", "deadwind/ground/", "plaguelands/ground/", "sky/ground/", "mulgore/ground/"
CREAM = (1.06, 0.99, 0.84)
SHEET = K.sheet(
    forest_floor=(_C + "cs_travertine.png", 1.0, 0.45, CREAM), forest_grass=(_S + "sk_wind_grass.png", 1.16, 0.5, (1.06, 1.02, 0.86)), fern_floor=(_C + "cs_storm_grass.png", 1.08, 0.5, (1.06, 1.0, 0.86)),
    root_earth=(_C + "cs_loft_chalk.png", 1.0, 0.4, CREAM), needle_mulch=(_C + "cs_petal_earth.png", 1.02, 0.45, (1.04, 0.98, 0.88)), bluebell=(_C + "cs_petal_earth.png", 1.0, 0.7, CREAM),
    road_centre=(_C + "cs_camp_floor.png", 1.1, 0.7, (1.04, 0.98, 0.88)), road_edge=(_C + "cs_travertine.png", 0.86, 0.5, (1.06, 0.96, 0.78)),
    lake_shallow=(_D + "dw_black_pond.png", 1.3, 0.6, (0.7, 0.78, 1.3)), lake_deep=(_D + "dw_black_pond.png", 0.95, 0.6, (0.7, 0.76, 1.3)), stream_bed=_D + "dw_black_pond.png",
    beach=(_C + "cs_blue_slate.png", 0.9, 0.7, (0.9, 0.94, 1.12)), wet_sand=(_C + "cs_blue_slate.png", 0.72, 0.7, (0.86, 0.92, 1.16)), rocky_ground=(_C + "cs_travertine.png", 0.9, 0.5, CREAM),
    cliff_a=(_S + "sk_white_stone.png", 0.86, 0.6, (1.04, 0.97, 0.82)), cliff_b=(_S + "sk_white_stone.png", 0.80, 0.6, (1.04, 0.97, 0.80)), satyr_earth=(_C + "cs_travertine.png", 0.9, 0.5, CREAM))
CX, CY = 112, 88
L_, T_, R_, B_ = 12, 14, 212, 156
S = Shapes(W, H, 611)
SHEETP = S.rect(L_, T_, R_, B_, 0.5, 1) + S.rect(-8, 78, 20, 93, 0.3, 2) + S.rect(204, 86, 232, 101, 0.3, 3)
SEAL = S.many([S.ell(CX, CY, 25, 21, 0, 2.4, 4), S.ell(CX - 19, CY + 13, 8, 7, 0, 1.2, 5), S.ell(CX + 20, CY - 12, 7, 6, 0, 1.0, 6), S.ell(CX + 6, CY + 22, 6, 5, 0, 1.0, 7)])
RIM = S.ring(CX, CY, 21, 1.6, 0.4, 8, 0.84)


def _fold(x, y, end=0.80):
    return [(x + (CX - x) * f, y + (CY - y) * f) for f in (0.0, 0.25, 0.5, end)]


FOLDS = S.many([S.stroke(_fold(*c), 2.6, 0.25, seed=10 + i) for i, c in enumerate(((L_, T_), (R_, T_), (L_, B_), (R_, B_)))])
#: a road through each fold, and it's a wide one
GAPS_IN = S.many([S.ell(CX + (x - CX) * 0.62, CY + (y - CY) * 0.62, 8, 8, 0, 0.3, 20 + i) for i, (x, y) in enumerate(((L_, T_), (R_, T_), (L_, B_), (R_, B_)))])
STAMP = S.rect(168, 16, 212, 54, 0.05, 30)
#: the perforations: a bite out of the edge every four tiles, where it's stuck over the paper
BITES = S.many([S.ell(168, y, 1.4, 1.4) for y in range(18, 55, 4)] + [S.ell(x, 54, 1.4, 1.4) for x in range(170, 213, 4)])
STAMPRIM = STAMP - S.rect(171.5, 19.5, 208.5, 50.5)
FRANK = S.many([S.ring(166, 48, 13, 0.9, 0.1, 33), S.ring(166, 48, 9.5, 0.7, 0.1, 34)] + [S.stroke([(x, 44 + 4 * i + (1.6 if (x // 6) % 2 else -1.6)) for x in range(116, 153, 6)], 1.0, 0.05, seed=35 + i) for i in range(4)])
FLAPLINE = S.stroke([(26, 20), (112, 78 - 8), (198, 20)], 0.1, 0.0, smooth=False, seed=40)
GUM = S.many([S.stroke([(40, 25), (78, 50), (98, 63)], 3.0, 0.4, smooth=False, seed=41), S.stroke([(160, 38), (146, 50), (126, 63)], 3.0, 0.4, smooth=False, seed=42)])
#: the small print: eleven lines of it, too close together
PRINT = S.many([S.stroke([(x, y) for x in range(20, int(20 + ln), 8)], 0.8, 0.12, smooth=False, seed=50 + i) for i, (y, ln) in enumerate(zip(range(56, 118, 5), (22, 34, 42, 50, 44, 52, 40, 52, 46, 36, 30, 22, 14)))])


def _hand(x0, x1, y, amp, seed):
    """A line of somebody's handwriting."""
    import math
    import random
    r = random.Random(seed)
    pts, x, k = [], x0, 0
    while x < x1:
        pts.append((x, y + math.sin(k * 1.35) * amp * r.uniform(0.5, 1.15) + (r.uniform(-4, -2) if r.random() < .14 else 0)))
        x, k = x + 1.9, k + 1
    return S.stroke(pts, 1.0, 0.05, seed=seed)


ADDRESS = S.many([_hand(80, 104, 122, 2.2, 61), _hand(109, 142, 122, 2.2, 62), _hand(72, 98, 133, 2.2, 63), _hand(104, 126, 133, 2.2, 64), _hand(132, 154, 133, 2.2, 65), _hand(66, 106, 144, 2.2, 66), _hand(114, 150, 144, 2.2, 67)])
BLOT = S.many([S.ell(33, 143, 9, 6, 0, 1.0, 70), S.ell(47, 137, 4.6, 3.2, 20, 0.6, 71), S.ell(20, 146, 3.6, 3, 0, 0.6, 72), S.ell(54, 148, 3, 2.4, 0, 0.4, 73), S.ell(60, 142, 1.8, 1.5, 0, 0.3, 74), S.ell(25, 121, 2.6, 2.0, 0, 0.3, 75)])
STAIN = S.many([S.ell(36, 140, 22, 13, 0, 3.0, 76), S.ell(60, 146, 8, 5, 0, 1.6, 77)])
LINES = PRINT + ADDRESS + FRANK
ROCK = (S.rect(-20, -20, 250, 190) - SHEETP) + (FOLDS - GAPS_IN - SEAL.grow(3) - STAMP.grow(1) - S.ell(36, 140, 30, 20))
ROADS = {"west": ([(-2, 85), (24, 86), (54, 86), (84, 88), (96, 88)], 2.6), "east": ([(128, 88), (150, 91), (184, 93), (226, 93)], 2.6), "north": ([(112, 76), (112, 58), (112, 34)], 2.2), "south": ([(112, 102), (112, 116), (110, 127)], 2.2),
         "stamp": ([(174, 90), (182, 72), (188, 58), (190, 36)], 2.2), "blot": ([(54, 90), (50, 108), (40, 122), (32, 134)], 2.2)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2}, gaps=[("ell", 4, 84, 9, 9), ("ell", 220, 92, 9, 9), ("ell", 190, 29, 8, 7), ("ell", 30, 129, 7, 7)], fords=[],
                thicket=None, rock=ROCK, water=BLOT, water_deep=2.0)
CLEARINGS = [(10, 85, 10, 8), (214, 93, 10, 8), (112, 88, 24, 18), (190, 36, 12, 10)]
TRODDEN = [(112, 88, 12, 9)]
LIFT, TINT = (1.06, 1.2), (1.0, 0.99, 0.96)
NPC_POSITIONS = {
    "un_innkeeper": (104, 82), "un_shop": (122, 81), "un_smith": (126, 94), "un_mistress": (112, 91), "un_chess": (98, 94), "un_reader": (118, 101), "un_waiting": (104, 104), "un_gate_w": (18, 82), "un_gate_e": (206, 97), "un_flap": (106, 44),
    "un_printer": (52, 80), "un_hand": (100, 138), "un_blotter": (54, 128), "un_returns": (178, 98), "un_doorman": (182, 42), "un_runner": (94, 84), "un_love": (130, 86), "un_oldman": (155, 104),
}
SUBZONES = [
    ("Postmark", 86, 66, 54, 44, None), ("The Stamp", 164, 14, 50, 44, None), ("The Flap", 56, 14, 108, 54, None), ("The Blot", 12, 116, 52, 42, None), ("The Small Print", 0, 40, 72, 78, None), ("The Address", 66, 112, 94, 46, None), ("Return to Sender", 142, 58, 82, 60, None),
]
NO_TREES = [(10, 85, 12, 9), (214, 93, 12, 9), (112, 88, 28, 22), (190, 34, 16, 14)]
CHEST_SPOTS = [(20, 60), (60, 104), (90, 26), (138, 30), (206, 22), (200, 118), (176, 142), (76, 150), (18, 152)]
_MG, _AZ, _ASP = K.K.T + "moonglade/props/", K.K.T + "azshara/props/", K.K.T + "aspen/props/"
#: silver birches, because it's what paper would grow on, and dry grass
TREES = {"big": [(_MG + "mg_silver_birch.png", 10), (_AZ + "az_birch_trio.png", 9)], "mid": [(_MG + "mg_silver_birch.png", 8)], "small": [(_ASP + "asp_grass_tussock.png", 3)], "woods": [(_AZ + "az_birch_trio.png", 9)]}
CLUTTER = [(0.030, 13, "asp_grass_tussock", 3, _ASP), (0.012, 20, "asp_dead_scrub", 3, _ASP), (0.010, 22, "asp_boulder", 3, _ASP)]


def dress(L):
    # ---- the two gates, and a sack or two that didn't get any further
    K.put(L, [("mail_sacks", 16, 90, 3), ("parcel_cart", 26, 80, 4), ("mail_sacks", 208, 88, 3), ("parcel_cart", 198, 98, 4), ("ek_signpost", 24, 91, 4), ("ek_signpost", 200, 88, 4)], nudge=4)
    # ---- Postmark, on the seal: the post house, and everybody's mailbox
    K.put(L, [("ek_village_inn", 104, 79, 11), ("wm_gazziks_desk", 122, 78, 4)], road_ok=True, nudge=4)
    K.put(L, [("mailbox_orc_b", 108, 95, 4), ("mailbox_goblin", 116, 95, 4), ("mailbox_forsaken", 95, 90, 4), ("mailbox_tauren", 129, 90, 4), ("mailbox_troll", 101, 100, 4), ("dh_mailbox", 123, 101, 4), ("ip_mail_wall", 112, 78, 5), ("mail_sacks", 90, 88, 3), ("mail_sacks", 132, 80, 3),
              ("parcel_cart", 128, 99, 4), ("ip_table_round", 97, 97, 3), ("gs_lantern_post", 102, 89, 5), ("gs_lantern_post", 122, 89, 5), ("ip_bench", 107, 106, 3)], nudge=4)
    # ---- the Flap: things that have got stuck in the gum
    K.put(L, [("mail_sacks", 74, 46, 3), ("nb_cart", 146, 48, 4), ("ip_crates", 88, 34, 3), ("ip_trunk", 134, 34, 3), ("mailbox_tauren", 112, 26, 4), ("dw_wagon_wreck", 60, 30, 4), ("cs_scroll_crate", 122, 46, 3), ("cs_scroll_crate", 96, 22, 3), ("mail_sacks", 84, 24, 3), ("mail_sacks", 152, 22, 3), ("mail_sacks", 102, 56, 3), ("ip_mail_wall", 126, 24, 5), ("mail_sacks", 40, 34, 3)], nudge=5)
    # ---- the Small Print: desks, and nobody at them
    K.put(L, [("ip_desk", 34, 66, 4), ("dm_reading_desk", 48, 96, 4), ("ip_ledger", 26, 98, 3), ("ip_bookcase", 60, 70, 4), ("cs_scholar_desk", 40, 106, 4), ("ip_bookcase", 22, 72, 4), ("na_drafting_table", 64, 96, 4), ("gs_lantern_post", 44, 82, 5), ("mail_sacks", 70, 78, 3), ("ip_bookcase", 32, 110, 4), ("mail_sacks", 18, 108, 3)], nudge=5)
    # ---- the Address: a pen that somebody put down
    K.put(L, [("cv_court_desk", 84, 150, 4), ("cs_scroll_crate", 146, 126, 3), ("mail_sacks", 128, 150, 3), ("ip_inn_desk", 146, 151, 4), ("gs_lantern_post", 106, 126, 5), ("ip_school_desk", 76, 126, 3)], nudge=5)
    # ---- the Blot
    K.put(L, [("na_candle_ring", 50, 122, 3), ("uc_lectern", 18, 134, 3), ("dw_bone_heap", 58, 152, 3), ("ip_chair", 44, 126, 3)], nudge=5)
    # ---- Return to Sender: everything that was sent back
    K.put(L, [("ip_crates", 172, 104, 4), ("stv_crate_stack", 186, 108, 4), ("ip_trunk", 164, 82, 3), ("cs_trunk_stack", 196, 80, 4), ("parcel_cart", 176, 122, 4), ("ip_crates_sacks", 190, 128, 4), ("mailbox_forsaken_b", 168, 96, 4), ("ip_rocking_chair", 158, 100, 3), ("ip_music_box", 200, 108, 2),
              ("cs_supply_cart", 180, 76, 5), ("mail_sacks", 200, 134, 3), ("ip_trunk", 152, 116, 3), ("cs_tarp_crates", 166, 136, 4), ("mail_sacks", 150, 78, 3), ("stv_crate_stack", 204, 146, 4), ("ip_crates", 160, 110, 4), ("mail_sacks", 186, 146, 3)], nudge=5)
    # ---- the Stamp: a border of lamps, and a queue rope to the door
    K.put(L, [("wt_rope_post", 184, 38, 2), ("wt_rope_post", 196, 38, 2), ("wt_rope_post", 184, 44, 2), ("wt_rope_post", 196, 44, 2), ("uf_warden_statue", 178, 28, 5), ("uf_warden_statue", 202, 28, 5), ("spirit_brazier", 174, 48, 3), ("spirit_brazier", 206, 48, 3), ("mail_sacks", 200, 40, 3)], solid=False, nudge=4)


dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("wax", (_M + "mu_red_mud.png", 0.92, 0.72, (1.06, 0.80, 0.78)), SEAL, 9.0, 0.9, True), ("waxrim", (_M + "mu_red_mud.png", 0.70, 0.7, (1.06, 0.78, 0.76)), RIM, 11.0, 0.5, True),
                     ("stamp", (_C + "cs_blue_flagstones.png", 1.06, 0.6, (0.98, 1.0, 1.04)), STAMP - BITES, 9.0, 0.3, True), ("stamprim", (_C + "cs_loft_chalk.png", 1.14, 0.3, (1.02, 1.0, 0.96)), STAMPRIM - BITES, 11.0, 0.3, True), ("gum", (_S + "sk_gold_sap.png", 0.82, 0.55, (1.04, 1.0, 0.92)), GUM, 8.0, 0.8, True),
                     ("stain", (_C + "cs_blue_slate.png", 0.92, 0.7, (0.92, 0.95, 1.12)), STAIN, 5.0, 2.4, True), ("ink", (_C + "cs_blue_slate.png", 0.86, 0.45, (0.94, 0.96, 1.06)), LINES, 10.0, 0.5, True)],
             glows=[(S.many([S.ell(102, 90, 1, 1), S.ell(122, 90, 1, 1), S.ell(44, 83, 1, 1), S.ell(106, 127, 1, 1)]), (255, 200, 120), 6.0, 0.3), (S.many([S.ell(174, 49, 1, 1), S.ell(206, 49, 1, 1)]), (150, 200, 255), 5.0, 0.3)])
K.install(globals(), SPEC, "The ground's gone pale, and it crackles a bit when you walk on it. There's a letter by your foot, and there's another one, and there's a drift of them against the bank. None of them have been opened.", 6117, TREES, CLUTTER, spacing=8.5, grove_keep=0.45)
