"""
What the Unwound Hours' outside maps share (docs/caverns_of_time_brief.md, 23 Dec 2026): each age's trees and ground,
the clutter on it, and the layout steps, which are Un'Goro's (tools/ungoro_kit.build).

ART: old art first, and Kyle's sheets CT1-CX2 (docs/caverns_art_prompts.md) go in over it as they come. `have(name)` says
whether a new picture's been cut, so a map can ask for the new one and stand the old one in until then.
"""
from pathlib import Path

from tools import ungoro_kit as K

ROOT = Path(__file__).resolve().parent.parent
T = K.T
REGION = "The Unwound Hours"
CV = T + "caverns/props/"                 # sheets CP1-CP3, when they're cut
MG = T + "moonglade/props/"
MU = T + "mulgore/props/"
DM = T + "dire_maul/props/"
ASH = T + "ashenvale/props/"
BR = T + "barrens/props/"
CL = T + "cold_lands/props/"
FE, STV, WT, SK, AZ, SN, DP = K.FE, K.STV, K.WT, K.SK, K.AZ, K.SN, K.DP

ell = K.ell
generate = K.generate


def have(stem):
    return (ROOT / CV / f"{stem}.png").exists()


def props(L):
    P = K.props(L)
    for k, d in (("cv", CV), ("mg", MG), ("mu", MU), ("dm", DM), ("ash", ASH), ("br", BR), ("cl", CL)):
        P[k] = (lambda d: lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=d, **kw))(d)
    return P


_WHERE = {}


def where(stem):
    """The folder a picture's in: the props, the ways in, then the buildings."""
    if not _WHERE:
        for d in sorted((ROOT / T).glob("*/props")) + sorted((ROOT / T).glob("*/*/props")) + [ROOT / T / "cave_entrances", ROOT / T / "dungeon_props", ROOT / "assets/props/interiors", ROOT / "assets/props", ROOT / K.BLD, ROOT / T / "coastal_props", ROOT / T / "ship_props"]:
            for p in d.glob("*.png"):
                _WHERE.setdefault(p.stem, str(d.relative_to(ROOT)) + "/")
    return _WHERE[stem]


def put(L, rows, solid="core", nudge=6, **kw):
    """[(stem, x, y, height)] all at once."""
    for (n, x, y, h, *_b) in rows:
        L.prop(n, x, y, h, path_dir=where(n), solid=solid, nudge=nudge, **kw)


def flat(L, rows):
    """Things you walk over or past: rugs, flowers, bones."""
    put(L, rows, solid=False, nudge=3)


def build(M, desc, seed, trees, clutter, spacing=6.5, grove_keep=0.5):
    return K.build(M, desc, seed, spacing=spacing, grove_keep=grove_keep, trees=trees, clutter=clutter, region=getattr(M, "REGION", REGION))


def sheet(**over):
    """A baker's material sheet: Feralas's, with an age's own ground laid over it. Each is a path under assets/tiles."""
    from tools.bake_ashenvale import FERALAS_SHEET
    from tools.bake_ashenvale import T as TT
    from tools.zone_shapes import _Texture
    out = dict(FERALAS_SHEET)
    for k, v in over.items():
        if isinstance(v, tuple) and len(v) > 2:              # (path, how bright, how much colour, tint), as dress_module takes them
            out["av_" + k] = (_Texture(v), 0.5, None, None)
            continue
        path, off = v if isinstance(v, tuple) else (v, 0.5)
        out["av_" + k] = (TT / path, off, None, None)
    return out


def braid(S, pts, width, n=3, spread=1.7, seed=1):
    """A stream that's come apart into threads and keeps finding itself again: n strands that cross and part along one line.
    width and spread are one number, or one for each point."""
    import math
    import random
    rnd = random.Random(seed)
    ws = [width] * len(pts) if isinstance(width, (int, float)) else list(width)
    sp = [spread] * len(pts) if isinstance(spread, (int, float)) else list(spread)
    fine = []
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        k = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
        fine += [(x0 + (x1 - x0) * j / k, y0 + (y1 - y0) * j / k, ws[i] + (ws[i + 1] - ws[i]) * j / k, sp[i] + (sp[i + 1] - sp[i]) * j / k,
                  (y0 - y1), (x1 - x0)) for j in range(k)]
    fine.append((*pts[-1], ws[-1], sp[-1], fine[-1][4], fine[-1][5]))
    out = []
    for s in range(n):
        ph, line, wid = rnd.uniform(0, 6.3), [], []
        for i, (x, y, w, d, nx, ny) in enumerate(fine):
            L = math.hypot(nx, ny) or 1
            o = d * (math.sin(ph + i * 0.62) * 0.7 + (s - (n - 1) / 2) * 0.55)
            line.append((x + nx / L * o, y + ny / L * o))
            wid.append(max(0.25, w * (0.7 + 0.5 * math.sin(ph * 2 + i * 0.4) ** 2)))
        out.append(S.stroke(line, wid, 0.25, seed=seed * 10 + s))
    return S.many(out)


def install(M, spec, desc, seed, trees=None, clutter=(), spacing=7.0, grove_keep=0.5, name=None):
    """The hooks every map's module has to have (what the baker and the game ask it for), put in its globals()."""
    import sys
    for k in ("MESAS", "RIDGES", "WOODS", "BELTS", "RIVERS", "FORDS", "MOON_POOLS", "BURNED_PATCHES", "CORRUPT_PATCHES", "BLUEBELL_PATCHES",
              "PAVED_PATCHES", "NO_FOAM", "CHEST_SPOTS", "NO_TREES"):
        M.setdefault(k, [])
    for k in ("LAKES", "DEEP_SHRINK", "CAVES"):
        M.setdefault(k, {})
    M.setdefault("CLEARINGS", [(M["W"] / 2, M["H"] / 2, 6, 6)])
    M.setdefault("LUSH", 0.5)
    M["PORTALS"] = {xy: dest for xy, (dest, _a) in M["DOORS"].items()}
    M["ARRIVALS"] = [a for _d, a in M["DOORS"].values()]
    M["fields"], M["tile_kind"] = spec.fields, spec.tile_kind
    M["road_dist"] = lambda gx, gy, names=None: spec.road_dist(gx, gy, names)
    trod = M.get("TRODDEN") or [(0, 0, 0.1, 0.1)]

    def satyr_field(P, wp):
        import numpy as np
        return np.maximum.reduce([P.blob(x, y, rx, ry, 0.7, wp) for (x, y, rx, ry) in trod])

    M["satyr_field"] = satyr_field
    me = M["__name__"]
    trees = trees or {"big": [], "mid": [], "small": [], "woods": []}
    M["build_layout"] = lambda: build(sys.modules[me], desc, seed, trees, list(clutter), spacing, grove_keep)
    M["generate"] = lambda: K.generate(sys.modules[me])
    M["shape_preview"] = lambda path, scale=4: spec.shape_preview(path, scale, portals=list(M["DOORS"]), npc=list(M["NPC_POSITIONS"].values()))
