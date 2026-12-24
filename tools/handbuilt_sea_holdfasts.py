"""
Hand-built The Holdfasts (150x120): the last of the Kelp Forest's three maps, level 60 (claude/underwater_zone_brief.md).

The forest floor, where the giant kelp is anchored: dark silt and rock gripped by holdfasts, root-knots as big as
houses, the stalks going up out of sight into the green. Little light gets down here. The Brine Court has dug in on
the floor in two outposts, and at the south the floor ends at the Brink, the edge of the great reef wall that falls
away to the Deep Coral.

ORIENTATION FOLLOWS THE OVERWORLD: down from the Kelp Halls' Hollow, so you come in at the top, and the forest ends at
the Brink to the south.

    the Root-Stair (40,1) <-> The Kelp Halls' way down (70,118): arrive (40,6) coming down
    the Holdfasts: the root-knots in the middle of the floor
    the Crowned Eel Camp, west, and the Tide-Spire Outpost, east: the Brine Court's two outposts
    the Silt Fields, south-west
    the Brink, south: the edge of the great reef wall, and the way down it to the Deep Coral (100,110), gated on
               the third breath

HARD CONTRACTS (world/portal_manager.py)
  portal   (40,1) <-> The Kelp Halls: arrive (40,6) here, (70,112) there
"""



import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_holdfasts"
NAME = "The Holdfasts"
W, H = 150, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(40, 1): "The Kelp Halls", (100, 110): "The Reef Wall", (126, 34): "The Tide-Spire"}
ARRIVALS = [(40, 6), (100, 104), (126, 31)]
#: over the Brink and down the great reef wall is a portal now (above), gated by the third breath
LATER_PORTALS = {}
START = (40, 6)

#: the Brink: the floor ends and the reef wall falls away (south), and fissures in the silt
BRINK_Y = 112.0
FISSURES = [(70, 62, 7, 3), (118, 84, 4, 6)]

SKY = UW.sky("kelp")


def land_field(gx, gy):
    """The floor is the whole map down to the Brink's ragged edge; the fissures are cut out of it."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = (gy - BRINK_Y + 3.0 * np.sin(gx * 0.11 + 0.7) + 1.6 * np.sin(gx * 0.27)) * 1.0
    # the Brink's lip reaches out where the way down is
    out = np.minimum(out, np.hypot(gx - 100, gy - 108) - 5.5)
    for (cx, cy, rx, ry) in FISSURES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry)
    return out


def sea(gx, gy):
    """The drop: past the Brink, and down the fissures. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: the holdfasts: root-knots of the giant kelp, rock-hard, as big as houses
MESAS = [(62, 38, 7, 5, 10), (92, 30, 6, 4, -15), (84, 72, 8, 5, 0), (48, 86, 6, 4, 20), (126, 64, 5, 7, 0),
         (24, 40, 5, 4, 0), (108, 96, 5, 3, 0)]
RIDGES = []
#: kelp thickets where the forest is still too dense to swim through, round the floor's edges
WOODS = [(6, 60, 10, 60, 0, 0.4), (146, 50, 10, 50, 0, 1.3), (75, 2, 70, 6, 0, 2.1)]
BELTS = []
#: open floor round the Root-Stair, where you come down
CLEARINGS = [(40, 12, 10, 8)]
#: silt where the floor is soft
CORRUPT_PATCHES = [(30, 96, 16, 8), (64, 104, 10, 5)]
#: the outposts' trampled ground
BURNED_PATCHES = [(30, 66, 10, 7), (116, 40, 10, 7)]
#: a few threads of light that make it all the way down
LAWN_PATCHES = [(52, 54, 4, 3), (98, 52, 3, 3)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.35
GRADE = None
#: the darkest of the kelp: little light reaches the floor
TINT = (0.66, 0.80, 0.80)
DROP = None
GAPS = [("ell", 40, 6, 5, 4)]

ROADS = {
    "stair":   ([(40, 2), (44, 24), (56, 50), (76, 56), (100, 54), (116, 44)], 2.6),
    "west":    ([(56, 50), (40, 62), (30, 66)], 2.4),
    "south":   ([(76, 56), (88, 86), (100, 104)], 2.4),
    "silt":    ([(40, 62), (34, 92), (60, 100), (88, 86)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

NPC_POSITIONS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Holdfasts", 0, 0, W, H, None),
    ("The Root-Stair", 28, 0, 30, 24, None),
    ("The Crowned Eel Camp", 12, 52, 34, 28, None),
    ("The Tide-Spire Outpost", 100, 28, 34, 30, None),
    ("The Silt Fields", 12, 82, 56, 26, None),
    ("The Brink", 70, 92, 60, 28, None),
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
                             "The kelp forest's floor: dark silt and rock gripped by holdfasts as big as houses, the "
                             "Brine Court's outposts, and the Brink, where the great reef wall falls away.",
                             "Eastern Kingdoms - The Eastern Sea", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    return L


def dress(L):
    def P(d, n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=d, **kw)

    # the Tide-Spire's door (tools/handbuilt_sea_dungeons.py): two old columns either side of the way in
    P(SEA, "kf_ancient_column", 122, 33, 7, solid=False)
    P(SEA, "kf_ancient_column", 130, 33, 7, solid=False)

    AZP, FEP, DHP = "assets/tiles/azshara/props/", "assets/tiles/feralas/props/", "assets/tiles/dawnhaven/props/"
    kelp_walls(L)
    # the giant holdfasts gripping the floor (Kyle's KP1), with stalks going up out of every one, out of sight
    for (cx, cy, rx, ry, _r) in MESAS:
        for k, (dx, dy) in enumerate(((-rx, 0), (rx, 0), (0, -ry), (0, ry))):
            P(SEA, "kf_holdfast" if k % 2 == 0 else "kf_kelp_stalk", int(cx + dx * 1.1), int(cy + dy * 1.2),
              6 if k % 2 == 0 else 9, nudge=2)
    # ---- the Crowned Eel Camp: the Brine Court's tents round a shrine
    P(SEA, "kf_naga_war_tent", 22, 64, 6)
    P(SEA, "kf_naga_war_tent", 36, 60, 6)
    P(SEA, "kf_naga_shrine", 30, 72, 6)
    P(SEA, "kf_court_banner", 26, 56, 5)
    P(SEA, "kf_court_banner", 38, 70, 5)
    P(DHP, "dh_naga_totem", 18, 72, 5)
    P(DP, "grotto_naga_rune_stone", 42, 64, 3)
    # ---- the Tide-Spire Outpost: a watch on the floor with a spire of naga columns
    P(SEA, "kf_naga_war_tent", 108, 38, 6)
    P(SEA, "kf_naga_war_tent", 124, 42, 6)
    P(SEA, "kf_ancient_column", 114, 32, 7)
    P(SEA, "kf_ancient_column", 120, 32, 7)
    P(SEA, "kf_ancient_column", 117, 28, 8)
    P(DP, "grotto_naga_warrior_statue", 116, 48, 6)
    P(SEA, "kf_court_banner", 104, 46, 5)
    P(DHP, "dh_naga_totem", 128, 50, 5)
    # ---- the floor's life: barnacled rock, the odd clam, and the Silt Fields' anemones
    for (x, y, n, h) in [(30, 94, "sea_anemone_bed", 3), (52, 98, "sea_barnacle_rock", 3), (70, 46, "sea_glow_clam", 3),
                         (92, 64, "kf_urchin_barren", 3), (60, 74, "kf_abalone", 3), (84, 100, "sea_anemone_bed", 3),
                         (40, 88, "kf_fallen_stalk", 3), (56, 90, "kf_urchin_barren", 3), (78, 80, "kf_fallen_stalk", 3)]:
        P(SEA, n, x, y, h)


def kelp_walls(L, spacing=2.6, seed=917):
    """THE WALLS (Kyle: "dont make it all...uniform. and boring"). The painted kelp beyond the halls is ground; on its
    own it reads as more floor. So every wall tile near a hall carries a tall stalk, drawn but not solid (the wall's
    own collision does the blocking), a ragged front rank of giant kelp round every hall, the farther stalks shorter
    as they go back into the dark."""
    import random
    from tools.handbuilt_central_barrens import _aspect
    rnd = random.Random(seed)
    z = L.z
    walk = np.array([[z.is_walkable(x, y) for x in range(W)] for y in range(H)])
    from scipy import ndimage
    dist = ndimage.distance_transform_edt(~walk)          # tiles from the nearest walkable tile
    looks = [(SEA + "kf_kelp_stalk.png", 1.0), (SEA + "kf_kelp_stalk.png", 1.0), (SEA + "sea_kelp_clump.png", 1.0)]
    y = 0.5
    n = 0
    while y < H:
        x = 0.5
        while x < W:
            ix, iy = int(x + rnd.uniform(-1.0, 1.0)), int(y + rnd.uniform(-1.0, 1.0))
            if 0 <= ix < W and 0 <= iy < H and not walk[iy, ix] and 1.6 < dist[iy, ix] < 6.5 \
                    and z.get_interaction(ix, iy) is None and sea(np.array([ix + 0.5]), np.array([iy + 0.5]))[0] < 0:
                path, _k = looks[rnd.randrange(len(looks))]
                h = int(round(9 - dist[iy, ix] * 0.6 + rnd.uniform(-1, 1)))
                w = max(1, round(h * _aspect(path)))
                z.add_landmark(path, ix - w // 2, iy - h + 1, w, h, solid=False)
                n += 1
            x += spacing
        y += spacing
    L.kelp_walls = n


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_holdfasts():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "kelp")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
