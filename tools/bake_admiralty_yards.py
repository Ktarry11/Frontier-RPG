"""
Bake both wings of the Admiralty Yards (tools/handbuilt_admiralty_slipways.py and tools/handbuilt_admiralty_flagship.py).

    PYTHONPATH=. python3 tools/bake_admiralty_yards.py [slipways flagship] [--preview DIR]

  THE SLIPWAYS   yard setts through the gate shed with timber walls, the three slips decked in greased planking, the
                 mould loft in pale boards where the hulls are drawn out, the plate foundry in slag and soot inside
                 foundry brick
  THE FLAGSHIP   the cradle in yard setts; inside her, gilded deck planking down both batteries with the hull's timber
                 for walls; the waist in pale decking, open to the sky; the engine in engine plate round the anchors'
                 cage; the stern castle in black marble veined with gold, inside gold-trimmed walls, the only room that was built to be
                 looked at
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_admiralty_slipways as SW
from tools import handbuilt_admiralty_flagship as FS

UF = "underforge/ground/"
SK = "sky/ground/"


def _fill(x0, y0, x1, y1, step=3.0, r=2.6):
    """Small overlapping patches tiling a box edge to edge, so a room's floor fills it and isn't an oval inside it."""
    out = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            out.append((x, y, r, r))
            x += step
        y += step
    return out


def _along(pts, half, step=2.5):
    """Patches down a passage's line, as wide as the passage."""
    import math
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / step))
        for i in range(n + 1):
            t = i / n
            out.append((ax + (bx - ax) * t, ay + (by - ay) * t, half, half))
    return out


def _cover(spec, name, pad=1):
    """The whole of a room: a rect tiled edge to edge, or each lobe a little larger."""
    r = spec["rooms"][name]
    if r[0] == "rect":
        _k, x0, y0, x1, y1 = r[:5]
        return _fill(x0 - pad, y0 - pad, x1 + pad, y1 + pad)
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in r[1]]


def _room(spec, name, pad=2):
    r = spec["rooms"][name]
    if r[0] == "rect":
        _k, x0, y0, x1, y1 = r[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in r[1]]


def spec_slipways():
    S = SW.SPEC
    slips = _cover(S, "The East Slip") + _cover(S, "The Middle Slip") + _cover(S, "The West Slip")
    return dict(
        build="build_baked", seed=981, slug="admiralty_slipways",
        materials={"floor": M(dim(UF + "uf_yard_setts", 0.66)),
                   "slip": M(dim(SK + "sk_deck_planks", 0.6)),
                   "loft": M(dim(SK + "sk_deck_pale", 0.66)),
                   "foundry": M(dim(UF + "uf_slag_floor", 0.78), dim(UF + "uf_soot_stone", 0.7)),
                   "wall": M(dim(UF + "uf_timber_wall", 0.46)),
                   "brick_w": M(dim(UF + "uf_foundry_brick", 0.46))},
        floor_keys=["floor", "slip", "loft", "foundry"],
        wall_keys=["wall", "brick_w"],
        floors={"slip": slips, "loft": _cover(S, "The Mould Loft"), "foundry": _cover(S, "The Plate Foundry", 2)},
        walls={"brick_w": _room(S, "The Plate Foundry", 6)},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.92, 0.80), deep_dark=0.38,
                 foam_col=(222, 208, 190), glows=[]),
    )


def spec_flagship():
    S = FS.SPEC
    decks = (_along(FS.PORT, 5.0) + _along(FS.STARBOARD, 5.0) + _cover(S, "The Port Battery", 2)
             + _cover(S, "The Starboard Battery", 2) + _cover(S, "The Forecastle", 2))
    return dict(
        build="build_baked", seed=983, slug="admiralty_flagship",
        materials={"floor": M(dim(UF + "uf_yard_setts", 0.66)),
                   "deck": M(dim(SK + "sk_deck_brass", 0.62)),
                   "waist": M(dim(SK + "sk_deck_pale", 0.7)),
                   "engine": M(dim(SK + "ae_engine_plates", 0.7)),
                   "stern": M(dim(SK + "ab_gold_black_marble", 0.72)),
                   "wall": M(dim(UF + "uf_timber_wall", 0.46)),
                   "gold_w": M(dim("caelora/ground/cs_wall_marble_gold", 0.5))},
        floor_keys=["floor", "deck", "waist", "engine", "stern"],
        wall_keys=["wall", "gold_w"],
        floors={"deck": decks, "waist": _cover(S, "The Waist"), "engine": _cover(S, "The Engine", 1),
                "stern": _cover(S, "The Stern Castle")},
        walls={"gold_w": _room(S, "The Stern Castle", 6)},
        pools=[],
        cfg=dict(ao=0.44, depth=0.72, lip=12, lip_col=(1.0, 0.94, 0.84), deep_dark=0.36,
                 foam_col=(226, 214, 196), glows=[]),
    )


SPECS = {"slipways": (spec_slipways, SW), "flagship": (spec_flagship, FS)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        fn, mod = SPECS[k]
        s = fn()
        BD.SPECS = {s["slug"]: s}
        BD.C = types.SimpleNamespace(BAKED=mod.BAKED, build_baked=mod.build_baked)
        BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
