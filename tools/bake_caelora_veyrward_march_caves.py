"""
Bake the Veyrward March's underground (tools/handbuilt_caelora_veyrward_march_caves.py). Each cave has a part that
doesn't look like the rest (Kyle: "zones in zones").

    PYTHONPATH=. python3 tools/bake_caelora_veyrward_march_caves.py [sallyports bastion_undercroft hollow_nest] [--preview DIR]

  THE SALLYPORTS         the garrison's paving and cobbles down the gallery and the sallies, storm-rock walls; the
                         Gnawers' burrows in chewed mud with raw wet rock round them
  THE BASTION UNDERCROFT the bastion's grand paving round the north cloister; the south cloister broken cobble under
                         the Veyr's nesting, and the break-in itself thick with nest and down where the sky comes in
  THE HOLLOW NEST        nest floor in every cell, down feathers in the matriarch's cell, the spire's own rock for walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_caelora_veyrward_march_caves as CC

SK = "sky/ground/"
UD = "underdark/materials/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_sally():
    CC.build_sally_full()
    return dict(
        build="build_sally_full", seed=961, slug="sallyports",
        materials={"floor": M(dim(SK + "ae_grand_paving", 0.62), dim("plaguelands/ground/pl_cobble_road", 0.66)),
                   "burrow": M(dim("gallery_zero/ground/gz_dig_mud", 0.8)),
                   "wall": M(dim(SK + "sk_storm_rock", 0.45)),
                   "raw_w": M(dim(UD + "ud_wet_rock", 0.5))},
        floor_keys=["floor", "burrow"],
        wall_keys=["wall", "raw_w"],
        floors={"burrow": [(x, y, r + 1, r + 1) for (x, y, r) in CC.BURROWS]},
        walls={"raw_w": [(x, y, r + 4, r + 4) for (x, y, r) in CC.BURROWS]},
        pools=[],
        cfg=dict(ao=0.48, depth=0.74, lip=12, lip_col=(1.0, 0.92, 0.80), deep_dark=0.40,
                 foam_col=(220, 210, 196), glows=[]),
    )


def spec_croft():
    CC.build_croft_full()
    R = CC.CROFT_ROOMS
    return dict(
        build="build_croft_full", seed=963, slug="bastion_undercroft",
        materials={"floor": M(dim(SK + "ae_grand_paving", 0.66)),
                   "broken": M(dim("deadwind/ground/dw_broken_cobble", 0.72), dim(SK + "vy_nest_floor", 0.7)),
                   "nest": M(dim(SK + "vy_nest_floor", 0.86)),
                   "wall": M(dim(SK + "sk_storm_rock", 0.46)),
                   "veyr_w": M(dim(SK + "vy_carved_wall", 0.5))},
        floor_keys=["floor", "broken", "nest"],
        wall_keys=["wall", "veyr_w"],
        floors={"broken": [_room(R, "The South Cloister", 1)], "nest": [_room(R, "The Break-In", -1)]},
        walls={"veyr_w": [_room(R, "The South Cloister", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.94, 0.84), deep_dark=0.38,
                 foam_col=(226, 216, 200), glows=[]),
    )


def spec_nest():
    CC.build_nest_full()
    R = CC.NEST_ROOMS
    return dict(
        build="build_nest_full", seed=965, slug="hollow_nest",
        materials={"floor": M(dim(SK + "vy_nest_floor", 0.76)),
                   "down": M(dim(SK + "vy_down_floor", 0.7)),
                   "wall": M(dim(SK + "vy_spire_wall", 0.46))},
        floor_keys=["floor", "down"],
        wall_keys=["wall"],
        floors={"down": [_room(R, "The Matriarch's Cell", -1)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.94, 0.84), deep_dark=0.38,
                 foam_col=(226, 216, 200), glows=[]),
    )


SPECS = {"sallyports": (spec_sally, CC.SALLY_BAKED),
         "bastion_undercroft": (spec_croft, CC.CROFT_BAKED),
         "hollow_nest": (spec_nest, CC.NEST_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
