"""
Hand-built Ribhold (144x84): the Drydock Reach's town, where the yard workers live (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "The yard workers": the town belongs to the shipwrights who build the Admiralty's warships, and
they're starting to ask what the ships are for.

Ribhold IS A HULL. Forty years ago the Admiralty laid down the biggest keel the Reach had ever seen, framed it, and
then stopped: the money went somewhere else, and the frames stood in their cradle at the head of the Long Slips with
nothing in them. The yard crews moved in. Now the whole town lives inside the hull that never launched: the keel is the
main street, the ribs stand down both flanks, and the bunks, the inn, the shops and the guild hall are packed in
between the frames. The bow points east down the Long Slips, the way the hull was meant to go, and that's the town's
door out to the yards.

Bracewell is a slope, Lanternhang a wheel, Kindlewatch rings, Rodhaven canals, Wardenrise split down the middle.
Ribhold is a SHIP.

    the bow (143,42) <- the Drydock Reach (66,100), the spine's west root
    The Stern ........... west: the Keel Guild's hall, where the crews meet, and the oldest bunks
    The Midships ........ the middle: the inn, the cookhouse, the bunkhouses, the well
    The Forward Frames .. east: the shipwright's shed, the forge, the chandlery, the Admiralty's office
    The Stem ............ the bow: the town's door, and the skiff tower at the very tip

HARD CONTRACTS (world/portal_manager.py)
  portals  the Drydock Reach (143,42), the bow
  NPC ids  rb_*: written by tools/build_drydock_reach_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_ribhold"
NAME = "Ribhold"
W, H = 144, 84
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (BLD, SKP, CSP)

PORTALS = {(143, 42): "The Drydock Reach"}
ARRIVALS = [(137, 42)]
LATER_PORTALS = {}
START = (137, 42)

#: the hull, from the stern (flat transom, west) to the bow (pointed, east), on the keel line y = KEEL_Y
KEEL_Y = 42.0
STERN_X, MAX_X, BOW_X = 14.0, 54.0, 132.0
MAX_HALF, STERN_HALF = 30.0, 24.0
#: the cradle's quay round the hull: the island is the hull plus this much
QUAY = 6.0


def _wob(gx, gy, amp=1.0):
    return amp * (1.0 * _puff(gx, gy, 2.9) + 0.4 * np.sin(0.43 * gx + 0.23 * gy) + 0.3 * np.sin(0.57 * gy - 0.31 * gx))


def hull_half(gx):
    """The hull's half-width at x: widest amidships, a fair curve to the bow, a gentle taper to a flat stern."""
    gx = np.asarray(gx, float)
    t = np.clip((gx - MAX_X) / (BOW_X - MAX_X), 0.0, 1.0)
    fwd = MAX_HALF * (1.0 - t ** 1.7)                    # a fair run forward that comes to a point at the stem
    aft = MAX_HALF - (MAX_X - gx) * (MAX_HALF - STERN_HALF) / (MAX_X - STERN_X)
    return np.where(gx >= MAX_X, fwd, aft)


def hull_field(gx, gy):
    """Negative inside the hull, in tiles."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    side = np.abs(gy - KEEL_Y) - hull_half(gx)
    stern = STERN_X - gx
    bow = gx - BOW_X
    return np.maximum.reduce([side, stern, bow])


def land_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    c = hull_field(gx, gy) - QUAY + 0.8 * _wob(gx, gy)
    # the bow's ramp runs out to the map's east edge: the door down to the Long Slips
    c = np.minimum(c, _seg_dist(gx, gy, [(128, KEEL_Y), (148, KEEL_Y)]) - 4.0)
    return c


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = land_raw(gx, gy)
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


#: the Reach's working daylight
SKY = {"far": "sky_far_day", "parallax": 0.30, "drift": 5.0, "wisps": 0.45, "sun": 0.45, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.62, "side_col": (118, 106, 96), "lip_light": 22.0}

RIVERS = []
FORDS = []
LAKES = {}
DEEP_SHRINK = {}

_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


EXTRA_MATERIALS = {
    # the hull's floor: the planking the crews laid themselves, over the frames, old and worn
    "rb_deck":  ("rb_deck", _tile("sky/ground/sk_deck_planks", rec=(30, 0.36, 0.78))),
    # the cradle's quay round the hull: yard setts, like the Reach's own
    "rb_quay":  ("rb_quay", _tile("underforge/ground/uf_yard_setts")),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    land = 1.0 - smoothstep(-1.5, 0.5, land_raw(gx, gy))
    inside = 1.0 - smoothstep(-0.8, 0.6, hull_field(gx, gy))
    # the keel road is the yards' own setts (the sheet's road), so a dark strip of boards doesn't run down the middle
    on_road = smoothstep(-0.6, 0.6, road_dist(gx, gy))
    return {
        "rb_quay": (4.0 * (1 - inside) * land - 0.4).astype(np.float32),
        "rb_deck": (4.0 * inside * (1 - on_road) * land - 0.4).astype(np.float32),
    }


ISLETS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(136, 42, 5, 4)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.96, 1.02)
DROP = None
GAPS = [("ell", 141, 42, 4, 3)]

#: the frame stations: a rib on each flank at each, standing on the quay's rim round the town
FRAMES_X = [26, 38, 50, 62, 74, 86, 98, 110, 122]

ROADS = {
    "keel":   ([(16, KEEL_Y), (60, KEEL_Y), (100, KEEL_Y), (143, KEEL_Y)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Ribhold's people (tools/build_drydock_reach_people.py writes their records)
NPC_POSITIONS = {
    # the Stem: the bow
    "rb_bow_warden":      (132, 38),   # keeps the bow, and the gangway down to the Long Slips
    "rb_skymaster":       (120, 36),   # the skiff tower and the flight point
    # the Forward Frames
    "rb_overseer":        (104, 60),   # the Admiralty's man in Ribhold, beside the one gold door in town
    "rb_smith":           (104, 28),   # the forge
    "rb_wright":          (88, 28),    # the shipwright's shed: the master shipwright
    "rb_chandler":        (86, 52),    # the chandlery: rope, pitch, lamp oil and everything else
    "mailbox_rb":         (96, 46),
    "rb_riveter":         (112, 46),   # a riveter who lost a hand to the flagship
    # the Midships
    "rb_innkeeper":       (62, 30),    # the Dry Berth
    "pt_ribhold_cook":    (74, 30),    # the cookhouse: cooking and fishing
    "pt_ribhold_herbs":   (48, 60),    # the herb boxes on the bunkhouse roofs: herbalism and alchemy
    "rb_bunkmother":      (62, 56),    # keeps the bunkhouses, and knows everybody
    "rb_earthborn":       (74, 56),    # an Earthborn rigger, apprenticed to the yards
    "rb_sailmaker":       (80, 46),
    "rb_trainer":         (52, 46),    # the yard's drillmaster (the class trainer)
    # the Stern
    "rb_guild_steward":   (30, 38),    # the Keel Guild's steward, who speaks for the crews
    "rb_old_wright":      (24, 50),    # laid this keel forty years ago, and lives at its stern
    "rb_tallyman":        (36, 30),    # the Guild's tallyman: what the crews are paid, and what they're owed
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [("Ribhold", 0, 0, W, H, None),
            ("The Stern", 0, 0, 40, H, None),
            ("The Midships", 40, 0, 44, H, None),
            ("The Forward Frames", 84, 0, 34, H, None),
            ("The Stem", 118, 0, 26, H, None)]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The yard workers' town, built inside the frames of a great hull that was laid down "
                             "forty years ago and never launched. The keel is the main street; the bow points down "
                             "the Long Slips.",
                             "Caelora - The Drydock Reach", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True
    return L


_PROP_INDEX = {}


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    if not _PROP_INDEX:
        import glob
        for path in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(path)[:-4], os.path.dirname(path) + "/")
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    def D(n, x, y, h):
        L.deco(n, x, y, h, path_dir=_dir(n))

    # ---- the frames: a rib standing on each flank at every frame station, the hull's skeleton round the town.
    #      Drawn as decoration on the hull's edge: they're the walls the town never got.
    for x in FRAMES_X:
        half = float(hull_half(x))
        if half < 6:
            continue
        # on the quay's rim, outside the deck: behind the town on the north flank, in front of it on the south
        D("na_scaffold_tower", x, int(round(KEEL_Y - half - QUAY + 4)), 10)
        D("na_scaffold_tower", x, int(round(KEEL_Y + half + QUAY - 1)), 10)
    # the stern post and the stem: the hull's two ends, taller than the frames
    D("ae_mast", int(STERN_X) + 2, int(KEEL_Y) - 2, 12)
    D("ab_ship_ribs", int(BOW_X) - 6, int(KEEL_Y) - 10, 10)
    # ---- the Stern: the Keel Guild's hall across the transom, the oldest bunks, the old wright's corner
    P("bb_warehouse", 26, 32, 11)
    P("bd_brigand_hall", 24, 60, 9)
    P("bb_counting_house", 40, 24, 9)
    P("ae_crystal_crates", 18, 46, 3)
    # ---- the Midships: the Dry Berth, the cookhouse, the bunkhouses, the well, the herb boxes
    P("bb_harbour_inn", 58, 24, 14)
    P("tb_cookhouse", 76, 24, 11)
    P("ek_boathouse", 56, 66, 10)
    P("bd_boat_shed", 70, 68, 10)
    P("bd_well_house", 64, 50, 6)
    P("tb_herb_garden", 38, 66, 8)
    P("mg_rain_barrel", 82, 36, 3)
    # ---- the Keel: stalls and carts down both sides of the main street, iron lamps, the riggers' benches
    for (n, x, y, h) in [("cs_fruit_stall", 48, 37, 4), ("dh_stall_fish", 56, 37, 4), ("cs_bakery_cart", 74, 37, 4),
                         ("dh_stall_cloth", 82, 37, 4), ("ab_workbench", 100, 37, 3), ("dh_handcart", 108, 37, 3),
                         ("cs_supply_cart", 50, 50, 3), ("cs_washing_line", 78, 51, 4), ("ab_workbench", 86, 51, 3),
                         ("dh_handcart", 94, 51, 3), ("cs_supply_cart", 110, 50, 3)]:
        P(n, x, y, h, nudge=1)
    for i, x in enumerate((40, 64, 88, 112)):
        P("dw_iron_lamp", x, 38 if i % 2 == 0 else 48, 4, nudge=1)
    # washing strung between the bunkhouses
    P("cs_washing_line", 46, 74, 4, nudge=1)
    P("cs_washing_line", 64, 76, 4, nudge=1)
    P("cs_washing_line", 32, 70, 4, nudge=1)
    # ---- the Forward Frames: the shipwright's shed, the forge, the chandlery, the Admiralty's office
    P("gob_shipwright", 88, 22, 11)
    P("di_crane_warehouse", 104, 22, 11)
    P("bd_warehouse", 88, 60, 10)
    P("ae_house_small", 102, 58, 10)         # the Admiralty's office: the only gold door in Ribhold
    P("ae_banner", 108, 56, 5)
    P("ab_rivet_bin", 114, 52, 3)
    P("ab_plate_shelves", 96, 36, 4)
    # ---- the Stem: the skiff tower at the bow's tip, the gangway's winch
    P("bb_harbourmaster_tower", 114, 30, 14)
    P("bd_winch_house", 118, 54, 9)
    P("gob_dock_office", 128, 50, 7)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.10, "breathe": 0.04}
SCREEN_PARTICLES = {"sprites": ["p_smoke_grey"], "count": 3, "size": 0.4, "fall": 3, "wind": 12, "sway": 6, "spin": 8}


def generate_ribhold():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
