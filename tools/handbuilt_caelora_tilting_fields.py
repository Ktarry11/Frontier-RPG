"""
Hand-built Tilting Fields (220x200), levels 24-29: the high road of Caelora's middle route
(project doc claude/caelora_24_48_brief.md).

Kyle, 14 Dec 2026: "Who's tipping them" and "A town on a tilt". Aurelion's farmland west of the city: grain islands that
have fed the capital for a thousand years, and some of them have started to lean. The farms blame the Gnawers. The tool
marks say otherwise: Ascendancy sappers are cutting the anchors, because a farm that tips and is abandoned reverts to
the crown, and its anchor crystal is what floats a warship (the Drydock Reach, 40-47, is where it goes).

Seven islands, east to west and climbing in level, on a loop of bridges rather than a line:

    The Gatefield ......... east: where the West Gate's span lands from Aurelion; level wheat, a toll post (24)
    Bracewell Isle ........ centre: the slope Bracewell is built on, and its gate (the town is its own map)
    The Long Furrows ...... north: the biggest grain island, still level, windmills; the Seedvault under it (24-25)
    The Leaning Acre ...... south-east: the first island to tip, its orchard sliding; Slip Hollow in the crack (25-26)
    The Millwater Isles ... south: three islets on sluices and mills, the Ascendancy's survey camp (26-27)
    The Sinking Pasture ... west: tipped the furthest, the herds gone, the Gnawers come up the slide (27-28)
    The Anchor Yards ...... north-west: a "salvage" works on a farm that fell; the Anchor Pit under it (28-29)

The tilt is in the ground, not in sprites: slide scars of cracked earth torn across each leaning island toward its low
edge, log-corduroy where a road crosses one, props on the low side toppled or snapped, and chunks of field drifting off
past the edge with their haystacks still on. Kyle, 14 Dec: "Have some fun bro! Branch out", "Ice, snow, desert", "zones
in zones": so the ground comes from everywhere (flower farms from the town kit, Narache's chain furrows, Plaguelands
stubble, lavender), the Sinking Pasture freezes as it sinks toward the cloud, and the stripped Anchor Yards has blown to
dunes. No waterfall sprites (Kyle's sky rules).

HARD CONTRACTS (world/portal_manager.py)
  portals  Aurelion (219,104), over the West Gate's span; Bracewell (126,100); the Seedvault (150,30); Slip Hollow
           (196,176); the Anchor Pit (30,24); the Rootdark (30,160), down the Sinking Pasture's hoist
  later    the Stormbelt (1,44), off the Anchor Yards' west span
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_tilting_fields"
NAME = "The Tilting Fields"
W, H = 220, 200
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

#: live now; the town and the caves join PORTALS as each is built (LATER_PORTALS keeps their spots clear meanwhile)
PORTALS = {(219, 104): "Aurelion", (126, 100): "Bracewell", (150, 30): "The Seedvault",
           (196, 176): "Slip Hollow", (30, 24): "The Anchor Pit", (30, 160): "The Rootdark", (1, 44): "The Stormbelt"}
ARRIVALS = [(213, 104), (126, 105), (150, 34), (192, 176), (30, 28), (30, 156), (5, 44)]
LATER_PORTALS = {}
START = (213, 104)

# ---------------------------------------------------------------- the islands
GATEFIELD = [(166, 78), (186, 70), (206, 74), (216, 92), (214, 118), (204, 136), (184, 140), (166, 130), (160, 106)]
BRACE_ISLE = [(104, 86), (124, 80), (144, 86), (150, 104), (144, 126), (124, 132), (104, 124), (98, 104)]
FURROWS = [(80, 14), (110, 8), (150, 10), (176, 18), (182, 40), (170, 60), (140, 66), (104, 64), (84, 54), (76, 34)]
LEANING = [(160, 150), (182, 144), (204, 150), (214, 168), (206, 188), (182, 196), (162, 188), (154, 168)]
MILL_A = [(86, 144), (104, 138), (118, 144), (122, 160), (108, 170), (90, 166)]
MILL_B = [(126, 166), (140, 160), (152, 168), (150, 184), (136, 190), (124, 182)]
MILL_C = [(76, 176), (92, 172), (104, 182), (98, 194), (82, 196), (72, 188)]
PASTURE = [(10, 92), (36, 84), (62, 90), (76, 108), (72, 134), (54, 156), (30, 162), (10, 148), (4, 118)]
YARDS = [(8, 14), (34, 8), (60, 12), (68, 30), (62, 56), (44, 68), (20, 66), (6, 50), (4, 30)]
ISLANDS = (GATEFIELD, BRACE_ISLE, FURROWS, LEANING, MILL_A, MILL_B, MILL_C, PASTURE, YARDS)

#: the lobes, each with a cache behind its cover (tools/build_tilting_fields_secrets.py)
LOBES = [
    ([(178, 4), (190, 3), (194, 10), (186, 15), (178, 12)], 0.4),
    ([(209, 186), (218, 184), (219, 197), (209, 198)], 0.4),
    ([(2, 166), (12, 166), (14, 176), (6, 179), (1, 174)], 0.5),
]
NECKS = [
    ([(176, 18), (184, 10)], 1.4),
    ([(206, 188), (214, 190)], 1.3),
    ([(16, 150), (7, 170)], 1.8),
]
#: the bridges: the West Gate's span in from Aurelion, and the loop between the islands
BRIDGES = [
    ([(220, 104), (212, 104)], 3.2),             # the West Gate's span, from Aurelion
    ([(162, 106), (148, 106)], 2.6),             # the Gatefield to Bracewell Isle
    ([(178, 74), (170, 58)], 2.4),               # the Gatefield north to the Long Furrows
    ([(122, 84), (122, 64)], 2.4),               # Bracewell Isle up to the Long Furrows
    ([(184, 138), (182, 146)], 2.4),             # the Gatefield down to the Leaning Acre
    ([(114, 128), (108, 140)], 2.2),             # Bracewell Isle down to the first mill islet
    ([(120, 160), (128, 168)], 2.0),             # mill islet to mill islet
    ([(94, 166), (88, 174)], 2.0),               # mill islet to mill islet
    ([(150, 174), (156, 170)], 2.0),             # the mills over to the Leaning Acre
    ([(88, 152), (72, 136)], 2.2),               # the mills out to the Sinking Pasture
    ([(34, 86), (34, 66)], 2.4),                 # the Sinking Pasture up to the Anchor Yards
    ([(78, 34), (66, 32)], 2.2),                 # the Long Furrows west to the Anchor Yards
    ([(0, 44), (8, 44)], 2.6),                   # the Anchor Yards' west span (the Stormbelt, later)
]
RIDGES = []
MESAS = []
LINKS = []

#: the tilt: each leaning island's slide, from its high side down to its low edge (x0, y0, x1, y1, half-width)
SLIDES = [
    (176, 176, 212, 170, 9.0),     # the Leaning Acre, tipping east
    (22, 124, 72, 136, 11.0),      # the Sinking Pasture, tipping east into the gap
    (48, 56, 8, 52, 7.0),          # the Anchor Yards' fallen farm, gone over its south-west edge
]


def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


def _reach_in(spans, by=4.0):
    out = []
    for pts, hw in spans:
        (ax, ay), (bx, by_) = pts[0], pts[-1]
        dx, dy = bx - ax, by_ - ay
        n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / n, dy / n
        a = (ax, ay) if ax <= 0 or ax >= W - 1 else (ax - ux * by, ay - uy * by)
        b = (bx, by_) if bx <= 0 or bx >= W else (bx + ux * by, by_ + uy * by)
        out.append(([a] + list(pts[1:-1]) + [b], hw))
    return out


BRIDGES = _reach_in(BRIDGES)


def _wob(gx, gy, amp=1.0):
    """Farmland edges: softer and more ragged than the Crownlands' cut marble."""
    return amp * (1.3 * _puff(gx, gy, 2.7) + 0.5 * np.sin(0.37 * gx + 0.23 * gy) + 0.4 * np.sin(0.61 * gy - 0.29 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.9) + 0.5 * amp * _puff(gx, gy, 2.6),
            gy + amp * _fbm(gx, gy, 4.3) + 0.5 * amp * _puff(gx, gy, 5.2))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 1.8)
    c = np.minimum.reduce([_poly(wx, wy, P) for P in ISLANDS]) + _wob(gx, gy)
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


def rock_field(gx, gy):
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(_rock_raw(GX, GY), np.float32), 1.4 * _GRID_R, mode="nearest")
    return _sample(_cached("rock", fn), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), 1.0 - gy, gy - (H - 2.0)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: an ordinary harvest day, a little hazy: day sky, more drifting cloud than the Crownlands, the sun lower in the west
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 4.0, "wisps": 0.42, "sun": 0.30, "far_tiles": 10,
       "underside": 5.5, "side_drop": 3.2, "side_dark": 0.72, "side_col": (44, 34, 24), "lip_light": 22.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


# ---------------------------------------------------------------- the farms, and the zones inside the zone
#: Kyle, 14 Dec 2026: "Don't forget you can use non caelora textures and tiles up there", "Have some fun bro! Branch
#: out", "Ice, snow, desert....don't hold back", "zones in zones". So the Fields borrow ground from everywhere: the town
#: kit's flower covers, Narache's chain-furrowed soil and orchard earth, the Plaguelands' stubble, Caelora's lavender,
#: Winterspring's snow on the Sinking Pasture's low side (the nearer the cloud the colder: it is freezing as it goes
#: down), and Tanaris' dunes on the Anchor Yards (stripped of its anchor, the island lost its topsoil to the wind).
#: Each is a material of the map's own (EXTRA_MATERIALS), scored in extra_scores.
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel):
    return (os.path.join(_T, rel + ".png"), 0.5, None, None)


CROPS = {
    "tulip":      "frontier_town/roads/cover_tulips",
    "lupine":     "frontier_town/roads/cover_lupines",
    "poppy":      "frontier_town/roads/cover_poppies",
    "marigold":   "frontier_town/roads/cover_marigolds",
    "cornflower": "frontier_town/roads/cover_cornflowers",
    "unanswered":  "frontier_town/roads/cover_dandelions",
    "lavender":   "caelora/ground/cs_lavender_heather",
    "wheat":      "caelora/ground/cs_gold_grassland",
    "stubble":    "plaguelands/ground/pl_wheat_stubble",
    "plough":     "sky/ground/sk_farm_earth",
    "sprout":     "caelora/ground/cs_sprout_furrows",
    "chain":      "mulgore/ground/na_chain_furrow",
    "orchard":    "mulgore/ground/na_orchard_earth",
}
BIOMES = {
    "frost":     "frontier_town/ground/ft_frost_grass",       # the Pasture going down: frost first
    "snow":      "cold_lands/ground/cl_snow_wind",            # then snow at the low edge
    "snowroad":  "cold_lands/ground/cl_snow_trampled",
    "dune":      "shimmering_flats/materials/tan_dune_ripple",  # the Yards blown down to sand
    "dust":      "shimmering_flats/materials/tan_scrub_sand",   # near the dunes in value: no blotches
    "dustroad":  "shimmering_flats/materials/tan_sand_pebble",
}
EXTRA_MATERIALS = {f"crop_{k}": (f"tf_{k}", _tile(v)) for k, v in CROPS.items()}
EXTRA_MATERIALS.update({k: (f"tf_{k}", _tile(v)) for k, v in BIOMES.items()})
#: log-corduroy laid over the road wherever it crosses a slide, the way you'd lay it over a bog
EXTRA_MATERIALS["corduroy"] = ("tf_corduroy", _tile("frontier_town/roads/road_corduroy"))


def _strips(cx, cy, ang, kinds, hl, hw=1.8, gap=0.9):
    """Parallel strips side by side across (cx, cy), one per kind, like a bulb farm."""
    import math
    a = math.radians(ang)
    px, py = -math.sin(a), math.cos(a)
    step = 2 * hw + gap
    n = len(kinds)
    out = []
    for i, k in enumerate(kinds):
        o = (i - (n - 1) / 2) * step
        out.append((cx + o * px, cy + o * py, hl, hw, ang, k))
    return out


#: (cx, cy, half-length, half-width, angle in degrees, crop); a crop ending in "~" is a soft wild drift, not a plot
PLOTS = (
    # the Gatefield: the flower farm off the span, for the capital's markets, and grain south of the road
    _strips(196, 86, 0, ["tulip", "marigold", "tulip", "poppy", "cornflower"], 8)
    + _strips(200, 122, 4, ["wheat", "stubble", "wheat", "sprout"], 8)
    # the Long Furrows: the grain belt, field after field, and strips of lupines for the bees
    + _strips(92, 28, 6, ["plough", "sprout", "plough", "sprout"], 8, 1.6)
    + _strips(112, 20, -4, ["wheat", "wheat", "stubble"], 8, 1.8)
    + _strips(160, 30, -8, ["lupine", "wheat", "lupine"], 7, 1.5)
    + _strips(96, 52, 10, ["wheat", "stubble", "wheat"], 7, 1.6)
    + _strips(158, 54, 6, ["sprout", "plough"], 6, 1.6)
    # the Leaning Acre: the orchard's earth on the high side, and chain-furrowed rows holding the slope above the tear
    + [(169, 162, 10, 8, 10, "orchard~")]
    + _strips(198, 156, -8, ["chain", "chain", "chain"], 7, 1.5, 1.0)
    # the Millwater Isles: lavender rows on the two quiet islets
    + _strips(138, 176, 20, ["lavender", "lavender", "lavender", "lavender"], 6, 1.2, 0.9)
    + _strips(84, 184, -10, ["lavender", "lavender", "lavender"], 4, 1.2, 0.9)
    # the Sinking Pasture's high side: the herds are gone and the flowers took it back
    + [(20, 104, 9, 7, 0, "poppy~"), (34, 98, 6, 5, 30, "lupine~"), (14, 118, 6, 5, 0, "dandelion~"),
       (26, 148, 6, 4, -10, "poppy~")]
    # Bracewell Isle: beds either side of the gate
    + [(116, 116, 4, 3, 0, "marigold~"), (136, 116, 4, 3, 0, "tulip~")]
)


#: the flower and lavender strips sit in beds of bare soil, the rows between them worked earth and not grass
BEDDED = {"tulip", "lupine", "poppy", "marigold", "cornflower", "lavender"}


def _plot_mask(gx, gy, kind, grow=0.0):
    from tools.bake_ashenvale import smoothstep
    out = np.zeros_like(gx, dtype=np.float32)
    for (cx, cy, hl, hw, ang, k) in PLOTS:
        if grow:
            if k.endswith("~") or k not in BEDDED:
                continue
            hl, hw = hl + 0.6, hw + grow
        elif k.rstrip("~") != kind:
            continue
        a = np.radians(ang)
        dx, dy = gx - cx, gy - cy
        u = np.cos(a) * dx + np.sin(a) * dy
        v = -np.sin(a) * dx + np.cos(a) * dy
        if k.endswith("~"):
            d = np.sqrt((u / hl) ** 2 + (v / hw) ** 2)
            out = np.maximum(out, 1.0 - smoothstep(0.45, 1.05, d))
        else:
            d = np.maximum(np.abs(u) - hl, np.abs(v) - hw)
            out = np.maximum(out, 1.0 - smoothstep(-0.5, 0.3, d))
    return out


def biome_masks(gx, gy):
    """The zones inside the zone, 0..1: frost and snow down the Pasture's east side, dunes over the whole Yards."""
    from tools.bake_ashenvale import smoothstep
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    # the cold creeps up the slope unevenly: a meandering edge, further west in the hollows
    wob = 4.5 * np.sin(0.13 * gy + 1.1) + 2.5 * np.sin(0.31 * gy + 0.4) + 3.0 * _fbm(gx, gy, 2.2)
    pasture = 1.0 - smoothstep(-3.0, 1.0, _poly(gx, gy, PASTURE))
    frost = pasture * smoothstep(38.0, 50.0, gx + wob)
    snow = pasture * smoothstep(50.0, 64.0, gx + wob)
    yards = 1.0 - smoothstep(-3.0, 1.0, _poly(gx, gy, YARDS))
    return {"frost": frost, "snow": snow, "dune": yards}


def extra_scores(P, S):
    """The crop strips win where they are, but never over a road, a bridge or the island's rim; the biomes lay their
    own ground and roads; the corduroy takes over the road on a slide."""
    from tools.bake_ashenvale import smoothstep
    wx, wy = P.warp("crops", amp_tiles=0.35, scale=5.0)
    rd = road_dist(P.gx, P.gy)
    core = smoothstep(-0.6, 0.6, rd)
    off_road = 1.0 - smoothstep(-3.2, -1.4, rd)
    inland = 1.0 - smoothstep(-4.0, -2.0, rock_field(P.gx, P.gy))
    over_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    on_land = 1.0 - over_gap
    B = biome_masks(P.gx, P.gy)
    n = P.noise(4.0, "tf_biome", octaves=2)
    out = {}
    cold = np.maximum(B["frost"], B["dune"])
    for k in CROPS:
        out[f"crop_{k}"] = (-6.0 + 7.4 * _plot_mask(wx, wy, k) * off_road * inland * (1 - cold)).astype(np.float32)
    # the beds under the flower strips: worked earth, below the flowers but above the grass
    bed = _plot_mask(wx, wy, None, grow=1.0) * off_road * inland
    out["crop_plough"] = np.maximum(out["crop_plough"], (-6.0 + 7.0 * bed).astype(np.float32))
    # the biome ground: one continuous ramp each (a mask of 0.5 is about even with the grass, 1 beats it and the
    # slide's cracks), so frost runs into snow with no band of grass between; never on a road or a bridge
    land = (1 - core) * on_land
    out["frost"] = (2.6 * B["frost"] * land - 0.8).astype(np.float32)
    out["snow"] = (3.2 * B["snow"] * land - 0.8).astype(np.float32)
    out["snowroad"] = (3.4 * B["frost"] * core * on_land - 0.6).astype(np.float32)
    sn = smoothstep(0.35, 0.65, n)
    out["dune"] = (3.2 * B["dune"] * (0.6 + 0.4 * sn) * land - 0.8).astype(np.float32)
    out["dust"] = (3.2 * B["dune"] * (1.0 - 0.7 * sn) * land - 1.0).astype(np.float32)
    out["dustroad"] = (3.4 * B["dune"] * core * on_land - 0.6).astype(np.float32)
    sl = np.zeros_like(P.gx, dtype=np.float32)
    for (x0, y0, x1, y1, hw) in SLIDES:
        d = _seg_dist(P.gx, P.gy, [(x0, y0), (x1, y1)])
        sl = np.maximum(sl, 1.0 - smoothstep(hw - 2.0, hw + 1.0, d))
    out["corduroy"] = np.where(sl > 0.25, np.maximum(S["road"], out["snowroad"], out["dustroad"]) + 0.6,
                               -20.0).astype(np.float32)
    S["road"] = np.where(sl > 0.25, S["road"] - 0.6, S["road"]).astype(np.float32)
    return out


ISLETS = []
#: the mill ponds and sluices on the Millwater Isles, a stock pond on the Gatefield, the Furrows' irrigation tank
LAKES = {"pools": [(100, 150, 4, 3, 0.2, 0.4), (138, 170, 3, 3, 0.0, 1.1), (88, 182, 3, 2, 0.0, 1.7),
                   (190, 102, 4, 3, 0.0, 2.2), (146, 38, 3, 2, 0.0, 2.9)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (206, 104, 8, 6),           # the West Gate's landing
    (154, 106, 6, 5),           # the road to Bracewell
    (126, 104, 10, 8),          # Bracewell's gate
    (150, 34, 6, 5),            # the Seedvault's hatch
    (192, 172, 6, 5),           # Slip Hollow's crack
    (104, 158, 7, 5),           # the survey camp
    (30, 30, 8, 6),             # the Anchor Pit's works
    (40, 120, 10, 8),           # the pasture's empty folds
]
#: flower meadow on the Gatefield's verges and round Bracewell ("bluebell"); the slide scars ("corrupt"); the yards'
#: and the survey camp's ground ("paved")
BLUEBELL_PATCHES = [(184, 100, 5, 3), (160, 16, 5, 3), (176, 176, 5, 3)]
def _slide_patches():
    """Cracked earth the whole way down each slide, widest at the low edge where the ground has torn most."""
    out = []
    for (x0, y0, x1, y1, hw) in SLIDES:
        n = max(3, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 4))
        dx, dy = (x1 - x0) / max(1e-6, n), (y1 - y0) / max(1e-6, n)
        L = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        px, py = -dy / L, dx / L
        for i in range(n + 1):
            t = i / n
            r = hw * (0.45 + 0.35 * t)
            for off in (-0.55, 0.0, 0.55):
                out.append((x0 + (x1 - x0) * t + off * hw * px, y0 + (y1 - y0) * t + off * hw * py, r, r))
    return out


CORRUPT_PATCHES = _slide_patches()
BURNED_PATCHES = []
PAVED_PATCHES = [(126, 103, 8, 5), (208, 104, 6, 4), (104, 160, 5, 4)]
LUSH = 0.15
#: on the slides the cracked earth replaces the grass outright
DARK_SUPPRESS = 0.9
#: a touch less saturated than the source tiles, so the pasture reads late-summer and not lime
GRADE = (0.85, 1.0)
DROP = None

GAPS = [("ell", 216, 104, 4, 3), ("ell", 126, 101, 4, 3), ("ell", 150, 31, 3, 2), ("ell", 195, 176, 3, 2),
        ("ell", 30, 25, 3, 2)]

ROADS = {
    "west_gate": ([(213, 104), (196, 104), (176, 106), (148, 106), (130, 104), (126, 104)], 2.6),
    "furrow_n":  ([(178, 96), (178, 74), (170, 58), (150, 40), (150, 34)], 2.2),
    "furrow_w":  ([(150, 40), (120, 38), (96, 40), (70, 34), (50, 32), (36, 30)], 2.2),
    "brace_n":   ([(122, 96), (122, 64), (120, 38)], 2.0),
    "acre":      ([(188, 112), (184, 138), (180, 152), (184, 166), (192, 172)], 2.2),
    "mills":     ([(120, 112), (114, 128), (106, 142), (104, 156), (120, 162), (132, 172), (152, 172),
                   (176, 166), (184, 166)], 2.0),
    "mills_c":   ([(96, 162), (88, 176), (88, 186)], 1.8),
    "pasture":   ([(100, 150), (84, 148), (70, 136), (54, 122), (40, 112), (34, 92), (34, 70), (34, 40)], 2.2),
    "yards_w":   ([(30, 34), (16, 42), (4, 44)], 2.2),
    "hoist":     ([(40, 120), (32, 140), (30, 156)], 1.8),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the fields (tools/build_tilting_fields_people.py writes their records); most live in Bracewell
NPC_POSITIONS = {
    "tf_gate_sergeant":  (206, 108),    # the West Gate's toll sergeant, Ascendancy, bored
    "tf_wheat_farmer":   (184, 94),    # a Gatefield farmer who won't stop working
    "tf_furrow_miller":  (112, 34),    # the Long Furrows' miller
    "tf_orchard_widow":  (176, 160),   # the Leaning Acre's orchard keeper, still picking
    "tf_surveyor":       (110, 156),   # the Ascendancy's surveyor at the Millwater camp, polite
    "tf_shepherd":       (46, 108),    # the last shepherd on the Sinking Pasture
    "tf_yard_foreman":   (42, 36),     # the Anchor Yards' "salvage" foreman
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
    ("The Gatefield", 156, 66, 64, 78, None),
    ("Bracewell Isle", 94, 78, 60, 58, None),
    ("The Long Furrows", 72, 0, 116, 70, None),
    ("The Leaning Acre", 150, 140, 70, 60, None),
    ("The Millwater Isles", 70, 136, 86, 64, None),
    ("The Sinking Pasture", 0, 80, 82, 92, None),
    ("The Anchor Yards", 0, 0, 72, 74, None),
]

#: open farmland: the Furrows and the Gatefield get windbreak rows, never woods; orchards on the Acre; the pasture
#: and the yards almost bare
OPEN_GROUND = {"The Long Furrows", "The Gatefield", "The Anchor Yards", "The Sinking Pasture"}
TREE_KINDS = {
    "Bracewell Isle": [("sk_fruit_tree", 6)],
    "The Leaning Acre": [("sk_fruit_tree", 6)],
    "The Millwater Isles": [("sk_weeping_gold", 7)],
    "The Sinking Pasture": [("sk_gold_tree", 8)],
    None: [("sk_fruit_tree", 6)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def on_a_plot(pad=0.5):
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, hl, hw, ang, k) in PLOTS:
        if k.endswith("~"):
            continue                         # a wild drift of flowers: things can stand in it
        a = np.radians(ang)
        dx, dy = gx - cx, gy - cy
        u = np.abs(np.cos(a) * dx + np.sin(a) * dy) - hl
        v = np.abs(-np.sin(a) * dx + np.cos(a) * dy) - hw
        m |= np.maximum(u, v) < pad
    return m


def on_a_slide(pad=0.0):
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (x0, y0, x1, y1, hw) in SLIDES:
        m |= _seg_dist(gx, gy, [(x0, y0), (x1, y1)]) < hw + pad
    return m


#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = None


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(208, 104, 8, 6), (126, 102, 9, 7), (150, 32, 5, 4), (194, 175, 5, 4),
                             (30, 28, 9, 7), (104, 158, 6, 5), (4, 44, 4, 4), (30, 158, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Aurelion's farmland west of the city: grain islands on a loop of bridges, some still "
                             "level and some starting to lean, and the town of Bracewell built on the slope between.",
                             "Caelora - The Tilting Fields", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    windbreaks(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS
                      + list(LATER_PORTALS))
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[drop_mask(L)] = False
    L.free_mask[on_a_bridge()] = False
    L.free_mask[in_a_camp()] = False
    L.free_mask[on_a_plot(1.0)] = False
    place_trees(L)
    crops(L)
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
    """Any prop in the game (Kyle: "you can use non caelora textures and tiles up there"): Caelora's and the sky's
    first, then buildings, then every zone's props folder."""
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


def place_trees(L, seed=8411):
    """Small groves of one kind (Kyle's groves rule), never on the open grain islands, never on a slide."""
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
    ok = ndimage.binary_erosion(L.free_mask & ~on_a_slide(2.0), np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 22 for px, py in centres):
            continue
        if _subzone_at(cx, cy) in OPEN_GROUND:
            continue
        kinds = TREE_KINDS.get(_subzone_at(cx, cy)) or TREE_KINDS[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        for _ in range(30):
            if len(trunks) >= rnd.randint(3, 5):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 4.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 3:
            centres.append((cx, cy))
            placed += len(trunks)
            yy, xx = np.ogrid[0:H, 0:W]
            L.free_mask[(xx - cx) ** 2 + ((yy - cy) / 0.8) ** 2 <= 7.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def crops(L, seed=8413):
    """Stooks and haystacks at the edges of the standing wheat, never in it; a scarecrow on some plots."""
    import math
    import random
    rnd = random.Random(seed)
    n = 0
    for i, (cx, cy, hl, hw, ang, k) in enumerate(PLOTS):
        if k not in ("wheat", "stubble", "plough", "sprout"):
            continue
        a = math.radians(ang)
        if k == "wheat":
            for s in (-1, 1):
                for along in (0.0, 0.5, -0.5):          # the end of the plot, or a little along it
                    x = int(round(cx + s * (hl + 3) * math.cos(a) - along * hw * math.sin(a)))
                    y = int(round(cy + s * (hl + 3) * math.sin(a) + along * hw * math.cos(a)))
                    if 0 < x < W and 0 < y < H and L.free_mask[y, x]:
                        if L.prop("cs_wheat_stook", x, y, 3, path_dir=CSP, solid="core", nudge=1):
                            n += 1
                            L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                            break
        if i % 3 == 0:
            x = int(round(cx - (hw + 3) * math.sin(a)))
            y = int(round(cy + (hw + 3) * math.cos(a)))
            if 0 < x < W and 0 < y < H and L.free_mask[y, x]:
                if L.prop("cs_scarecrow" if k == "wheat" else "cs_haystack", x, y, 4, path_dir=CSP, solid="core",
                          nudge=1):
                    n += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
    L.crops = n


def sprinkle(L):
    """Clover, boulders and the odd gold crystal on the verges and pasture; broken rock and nothing growing on the
    slides; nothing on the paths."""
    import random
    rnd = random.Random(8417)
    slide = on_a_slide()
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("sk_sun_lilies", 0.012, 14, 2), ("sk_gold_boulder", 0.022, 16, 2), ("cs_gold_fern", 0.030, 12, 2)]
    slide_kinds = [("cs_split_outcrop", 0.030, 10, 3), ("sk_gold_boulder", 0.050, 10, 2)]
    n = {k[0]: 0 for k in kinds + slide_kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap, h in (slide_kinds if slide[y, x] else kinds):
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(200, 80), (168, 128), (88, 20), (172, 40), (108, 58), (160, 182), (208, 172), (96, 168),
               (146, 184), (78, 190), (16, 104), (62, 130), (14, 22), (56, 52), (186, 8), (215, 192), (6, 172)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_tilting_fields_secrets.py)
COVERS = [("cs_haystack", 184, 12, 4), ("cs_overturned_cart", 212, 195, 3), ("ff_snapped_anchor", 9, 172, 4)]

#: land that has broken off and drifts past the low edges, still carrying what was on it (composited for this map:
#: tools/make_tf_drifts.py), and bare chunks off the dust bowl; deco only, over the drop
DRIFTS = [
    ("tf_drift_haystack", 217, 160, 7), ("tf_drift_wheat", 217, 182, 7),             # off the Leaning Acre
    ("tf_drift_scarecrow", 84, 116, 8), ("tf_drift_cabbage", 91, 134, 8),            # off the Sinking Pasture,
    ("tf_drift_gate", 82, 150, 6), ("sk_float_cluster", 93, 118, 5),                  # into the gap
    ("ff_falling_chunk", 14, 79, 7), ("sk_float_rock", 28, 81, 5),                    # off the Anchor Yards
]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    for (n, x, y, h) in DRIFTS:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # ---- the Gatefield: the West Gate's landing and its toll post; the flower farm for the capital's markets north
    #      of the road (planters at its end, the farmer's cart), grain south of it
    P("sk_lantern_pillar", 210, 98, 4, solid=False)
    P("sk_lantern_pillar", 210, 110, 4, solid=False)
    P("ae_soldier_tent", 204, 100, 6)
    P("ae_sigil_banner", 209, 96, 5)
    P("bd_gate_barricade", 202, 112, 4)
    P("cs_farmhouse", 176, 86, 9)
    P("dh_planter", 186, 80, 3)
    P("dh_planter", 186, 90, 3)
    P("ek_farm_cart", 190, 97, 3)
    P("ek_signpost", 180, 101, 4)
    P("cs_barn", 178, 130, 9)
    P("cs_hay_cart", 168, 116, 3)
    P("ae_gravity_anchor", 172, 98, 7)
    # ---- Bracewell Isle: the town's gate, and the island tied down: cable winches either side of the gate, anchor
    #      ropes staked at the rim, a counterweight hung off the low side, the winch house that runs them
    P("cs_avenue_gatehouse", 126, 96, 11, nudge=0, road_ok=True)
    P("na_cable_winch", 110, 94, 4)
    P("na_cable_winch", 142, 94, 4)
    P("na_anchor_rope", 102, 106, 3)
    P("na_anchor_rope", 148, 104, 3)
    P("ft_counterweight", 106, 122, 6)
    P("ft_winch_house", 146, 120, 7)
    P("cs_wellhouse", 132, 126, 7)
    P("cs_hay_cart", 112, 114, 3)
    # ---- the Long Furrows: the grain belt's windmills and granary, and the harvest fair: a hedge maze, the fruit and
    #      cloth stalls, cider, under a garden arch
    P("cs_windmill", 128, 28, 12)
    P("cs_granary", 142, 26, 10, nudge=0)
    P("cs_windmill", 168, 46, 12)
    P("cs_farmhouse", 86, 44, 9)
    P("ae_anchor_column", 176, 22, 8)
    P("dh_garden_arch", 132, 44, 6, road_ok=True)
    P("cs_hedge_maze", 136, 56, 6, nudge=1)
    P("cs_hedge_maze", 144, 56, 6, nudge=1)
    P("cs_hedge_maze", 140, 62, 6, nudge=1)
    P("dh_stall_fruit", 128, 52, 5)
    P("dh_stall_cloth", 150, 48, 5)
    P("cs_cider_barrel", 147, 52, 3)
    P("cs_cider_barrel", 130, 58, 3)
    P("cs_scarecrow", 152, 58, 5)
    # ---- the Leaning Acre: the orchard on the high side, terrace walls and chain-furrowed rows trying to hold the
    #      slope, and below the tear the barn going over the edge, the pylon down, the anchor snapped
    for (x, y) in [(164, 156), (170, 155), (176, 157), (162, 162), (168, 162), (174, 163)]:
        P("sk_fruit_tree", x, y, 6, nudge=1)
    for x in (188, 192, 196, 200, 204):
        P("cs_farm_wall", x, 165, 3, nudge=0)
    P("cs_farmhouse", 188, 150, 9)
    P("cs_barn", 203, 186, 9)
    P("cs_overturned_cart", 188, 172, 3)
    P("cs_tilted_pylon", 182, 182, 6)
    P("ff_snapped_anchor", 210, 172, 5)
    P("cs_split_outcrop", 198, 171, 4)
    P("cs_haystack", 194, 180, 4)
    # ---- the Millwater Isles: the watermill on its pond and the Ascendancy's survey camp; lavender and hives on the
    #      quiet islets, the sluice between
    P("tb_watermill", 96, 148, 9)
    P("ae_field_pavilion", 110, 163, 6)
    P("ae_armillary", 100, 165, 4)
    P("ae_crystal_crates", 116, 166, 3)
    P("ae_sigil_banner", 96, 161, 5)
    P("ae_soldier_tent", 114, 155, 6)
    P("ek_mill_sluice", 132, 168, 5)
    P("cs_shrine_hive", 146, 184, 4)
    P("cs_shrine_hive", 129, 186, 4)
    P("cs_shrine_hive", 150, 172, 4)
    P("cs_cottage_flowerbox", 99, 186, 8)
    P("cs_shrine_hive", 78, 184, 4)
    # ---- the Sinking Pasture: flowers on the high west side, the fold's fence and the shepherd's house; then the
    #      east side going down into the cold: frost, a frozen tree, snow on the stones, black ice, the herd that didn't
    #      get off, and the hoist down to the Rootdark in the south-west
    for (x, y) in [(12, 98), (17, 95), (14, 104), (10, 132), (15, 136), (11, 140)]:
        P("sk_gold_tree", x, y, 8, nudge=1)
    P("cs_patched_cottage", 30, 98, 8)
    for x in (24, 28, 32, 44, 48):
        P("cs_farm_wall", x, 106, 3, nudge=0)
    P("cs_farm_gate", 38, 106, 3, nudge=0, road_ok=True)
    P("ps_frozen_dead_tree", 62, 104, 7)
    P("ps_snow_boulder", 68, 116, 4)
    P("ps_snow_pines", 56, 96, 6)
    P("ashx_ice_stalagmites", 70, 130, 4)
    P("ashx_black_ice_patch", 62, 142, 3, solid=False)
    P("ps_bone_heap_snow", 54, 150, 3)
    P("ps_snow_boulder", 46, 156, 3)
    P("kh_chain_anchor", 44, 146, 5)
    P("cs_cottage_ruin", 22, 150, 6)
    P("ae_chain_hoist", 26, 160, 6, road_ok=True)
    # ---- the Anchor Yards: the dust bowl. The fallen farm stripped for its anchor, the cranes still over the pit,
    #      the broken windmill, the dead tree and its vulture, scrap and sand drifting against everything
    P("ae_chain_hoist", 24, 22, 7)
    P("ae_chain_hoist", 38, 20, 7)
    P("pl_windmill_broken", 12, 26, 9)
    P("cs_crystal_haul_cart", 44, 30, 3)
    P("ae_crystal_crates", 18, 36, 3)
    P("ae_soldier_tent", 52, 22, 6)
    P("ae_barracks", 52, 46, 9)
    P("na_chain_heap", 34, 40, 3)
    P("br_dead_tree_vulture", 58, 32, 7)
    P("fe_dark_sand_drift", 44, 62, 3, solid=False)
    P("sf_scrap_heap", 26, 62, 4)
    P("cs_cottage_ruin", 18, 54, 6)
    P("cs_tilted_pylon", 32, 50, 6)
    P("bd_gate_barricade", 10, 40, 4)


def windbreaks(L):
    """A row of fruit trees along the Furrows' north and south edges, every eight tiles, the way farmers plant them
    against the wind on a level island; none on a road, a bridge or a plot."""
    plots = on_a_plot(1.5)
    for (y, x0, x1) in [(12, 90, 170), (62, 100, 160)]:
        for x in range(x0, x1 + 1, 8):
            if plots[y, x] or float(sea(np.array([x + 0.5]), np.array([y + 0.5]))[0]) > -2.5:
                continue
            if road_dist(np.array([x + 0.5]), np.array([y + 0.5]))[0] > -4:
                continue
            L.prop("sk_fruit_tree", x, y, 6, path_dir=_dir("sk_fruit_tree"), solid="core", nudge=0)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: chaff off the threshing, drifting on the wind
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.12, "breathe": 0.08}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold"], "count": 5, "size": 0.35, "fall": 4, "wind": 14, "sway": 10,
                    "spin": 20}


def generate_tilting_fields():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
