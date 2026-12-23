"""
Hand-built Kargath (140x110): the Badlands' one town, a Horde outpost wedged into a canyon mouth between Badlands North
and Badlands South (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Badlands are 35-47, built zone by zone from the art the game already has. Kargath is Horde and
pays Orgrimmar. The orcs held it before the Integration, against the Dark Irons and the ogres; now it's also the last
stop for the Earthborn who came through with the Southwest's desert - a geologist, a river guide, a family that ran a
trading post - and the first stop for anyone heading down into the doubled land.

ORIENTATION FOLLOWS THE OVERWORLD. Kargath sits at Badlands North's south edge: the north gate (70,2) opens onto the
Kargath Road (46,168), and the east gate (138,72) onto Badlands South.

    The North Gate ........ north (70,10): the gate and the road up to the north half
    The Warlord's Ledge ... north-west (36,28): the war hall cut into the canyon wall, the barracks
    The Canyon Market ..... the middle (70,52): the inn, the bank, the shops and the trainer
    The Wyvern Ledge ...... north-east (106,28): the roost (the flight path)
    The Wash Camp ......... south-west (40,82): the Earthborn's camp under the overhang
    The Pens .............. south (80,90): the kodo pens, the kennels and the tannery
    The East Gate ......... east (126,72): the road down to the south half

THE ART is what the game already has: the Orgrimmar building set (orc_*), the Needles' camp kit (sn_*), the Barrens'
props, and the Badlands' own ground (tools/bake_ashenvale.py BADLANDS_SHEET). The town falls away to rock on every side
(EDGE = "rock", the Sun Rock Retreat pattern): it's a canyon, not a clearing in a wood.

HARD CONTRACTS (world/portal_manager.py)
  portal   (70,2)    <-> Badlands North (46,168): arrive (70,5) coming in, (46,165) going out
  portal   (138,72)  <-> Badlands South's west road, when that map goes in
  NPC ids  kg_*, ct_kargath, pt_kg_*, written by tools/build_kargath.py from NPC_POSITIONS

THE CROSSED AXES (redrawn 23 Dec 2026). What you'd tell a friend: from the air it's two axes. The canyon's a cross already, so Grenna had the
garrison lay the rest out in white stone, handles a hundred paces long and a blade at the top of each, for the dragons to read on their way over.
Nothing's landed here since.
"""
import math
import sys

from tools import ashenvale_town_kit as AK
from tools.zone_shapes import Shapes

KEY = "kargath"
NAME = "Kargath"
DESC = ("A Horde outpost jammed into a canyon mouth: a war hall cut into the red rock, wyverns on the ledge, and a "
        "market full of orcs and the Earthborn who walked in out of the desert.")
REGION = "Eastern Kingdoms - The Badlands"
W, H = 140, 110
BAKED_DIR = "assets/tiles/badlands/baked_kargath"
SHEET = "kargath"
EDGE = "rock"
PORTALS = {(70, 2): "Badlands North", (138, 72): "Badlands South"}
ARRIVALS = [(70, 5), (135, 72)]
START = (70, 8)
DECK_MAT = "pl_horde"

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The North Gate", 56, 0, 30, 18),
    ("The Warlord's Ledge", 14, 14, 44, 30),
    ("The Canyon Market", 48, 36, 46, 34),
    ("The Wyvern Ledge", 88, 14, 38, 30),
    ("The Wash Camp", 16, 66, 44, 36),
    ("The Pens", 62, 76, 42, 30),
    ("The East Gate", 108, 60, 32, 26),
]

ROADS = {
    # the main street, north gate down into the market and on to the east gate
    "main":     ([(70, 1), (70, 18), (70, 36), (72, 52), (88, 62), (108, 70), (139, 72)], 3.6),
    # up onto the warlord's ledge
    "ledge":    ([(70, 30), (56, 28), (42, 28)], 3.0),
    # up to the wyverns
    "roost":    ([(70, 30), (88, 28), (104, 28)], 2.8),
    # down to the wash camp
    "wash":     ([(68, 56), (56, 70), (44, 80)], 2.6),
    # down to the pens
    "pens":     ([(84, 62), (82, 78), (80, 88)], 2.8),
}
STREAMS = {}
#: the spring the town was built on, under the overhang in the wash camp, and the pens' tank
POOLS = [(28, 92, 6, 4, 9.0), (98, 96, 4, 3, 9.0)]
DECKS = []
PLAZA = (72, 52, 12, 8)
PAVED_PATCHES = [(72, 52, 13, 8), (40, 26, 12, 7), (104, 28, 8, 5)]
#: the canyon floor (everything outside is rock)
CLEARINGS = [(70, 12, 12, 14), (72, 52, 28, 20), (38, 28, 22, 14), (104, 28, 18, 13), (40, 84, 24, 18),
             (82, 88, 22, 16), (112, 70, 24, 12), (132, 72, 8, 6)]
GAPS = [(70, 4, 5, 5), (134, 72, 6, 5)]
ROCKS = []
CLEARING_GRASS = False
EXTRA_PATCHES = {"satyr": [(82, 90, 12, 8, 1.2), (40, 30, 10, 6, 0.8)], "burned": [(72, 52, 6, 4, 0.6)],
                 "bell": [(40, 84, 12, 8, 0.9)]}

# ---- the canyon: two long arms that cross, and the gates
S = Shapes(W, H, 405)
LAND = S.many([S.stroke([(118, 14), (98, 30), (72, 52), (44, 80), (20, 98)], [30, 32, 36, 38, 26], 2.2, seed=1), S.stroke([(20, 14), (42, 30), (72, 52), (96, 74), (112, 90)], [26, 34, 36, 34, 22], 2.2, seed=2),
               S.stroke([(70, -4), (70, 30)], [24, 20], 1.4, seed=3), S.stroke([(96, 70), (142, 72)], [26, 15], 1.6, seed=4), S.ell(80, 88, 20, 13, 0, 1.6, seed=5)])


def _axe(x0, y0, x1, y1, side):
    """One axe from its butt to its head, with the blade hung on one side."""
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    q = lambda along, off: (x0 + ux * along - uy * off * side, y0 + uy * along + ux * off * side)               # noqa: E731
    return S.many([S.stroke([(x0, y0), (x1, y1)], 2.6, 0.15, smooth=False, seed=6),
                   S.poly([q(d - 5, 1), q(d - 9, 7), q(d - 14, 13), q(d - 6, 15.5), q(d + 3, 14), q(d + 8, 11), q(d + 3, 6), q(d + 1, 1)], 0.2, seed=7),
                   S.poly([q(d - 5, -1), q(d - 2.5, -8), q(d - 1, -1)], 0.1, seed=8)])


AXES = S.many([_axe(24, 96, 102, 26, 1), _axe(112, 90, 40, 26, -1)])

NPC_POSITIONS = {
    # ---- the Warlord's Ledge
    "kg_warlord":       (38, 32),     # Warlord Grenna Steelhide, who holds Kargath
    "kg_quartermaster": (48, 24),     # the garrison's stores (supplies)
    "kg_scout_master":  (30, 26),     # Scout-Master Ruuk, who runs the canyon scouts
    # ---- the Canyon Market
    "kg_innkeeper":     (60, 58),     # the Last Water inn
    "kg_banker":        (84, 46),     # MerchantTusk
    "ct_kargath":       (78, 58),     # the class trainer
    "kg_general":       (62, 44),     # the general store
    "kg_smith":         (86, 56),     # the smithy
    "kg_crier":         (72, 46),     # the town crier
    # ---- the Wyvern Ledge
    "kg_flightmaster":  (110, 24),    # the roost: the flight path
    "kg_wind_rider":    (98, 32),     # a wind rider back from the south half
    # ---- the Wash Camp: the Earthborn
    "kg_hollis":        (36, 78),     # Nora Begay-Tate, who ran a trading post on the old highway
    "kg_dr_ayer":       (48, 88),     # Dr. Lena Ayer, a geologist out of Moab, reading the doubled rock
    "kg_river_guide":   (30, 86),     # Calvin "Cal" Moody, a river guide with no river
    "pt_kg_herbs":      (44, 76),     # herbalism and alchemy
    "pt_kg_fish":       (24, 90),     # cooking and fishing
    # ---- the Pens
    "kg_kodo_master":   (86, 84),     # the kodo pens
    "pt_kg_hide":       (74, 92),     # skinning and leatherworking
    # ---- trainers by trade, round the market
    "pt_kg_works":      (92, 60),     # mining and blacksmithing
    "pt_kg_cloth":      (56, 48),     # tailoring and enchanting
    "pt_kg_wood":       (66, 66),     # woodcutting and woodworking
    # ---- the gates
    "kg_north_guard":   (64, 10),     # a gate guard
    "kg_east_guard":    (126, 66),    # a gate guard
}
CHESTS = []


def dress(L):
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the gates: the orc town gate north, a tusk-and-banner gate east
    A("orc_town_gate", 70, 13, 11, solid=False, road_ok=True)
    A("ent_gate_tusk_banners", 132, 75, 8, solid=False, road_ok=True)
    B("orc_wall_tower", 60, 15, 10)
    B("orc_wall_tower", 80, 15, 10)
    # ---- the Warlord's Ledge: the war hall, the barracks, a watch tower over the canyon
    B("orc_war_hall", 38, 22, 13)
    B("orc_barracks_longhouse", 24, 34, 10)
    B("orc_quartermaster_post", 52, 20, 8)
    B("orc_stone_watch_tower", 18, 30, 11)
    A("war_banner", 32, 34, 5)
    A("war_banner", 46, 34, 5)
    # ---- the Canyon Market: the inn, the bank, the store, the smithy, the stalls
    B("orc_inn", 46, 62, 11)
    B("orc_bank", 86, 42, 10)
    B("orc_general_store", 60, 40, 9)
    B("orc_war_forge", 90, 58, 9)
    B("orc_market_stalls", 74, 42, 7)
    B("orc_town_well", 72, 54, 4)
    A("mailbox_orc", 66, 60, 3)
    A("sn_cook_fire", 78, 50, 3)
    A("sn_hide_banner", 64, 52, 5)
    # ---- the Wyvern Ledge: the roost and a signal beacon
    B("orc_wyvern_roost", 108, 20, 11)
    B("orc_signal_beacon", 118, 30, 8)
    A("sn_windsock", 96, 24, 5)
    # ---- the Wash Camp: the Earthborn's camp under the overhang, round the spring
    A("sn_hide_tent", 30, 76, 5)
    A("sn_hide_tent", 50, 80, 5)
    A("sn_drying_rack", 40, 74, 4)
    A("sn_clay_vessel", 34, 84, 2)
    A("sn_water_trough", 24, 96, 3)
    A("sn_lookout_platform", 54, 94, 7)
    A("sn_saguaro", 18, 80, 7)
    A("sn_barrel_cactus", 46, 92, 3)
    # ---- the Pens: the kodo stable, the kennels, the tannery
    B("orc_warbeast_stable", 86, 96, 10)
    B("orc_kennel_block", 72, 98, 8)
    B("orc_tannery_hall", 66, 84, 9)
    A("sn_hide_frame", 94, 86, 4)
    # ---- the town filling out along the main street
    B("orc_house_medium", 100, 64, 8)
    B("orc_house_small", 112, 62, 7)
    B("orc_house_small_b", 104, 78, 7)
    B("orc_storehouse", 118, 80, 8)
    A("sn_spear_bundle", 120, 70, 3)
    # ---- the canyon walls: spires and stacked rock along the rim
    L.edge_canopy(8701, names=(("sn_rock_spire", 9), ("sn_layered_stack", 7), ("sn_boulder_red", 4)),
                  spacing=5.0, prob=0.35)


AK.install(sys.modules[__name__])
AK.dress(sys.modules[__name__], sunk=[(AXES, -0.5)], rock_h=3.0,
         ground=[("whitestone", ("sky/ground/ae_marble_cobbles.png", 0.95, 0.5), AXES, 4.6, 0.35, True)])
