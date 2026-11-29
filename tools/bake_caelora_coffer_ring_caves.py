"""
Bake the Coffer Ring's underground (tools/handbuilt_caelora_coffer_ring_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_coffer_ring_caves.py [underhang bonded_vaults] [--preview DIR]

  THE UNDERHANG       bored rock and chewed crystal round the Drop, the storm rock of the rim on the ledges; island
                      rock walls
  THE BONDED VAULTS   the Ascendancy's parade flags in the aisles, the vault floor in the Strongroom, cellar flags in
                      the bays; vault walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_coffer_ring_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
SK = "sky/ground/"
AB = "ascendancy/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_underhang():
    CC.build_underhang_full()
    R = CC.HANG_ROOMS
    return dict(
        build="build_underhang_baked", seed=781, slug="underhang",
        materials={"floor": M(dim(SK + "sk_storm_rock", 0.7), dim(SK + "sk_island_rock", 0.7)),
                   "gnawed": M(dim(CS + "cs_bored_rock", 0.7), dim(CS + "cs_chewed_crystal", 0.7)),
                   "wall": M(dim(CS + "cs_wall_crystal_vault", 0.5))},
        floor_keys=["floor", "gnawed"],
        wall_keys=["wall"],
        floors={"gnawed": [_room(R, "The Gnawing", 2), _room(R, "The East Hollows", 2), _room(R, "The Drop", 4)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.80, 0.88, 1.0), deep_dark=0.40,
                 foam_col=(200, 220, 240), glows=[]),
    )


def spec_vaults():
    CC.build_vaults_full()
    R = CC.VAULTS_ROOMS
    return dict(
        build="build_vaults_baked", seed=783, slug="bonded_vaults",
        materials={"floor": M(dim(CS + "cs_cellar_flags", 0.72)),
                   "aisle": M(dim(CS + "cs_garrison_yard", 0.72)),
                   "strong": M(dim(CS + "cs_vault_floor", 0.78)),
                   "wall": M(dim(CS + "cs_wall_vault", 0.58))},
        floor_keys=["floor", "aisle", "strong"],
        wall_keys=["wall"],
        floors={"aisle": [_room(R, "The Upper Aisle", 0), _room(R, "The Lower Aisle", 0), _room(R, "The Tally Hall", 0)],
                "strong": [_room(R, "The Strongroom", 0)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.44, depth=0.70, lip=12, lip_col=(0.85, 0.92, 1.0), deep_dark=0.35,
                 foam_col=(200, 220, 240), glows=[]),
    )


SPECS = {"underhang": (CC.UNDERHANG, spec_underhang, CC.HANG_BAKED),
         "bonded_vaults": (CC.VAULTS, spec_vaults, CC.VAULTS_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
