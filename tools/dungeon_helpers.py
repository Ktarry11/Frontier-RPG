"""
What the hand-built dungeons share: the prop lookup, and the little things done to a map (reach, seal, snap to the floor). They started in
the Lapidary's builder and half the dungeons borrowed them from there; they've lived here since it moved onto the cave kit, 22 Dec 2026.
"""
import os
from collections import deque

_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/", "assets/props/")
_PROP_INDEX = {}
SKIPPED = []


def _path(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return f"{d}{name}.png"
    if name not in _PROP_INDEX and "" not in _PROP_INDEX:        # "" marks that everything's been looked through once
        _PROP_INDEX[""] = ""
        import glob
        for where in ("assets/tiles/*/props/*.png", "assets/tiles/*_props/*.png", "assets/tiles/*/*_props/*.png", "assets/tiles/*/*/props/*.png"):
            for p in sorted(glob.glob(where)):
                _PROP_INDEX.setdefault(os.path.basename(p)[:-4], p)
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def _more_props():
    """Also the cave props' bones, Ragefire's shackles and Scholomance's cages and jars: _path only reads assets/tiles/*/props."""
    import glob
    for pat in ("assets/tiles/*/props/*.png", "assets/tiles/cave_props/*.png", "assets/tiles/dungeon_props/*.png",
                "assets/tiles/plaguelands/dungeon_props/*.png"):
        for f in glob.glob(pat):
            _PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def _shape(b, spec):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0))
    else:
        b.lobes(spec[1])


def _reach(zone, start):
    """Every tile you can walk to from start."""
    import numpy as np
    from scipy.ndimage import label
    ok = zone.walk_mask()
    ok[start[1]][start[0]] = True                    # you're standing on it, whatever it is
    lab, _n = label(ok)
    ys, xs = np.nonzero(lab == lab[start[1], start[0]])
    return set(zip(xs.tolist(), ys.tolist()))


def _seal(zone, start):
    from scipy.ndimage import label
    ok = zone.walk_mask()
    ok[start[1], start[0]] = True
    lab, _n = label(ok)
    ok[start[1], start[0]] = zone.is_walkable(*start)
    for y, x in zip(*(ok & (lab != lab[start[1], start[0]])).nonzero()):
        zone.collision_layer[int(y)][int(x)] = "rock"


def _dress(b, spec):
    z = b.zone
    for (name, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            SKIPPED.append((name, x, y))
            continue
        b.prop(_path(name), spot[1], spot[2], h, solid=solid, fraction=0.3)


def _snap(zone, spots, rad=8):
    out = []
    for (x, y, m, lvl) in spots:
        if zone.is_walkable(x, y):
            out.append((x, y, m, lvl))
            continue
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                    if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)),
                   default=None)
        if best is None:
            raise AssertionError(("trash with no floor within reach", zone.name, m, x, y))
        out.append((best[1], best[2], m, lvl))
    return out
