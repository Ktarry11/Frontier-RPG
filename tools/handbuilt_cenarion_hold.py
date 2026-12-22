"""
Hand-built Cenarion Hold (112x94): Silithus's hub (docs/silithus_brief.md).

Kyle, 21 Dec 2026: "Both" - Cenarion Hold grown up, and a caravan camp out in the sand (that one's on the Drowned Dunes).
The druids kept a watch up on this rock for a thousand years with a moonwell, a bell and forty people. Then the hive
started talking, and everybody who ever fought here, or studied here, or sold anything to somebody who did, came back.

ORIENTATION FOLLOWS THE OVERWORLD. The Hold is on the Salt Road's north rim, so its gate is south (56,90).

    The Gate ............. south (56,82)
    The Well Court ....... the middle (56,54): the moonwell, the board, the inn and the bank
    The Circle ........... the north (56,20): the druids' hall and the great tree
    The Muster ........... the east (90,50): forge, drill ground, the healers
    The Listening House .. the west (22,48): where they write down what the hive says
    The Garden Terrace ... the north-east (90,20): the roost, and things growing that have no business growing here

THE ART is Moonglade's druid set with the caravan's mud-brick (sheet SI2) in among it.

HARD CONTRACTS (world/portal_manager.py)
  portal   (56,90) <-> The Salt Road (92,14): arrive (56,86) coming in, (92,19) going out
  NPC ids  chd_*, ct_cenarion_hold, pt_chd_*, written by tools/build_cenarion_hold.py from NPC_POSITIONS
"""
import sys

from tools import ashenvale_town_kit as AK

KEY = "cenarion_hold"
NAME = "Cenarion Hold"
DESC = ("The druids' old watch over the desert, up on its rock. It was built for forty people to look at nothing, and "
        "now it's full, and everybody's listening.")
REGION = "Kalimdor - Silithus"
W, H = 112, 94
BAKED_DIR = "assets/tiles/silithus/baked_hold"
SHEET = "cenarion_hold"
EDGE = "rock"
PORTALS = {(56, 90): "The Salt Road"}
ARRIVALS = [(56, 86)]
START = (56, 86)

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The Well Court", 38, 40, 36, 28),
    ("The Listening House", 6, 32, 32, 36),
    ("The Muster", 74, 36, 32, 34),
    ("The Circle", 38, 6, 36, 32),
    ("The Garden Terrace", 76, 8, 30, 26),
    ("The Gate", 40, 70, 34, 22),
]
ROADS = {
    "main":    ([(56, 91), (56, 78), (56, 66), (56, 54)], 3.4),
    "west":    ([(56, 54), (42, 52), (24, 50)], 2.8),
    "east":    ([(56, 54), (72, 52), (90, 52)], 2.8),
    "circle":  ([(56, 54), (56, 40), (56, 26)], 2.8),
    "terrace": ([(90, 52), (92, 38), (88, 24), (72, 22), (56, 26)], 2.4),
    "back":    ([(24, 50), (26, 34), (38, 26), (56, 26)], 2.4),
}
STREAMS = {}
POOLS = []
DECKS = []
PLAZA = (56, 54, 10, 8)
PAVED_PATCHES = [(56, 54, 12, 9), (56, 22, 9, 6)]
CLEARINGS = [(56, 54, 24, 18), (22, 50, 18, 18), (90, 52, 18, 18), (56, 22, 22, 15), (90, 20, 15, 12), (56, 80, 18, 13)]
GAPS = [(56, 88, 5, 5)]
ROCKS = [(40, 76, 4, 3), (40, 38, 3, 3), (74, 38, 4, 3), (74, 74, 3, 3)]
CLEARING_GRASS = True
EXTRA_PATCHES = {"satyr": [(90, 56, 12, 9, 1.0), (22, 50, 11, 8, 0.8)]}

NPC_POSITIONS = {
    # ---- the Well Court
    "chd_innkeeper":     (44, 66),
    "chd_banker":        (72, 64),    # MerchantTusk
    "chd_general":       (68, 46),    # the goblin quartermaster in the straw hat
    "ct_cenarion_hold":  (46, 48),    # the class trainer
    "chd_cook":          (64, 62),    # cooking and fishing
    # ---- the Circle
    "chd_elder":         (56, 30),    # the tauren elder who runs the watch
    "chd_archdruid":     (48, 26),
    "pt_chd_herbs":      (68, 28),    # herbalism and alchemy
    # ---- the Listening House
    "chd_scholar":       (22, 44),    # the blood elf with the notebooks
    "chd_transcriber":   (30, 56),
    "pt_chd_cloth":      (14, 56),    # tailoring and enchanting
    # ---- the Muster
    "chd_smith":         (88, 46),
    "pt_chd_works":      (98, 48),    # mining and blacksmithing: the dwarf
    "pt_chd_hide":       (92, 64),    # skinning and leatherworking
    "pt_chd_wood":       (80, 62),    # woodcutting and woodworking
    "chd_veteran":       (82, 50),    # the orc who was here the last time
    "chd_healer":        (102, 58),
    # ---- the Garden Terrace
    "chd_flightmaster":  (92, 20),
    "chd_gardener":      (82, 26),
    # ---- the Gate
    "chd_sentinel":      (48, 82),
}
CHESTS = []
LIFT = (1.06, 1.02)


def dress(L):
    A, B = L.p, L.b
    # ---- the Gate
    A("ent_town_nightelf_bridge", 56, 88, 11, solid=False, road_ok=True)
    B("mg_warden_post", 46, 86, 7)
    B("mg_warden_post", 68, 86, 7)
    A("si_camel_resting", 70, 78, 4)
    A("si_water_skins", 44, 76, 4)
    # ---- the Well Court
    B("mg_moonwell", 48, 60, 6)
    B("mg_elf_inn", 38, 60, 11)
    B("bank_human", 78, 62, 9)
    B("mg_longhouse", 74, 42, 9)
    B("mg_market_stall", 62, 44, 6)
    B("cb_board_field", 62, 66, 4)
    A("si_rug_cushions", 66, 57, 2)
    A("si_tea_fire", 68, 56, 2)
    # ---- the Circle
    B("mg_circle_hall", 56, 18, 12)
    B("mg_druid_treehouse", 42, 18, 13)
    B("mg_elf_house", 74, 16, 9)
    # ---- the Listening House
    B("mg_meeting_house", 16, 40, 10)
    B("mg_elf_cottage", 10, 60, 8)
    B("mg_bench_shelter", 30, 46, 5)
    A("si_word_wall", 28, 36, 7)
    A("si_mud_house", 20, 66, 8)
    # ---- the Muster
    B("gg_forge", 86, 40, 7)
    B("fw_sentinel_tent", 100, 42, 7)
    B("mg_infirmary", 104, 52, 8)
    B("mg_hide_rack", 98, 68, 5)
    B("mg_tauren_lodge", 86, 70, 9)
    B("mg_woodpile", 74, 66, 4)
    B("mg_stable_pen", 98, 58, 8)
    # ---- the Garden Terrace
    B("mg_flight_roost", 96, 16, 11)
    B("mg_garden_beds", 80, 20, 5)
    B("mg_garden_beds", 84, 32, 5)
    # ---- palms and acacias, where somebody has carried the water up
    for (n, x, y, h) in (("si_date_palm", 42, 58, 8), ("si_date_palm", 66, 50, 8), ("si_date_palm", 40, 48, 8),
                         ("si_date_palm", 74, 56, 8), ("si_acacia", 32, 64, 7), ("si_acacia", 78, 48, 7),
                         ("si_acacia", 22, 38, 7), ("si_date_palm", 64, 74, 8), ("si_date_palm", 48, 74, 8)):
        A(n, x, y, h)
    L.edge_canopy(8331, names=(("sn_layered_stack", 6), ("si_acacia", 7), ("sn_boulder_red", 4)), spacing=9.0, prob=0.3)


AK.install(sys.modules[__name__])
