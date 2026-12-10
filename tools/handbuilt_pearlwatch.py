"""
Hand-built Pearlwatch (128x100): the way into the sea, level 60 (claude/underwater_zone_brief.md).

Kyle, 9 Dec 2026: "we will have the entrance point as an island where we have a small tropical town and flightpath (no
flightpath under water)", off the Eastern Kingdoms' east coast in uncharted frontier sea. The town is a stilt village,
Bajau-style, built over a turquoise lagoon, and its people are all four of the brief's: Earthborn pearl divers, goblin
salvagers, coastal trolls and shipwreck castaways. They call themselves the Deepcallers.

THE SHAPE. An atoll: a ring of sand and palms round a lagoon that opens to the sea on the east. Boardwalks run out over
the lagoon from the west, north and south shores to the Diving Platform in the middle, with stilt houses off them; the
dive into the Shallows is off the platform. Everything on land is round the ring.

    the Salvage Pier (2,52), west <- the goblin salvage boat from Booty Bay (and back)
    the Driftwood: the inn, just up the beach from the pier
    the Salvage Yard: the goblins' scrap and their shipwright, south-west
    the Roost on the north rise: the flight path (the only one: "no flightpath under water")
    the Stilt Village: the boardwalks, the divers' houses, the Diving Platform and the dive (70,52)
    the Troll Quarter on the south arm, the Castaways' Wreck on the north-east arm

THE ART: built before Kyle's Pearlwatch sheet, from the stilt huts, palms, outriggers, wrecks and goblin buildings
already in the game, on Rootwater Isle's tropical ground (reef sand, the lagoon, lashed-plank boardwalks).
claude/underwater_art_prompts.md is Pearlwatch's own set.

HARD CONTRACTS (world/portal_manager.py)
  portal   (2,52)  <-> Booty Bay: arrive (7,52) coming in
  portal   (70,52) <-> The Pearl Lagoon (the dive): arrive (66,52) coming back up; gated by the breath-pearl
                       (world/zone_gates.PORTAL_NEEDS_QUEST)
  NPC ids  pw_*, ct_pearlwatch, pt_pw_*: written by tools/build_pearlwatch.py from NPC_POSITIONS
"""
import sys

import numpy as np

from tools import ashenvale_town_kit as AK

KEY = "pearlwatch"
NAME = "Pearlwatch"
DESC = ("A stilt village on an atoll in the uncharted eastern sea: boardwalks over a turquoise lagoon, pearl divers, "
        "goblin salvagers, trolls and castaways, and the way down into the deep.")
REGION = "Eastern Kingdoms - The Eastern Sea"
W, H = 128, 100
BAKED_DIR = "assets/tiles/sea/baked_pearlwatch"
SHEET = "pearlwatch"
PORTALS = {(2, 52): "Booty Bay", (70, 52): "The Pearl Lagoon"}
ARRIVALS = [(7, 52), (66, 52)]
START = (7, 52)

#: the atoll: the open sea outside the ring, the lagoon inside it, and the lagoon's mouth to the east
RING = (64.0, 50.0, 58.0, 44.0)
LAGOON = (72.0, 52.0, 28.0, 22.0)
MOUTH = (96.0, 52.0, 5.0)          # x where the channel starts, its centre y, half-width
#: the lagoon is shallow everywhere (turquoise over sand): its depth is capped under SEA_DEEP so none of it paints deep
LAGOON_DEPTH = 3.4
SEA_DEEP = 5.0

ROADS = {
    "pier":    ([(4, 52), (16, 52), (30, 52)], 3.0),
    "north":   ([(30, 52), (33, 36), (46, 22), (70, 17), (92, 21), (106, 34)], 2.8),
    "south":   ([(30, 52), (33, 68), (46, 81), (70, 86), (92, 82), (106, 70)], 2.8),
    "roost":   ([(70, 17), (70, 9)], 2.4),
    "inn":     ([(16, 52), (16, 41)], 2.4),
    "yard":    ([(24, 60), (22, 72)], 2.4),
}
STREAMS = {}
POOLS = []
PLAZA = (24, 52, 7, 5)
PAVED_PATCHES = []
#: the whole atoll is open ground: its palms are placed in dress()
CLEARINGS = [(64, 50, 110, 90)]           # past the ring is sea, never woods
ROCKS = []
#: the boardwalks (x0, x1, y0, y1)
DECKS = [
    (0.5, 15.0, 50.5, 53.5),          # the Salvage Pier, out to the boat
    (36.0, 60.0, 50.5, 53.5),         # the west boardwalk, from the beach to the platform
    (58.0, 80.0, 46.0, 58.0),         # the Diving Platform
    (68.5, 71.5, 25.0, 46.5),         # the north boardwalk
    (68.5, 71.5, 57.5, 80.0),         # the south boardwalk
    (56.0, 68.5, 36.5, 38.5),         # off the north walk, west: two houses
    (71.5, 84.0, 36.5, 38.5),         # off the north walk, east
    (56.0, 68.5, 65.5, 67.5),         # off the south walk, west
    (71.5, 84.0, 65.5, 67.5),         # off the south walk, east
    (80.0, 90.0, 51.0, 53.0),         # out east to the divers' float
    (88.0, 94.0, 48.5, 55.5),         # the divers' float, over the mouth
]
DECK_MAT = "pl_pier"
#: the boardwalks are lashed planks, warm and tied with rope, not a harbour's tarred boards
EXTRA_TILES = {"av_pier_planks": "assets/tiles/worldtree/ground/wt_lashed_planks.png"}
CLEARING_GRASS = True
GRADE = None
EXTRA_PATCHES = {"rocky": [(70, 8, 7, 4, 0.8)]}


def sea(gx, gy):
    """The open sea round the atoll, the lagoon in it and the mouth between. Extent > 0 is water."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    cx, cy, rx, ry = RING
    ang = np.arctan2(gy - cy, gx - cx)
    wob = 0.035 * np.sin(ang * 5 + 0.7) + 0.02 * np.sin(ang * 13 + 2.1)
    outer = (np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2) - 1.0 - wob) * ry
    lx, ly, lrx, lry = LAGOON
    lang = np.arctan2(gy - ly, gx - lx)
    lwob = 0.05 * np.sin(lang * 4 + 1.3) + 0.03 * np.sin(lang * 9)
    lagoon = np.minimum((1.0 - lwob - np.sqrt(((gx - lx) / lrx) ** 2 + ((gy - ly) / lry) ** 2)) * lry, LAGOON_DEPTH)
    mx, my, mw = MOUTH
    mouth = np.minimum(np.minimum(mw - np.abs(gy - my), gx - mx), LAGOON_DEPTH)
    return np.maximum.reduce([outer, lagoon, mouth])


NPC_POSITIONS = {
    # the Salvage Pier and the Driftwood
    "pw_boat_captain":     (11, 48),    # Captain Rizzle Brinegear, the salvage boat's skipper
    "pw_dockmaster":       (22, 56),    # Dockmaster Pazzik, who runs the pier and the post
    "pw_innkeeper":        (16, 39),    # Innkeeper Mele Kahananui, the Driftwood
    "pw_general":          (28, 46),    # the trading post
    # the Salvage Yard
    "pw_salvage_boss":     (26, 74),    # Boss Grindla Sprocketsea, the goblin salvagers
    "pw_shipwright":       (18, 70),    # the outrigger mender
    # the Roost
    "pw_flightmaster":     (74, 11),    # Skyhook Dazzle, the flight path
    # the Stilt Village and the Diving Platform
    "pw_elder_diver":      (64, 49),    # Nenek Sari Laut, the eldest of the pearl divers
    "pw_pearl_reader":     (76, 49),    # Danilo Tan, who reads the clams and keeps the divers' tally
    "pw_young_diver":      (91, 50),    # Ika Salim, the best young diver, on the float
    "pw_net_mender":       (62, 37),    # on the north walk
    # the Troll Quarter
    "pw_troll_elder":      (70, 83),    # Tide-Speaker Zabari, the coastal trolls
    "pw_troll_hunter":     (88, 80),    # a shark-hunter
    # the Castaways' Wreck
    "pw_castaway_captain": (96, 24),    # Captain Ottilie Marsh, whose ship brought the castaways
    "pw_castaway_cook":    (86, 20),
    # trainers and the bank
    "ct_pearlwatch":       (40, 30),    # the class trainer
    "pt_pw_fish":          (40, 74),    # cooking and fishing
    "pt_pw_trade":         (34, 42),    # the sea's crafts
    "pw_banker":           (24, 40),    # MerchantTusk
}
CHESTS = []


def dress(L):
    """Stand-ins from the game's tropical and goblin pieces until Pearlwatch's own sheet."""
    A, B, V = L.p, L.b, L.v
    # ---- the Salvage Pier
    V("stv_dock_lantern", 6, 49, 4)
    V("stv_bollard", 12, 55, 2)
    V("stv_rowboat", 9, 57, 3)
    B("stv_fish_crates", 26, 58, 3)
    A("stv_cargo_net", 20, 47, 3)
    # ---- the Driftwood (the inn) and the trading post
    B("gob_inn", 16, 37, 9)
    B("gob_dock_office", 28, 44, 6)
    B("gob_bank", 24, 38, 6)
    # ---- the Salvage Yard
    B("gob_salvage_yard", 26, 72, 8)
    B("gob_shipwright", 16, 68, 7)
    A("stv_scrap_heap", 32, 78, 3)
    A("stv_dock_crane", 12, 76, 6)
    # ---- the Roost
    B("lh_flight_perch", 70, 8, 8, nudge=4)
    # ---- the Stilt Village: houses off the boardwalks stand in the lagoon on their stilts
    for (x, y, n, h) in [(57, 36, "troll_stilt_hut", 7), (64, 34, "stv_troll_hut", 7), (78, 34, "troll_stilt_hut", 7),
                         (84, 36, "stv_troll_hut", 7), (57, 64, "stv_troll_hut", 7), (64, 64, "troll_stilt_hut", 7),
                         (78, 64, "stv_troll_hut", 7), (84, 64, "troll_stilt_hut", 7), (92, 47, "troll_stilt_hut", 6)]:
        V(n, x, y, h)
    V("outrigger_canoe", 52, 46, 3)
    V("stv_outrigger", 82, 60, 3)
    V("outrigger_canoe", 60, 74, 3)
    V("stv_fish_rack", 66, 45, 3)
    V("stv_dock_lantern", 58, 47, 4)
    V("stv_dock_lantern", 80, 47, 4)
    V("stv_lobster_pots", 76, 57, 2)
    # ---- the Troll Quarter
    B("stv_troll_hut", 62, 90, 7)
    B("stv_troll_hut", 80, 88, 7)
    A("stv_troll_totem", 72, 78, 5)
    A("troll_cookfire", 76, 84, 2)
    A("stv_troll_hide_rack", 94, 76, 3)
    # ---- the Castaways' Wreck
    B("stv_wreck_hull", 96, 18, 8)
    A("stv_broken_mast", 104, 26, 5)
    A("stv_driftwood", 88, 26, 2)
    A("stv_ships_bell", 92, 28, 3)
    # ---- the trainers' corner and the fishers' shed
    A("stv_fish_rack", 44, 76, 3)
    A("stv_crate_stack", 38, 32, 3)
    # ---- the atoll's palms, round the ring
    for (x, y, n, h) in [(10, 40, "stv_palm_young", 7), (10, 64, "palm_cluster", 7), (20, 24, "stv_palm_young", 7),
                         (36, 16, "palm_cluster", 7), (56, 12, "stv_palm_young", 7), (86, 12, "palm_cluster", 7),
                         (110, 28, "stv_palm_young", 7), (112, 72, "palm_cluster", 7), (88, 91, "stv_palm_young", 7),
                         (50, 90, "palm_cluster", 7), (30, 86, "stv_palm_young", 7), (42, 60, "stv_palm_young", 6),
                         (44, 42, "palm_cluster", 6)]:
        A(n, x, y, h)
    A("hibiscus_bush", 34, 58, 2)
    A("banana_plant", 104, 78, 3)


AK.install(sys.modules[__name__])

#: the districts, where the townsfolk live (Kyle, 22 Nov 2026: "ensure ALL towns are actually populated")
SUBZONES = [
    ("Pearlwatch", 0, 0, 128, 100, None),
    ("The Salvage Pier", 0, 42, 32, 18, None),
    ("The Driftwood", 6, 26, 30, 18, None),
    ("The Salvage Yard", 6, 60, 34, 26, None),
    ("The Roost", 52, 0, 36, 22, None),
    ("The Stilt Village", 44, 24, 56, 58, None),
    ("The Troll Quarter", 46, 74, 64, 26, None),
    ("The Castaways' Wreck", 78, 8, 44, 26, None),
]
