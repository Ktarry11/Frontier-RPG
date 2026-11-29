"""
Bake the Lenswold's underground (tools/handbuilt_caelora_lenswold_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_lenswold_caves.py [specimen_vaults undercroft] [--preview DIR]

  THE SPECIMEN VAULTS  lab tile through the corridors and cells, the old vault floor in the sorting hall and Specimen
                       Nine's cell; the vault walls
  THE UNDERCROFT       worn star-marble in the galleries, the observatory floor round the engine; crystal-vault walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_lenswold_caves as LC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
SK = "sky/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_vaults():
    LC.build_vaults_full()
    R = LC.VAULTS_ROOMS
    return dict(
        build="build_vaults_baked", seed=761, slug="specimen_vaults",
        materials={"floor": M(dim(CS + "cs_lab_tile", 0.7), dim(CS + "cs_cellar_flags", 0.7)),
                   "hall": M(dim(CS + "cs_vault_floor", 0.75)),
                   "wall": M(dim(CS + "cs_wall_vault", 0.6))},
        floor_keys=["floor", "hall"],
        wall_keys=["wall"],
        floors={"hall": [_room(R, "The Sorting Hall", 0), _room(R, "Specimen Nine's Vault", 0)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.45, depth=0.72, lip=12, lip_col=(0.85, 0.92, 1.0), deep_dark=0.35,
                 foam_col=(200, 220, 240), glows=[]),
    )


def spec_undercroft():
    LC.build_undercroft_full()
    R = LC.UNDER_ROOMS
    return dict(
        build="build_undercroft_baked", seed=763, slug="undercroft",
        materials={"floor": M(dim(CS + "cs_star_marble", 0.65), dim(CS + "cs_abandoned_marble", 0.65)),
                   "engine": M(dim(SK + "ae_observatory_floor", 0.75)),
                   "wall": M(dim(CS + "cs_wall_crystal_vault", 0.55))},
        floor_keys=["floor", "engine"],
        wall_keys=["wall"],
        floors={"engine": [_room(R, "The Engine", -4)], "floor": []},
        walls={},
        pools=[],
        cfg=dict(ao=0.48, depth=0.76, lip=12, lip_col=(0.80, 0.90, 1.0), deep_dark=0.40,
                 foam_col=(200, 220, 240), glows=[]),
    )


SPECS = {"specimen_vaults": (LC.VAULTS, spec_vaults, LC.VAULTS_BAKED),
         "undercroft": (LC.UNDERCROFT, spec_undercroft, LC.UNDER_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(LC, spec["build"])})
        BD.bake_spec(k, pv)
