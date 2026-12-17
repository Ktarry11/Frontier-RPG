"""
Bake the Founders' Deep (tools/handbuilt_founders_deep.py), in the Caelora CS tiles.

    PYTHONPATH=. python3 tools/bake_founders_deep.py [--preview DIR]

  THE DIG        torn earth inside patched walls: the Ascendancy's trench
  THE NAVE and THE TRANSEPT   worn marble and marble rubble between ruined marble walls
  THE CHAPELS    vault floors
  THE APSE       pale travertine inside vault walls, under the founders' dome
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools.bake_admiralty_yards import _cover, _room, _fill

from tools import handbuilt_founders_deep as FD

CS = "caelora/ground/"


def spec_founders_deep():
    S = FD.SPEC
    chapels = (_cover(S, "The Herald's Chapel", 2) + _cover(S, "The Bearers' Chapel") + _cover(S, "The Vigil Chapel")
               + _cover(S, "The Ossuary"))
    return dict(
        build="build_baked", seed=1031, slug="founders_deep",
        materials={"floor": M(dim(CS + "cs_cellar_flags", 0.66), dim(CS + "cs_abandoned_marble", 0.66)),
                   "dig": M(dim(CS + "cs_fissure_earth", 0.66)),
                   "nave": M(dim(CS + "cs_abandoned_marble", 0.68), dim(CS + "cs_marble_rubble", 0.66)),
                   "chapel": M(dim(CS + "cs_vault_floor", 0.66)),
                   "apse": M(dim(CS + "cs_travertine", 0.66)),
                   "wall": M(dim(CS + "cs_wall_ruined_marble", 0.52)),
                   "dig_w": M(dim(CS + "cs_wall_patched", 0.5)),
                   "vault_w": M(dim(CS + "cs_wall_vault", 0.52))},
        floor_keys=["floor", "dig", "nave", "chapel", "apse"],
        wall_keys=["wall", "dig_w", "vault_w"],
        floors={"dig": _fill(52, 100, 100, 129), "nave": _cover(S, "The Nave") + _cover(S, "The Transept"),
                "chapel": chapels, "apse": _cover(S, "The Apse")},
        walls={"dig_w": _room(S, "The Dig", 6), "vault_w": _room(S, "The Apse", 6)},
        pools=[],
        cfg=dict(ao=0.48, depth=0.74, lip=12, lip_col=(0.92, 0.90, 0.86), deep_dark=0.4,
                 foam_col=(220, 214, 204), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec_founders_deep()
    BD.SPECS = {s["slug"]: s}
    BD.C = types.SimpleNamespace(BAKED=FD.BAKED, build_baked=FD.build_baked)
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
