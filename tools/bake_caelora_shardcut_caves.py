"""
Bake the Shardcut's underground (tools/handbuilt_caelora_shardcut_caves.py), in Kyle's CS23 tiles.

    PYTHONPATH=. python3 tools/bake_caelora_shardcut_caves.py [old_workings seam_heart] [--preview DIR]

  THE OLD WORKINGS   sawn crystal floor in the adit and drifts, quarry spoil in the stalls, wet blue rock in the flooded
                     level; cut-face walls (the north's sapphire half)
  THE SEAM HEART     sapphire veins high up, amethyst veins lower down where the seam turns, the mixed geode floor in the
                     geodes, Gnawer-eaten crystal in the Heart; sapphire and amethyst walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_shardcut_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
SK = "sky/ground/"
AB = "ascendancy/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_workings():
    CC.build_workings_full()
    R = CC.WORK_ROOMS
    return dict(
        build="build_workings_baked", seed=791, slug="old_workings",
        materials={"floor": M(dim(CS + "cs_sawn_crystal_floor", 0.7), dim(CS + "cs_sapphire_dust", 0.7)),
                   "spoil": M(dim(CS + "cs_quarry_spoil", 0.72)),
                   "wet": M(dim(CS + "cs_wet_blue_rock", 0.7)),
                   "water_s": M(CS + "cs_cyan_pool"), "water_d": M(dim(CS + "cs_cyan_pool", 0.7)),
                   "wall": M(dim(CS + "cs_wall_cut_face", 0.55))},
        floor_keys=["floor", "spoil", "wet"],
        wall_keys=["wall"],
        floors={"wet": [_room(R, "The Flooded Level", 0)],
                "spoil": [_room(R, "The Back Gallery", 0), _room(R, "The Low Gallery", 0)]},
        walls={},
        pools=[], tile_water=True,            # the flooded level's water is built: read from the tiles
        cfg=dict(ao=0.46, depth=0.72, lip=12, lip_col=(0.80, 0.88, 1.0), deep_dark=0.38,
                 foam_col=(200, 220, 240), glows=[]),
    )


def spec_heart():
    CC.build_heart_full()
    R = CC.HEART_ROOMS
    return dict(
        build="build_heart_baked", seed=793, slug="seam_heart",
        materials={"floor": M(dim(CS + "cs_sapphire_veins", 0.72), dim(CS + "cs_sapphire_gravel", 0.72)),
                   "low": M(dim(CS + "cs_amethyst_veins", 0.72), dim(CS + "cs_amethyst_gravel", 0.72)),
                   "geode": M(dim(CS + "cs_mixed_geode_floor", 0.75)),
                   "eaten": M(dim(CS + "cs_gnawed_crystal", 0.7)),
                   "wall": M(dim(CS + "cs_wall_sapphire", 0.55)),
                   "low_w": M(dim(CS + "cs_wall_amethyst", 0.55))},
        floor_keys=["floor", "low", "geode", "eaten"],
        wall_keys=["wall", "low_w"],
        floors={"low": [(40, 62, 30, 20)],
                "geode": [_room(R, "The Upper Geode", 1), _room(R, "The Twin Geodes", 1), _room(R, "The Rose Geode", 1),
                          _room(R, "The Hollow", 1)],
                "eaten": [_room(R, "The Heart", 1)]},
        walls={"low_w": [(40, 66, 40, 30)]},
        pools=[],
        cfg=dict(ao=0.44, depth=0.74, lip=12, lip_col=(0.85, 0.80, 1.0), deep_dark=0.36,
                 foam_col=(220, 200, 240), glows=[]),
    )


SPECS = {"old_workings": (CC.WORKINGS, spec_workings, CC.WORK_BAKED),
         "seam_heart": (CC.HEART, spec_heart, CC.HEART_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
