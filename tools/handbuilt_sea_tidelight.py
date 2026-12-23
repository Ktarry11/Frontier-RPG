"""
Hand-built Tidelight (120x90): the Oaren's city, the Deep Coral's town, level 60 (claude/underwater_zone_brief.md, the
finishing list's step 3).

Kyle, 10 Dec 2026: "we need actual towns going down a bit" and "underwater towns are mostly all Oaren people. Some
surface dwellers are allowed down there but very few". The Deep Coral is the Oaren's home water, and Tidelight is
their living city: a broad reef table behind the Coral Gardens, streets of old pale paving worn smooth by ten thousand
years of slow feet, terraces of planted coral, and light everywhere, because light is how they talk. At its heart is
the Court of Light, where the First Light and the council sit. The surface folk are allowed one small mat at the edge.
(The name is the Deepcallers' for it; Halia says the Oaren word is a colour.)

BUILT LIKE A SKY MAP (world/underwater_effects, the coral's look): the table stands in the blue.

    the Grove Path (60,88) <-> The Coral Gardens' Lantern Grove (84,46): arrive (60,82) coming in
    the Court of Light: the city's heart, the First Light, the council and the war-leader
    the Wardens' Ring: the wardens' terrace, west, round their practice ground
    the Pearl Beds: north-east, the deep clams and the pearl-keepers
    the Weavers' Terraces: north-west, sea-silk and kelp looms on stepped coral
    the Lightwell of Tidelight: east, the city's oldest light
    the Guest Mat: south-east, the few surface folk the Oaren let stay

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,88) <-> The Coral Gardens: arrive (60,82) here, (84,50) there
  NPC ids  td_* (tools/build_sea_tidelight_people.py) and the townsfolk (tools/townsfolk/tidelight.py)

THE SHELL (redrawn 23 Dec 2026). What you'd tell a friend: the town's in a scallop shell. It's lying open side up on the sea floor, a hundred paces across, with the gate at the
hinge and the ribs going up from it like a fan, and at the turn of the tide the whole thing hums.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_tidelight"
NAME = "Tidelight"
W, H = 120, 90
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(60, 88): "The Coral Gardens"}
ARRIVALS = [(60, 82)]
LATER_PORTALS = {}
START = (60, 82)

#: the city's reef table, standing in the blue
TABLE = [(4, 30), (16, 10), (40, 3), (70, 2), (100, 8), (116, 26), (116, 56), (104, 76), (76, 84), (64, 89),
         (54, 89), (40, 82), (14, 72), (3, 52)]
#: the blue holes in the city, where the deep shows through between the terraces
HOLES = [(32, 60, 4, 3), (88, 54, 4, 3)]
#: the Grove Path, down to the gardens
SHELF = ([(60, 80), (60, 89)], 4.0)

SKY = UW.sky("coral")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, TABLE) + 0.9 * _wob(gx, gy)
    out = np.minimum(out, _seg_dist(gx, gy, SHELF[0]) - SHELF[1])
    for (cx, cy, rx, ry) in HOLES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry + 0.4 * _wob(gx * 2, gy * 2))
    return out


S = Shapes(W, H, 591)
_rim = [(180 + 9 + k * 162 / 10) for k in range(11)]
_edge = lambda a, k=1.0: (60 + 57 * k * math.cos(math.radians(a)), 56 + 54 * k * math.sin(math.radians(a)))          # noqa: E731
LAND = S.many([S.ell(60, 47, 52, 40, 0, 0.4, seed=1), S.poly([(8, 44), (112, 44), (110, 78), (92, 85), (70, 88), (50, 88), (28, 80), (10, 66)], 0.8, smooth=True, seed=2), S.rect(54, 80, 66, 95)] +
              [S.ell(*_edge(a, 0.86), 10.5, 9.5, 0, 0.3, seed=3 + i % 6) for i, a in enumerate(_rim)])
RIBS = S.many([S.stroke([(60 + 6 * math.cos(math.radians(a)), 80 + 5 * math.sin(math.radians(a))), _edge(a, 0.55), _edge(a, 0.93)], [0.8, 1.7, 2.6], 0.2, smooth=False, seed=4 + i % 5) for i, a in enumerate(_rim)]) & LAND.grow(-1.0)


def sea(gx, gy):
    """The drop: the blue round the table and down its holes. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(-LAND(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 45, 70, 50)]
CORRUPT_PATCHES = []
#: planted coral round the terraces (the gardens' beds)
BURNED_PATCHES = [(22, 20, 8, 3), (92, 22, 8, 3), (20, 60, 6, 3), (100, 44, 5, 4)]
#: the old pale paving: the Court of Light and every district's square (lawns)
LAWN_PATCHES = [(60, 40, 14, 10), (24, 46, 9, 7), (88, 22, 9, 6), (28, 22, 9, 6), (100, 46, 7, 6), (90, 70, 8, 6)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.97, 0.98, 1.02)
DROP = None
GAPS = [("ell", 60, 82, 5, 4)]

ROADS = {
    "in":     ([(60, 88), (60, 52)], 2.6),
    "ring":   ([(46, 52), (44, 34), (60, 26), (76, 34), (74, 52), (60, 56), (46, 52)], 2.2),
    "west":   ([(44, 44), (24, 46), (14, 50)], 2.2),
    "nw":     ([(48, 30), (28, 22)], 2.0),
    "ne":     ([(72, 30), (88, 22)], 2.0),
    "east":   ([(76, 44), (100, 46)], 2.2),
    "se":     ([(68, 60), (90, 70)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the Oaren who lead and defend the city (tools/build_sea_tidelight_people.py); the townsfolk are placed by
#: tools/build_townsfolk.py
NPC_POSITIONS = {
    "td_first_light": (60, 34), "td_war_leader": (66, 38), "td_council_indigo": (52, 36), "td_council_pearl": (56, 44),
    "td_council_tablet": (64, 44), "td_warden_captain": (24, 44), "td_light_mage": (98, 46), "td_guest_keeper": (88, 68),
    # the Oaren's quartermaster at the foot of the Court, and the day's work from the Wardens' Ring
    # (tools/build_sea_factions.py)
    "td_oaren_quartermaster": (60, 50), "td_day_warden": (30, 50),
}

#: the current-keeper who sends you down the sea's currents to the other towns (tools/build_sea_currents.py writes the
#: record and the node; Kyle, 10 Dec 2026: "maybe a way to move between them")
KEEPERS = {"cur_tidelight": (66, 82)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Tidelight", 0, 0, W, H, None),
    ("The Court of Light", 44, 26, 32, 30, None),
    ("The Wardens' Ring", 4, 34, 36, 26, None),
    ("The Pearl Beds", 78, 6, 38, 28, None),
    ("The Weavers' Terraces", 10, 6, 36, 26, None),
    ("The Lightwell of Tidelight", 86, 34, 30, 22, None),
    ("The Guest Mat", 76, 58, 30, 22, None),
    ("The Grove Path", 50, 60, 20, 30, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")
    # the open blue, for fishing: you cast off a ledge into it (world/gathering_manager.is_water)
    z.sea_drop = {(int(x), int(y)) for y, x in zip(*np.nonzero(drop_mask(L)))}


SPEC.rock = SPEC.chasm = None
dress_module(globals(), SPEC, sunk=[(RIBS, -1.1)], ground=[("rib", ("azshara/ground/az_wet_marble.png", 1.12, 0.6), RIBS, 3.6, 0.5)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Oaren's city: a reef table of old pale streets and planted terraces, light "
                             "everywhere, and the Court of Light at its heart.",
                             "Eastern Kingdoms - The Eastern Sea", PORTALS, ARRIVALS, {**NPC_POSITIONS, **KEEPERS})
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    # a town, like Pearlwatch above it: you wake here after a wipe, the inn's doors are a town's, nothing is gathered
    L.z.is_town = True
    return L


def dress(L):
    def P(d, n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=d, **kw)

    # ---- the Court of Light: the great lantern-shrine, light-posts round the court, a ring of brain coral (Kyle's CP1)
    P(SEA, "dc_oaren_lantern_shrine", 60, 30, 8)
    for (x, y) in [(48, 32), (72, 32), (48, 48), (72, 48)]:
        P(SEA, "dc_oaren_lightpost", x, y, 6)
    P(SEA, "dc_brain_coral_ring", 60, 50, 4, solid=False)
    P(SEA, "dc_giant_clam", 54, 30, 3)
    P(SEA, "dc_giant_clam", 66, 30, 3)
    # ---- the Wardens' Ring: their weapon racks and shields round a practice ground
    for (x, y) in [(16, 42), (32, 42)]:
        P(SEA, "dc_weapon_rack", x, y, 4)
    for (x, y) in [(12, 52), (30, 54)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)
    P(SEA, "dc_pillar_coral", 8, 40, 5)
    # ---- the Weavers' Terraces: fans trained on shell frames, shell beds, silk
    for (x, y) in [(20, 14), (36, 14), (18, 28)]:
        P(SEA, "dc_trained_fan", x, y, 5)
    P(SEA, "dc_shell_bed", 34, 26, 4)
    # ---- the Pearl Beds: giant clams in rows, glowing
    for (x, y) in [(84, 14), (94, 12), (104, 18), (86, 28), (100, 28)]:
        P(SEA, "dc_giant_clam", x, y, 3)
    P(SEA, "dc_anemone_garden", 110, 30, 4)
    # ---- the Lightwell of Tidelight: the city's oldest light
    P(SEA, "dc_oaren_lantern_shrine", 104, 42, 6)
    for (x, y) in [(94, 40), (112, 50)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)
    # ---- the Guest Mat: the few surface folk's corner, a bell-lantern and their crates
    P(SEA, "kf_supply_platform", 96, 72, 4)
    P(SEA, "pw_float_lantern", 82, 66, 4, solid=False)
    P(SEA, "kf_mooring_post", 100, 64, 4)
    # ---- the city's coral, round the terraces' edges
    for (x, y, n, h) in [(8, 26, "dc_staghorn_thicket", 5), (50, 8, "dc_pillar_coral", 5), (112, 40, "dc_staghorn_thicket", 5),
                         (40, 76, "dc_pillar_coral", 5), (14, 66, "dc_barrel_sponge", 4), (106, 66, "dc_staghorn_thicket", 5),
                         (76, 10, "dc_anemone_garden", 4)]:
        P(SEA, n, x, y, h)
    # the Grove Path's light-posts
    for (x, y) in [(54, 72), (66, 72)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_tidelight():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "coral")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
