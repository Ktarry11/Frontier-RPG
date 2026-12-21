"""
Hand-built Shadowprey Village (120x100): Desolace's one town, the Darkspear fishing village on the west coast, grown big
with everyone the land threw out (claude/desolace_brief.md).

Kyle, 20 Dec 2026: Shadowprey is the town, its own map with an inn and a flight master, about 70% of Desolace's quests
come from it, and a boat runs from it down the coast to Feathermoon. In the grey it's the one lively place: stilt huts
on the shore, the drying racks and the boats, wind riders on the bluff, and a camp of people who walked in from the
waste, centaur who quit their clans and Earthborn who came through with Death Valley.

ORIENTATION FOLLOWS THE OVERWORLD. The village is on Desolace Middle's west coast: the east gate (118,50) opens onto the
Shadowprey Road (20,96), and the sea is west, where the pier runs out to the boat.

    The East Gate ......... east (112,50): the gate and the road out into the grey
    The Hut Ring .......... the middle (70,52): the market, the bank, the forge and the trainer round the fire
    The Bluff ............. north (72,20): the wind rider roost up on the rock
    The Docks ............. west (30,50): the driftwood inn, stilt houses, nets, boats, and the pier out to the
                            Feathermoon boat (8,50)
    The Walk-In Camp ...... south (64,82): the refugees' tents, the centaur and the Earthborn

THE ART is what the game already has (Kyle, 20 Dec 2026: "use existing for what we can"): the coastal set's troll stilt
huts, Pearlwatch's driftwood inn, stilt houses, lanterns and boats, Stranglethorn's troll kit, the Great Settlement's
loa totems and stalls, Grom'gol's store and forge, Orgrimmar's roost, and Kyle's DS2 for the camp.
The ground is Desolace's (tools/bake_ashenvale.py DESOLACE_SHEET) with the grey beach and Feralas' sea.

HARD CONTRACTS (world/portal_manager.py)
  portal   (118,50) <-> Desolace Middle (20,96): arrive (115,50) coming in, (23,96) going out
  portal   (8,50)   <-> Feathermoon Stronghold (116,50): the boat, arrive (12,50) coming in, (111,52) going out
  NPC ids  sp_*, ct_shadowprey, pt_sp_*, written by tools/build_shadowprey.py from NPC_POSITIONS
"""
import sys

import numpy as np

from tools import ashenvale_town_kit as AK

KEY = "shadowprey_village"
NAME = "Shadowprey Village"
DESC = ("The Darkspear's fishing village on Desolace's grey coast: stilt huts over the shingle, boats on the water, and "
        "more people than it was ever built for.")
REGION = "Kalimdor - Desolace"
W, H = 120, 100
BAKED_DIR = "assets/tiles/desolace/baked_shadowprey"
SHEET = "shadowprey_village"
EDGE = "rock"
PORTALS = {(118, 50): "Desolace Middle", (8, 50): "Feathermoon Stronghold"}
ARRIVALS = [(115, 50), (12, 50)]
START = (112, 50)
DECK_MAT = "pl_pier"


def coast_x(gy):
    gy = np.asarray(gy, float)
    return 30.0 + 2.6 * np.sin(0.12 * gy + 0.9) + 1.4 * np.sin(0.31 * gy + 2.1) - 4.0 * np.exp(-((gy - 50) / 10.0) ** 2)


def sea(gx, gy):
    """The grey sea west of the village. Extent > 0 is sea."""
    gx = np.asarray(gx, float)
    return coast_x(gy) - gx


SEA_DEEP = 5.0

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The Docks", 0, 20, 46, 62),
    ("The Hut Ring", 46, 34, 48, 34),
    ("The Bluff", 50, 4, 48, 30),
    ("The Walk-In Camp", 40, 68, 54, 30),
    ("The East Gate", 94, 34, 26, 32),
]

ROADS = {
    # the village street, east gate down into the hut ring and on to the shore
    "main":   ([(119, 50), (100, 50), (84, 52), (70, 52), (54, 52), (36, 50)], 3.4),
    # up the bluff to the roost
    "bluff":  ([(72, 46), (74, 34), (74, 22)], 2.8),
    # down to the walk-in camp
    "camp":   ([(66, 58), (64, 70), (64, 80)], 2.8),
    # the shore path along the huts
    "shore":  ([(36, 26), (38, 40), (36, 50), (38, 62), (36, 76), (38, 88)], 2.6),
    # lanes off the ring to the bank and the forge, and the inn's yard
    "bank":   ([(78, 50), (84, 44)], 2.0),
    "forge":  ([(84, 54), (92, 58)], 2.0),
}
STREAMS = {}
#: the village's spring, up behind the hut ring
POOLS = [(88, 38, 4, 3, 9.0)]
#: the pier and the jetties (x0, x1, y0, y1)
DECKS = [
    (6, 36, 48, 52),        # the main pier, out to the Feathermoon boat
    (16, 30, 30, 33),       # the north jetty, the fishing boats (ends at the shingle)
    (18, 30, 68, 71),       # the south jetty
]
PLAZA = (70, 52, 9, 6)
#: the stony plaza round the fire, and the inn's yard
PAVED_PATCHES = [(70, 52, 10, 7), (50, 60, 6, 4)]
CLEARINGS = [(70, 52, 26, 16), (74, 22, 18, 12), (64, 82, 24, 14), (40, 50, 14, 32), (108, 50, 12, 10),
             (88, 40, 10, 7),
             (98, 64, 10, 8),           # the forge yard
             (14, 50, 26, 54)]          # the shore and the sea: the whole west side stays open water and shingle
GAPS = [(116, 50, 5, 5)]
ROCKS = [(56, 30, 5, 4), (96, 70, 6, 4)]
CLEARING_GRASS = False
EXTRA_PATCHES = {"satyr": [(64, 82, 14, 8, 1.0), (72, 20, 10, 6, 0.8), (98, 64, 6, 4, 0.9)],
                 "burned": [(70, 52, 3, 2, 0.6)],
                 # yellow grass between the huts and up on the bluff, so the village reads as lived in
                 "grass": [(50, 44, 6, 4, 0.9), (90, 46, 6, 4, 0.9), (86, 30, 8, 5, 0.9), (62, 22, 6, 4, 0.8),
                           (84, 72, 6, 4, 0.9), (44, 80, 5, 4, 0.8), (104, 48, 5, 4, 0.8)]}

NPC_POSITIONS = {
    # ---- the Hut Ring
    "sp_innkeeper":     (52, 66),     # the driftwood inn
    "sp_banker":        (80, 44),     # MerchantTusk
    "ct_shadowprey":    (78, 58),     # the class trainer
    "sp_general":       (58, 44),     # the general store
    "sp_smith":         (94, 64),     # the forge
    "sp_headman":       (70, 46),     # the village's headman
    "sp_crier":         (72, 58),     # the crier
    # ---- the Bluff
    "sp_flightmaster":  (80, 18),     # the roost
    "sp_wind_rider":    (66, 22),     # a wind rider back from the south
    # ---- the Docks
    "sp_dockmaster":    (14, 48),     # the boat to Feathermoon
    "sp_net_mender":    (40, 34),     # a fisher mending nets
    "pt_sp_fish":       (42, 62),     # cooking and fishing
    # ---- the Walk-In Camp
    "sp_ranger":        (56, 80),     # an Earthborn park ranger out of Death Valley
    "sp_prospector":    (72, 86),     # an Earthborn borax miner
    "sp_ghost_walker":  (62, 90),     # a Ghost Walker reading the trail
    "pt_sp_herbs":      (50, 74),     # herbalism and alchemy
    "pt_sp_hide":       (78, 76),     # skinning and leatherworking
    # ---- trainers by trade, round the ring
    "pt_sp_works":      (94, 50),     # mining and blacksmithing
    "pt_sp_cloth":      (52, 50),     # tailoring and enchanting
    "pt_sp_wood":       (84, 64),     # woodcutting and woodworking
    # ---- the gate
    "sp_gate_guard":    (110, 44),    # a gate guard
    # ---- four more for Desolace's quests (Kyle: givers spread round town, never clumped)
    "sp_walkin_keeper": (84, 88),     # the Walk-In Camp: a tauren who keeps the list of everyone who walks in
    "sp_shadow_hunter": (89, 26),     # the Bluff: a Darkspear shadow hunter watching the south
    "sp_legionnaire":   (102, 62),    # the East Gate: Orgrimmar's legionnaire, counting demons
    "sp_salvager":      (38, 76),     # the Docks: a goblin who strips the wrecks
}
CHESTS = []


def dress(L):
    """Kyle, 20 Dec 2026: "Make shadow prey nice. I love that town". A real fishing village, busy and warm against
    the grey: the inn built out of a wreck on the shore, stilt huts of three kinds, a market round the fire, lanterns
    down the pier, boats everywhere, drums and loa totems, and the walk-in camp tucked behind."""
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the East Gate: the troll gate with its torches, a lookout platform, the road's first lantern
    A("ent_town_troll_gate", 113, 54, 9, solid=False, road_ok=True)
    B("stv_troll_platform", 104, 42, 9)
    A("stv_troll_spear_rack", 108, 60, 4)
    A("troll_war_banner", 100, 58, 5)
    A("moj_lantern_pole", 98, 46, 5)
    # ---- the Hut Ring: the fire, the market, the bank and the forge, totems at the ring's corners
    A("troll_cookfire", 70, 52, 3)
    A("stv_troll_hand_drums", 74, 48, 3)
    A("gs_loa_totem", 62, 46, 6)
    A("gs_loa_totem", 80, 46, 6)
    B("gs_stall_masks", 64, 40, 5)
    B("dh_stall_fish", 76, 62, 5)
    B("gs_cook_stall", 66, 62, 5)
    B("gg_supply_store", 54, 40, 8)
    B("orc_bank", 84, 38, 9)
    B("gg_forge", 100, 66, 8)
    A("mailbox_troll", 62, 58, 4)
    A("stv_troll_baskets", 58, 62, 3)
    A("stv_troll_charms", 86, 52, 4)
    A("moj_lantern_pole", 66, 56, 5)
    A("moj_lantern_pole", 78, 56, 5)
    # ---- homes round the ring, three kinds of stilt hut
    A("troll_stilt_hut", 44, 47, 8)
    A("stv_troll_hut", 92, 48, 8)
    A("pw_troll_tide_hut", 86, 76, 7)
    A("troll_stilt_hut", 96, 34, 7)
    # ---- the Bluff: the roost, a signal fire and a banner over the sea
    B("orc_wyvern_roost", 78, 14, 11)
    A("troll_war_banner", 66, 16, 5)
    A("signal_tower", 90, 22, 8)
    A("stv_troll_brazier", 70, 26, 4)
    # ---- the Docks: the inn built out of a wreck on the shore, stilt houses over the shingle, the market's fish
    B("pw_driftwood_inn", 46, 64, 11)
    A("pw_stilt_house", 40, 30, 8)
    A("pw_stilt_house_large", 42, 86, 9)
    A("pw_tide_totem", 36, 56, 6)
    A("pw_drying_net", 44, 40, 4)
    A("stv_fish_net", 42, 74, 4)
    A("fish_drying_rack", 38, 46, 4)
    A("stv_lobster_pots", 38, 66, 3)
    A("pw_palm", 34, 22, 9)
    A("pw_palm", 32, 80, 8)
    A("pw_palm", 30, 90, 7)
    A("driftwood_pile", 36, 36, 3)
    # the pier: a signboard at its head, lanterns down its length, the boat at the end
    V("pw_float_lantern", 26, 49, 4)
    V("pw_float_lantern", 16, 49, 4)
    V("pw_float_lantern", 8, 49, 4)
    V("stv_dock_signboard", 32, 48, 4)
    V("fish_crates_traps", 22, 51, 3)
    V("stv_rope_coil", 14, 52, 2)
    V("mooring_posts", 6, 54, 3)
    V("boat_troll", 5, 58, 6)
    # the jetties and the boats tied up at them
    V("pw_outrigger", 22, 36, 3)
    V("outrigger_canoe", 26, 74, 3)
    V("pw_lepa_boat", 16, 76, 4)
    V("stv_rowboat", 14, 36, 3)
    V("pw_float_lantern", 30, 30, 4)
    V("pw_float_lantern", 30, 68, 4)
    # ---- the Walk-In Camp: the refugees' tents, the Unclaimed's tent, the Earthborn's camp round its own fire
    A("ds_unclaimed_tent", 54, 86, 6)
    A("sn_hide_tent", 68, 92, 5)
    A("sn_hide_tent", 80, 84, 5)
    A("sn_cook_fire", 64, 84, 3)
    A("ds_water_trough", 60, 76, 3)
    A("ds_jars_baskets", 74, 78, 3)
    A("ds_spirit_cairn", 64, 94, 4)
    A("sn_drying_rack", 48, 80, 4)
    A("ds_desert_gold", 70, 74, 2)
    # ---- the rim: dead mesquite and stones along the rock
    L.edge_canopy(8901, names=(("ds_dead_mesquite", 7), ("ds_creosote", 4), ("asp_boulder", 3)),
                  spacing=6.0, prob=0.3)


AK.install(sys.modules[__name__])
