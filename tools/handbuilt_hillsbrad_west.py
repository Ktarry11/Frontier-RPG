"""
Hand-built Western Hillsbrad Foothills (160x160): the farms, the strands and Southshore, levels 23-27.

The ARRIVAL half of Kyle's split, and the one that carries Hillsbrad's signature. Kyle: "Players enter from the west
bro" - which is the Classic map: Silverpine borders Hillsbrad's north-WEST, so the player drops out of the pine woods
into farm country and runs east from here to reach Tarren Mill in Eastern Hillsbrad (23-27).

The FIELDS are the thing people remember about this zone in Classic: wide, worked, green, with Alliance farmers and
militia on them. Southshore sits on the south coast as a hostile port rather than a hub, which is the point of coming
here at all - so the player's own hub is SOUTHPOINT TOWER, the ruined watchtower on the western road that the Forsaken
have camped under. That is a real Hillsbrad landmark, and it keeps the arrival zone from being hubless without moving
Tarren Mill off the map square Classic puts it on.

Same green brief as the east (see tools/build_hillsbrad_palette.py for the measured colours): grass is the base ground
cover everywhere, the Ashenvale greens rather than the Silverpine olives, and the dry khaki only at the mountain foot.
This half leans harder on `field` paint than the east, because this is the farm country.

THE STEPS (redrawn 23 Dec 2026). They farm the hills here in steps, all the way up and all the way round: a wall, a flat bit,
another wall, another flat bit. Half of them are barley. The other half are under a few inches of water, because the
Integration sent them four thousand people from the Philippines who took one look at the hills and knew what to do with
them, and on a still morning the whole valley's full of sky. The militia hate it. You can't charge anybody up it.

Laid out on the REAL Classic Hillsbrad map, western half (north is up; the sea is the west AND south coast, Alterac's
foothills the north rim):
    N     the pass down from Silverpine comes in at (40,5)
    NW    SOUTHPOINT TOWER (46,24): the ruined watchtower, now a Forsaken camp - the player's hub in this half
    E     the road on to Eastern Hillsbrad leaves at (155,86)
    C     HILLSBRAD FIELDS (96,74): the green heart - working farms, hedgerows, Alliance militia
    N     THE FOOTHILL PASTURES (74,32): high grazing under the peaks, yeti country
    W     AZURELODE MINE (36,62): the silver mine in the western rock, kobolds and Syndicate
    W     THE WESTERN STRAND (16,100): Daggerspine murlocs on the sand
    S     SOUTHSHORE (94,128): the Alliance port, its own map since 17 Nov 2026 - here, its gate and hedge
    SW    PURGATION SHORE (30,142): the wreck-strewn south-west coast, looking out at the isle
    SE    HILLSBRAD ORCHARD (130,118): an overgrown orchard gone feral

AREA ARCHETYPE: WIDE WORKED FARMLAND on a double coast - the trunk road comes in from the east, bends south through the
fields to Southshore's gate, and throws branches west to the mine and the strand. Hedgerows and oak stands divide the
plots; the only high ground is the northern pasture.

HARD CONTRACTS (world/portal_manager.py)
  portals  Silverpine South <- (40,5)    Eastern Hillsbrad <- (155,86)    Southshore <- (94,128), the town's gate
  Azurelode Mine's interior and Purgation Isle are LATER STAGES - both landmarks are dressed here but no portal is
  registered until those zones exist, because portal_qa checks both directions.
"""
import sys

import numpy as np

from tools import town_kit as K
from tools import tirisfal_kit as T
from tools.zone_shapes import Shape, Shapes, kit_zone
from tools.tirisfal_kit import wob, lobe, water_body, rock_spurs

KEY = "western_hillsbrad"
NAME = "Western Hillsbrad"
#: The Tilemap NAME is the key world/portal_manager.py looks portals up under (it keys on zone.name), and it has
#: to match the name this zone is registered as in create_all_zones. It did not: the map was called
#: "... Foothills" while the registry said "... Hillsbrad", so get_destination never matched and EVERY portal in
#: both Hillsbrad zones was dead - you could walk into Hillsbrad and never walk out. The flavour name lives in
#: DESC and the subzones instead; this one is an identifier.
DESC = "Hillsbrad's farm country: worked fields, murloc strands, and Southshore's hostile port."
REGION = "Eastern Kingdoms - Lordaeron"
W, H = 160, 160
BAKED_DIR = "assets/tiles/hillsbrad_west/baked"
IS_TOWN = False
BASE_TILE = "grass"
SEED = 118

PORTALS = {(40, 5): "Silverpine South", (155, 86): "Eastern Hillsbrad",
           (33, 60): "Azurelode Mine",                 # the flooded adit in the western rock
           (94, 128): "Southshore"}                    # the town's gate (tools/handbuilt_southshore.py, 17 Nov 2026)
ARRIVALS = [(40, 9), (152, 86), (33, 63), (94, 123)]
START = (44, 20)

ROADS = {
    # the Silverpine pass down past Southpoint Tower into the fields - the player's first road in Hillsbrad
    "pass":      ([(40, 5), (44, 18), (47, 30), (56, 44), (70, 56), (86, 66), (98, 74)], 3.4),
    # on east through the fields, and south to Southshore's gate
    "trunk":     ([(155, 86), (138, 84), (120, 80), (104, 76), (96, 86), (94, 104), (94, 128)], 3.4),
    # the farm lane that loops the plots
    "farm":      ([(100, 74), (88, 66), (76, 70), (72, 84), (82, 92)], 2.2),
    # west to the mine
    "mine":      ([(92, 74), (74, 70), (56, 66), (42, 63)], 2.6),
    # down the west rock to the strand
    "strand":    ([(44, 66), (32, 80), (22, 94), (18, 104)], 2.4),
    # north to the high pastures
    "pasture":   ([(102, 70), (90, 54), (80, 42), (74, 34)], 2.4),
    # the south coast road, west to the wrecks, and the orchard lane east: both leave the trunk road outside
    # Southshore's gate now that the town is its own map (they used to start in its square)
    "coast":     ([(91, 124), (80, 128), (72, 134), (52, 140), (36, 144)], 2.4),
    "orchard":   ([(97, 124), (112, 122), (126, 118)], 2.4),
}
_RS = K.RoadSet(ROADS)
road_dist = _RS.dist

# Southshore's quay, laid over the south bay: (x0, x1, y0, y1)
# Southshore's dock runs OUT into the water to the moored ship. It was a strip along the beach above
# the waterline, a plank lying on the sand (backlog [72]).
DECKS = [(91.0, 94.6, 136.0, 146.6)]


def paved(gx, gy):
    """Worn stone under Southshore's quay yard, the farm yards and the mine head."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    shore = lobe(gx, gy, 94.0, 129.0, 10.0, 6.5) + 0.5 * wob(gx, gy)
    tower = lobe(gx, gy, 46.0, 24.0, 6.5, 5.0) + 0.5 * wob(gx, gy)
    farm = lobe(gx, gy, 96.0, 76.0, 6.0, 4.2) + 0.5 * wob(gx, gy)
    mine = lobe(gx, gy, 38.0, 62.0, 5.5, 4.0) + 0.5 * wob(gx, gy)
    return np.maximum.reduce([shore, farm, mine, tower]) - 1.2


# ---- water -----------------------------------------------------------------------------------------------------
# The sea wraps the south-west: a long south bay and a deep bite out of the west rim, which is the Western Strand.
# Analytic, integer harmonics only, so painted shoreline and tile grid come from one function.
SEA_S = (74.0, 184.0, 104.0, 44.0)       # the south coast, Southshore's bay
SEA_W = (-8.0, 96.0, 34.0, 54.0)         # the west bite, the Western Strand
POOLS = [(106.0, 62.0, 4.6, 3.2, 0.2), (76.0, 100.0, 4.2, 3.0, -0.3)]    # two farm ponds


def sea_field(gx, gy):
    return np.maximum(water_body(gx, gy, *SEA_S), water_body(gx, gy, *SEA_W))


def pool_field(gx, gy):
    p = np.full(np.shape(gx), -99.0)
    for (cx, cy, rx, ry, rot) in POOLS:
        p = np.maximum(p, water_body(gx, gy, cx, cy, rx, ry, rot))
    return p


def water_field(gx, gy):
    return np.maximum(sea_field(gx, gy), pool_field(gx, gy))


def deck_field(gx, gy):
    d = np.full(np.shape(gx), -9.0)
    for (x0, x1, y0, y1) in DECKS:
        d = np.maximum(d, np.minimum.reduce([gx - x0, x1 - gx, gy - y0, y1 - gy]))
    return d


# ---- rock ------------------------------------------------------------------------------------------------------
# Alterac's foothills along the north, the western rock over Azurelode, a short shoulder in the south-east. The EAST
# rim is deliberately open - that edge is the seam with Eastern Hillsbrad and the trunk road walks straight out of it.
SPURS = [
    (0, 10, 48, 8, 3.2),            # the north-west corner
    (60, 6, 120, 10, 3.2),          # the northern foothills over the pastures
    (130, 8, 160, 22, 3.0),         # the north-east shoulder
    (0, 30, 14, 52, 3.0),           # the western rock over Azurelode
    (0, 120, 12, 138, 2.6),         # the south-west rock above Purgation Shore
    (142, 104, 160, 136, 2.8),      # the south-east shoulder behind the orchard
]
OUTCROPS = [
    (54, 44, 2.6, 2.0), (112, 44, 2.4, 2.0), (30, 54, 2.6, 2.0), (66, 104, 2.4, 2.0), (118, 96, 2.6, 2.2),
    (44, 118, 2.8, 2.2), (134, 70, 2.4, 2.0), (86, 110, 2.6, 2.0), (24, 112, 2.6, 2.0), (140, 92, 2.4, 2.0),
    (62, 124, 2.2, 1.8), (108, 134, 2.4, 2.0),
]


def cliff_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.minimum.reduce([gx, W - gx, gy, H - gy])
    rock = (5.0 + 3.0 * wob(gx * 0.5, gy * 0.5) + 1.2 * wob(gx * 1.4, gy * 1.4)) - edge
    rock = np.maximum(rock, rock_spurs(gx, gy, SPURS, OUTCROPS))
    wf = water_field(gx, gy)
    rock = np.where(road_dist(gx, gy) > -0.4, np.minimum(rock, -0.5), rock)
    rock = np.where(wf > -1.0, np.minimum(rock, -0.5), rock)
    rock = np.where(deck_field(gx, gy) > -1.0, np.minimum(rock, -0.5), rock)
    return rock


def fields(gx, gy):
    gx = np.asarray(gx, float)
    w = water_field(gx, gy)
    deep = np.maximum(sea_field(gx, gy) - 3.0, pool_field(gx, gy) - 2.0)
    return dict(cliff=cliff_field(gx, gy), shallow=w, deep=deep, deck=deck_field(gx, gy))


def tile_kind(gx, gy):
    return K.kind_from_fields(fields(gx, gy), np.shape(gx))


S = Shapes(W, H, 103)
#: the hills that got stepped: (x, y, how wide, how tall, how high)
_HILLS = [(100, 66, 30, 22, 1.00), (62, 106, 24, 20, 0.92), (124, 108, 24, 18, 0.86), (82, 34, 22, 15, 0.80), (28, 112, 14, 22, 0.70), (138, 56, 16, 20, 0.74), (52, 72, 15, 12, 0.62)]
_yy, _xx = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
_gx, _gy = _xx / 4 - 24 + 3.4 * S.noise(1), _yy / 4 - 24 + 3.4 * S.noise(2)
_HIGH = np.maximum.reduce([h * np.exp(-(((_gx - x) / rx) ** 2 + ((_gy - y) / ry) ** 2)) for (x, y, rx, ry, h) in _HILLS])
STEPS = [Shape(S, _HIGH > lv) for lv in (0.20, 0.31, 0.42, 0.53, 0.64, 0.75, 0.86)]
#: which steps are under water. It changes hill by hill, because every family's got its own idea about it.
PADDY = S.many([(STEPS[k] - STEPS[k + 1]).grow(-0.7) for k in (1, 3, 5)]) - S.stroke(ROADS["trunk"][0], 8) - S.ell(33, 60, 12, 10)
BARLEY = S.many([(STEPS[k] - STEPS[k + 1]).grow(-0.4) for k in (0, 2, 4)])
RISERS = S.many([s - s.grow(-0.75) for s in STEPS])
kit_zone(globals(), sunk=[(s, -0.75) for s in STEPS],
         ground=[("paddy", ("feralas/ground/fe_reed_water.png", 1.25, 1.0), PADDY, 2.4, 0.5), ("barley", ("azshara/ground/az_grass_gold.png", 1.0, 0.85, (0.95, 1.05, 0.80)), BARLEY, 1.7, 0.8), ("riser", ("feralas/ground/fe_moss_stones.png", 1.05), RISERS, 3.2, 0.3)],
         glows=[(PADDY, (200, 225, 240), 0.8, 0.16)])


# ---- subzones (x, y, w, h) ---------------------------------------------------------------------------------------
SUBZONES = [
    ("Southpoint Tower", 28, 10, 40, 28),
    ("The Foothill Pastures", 70, 14, 46, 28),
    ("Hillsbrad Fields", 68, 54, 58, 44),
    ("Azurelode Mine", 18, 44, 40, 32),
    ("The Western Strand", 2, 80, 32, 46),
    ("Hillsbrad Orchard", 110, 100, 46, 32),
    ("Southshore", 72, 110, 48, 36),
    ("Purgation Shore", 14, 128, 44, 28),
]

# ---- baker config (read by tools/bake_hillsbrad.py) ---------------------------------------------------------------
# Farm country: more `field` paint than the east, grass everywhere under it.
BASE = {"grass": 0.64, "forest": 0.20, "fern": 0.14, "rocky": 0.12}
PAINT = {
    "grass":  [(92, 70, 28, 22, 1.0), (70, 100, 22, 16, 1.0), (118, 60, 16, 12, 0.9), (56, 46, 16, 12, 0.8),
               (126, 114, 14, 10, 0.8), (46, 118, 14, 10, 0.7)],
    "meadow": [(80, 58, 12, 8, 0.9), (108, 86, 12, 8, 0.9), (60, 86, 10, 7, 0.8), (88, 46, 10, 7, 0.8),
               (130, 104, 9, 6, 0.7)],
    "field":  [(92, 72, 16, 10, 1.0), (80, 82, 13, 8, 1.0), (106, 68, 12, 7, 1.0), (84, 62, 10, 6, 0.9),
               (100, 92, 11, 7, 0.9), (128, 118, 10, 6, 0.8), (70, 76, 9, 5, 0.8)],
    "dry":    [(88, 24, 16, 9, 0.8), (112, 22, 12, 8, 0.7), (26, 36, 9, 6, 0.6), (24, 134, 12, 6, 0.6)],
    "forest": [(58, 58, 12, 9, 0.8), (118, 48, 12, 8, 0.8), (60, 116, 10, 7, 0.7), (134, 92, 10, 7, 0.7)],
    "earth":  [(94, 129, 7, 5, 0.8), (38, 62, 6, 4, 0.9), (96, 76, 5, 4, 0.7), (46, 24, 6, 4, 0.8)],
    "rocky":  [(38, 62, 8, 6, 0.8), (20, 112, 8, 5, 0.6), (146, 118, 10, 5, 0.6), (30, 140, 10, 5, 0.6)],
    "gravel": [(39, 63, 6, 4, 0.7), (94, 126, 6, 4, 0.5), (40, 8, 8, 5, 0.6)],
    "shore":  [(18, 102, 10, 16, 0.9), (94, 136, 20, 6, 0.9), (36, 146, 18, 6, 0.9)],
}
COBBLE = [(94, 129, 10, 6.5, 0.9), (96, 76, 6, 4.2, 0.8), (38, 62, 5.5, 4, 0.8), (46, 24, 6.5, 5, 0.9)]

# ---- NPC spots -----------------------------------------------------------------------------------------------------
NPC_POSITIONS = {
    # Southshore's own people live in Southshore now, which is its own map (tools/handbuilt_southshore.py, 17 Nov 2026)
    # Southpoint Tower - the hub for this half
    "hbw_southpoint_commander": (44, 22),
    "hbw_southpoint_quartermaster": (48, 26),   # vendor
    "hbw_southpoint_apothecary": (42, 27),
    "hbw_southpoint_deathguard": (49, 21),
    "hbw_pass_scout": (42, 11),
    # the road on to Eastern Hillsbrad
    "hbw_road_outrider": (146, 85),
    # the fields - a Forsaken forward post watching the farms
    "hbw_fields_agent": (98, 78),
    "hbw_fields_quartermaster": (101, 82),   # vendor
    "hbw_fields_poacher": (84, 88),
    "hbw_fields_scout": (90, 64),
    # the pastures
    "hbw_pasture_herder": (90, 36),
    # the mine
    "hbw_mine_overseer": (45, 20),       # Overseer Halloway, Southpoint (moved into the hub, 14 Nov)
    "hbw_mine_surveyor": (48, 19),       # Surveyor Iversen, Southpoint (moved into the hub, 14 Nov)
    "hbw_strand_tidewatcher": (28, 94),
    # Southshore - watched from the treeline, never entered in comfort
    "hbw_southshore_spy": (82, 116),
    "hbw_southshore_saboteur": (86, 120),
    # the south-west and the orchard
    "hbw_purgation_castaway": (44, 140),
    "hbw_orchard_forager": (122, 116),
}
CHESTS = [(62, 40), (116, 64), (24, 86), (132, 107), (56, 136), (104, 100)]

OAKS = [("ek_willow", 8, 0.30), ("ek_pine_trio", 7, 0.32), ("ek_pine_tall", 8, 0.28), ("ek_willow", 7, 0.30)]

FOREST = dict(seed=67, count=112, rim=24, thorn=12, names=[
    ("ek_willow", 8, 0.30), ("ek_willow", 7, 0.30), ("ek_pine_trio", 7, 0.32), ("ek_pine_tall", 8, 0.28),
    ("ek_thorn_bush", 4, 0.40)])


def dress(L):
    p, b = L.prop, L.bld
    HF, CO, RU, ENT = T.HFP, "assets/tiles/coastal_props/", "assets/tiles/ruins/", T.ENT

    # ---- the Silverpine pass: the blight ends at this signpost, and the green starts
    p("ek_signpost", 44, 12, 4)
    p("ek_ruin_wall", 34, 10, 4)
    p("ek_ruin_wall", 48, 9, 4)
    T.grove(L, 30, 16, 7, 5, 6, OAKS, seed=16)

    # ---- Southpoint Tower: the ruined watchtower the Forsaken have camped under. The player's hub here.
    p(RU + "ruin_tower_skulls.png", 58, 26, 9, solid=True, nudge=2)
    b("forsaken_house_small", 40, 26, 8, nudge=2)
    b("forsaken_house_small", 52, 26, 8, nudge=2)
    b("command_war_tent", 46, 30, 8, nudge=5)
    p("ek_forsaken_banner", 42, 21, 5)
    p("ek_forsaken_banner", 51, 21, 5)
    p("ek_farm_well", 46, 27, 4)
    p("ek_plague_cauldron", 54, 23, 4)
    p("ek_signpost", 38, 22, 4)
    for x in (36, 42):
        p("ek_farm_fence", x, 34, 3, solid=True)
    T.grove(L, 58, 18, 6, 5, 6, OAKS, seed=17)

    # ---- the road on east to Eastern Hillsbrad
    p("ek_signpost", 148, 82, 4)
    p("ek_ruin_wall", 142, 90, 4)
    T.grove(L, 140, 76, 6, 6, 6, OAKS, seed=2)

    # ---- Hillsbrad Fields: the green heart. Worked farms, hedgerows, scarecrows.
    b("ek_cottage_medium", 88, 80, 9, nudge=2)
    b("ek_townhouse", 108, 84, 9, nudge=2)
    b("ek_cottage_small", 78, 86, 7, nudge=2)
    b("ek_townhouse", 82, 60, 9, nudge=2)
    p("ek_farm_well", 98, 78, 4)
    p("ek_farm_cart", 104, 74, 4)
    p("ek_farm_cart", 82, 90, 4)
    for x in (80, 86, 92, 98, 104):
        p("ek_farm_fence", x, 56, 3, solid=True)
    for x in (84, 90, 96, 102, 108):
        p("ek_farm_fence", x, 96, 3, solid=True)
    for (x, y) in [(88, 80), (112, 76), (74, 78), (114, 92)]:
        p("ek_haystack", x, y, 4)
    p("ek_scarecrow", 96, 88, 4)
    p("ek_scarecrow", 86, 70, 4)
    p("ek_scarecrow", 110, 66, 4)
    p("ek_signpost", 88, 68, 4)
    p("ek_signpost", 100, 98, 4)
    T.grove(L, 120, 62, 6, 5, 6, OAKS, seed=5)
    T.grove(L, 70, 62, 6, 5, 6, OAKS, seed=6)

    # ---- The Foothill Pastures: high grazing under the peaks
    p("ek_farm_fence", 82, 30, 3, solid=True)
    p("ek_farm_fence", 90, 30, 3, solid=True)
    p("ek_farm_fence", 98, 32, 3, solid=True)
    p("ek_haystack", 86, 38, 4)
    p("ek_haystack", 102, 36, 4)
    p("ek_farm_cart", 94, 40, 4)
    p("ek_signpost", 80, 40, 4)
    T.grove(L, 74, 28, 7, 5, 7, OAKS, seed=3)
    T.grove(L, 110, 30, 7, 5, 7, OAKS, seed=4)

    # ---- Azurelode Mine: the silver mine in the western rock
    # The adit is the PORTAL tile (33,60) -> Azurelode Mine, so the mouth is drawn but not solid:
    # a solid prop here would wall off the entrance it is advertising.
    p(ENT + "ent_collapsed_mine.png", 33, 60, 7, solid=False, nudge=0)
    p("ek_farm_cart", 42, 64, 4)
    p("ek_ruin_wall", 34, 68, 4)
    p("ek_signpost", 48, 60, 4)
    for (x, y) in [(40, 56), (46, 70)]:
        p("ek_scarlet_crates", x, y, 4)
    p("ek_gibbet", 30, 68, 6)
    T.grove(L, 52, 50, 7, 6, 7, OAKS, seed=7)

    # ---- The Western Strand: Daggerspine murlocs on the sand
    for (x, y) in [(16, 92), (22, 104), (14, 112), (24, 116)]:
        p(CO + "driftwood_pile.png", x, y, 3, shore_ok=True)
    p(CO + "rowboat_wreck.png", 20, 106, 3, shore_ok=True)
    p(CO + "fish_drying_rack.png", 26, 96, 4)
    p(CO + "mooring_posts.png", 18, 112, 3, shore_ok=True)
    p("ek_signpost", 32, 90, 4)

    # ---- Southshore. Kyle, 17 Nov 2026: "lets just make southshore an actual town at this point." The town is its
    # own map now (tools/handbuilt_southshore.py) and its people live in it. What stays here is what you see from
    # the fields: the gatehouse across the end of the trunk road, the hedge round the town, and the rooftops, quay
    # and ship behind it. The hedge is a wall: the ground behind it is sealed, so the only way in is the gate.
    SS_GATE, SS_TOP, SS_W, SS_E = 94, 128, 86, 112
    z = L.z
    ring = [(x, SS_TOP) for x in range(SS_W, SS_E + 1) if x != SS_GATE]
    ring += [(SS_W, y) for y in range(SS_TOP, H)] + [(SS_E, y) for y in range(SS_TOP, H)]
    for (x, y) in ring:
        if z.is_walkable(x, y):
            z.set_tile(x, y, "cliff", "collision")
    L.deco("ek_gatehouse", SS_GATE, 129, 6, path_dir="assets/buildings/")
    for x in range(SS_W + 1, SS_E, 4):
        if abs(x - SS_GATE) > 5:
            L.deco("ek_willow" if x % 2 else "ek_pine_tall", x, SS_TOP + 1, 7, path_dir=T.EKP)
    for y in range(SS_TOP + 3, 140, 4):
        L.deco("ek_willow", SS_W, y + 1, 7, path_dir=T.EKP)
        L.deco("ek_pine_tall", SS_E, y + 1, 7, path_dir=T.EKP)
    # the town behind the hedge: rooftops, the quay and the ship (visual only; it's sealed ground)
    for (name, x, by, h) in [("ek_village_chapel", 90, 134, 7), ("ek_village_inn", 104, 134, 8),
                             ("ek_boathouse", 98, 139, 5), ("ek_border_watchtower", 109, 139, 8)]:
        L.deco(name, x, by, h, path_dir="assets/buildings/")
    L.deco("mooring_posts", 92, 137, 3, path_dir=CO)
    L.deco("dock_lantern_post", 89, 136, 4, path_dir=CO)
    # IN THE WATER, not on the sand (Kyle, 10 Nov: "can we stop putting boats on dry land (this is in 'south
    # shore')"). deco, because prop() refuses deep water and drops the sprite without a word.
    L.deco("boat_human", 98, 147, 5, path_dir=CO)
    p("ek_signpost", 94, 114, 4)

    # ---- Purgation Shore: wrecks on the south-west coast, the isle out beyond
    for (x, y) in [(28, 146), (44, 148), (20, 142)]:
        p(CO + "driftwood_pile.png", x, y, 3, shore_ok=True)
    p(CO + "rowboat_wreck.png", 36, 148, 3, shore_ok=True)
    p(CO + "boat_human.png", 50, 150, 5, shore_ok=True)
    p("ek_cross_crows", 30, 138, 4)
    p("ek_signpost", 46, 136, 4)
    p("ek_dead_oak", 24, 140, 6)

    # ---- Hillsbrad Orchard: gone feral
    for (x, y) in [(118, 110), (126, 108), (134, 112), (122, 122), (132, 124), (140, 116)]:
        p("ek_willow", x, y, 7)
    p("ek_farm_cart", 128, 116, 4)
    p("ek_scarecrow", 136, 120, 4)
    p("ek_farm_fence", 116, 126, 3, solid=True)
    p("ek_farm_fence", 124, 128, 3, solid=True)
    p("ek_signpost", 114, 114, 4)
    p("ek_toadstools", 130, 112, 2, solid=False)

    # ---- hedgerows and oak stands dividing the plots
    T.grove(L, 64, 72, 6, 8, 8, OAKS, seed=8)
    T.grove(L, 112, 96, 8, 6, 8, OAKS, seed=9)
    T.grove(L, 56, 104, 7, 6, 7, OAKS, seed=10)
    T.grove(L, 70, 128, 7, 5, 7, OAKS, seed=11)
    T.grove(L, 128, 76, 7, 5, 7, OAKS, seed=12)
    T.grove(L, 42, 78, 5, 6, 6, OAKS, seed=13)
    T.grove(L, 106, 110, 6, 5, 6, OAKS, seed=14)
    T.grove(L, 40, 100, 5, 6, 6, OAKS, seed=15)


def build_layout():
    return T.build(sys.modules[__name__])


def generate_hillsbrad_west():
    return T.generate(sys.modules[__name__])


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/hbw_shape.png"
    T.shape_preview(sys.modules[__name__], out)
