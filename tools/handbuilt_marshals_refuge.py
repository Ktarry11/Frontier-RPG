"""
Hand-built Marshal's Refuge (112x94): Un'Goro Crater's one town (docs/ungoro_brief.md).

Kyle, 21 Dec 2026: "Marshal's Refuge, grown up". The explorers' camp in under the crater's north wall was a cave and a
few tents. Then a piece of Montana landed outside with everything still alive on it, and people came: Earth's
palaeontologists, Azeroth's hunters, goblins who can smell a business, and nobody who's gone home since.

ORIENTATION FOLLOWS THE OVERWORLD. The Refuge is on the Lakkari Basin's north rim: its gate is south (56,90), and the
cliff is all round the north.

    The Gate ............. south (56,84): the stone gatehouse and its towers
    The Green ............ the middle (56,54): the fire, the well, the board and the long table, shops round it
    The Bone Yard ........ the west (24,50): the bone sheds, where the arguments happen
    The Workings ......... the east (90,52): forge, engineers, tanner, smokehouse
    The Ledge ............ the north (56,18): the roost and the schoolhouse, up on the rock shelf
    The Old Cave ......... the north-west (24,20): where the Marshals lived when it was six of them

THE ART is what the game already has (Kyle: "Use old art and props first"): the player's town's timber set, the dig's
scaffolds and carts, Desolace's kodo bones standing in for bigger ones.

HARD CONTRACTS (world/portal_manager.py)
  portal   (56,90) <-> The Lakkari Basin (96,12): arrive (56,86) coming in, (96,17) going out
  NPC ids  rfg_*, ct_marshals_refuge, pt_rfg_*, written by tools/build_marshals_refuge.py from NPC_POSITIONS
"""
import sys

from tools import ashenvale_town_kit as AK

KEY = "marshals_refuge"
NAME = "Marshal's Refuge"
DESC = ("The explorers' camp under the crater's north wall, and it isn't a camp any more. Everybody here is arguing "
        "about dinosaurs, and most of them have been bitten by one.")
REGION = "Kalimdor - Un'Goro Crater"
W, H = 112, 94
BAKED_DIR = "assets/tiles/ungoro/baked_refuge"
SHEET = "marshals_refuge"
EDGE = "rock"
PORTALS = {(56, 90): "The Lakkari Basin"}
ARRIVALS = [(56, 86)]
START = (56, 86)

SUBZONES = [   # for the townsfolk: spread across every district (the town rule)
    ("The Green", 38, 40, 36, 30),
    ("The Bone Yard", 6, 34, 32, 36),
    ("The Workings", 74, 34, 32, 36),
    ("The Ledge", 40, 6, 40, 32),
    ("The Old Cave", 8, 8, 32, 26),
    ("The Gate", 40, 70, 34, 22),
]
ROADS = {
    "main":  ([(56, 91), (56, 78), (56, 66), (56, 54)], 3.4),
    "west":  ([(56, 54), (42, 54), (26, 52)], 2.8),
    "east":  ([(56, 54), (72, 54), (92, 52)], 2.8),
    "ledge": ([(56, 54), (58, 40), (58, 24)], 2.8),
    "cave":  ([(26, 52), (24, 38), (24, 24)], 2.4),
    "loop":  ([(92, 52), (88, 34), (72, 24), (58, 24)], 2.2),
}
STREAMS = {}
POOLS = [(38, 30, 4, 3, 9.0)]              # the spring under the wall
DECKS = []
PLAZA = (56, 54, 9, 7)
PAVED_PATCHES = [(56, 54, 10, 8), (58, 22, 7, 4)]
CLEARINGS = [(56, 54, 24, 18), (24, 52, 18, 18), (90, 52, 18, 18), (58, 22, 24, 13), (24, 22, 14, 11), (56, 80, 18, 13),
             (86, 34, 12, 9)]
GAPS = [(56, 88, 5, 5)]
ROCKS = [(42, 76, 4, 3), (40, 40, 4, 3), (74, 40, 4, 3)]
CLEARING_GRASS = True
EXTRA_PATCHES = {"satyr": [(24, 52, 14, 11, 1.0), (92, 54, 11, 9, 0.9), (24, 22, 8, 6, 0.9)],
                 "burned": [(56, 52, 2, 2, 0.6)]}

NPC_POSITIONS = {
    # ---- the Green
    "rfg_williden":       (56, 44),    # Williden Marshal, who runs it because nobody else will
    "rfg_innkeeper":      (44, 64),    # the inn
    "rfg_banker":         (70, 64),    # MerchantTusk
    "rfg_general":        (68, 46),    # the general store
    "ct_marshals_refuge": (46, 48),   # the class trainer
    "rfg_cook":           (62, 60),    # cooking and fishing, at the long table
    # ---- the Bone Yard
    "rfg_ferrante":       (20, 48),    # Earth: runs the digs
    "rfg_halvard":        (30, 58),    # Earth: the herd counter
    "rfg_priddy":         (14, 58),    # Earth: the bone preparator
    "rfg_spraggle":       (32, 44),    # Spraggle Frock, gnome
    "pt_rfg_herbs":       (38, 66),    # herbalism and alchemy
    # ---- the Workings
    "rfg_smith":          (88, 46),
    "pt_rfg_works":       (96, 48),    # mining and blacksmithing
    "pt_rfg_hide":        (90, 63),    # skinning and leatherworking
    "pt_rfg_cloth":       (78, 50),    # tailoring and enchanting
    "pt_rfg_wood":        (100, 58),   # woodcutting and woodworking
    "rfg_tinker":         (94, 64),    # a goblin who buys tar
    # ---- the Ledge
    "rfg_flightmaster":   (64, 18),
    "rfg_teacher":        (48, 22),    # the schoolteacher
    "rfg_lookout":        (74, 28),    # who watches for the big ones
    # ---- the Old Cave
    "rfg_karna":          (20, 26),    # Karna Marshal
    "rfg_pylon_reader":   (30, 18),    # a dwarf who reads the pylons
    # ---- the Gate
    "rfg_torwa":          (64, 78),    # Torwa Pathfinder
    "rfg_gate_guard":     (47, 82),
}
CHESTS = []
LIFT = (1.06, 1.22)


def dress(L):
    A, B, F = L.p, L.b, L.f
    # ---- the Gate
    B("tb_gatehouse", 56, 88, 11, solid=False, road_ok=True)
    B("tb_watchtower", 44, 84, 9)
    B("tb_watchtower", 70, 84, 9)
    A("moj_lantern_pole", 50, 76, 5)
    # ---- the Green: the fire, the well, the long table, the inn and the shops
    A("tl_shared_fire", 56, 52, 4)
    B("moj_well", 48, 56, 4)
    B("dw_mess_table", 64, 57, 4)
    B("cb_board_field", 52, 62, 4)
    B("tb_home_timber_4", 40, 60, 11)
    B("tb_house", 74, 44, 9)
    B("bank_human", 74, 62, 9)
    B("tyr_town_hall", 56, 40, 10)
    B("tb_schoolhouse", 44, 20, 9)
    A("moj_lantern_pole", 62, 46, 5)
    A("moj_lantern_pole", 48, 44, 5)
    # ---- the Bone Yard: sheds, scaffolds, and bones laid out in the order they go
    B("tb_workshop", 14, 46, 8)
    B("ek_command_tent", 28, 40, 7)
    B("dw_canvas_tent", 12, 64, 6)
    A("az_dig_scaffold", 22, 64, 6)
    A("az_relic_crate", 10, 54, 3)
    A("ds_kodo_ribcage", 24, 56, 6)
    A("ds_kodo_spine", 30, 64, 4)
    A("sn_rib_bones", 18, 60, 4)
    A("ds_kodo_skull_giant", 20, 53, 4)
    B("tb_herb_garden", 34, 72, 8)
    # ---- the Workings
    B("tb_engineer_shop", 102, 46, 10)
    B("gg_forge", 86, 40, 7)
    B("tb_tannery", 82, 68, 8)
    B("tb_smokehouse", 92, 72, 8)
    B("tb_cabin", 102, 66, 8)
    A("az_dig_cart", 94, 56, 3)
    # ---- the Ledge
    B("mg_flight_roost", 66, 14, 10)
    B("tb_home_timber_1", 82, 24, 8)
    B("tb_hunting_lodge", 90, 32, 8)
    B("tb_watchtower", 76, 22, 9)
    # ---- the Old Cave: where it started
    A("ent_root_cave", 24, 16, 9)
    B("generic_tent_b", 14, 24, 5)
    B("tb_home_timber_3", 32, 30, 8)
    A("sk_crystal_blue", 34, 16, 4)
    # ---- jungle round the edges and in the corners
    for (n, x, y, h) in (("stv_tree_fern", 40, 34, 6), ("stv_palm_young", 76, 74, 7), ("stv_tree_fern", 12, 38, 6),
                         ("stv_palm_young", 100, 38, 7), ("stv_elephant_ear", 46, 70, 3), ("stv_elephant_ear", 66, 72, 3),
                         ("stv_bamboo", 38, 48, 5), ("stv_banana_clump", 80, 56, 5), ("stv_hibiscus", 60, 48, 2),
                         ("stv_bromeliad", 50, 60, 2), ("stv_fern_clump", 34, 26, 3), ("stv_fern_clump", 68, 30, 3)):
        A(n, x, y, h)
    L.edge_canopy(8301, names=(("stv_tree_vined", 11), ("stv_tree_buttress", 10), ("stv_tree_fern", 7)),
                  spacing=7.0, prob=0.4)


AK.install(sys.modules[__name__])
