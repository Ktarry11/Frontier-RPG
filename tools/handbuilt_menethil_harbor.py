"""
Hand-built Menethil Harbor (150x110): the Wetlands' one town, half-drowned and rebuilt on boardwalks, between Wetlands
North and Wetlands South (claude/wetlands_plan.md).

Kyle, 8 Dec 2026: the Wetlands are 30-37, built zone by zone from the art the game already has. Menethil is neutral now:
the old garrison's humans and dwarves still hold the harbour, the bayou families who came through with their own
water work out of it, and the Horde keeps an envoy's post here because of the Dragonmaw. A Horde party is welcome.

ORIENTATION FOLLOWS THE OVERWORLD. Menethil is on the Wetlands' west coast: the sea is west, the east gate (148,52)
opens onto Wetlands North's Menethil Road, and the south gate (112,108) onto the road down into the bayou.

    The Harbour ........... west (30,52): the piers over Baradin Bay, the harbourmaster's office, the fishery, the boats
    Keep Hill ............. north (96,20): Menethil Keep, the garrison's barracks and the watchtower
    Deepwater Square ...... the middle (82,54): the inn, the bank, the class trainer, the shops
    The Drowned Row ....... south-west (60,86): the streets that flooded and stayed flooded, houses on boardwalks
    The Horde Post ........ east (126,38): the envoy's tent, the wind riders' roost (the flight path)
    the two gates ......... east to Wetlands North, south to Wetlands South

THE ART is what the game already has (Kyle: "use old tiles / props... We have 1000s of art props"): the Eastern Kingdoms
village set (ek_*), the brigand port's dock houses (bd_*), Stranglethorn's dock kit, the orc roost and guard post, and
the Wetlands' own ground (tools/bake_ashenvale.py MENETHIL_SHEET).

HARD CONTRACTS (world/portal_manager.py)
  portal   (148,52) <-> Wetlands North (2,112): arrive (145,52) coming in, (5,112) going out
  portal   (112,108) <-> Wetlands South's north-west road, when that map goes in
  NPC ids  mh_*, ct_menethil, pt_mh_*, written by tools/build_menethil.py from NPC_POSITIONS

THE HULL (redrawn 23 Dec 2026). What you'd tell a friend: the town's inside a ship. She's lying on her back with her bow to the hills, and there's nothing left of her above ground, but the
keel's the main street and her ribs go off it on both sides in pairs, each one bent like a bow, and that's where the houses' plots start and stop.
She'd have been four times the size of anything that's ever tied up here.
"""
import math
import sys

import numpy as np

from tools import ashenvale_town_kit as AK
from tools.zone_shapes import Shapes

KEY = "menethil_harbor"
NAME = "Menethil Harbor"
DESC = ("A harbour town that went half under the water and stayed: boardwalks where the streets were, a stone keep "
        "on the hill, and a pier full of people who'd rather be fishing.")
REGION = "Eastern Kingdoms - The Wetlands"
W, H = 150, 110
BAKED_DIR = "assets/tiles/wetlands/baked_menethil"
SHEET = "menethil_harbor"
PORTALS = {(148, 52): "Wetlands North", (112, 108): "Wetlands South"}
ARRIVALS = [(145, 52), (112, 105)]
START = (140, 52)
DECK_MAT = "pl_pier"


def coast_x(gy):
    gy = np.asarray(gy, float)
    return 38.0 + 3.0 * np.sin(0.11 * gy + 0.4) + 1.6 * np.sin(0.27 * gy + 1.2)


def sea(gx, gy):
    """Baradin Bay west of the town. Extent > 0 is sea."""
    gx = np.asarray(gx, float)
    return coast_x(gy) - gx


SEA_DEEP = 5.0

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The Harbour", 8, 22, 44, 62),
    ("Keep Hill", 72, 4, 50, 30),
    ("Deepwater Square", 60, 38, 46, 30),
    ("The Drowned Row", 38, 70, 50, 36),
    ("The Horde Post", 108, 22, 34, 30),
    ("The East Gate", 132, 40, 18, 24),
    ("The South Gate", 96, 90, 32, 20),
]

ROADS = {
    # the high street, east gate to the main pier
    "main":     ([(149, 52), (124, 52), (100, 54), (82, 54), (60, 54), (42, 54)], 3.6),
    # up Keep Hill
    "keep":     ([(82, 54), (88, 40), (94, 28), (96, 22)], 3.0),
    # down to the south gate
    "south":    ([(100, 54), (104, 72), (108, 90), (112, 109)], 3.0),
    # the Horde post's lane
    "horde":    ([(124, 52), (126, 44), (126, 38)], 2.6),
    # into the Drowned Row (it ends at the water and the boardwalks carry on)
    "row":      ([(70, 56), (66, 66), (62, 74)], 2.6),
    # the harbour front, along the shore
    "front":    ([(44, 30), (46, 42), (44, 54), (46, 66), (48, 76)], 2.8),
}
STREAMS = {}
#: the flooded streets (cx, cy, rx, ry, deep_shrink): wading water, a deeper channel down the middle
POOLS = [(62, 88, 16, 9, 4.0), (78, 96, 9, 6, 9.0), (46, 94, 8, 6, 9.0)]
#: the boardwalks and piers (x0, x1, y0, y1)
DECKS = [
    (14, 44, 52, 56),       # the main pier
    (18, 42, 30, 33),       # the north pier
    (20, 44, 74, 77),       # the south pier
    (28, 31, 30, 77),       # the harbour boardwalk joining the three piers
    (48, 80, 84, 87),       # the Drowned Row's main boardwalk
    (60, 63, 74, 100),      # its cross walk
    (74, 77, 84, 100),      # out to the back houses
]
PLAZA = (82, 54, 12, 8)
PAVED_PATCHES = [(82, 54, 13, 8), (96, 22, 14, 8), (126, 40, 8, 6), (44, 54, 5, 8)]
CLEARINGS = [(80, 54, 60, 44), (96, 20, 26, 16), (126, 40, 18, 14), (60, 88, 30, 18), (44, 52, 12, 36),
             (140, 52, 10, 10), (112, 100, 12, 10)]
GAPS = []
ROCKS = [(118, 8, 8, 4), (70, 8, 6, 4)]
CLEARING_GRASS = False
EXTRA_PATCHES = {"satyr": [(126, 42, 8, 5, 1.2)], "mud": [(62, 78, 10, 4, 1.0)]}

# ---- her keel and her ribs
S = Shapes(W, H, 418)
KEEL = S.stroke([(44, 53), (90, 53), (138, 53)], [3.4, 3.4, 1.6], 0.2, smooth=False, seed=1)
RIBS = S.many([S.stroke([(x, 53), (x + 3.5, 53 + q * h * 0.45), (x + 1.5, 53 + q * h * 0.8), (x - 4, 53 + q * h)], [2.2, 1.8, 1.5, 0.9], 0.18, seed=2 + i % 6) for q in (-1, 1) for i, (x, h) in enumerate(
    [(52, 25), (62, 31), (72, 35), (83, 37), (94, 36), (105, 32), (116, 25), (126, 15)])])

NPC_POSITIONS = {
    # ---- the Harbour
    "mh_harbourmaster": (46, 48),     # Harbourmaster Brannoc Stonepier, a dwarf
    "mh_remy":          (40, 58),     # Remy Arceneaux, the families' fishmonger on the pier
    "mh_dockhand":      (38, 36),     # a dockhand mending nets
    # ---- Keep Hill
    "mh_captain":       (96, 30),     # Captain Wynne Halloran, the keep's garrison
    "mh_quartermaster": (104, 26),    # the garrison's stores (supplies)
    # ---- Deepwater Square
    "mh_innkeeper":     (74, 62),     # the Deepwater Tavern
    "mh_banker":        (92, 46),     # MerchantTusk
    "ct_menethil":      (88, 62),     # the class trainer
    "mh_general":       (70, 46),     # the general store
    "mh_smith":         (100, 62),    # the smithy
    "mh_crier":         (82, 48),     # the town crier
    # ---- the Drowned Row
    "mh_josette":       (58, 82),     # Josette Guidry, the families' healer
    "mh_old_ambrose":   (76, 82),     # Ambrose Landry, who won't believe this isn't still Terrebonne Parish
    "pt_mh_fish":       (52, 80),     # cooking and fishing
    "pt_mh_herbs":      (68, 78),     # herbalism and alchemy
    # ---- the Horde Post
    "mh_envoy":         (122, 36),    # Envoy Garrak Ashjaw, who walked out of Grim Batol
    "mh_flightmaster":  (132, 32),    # the wind riders' roost: the flight path
    "mh_grunt":         (118, 44),    # a Horde grunt at the post
    # ---- trainers by trade, round the square and the keep
    "pt_mh_works":      (106, 52),    # mining and blacksmithing
    "pt_mh_hide":       (114, 60),    # skinning and leatherworking
    "pt_mh_cloth":      (64, 50),     # tailoring and enchanting
    "pt_mh_wood":       (86, 70),     # woodcutting and woodworking
    # ---- the gates
    "mh_east_guard":    (138, 46),    # a gate guard
    "mh_south_guard":   (118, 98),    # a gate guard
}
CHESTS = []


def dress(L):
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the gates: a tollgate east, a log gate south
    A("ent_gate_tollgate", 144, 55, 8, solid=False, road_ok=True)
    A("ent_gate_logs", 112, 104, 7, solid=False, road_ok=True)
    A("ek_border_watchtower", 140, 40, 10)
    # ---- Keep Hill: Menethil Keep's gatehouse, the barracks, the old chapel, the watchtower over the bay
    B("ek_gatehouse", 96, 16, 14)
    B("ek_barracks_hall", 80, 22, 10)
    B("ek_village_chapel", 112, 24, 10)
    B("ek_stable_block", 76, 34, 8)
    A("gs_lantern_post", 90, 30, 5)
    A("gs_lantern_post", 102, 30, 5)
    # ---- Deepwater Square: the inn, the bank, the store, the smithy
    B("ek_village_inn", 72, 66, 11)
    B("ek_townhouse", 92, 42, 10)
    B("ek_trading_post", 66, 42, 9)
    B("ek_smithy_forge", 102, 66, 9)
    B("ek_apothecarium", 60, 62, 9)
    A("gs_lantern_post", 76, 50, 5)
    A("gs_lantern_post", 90, 58, 5)
    A("bazaar_stall_row", 84, 46, 5)
    A("mailbox_orc", 78, 68, 3)
    # ---- the Harbour: the dock houses on the shore, the fishery, the crane and the boats
    B("gob_dock_office", 50, 44, 9)
    B("bd_dock_house", 52, 64, 9)
    B("ek_fishery_shed", 50, 32, 8)
    B("bd_warehouse", 54, 24, 9)
    B("ek_boathouse", 56, 76, 8)
    A("stv_dock_crane", 48, 58, 7)
    V("stv_fish_rack", 36, 58, 3)
    V("stv_barrel_stack", 22, 51, 3)
    V("stv_crate_stack", 34, 51, 3)
    V("stv_rope_coil", 16, 55, 2)
    V("stv_dock_lantern", 42, 56, 4)
    V("stv_dock_lantern", 42, 32, 4)
    V("stv_lobster_pots", 24, 33, 2)
    V("stv_fish_crates", 26, 76, 3)
    V("stv_rowboat", 12, 60, 3)
    V("stv_rowboat", 14, 38, 3)
    # ---- the Drowned Row: houses standing in the water, joined by boardwalks; moss and the bayou's lilies
    B("ek_cottage_medium", 54, 106, 8)
    B("ek_cottage_small", 70, 106, 7)
    B("ek_cottage_small", 82, 90, 7)
    B("ek_townhouse", 44, 80, 9)
    A("fe_moss_curtain_tree", 92, 96, 10)
    A("ek_willow", 90, 80, 9)
    V("mg_lily_cluster", 66, 92, 2)
    F("nb_lily_cattails", 48, 98, 3)
    F("ps_reed_clump", 78, 100, 3)
    V("stv_crab_trap", 62, 84, 2)
    # ---- the Horde Post: the roost, a guard post, the envoy's tent, banners
    B("orc_wyvern_roost", 132, 28, 11)
    B("orc_guard_post", 114, 38, 7)
    B("fw_sentinel_tent", 121, 32, 5)          # by the roost, off the chapel (14 Dec 2026)
    A("war_banner", 120, 46, 5)
    A("war_banner", 132, 46, 5)
    # ---- the town filling out between the districts
    B("ek_cottage_medium", 116, 70, 8)
    B("ek_cottage_small", 124, 62, 7)
    B("ek_granary", 94, 80, 8)
    B("ek_cottage_small", 112, 82, 7)
    A("gs_crates", 108, 46, 3)
    # ---- the willows round the town, over the painted woods that wall it in
    L.edge_canopy(8301, names=(("fe_moss_curtain_tree", 11), ("ek_willow", 10), ("mg_willow", 10)))


AK.install(sys.modules[__name__])
AK.dress(sys.modules[__name__], sunk=[(KEEL, -0.7), (RIBS, -0.9)], ground=[("hull", ("hillsbrad/materials/hb_planks.png", 0.80, 0.7, (1.1, 0.98, 0.84)), KEEL + RIBS, 4.4, 0.25, True)])
