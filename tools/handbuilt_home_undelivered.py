"""
Hand-built The Undelivered (224x168), level 24-27, in the hills between Eastern Hillsbrad and Arathi (docs/undelivered_brief.md, 24 Dec 2026).

THE DRAWING. It's the back of an envelope. Four folds come in from the corners, and they meet at the wax seal in the middle, and that's the town. The folds are banks as high as
a house with a road through each. The other side of it's a map of its own (tools/handbuilt_home_long_address.py).

    Postmark ................ the wax seal (112,88): the town
    The Flap ................ the north (112,40): the gum along the edge is still wet
    The Small Print ......... the west (44,84)
    The Birch Fold .......... the south (112,132): a wood of paper birches, and the way over the edge to the front
    Return to Sender ........ the east (180,92)

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 84) <-> Eastern Hillsbrad      (112, 144) <-> The Long Address, cut in by install_doors
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/undelivered/baked"
NAME = "The Undelivered"
REGION = "The Eastern Kingdoms - The Undelivered"
W, H = 224, 168
HILLS = "Eastern Hillsbrad"
DOORS = {(4, 84): (HILLS, (10, 85))}
CAVES = {(4, 84): ("ent_gate_tollgate", 8, 8)}
START = (10, 85)
_C, _D, _P, _S, _M = "caelora/ground/", "deadwind/ground/", "plaguelands/ground/", "sky/ground/", "mulgore/ground/"
_F, _MGG = "feralas/ground/", "moonglade/ground/"
CREAM = (1.06, 0.99, 0.84)
SHEET = K.sheet(
    forest_floor=(_F + "fe_highland_meadow.png", 1.36, 0.55, (0.98, 1.02, 0.94)), forest_grass=(_F + "fe_lush_grass.png", 1.7, 0.5, (1.0, 1.02, 0.9)), fern_floor=(_F + "fe_marsh_grass.png", 1.4, 0.5, (1.02, 1.0, 0.92)),
    root_earth=(_MGG + "mg_clover.png", 1.3, 0.35, (1.12, 1.0, 0.8)), needle_mulch=(_F + "fe_leaf_litter.png", 0.96, 0.5, (0.94, 1.0, 0.86)), bluebell=(_F + "fe_highland_meadow.png", 1.0, 0.7, (0.9, 0.94, 1.12)),
    road_centre=(_P + "pl_dirt_road.png", 1.2, 0.7, (1.1, 1.0, 0.86)), road_edge=(_P + "pl_dirt_road.png", 1.0, 0.5, (1.0, 1.0, 0.82)),
    lake_shallow=(_D + "dw_black_pond.png", 1.3, 0.6, (0.7, 0.78, 1.2)), lake_deep=(_D + "dw_black_pond.png", 0.95, 0.6, (0.7, 0.76, 1.2)), stream_bed=_D + "dw_black_pond.png",
    beach=(_F + "fe_river_mud.png", 0.86, 0.7, (0.86, 0.9, 1.08)), wet_sand=(_F + "fe_river_mud.png", 0.62, 0.7, (0.8, 0.88, 1.12)), rocky_ground=(_S + "sk_white_stone.png", 1.0, 0.5, (1.0, 0.99, 0.94)),
    cliff_a=(_S + "sk_white_stone.png", 1.3, 0.6, (1.0, 0.99, 0.95)), cliff_b=(_S + "sk_white_stone.png", 1.2, 0.6, (1.0, 0.99, 0.95)), satyr_earth=(_F + "fe_leaf_litter.png", 0.9, 0.5, (0.94, 1.0, 0.86)))
CX, CY = 112, 88
L_, T_, R_, B_ = 12, 14, 212, 156
S = Shapes(W, H, 611)
SHEETP = S.rect(L_, T_, R_, B_, 4.0, 1) + S.rect(-8, 78, 20, 93, 0.3, 2)
SEAL = S.many([S.ell(CX, CY, 25, 21, 0, 2.4, 4), S.ell(CX - 19, CY + 13, 8, 7, 0, 1.2, 5), S.ell(CX + 20, CY - 12, 7, 6, 0, 1.0, 6), S.ell(CX + 6, CY + 22, 6, 5, 0, 1.0, 7)])
RIM = S.ring(CX, CY, 21, 1.6, 0.4, 8, 0.84)


def _fold(x, y, end=0.80):
    return [(x + (CX - x) * f, y + (CY - y) * f) for f in (0.0, 0.25, 0.5, end)]


FOLDS = S.many([S.stroke(_fold(*c), 2.6, 0.25, seed=10 + i) for i, c in enumerate(((L_, T_), (R_, T_), (L_, B_), (R_, B_)))])
#: a road through each fold, and it's a wide one
GAPS_IN = S.many([S.ell(CX + (x - CX) * 0.62, CY + (y - CY) * 0.62, 8, 8, 0, 0.3, 20 + i) for i, (x, y) in enumerate(((L_, T_), (R_, T_), (L_, B_), (R_, B_)))])
FLAPLINE = S.stroke([(26, 20), (112, 78 - 8), (198, 20)], 0.1, 0.0, smooth=False, seed=40)
GUM = S.many([S.stroke([(40, 25), (78, 50), (98, 63)], 3.0, 0.4, smooth=False, seed=41), S.stroke([(160, 38), (146, 50), (126, 63)], 3.0, 0.4, smooth=False, seed=42)])
#: the small print: eleven lines of it, too close together
PRINT = S.many([S.stroke([(x, y) for x in range(20, int(20 + ln), 8)], 0.8, 0.12, smooth=False, seed=50 + i) for i, (y, ln) in enumerate(zip(range(56, 118, 5), (22, 34, 42, 50, 44, 52, 40, 52, 46, 36, 30, 22, 14)))])


LINES = PRINT
ROCK = (S.rect(-20, -20, 250, 190) - SHEETP) + (FOLDS - GAPS_IN - SEAL.grow(3) - S.ell(112, 147, 12, 9))
ROADS = {"west": ([(-2, 85), (24, 86), (54, 86), (84, 88), (96, 88)], 2.6), "east": ([(128, 88), (150, 91), (184, 93), (196, 96)], 2.4), "north": ([(112, 76), (112, 58), (112, 34)], 2.2), "south": ([(112, 102), (112, 120), (112, 150)], 2.4)}
#: the Birch Fold's wood, and trees in the lee of every fold
WOODS = S.many([S.stroke([(66, 142), (82, 146), (98, 140)], 8, 3.0, seed=90), S.stroke([(126, 138), (146, 146), (168, 148)], 8, 3.0, seed=91), S.stroke([(24, 128), (34, 146), (52, 150)], 6, 2.5, seed=92), S.stroke([(20, 24), (30, 42), (24, 50)], 4, 2.0, seed=93),
                S.stroke([(200, 44), (206, 66), (202, 80)], 6, 2.5, seed=94), S.stroke([(66, 20), (92, 24), (102, 18)], 4.5, 2.0, seed=95), S.stroke([(128, 20), (156, 22), (180, 20)], 5, 2.0, seed=96), S.ell(168, 66, 8, 6, 0, 1.6, 97), S.ell(204, 136, 7, 9, 0, 1.6, 98), S.ell(72, 72, 6, 5, 0, 1.4, 99)])
KEEP_CLEAR = SEAL.grow(4) + PRINT.grow(2) + GUM.grow(3)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2}, gaps=[("ell", 4, 84, 9, 9)], fords=[],
                thicket=None, rock=ROCK, wood=WOODS, clear=KEEP_CLEAR)
CLEARINGS = [(10, 85, 10, 8), (112, 88, 24, 18), (112, 148, 10, 7)]
TRODDEN = [(112, 88, 12, 9)]
LIFT, TINT = (1.06, 1.2), (1.0, 0.99, 0.96)
NPC_POSITIONS = {
    "un_innkeeper": (104, 82), "un_shop": (122, 81), "un_smith": (126, 94), "un_mistress": (112, 91), "un_chess": (98, 94), "un_reader": (118, 101), "un_waiting": (104, 104), "un_gate_w": (18, 82), "un_gate_e": (121, 148), "un_flap": (106, 44),
    "un_printer": (52, 80), "un_returns": (178, 98), "un_runner": (94, 84), "un_love": (130, 86), "un_oldman": (155, 104),
}
SUBZONES = [
    ("Postmark", 86, 66, 54, 44, None), ("The Flap", 40, 14, 144, 52, None), ("The Small Print", 0, 40, 72, 80, None), ("The Birch Fold", 40, 112, 144, 46, None), ("Return to Sender", 142, 48, 72, 80, None),
]
NO_TREES = [(44, 84, 28, 33), (10, 85, 12, 9), (112, 88, 28, 22), (112, 146, 14, 12)]
CHEST_SPOTS = [(20, 60), (60, 104), (90, 26), (138, 30), (206, 22), (200, 118), (176, 142), (76, 150), (18, 152)]
_MG, _AZ, _ASP = K.K.T + "moonglade/props/", K.K.T + "azshara/props/", K.K.T + "aspen/props/"
_SK = K.K.T + "sky/props/"
#: oak, crab-apple and hawthorn, with a few birches, and heather under them
TREES = {"big": [(_SK + "sk_fruit_tree.png", 11), (_MG + "mg_ancient_oak.png", 12)], "mid": [(_MG + "mg_blossom_tree.png", 8), (_SK + "sk_fruit_tree.png", 9), (_MG + "mg_silver_birch.png", 9)], "small": [(_ASP + "asp_wildflowers.png", 3), (_MG + "mg_berry_bush.png", 3)],
         "woods": [(_SK + "sk_fruit_tree.png", 10), (_MG + "mg_ancient_oak.png", 11), (_MG + "mg_blossom_tree.png", 8)]}
CLUTTER = [(0.020, 14, "asp_wildflowers", 3, _ASP), (0.016, 17, "asp_grass_tussock", 3, _ASP), (0.007, 24, "asp_boulder", 3, _ASP), (0.012, 19, "sk_heather_clump", 3, K.K.T + "sky/props/")]


def dress(L):
    # ---- Postmark's houses
    K.put(L, [("ek_trading_post", 124, 78, 8), ("ek_smithy_forge", 131, 99, 8), ("ek_cottage_medium", 92, 100, 8), ("ek_cottage_small", 90, 82, 7)], road_ok=True, nudge=5)
    # ---- the two gates, and a sack or two that didn't get any further
    K.put(L, [("mail_sacks", 16, 90, 3), ("parcel_cart", 26, 80, 4), ("ek_signpost", 24, 91, 4), ("ek_signpost", 104, 146, 4), ("mail_sacks", 122, 143, 3)], nudge=4)
    # ---- Postmark, on the seal: the post house, and everybody's mailbox
    K.put(L, [("ek_village_inn", 104, 79, 11), ("wm_gazziks_desk", 122, 78, 4)], road_ok=True, nudge=4)
    K.put(L, [("mailbox_orc_b", 108, 95, 4), ("mailbox_goblin", 116, 95, 4), ("mailbox_forsaken", 95, 90, 4), ("mailbox_tauren", 129, 90, 4), ("mailbox_troll", 101, 100, 4), ("dh_mailbox", 123, 101, 4), ("ip_mail_wall", 112, 78, 5), ("mail_sacks", 90, 88, 3), ("mail_sacks", 132, 80, 3),
              ("parcel_cart", 128, 99, 4), ("ip_table_round", 97, 97, 3), ("gs_lantern_post", 102, 89, 5), ("gs_lantern_post", 122, 89, 5), ("ip_bench", 107, 106, 3)], nudge=4)
    # ---- the Flap: things that have got stuck in the gum
    K.put(L, [("mail_sacks", 74, 46, 3), ("nb_cart", 146, 48, 4), ("ip_crates", 88, 34, 3), ("ip_trunk", 134, 34, 3), ("mailbox_tauren", 112, 26, 4), ("dw_wagon_wreck", 60, 30, 4), ("cs_scroll_crate", 122, 46, 3), ("cs_scroll_crate", 96, 22, 3), ("mail_sacks", 84, 24, 3), ("mail_sacks", 152, 22, 3), ("mail_sacks", 102, 56, 3), ("ip_mail_wall", 126, 24, 5), ("mail_sacks", 40, 34, 3)], nudge=5)
    # ---- the Small Print: desks, and nobody at them
    K.put(L, [("ip_desk", 34, 66, 4), ("dm_reading_desk", 48, 96, 4), ("ip_ledger", 26, 98, 3), ("ip_bookcase", 60, 70, 4), ("cs_scholar_desk", 40, 106, 4), ("ip_bookcase", 22, 72, 4), ("na_drafting_table", 64, 96, 4), ("gs_lantern_post", 44, 82, 5), ("mail_sacks", 70, 78, 3), ("ip_bookcase", 32, 110, 4), ("mail_sacks", 18, 108, 3)], nudge=5)
    # ---- the Birch Fold: somebody's camp, and a good place to read
    K.put(L, [("ip_bench", 92, 132, 3), ("mail_sacks", 134, 134, 3), ("cs_scroll_crate", 86, 144, 3), ("ip_rocking_chair", 138, 140, 3), ("gs_lantern_post", 107, 130, 5)], nudge=5)
    # ---- Return to Sender: everything that was sent back
    K.put(L, [("ip_crates", 172, 104, 4), ("stv_crate_stack", 186, 108, 4), ("ip_trunk", 164, 82, 3), ("cs_trunk_stack", 196, 80, 4), ("parcel_cart", 176, 122, 4), ("ip_crates_sacks", 190, 128, 4), ("mailbox_forsaken_b", 168, 96, 4), ("ip_rocking_chair", 158, 100, 3), ("ip_music_box", 200, 108, 2),
              ("cs_supply_cart", 180, 76, 5), ("mail_sacks", 200, 134, 3), ("ip_trunk", 152, 116, 3), ("cs_tarp_crates", 166, 136, 4), ("mail_sacks", 150, 78, 3), ("stv_crate_stack", 204, 146, 4), ("ip_crates", 160, 110, 4), ("mail_sacks", 186, 146, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("wax", (_M + "mu_red_mud.png", 0.92, 0.72, (1.06, 0.80, 0.78)), SEAL, 9.0, 0.9, True), ("waxrim", (_M + "mu_red_mud.png", 0.70, 0.7, (1.06, 0.78, 0.76)), RIM, 11.0, 0.5, True),
                     ("gum", (_S + "sk_gold_sap.png", 0.82, 0.55, (1.04, 1.0, 0.92)), GUM, 8.0, 0.8, True),
                     ("ink", (_S + "sk_white_stone.png", 1.3, 0.45, (1.02, 1.0, 0.96)), LINES, 10.0, 0.5, True)],
             glows=[(S.many([S.ell(102, 90, 1, 1), S.ell(122, 90, 1, 1), S.ell(44, 83, 1, 1), S.ell(107, 131, 1, 1)]), (255, 200, 120), 6.0, 0.3)])
K.install(globals(), SPEC, "The ground's gone pale, and it crackles a bit when you walk on it. There's a letter by your foot, and there's another one, and there's a drift of them against the bank. None of them have been opened.", 6117, TREES, CLUTTER, spacing=8.5, grove_keep=0.45)
