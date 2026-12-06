"""
Bake the Survivors' Cave (tools/handbuilt_mulgore_survivors_cave.py).

    PYTHONPATH=. python3 tools/bake_mulgore_survivors_cave.py [--preview DIR]

Mulgore's own ground, reused (Kyle, 5 Dec 2026: "we can use most of the tiles we have so dont go wild"): red mud
underfoot, the pyre ash round the hearth, the camp's trodden earth where they sleep, the sandstone and granite of the
mesa for the walls.
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_mulgore_survivors_cave as SC
from tools.bake_durotar_caves import M, dim

MU = "mulgore/ground/mu_"
NA = "mulgore/ground/na_"


def _room(rname, pad=0):
    x, y, w, h = SC.ROOM_NAMES[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec():
    SC.build()
    return dict(
        build="build_baked", seed=661, slug="survivors_cave",
        materials={"floor": M(MU + "red_mud"), "ash_f": M(MU + "pyre_ash"), "earth_f": M(NA + "camp_earth"),
                   "water_s": M(MU + "stream"), "water_d": M(MU + "deep_water"),
                   "wall": M(dim(MU + "red_sandstone", 0.62)), "granite_w": M(dim(MU + "granite", 0.7))},
        floor_keys=["floor", "ash_f", "earth_f"],
        wall_keys=["wall", "granite_w"],
        floors={"ash_f": [_room("The Hearth", -3), _room("The Larder", -1)],
                "earth_f": [_room("Ruth's Wall", -2), _room("Noor's Ward", -2), _room("The Chapel", -1)]},
        walls={"granite_w": [_room("The Edge", 4), _room("The Larder", 4)]},
        pools=[[]],
        cfg=dict(ao=0.48, depth=0.88, lip=20, lip_col=(0.95, 0.62, 0.45), deep_dark=0.42,
                 foam_col=(230, 220, 210), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec()
    BD.SPECS = {"survivors_cave": s}
    BD.C = types.SimpleNamespace(BAKED=SC.BAKED, build_baked=SC.build_baked)
    BD.bake_spec("survivors_cave", pv)
