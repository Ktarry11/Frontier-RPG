"""
Bake the Oubliette's two floors (tools/handbuilt_oubliette.py), in Aurelion's own stone.

    PYTHONPATH=. python3 tools/bake_oubliette.py [gaol forgetting] [--preview DIR]

  THE GAOL        cellar flags and slate down the galleries and the cell blocks; the vault floor in the Receiving
                  Hall, the white lab tile in the Study, broken marble in the Breach, crystal decking at the Chain Lift.
                  The shaft's mouth is a black drop, not rock
  THE FORGETTING  fissured and wet stone where the dropped landed, slate in the Sorting, the vault floor in the
                  Chamber of Silences, and the Gnawers' slime and chewed crystal in their warren, bored rock round it
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_oubliette as O

CG = "caelora/ground/cs_"


def _room(floor, name, pad=2):
    spec = O.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_gaol():
    F = O.GAOL
    x0, y0, x1, y1 = O.PIT
    return dict(
        build="build_gaol_baked", seed=1052, slug="oubliette",
        materials={"floor": M(dim(CG + "cellar_flags", 0.62), dim(CG + "blue_slate", 0.62)),
                   "hall_f": M(dim(CG + "vault_floor", 0.64)),
                   "study_f": M(dim(CG + "lab_tile", 0.46)),
                   "breach_f": M(dim(CG + "marble_rubble", 0.6), dim(CG + "blue_rubble", 0.6)),
                   "lift_f": M(dim(CG + "crystal_decking", 0.6)),
                   "wall": M(dim(CG + "wall_cellar", 0.42)),
                   "pit_w": M(dim(CG + "wet_stone", 0.12))},
        floor_keys=["floor", "hall_f", "study_f", "breach_f", "lift_f"],
        wall_keys=["wall", "pit_w"],
        floors={"hall_f": _room(F, "The Receiving Hall", -1),
                "study_f": _room(F, "The Study", -1),
                "breach_f": _room(F, "The Breach", 1),
                "lift_f": _room(F, "The Chain Lift", -1)},
        walls={"pit_w": [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 - 1, (y1 - y0) / 2 - 1)]},
        pools=[],
        cfg=dict(ao=0.44, depth=0.86, lip=12, lip_col=(0.55, 0.52, 0.5), deep_dark=0.3,
                 foam_col=(170, 165, 160), glows=[]),
    )


def spec_forgetting():
    F = O.FORGETTING
    return dict(
        build="build_forgetting_baked", seed=1055, slug="oubliette_forgetting",
        materials={"floor": M(dim(CG + "fissured_rock", 0.58), dim(CG + "wet_stone", 0.56)),
                   "sort_f": M(dim(CG + "blue_slate", 0.58)),
                   "warren_f": M(dim(CG + "gnawer_slime", 0.6), dim(CG + "chewed_crystal", 0.58)),
                   "chamber_f": M(dim(CG + "vault_floor", 0.6)),
                   "wall": M(dim(CG + "wall_cellar", 0.36)),
                   "warren_w": M(dim(CG + "bored_rock", 0.4))},
        floor_keys=["floor", "sort_f", "warren_f", "chamber_f"],
        wall_keys=["wall", "warren_w"],
        floors={"sort_f": _room(F, "The Sorting", -1),
                "warren_f": _room(F, "The Gnawed Warren", 0),
                "chamber_f": _room(F, "The Chamber of Silences", -1)},
        walls={"warren_w": _room(F, "The Gnawed Warren", 6)},
        pools=[],
        cfg=dict(ao=0.5, depth=0.9, lip=12, lip_col=(0.45, 0.44, 0.48), deep_dark=0.36,
                 foam_col=(150, 150, 160), glows=[]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(O, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("gaol", "forgetting")]
    for key, fn, floor in (("gaol", spec_gaol, O.GAOL), ("forgetting", spec_forgetting, O.FORGETTING)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], O.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
