"""
Hand-built Everlook (160x120): the goblin boomtown at the heart of Winterspring, the one town for all four of its zones
(docs/winterspring_brief.md).

Kyle, 4 Dec 2026: "only one town for all 4 zones bro. Town should be massive", "Intact, booming", and "Everlook is
new rep". Everlook sits between Winterspring West and Winterspring East, with a gate on each side; North and South are
reached from those two maps, not from town. The Steamwheedle goblins who run it are cashing in on new land and new
customers, and blaming the newcomers for everything that's changed.

ORIENTATION FOLLOWS THE OVERWORLD. The west gate (1,60) opens onto Winterspring West's Everlook Road, the east gate
(158,60) onto Winterspring East.

BUILT ROUND THE SQUARE. Main Street runs gate to gate; the town hangs off it in six districts:

    Boomtown Square ..... the middle (80,60): the crier, the class trainer, the Everlook Guard's captain
    The Exchange ........ north (80,26): the Mayor's counting house, the bank, the auction house, the quartermaster
    Trade Row ........... north-west (34,30): the emporium, the fireworks shop, the post office, the fur traders
    Skyward ............. north-east (126,28): the zeppelin tower (the flight path), the customs house, the ice racers
    The Hearth .......... south (80,94): the inn, the tavern, the boarding house, the cook
    The Works ........... south-east (126,92): the engineering workshop, the alchemy lab, the salvage yard, the forge
    Sourdough Row ....... south-west (34,92): where the transplants live, stacked houses and the trainers for the trades
    the two gatehouses .. the Everlook Guard's barracks by each gate; the Timbermaw envoy by the west one

The town's own buildings are Kyle's EV1 (24 homes, all different) and EV2 (the bank, the auction house, the Mayor's
counting house, the inn, both gates, the zeppelin tower, the barracks, the great water tower), docs/everlook_art_prompts.md;
the shops and works are the goblin set (gob_*), the props the goblin_shared kit; the ground is Winterspring's snow with trodden streets (tools/bake_ashenvale.py EVERLOOK_SHEET).

HARD CONTRACTS (world/portal_manager.py)
  portal   (1,60) <-> Winterspring West (197,92): you arrive at (4,60) coming in and (194,92) going out
  portal   (158,60) <-> Winterspring East's west gate, when that map goes in
  NPC ids  ev_*, ct_everlook, pt_ev_*, written by tools/build_everlook.py from NPC_POSITIONS

THE SNOW ANGEL (redrawn 23 Dec 2026). What you'd tell a friend: something lay down in the snow here and made an angel. It's a hundred paces from hand to hand. The goblins had the
ground cheap, because nobody else would take it, and they've sold tickets to the head end ever since. It must have been enjoying itself. That's what
people can't get over.
"""
import math
import sys

import numpy as np  # noqa: F401

from tools import ashenvale_town_kit as AK
from tools.zone_shapes import Shapes

KEY = "everlook"
NAME = "Everlook"
DESC = ("Steamwheedle's boomtown in the snow: two gates, six districts, and a goblin with a price for everything, "
        "including the weather.")
REGION = "Kalimdor - Winterspring"
W, H = 160, 120
BAKED_DIR = "assets/tiles/winterspring/baked_everlook"
SHEET = "everlook"
PORTALS = {(1, 60): "Winterspring West", (158, 60): "Winterspring East"}
ARRIVALS = [(4, 60), (155, 60)]
START = (8, 60)
EDGE = "rock"

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("Boomtown Square", 62, 46, 36, 28),
    ("The Exchange", 60, 10, 40, 32),
    ("Trade Row", 12, 14, 46, 32),
    ("Skyward", 102, 12, 46, 32),
    ("The Hearth", 60, 78, 40, 32),
    ("The Works", 102, 76, 46, 34),
    ("Sourdough Row", 12, 76, 46, 34),
    ("The West Gate", 0, 48, 20, 24),
    ("The East Gate", 140, 48, 20, 24),
]

ROADS = {
    # Main Street, gate to gate
    "main":     ([(0, 60), (40, 60), (80, 60), (120, 60), (159, 60)], 3.6),
    # north to the Exchange, south to the Hearth
    "north":    ([(80, 60), (80, 42), (80, 30)], 3.2),
    "south":    ([(80, 60), (80, 70), (80, 78)], 3.2),
    # the four district lanes
    "trade":    ([(48, 60), (42, 46), (36, 36)], 2.8),
    "sky":      ([(112, 60), (118, 46), (124, 36)], 2.8),
    "rows":     ([(48, 60), (42, 74), (36, 86)], 2.8),
    "works":    ([(112, 60), (118, 74), (124, 86)], 2.8),
    # the back lanes that join the districts behind the square
    "nlane":    ([(36, 30), (58, 26), (80, 26), (102, 26), (124, 30)], 2.4),
    "slane":    ([(36, 92), (58, 98), (80, 98), (102, 98), (124, 92)], 2.4),
}
STREAMS = {}
POOLS = []
PLAZA = (80, 60, 13, 9)
PAVED_PATCHES = [(80, 60, 14, 9), (80, 26, 12, 6), (34, 30, 9, 5), (126, 28, 9, 5), (80, 94, 10, 5), (126, 92, 11, 6),
                 (34, 92, 10, 6)]
CLEARINGS = [(80, 60, 74, 50), (34, 30, 20, 14), (126, 28, 20, 14), (80, 24, 18, 13), (80, 96, 18, 12),
             (126, 94, 20, 15), (34, 94, 20, 15), (8, 60, 10, 10), (152, 60, 10, 10)]
ROCKS = []
DECKS = []
CLEARING_GRASS = False
EXTRA_PATCHES = {"satyr": [(126, 92, 12, 8, 1.2)],
                 "scorch": [(132, 98, 5, 3, 1.2)]}

# ---- the angel
S = Shapes(W, H, 417)
_wing = [(74, 40), (62, 30), (46, 25), (31, 27), (23, 36), (24, 47), (32, 56), (44, 62), (58, 65), (73, 66)]
_leg = [(72, 74), (62, 84), (48, 93), (44, 102), (54, 107), (68, 104), (77, 96), (80, 84)]
ANGEL = S.many([S.ell(80, 25, 9.5, 9.5, 0, 0.5, seed=1), S.poly([(73, 33), (87, 33), (90, 50), (89, 70), (90, 82), (70, 82), (71, 70), (70, 50)], 0.5, smooth=True, seed=2),
                S.poly(_wing, 0.7, smooth=True, seed=3), S.poly([(160 - x, y) for x, y in _wing], 0.7, smooth=True, seed=4), S.poly(_leg, 0.7, smooth=True, seed=5), S.poly([(160 - x, y) for x, y in _leg], 0.7, smooth=True, seed=6)])
SWEEPS = S.many([S.stroke([(80 + q * r * math.cos(math.radians(a)), 52 + r * math.sin(math.radians(a))) for a in range(-28, 15, 6)], 0.7, 0.15, seed=7 + r % 5) for q in (-1, 1) for r in (24, 33, 42, 50)]) & ANGEL.grow(-1.5)
BANKED = ANGEL.grow(1.8) - ANGEL

NPC_POSITIONS = {
    # ---- Boomtown Square
    "ev_rusk":          (74, 52),     # Captain Rusk Boltjaw, the Everlook Guard
    "ev_crier":         (88, 66),     # Gabby Sprocketmouth, the town crier
    "ct_everlook":      (90, 54),     # the class trainer
    "ev_wicket":        (70, 68),     # Wicket Gearspanner, the cartographer, at his stall
    # ---- the Exchange
    "ev_grizzle":       (80, 31),     # Mayor Grizzle Frostcog, leader of Everlook
    "ev_pip":           (72, 34),     # Pip Ledgerwhistle, who keeps the bounty book
    "ev_qm":            (90, 34),     # Quartermaster Zixie Coldbolt, Everlook's shelf
    "ev_banker":        (66, 24),     # the bank
    "ev_auctioneer":    (96, 24),     # the auction house
    "ev_ilana":         (86, 40),     # Magister Ilana Coldspark, who studies Mazthoril
    # ---- Trade Row
    "ev_vizzle":        (40, 34),     # Vizzle Furbottom, fur trader
    "ev_emporium":      (28, 28),     # the emporium's keeper
    "ev_fireworks":     (19, 34),     # the fireworks seller, at her shop's door
    "ev_postmaster":    (44, 26),     # the post office
    # ---- Skyward
    "ev_flightmaster":  (132, 22),    # the zeppelin tower: the flight path
    "ev_nixa":          (120, 34),    # Customs Officer Nixa Brassbuckle
    "ev_dazzle":        (134, 36),    # Dazzle Quickspark, who races sleds on the lake ice
    # ---- the Hearth
    "ev_innkeeper":     (76, 94),     # the inn
    "ev_cook":          (88, 100),    # the cook
    "ev_silas":         (68, 92),     # Silas Okpik, an old trapper from the Mackenzie Delta, at the tavern door
    "ev_shaela":        (92, 90),     # Warden Shaela Frostbrand, who watches Darkwhisper Gorge
    # ---- the Works
    "ev_tazz":          (120, 88),    # Chief Engineer Tazz Rivetsnap
    "ev_mizzy":         (132, 86),    # Mizzy Vialtwist, the alchemist
    "ev_krank":         (136, 98),    # Krank Scrapmonger, the salvager
    "ev_smith":         (116, 98),    # the forge
    "pt_ev_works":      (126, 104),   # mining and blacksmithing
    "pt_ev_engineering": (110, 92),   # engineering
    "pt_ev_herbs":      (140, 92),    # herbalism and alchemy
    # ---- Sourdough Row
    "ev_rosalie":       (30, 86),     # Rosalie Kassi, a Gwich'in elder from Old Crow
    "ev_bud":           (42, 90),     # Bud Halvorsen, a sourdough from Dawson City
    "ev_karin":         (24, 98),     # Karin Sorli, who ran a dog team out of Fairbanks
    "ev_anais":         (38, 100),    # Dr. Anais Mercier, the town's doctor, out of Whitehorse General
    "pt_ev_hide":       (46, 104),    # skinning and leatherworking
    "pt_ev_cloth":      (18, 90),     # tailoring and enchanting
    "pt_ev_fish":       (52, 96),     # cooking and fishing
    "pt_ev_wood":       (22, 100),    # woodcutting and woodworking
    # ---- the gates
    "ev_tm_envoy":      (14, 52),     # Envoy Hruk Snowmane, the Timbermaw in Everlook
    "ev_west_guard":    (10, 66),     # a gate guard
    "ev_east_guard":    (148, 54),    # a gate guard
}
CHESTS = []


def dress(L):
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the gates (Kyle's EV2): the searchlight towers west, the toll arch east; barracks behind each
    B("ev_west_gate", 6, 63, 11, solid=False, road_ok=True)
    B("ev_east_gate", 153, 63, 11, solid=False, road_ok=True)
    B("ev_barracks", 18, 46, 10)
    B("ev_barracks", 142, 80, 10)
    A("gs_guard_post", 12, 72, 6)
    A("gs_guard_post", 148, 50, 6)
    A("gob_cannon", 22, 54, 3)
    A("gob_cannon", 138, 68, 3)
    # ---- Boomtown Square: the great water tower, stalls round the edge, lamps, money changing hands
    B("ev_water_tower", 64, 58, 13)
    A("gs_stall_red", 70, 47, 5)
    A("gs_stall_teal", 92, 47, 5)
    A("gs_stall_spice", 98, 66, 5)
    A("bazaar_stall_row", 80, 72, 5)
    A("gs_lantern_post", 68, 64, 5)
    A("gs_lantern_post", 92, 56, 5)
    A("gob_claim_marker", 98, 54, 4)
    A("gob_strongbox_safe", 74, 70, 3)
    A("gob_rocket_crates", 60, 68, 3)
    # ---- the Exchange: the Mayor's counting house, the bank and the auction house (the goblins' linked one)
    B("ev_counting_house", 80, 22, 14)
    B("ev_bank", 62, 24, 10)
    B("ev_auction_house", 100, 24, 11)
    A("gob_payroll_cart", 72, 38, 3)
    A("gob_strongbox_safe", 92, 38, 3)
    A("gs_lantern_post", 62, 34, 5)
    A("gs_lantern_post", 100, 34, 5)
    # ---- Trade Row: shops, the post office, a trader's dome and the fur trader's house
    B("gob_emporium", 24, 24, 10)
    B("gob_fireworks_shop", 18, 33, 8)      # clear of the barracks' roof (14 Dec 2026: it stood in it)
    B("gob_post_office", 46, 22, 8)
    B("ev_home_trader_dome", 52, 40, 9)
    B("ev_home_fur_trader", 32, 44, 8)
    A("gs_mail_post", 48, 30, 4)
    A("gob_rocket_crates", 25, 37, 3)
    A("gs_crates", 36, 26, 3)
    # ---- Skyward: the zeppelin tower, the customs house, the racers' garage, the engineer's windmill house
    B("ev_zeppelin_tower", 136, 32, 16)
    B("gob_customs_house", 114, 26, 9)
    B("gob_racing_garage", 146, 44, 8)
    B("ev_home_engineer", 122, 44, 8)
    A("gob_cargo_crane", 106, 46, 6)
    A("gob_rail_stack", 106, 38, 3)
    # ---- the Hearth: the inn, the tavern, the workers' boarding house, the cook's stall
    B("ev_inn", 80, 90, 12)
    B("gob_tavern_shack", 64, 88, 8)
    B("ev_home_boarding", 98, 100, 8)
    B("ev_home_porch", 66, 106, 8)
    A("gs_cook_stall", 92, 106, 5)
    A("gs_lantern_post", 72, 82, 5)
    A("gs_lantern_post", 90, 82, 5)
    # ---- the Works: workshop, lab, yard, hangar, the half-built house and the boiler house between them
    B("gob_engineering_workshop", 112, 84, 10)
    B("gob_alchemy_lab", 136, 84, 9)
    B("gob_salvage_yard", 142, 104, 9)
    B("gob_shredder_hangar", 124, 110, 10)
    B("ev_home_half_built", 108, 104, 9)
    B("ev_home_boiler", 148, 96, 6)
    A("gob_boiler_tank", 128, 90, 5)
    A("gob_pipe_tangle", 120, 96, 4)
    A("gob_scrap_heap", 132, 100, 4)
    A("gob_ore_cart", 116, 100, 3)
    A("gob_ore_pile", 104, 96, 3)
    # ---- Sourdough Row: the transplants' homes, every one different, woodpiles at the doors
    B("ev_home_stacked_flats", 24, 84, 11)
    B("ev_home_round_tower", 44, 84, 9)
    B("ev_home_iron_cottage", 14, 96, 6)
    B("ev_home_log_cabin", 30, 108, 7)
    B("ev_home_stilts", 56, 92, 9)
    B("ev_home_row_of_four", 56, 104, 7)
    B("ev_home_leaning", 16, 104, 8)
    B("ev_home_greenhouse", 40, 98, 7)
    A("gob_tarp_leanto", 36, 92, 4)
    A("tm_woodpile", 28, 94, 3)
    A("tm_woodpile", 48, 96, 3)
    A("gs_lantern_post", 40, 78, 5)
    # ---- homes filling every gap off the square: the boomtown spilling outward
    B("ev_home_townhouse", 40, 64, 9)
    B("ev_home_overhang", 30, 70, 8)
    B("ev_home_tall_crooked", 120, 72, 10)
    B("ev_home_porthole", 104, 70, 8)
    B("ev_home_balcony", 56, 78, 8)
    B("ev_home_dome_hut", 54, 50, 6)
    B("ev_home_cog_shack", 104, 52, 7)
    B("ev_home_workshop", 128, 62, 7)
    B("ev_home_baron_mansion", 34, 32, 11)
    A("gob_scrap_fence", 30, 58, 4)
    A("gob_oil_drums", 128, 66, 3)


AK.install(sys.modules[__name__])
AK.dress(sys.modules[__name__], sunk=[(ANGEL, 1.7), (BANKED, -0.9)], ground=[("pressed", ("cold_lands/ground/cl_snow_trampled.png", 0.92, 0.9, (0.84, 0.94, 1.12)), ANGEL, 2.6, 0.5, True), ("sweep", ("cold_lands/ground/cl_snow_wind.png", 1.15, 0.3), SWEEPS + BANKED, 2.6, 0.4)])
