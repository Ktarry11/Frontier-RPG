"""
Bake the Gilded Canopy's underground (tools/handbuilt_caelora_canopy_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_canopy_caves.py [glimmerpools rootmothers_hollow] [--preview DIR]

  THE GLIMMERPOOLS       fissured earth in the grotto, emerald moss and spore moss on the terraces where the sap keeps
                         them wet, the Underdark's glowing lumen water in the pools; lichen stone walls
  ROOTMOTHER'S HOLLOW    root tangle and earth down the roots, moss and gold flowers in the Knot and the heart; the walls are the
                         tree's own bark
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_canopy_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
UD = "underdark/materials/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_pools():
    CC.build_pools_full()
    R = CC.POOLS_ROOMS
    return dict(
        build="build_pools_baked", seed=751, slug="glimmerpools",
        materials={"floor": M(dim(CS + "cs_pool_stone", 0.75), dim(CS + "cs_glowspeck_earth", 0.8)),
                   "moss": M(dim(CS + "cs_glow_moss", 0.8), dim(CS + "cs_travertine", 0.85)),
                   "water_s": M(UD + "ud_lumen_shallow"), "water_d": M(UD + "ud_lumen_deep"),
                   "wall": M(dim(CS + "cs_wall_lichen_drip", 0.7))},
        floor_keys=["floor", "moss"],
        wall_keys=["wall"],
        floors={"moss": [_room(R, "The Low Terrace", -2), _room(R, "The Middle Terrace", -2),
                         _room(R, "The High Terrace", -2), _room(R, "The Wellpool", -1)]},
        walls={},
        pools=[CC.POOLS_POOLS],
        cfg=dict(ao=0.42, depth=0.72, lip=14, lip_col=(0.80, 0.95, 1.0), deep_dark=0.35,
                 foam_col=(170, 235, 245), glows=[]),
    )


def spec_hollow():
    CC.build_hollow_full()
    R = CC.HOLLOW_ROOMS
    return dict(
        build="build_hollow_baked", seed=753, slug="rootmothers_hollow",
        materials={"floor": M(dim(CS + "cs_woven_roots", 0.75), dim(CS + "cs_rootlet_loam", 0.75)),
                   "heart_f": M(dim(CS + "cs_heartwood_rings", 0.8), dim(CS + "cs_sap_glaze", 0.75)),
                   "wall": M(dim(CS + "cs_wall_deep_bark", 0.6))},
        floor_keys=["floor", "heart_f"],
        wall_keys=["wall"],
        floors={"heart_f": [_room(R, "The Heart of the Roots", -1), _room(R, "The Knot", -2)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.45, depth=0.75, lip=12, lip_col=(1.0, 0.92, 0.75), deep_dark=0.40,
                 foam_col=(220, 210, 180), glows=[]),
    )


SPECS = {"glimmerpools": (CC.POOLS_NAME, spec_pools, CC.POOLS_BAKED),
         "rootmothers_hollow": (CC.HOLLOW, spec_hollow, CC.HOLLOW_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
