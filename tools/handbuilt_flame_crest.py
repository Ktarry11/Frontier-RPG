"""
Hand-built Flame Crest (140x110): the Burning Steppes' one town, a Horde fortress strung along the ridge between the
East Steppes and the West Steppes (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Burning Steppes are 51-60, built zone by zone from the art the game already has, towns as their
own maps. Flame Crest is Horde and pays Orgrimmar. Thrall's people held the ridge against the Blackrock orcs before the
Integration; now the grass below them burns every summer, and the Nine Banners' riders bring news and horses up the
ridge road. The two need each other, and neither will say it first.

ORIENTATION FOLLOWS THE OVERWORLD. Flame Crest sits at the East Steppes' south edge: the north gate (70,2) opens onto the
Ridge Road (110,168), and the south gate (70,108) goes down to the West Steppes.

    The North Gate ........ north (70,10): the gate and the road down to the east half
    The War Hall .......... north-west (36,28): the commander's hall, the barracks, a watch tower
    The Ridge Market ...... the middle (70,52): the inn, the bank, the shops and the trainer
    The Wyvern Ledge ...... north-east (106,28): the roost (the flight path)
    The Herders' Yard ..... south-west (40,82): the Nine Banners' corral and their envoy's tent
    The Lookout ........... south-east (106,84): the tower that watches the mountain
    The South Gate ........ south (70,100): the road down to the west half

THE ART is what the game already has: the Orgrimmar building set (orc_*), the Needles' camp kit (sn_*), Mulgore's felt
tent, the Aspen tauren camp kit, and the Steppes' own ground (tools/bake_ashenvale.py STEPPES_SHEET). The town falls
away to rock on every side (EDGE = "rock"): it's a ridge, not a clearing.

HARD CONTRACTS (world/portal_manager.py)
  portal   (70,2)    <-> The East Steppes (110,168): arrive (70,5) coming in, (110,165) going out
  portal   (70,108)  <-> The West Steppes, when that map goes in
  NPC ids  fc_*, ct_flame_crest, pt_fc_*, written by tools/build_flame_crest.py from NPC_POSITIONS

THE FLAME (redrawn 23 Dec 2026). What you'd tell a friend: it's the bit the fire didn't take. It came over this ridge from both sides at once and went
round, and what it left is the shape of a flame, tongues and all, green in the middle and black to the edge. The edge is still warm. The blood elves
think it's a sign. The orcs think it's a good place for a fort.
"""
import math
import sys

from tools import ashenvale_town_kit as AK
from tools.zone_shapes import Shapes

KEY = "flame_crest"
NAME = "Flame Crest"
DESC = ("A Horde fortress strung along a ridge over the burning grass: spiked walls, red roofs, wyverns on the ledge, "
        "and the Nine Banners' horses in a corral below the wall.")
REGION = "Eastern Kingdoms - The Burning Steppes"
W, H = 140, 110
BAKED_DIR = "assets/tiles/burning_steppes/baked_flame_crest"
SHEET = "flame_crest"
EDGE = "rock"
PORTALS = {(70, 2): "The East Steppes", (70, 108): "The West Steppes"}
ARRIVALS = [(70, 5), (70, 105)]
START = (70, 8)
DECK_MAT = "pl_horde"

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The North Gate", 56, 0, 30, 18),
    ("The War Hall", 14, 14, 44, 30),
    ("The Ridge Market", 48, 36, 46, 34),
    ("The Wyvern Ledge", 88, 14, 38, 30),
    ("The Herders' Yard", 16, 66, 44, 36),
    ("The Lookout", 90, 70, 40, 30),
    ("The South Gate", 56, 88, 30, 22),
]

ROADS = {
    # the main street along the ridge, north gate down through the market to the south gate
    "main":     ([(70, 1), (70, 18), (70, 36), (72, 52), (70, 70), (70, 90), (70, 109)], 3.6),
    # up to the war hall
    "hall":     ([(70, 30), (56, 28), (42, 28)], 3.0),
    # up to the wyverns
    "roost":    ([(70, 30), (88, 28), (104, 28)], 2.8),
    # down to the herders' yard
    "yard":     ([(70, 64), (56, 74), (44, 82)], 2.6),
    # out to the lookout
    "lookout":  ([(72, 64), (88, 74), (104, 82)], 2.6),
}
STREAMS = {}
#: the cistern under the market and the horses' trough in the yard
POOLS = [(26, 92, 5, 3, 9.0)]
DECKS = []
PLAZA = (72, 52, 12, 8)
PAVED_PATCHES = [(72, 52, 13, 8), (40, 26, 12, 7), (104, 28, 8, 5)]
#: the ridge top (everything outside is rock)
CLEARINGS = [(70, 12, 12, 14), (72, 52, 28, 20), (38, 28, 22, 14), (104, 28, 18, 13), (40, 84, 24, 18),
             (106, 84, 20, 14), (70, 96, 12, 14)]
GAPS = [(70, 4, 5, 5), (70, 104, 5, 5)]
ROCKS = []
CLEARING_GRASS = True
EXTRA_PATCHES = {"satyr": [(40, 84, 14, 9, 1.2)], "burned": [(72, 52, 6, 4, 0.6), (110, 90, 8, 5, 0.8)],
                 "bell": [(30, 70, 8, 5, 0.6)]}

# ---- what the fire left
S = Shapes(W, H, 406)
LAND = S.poly([(58, 114), (54, 106), (34, 103), (17, 97), (8, 84), (12, 70), (24, 60), (36, 52), (28, 44), (13, 36), (8, 24), (12, 12), (22, 3), (28, 9), (40, 9), (52, 12), (57, 6), (64, -6), (76, -6), (82, 5),
               (87, 15), (98, 14), (108, 8), (120, 1), (127, 14), (127, 28), (118, 40), (104, 47), (108, 57), (122, 64), (132, 78), (128, 93), (112, 102), (90, 104), (84, 114)], 0.9, smooth=True, seed=1)
BURNED = LAND.grow(3) - LAND.grow(-5.5)
EMBER = LAND.grow(0.8) - LAND.grow(-1.6)

NPC_POSITIONS = {
    # ---- the War Hall
    "fc_commander":     (38, 32),     # Commander Gorrash Bloodfang, who holds Flame Crest
    "fc_quartermaster": (48, 24),     # the garrison's stores (supplies)
    "fc_scout_master":  (30, 26),     # the ridge's scout master
    # ---- the Ridge Market
    "fc_innkeeper":     (60, 58),     # the Ember Hearth inn
    "fc_banker":        (84, 46),     # MerchantTusk
    "ct_flame_crest":   (78, 58),     # the class trainer
    "fc_general":       (62, 44),     # the general store
    "fc_smith":         (86, 56),     # the smithy
    "fc_crier":         (72, 46),     # the town crier
    # ---- the Wyvern Ledge
    "fc_flightmaster":  (110, 24),    # the roost: the flight path
    "fc_wind_rider":    (98, 32),     # a wind rider who flies the burn line
    # ---- the Herders' Yard: the Nine Banners' envoy and their horses
    "fc_envoy":         (36, 78),     # Baatar, the Nine Banners' envoy to the Horde
    "fc_horse_trader":  (48, 88),     # the herders' horse trader
    "fc_herd_master":   (54, 94),     # Ganbold, who keeps the Banners' remounts in the corral (9 Dec 2026)
    "pt_fc_hide":       (28, 86),     # skinning and leatherworking
    "pt_fc_fish":       (22, 94),     # cooking and fishing
    # ---- the Lookout
    "fc_lookout":       (104, 80),    # the watch on Blackrock Mountain
    "fc_shaman":        (112, 90),    # a shaman reading the fire
    # ---- trainers by trade, round the market
    "pt_fc_works":      (92, 60),     # mining and blacksmithing
    "pt_fc_herbs":      (56, 66),     # herbalism and alchemy
    "pt_fc_cloth":      (56, 48),     # tailoring and enchanting
    "pt_fc_wood":       (84, 68),     # woodcutting and woodworking
    # ---- the gates
    "fc_north_guard":   (64, 10),     # a gate guard
    "fc_south_guard":   (64, 100),    # a gate guard
}
CHESTS = []


def dress(L):
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the gates: the orc town gate north, a tusk-and-banner gate south
    A("orc_town_gate", 70, 13, 11, solid=False, road_ok=True)
    A("ent_gate_tusk_banners", 70, 104, 8, solid=False, road_ok=True)
    B("orc_wall_tower", 60, 15, 10)
    B("orc_wall_tower", 80, 15, 10)
    # ---- the War Hall: the commander's hall, the barracks, a watch tower
    B("orc_war_hall", 38, 22, 13)
    B("orc_barracks_longhouse", 24, 34, 10)
    B("orc_quartermaster_post", 52, 20, 8)
    B("orc_stone_watch_tower", 18, 30, 11)
    A("war_banner", 32, 34, 5)
    A("war_banner", 46, 34, 5)
    # ---- the Ridge Market: the inn, the bank, the store, the smithy, the stalls
    B("orc_inn", 48, 58, 11)
    B("orc_bank", 86, 42, 10)
    B("orc_general_store", 60, 40, 9)
    B("orc_war_forge", 90, 58, 9)
    B("orc_market_stalls", 74, 42, 7)
    B("orc_town_well", 72, 54, 4)
    A("mailbox_orc", 66, 60, 3)
    A("sn_cook_fire", 78, 50, 3)
    # ---- the Wyvern Ledge: the roost and a signal beacon
    B("orc_wyvern_roost", 108, 20, 11)
    B("orc_signal_beacon", 118, 30, 8)
    # ---- the Herders' Yard: the envoy's felt tent, the corral, the herders' kit
    A("nb_ger_large", 28, 72, 7)
    A("nb_ger_small", 46, 74, 5)
    A("nb_corral", 44, 96, 5)
    A("sn_water_trough", 24, 96, 3)
    A("nb_felt_rack", 34, 90, 4)
    # ---- the Lookout: the tower that watches the mountain, a shaman's fire
    B("orc_stone_watch_tower", 112, 76, 11)
    A("sn_cook_fire", 106, 90, 3)
    A("war_banner", 98, 84, 5)
    # ---- the town filling out along the ridge
    B("orc_house_medium", 97, 59, 8)
    B("orc_house_small", 50, 100, 7)
    B("orc_storehouse", 95, 93, 8)
    A("sn_spear_bundle", 80, 94, 3)
    # ---- the ridge's edge: rock along the rim
    L.edge_canopy(8801, names=(("sn_rock_spire", 9), ("sn_layered_stack", 7), ("sn_boulder_red", 4)),
                  spacing=5.0, prob=0.3)


AK.install(sys.modules[__name__])
AK.dress(sys.modules[__name__], sunk=[], rock_h=2.8,
         ground=[("burned", ("ashenvale/materials/av_ember_ash.png", 0.85), BURNED, 2.2, 2.6), ("ember", ("searing_gorge/materials/sg_molten.png", 1.5, 1.1, (1.1, 0.85, 0.7)), EMBER, 2.0, 2.4)],
         glows=[(EMBER, (255, 110, 40), 5.0, 0.30)])
