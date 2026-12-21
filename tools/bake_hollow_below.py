"""
Bake the Hollow Below's three layers (tools/handbuilt_hollow_below.py).

    PYTHONPATH=. python3 tools/bake_hollow_below.py [burial depths sanctuary] [--preview DIR]

  THE ANCIENT        bone dust and grave earth, bone crust in the ossuary and the barrow, pale ash round the spirit well,
  BURIAL GROUNDS     grey cliff walls, the well itself dark and still
  THE HIDDEN         root soil and amber litter, woven roots in the root hall, amethyst gravel in the crystal gallery,
  DEPTHS             spring mud round the shrine pool, lichen-drip walls, clear spring water
  THE FORGOTTEN      black rock and grave flags, black glass under the throne and the heart, black veins in the pit,
  SANCTUARY          ruined marble walls gone dark, a black pond
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_hollow_below as HB

DS = "desolace/ground/ds_"
CG = "caelora/ground/cs_"
DW = "deadwind/ground/dw_"


def _sub(floor, name, pad=0):
    x0, y0, w, h = HB.FLOOR[floor]["subzones"][name]
    return [(x0 + w / 2, y0 + h / 2, w / 2 + pad, h / 2 + pad)]


def spec_burial():
    F = HB.BURIAL
    return dict(
        build="build_burial_baked", seed=1260, slug=HB.SLUG[F],
        materials={"floor": M(dim(DS + "bone_dust", 0.56), dim(DW + "grave_earth", 0.56)),
                   "bone_f": M(dim(DW + "bone_crust", 0.56)),
                   "well_f": M(dim(DS + "ash_pale", 0.56)),
                   "water_s": M(dim(DW + "black_pond", 0.9)), "water_d": M(dim(DW + "black_pond", 0.7)),
                   "wall": M(dim(DS + "grey_cliff", 0.42))},
        floor_keys=["floor", "bone_f", "well_f"], wall_keys=["wall"],
        floors={"bone_f": _sub(F, "The Ossuary Field", -6) + _sub(F, "The Warlord's Barrow", -6),
                "well_f": _sub(F, "The Spirit Well", -8)},
        walls={}, pools=[HB.FLOOR[F]["pools"]],
        cfg=dict(ao=0.5, depth=0.88, lip=12, lip_col=(0.55, 0.62, 0.72), deep_dark=0.4,
                 foam_col=(170, 200, 230), glows=[]),
    )


def spec_depths():
    F = HB.DEPTHS
    return dict(
        build="build_depths_baked", seed=1261, slug=HB.SLUG[F],
        materials={"floor": M(dim(DW + "root_soil", 0.56), dim(CG + "amber_litter", 0.56)),
                   "root_f": M(dim(CG + "woven_roots", 0.56)),
                   "crystal_f": M(dim(CG + "amethyst_gravel", 0.56)),
                   "shrine_f": M(dim(DS + "spring_mud", 0.58)),
                   "water_s": M(DS + "spring_water"), "water_d": M(dim(DS + "spring_water", 0.72)),
                   "wall": M(dim(CG + "wall_lichen_drip", 0.42))},
        floor_keys=["floor", "root_f", "crystal_f", "shrine_f"], wall_keys=["wall"],
        floors={"root_f": _sub(F, "The Root Hall", -6), "crystal_f": _sub(F, "The Crystal Gallery", -6),
                "shrine_f": _sub(F, "The Spring Shrine", -8)},
        walls={}, pools=[HB.FLOOR[F]["pools"]],
        cfg=dict(ao=0.48, depth=0.86, lip=14, lip_col=(0.5, 0.65, 0.6), deep_dark=0.36,
                 foam_col=(190, 225, 215), glows=[]),
    )


def spec_sanctuary():
    F = HB.SANCTUARY
    return dict(
        build="build_sanctuary_baked", seed=1262, slug=HB.SLUG[F],
        materials={"floor": M(dim(DW + "black_rock", 0.56), dim(DW + "grave_flags", 0.54)),
                   "glass_f": M(dim(DW + "black_glass", 0.56)),
                   "vein_f": M(dim(DW + "black_veins", 0.56)),
                   "water_s": M(dim(DS + "fel_basin", 0.85)), "water_d": M(dim(DW + "black_pond", 0.7)),
                   "wall": M(dim(CG + "wall_ruined_marble", 0.34))},
        floor_keys=["floor", "glass_f", "vein_f"], wall_keys=["wall"],
        floors={"glass_f": _sub(F, "The Throne of Tharaz", -8) + _sub(F, "The Heart's Chamber", -8),
                "vein_f": _sub(F, "The Chained Pit", -6) + _sub(F, "The Oracle's Temple", -8)},
        walls={}, pools=[HB.FLOOR[F]["pools"]],
        cfg=dict(ao=0.52, depth=0.9, lip=14, lip_col=(0.4, 0.62, 0.4), deep_dark=0.44,
                 foam_col=(150, 210, 140), glows=[]),
    )


SPECS = {"burial": (HB.BURIAL, spec_burial), "depths": (HB.DEPTHS, spec_depths),
         "sanctuary": (HB.SANCTUARY, spec_sanctuary)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        floor, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = types.SimpleNamespace(BAKED=HB.BAKED[floor], **{spec["build"]: getattr(HB, spec["build"])})
        BD.bake_spec(spec["slug"], pv)
