"""
Hand-built The Undelivered (224x168), level 24-27, in the hills between Eastern Hillsbrad and Arathi (docs/undelivered_brief.md, 24 Dec 2026).

THE PLACE. It's a dry chalk dale with white cliffs all the way round, and four long spurs of chalk come down into it from the corners, with a way through each. In the middle
there's a hill of red clay with an old ring bank on it, and that's the town. Every letter that never got there blows in over the top and can't get out again.

    Postmark ................ the red hill (112,88): the town
    The Flap ................ the north (112,40): under the overhang, where the pines used to be, and the sap's still wet
    The Small Print ......... the west (44,84): little old terraces, one above another, far too narrow to plough
    The Birch Fold .......... the south (112,132): a wood of paper birches, and the way over the top to the Long Address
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
    lake_shallow=("aspen/materials/asp_pond_shallow.png", 1.15, 0.95, (0.92, 1.0, 1.1)), lake_deep=("cold_lands/ground/cl_mere_deep.png", 1.5, 0.9, (0.92, 1.0, 1.08)), stream_bed="aspen/materials/asp_creek_gravel.png",
    beach=(_F + "fe_river_mud.png", 0.86, 0.7, (0.86, 0.9, 1.08)), wet_sand=(_F + "fe_river_mud.png", 0.62, 0.7, (0.8, 0.88, 1.12)), rocky_ground=(_S + "sk_white_stone.png", 1.0, 0.5, (1.0, 0.99, 0.94)),
    cliff_a=(_S + "sk_white_stone.png", 1.3, 0.6, (1.0, 0.99, 0.95)), cliff_b=(_S + "sk_white_stone.png", 1.2, 0.6, (1.0, 0.99, 0.95)), satyr_earth=(_F + "fe_leaf_litter.png", 0.9, 0.5, (0.94, 1.0, 0.86)))
CX, CY = 112, 88
S = Shapes(W, H, 611)
DALE = S.poly([(22, 40), (40, 24), (70, 28), (92, 15), (124, 20), (150, 13), (178, 24), (202, 22), (210, 46), (203, 70), (212, 94), (204, 118), (210, 142), (188, 153), (160, 146), (138, 156), (108, 153), (84, 157), (58, 146), (34, 154), (16, 136), (24, 112), (13, 92), (20, 66)], 3.4, seed=1) \
    + S.rect(-8, 78, 26, 93, 0.3, 2) + S.ell(112, 147, 13, 10, 0, 1.2, 3)
#: the red hill, and the bank round it, which was somebody's fort once and has a gap for every road
HILL = S.many([S.ell(CX, CY, 25, 20, 0, 2.6, 4), S.ell(CX - 17, CY + 12, 9, 7, 0, 1.6, 5), S.ell(CX + 19, CY - 10, 8, 7, 0, 1.4, 6)])
BANK = S.ring(CX, CY, 29, 1.5, 0.9, 8, 0.80) - S.many([S.ell(CX - 29, CY, 6, 6), S.ell(CX + 29, CY + 2, 6, 6), S.ell(CX + 2, CY - 23, 7, 6), S.ell(CX, CY + 23, 7, 6), S.ell(CX + 21, CY + 16, 5, 5), S.ell(CX - 20, CY - 16, 5, 5)])
#: the spurs: none of them the same length, and a wide way through every one
SPURS = S.many([S.stroke([(26, 34), (44, 44), (58, 46), (72, 58)], [6, 5, 4, 1.5], 1.8, seed=10), S.stroke([(204, 34), (188, 38), (176, 50), (160, 54), (150, 64)], [8, 6, 5, 3.5, 1.5], 1.8, seed=11),
                S.stroke([(18, 132), (36, 128), (52, 116), (70, 112)], [6, 5, 4, 1.5], 1.8, seed=12), S.stroke([(206, 130), (190, 124), (178, 128), (164, 118), (152, 110)], [7, 5, 4.5, 3, 1.5], 1.8, seed=13)])
WAYS = S.many([S.ell(50, 45, 6, 8, 0, 0.8, 20), S.ell(180, 46, 7, 8, 0, 0.8, 21), S.ell(44, 122, 6, 8, 0, 0.8, 22), S.ell(184, 126, 6, 8, 0, 0.8, 23)])
#: the sap that comes down off the overhang and never sets
GUM = S.many([S.stroke([(78, 26), (84, 34), (80, 44), (86, 52)], [3, 5, 4, 2], 1.4, seed=41), S.stroke([(140, 20), (136, 32), (142, 42)], [3, 5.5, 3], 1.4, seed=42), S.ell(110, 28, 7, 4, 0, 1.4, 43), S.ell(62, 36, 5, 3.4, 0, 1.0, 44), S.ell(160, 34, 5, 3.6, 0, 1.0, 45)])


def _terrace(y, x0, x1, sag, seed):
    """One old terrace: it goes round the hill, and it's fallen in here and there."""
    pts = [(x0 + (x1 - x0) * k / 6, y + sag * (1 - ((k - 3) / 3) ** 2)) for k in range(7)]
    return S.stroke(pts, 0.75, 0.5, seed=seed)


PRINT = S.many([_terrace(y, a, b, 4.5, 50 + i) for i, (y, a, b) in enumerate(((62, 30, 60), (69, 27, 47), (69, 54, 66), (76, 25, 58), (91, 26, 50), (98, 30, 64), (105, 36, 56)))]) - S.stroke([(44, 58), (46, 80), (42, 110)], 2.4, 0.6, seed=58)


LINES = PRINT + BANK
#: heather on the high side, and flowers down in the wet
HEATH = S.many([S.ell(86, 126, 20, 9, 8, 3.0, 70), S.ell(34, 50, 14, 8, 0, 2.6, 71), S.ell(196, 104, 12, 9, 0, 2.6, 72), S.ell(178, 142, 16, 7, 0, 2.4, 73), S.ell(66, 122, 10, 6, 0, 2.0, 74), S.ell(128, 46, 10, 6, 0, 2.2, 75)])
FLOWERS = S.many([S.ell(176, 72, 16, 8, 12, 2.6, 76), S.ell(150, 136, 16, 8, 0, 2.6, 77), S.ell(148, 100, 9, 6, 0, 2.0, 78), S.ell(92, 58, 10, 5, 0, 2.0, 79)])
#: a chalk spring: it comes up blue under the cliff, runs off down the dale, goes into the ground, and comes up again in the south
BROOK = S.ell(190, 64, 12, 7, 12, 1.4, 60) + S.stroke([(184, 68), (174, 74), (164, 76), (156, 82)], [4, 3.2, 3, 2.4], 1.0, seed=61) + S.ell(155, 82, 4, 3, 0, 0.8, 62) + S.ell(146, 143, 11, 6, -8, 1.2, 63)
ROCK = (S.rect(-20, -20, 250, 190) - DALE) + (SPURS - WAYS)
ROADS = {"west": ([(-2, 85), (22, 86), (46, 83), (70, 90), (96, 88)], 2.6), "east": ([(128, 88), (146, 92), (164, 86), (184, 93), (196, 100)], 2.4), "north": ([(112, 76), (117, 60), (110, 48), (114, 34)], 2.2), "south": ([(112, 102), (106, 116), (114, 130), (112, 150)], 2.4)}
#: the Birch Fold's wood, and trees in the lee of every fold
WOODS = S.many([S.stroke([(66, 142), (82, 146), (98, 140)], 8, 3.0, seed=90), S.stroke([(126, 138), (146, 146), (168, 148)], 8, 3.0, seed=91), S.stroke([(24, 128), (34, 146), (52, 150)], 6, 2.5, seed=92), S.stroke([(20, 24), (30, 42), (24, 50)], 4, 2.0, seed=93),
                S.stroke([(200, 44), (206, 66), (202, 80)], 6, 2.5, seed=94), S.stroke([(66, 20), (92, 24), (102, 18)], 4.5, 2.0, seed=95), S.stroke([(128, 20), (156, 22), (180, 20)], 5, 2.0, seed=96), S.ell(168, 66, 8, 6, 0, 1.6, 97), S.ell(204, 136, 7, 9, 0, 1.6, 98), S.ell(72, 72, 6, 5, 0, 1.4, 99)])
KEEP_CLEAR = HILL.grow(4) + PRINT.grow(2) + GUM.grow(3)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2}, gaps=[("ell", 4, 84, 9, 9)], fords=[],
                thicket=None, rock=ROCK, water=BROOK, water_deep=2.2, wood=WOODS, clear=KEEP_CLEAR + BROOK.grow(3))
CLEARINGS = [(10, 85, 10, 8), (112, 88, 24, 18), (112, 148, 10, 7)]
TRODDEN = [(112, 88, 12, 9)]
LIFT, TINT = (1.06, 1.2), (1.0, 0.99, 0.96)
NPC_POSITIONS = {
    "un_innkeeper": (104, 82), "un_shop": (122, 81), "un_smith": (126, 94), "un_mistress": (112, 91), "un_chess": (98, 94), "un_reader": (118, 101), "un_waiting": (104, 104), "un_gate_w": (18, 82), "un_gate_e": (121, 148), "un_flap": (106, 44),
    "un_printer": (52, 80), "un_returns": (178, 98), "un_runner": (94, 84), "un_love": (130, 86), "un_oldman": (160, 104),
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
    # ---- Postmark, on the hill: the post house, and everybody's mailbox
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
             ground=[("heath", (_S + "sk_heather.png", 0.92, 0.7, (1.0, 1.0, 1.0)), HEATH, 3.0, 2.6), ("flowers", ("aspen/materials/asp_wildflower.png", 1.05, 0.8, (1.0, 1.0, 0.98)), FLOWERS, 3.0, 2.4),
                     ("wax", (_M + "mu_red_mud.png", 1.0, 0.6, (1.02, 0.86, 0.80)), HILL, 4.0, 2.0, True),
                     ("gum", (_S + "sk_gold_sap.png", 0.82, 0.55, (1.04, 1.0, 0.92)), GUM, 5.0, 1.4, True),
                     ("ink", (_S + "sk_white_stone.png", 1.3, 0.45, (1.02, 1.0, 0.96)), LINES, 6.0, 0.8, True)],
             glows=[(S.many([S.ell(102, 90, 1, 1), S.ell(122, 90, 1, 1), S.ell(44, 83, 1, 1), S.ell(107, 131, 1, 1)]), (255, 200, 120), 6.0, 0.3)])
K.install(globals(), SPEC, "It's green down here, and there's white cliff all the way round, and the wind only blows in. There's a letter by your foot, and there's another one, and there's a drift of them against the bank. None of them have been opened.", 6117, TREES, CLUTTER, spacing=8.5, grove_keep=0.45)
