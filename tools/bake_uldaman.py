"""
Bake Uldaman's two floors (tools/handbuilt_uldaman.py).

    PYTHONPATH=. python3 tools/bake_uldaman.py [exc hall] [--preview DIR]

Painted from what the game already has (Kyle, 8 Dec 2026: "use old tiles / props"):
  THE EXCAVATION        the Needles' red scree for the dig, Ragefire's trogg floor in the warrens and its scaffold planks
                        at the dig face, the Needles' carved stone terraces in the Long Gallery and the Map Chamber; the
                        Needles' undercut red rock for the walls, dressed stone round the chamber
  THE HALL OF RECORDS   the Needles' carved stone terraces through the galleries, pale sandstone in the Reading Room, the Underdark's rune
                        floor in the Chamber of Khaz'mul; dressed stone and banded sandstone walls
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_uldaman as U

SN = "southern_needles/materials/sn_"
CS = "caves/seamless/"
KV = "tempest/materials/kv_"
UD = "underdark/materials/ud_"


def _room(floor, name, pad=2):
    spec = U.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_exc():
    F = U.EXC
    return dict(
        build="build_exc_baked", seed=761, slug="uldaman_excavation", lava=False,
        materials={"floor": M(SN + "scree", SN + "dust_pebbles"), "trogg_f": M(CS + "rf_trogg_floor_a"),
                   "plank_f": M(CS + "rf_scaffold_floor_a"), "flag_f": M(SN + "stone_terrace", SN + "stone_cracks"),
                   "wall": M(dim(SN + "undercut", 0.8)), "stone_w": M(KV + "wall"),
                   "lava": M(SN + "wet_sand")},
        floor_keys=["floor", "trogg_f", "plank_f", "flag_f"],
        wall_keys=["wall", "stone_w"],
        floors={"trogg_f": _room(F, "The Trogg Warrens", 0), "plank_f": _room(F, "The Dig Face", -3),
                "flag_f": _room(F, "The Long Gallery", 0) + _room(F, "The Map Chamber", 0)},
        walls={"stone_w": _room(F, "The Long Gallery", 5) + _room(F, "The Map Chamber", 6)},
        pools=[],
        cfg=dict(ao=0.46, depth=0.86, lip=18, lip_col=(0.85, 0.65, 0.45), deep_dark=0.38,
                 foam_col=(220, 190, 150), glows=[]),
    )


def spec_hall():
    F = U.HALL
    return dict(
        build="build_hall_baked", seed=762, slug="uldaman_records", lava=False,
        materials={"floor": M(SN + "stone_terrace", SN + "stone_cracks"), "pale_f": M(SN + "sandstone_pale"),
                   "rune_f": M(UD + "rune_floor"),
                   "wall": M(KV + "wall"), "band_w": M(dim(SN + "layered_stone", 0.75)),
                   "lava": M(SN + "wet_sand")},
        floor_keys=["floor", "pale_f", "rune_f"],
        wall_keys=["wall", "band_w"],
        floors={"pale_f": _room(F, "The Reading Room", 0) + _room(F, "The Stair of Ages", -2),
                "rune_f": _room(F, "The Chamber of Khaz'mul", -2)},
        walls={"band_w": _room(F, "The Reading Room", 5) + _room(F, "The Stair of Ages", 4)},
        pools=[],
        cfg=dict(ao=0.44, depth=0.86, lip=18, lip_col=(0.80, 0.80, 0.95), deep_dark=0.38,
                 foam_col=(220, 220, 240), glows=[]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(U, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("exc", "hall")]
    for key, fn, floor in (("exc", spec_exc, U.EXC), ("hall", spec_hall, U.HALL)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], U.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
