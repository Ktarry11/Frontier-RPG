"""
Bake the Venture Co. Mine (tools/handbuilt_mulgore_venture_mine.py).

    PYTHONPATH=. python3 tools/bake_mulgore_venture_mine.py [--preview DIR]

Mulgore's own ground, reused (the survivors' cave's recipe): red mud underfoot, trodden camp earth in the hall and the
gallery where people live, pyre ash at the deep face, the mesa's granite for the walls of a mine cut into hard rock.
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_mulgore_venture_mine as VM
from tools.bake_durotar_caves import M, dim

MU = "mulgore/ground/mu_"
NA = "mulgore/ground/na_"


def _room(rname, pad=0):
    x, y, w, h = VM.ROOM_NAMES[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec():
    VM.build()
    return dict(
        build="build_baked", seed=663, slug="venture_mine",
        materials={"floor": M(MU + "red_mud"), "ash_f": M(MU + "pyre_ash"), "earth_f": M(NA + "camp_earth"),
                   "water_s": M(MU + "stream"), "water_d": M(MU + "deep_water"),
                   "wall": M(dim(MU + "granite", 0.68)), "sand_w": M(dim(MU + "red_sandstone", 0.6))},
        floor_keys=["floor", "ash_f", "earth_f"],
        wall_keys=["wall", "sand_w"],
        floors={"earth_f": [_room("The Goblin Hall", -2), _room("Gazzik's Office", -1), _room("The Miners' Gallery", -2)],
                "ash_f": [_room("The Deep Face", -3)]},
        walls={"sand_w": [_room("The Adit", 3)]},
        pools=[[]],
        cfg=dict(ao=0.5, depth=0.88, lip=20, lip_col=(0.95, 0.62, 0.45), deep_dark=0.42,
                 foam_col=(230, 220, 210), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec()
    BD.SPECS = {"venture_mine": s}
    BD.C = types.SimpleNamespace(BAKED=VM.BAKED, build_baked=VM.build_baked)
    BD.bake_spec("venture_mine", pv)
