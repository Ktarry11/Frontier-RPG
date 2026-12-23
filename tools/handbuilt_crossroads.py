"""
Hand-built Crossroads (70x70): the Barrens' roadside trade hub.

TOWN ARCHETYPE: PLUS-SHAPED AVENUE TOWN.  Two broad roads cross at a paved round plaza that holds the
iconic Crossroads watchtower.  The south avenue runs in from the portal gate; the north avenue ends at
the Town Hall steps (Sergra Darkthorn); the west and east avenues end at barred caravan gatehouses
(the roads Central Barrens' trade routes arrive on).  Four quarters: NW garrison + stables, NE market
+ depot, SW inn + smithy + fletcher, SE alchemist, well and the orc-and-goblin camp.  (Razor Hill is a
walled hilltop with a single spine; Orgrimmar is a capital - this one is an open cross.)

Same recipe as Razor Hill / Central Barrens (claude/zone_perfection_playbook.md): this module owns the
tile data + landform fields; tools/bake_barrens_towns.py paints from the same fields.

HARD CONTRACTS (world/portal_manager.py)
  portal   (35,65) -> Central Barrens (150,150);  arrival (35,63)
  NPC ids  referenced by data/quests/*.json; positions below are written back by tools/sync_barrens_town_npcs.py

THE WHEEL (redrawn 23 Dec 2026). What you'd tell a friend: there's a cart wheel lying in the grass, sixty paces across, and the town's
built between the spokes. It came down flat the night of the Integration with a noise they heard in Ratchet. Nobody's seen the cart. The
caravans were already meeting here, and a wheel's a wheel, so they put the watchtower on the hub and got on with it.
"""
import sys

import math

import numpy as np

from tools.zone_shapes import Shapes, kit_zone
from tools import town_kit as K
from tools.handbuilt_central_barrens import _wob

KEY = "crossroads"
NAME = "Crossroads"
DESC = "The Crossroads. Every road in the Barrens meets here."
REGION = "The Barrens"
W, H = 70, 70
BAKED_DIR = "assets/tiles/crossroads/baked"
PORTALS = {(35, 65): "Central Barrens"}
ARRIVALS = [(35, 63)]
START = (35, 62)

ROADS = {
    "south": ([(35, 66), (35, 60), (35, 52), (35, 43)], 3.8),
    "north": ([(35, 27), (35, 22), (35, 17)], 3.8),
    "west":  ([(7, 35), (14, 35), (22, 34.6), (28, 35)], 3.8),
    "east":  ([(42, 35), (48, 35.4), (56, 35), (63, 35)], 3.8),
    "nw":    ([(31, 29), (26, 25), (19, 22)], 2.2),
    "ne":    ([(39, 29), (45, 25), (52, 22)], 2.2),
    "sw":    ([(31, 41), (26, 46), (20, 49)], 2.2),
    "se":    ([(39, 41), (45, 46), (52, 49)], 2.2),
}
PLAZA = (35, 35, 8.2, 6.8)         # paved round plaza (cx, cy, rx, ry)

_RS = K.RoadSet(ROADS)
road_dist = _RS.dist


def paved(gx, gy):
    cx, cy, rx, ry = PLAZA
    r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
    return (1 - r) * min(rx, ry)


def cliff_field(gx, gy):
    """>0 inside rock.  A superellipse clearing with a wobbly rim; roads keep a clear corridor."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    p = 3.4
    sq = (np.abs(gx - 35.0) / 31.5) ** p + (np.abs(gy - 35.0) / 30.5) ** p
    inside = (1.0 - sq ** (1 / p)) * 15.0
    inside = np.maximum(inside, road_dist(gx, gy) + 2.0)
    inside = inside + 1.0 * _wob(gx, gy)
    return -inside


def fields(gx, gy):
    gx = np.asarray(gx, float)
    return dict(cliff=cliff_field(gx, gy), shallow=np.full(gx.shape, -99.0), deep=np.full(gx.shape, -99.0),
                deck=np.full(gx.shape, -9.0))


def tile_kind(gx, gy):
    return K.kind_from_fields(fields(gx, gy), np.shape(gx))


# ---- the wheel (paint: you walk over it, and it's half sunk in the ground)
S = Shapes(W, H, 401)
_at = lambda r, a: (35 + r * math.cos(math.radians(a)), 35 + r * math.sin(math.radians(a)))                 # noqa: E731
_GONE = S.poly([_at(20, -62), _at(38, -66), _at(38, -30), _at(21, -34)], 0.8, seed=7)                         # the piece that broke out of it
RIM = S.ring(35, 35, 26.5, 3.6, 0.35, seed=2) - _GONE + S.poly([_at(29.5, -50), _at(33, -48), _at(32.5, -36), _at(29.5, -37)], 0.4, seed=8)
TYRE = S.ring(35, 35, 28.9, 0.9, 0.2, seed=3) - _GONE
SPOKES = S.many([S.stroke([_at(7.5, a), _at(25.5, a)], [2.6, 2.0], 0.18, smooth=False, seed=4 + i % 5) for i, a in enumerate(range(22, 382, 45))])
HUB = S.ring(35, 35, 7.2, 2.8, 0.3, seed=5)
kit_zone(globals(), sunk=[(RIM, -1.0), (SPOKES, -0.9), (HUB, -1.1), (_GONE - RIM, 0.5)],
         ground=[("wood", ("azshara/ground/az_plank_walk.png", 0.84, 1.0), RIM + SPOKES + HUB, 5.0, 0.3, True), ("tyre", ("sky/ground/ab_iron_plates.png", 0.9, 0.7), TYRE, 5.2, 0.2, True),
                 ("scar", ("mulgore/ground/mu_burial_earth.png", 0.85), _GONE - RIM, 1.5, 1.4)])


# ---- painter config (read by tools/bake_barrens_towns.py) ----------------------------------------
WATER = None
BASE = {"cracked": 0.55, "sparse": 0.45, "hard": 0.35}          # material -> weight of its noise patches
PAINT = {                                                       # material -> [(cx, cy, rx, ry, strength)]
    "camp":  [(35, 35, 9.5, 8.0, 1.0), (35, 16, 12, 5, 0.8), (22, 48, 6, 4, 0.7), (56, 50, 8, 5, 0.7),
              (12, 28, 7, 5, 0.7), (50, 24, 8, 5, 0.6)],
    "hard":  [(35, 35, 7.0, 5.8, 1.0), (50, 28, 8, 5, 0.7), (35, 12, 10, 4, 0.7)],
    "dust":  [(10, 55, 10, 6, 0.6), (60, 12, 8, 6, 0.6)],
    "bone":  [(58, 58, 5, 4, 0.5)],
    "thorn": [(8, 10, 8, 6, 0.6), (62, 62, 7, 5, 0.6)],
    "tall":  [(55, 60, 7, 4, 0.5)],
}

# ---- NPC spots -----------------------------------------------------------------------------------
NPC_POSITIONS = {
    "crossroads_sergra": (35, 19),               # Town Hall steps
    "crossroads_guard_1": (31, 61),              # south gate
    "crossroads_caravan_guard": (21, 26),        # guard post
    "crossroads_quartermaster": (53, 21),        # supply depot
    "crossroads_runner": (40, 32),               # plaza
    "crossroads_bounty_reader": (30, 34),        # plaza notice-post
    "crossroads_retired_warrior": (24, 51),      # outside the inn
    "crossroads_goblin_peddler": (56, 32),       # bazaar
    "crossroads_beltelf_envoy": (47, 40),
    "crossroads_human_traveler": (30, 55),
    "crossroads_child": (39, 43),
    "crossroads_traveler": (47, 53),
    # vendors
    "crossroads_provisioner": (57, 38),
    "crossroads_alchemist": (55, 47),
    "crossroads_general_goods": (50, 28),
    "crossroads_weaponsmith": (14, 44),
    "crossroads_stablemaster": (13, 31),
    "crossroads_fletcher": (17, 54),
}
FORGE = (11, 46)
EXTRA_NPC_XY = [FORGE]
CHESTS = [(8, 60), (58, 9), (64, 56), (6, 12)]


def dress(L):
    P, B, D = L.prop, L.bld, L.dp
    # ---- south gate: palisade gatehouse over the approach, tusk gate, tauren totems
    B("orc_great_gatehouse", 35, 59, 7, solid=False, road_ok=True, nudge=0)
    B("orc_wall_tower", 27, 59, 8, nudge=1)
    B("orc_wall_tower", 43, 59, 8, nudge=1)
    P("br_signpost", 38, 62, 5)
    P("br_caravan_wagon", 28, 63, 4)
    P("br_hitching_trough", 42, 63, 3)
    for x in (22, 25, 45, 48):
        D("vot_palisade", x, 60, 3, solid=True, nudge=1)
    # ---- west and east gatehouses: the trade roads arrive here, gates barred (the zone's only exit is south)
    B("orc_great_gatehouse", 7, 39, 7, solid=True, road_ok=True, allow_overlap=True, nudge=0)
    B("orc_great_gatehouse", 63, 39, 7, solid=True, road_ok=True, allow_overlap=True, nudge=0)
    P("br_signpost", 13, 38, 5)
    P("br_signpost", 57, 38, 5)
    # ---- the iconic Crossroads watchtower, centre of the plaza
    P("br_crossroads_watchtower", 35, 36, 13, solid="core", fraction=0.25, nudge=0, road_ok=True)
    for (x, y) in [(28, 38), (43, 31), (29, 30), (42, 40)]:
        P("br_signpost" if (x + y) % 2 else "br_hitching_trough", x, y, 4)
    P("br_caravan_wagon", 27, 33, 4)
    P("br_caravan_wagon", 44, 37, 4)
    D("vot_war_banner", 31, 34, 5)
    D("vot_war_banner", 39, 34, 5)
    # ---- north: the Town Hall at the head of the avenue, towers and barracks flank it
    B("orc_war_hall", 35, 15, 11, solid="core", fraction=0.5, nudge=0, road_ok=True)
    B("orc_stone_watch_tower", 25, 14, 9, nudge=1)
    B("orc_stone_watch_tower", 45, 14, 9, nudge=1)
    B("orc_barracks_longhouse", 55, 14, 6)
    D("vot_training_dummy", 52, 19, 3)
    D("vot_archery_target", 58, 20, 3)
    P("br_tauren_totem", 29, 20, 7)
    P("br_tauren_totem", 41, 20, 7)
    # ---- NW: guard post, stables, corral
    B("orc_guard_post", 19, 27, 7)
    B("orc_warbeast_stable", 12, 35, 7)
    D("vot_palisade", 11, 39, 3, solid=True)
    D("vot_palisade", 15, 39, 3, solid=True)
    P("br_hitching_trough", 17, 32, 3)
    P("br_caravan_wagon", 22, 21, 4)
    D("vot_hide_rack", 16, 22, 3)
    # ---- NE: market and the supply depot
    B("orc_trading_post", 50, 31, 6)
    B("orc_market_stalls", 61, 31, 5)
    B("orc_storehouse", 53, 20, 5)
    D("vot_crate_stack", 46, 28, 3)
    D("vot_crate_stack", 61, 28, 3)
    B("generic_tent_b", 62, 22, 5)                   # goblin peddler's pitch
    D("vot_fire_pit", 56, 31, 2, solid=False)
    # ---- SW: the inn, smithy and fletcher
    B("orc_inn", 22, 47, 9)
    B("orc_war_forge", 13, 48, 6)
    D("rf_tool_rack", 9, 49, 3)
    D("vot_crate_stack", 17, 50, 3)
    B("orc_armoury", 16, 58, 5)
    D("vot_fire_pit", 28, 50, 2, solid=False)
    D("vot_hide_rack", 28, 55, 3)
    P("br_hitching_trough", 26, 44, 3)
    # ---- SE: alchemist, well, the orc-and-goblin camp
    B("orc_healer_house", 56, 52, 6)
    B("orc_town_well", 45, 44, 4)
    B("generic_tent_a", 50, 57, 5)
    B("orc_officers_house", 60, 60, 6)
    D("vot_broken_cart", 44, 54, 3)
    D("vot_fire_pit", 54, 58, 2, solid=False)
    P("br_umbrella_acacia", 42, 51, 7)
    # ---- the scatter a roadside hub has: thorn, cactus, bones, boulders in the rim
    for (x, y) in [(7, 8), (62, 8), (6, 60), (63, 63), (9, 22), (60, 44), (36, 8), (12, 16)]:
        P("br_thorn_scrub" if (x * y) % 3 else "br_agave_spike", x, y, 3)
    for (x, y) in [(7, 25), (63, 18), (8, 52), (61, 54)]:
        P("br_sandstone_boulders", x, y, 4)
    P("br_dead_tree_vulture", 8, 14, 7)
    P("br_dead_tree_vulture", 63, 48, 7)
    P("br_tumbleweed_bones", 40, 58, 3)
    for (x, y) in [(15, 18), (46, 20), (30, 63), (56, 56), (10, 41), (50, 48), (20, 40), (40, 24)]:
        P("br_golden_grass_tuft", x, y, 2, solid=False)


#: the districts, where the townsfolk live (Kyle, 22 Nov 2026: "ensure ALL towns are actually populated"; names made up
#: to fit, "a lot of these are homebrew so make up names fitting the lore"). (key, x, y, w, h, display name)
SUBZONES = [
    ("Crossroads", 0, 0, 70, 70, None),
    ("The War Hall", 14, 0, 46, 22, None),
    ("The Stable Yard", 0, 22, 26, 18, None),
    ("The Trading Post", 44, 22, 26, 22, None),
    ("The Well", 26, 30, 18, 16, None),
    ("The Inn Yard", 0, 40, 30, 14, None),
    ("The Forge Corner", 0, 54, 26, 16, None),
    ("The Healers' Tents", 44, 44, 26, 26, None),
    ("The South Gate", 26, 50, 18, 20, None),
]


def build_layout():
    return K.build(sys.modules[__name__])


def generate_crossroads():
    L = build_layout()
    K.register_baked(L.zone, sys.modules[__name__])
    return L.zone
