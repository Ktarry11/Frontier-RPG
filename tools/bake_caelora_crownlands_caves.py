"""
Bake the Crownlands' underground (tools/handbuilt_caelora_crownlands_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_crownlands_caves.py [folly_grottoes levy_vaults] [--preview DIR]

  THE FOLLY GROTTOES  mossy courtyard stone on the walks, pool stone in the Shell Room and the Nymphaeum, gold leaf in
                      the menagerie; vine-grown marble walls, turquoise water
  THE LEVY VAULTS     vault floor in the strongrooms and the ring, travertine in the Counting Hall, gold sandstone in
                      the Seal Room (no emblem tiles); vault walls, gold palace stone round the Seal Room
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_crownlands_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
SK = "sky/ground/"
AB = "ascendancy/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_grottoes():
    CC.build_grottoes_full()
    R = CC.GROT_ROOMS
    return dict(
        build="build_grottoes_baked", seed=801, slug="folly_grottoes",
        materials={"floor": M(dim(CS + "cs_mossy_courtyard", 0.72), dim(CS + "cs_overgrown_paving", 0.72)),
                   "shell": M(dim(CS + "cs_pool_stone", 0.75)),
                   "den": M(dim(CS + "cs_gold_leaf_floor", 0.7)),
                   "water_s": M(CS + "cs_turquoise_pool"), "water_d": M(dim(CS + "cs_turquoise_pool", 0.7)),
                   "wall": M(dim(CS + "cs_wall_marble_vines", 0.55))},
        floor_keys=["floor", "shell", "den"],
        wall_keys=["wall"],
        floors={"shell": [_room(R, "The Shell Room", 0), _room(R, "The Nymphaeum", 0)],
                "den": [_room(R, "The Menagerie Grotto", 0)]},
        walls={},
        pools=[], tile_water=True,            # the pools are built: read from the tiles
        cfg=dict(ao=0.44, depth=0.72, lip=12, lip_col=(1.0, 0.92, 0.75), deep_dark=0.36,
                 foam_col=(220, 240, 235), glows=[]),
    )


def spec_vaults():
    CC.build_vaults_full()
    R = CC.VAULT_ROOMS
    return dict(
        build="build_vaults_baked", seed=803, slug="levy_vaults",
        materials={"floor": M(dim(CS + "cs_vault_floor", 0.72), dim(CS + "cs_cellar_flags", 0.72)),
                   "hall": M(dim(CS + "cs_travertine", 0.7)),
                   "seal": M(dim(CS + "cs_sandstone_paving", 0.72)),
                   "wall": M(dim(CS + "cs_wall_vault", 0.55)),
                   "gold_w": M(dim(CS + "cs_wall_palace_gold", 0.55))},
        floor_keys=["floor", "hall", "seal"],
        wall_keys=["wall", "gold_w"],
        floors={"hall": [_room(R, "The Counting Hall", 0)], "seal": [_room(R, "The Seal Room", 0)]},
        walls={"gold_w": [_room(R, "The Seal Room", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.9, 0.7), deep_dark=0.38,
                 foam_col=(220, 210, 200), glows=[]),
    )


SPECS = {"folly_grottoes": (CC.GROTTOES, spec_grottoes, CC.GROT_BAKED),
         "levy_vaults": (CC.VAULTS, spec_vaults, CC.VAULT_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
