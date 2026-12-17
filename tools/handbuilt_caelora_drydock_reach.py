"""
Hand-built Drydock Reach (226x200), levels 40-47: the Admiralty's shipyards, where the high road and the low road fork
again, toward the Celestial Expanse (project doc claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "Hulls in the sky", "The yard workers", "Two wings". The Reach is where the Ascendancy builds its
new fleet: the anchor crystals torn out of the Tilting Fields go into the keels, the Thunderwell's lightning charges
them, and the Reach's own last windwood is felled for the frames. The fleet is meant to take the World Tree. The people
who build it are starting to work that out.

ONE IDENTITY, ONE SHAPE: a fishbone of slipways. One long built island, the Long Slips, runs west to east across the
middle of the map, and off it on both sides the slipways reach out over the drop like the teeth of a comb, each ending
in a cradle with a half-built warship sitting in it over nothing. Round the spine the islands have all been turned into
yards: the Timberyards and the Felling to the west, where the windwood comes from; the Breakers' Yard to the north,
where old hulls are cut up for their fittings; the Foundry to the east, all soot and slag; the Admiralty Academy on its
terraces in the north-east; and in the south the Great Slip, a dock big enough for the flagship, half built in its
cradle, with the Admiralty Yards (the dungeon, two wings) under it.

    The Timberyards ....... north-west: where the March road comes in, log stacks and saw rigs on sawdust (40-41)
    The Felling ........... south-west: the last stand of windwood, being cut down for keels (40-42)
    The Long Slips ........ the spine and its slipways, a hull in every cradle; Ribhold's door at its west root (41-43)
    The Breakers' Yard .... north: condemned hulls broken up for parts, scrap and scavengers (42-44)
    The Foundry ........... east: furnaces and casting floors on soot and slag; the road on to the Expanse (43-44)
    The Admiralty Academy . north-east: the officers' school on its terraces, drill yards and lecture halls (44-45)
    The Great Slip ........ south: the flagship's dock and the Admiralty Yards' two doors (45-47)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Veyrward March (0,40); the Celestial Expanse (225,96); Ribhold (66,100)
  portals  the Hollow Bole (14,186); the Ballast Hold (110,4); the Slag Run (219,126)
  portals  the Admiralty Yards' two wings: the Slipways (104,193), the Flagship (150,189) at the flagship's foot
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_drydock_reach"
NAME = "The Drydock Reach"
W, H = 226, 200
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (SKP, CSP, BLD)

SLIPWAYS_WING = "The Admiralty Yards: The Slipways"
FLAGSHIP_WING = "The Admiralty Yards: The Flagship"

PORTALS = {(0, 40): "The Veyrward March", (225, 96): "The Celestial Expanse", (66, 100): "Ribhold",
           (14, 186): "The Hollow Bole", (110, 4): "The Ballast Hold", (219, 126): "The Slag Run",
           (104, 193): SLIPWAYS_WING, (150, 189): FLAGSHIP_WING}
ARRIVALS = [(5, 40), (220, 96), (71, 100), (14, 181), (110, 9), (214, 124), (104, 188), (150, 193)]
LATER_PORTALS = {}
START = (5, 40)

# ---------------------------------------------------------------- the islands
TIMBER = [(4, 16), (40, 8), (60, 22), (62, 62), (50, 80), (20, 84), (4, 66)]
FELLING = [(4, 104), (36, 96), (58, 110), (60, 150), (50, 186), (18, 194), (4, 166)]
#: the Long Slips: one long built island, straight-edged, west to east across the middle
SPINE = [(62, 92), (166, 92), (168, 108), (62, 108)]
BREAKERS = [(72, 8), (150, 6), (156, 24), (146, 44), (98, 46), (74, 38)]
ACADEMY = [(176, 12), (198, 12), (198, 6), (220, 6), (222, 36), (214, 50), (186, 52), (176, 44)]
FOUNDRY = [(178, 70), (220, 66), (222, 128), (190, 134), (176, 112)]
GREAT_SLIP = [(88, 160), (126, 158), (128, 152), (174, 152), (176, 158), (206, 160), (208, 196), (86, 196)]
#: the graving pit: the flagship's berth in the middle of the Great Slip, floored with iron plate
GRAVING_PIT = [(130, 158), (170, 158), (172, 190), (128, 190)]
ISLANDS = (TIMBER, FELLING, SPINE, BREAKERS, ACADEMY, FOUNDRY, GREAT_SLIP)
#: built, not grown: these keep straight edges
_BUILT = (SPINE, ACADEMY, GREAT_SLIP)

#: the slipways: piers off the spine, each ending in a cradle platform with a hull in it
SLIPS_N = [82, 104, 126, 148]
SLIPS_S = [93, 115, 137, 159]
SLIP_N_END, SLIP_S_END = 64, 136


def _slip_segments():
    out = []
    for x in SLIPS_N:
        out.append(([(x, 94), (x, SLIP_N_END)], 3.0))
    for x in SLIPS_S:
        out.append(([(x, 106), (x, SLIP_S_END)], 3.0))
    return out


def _cradle_pads():
    pads = []
    for x in SLIPS_N:
        pads.append([(x - 6, SLIP_N_END - 6), (x + 6, SLIP_N_END - 6), (x + 6, SLIP_N_END + 3), (x - 6, SLIP_N_END + 3)])
    for x in SLIPS_S:
        pads.append([(x - 6, SLIP_S_END - 3), (x + 6, SLIP_S_END - 3), (x + 6, SLIP_S_END + 6), (x - 6, SLIP_S_END + 6)])
    return pads


SLIP_SEGS = _slip_segments()
CRADLES = _cradle_pads()

#: the lobes, each with a cache behind its cover (tools/build_drydock_reach_secrets.py)
LOBES = [
    ([(126, 46), (138, 44), (140, 54), (128, 56)], 0.4),
    ([(36, 192), (46, 190), (46, 199), (36, 199)], 0.3),
    ([(210, 0), (222, 0), (222, 8), (210, 8)], 0.3),
]
NECKS = [
    ([(10, 40), (-4, 40)], 3.0),                 # the March road, run out to the map's west edge
    ([(214, 96), (230, 96)], 3.0),               # the road on to the Celestial Expanse
    ([(14, 184), (14, 196)], 2.8),               # the Hollow Bole's mouth at the Felling's foot
    ([(110, 12), (110, 2)], 2.8),                # the Ballast Hold's ramp at the Breakers' north tip
    ([(132, 44), (132, 50)], 2.6),
    ([(40, 188), (40, 196)], 2.6),
    ([(216, 12), (216, 4)], 2.6),
] + SLIP_SEGS
#: the spans between the yards: gantry bridges of timber and iron
BRIDGES = [
    ([(56, 66), (68, 94)], 2.8),                 # the Timberyards to the spine's root
    ([(56, 124), (68, 106)], 2.8),               # the Felling to the spine's root
    ([(26, 82), (26, 100)], 2.6),                # the Timberyards to the Felling
    ([(60, 30), (76, 30)], 2.6),                 # the Timberyards to the Breakers' Yard
    ([(152, 24), (176, 26)], 2.6),               # the Breakers' Yard to the Academy
    ([(166, 100), (180, 100)], 3.0),             # the spine's east end to the Foundry
    ([(198, 50), (198, 70)], 2.6),               # the Academy down to the Foundry
    ([(198, 130), (198, 158)], 2.8),             # the Foundry to the Great Slip
    ([(54, 172), (90, 176)], 2.6),               # the Felling to the Great Slip: the long span
]
MESAS = []
LINKS = []


def _wob(gx, gy, amp=1.0):
    return amp * (1.4 * _puff(gx, gy, 3.1) + 0.6 * np.sin(0.41 * gx + 0.19 * gy) + 0.5 * np.sin(0.61 * gy - 0.29 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 2.3) + 0.5 * amp * _puff(gx, gy, 3.5),
            gy + amp * _fbm(gx, gy, 4.9) + 0.5 * amp * _puff(gx, gy, 6.1))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.2)
    wild = np.minimum.reduce([_poly(wx, wy, P) for P in ISLANDS if P not in _BUILT]) + _wob(gx, gy)
    built = np.minimum.reduce([_poly(gx, gy, P) for P in _BUILT]) + 0.2 * _wob(gx, gy)
    c = np.minimum(wild, built)
    for P in CRADLES:
        c = np.minimum(c, _poly(gx, gy, P) + 0.1 * _wob(gx, gy))
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    return c


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


_GRID_R = 4
_CACHE = {}


def _cached(name, fn):
    if name not in _CACHE:
        xs = (np.arange((W + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        ys = (np.arange((H + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        GX, GY = np.meshgrid(xs, ys)
        _CACHE[name] = np.asarray(fn(GX, GY), np.float32)
    return _CACHE[name]


def _sample(arr, gx, gy):
    from scipy.ndimage import map_coordinates
    fx = (np.asarray(gx, float) + 2.0) * _GRID_R - 0.5
    fy = (np.asarray(gy, float) + 2.0) * _GRID_R - 0.5
    shp = np.shape(fx)
    return map_coordinates(arr, [np.ravel(fy), np.ravel(fx)], order=1, mode="nearest").reshape(shp)


def _smoothed(name, raw, tiles):
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(raw(GX, GY), np.float32), tiles * _GRID_R, mode="nearest")
    return _cached(name, fn)


def rock_field(gx, gy):
    return _sample(_smoothed("rock", _rock_raw, 1.0), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 2.0)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: a clear working sky, smoke drifting off the Foundry: the undersides dark, the light warm
SKY = {"far": "sky_far_day", "parallax": 0.30, "drift": 5.0, "wisps": 0.45, "sun": 0.45, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.62, "side_col": (118, 106, 96), "lip_light": 22.0}


def plaza_field(P, wp):
    """The gantry spans, over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


# ---------------------------------------------------------------- the ground
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


GROUNDS = {
    "slip":     "sky/ground/sk_deck_planks",               # the slipways and their cradles: timber decking
    "setts":    "underforge/ground/uf_yard_setts",         # the spine and the Great Slip: yard setts
    "sawdust":  "caelora/ground/cs_garrison_yard",          # the Timberyards: sawdust and trodden sand
    "cleared":  "sky/ground/sk_farm_earth",                # the Felling: the ground where the windwood stood
    "scrap":    "gallery_zero/ground/gz_dig_boards",       # the Breakers' Yard: broken-up hull boards
    "rust":     "underforge/ground/uf_soot_stone",         # the Breakers' Yard: soot and old iron
    "soot":     "underforge/ground/uf_soot_stone",         # the Foundry: soot
    "slag":     "sky/ground/ab_slag_stone",                # the Foundry: slag, still warm
    "marble":   "sky/ground/ae_marble_cobbles",            # the Academy's terraces
    "drill":    "caelora/ground/cs_garrison_yard",         # the Academy's drill yards
    "plate":    "underforge/ground/uf_soot_stone",         # the graving pit: the flagship's berth, black with use
}
EXTRA_MATERIALS = {f"dd_{k}": (f"dd_{k}", _tile(v)) for k, v in GROUNDS.items()}
#: the Breakers' rust is the Foundry's soot, warmed toward old iron so the two yards don't read as one
EXTRA_MATERIALS["dd_rust"] = ("dd_rust", _tile(GROUNDS["rust"], rec=(22, 0.34, 0.92)))
#: sawdust is paler and warmer than the drill yards' sand
EXTRA_MATERIALS["dd_sawdust"] = ("dd_sawdust", _tile(GROUNDS["sawdust"], rec=(36, 0.42, 1.08)))
#: the slipways' decking, darkened with grease and weather so the hulls stand out against it
EXTRA_MATERIALS["dd_slip"] = ("dd_slip", _tile(GROUNDS["slip"], rec=(30, 0.36, 0.78)))
#: the graving pit is soot stone taken cold and dark, so it doesn't read as the Foundry's floor (iron plate was a grid
#: of identical plates: a repeating motif, which Kyle has ruled out)
EXTRA_MATERIALS["dd_plate"] = ("dd_plate", _tile(GROUNDS["plate"], rec=(220, 0.12, 0.62)))
#: the Academy's marble a shade warmer and darker, so the terraces don't glare
EXTRA_MATERIALS["dd_marble"] = ("dd_marble", _tile(GROUNDS["marble"], rec=(38, 0.14, 0.86)))


def _region(gx, gy, poly, soft=4.0):
    from tools.bake_ashenvale import smoothstep
    return 1.0 - smoothstep(-soft, 1.0, _poly(gx, gy, poly))


def _any_seg(gx, gy, segs):
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in segs:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    core = smoothstep(-0.6, 0.6, rd)
    over_gap = smoothstep(-1.5, 0.5, rock_field(gx, gy))
    land = (1 - core) * (1 - over_gap)
    n = P.noise(5.0, "dd_mix", octaves=2)
    a = smoothstep(0.42, 0.62, n)
    # the slipways and cradles: decking, all of it, path or not
    slip = 1.0 - smoothstep(-0.6, 0.8, np.minimum(_any_seg(gx, gy, SLIP_SEGS),
                                                  np.minimum.reduce([_poly(gx, gy, c) for c in CRADLES])))
    spine = _region(gx, gy, SPINE, 1.2) * (1 - slip)
    timber = _region(gx, gy, TIMBER)
    felling = _region(gx, gy, FELLING)
    breakers = _region(gx, gy, BREAKERS)
    foundry = _region(gx, gy, FOUNDRY)
    academy = _region(gx, gy, ACADEMY, 1.5)
    great = _region(gx, gy, GREAT_SLIP, 1.5)
    # the Academy: marble terraces with two drill yards set into them, square-cornered
    def _box(x0, y0, x1, y1, soft=0.8):
        dx = np.maximum(x0 - gx, gx - x1)
        dy = np.maximum(y0 - gy, gy - y1)
        return 1.0 - smoothstep(-soft, soft, np.maximum(dx, dy))
    drill = np.maximum(_box(180, 30, 196, 42), _box(202, 14, 216, 26))
    # the Foundry: slag only where it's thrown out, round the furnaces and the crucible
    # each spill runs out from its furnace along the ground's fall and tears at the edges: warped hard and thrown
    # downhill (south and toward the drop), so none of them reads as a circle
    hot = np.zeros_like(gx, dtype=np.float32)
    hx, hy = _warp(gx, gy, 3.4)
    for (fx, fy, r, sx, sy) in [(188, 80, 6.5, -1.0, 4.0), (212, 76, 6.5, 2.0, 5.0), (186, 104, 5.0, -3.0, 3.0),
                                (200, 90, 4.0, 1.0, 3.0)]:
        d = np.minimum(np.hypot(hx - fx, (hy - fy) * 1.3), _seg_dist(hx, hy, [(fx, fy), (fx + sx, fy + sy)]) + 1.5)
        d = d + 2.4 * _fbm(gx, gy, 3.9) + 1.2 * _puff(gx, gy, 6.7)
        hot = np.maximum(hot, 1.0 - smoothstep(r - 2.5, r + 0.5, d))
    # the Breakers' Yard: a few big patches of broken-up hull boards on old iron
    nb = P.noise(16.0, "dd_breakers", octaves=2)
    boards = smoothstep(0.50, 0.60, nb)
    pit = _region(gx, gy, GRAVING_PIT, 0.8)
    out = {
        "dd_slip": (5.0 * slip * (1 - over_gap) - 0.4).astype(np.float32),
        "dd_setts": (4.0 * np.maximum(spine, great * (1 - pit)) * (1 - over_gap) - 0.6).astype(np.float32),
        "dd_plate": (5.0 * pit * (1 - over_gap) - 0.5).astype(np.float32),
        "dd_sawdust": (3.2 * timber * smoothstep(0.35, 0.55, n) * land - 0.9).astype(np.float32),
        "dd_cleared": (3.0 * felling * smoothstep(0.52, 0.68, n) * land - 1.0).astype(np.float32),
        "dd_scrap": (3.6 * breakers * boards * land - 0.8).astype(np.float32),
        "dd_rust": (3.4 * breakers * (1 - boards) * land - 0.8).astype(np.float32),
        "dd_soot": (3.4 * foundry * (1 - hot) * land - 0.8).astype(np.float32),
        "dd_slag": (4.0 * foundry * hot * land - 0.6).astype(np.float32),
        "dd_marble": (4.0 * academy * (1 - drill) * (1 - over_gap) - 0.6).astype(np.float32),
        "dd_drill": (4.4 * academy * drill * land - 0.6).astype(np.float32),
    }
    return out


ISLETS = []
LAKES = {"pools": [(204, 108, 3, 2, 0.0, 0.6)]}                 # the Foundry's quench pond
DEEP_SHRINK = {"pools": 4.0}
RIVERS = []
FORDS = []
#: the Felling's windwood, what's left of it
WOODS = []
BELTS = []
CLEARINGS = [
    (5, 40, 8, 6),              # the March road
    (220, 96, 8, 6),            # the road on to the Expanse
    (71, 100, 5, 5),            # Ribhold's door
    (14, 181, 5, 4),            # the Hollow Bole
    (110, 9, 5, 4),             # the Ballast Hold
    (214, 124, 5, 4),           # the Slag Run
    (104, 188, 6, 5),           # the Slipways wing
    (150, 193, 6, 3),           # the Flagship wing, at the flagship's foot
]
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = []
BURNED_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.96, 1.02)
DROP = None

GAPS = [("ell", 2, 40, 4, 3), ("ell", 223, 96, 4, 3), ("ell", 68, 100, 3, 3), ("ell", 14, 189, 3, 2),
        ("ell", 110, 6, 3, 2), ("ell", 220, 126, 3, 2), ("ell", 104, 191, 3, 2)]

ROADS = {
    "march":     ([(5, 40), (22, 40), (36, 50), (50, 62), (58, 72), (68, 94), (71, 100)], 2.4),
    "spine":     ([(71, 100), (166, 100), (180, 100), (196, 100), (220, 96)], 2.6),
    "felling":   ([(68, 106), (56, 124), (42, 140), (30, 164), (16, 178), (14, 181)], 2.2),
    "timber_n":  ([(36, 50), (38, 32), (60, 30), (76, 30), (96, 26), (110, 18), (110, 9)], 2.2),
    "breakers":  ([(110, 18), (132, 22), (152, 24), (176, 26), (196, 30), (198, 50), (198, 70), (196, 84),
                   (196, 100)], 2.2),
    "foundry":   ([(196, 100), (204, 116), (214, 124)], 1.8),
    "great":     ([(196, 100), (198, 130), (198, 158), (190, 176), (178, 194), (150, 194), (122, 194),
                   (104, 188)], 2.4),
    "west_span": ([(30, 164), (54, 172), (90, 176), (104, 182)], 2.0),
    "link":      ([(26, 82), (26, 100), (36, 120), (42, 140)], 1.8),
}
#: a short track down every slipway from the spine to its cradle
for _i, _x in enumerate(SLIPS_N):
    ROADS[f"slip_n{_i}"] = ([(_x, 100), (_x, SLIP_N_END + 2)], 1.4)
for _i, _x in enumerate(SLIPS_S):
    ROADS[f"slip_s{_i}"] = ([(_x, 100), (_x, SLIP_S_END - 2)], 1.4)


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the yards (tools/build_drydock_reach_people.py writes their records); most live in Ribhold
NPC_POSITIONS = {
    "yd_tally_clerk":      (22, 46),     # counts the March road's carts in at the Timberyards
    "yd_feller_boss":      (34, 132),    # runs the last crews in the Felling
    "yd_slipmaster":       (122, 100),   # walks the spine, slip to slip
    "yd_breaker_foreman":  (124, 30),    # the Breakers' Yard
    "yd_founder":          (192, 112),   # the Foundry's master founder
    "yd_academy_porter":   (186, 46),    # the Academy's gate, and what she hears
    "yd_dockwarden":       (182, 168),   # the Great Slip's warden, who won't let anyone near the flagship
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [
    ("The Timberyards", 0, 0, 66, 90, None),
    ("The Felling", 0, 90, 66, 110, None),
    ("The Long Slips", 60, 54, 112, 92, None),
    ("The Breakers' Yard", 66, 0, 98, 54, None),
    ("The Admiralty Academy", 166, 0, 60, 60, None),
    ("The Foundry", 172, 60, 54, 86, None),
    ("The Great Slip", 70, 146, 156, 54, None),
]

#: windwood only where it still stands: thick in the Felling, a few spared by the Timberyards' road
TREES = {"The Felling": [("sk_wind_tree", 7), ("cs_young_tree", 6)], "The Timberyards": [("sk_wind_tree", 6)],
         None: [("sk_wind_tree", 6)]}
NO_TREES = {"The Long Slips", "The Breakers' Yard", "The Admiralty Academy", "The Foundry", "The Great Slip"}
#: groves this far apart, per subzone; the Felling's are closer because it's the last of the forest
GROVE_GAP = {"The Felling": 13, None: 26}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def on_a_slip(pad=0.5):
    gx, gy = _grid()
    return _any_seg(gx, gy, SLIP_SEGS) < pad


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy) in ARRIVALS + list(PORTALS):
        m |= (np.abs(gx - cx) < 5) & (np.abs(gy - cy) < 4)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Admiralty's shipyards: a spine of slipways with a half-built warship in every "
                             "cradle, the last windwood falling to the west for keels, the Foundry's smoke to the "
                             "east, and in the south the flagship in the Great Slip.",
                             "Caelora - The Drydock Reach", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS
                      + list(LATER_PORTALS))
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[drop_mask(L)] = False
    L.free_mask[on_a_bridge()] = False
    L.free_mask[on_a_slip(1.5)] = False
    L.free_mask[in_a_camp()] = False
    place_trees(L)
    place_stumps(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key
    return hit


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


def place_trees(L, seed=9501):
    """Windwood groves: the Felling's last stand, and a few the Timberyards spared."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 2):ay + h + 6, max(0, ax - 4):ax + w + 4] = False
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask, np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        sub = _subzone_at(cx, cy)
        if sub in NO_TREES:
            continue
        gap = GROVE_GAP.get(sub, GROVE_GAP[None])
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < gap for px, py in centres):
            continue
        kinds = TREES.get(sub) or TREES[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        for _ in range(30):
            if len(trunks) >= rnd.randint(2, 3):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 4.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 2:
            centres.append((cx, cy))
            placed += len(trunks)
            yy2, xx2 = np.ogrid[0:H, 0:W]
            L.free_mask[(xx2 - cx) ** 2 + ((yy2 - cy) / 0.8) ** 2 <= 6.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def place_stumps(L, seed=9502):
    """Where the windwood was: stumps in the Felling's cleared ground and round the Timberyards, and felled trunks
    waiting to be hauled. They stand on the cleared earth, so the Felling reads as a forest being taken down."""
    import random
    rnd = random.Random(seed)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_felled_stump", 2, 26), ("st_logged_stump", 2, 18), ("ash_felled_tree", 3, 6)]
    n = {}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        sub = _subzone_at(x, y)
        if sub not in ("The Felling", "The Timberyards") or not L.free_mask[y, x]:
            continue
        if rnd.random() > (0.05 if sub == "The Felling" else 0.015):
            continue
        name, h, cap = kinds[rnd.randrange(len(kinds))]
        if n.get(name, 0) >= cap:
            continue
        if L.prop(name, x, y, h, path_dir=_dir(name), solid="core", nudge=0):
            n[name] = n.get(name, 0) + 1
            L.free_mask[max(0, y - 3):y + 4, max(0, x - 3):x + 4] = False
    L.stumps = tuple(n.values())


def sprinkle(L):
    """Yard clutter by yard: barrels and crates where things are stored, scrap and rivet bins where hulls are cut up,
    ore carts and slag where metal's worked. Nothing on the paths or the slipways."""
    import random
    rnd = random.Random(9503)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    by_yard = {
        "The Timberyards": [("ash_log_pile", 0.016, 8, 3), ("tau_timber_stack", 0.028, 6, 3),
                            ("mg_rain_barrel", 0.038, 6, 3)],
        "The Felling": [("ash_log_pile", 0.010, 6, 3)],
        "The Breakers' Yard": [("ab_rivet_bin", 0.014, 6, 3), ("shipwreck_fragment", 0.024, 6, 3),
                               ("ab_chain_coil", 0.032, 6, 2)],
        "The Foundry": [("ab_ore_cart", 0.012, 5, 3), ("ab_slag_heap", 0.024, 6, 3), ("ab_rivet_bin", 0.030, 4, 3)],
        "The Admiralty Academy": [("ab_training_dummy", 0.010, 6, 3), ("ab_lance_rack", 0.016, 4, 3)],
        "The Great Slip": [("ae_crystal_crates", 0.010, 5, 3), ("ab_chain_coil", 0.016, 4, 2)],
        "The Long Slips": [("ae_crystal_crates", 0.010, 4, 3), ("mg_rain_barrel", 0.016, 4, 3)],
    }
    n = {}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        kinds = by_yard.get(_subzone_at(x, y))
        if not kinds:
            continue
        r = rnd.random()
        for name, upto, cap, h in kinds:
            if r < upto:
                if n.get(name, 0) < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] = n.get(name, 0) + 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(14, 24), (50, 20), (44, 74), (10, 120), (48, 160), (30, 186), (86, 20), (140, 14), (100, 40),
               (210, 18), (182, 14), (214, 80), (186, 120), (98, 170), (196, 190), (84, 104), (150, 104)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_drydock_reach_secrets.py)
COVERS = [("shipwreck_fragment", 133, 47, 3), ("ash_log_pile", 41, 190, 3), ("ab_ore_cart", 216, 9, 3)]

#: the hulls in the cradles: one per slipway, every one a different stage of building, so the fishbone reads as a yard
#: at work and not one hull pasted eight times. Drawn as decoration: each sits in its cradle at the slipway's end and
#: overhangs the drop, which is the point. (name, height in tiles, x offset from the slip's line)
HULLS_N = [("ab_ship_ribs", 16, 0), ("ae_dock_cradle", 13, 0), ("ae_airship_war", 14, 0), ("ab_ship_ribs", 17, 1)]
HULLS_S = [("ae_construct_cradle", 14, 0), ("ab_ship_ribs", 16, -1), ("ae_airship_war", 13, 0),
           ("ab_ship_ribs", 16, 0)]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the Long Slips: a hull in every cradle, a crane beside each, gantry frames over the spine's root
    for x, (n, h, dx) in zip(SLIPS_N, HULLS_N):
        L.deco(n, x + dx, SLIP_N_END + 1, h, path_dir=_dir(n))
        P("ab_crane", x + 4, SLIP_N_END + 2, 8, nudge=1)
    for x, (n, h, dx) in zip(SLIPS_S, HULLS_S):
        L.deco(n, x + dx, SLIP_S_END + 9, h, path_dir=_dir(n))
        P("ab_crane", x - 4, SLIP_S_END + 1, 8, nudge=1)
    for x in (88, 132, 154):
        P("ab_gantry_pillar", x, 95, 7, nudge=1)
    # a winch at the root of every slipway, to haul the hull down it when it's done, and the crates for it
    for x in SLIPS_N:
        P("cs_crystal_winch", x - 4, 96, 3, nudge=1)
    for x in SLIPS_S:
        P("ae_chain_hoist", x + 4, 107, 5, nudge=1)
    for x in (100, 144):
        P("ae_crystal_crates", x, 106, 3, nudge=1)
    # Ribhold's door: the old frames of the hull the workers live in, standing at the spine's root
    L.deco("ab_ship_ribs", 70, 97, 10, path_dir=_dir("ab_ship_ribs"))
    P("ae_banner", 62, 104, 5, nudge=1)
    # ---- the Timberyards: saw rigs, timber stacks, the tally hut, a winch at the haul road
    P("st_saw_rig", 30, 22, 6)
    P("cs_crystal_saw_rig", 48, 44, 6)
    P("cs_crystal_saw_frame", 14, 60, 5)
    P("tau_timber_stack", 24, 30, 4)
    P("ash_log_pile", 44, 26, 3)
    P("gob_cargo_crane", 52, 58, 9)
    P("cs_crystal_winch", 12, 46, 4)
    # ---- the Felling: a loggers' camp at the forest's edge, a hauling cart
    P("tau_timber_stack", 44, 118, 4)
    P("cs_crystal_haul_cart", 50, 140, 3)
    P("st_saw_rig", 22, 150, 6)
    # ---- the Breakers' Yard: hulls being cut up, the breakers' cranes, a mound of fittings
    P("shipwreck_hull", 92, 26, 12)
    P("shipwreck_full", 138, 32, 12)
    P("cs_toppled_crane", 114, 38, 7)
    P("kh_crane", 128, 14, 8)
    P("ab_broken_construct", 80, 40, 4)
    P("ae_chain_hoist", 104, 16, 6)
    # ---- the Admiralty Academy: the halls on the terraces, the war table, the standards
    P("ae_grand_dock", 210, 40, 16)
    P("ab_war_table", 194, 26, 4)
    P("ab_standard", 180, 20, 6)
    P("ab_standard", 216, 12, 6)
    P("ab_knight_statue", 200, 46, 7)
    P("ab_lectern", 188, 14, 4)
    # ---- the Foundry: furnaces, the casting floor, crucibles, the conveyor down to the slips
    P("ab_furnace", 188, 82, 8)
    P("ab_furnace", 212, 78, 8)
    P("ab_casting_mould", 200, 90, 4)
    P("ab_crucible", 186, 106, 6)
    P("ab_conveyor", 206, 116, 5)
    P("ab_quench_tank", 212, 102, 4)
    P("ab_crystal_lathe", 190, 124, 5)
    # ---- the Great Slip: the flagship, the biggest hull on the Reach, in the biggest cradle; gantries either side
    P("ab_ship_ribs", 150, 186, 26, nudge=0, road_ok=True, fraction=0.45)
    P("ab_gantry_pillar", 126, 176, 11)
    P("ab_gantry_pillar", 174, 176, 11)
    P("ae_mast", 186, 166, 9)
    P("ab_crane", 196, 186, 9)
    P("ab_furnace", 104, 180, 8)                 # the Slipways wing's door: the yard's own furnace hall over it
    P("ae_chain_hoist", 120, 168, 6)
    P("ab_standard", 96, 166, 6)
    # the dock's west end: plate waiting to go on the flagship, rivets, the riveters' racks
    P("ab_plate_shelves", 94, 176, 5)
    P("ab_rivet_bin", 114, 172, 3)
    P("ab_casting_mould", 96, 188, 4)
    P("ae_crystal_crates", 118, 186, 3)
    P("na_scaffold_tower", 122, 162, 9)
    # the dock's east end: the anchor crystals coming in for the keel, under guard, and the hoist that lowers them
    P("ae_anchor_column", 190, 168, 8)
    P("cs_crystal_winch", 182, 190, 4)
    P("ae_crystal_crates", 200, 172, 3)
    P("ae_crystal_crates", 194, 166, 3)
    P("ab_standard", 204, 186, 6)
    P("na_scaffold_tower", 178, 162, 9)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: warm working daylight, a little smoke and sawdust on the wind
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.10, "breathe": 0.04}
SCREEN_SHADE = {"layer": "shade_dust_haze", "strength": 0.14}
SCREEN_PARTICLES = {"sprites": ["p_ash", "p_smoke_grey"], "count": 5, "size": 0.4, "fall": 3, "wind": 16, "sway": 6,
                    "spin": 10}


def generate_drydock_reach():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
