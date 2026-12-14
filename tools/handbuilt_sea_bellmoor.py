"""
Hand-built Bellmoor (110x84): the Kelp Forest's town, level 60 (claude/underwater_zone_brief.md, the finishing list's
step 3).

Kyle, 10 Dec 2026: "we need actual towns going down a bit". The town rule: one town per area, on its own map, about 70%
of the area's quests from it, and populated. And: "underwater towns are mostly all Oaren people. Some surface dwellers
are allowed down there but very few". Bellmoor is an Oaren town of six woven kelp mats on top of the forest, in the
green-gold light, with lashed strands between them and the forest's depth below. The Deepcallers call it Bellmoor
because Fizzik moored his diving bell to its middle mat, and the Oaren let him; a handful of surface folk live in the
bells now, guests in somebody else's town. Kyle: "Bellmoor feels hard to see the people with that much green", so the
mats are woven litter with pale sand plazas, and the fronds only at their edges.

BUILT LIKE A SKY MAP (world/underwater_effects, the Kelp Forest's look): between the mats the drop is cut out of the
ground and the kelp backdrop shows through.

    the Landing Strand (55,82) <-> The Sunlit Canopy's Landing (12,44): arrive (55,76) coming in
    the Mooring: the middle mat, and the Air-Bell on it (the inn, the hearth): the surface folk's corner
    Fizzik's Workshop: the west mat, the pumps and the tanks, where new bells are built
    the Weavers' Mat: the north mat, where the Oaren weave the kelp the town floats on
    the Light Market: the east mat, where the Oaren trade in light, and Skeezle in everything else
    the Lightwell: the south-west mat, the Oaren's shrine, light-posts round a lantern-shrine
    the Castaways' Raft: the south-east mat, round a wrecked hull the Leeward Star's people sleep in

HARD CONTRACTS (world/portal_manager.py)
  portal   (55,82) <-> The Sunlit Canopy: arrive (55,76) here, (14,48) there
  NPC ids  kb_* (tools/build_sea_kelp_people.py) and the townsfolk (tools/townsfolk/bellmoor.py)
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_bellmoor"
NAME = "Bellmoor"
W, H = 110, 84
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(55, 82): "The Sunlit Canopy"}
ARRIVALS = [(55, 76)]
LATER_PORTALS = {}
START = (55, 76)

#: the town's mats: (polygon), each a raft of kelp moored to the forest's top
MATS = [
    [(36, 30), (54, 22), (74, 28), (78, 46), (68, 58), (44, 58), (32, 46)],                 # the Mooring
    [(4, 24), (22, 18), (30, 30), (26, 46), (8, 46)],                                       # Fizzik's Workshop
    [(38, 4), (62, 2), (78, 10), (72, 20), (50, 20), (36, 14)],                             # the Divers' Rafts
    [(84, 22), (104, 20), (108, 40), (98, 52), (84, 48), (82, 34)],                         # the Market Mat
    [(6, 56), (26, 52), (34, 64), (26, 76), (8, 72)],                                       # the Trolls' Raft
    [(80, 58), (100, 58), (106, 72), (90, 80), (76, 72)],                                   # the Castaways' Raft
    [(46, 68), (64, 68), (64, 83), (46, 83)],                                               # the Landing Strand
]
#: the strands between them: (points, half-width)
STRANDS = [([(26, 36), (36, 38)], 3.0), ([(56, 18), (56, 26)], 3.0), ([(76, 36), (84, 36)], 3.0),
           ([(30, 58), (40, 54)], 2.8), ([(68, 56), (80, 62)], 2.8), ([(55, 56), (55, 70)], 3.4)]

SKY = UW.sky("kelp")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts in MATS:
        out = np.minimum(out, _poly(gx, gy, pts) + 0.9 * _wob(gx, gy))
    for pts, hw in STRANDS:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw + 0.5 * _wob(gx * 1.4, gy * 1.4))
    return out


def sea(gx, gy):
    """The drop: the green deep between the mats. Extent > 0 is a fall into the forest."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(75, 60, 90, 70)]
#: kelp knots at the mats' edges
CORRUPT_PATCHES = [(10, 32, 4, 4), (100, 30, 4, 4), (92, 72, 4, 3)]
BURNED_PATCHES = []
#: pale sand plazas on every mat, so the people stand out (Kyle: "hard to see the people with that much green")
LAWN_PATCHES = [(56, 44, 10, 6), (94, 36, 7, 6), (18, 32, 6, 5), (58, 12, 9, 5), (18, 64, 6, 5), (90, 66, 7, 5)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.1
GRADE = None
TINT = (0.96, 1.02, 0.96)
DROP = None
GAPS = [("ell", 55, 76, 5, 4)]

ROADS = {
    # round the Air-Bell, which stands in the middle of the Mooring with the roads going round it
    "in":     ([(55, 82), (55, 50)], 2.4),
    "west":   ([(55, 50), (44, 46), (36, 38), (26, 36), (16, 34)], 2.2),
    "east":   ([(55, 50), (66, 46), (76, 36), (84, 36), (96, 36)], 2.2),
    "north":  ([(44, 46), (42, 32), (50, 22), (56, 18), (56, 10)], 2.2),
    "sw":     ([(46, 52), (40, 54), (30, 58), (18, 64)], 2.0),
    "se":     ([(64, 52), (68, 56), (80, 62), (90, 68)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the Air-Bell's people, moved in from the Canopy's Landing (tools/build_sea_kelp_people.py writes their records); the
#: townsfolk are placed by tools/build_townsfolk.py
NPC_POSITIONS = {
    "kb_bell_cook":     (52, 44),    # Bell-Cook Marta Oyelaran, the Air-Bell (the inn)
    "kb_bellwright":    (18, 30),    # Bellwright Fizzik Tallowbrass, in his workshop
    "kb_diver_rangi":   (60, 12),    # Rangi Tawhiri, on the Divers' Rafts
    "kb_bosun":         (90, 66),    # Bosun Pete Halloran, at the castaways' hull
    "kb_shadow_hunter": (16, 62),    # Shadow-Hunter Ama'zuri, on the Trolls' Raft
    "bm_trader":        (94, 30),    # the Market Mat's trader (bm_: kb_ is Kael's Bastion's)
    "bm_weaver":        (56, 10),    # the Weaver of the Mat, Bellmoor's eldest Oaren
    "bm_well_keeper":   (18, 62),    # the Keeper of the Lightwell
}

#: the current-keeper who sends you down the sea's currents to the other towns (tools/build_sea_currents.py writes the
#: record and the node; Kyle, 10 Dec 2026: "maybe a way to move between them")
KEEPERS = {"cur_bellmoor": (62, 78)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Bellmoor", 0, 0, W, H, None),
    ("The Mooring", 32, 22, 46, 36, None),
    ("Fizzik's Workshop", 2, 16, 30, 32, None),
    ("The Weavers' Mat", 34, 0, 46, 22, None),
    ("The Light Market", 80, 18, 30, 36, None),
    ("The Lightwell", 2, 50, 34, 28, None),
    ("The Castaways' Raft", 74, 56, 34, 26, None),
    ("The Landing Strand", 44, 62, 22, 22, None),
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


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Kelp Forest's town: goblin diving bells moored to kelp mats on top of the forest, "
                             "joined by lashed strands, the Deepcallers' home in the green-gold light.",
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

    # ---- the Mooring: the Air-Bell, the first and biggest, with its moorings and lanterns round it (Kyle's KP1)
    P(SEA, "kf_air_bell", 56, 37, 9)
    for (x, y) in [(40, 34), (72, 34), (44, 54), (68, 54)]:
        P(SEA, "kf_mooring_post", x, y, 4)
    for (x, y) in [(48, 46), (64, 46), (56, 52)]:
        P(SEA, "pw_float_lantern", x, y, 4, solid=False)
    P(SEA, "kf_gas_bladders", 38, 44, 3)
    # ---- Fizzik's Workshop: the pumps and the tanks, a half-built bell, the platform of parts
    P(SEA, "kf_air_bell", 14, 26, 7)
    P(SEA, "kf_air_pump", 22, 40, 5)
    P(SEA, "kf_air_pump", 8, 38, 4)
    P(SEA, "kf_supply_platform", 26, 26, 5)
    P(SEA, "pw_brass_heap", 12, 42, 3)
    # ---- the Weavers' Mat: the Oaren's looms, kelp trained on shell frames, baskets of fronds (Kyle's CP1 and KP1)
    for (x, y) in [(46, 10), (66, 10)]:
        P(SEA, "dc_trained_fan", x, y, 5)
    P(SEA, "dc_shell_bed", 56, 6, 4)
    P(SEA, "pw_pearl_basket", 58, 16, 2)
    P(SEA, "dc_oaren_lightpost", 40, 14, 5)
    P(SEA, "dc_oaren_lightpost", 74, 14, 5)
    # ---- the Light Market: the Oaren's lights and pearls, and Skeezle's platform at the end
    P(SEA, "dc_brain_coral_ring", 94, 30, 5)
    P(SEA, "dc_giant_clam", 102, 42, 3)
    P(SEA, "kf_supply_platform", 88, 46, 5)
    for (x, y) in [(86, 26), (104, 28)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)
    # ---- the Lightwell: the Oaren's shrine, light-posts round a lantern-shrine
    P(SEA, "dc_oaren_lantern_shrine", 18, 60, 6)
    for (x, y) in [(10, 58), (28, 60), (12, 70), (26, 72)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)
    # ---- the Castaways' Raft: the Leeward Star's people sleep in a wrecked hull lashed to the kelp
    P("assets/buildings/", "pw_castaway_hull", 92, 74, 8)
    P(SEA, "kf_mooring_post", 102, 64, 4)
    P(SEA, "pw_float_lantern", 82, 70, 4, solid=False)
    # ---- the Landing Strand: the way down to the canopy, lanterns either side
    for (x, y) in [(48, 72), (62, 72)]:
        P(SEA, "pw_float_lantern", x, y, 4, solid=False)
    # the kelp growing up through every mat
    for (x, y) in [(34, 30), (76, 50), (6, 28), (40, 6), (106, 36), (32, 66), (104, 70)]:
        P(SEA, "kf_kelp_stalk", x, y, 7)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_bellmoor():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "kelp")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
