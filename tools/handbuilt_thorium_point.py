"""
Hand-built Thorium Point (140x110): the Searing Gorge's one town, the Thorium Brotherhood's camp on the rim above the
Seam, between the Gorge Rim and the Cauldron (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: towns are their own maps ("i want seperate maps bro"). Thorium Point is neutral and the Thorium
Brotherhood's home: Dark Iron dwarves who broke with Ragnaros, led by Thane Hagra Coalbeard, working beside a crew of
Earthborn geothermal engineers from Iceland under Dr. Sigrun Hallsdottir. The Horde keeps a wind rider roost here
because Kargath's riders need somewhere to land between the Badlands and the Steppes.

ORIENTATION FOLLOWS THE OVERWORLD. Thorium Point sits at the Gorge Rim's south edge: the north gate (70,2) opens onto the
Thorium Road (60,168), and the south gate (70,108) goes down into the Cauldron.

    The North Gate ........ north (70,10): the gate up to the rim
    The Forge Terrace ..... north-west (34,28): the Brotherhood's hall, smithy and blast furnace
    The Drill Camp ........ north-east (108,30): the Icelandic crew's rigs, boilers and pipes
    The Market Ledge ...... the middle (70,56): the inn, the bank, the shops and the trainer
    The Overlook .......... east (116,72): the watchtower over the Seam, the wind rider roost (the flight path)
    The Quartermaster's ... west (28,70): the Brotherhood's quartermaster and armoury
    The Cauldron Gate ..... south (70,96): the gate down into the Cauldron

THE ART is what the game already has: the Dark Iron set (di_*), the goblin kit's pipes and boilers, Stonetalon's
fumaroles, the orc roost, and the Gorge's own ground (tools/bake_ashenvale.py GORGE_SHEET). The town falls away to rock
on every side (EDGE = "rock"): it's a shelf on the rim, not a clearing in a wood.

HARD CONTRACTS (world/portal_manager.py)
  portal   (70,2)    <-> The Gorge Rim (60,168): arrive (70,5) coming in, (60,165) going out
  portal   (70,108)  <-> The Cauldron's north road, when that map goes in
  NPC ids  tp_*, ct_thorium_point, pt_tp_*, written by tools/build_thorium_point.py from NPC_POSITIONS

THE ANVIL (redrawn 23 Dec 2026). What you'd tell a friend: the Brotherhood cut the whole place in the shape of an anvil. It took them two years, horn and
heel and waist, with a road down the middle where the hammer would land. Ask one of them why and he'll look at you as if you'd asked why a door's
the shape of a door.
"""
import math
import sys

from tools import ashenvale_town_kit as AK
from tools.zone_shapes import Shapes

KEY = "thorium_point"
NAME = "Thorium Point"
DESC = ("A Dark Iron camp on a shelf of black rock over the Searing Gorge, run by dwarves who walked away from the "
        "Firelord, with an Icelandic drilling crew sharing their forge and steam coming up through every crack.")
REGION = "Eastern Kingdoms - The Searing Gorge"
W, H = 140, 110
BAKED_DIR = "assets/tiles/searing_gorge/baked_thorium_point"
SHEET = "thorium_point"
EDGE = "rock"
PORTALS = {(70, 2): "The Gorge Rim", (70, 108): "The Cauldron"}
ARRIVALS = [(70, 5), (70, 105)]
START = (70, 8)
DECK_MAT = "pl_horde"

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The North Gate", 56, 0, 30, 18),
    ("The Forge Terrace", 12, 14, 46, 30),
    ("The Drill Camp", 86, 14, 44, 32),
    ("The Market Ledge", 46, 40, 48, 30),
    ("The Overlook", 98, 56, 38, 30),
    ("The Quartermaster's Yard", 8, 56, 40, 30),
    ("The Cauldron Gate", 54, 84, 32, 26),
]

ROADS = {
    # the main street, north gate down through the market to the Cauldron gate
    "main":     ([(70, 1), (70, 20), (70, 40), (70, 56), (70, 76), (70, 109)], 3.6),
    # west onto the forge terrace
    "forge":    ([(70, 30), (52, 28), (36, 28)], 3.0),
    # east to the drill camp
    "drill":    ([(70, 30), (90, 30), (106, 30)], 3.0),
    # out to the overlook
    "overlook": ([(70, 60), (94, 66), (114, 72)], 2.8),
    # to the quartermaster's yard
    "yard":     ([(70, 62), (48, 68), (30, 70)], 2.8),
}
STREAMS = {}
#: a hot spring in the drill camp the crew bathes in, and the forge's quench pool
POOLS = [(118, 40, 5, 3, 9.0), (24, 36, 3, 2, 9.0)]
DECKS = []
PLAZA = (70, 56, 12, 8)
PAVED_PATCHES = [(70, 56, 13, 8), (34, 28, 12, 7), (116, 72, 8, 5)]
#: the shelf (everything outside is rock)
CLEARINGS = [(70, 12, 12, 14), (70, 56, 26, 18), (34, 28, 22, 14), (108, 32, 22, 14), (116, 72, 18, 12),
             (28, 70, 18, 12), (70, 94, 14, 14)]
GAPS = [(70, 4, 5, 5), (70, 104, 5, 5)]
ROCKS = []
CLEARING_GRASS = False
EXTRA_PATCHES = {"satyr": [(108, 32, 14, 8, 1.2), (70, 94, 8, 6, 0.8)], "burned": [(34, 28, 8, 5, 0.9)],
                 "bell": [(28, 70, 10, 6, 0.7)]}

# ---- the anvil: the face along the top with the horn to the west, the waist, and the foot
S = Shapes(W, H, 407)
LAND = S.poly([(58, -6), (82, -6), (82, 8), (136, 8), (136, 46), (108, 47), (99, 52), (97, 58), (101, 61), (134, 62), (135, 86), (92, 87), (86, 91), (85, 116), (55, 116), (54, 91), (48, 87), (8, 86), (9, 61),
               (40, 61), (45, 58), (43, 51), (36, 45), (18, 42), (7, 33), (2, 23), (9, 14), (24, 8), (58, 8)], 0.45, smooth=False, seed=1)
FACE = (S.rect(40, 24, 134, 33, 0.3, seed=2) - S.rect(64, 20, 76, 40)) & LAND.grow(-2)

NPC_POSITIONS = {
    # ---- the Forge Terrace
    "tp_thane":          (34, 34),    # Thane Hagra Coalbeard, who leads the Brotherhood
    "tp_forgemaster":    (46, 24),    # the Brotherhood's forge-master
    "tp_deserter":       (24, 26),    # a Dark Iron who walked out of the Cauldron last month
    # ---- the Drill Camp
    "tp_sigrun":         (104, 36),   # Dr. Sigrun Hallsdottir, the geothermal crew's chief
    "tp_driller":        (116, 26),   # a drill hand
    "tp_volcanologist":  (96, 24),    # the crew's volcanologist
    # ---- the Market Ledge
    "tp_innkeeper":      (60, 62),    # the Quench Pool inn
    "tp_banker":         (84, 48),    # MerchantTusk
    "ct_thorium_point":  (78, 62),    # the class trainer
    "tp_general":        (60, 46),    # the general store
    "tp_crier":          (70, 48),    # the town crier
    # ---- the Overlook
    "tp_flightmaster":   (122, 68),   # the wind rider roost: the flight path
    "tp_lookout":        (110, 78),   # the Seam's lookout
    # ---- the Quartermaster's Yard
    "tp_quartermaster":  (26, 64),    # the Brotherhood's quartermaster (the rep shelf and the tabard)
    "tp_armourer":       (34, 76),    # the Brotherhood's armourer
    # ---- trainers by trade
    "pt_tp_works":       (53, 33),    # mining and blacksmithing
    "pt_tp_herbs":       (84, 70),    # herbalism and alchemy
    "pt_tp_hide":        (88, 60),    # skinning and leatherworking
    "pt_tp_cloth":       (52, 56),    # tailoring and enchanting
    "pt_tp_fish":        (119, 44),   # cooking and fishing (the hot spring)
    "pt_tp_wood":        (58, 71),    # woodcutting and woodworking
    # ---- the gates
    "tp_north_guard":    (64, 10),    # a gate guard
    "tp_south_guard":    (76, 92),    # a gate guard
}
CHESTS = []


def dress(L):
    A, B, F, V = L.p, L.b, L.f, L.v
    # ---- the gates: the Dark Iron town gate north, a lava-gate south
    A("ent_town_dark_iron_gate", 70, 12, 10, solid=False, road_ok=True)
    A("ent_volcanic_fissure", 70, 102, 7, solid=False, road_ok=True)
    B("di_watchtower", 58, 16, 10)
    B("di_watchtower", 82, 16, 10)
    # ---- the Forge Terrace: the hall, the smithy, the blast furnace, the anvils
    B("di_great_hall", 32, 22, 13)
    B("di_smithy", 48, 18, 9)
    B("di_blast_furnace", 18, 32, 10)
    B("di_forge_anvil", 42, 34, 3)
    B("di_bellows", 22, 22, 4)
    B("di_brazier", 28, 36, 3)
    # ---- the Drill Camp: boilers, pipes, the crew's huts, the drill rig over a vent
    B("di_boiler_works", 114, 20, 10)
    B("di_steam_pipes", 96, 34, 5)
    B("wm_drill_rig", 124, 30, 9)
    B("sg_turf_house", 104, 22, 6)                 # the Icelanders' turf houses (SG4)
    B("sg_turf_house", 92, 24, 6)
    A("sg_wellhead", 112, 42, 4)                   # the capped well by the vent
    A("st_fumarole", 112, 36, 4)
    A("rf_tool_rack", 100, 28, 3)
    A("rf_supply_crates", 118, 34, 3)
    # ---- the Market Ledge: the inn, the bank, the shop
    B("di_inn", 56, 66, 11)
    B("di_vault", 86, 44, 9)
    B("di_shop", 58, 44, 9)
    A("mailbox_orc", 66, 62, 3)
    B("di_brazier", 76, 52, 3)
    # ---- the Overlook: the roost and the watchtower over the Seam
    B("orc_wyvern_roost", 126, 70, 11)
    B("di_watchtower", 108, 82, 11)
    # ---- the Quartermaster's Yard: the armoury, the crates, the Brotherhood's banner stone
    B("di_barracks", 20, 62, 9)
    B("di_rune_obelisk", 38, 64, 6)
    A("bbc_weapon_rack", 30, 80, 3)
    A("rf_supply_crates", 18, 76, 3)
    # ---- the Cauldron gate: slag heaps, a cage the Brotherhood keeps open
    B("di_slag_heap", 60, 96, 4)
    B("di_cage", 82, 98, 4)
    # ---- the rim of the shelf: obsidian and moss boulders along the edge
    L.edge_canopy(8901, names=(("st_obsidian_boulder", 4), ("st_moss_boulder", 4), ("st_cinder_cone", 6)),
                  spacing=5.0, prob=0.35)


AK.install(sys.modules[__name__])
AK.dress(sys.modules[__name__], sunk=[(FACE, -0.5)], rock_h=3.2,
         ground=[("ash", ("stonetalon/materials/st_ash_plain.png", 0.95, 0.6), LAND.grow(-4), 1.1, 5.0), ("face", ("sky/ground/ab_iron_plates.png", 1.05, 0.7), FACE, 2.6, 0.8), ("scale", ("stonetalon/materials/st_ash_gully.png", 0.75), LAND - LAND.grow(-2.6), 1.6, 1.4)])
