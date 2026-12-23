"""
Bake Durnholde Keep and Dun Garok. (Azurelode Mine is tools/bake_last_caves.py.)

    PYTHONPATH=. python3 tools/bake_hillsbrad_caves.py [durnholde_keep|dun_garok ...] [--preview DIR]
"""
import sys

from tools import bake_durotar_caves as BD
from tools import bake_nb_caves as NB
from tools import handbuilt_durnholde as DK
from tools import handbuilt_dun_garok as DG
from tools.bake_durotar_caves import M, VC


def spec_durnholde():
    """Durnholde is built, not dug: flagstone and keep wall, with the undercroft going dark."""
    CS = "caves/seamless/"
    ux, uy = 70, 28                       # the undercroft
    hx, hy = 70, 46                       # the Lord's Hall
    return dict(
        build="build_durnholde_baked", seed=523, slug="durnholde_keep",
        materials={
            "floor": M(CS + "keep_floor_a"), "hall_f": M(CS + "castle_floor_b_a"),
            "wall": M(CS + "keep_wall_a"), "dark_w": M(CS + "castle_wall_dark_a"),
        },
        floor_keys=["floor", "hall_f"],
        wall_keys=["wall", "dark_w"],
        # The hall keeps its better flagstone; the undercroft's walls go black, which is the whole
        # reason the Syndicate stopped going down there.
        floors={"hall_f": [(hx, hy, 22, 13)]},
        walls={"dark_w": [(ux, uy, 30, 16)]},
        pools=[],
        cfg=dict(ao=0.52, depth=0.88, lip=22, lip_col=(0.70, 0.68, 0.64), deep_dark=0.5,
                 foam_col=(200, 200, 205), glows=[]),
    )


def spec_dun_garok():
    """Warm dwarf-cut stone, deliberately the opposite temperature to Durnholde's cold blue-grey keep.

    dg_stone_a was the obvious pick by NAME and was wrong - it is bright orange riveted plating (mean colour
    140,65,39) and the hold came out looking like a copper boiler. Chosen by looking at the textures instead.
    """
    CS = "caves/seamless/"
    cx, cy = 47, 11                       # the crypt
    hx, hy = 45, 36                       # the Great Hall
    return dict(
        build="build_dun_garok_baked", seed=617, slug="dun_garok",
        materials={
            # keep_floor_a is the only floor in the set with a real flagstone GRID; the castle floors are
            # mottled rubble, which reads as a cave no matter how square the room is. Durnholde also uses
            # it, so Dun Garok stays distinct on the WALLS (warm brown vs blue-grey) and the grade.
            "floor": M(CS + "keep_floor_a"), "hall_f": M(CS + "castle_floor_b_a"),
            "wall": M(CS + "castle_wall_a"), "dark_w": M(CS + "castle_wall_dark_a"),
        },
        floor_keys=["floor", "hall_f"],
        wall_keys=["wall", "dark_w"],
        floors={"hall_f": [(hx, hy, 22, 12)]},
        walls={"dark_w": [(cx, cy, 28, 12)]},
        pools=[],
        # Lower ao and lip than the cave specs: ambient occlusion and a fat wall lip are what make a dug
        # space read as dug. A built hold wants its corners to stay corners.
        cfg=dict(ao=0.34, depth=0.80, lip=12, lip_col=(0.80, 0.74, 0.62), deep_dark=0.42,
                 foam_col=(205, 200, 190), glows=[]),
    )


MODULES = {"durnholde_keep": DK, "dun_garok": DG}
SPECS = {"durnholde_keep": spec_durnholde, "dun_garok": spec_dun_garok}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    BD.SPECS = {k: SPECS[k]() for k in keys}
    for k in keys:
        BD.C = MODULES[k]
        BD.bake_spec(k, pv)
