"""
Bake both wings of Vorgrun Hall (tools/handbuilt_vorgrun_upper.py and tools/handbuilt_vorgrun_deep.py).

    PYTHONPATH=. python3 tools/bake_vorgrun_hall.py [upper deep] [--preview DIR]

  THE UPPER HALL   the giants' frosted stone through the gatehall and the long hall with citadel walls; temple floor
                   in the tomb galleries; the chain forge in gravity-cracked stone with bronze walls; the throne hall in
                   gold marble, the only room in either wing that was built to be beautiful
  THE FROZEN DEEP  the Breath's own work: glacier and cracked ice round the round with ice walls; the chain-halls
                   cut in the Kharad's frost stone with citadel walls, where the giants built; the Binding in clear ice
                   over the chains' gravity cracks
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_vorgrun_upper as VU
from tools import handbuilt_vorgrun_deep as VD

CS = "caelora/ground/"
UD = "underdark/materials/"
SK = "sky/ground/"
CL = "cold_lands/ground/"


def _room(spec, name, pad=2):
    r = spec["rooms"][name]
    if r[0] == "rect":
        _k, x0, y0, x1, y1 = r[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in r[1]]


def spec_upper():
    S = VU.SPEC
    return dict(
        build="build_baked", seed=941, slug="vorgrun_upper",
        materials={"floor": M(dim(CL + "cl_stone_frost", 0.72)),
                   "tombs": M(dim(SK + "kh_temple_floor_clean", 0.68)),
                   "forge": M(dim(SK + "kh_gravity_cracks", 0.6)),
                   "throne": M(dim(SK + "kh_gold_marble", 0.66)),
                   "wall": M(dim(SK + "sk_ancient_wall", 0.38)),
                   "forge_w": M(dim(SK + "kh_bronze_wall", 0.45)),
                   "throne_w": M(dim(SK + "sk_ancient_wall", 0.44))},
        floor_keys=["floor", "tombs", "forge", "throne"],
        wall_keys=["wall", "forge_w", "throne_w"],
        floors={"tombs": _room(S, "The Tomb Galleries", 2), "forge": _room(S, "The Chain Forge", 2),
                "throne": _room(S, "The Throne Hall", 1)},
        walls={"forge_w": _room(S, "The Chain Forge", 6), "throne_w": _room(S, "The Throne Hall", 5)},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.86, 0.93, 1.0), deep_dark=0.38,
                 foam_col=(220, 232, 245), glows=[]),
    )


def spec_deep():
    halls = []
    for k, deg in VD.CORNERS.items():
        for r in range(24, VD.ROUND_R - 5, 6):
            x, y = VD._pt(r, deg)
            halls.append((x, y, 5, 5))
    posts = [(x, y, 8, 8) for (x, y) in VD.POSTS.values()]
    return dict(
        build="build_baked", seed=943, slug="vorgrun_deep",
        materials={"floor": M(dim(CL + "cl_glacier_ice", 0.74), dim(UD + "ud_ice_cracked", 0.72)),
                   "halls": M(dim(SK + "kh_frost_stone_clean", 0.66)),
                   "binding": M(dim(UD + "ud_ice_floor", 0.76), dim(SK + "kh_gravity_cracks", 0.7)),
                   "wall": M(dim(UD + "ud_ice_wall", 0.55)),
                   "stone_w": M(dim(SK + "sk_ancient_wall", 0.4))},
        floor_keys=["floor", "halls", "binding"],
        wall_keys=["wall", "stone_w"],
        floors={"halls": halls + posts, "binding": [(VD.C[0], VD.C[1], 15, 15)]},
        walls={"stone_w": [(x, y, 8, 8) for (x, y, _a, _b) in halls] + [(x, y, 11, 11) for (x, y, _a, _b) in posts]},
        pools=[],
        cfg=dict(ao=0.44, depth=0.72, lip=12, lip_col=(0.82, 0.94, 1.0), deep_dark=0.36,
                 foam_col=(220, 236, 248), glows=[]),
    )


class _Upper:
    BAKED = VU.BAKED
    build_baked = staticmethod(VU.build_baked)


class _Deep:
    BAKED = VD.BAKED
    build_baked = staticmethod(VD.build_baked)


SPECS = {"upper": (spec_upper, _Upper), "deep": (spec_deep, _Deep)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        fn, shim = SPECS[k]
        s = fn()
        BD.SPECS = {s["slug"]: s}
        BD.C = shim()
        BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
