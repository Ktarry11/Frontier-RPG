"""
Hand-built Eclipsed Taurajo (64x56): Camp Taurajo under the eclipse, the Horde's war camp at the edge of Mulgore.

Kyle, 30 Nov 2026 (docs/mulgore_brief.md): "Its going to LOOK like camp T. So can copy the layout and just change
lightning and NPC + move vendors etc. Buildings the same". Canonically you just walk west out of Camp Taurajo; on the
map it's a zone transition on Camp T's west side, level 60 (world/portal_manager.ZONE_MIN_LEVEL). This is the same
camp, turned round to face west: the old north and south trails are barricaded, the road comes in from Camp T in the
east, and a palisade wall closes the west side, with the gate out to the quillboar ground in it. The wall is where Act
1's defence is fought (a scripted fight, never a random one: towns roll no encounters).

Every building stands where Camp T's does. What's added is war: the wall and its gate, pyres burning the dead along it,
the war banners, the barricades on the old trails, the council's banners at the lodge.

HARD CONTRACTS (world/portal_manager.py)
  portals  (62,28) -> Camp Taurajo (3,25)          arrival (60,28), inside the east gate
           (1,28)  -> The Quillboar Ground          arrival (4,28), inside the west gate
"""
import math
import sys

import numpy as np

from tools import town_kit as K
from tools.handbuilt_central_barrens import _wob, blob

KEY = "eclipsed_taurajo"
NAME = "Eclipsed Taurajo"
DESC = "Camp Taurajo under the eclipse: the Horde's war camp at the edge of Mulgore, its wall facing west."
REGION = "Mulgore"
W, H = 64, 56
BAKED_DIR = "assets/tiles/eclipsed_taurajo/baked"
PORTALS = {(62, 28): "Camp Taurajo", (1, 28): "The Quillboar Ground"}
ARRIVALS = [(60, 28), (4, 28)]
START = (56, 28)

ROADS = {
    # the old north and south trails stop at their barricades
    "trail_n": ([(34, 9), (31, 17), (30, 24)], 3.2),
    "trail_s": ([(33, 35), (35, 42), (32, 48)], 3.2),
    # the war road: in from Camp T in the east, out through the wall in the west
    "west":   ([(25, 29), (18, 28), (12, 28), (5, 28), (0, 28)], 2.0),
    "east":   ([(39, 29), (46, 28), (52, 28), (58, 28), (63, 28)], 2.0),
    "sw":     ([(27, 33), (22, 39), (19, 45)], 1.9),
    "se":     ([(37, 33), (41, 40), (44, 46)], 1.9),
    "ne":     ([(35, 22), (41, 17), (45, 15)], 1.9),
    "nw":     ([(28, 22), (23, 18), (19, 16)], 1.9),
}
PLAZA = (32, 29, 7.0, 5.6)

_RS = K.RoadSet(ROADS)
road_dist = _RS.dist

RIDGES = [([(46, 50), (52, 47), (58, 46), (61, 42)], 2.2),     # windbreak behind the corral
          ([(48, 6), (54, 8), (60, 12)], 2.0)]                 # north-east shoulder
GAPS = [(2, 28, 5, 5), (61, 28, 5, 5)]
POND = (16, 43, 5.5, 3.6, 0, 0.9)

_RIDGE_TREES = {}


def paved(gx, gy):
    cx, cy, rx, ry = PLAZA
    r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
    return (1 - r) * min(rx, ry)


def _ridge(pts, hw, gx, gy):
    from scipy.spatial import cKDTree
    key = id(pts)
    if key not in _RIDGE_TREES:
        from tools.terrain_painter import Painter
        _RIDGE_TREES[key] = cKDTree(Painter.spline(pts))
    tree = _RIDGE_TREES[key]
    d, idx = tree.query(np.stack([gx.ravel(), gy.ravel()], 1))
    t = idx / max(1, tree.n - 1)
    taper = 0.30 + 0.70 * np.sin(np.pi * t) ** 0.6
    return (hw * taper).reshape(gx.shape) + 0.7 * _wob(gx, gy) - d.reshape(gx.shape)


def cliff_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    p = 2.7
    sq = (np.abs(gx - 32.0) / 30.5) ** p + (np.abs(gy - 28.0) / 26.5) ** p
    inside = (1.0 - sq ** (1 / p)) * 13.0
    for (cx, cy, rx, ry) in GAPS:
        d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        inside = np.maximum(inside, (1 - d) * min(rx, ry))
    inside = np.maximum(inside, road_dist(gx, gy) + 2.0)
    rock = np.full(gx.shape, -99.0)
    for (pts, hw) in RIDGES:
        rock = np.maximum(rock, _ridge(pts, hw, gx, gy))
    out = np.maximum(-inside + 1.0 * _wob(gx, gy), np.minimum(rock, -road_dist(gx, gy) - 2.0))
    return out


def water_fields(gx, gy):
    cx, cy, rx, ry, rot, ph = POND
    s = blob(gx, gy, cx, cy, rx, ry, rot, ph)
    return s, s - 1.9


def fields(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    sh, dp = water_fields(gx, gy)
    return dict(cliff=cliff_field(gx, gy), shallow=sh, deep=dp, deck=np.full(gx.shape, -9.0))


def tile_kind(gx, gy):
    return K.kind_from_fields(fields(gx, gy), np.shape(gx))


# ---- painter config -----------------------------------------------------------------------------------
WATER = "lake"
BASE = {"dust": 0.7, "sparse": 0.55, "bone": 0.25}
PAINT = {
    "camp":  [(32, 29, 12, 9.5, 1.0), (42, 16, 9, 4.5, 0.8), (56, 36, 7, 5.5, 0.9), (44, 47, 7, 4, 0.8),
              (12, 27, 6, 4, 0.7), (20, 15, 7, 4, 0.7)],
    "hard":  [(32, 29, 6.5, 5.0, 0.9)],
    "dust":  [(56, 20, 6, 5, 0.5)],
    "bone":  [(57, 33, 4, 3, 0.5)],
    "tall":  [(20, 44, 8, 6, 0.6), (50, 10, 8, 6, 0.5)],
}

#: Filled by tools/build_eclipsed_taurajo_people.py (the war council, the five allies, the camp's services).
#: Mulgore's people (tools/build_mulgore_people.py): the war council at their tents, the allies by their work, the
#: camp's services round the fire. Every spot checked walkable and reachable from the gates.
NPC_POSITIONS = {
    # the war council: each leader's copy at their delegation's door
    "et_longtread": (19, 15), "et_thrall": (43, 14), "et_sylvanas": (16, 24), "et_aldren": (57, 18),
    "et_velanthe": (47, 26), "et_halyna": (17, 36), "et_rory": (30, 42), "et_ingrid": (37, 14),
    "et_eligor": (47, 36), "et_aelyra": (29, 52),
    # the allies, by their work, and the gate
    "et_hakan": (11, 16), "et_ottavin": (49, 19), "et_bertrand": (52, 38), "et_danny": (39, 44),
    "et_gate_sergeant": (9, 28),
    # the services
    "et_innkeeper": (36, 31), "mailbox_et_innkeeper": (36, 33), "et_banker": (40, 27),
    "et_quartermaster": (9, 39),
    # the profession trainers together round the herb hut (Kyle, 1 Dec 2026: "we can have most of them clumped"),
    # the cook at the inn's fire. No class trainer: everyone here is already level 60.
    "pt_et_herbs": (24, 48), "pt_et_smith": (18, 47), "pt_et_wood": (21, 46), "pt_et_hide": (27, 47),
    "pt_et_engineer": (19, 50), "pt_et_enchant": (22, 50), "pt_et_cook": (32, 33),
}
CHESTS = []

#: the wall: a palisade down the west side, hugging the inside of the ring (west of the old crafters' huts) so it reads
#: as one line; the gate is the gap at y 26 to 30.
GATE_Y = (26, 30)


def _wall():
    out = []
    for y in range(10, 47, 3):
        if GATE_Y[0] <= y <= GATE_Y[1]:
            continue
        xs = [x for x in range(0, 20) if tile_kind(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0] == 0]
        if xs:
            out.append((xs[0] + 1, y))
    return out


def dress(L):
    P, B, D = L.prop, L.bld, L.dp
    # ---- the old north and south trails: barricaded where the gates used to be
    for x in (30, 34):
        B("mw_log_barricade", x, 7, 4, nudge=1)
        B("mw_log_barricade", x, 49, 4, nudge=1)
    P("br_tauren_totem", 26, 6, 7)
    P("br_tauren_totem", 38, 6, 7)
    B("watchers_perch", 26, 12, 9)
    # ---- the lodge court (north): the lodge is the war council's hall, the elder's roundhouse Longtread's
    B("taurajo_lodge", 43, 16, 10)
    B("elders_roundhouse", 19, 16, 8)
    D("vot_war_banner", 36, 17, 5)
    D("vot_war_banner", 38, 17, 5)
    D("vot_war_banner", 48, 21, 5)
    D("vot_war_banner", 40, 21, 5)
    # ---- the great fire, kept burning; the totem; the ring of tents
    D("vot_fire_pit", 32, 29, 3, solid=False, road_ok=True)
    P("br_tauren_totem", 32, 24, 8, road_ok=True)
    D("vot_war_drum", 28, 30, 3)
    # The ring of tents round the fire is the delegations' now (sheet MW1, claude/mulgore_warcamp_art_prompts.md).
    # The tents at 270 degrees fall on the north road, so that slot stays empty, as Camp T's own tipi did.
    for k, tent in enumerate(("mw_argent_tent", "mw_pale_flame_tent", "mw_liquidator_tent",
                              "ek_forsaken_field_tent", None, "be_command_tent")):
        if tent:
            a = math.radians(30 + 60 * k)
            B(tent, int(round(32 + 17 * math.cos(a))), int(round(29 + 12 * math.sin(a))), 7, nudge=3)
    B("command_war_tent", 51, 10, 7, nudge=3)          # Thrall's, by the council lodge
    B("mw_braves_war_tent", 11, 15, 7, nudge=3)        # Hakan's braves, by Longtread's roundhouse
    B("ae_field_pavilion", 57, 16, 7, nudge=3)         # the Aetherians, with Ottavin's engine
    B("mw_siege_engine_frame", 51, 18, 5, nudge=3)
    B("mw_engineer_bench", 47, 15, 3, nudge=3)
    B("mw_wakened_tent", 37, 12, 6, nudge=3)
    B("mw_emerald_tent", 29, 51, 6, nudge=3)           # beside the infirmary
    B("mw_argent_altar", 52, 37, 3, nudge=3)           # Brother Bertrand's, by the Argent tent
    B("mw_letter_bedroll", 37, 43, 3, nudge=3)         # Danny's, by the Pale Flame tent
    B("mw_rift_instruments", 22, 38, 3, nudge=3)       # Sasha's crew, by the Liquidators
    B("mw_sandbag_wall", 19, 40, 3, nudge=3)
    B("mw_sunreach_portal_unlit", 44, 29, 5, nudge=3)  # Velanthe's, not lit in Act 1
    for (x, y) in [(27, 22), (37, 22), (27, 36), (37, 36)]:
        B("mw_eclipse_brazier", x, y, 4, nudge=2)
    # ---- west: the crafters' huts, now the wall's armoury and stores
    B("tau_tannery", 8, 48, 6, nudge=3)    # moved off the new west road to the old south-west corner
    B("tau_carver_shop", 11, 22, 6, nudge=2)
    B("tau_trading_post", 9, 38, 6, nudge=3)
    # ---- THE WALL: a palisade down the west side, the gate in the middle, pyres burning the dead along it
    # The gate is Camp T's own tusk gate, moved to the west road, with a watch perch either side; the palisade runs
    # from the perches to the cliff, every other tile (a stake is two tiles wide). Like Razor Hill, the ring's cliff is
    # the rest of the wall.
    # The way out through the wall is framed by world/exit_frames (the line's waystones, as side posts on an east-west
    # road); towers either side of it, and a fighting platform behind the palisade near it, where the Act 1 defence is
    # fought.
    B("mw_palisade_tower", 5, 24, 7, nudge=1)
    B("mw_palisade_tower", 4, 35, 7, nudge=2)
    for (x, y) in _wall():
        if y < 22 or y > 38:
            B("mw_palisade_platform" if 14 <= y <= 44 else "tau_palisade", x, y, 4, nudge=1)
    for (x, y) in [(15, 26), (15, 31)]:                      # pyres burning the dead inside the gate
        D("vot_fire_pit", x, y, 3, solid=False)
    B("mw_shrouded_bier", 18, 24, 3, nudge=2)
    B("mw_shrouded_bier", 18, 33, 3, nudge=2)
    B("mw_mourning_totem", 13, 23, 4, nudge=2)
    B("mw_risen_pyre", 9, 42, 4, nudge=3)                    # where the camp burns what rose again
    # ---- south-west: the spring and the healer's hut, the camp's infirmary now
    B("tau_herb_hut", 24, 47, 5, nudge=2)
    D("vot_trail_cairn", 24, 41, 3)
    # ---- east: the corral, where the war kodos are kept, and the road in from Camp T
    B("taurajo_stables", 56, 25, 7)
    for (x, y) in [(50, 33), (52, 33), (54, 33), (56, 33), (58, 33), (58, 35), (58, 37), (58, 39),
                   (58, 41), (56, 41), (54, 41), (52, 41), (50, 41), (50, 39), (50, 37), (50, 35)]:
        D("vot_palisade", x, y, 3, solid=True, nudge=0)
    P("br_hitching_trough", 53, 30, 3)
    # ---- south-east: the stores, the granary, the orc quarter
    B("tau_storehouse", 38, 24, 5, nudge=2)
    B("taurajo_granary", 40, 50, 8)
    B("plain_orc_house_a", 46, 45, 5)
    D("vot_crate_stack", 36, 48, 3)
    D("vot_crate_stack", 44, 50, 3)
    D("vot_crate_stack", 54, 23, 3)
    P("br_caravan_wagon", 41, 38, 4)
    # ---- what grew here is dead: bone and dead trees instead of acacia and golden grass
    P("br_kodo_skeleton", 25, 52, 4)
    for (x, y) in [(40, 52), (11, 10), (57, 9), (13, 51), (53, 20)]:
        P("br_dead_tree_vulture", x, y, 7)
    for (x, y) in [(15, 10), (47, 9), (54, 45), (16, 52)]:
        P("br_thorn_scrub", x, y, 3)
    for (x, y) in [(57, 14)]:
        P("br_sandstone_boulders", x, y, 4)


#: the districts (names for the camp's parts under the eclipse)
SUBZONES = [
    ("Eclipsed Taurajo", 0, 0, 64, 56, None),
    ("The War Council", 34, 0, 30, 18, None),
    ("Longtread's Roundhouse", 0, 0, 34, 20, None),
    ("The West Wall", 0, 12, 20, 34, None),
    ("The Pyre Circle", 20, 18, 26, 22, None),
    ("The War Pens", 46, 18, 18, 22, None),
    ("The Infirmary", 0, 44, 32, 12, None),
    ("The Stores", 32, 40, 32, 16, None),
]


def grade(im):
    """The eclipse over the ground: darker, drained of colour and pushed toward dried red (the bake's own grade, so the
    ground reads as Mulgore's before any light is laid over it)."""
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = a @ np.array([0.30, 0.59, 0.11], np.float32)
    a = a * 0.45 + lum[..., None] * 0.55                       # drain most of the colour
    a = a * np.array([0.78, 0.42, 0.36], np.float32)            # dark, toward dried red-brown
    a = np.clip(a * 1.05, 0, 1) ** 1.12
    from PIL import Image as _I
    return _I.fromarray((a * 255).astype(np.uint8))


def build_layout():
    return K.build(sys.modules[__name__])


def generate_eclipsed_taurajo():
    L = build_layout()
    K.register_baked(L.zone, sys.modules[__name__])
    return L.zone
