"""
Bake the Shattered Reaches' underground (tools/handbuilt_caelora_reaches_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_reaches_caves.py [severed_vein hanging_deep] [--preview DIR]

Kyle, 28 Nov 2026: "a cave is a cave", so the ground is what the game already has:

  THE SEVERED VEIN   the crack in grey fissured rock and the Underdark's geode rubble, crystal floor where the Gnawers'
                     bores cut through the vein, the root chamber in crystal lattice; geode walls, crystal walls round
                     the root
  THE HANGING DEEP   Veyl's own ground going down: its square's cracked ivory paving and storm grass at the top, the
                     rookery's scorched stone, the root halls' knots in tangled root, the vein's crystal, the heart's
                     abandoned marble; the open sky under Veyl painted as low cloud far below (lava tiles under the hood)
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_reaches_caves as RC
from tools.bake_durotar_caves import M, dim

SK = "sky/ground/"
CS = "caelora/ground/"
UD = "underdark/materials/"


def _vein_room(rname, pad=0):
    x, y, w, h = RC.VEIN_ROOMS[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_vein():
    RC.build_vein_full()
    return dict(
        build="build_vein_baked", seed=741, slug="severed_vein",
        materials={"floor": M(dim(CS + "cs_fissured_rock", 0.75), UD + "ud_geode_rubble"),
                   "crystal": M(UD + "ud_crystal_floor_v", UD + "ud_crystal_floor_c"),
                   "lattice": M(UD + "ud_lattice_floor"),
                   "water_s": M(UD + "ud_lumen_shallow"), "water_d": M(UD + "ud_lumen_deep"),
                   "wall": M(UD + "ud_geode_wall"), "crys_w": M(UD + "ud_crystal_wall_v", UD + "ud_crystal_wall_c")},
        floor_keys=["floor", "crystal", "lattice"],
        wall_keys=["wall", "crys_w"],
        floors={"crystal": [_vein_room("The Low Bore"), _vein_room("The High Bore")],
                "lattice": [_vein_room("The Gnawed Root", -3)]},
        walls={"crys_w": [_vein_room("The Gnawed Root", 6)]},
        pools=[],
        cfg=dict(ao=0.42, depth=0.70, lip=14, lip_col=(0.80, 0.85, 1.0), deep_dark=0.40,
                 foam_col=(200, 225, 245), glows=[]),
    )


def _deep_room(name, pad=2):
    spec = RC.ROOMS[name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1, _c = spec
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_deep():
    return dict(
        build="build_deep_baked", seed=743, slug="hanging_deep",
        materials={"floor": M(dim(CS + "cs_fissured_rock", 0.8)), "square_f": M(CS + "cs_paving_cracked"),
                   "rook_f": M(CS + "cs_scorched_stone"), "root_f": M(CS + "cs_root_tangle"),
                   "vein_f": M(UD + "ud_crystal_floor_v", UD + "ud_crystal_floor_c"),
                   "heart_f": M(CS + "cs_abandoned_marble"),
                   "wall": M(dim(CS + "cs_lichen_stone", 0.6)), "vein_w": M(UD + "ud_geode_wall"),
                   "lava": M(CS + "cs_low_cloud")},
        floor_keys=["floor", "square_f", "rook_f", "root_f", "vein_f", "heart_f"],
        wall_keys=["wall", "vein_w"],
        floors={"square_f": _deep_room("Veyl's Tilted Square", 4),
                "rook_f": _deep_room("The Bell Rookery"),
                "root_f": _deep_room("The Root Halls"),
                "vein_f": _deep_room("The Gnawed Vein"),
                "heart_f": _deep_room("The Anchor Heart")},
        walls={"vein_w": _deep_room("The Gnawed Vein", 8)},
        pools=[], lava=True,
        cfg=dict(ao=0.40, depth=0.85, lip=16, lip_col=(0.85, 0.90, 1.0), deep_dark=0.30,
                 foam_col=(230, 238, 248), glows=[]),
    )


SPECS = {"severed_vein": (RC.VEIN, spec_vein, RC.VEIN_BAKED), "hanging_deep": (RC.DEEP, spec_deep, RC.DEEP_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(RC, spec["build"])})
        BD.bake_spec(k, pv)
