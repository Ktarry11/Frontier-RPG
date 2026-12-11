"""
Bake the sea's four caves (tools/handbuilt_sea_caves.py).

    PYTHONPATH=. python3 tools/bake_sea_caves.py [humming_hole bladder_grotto pale_meander whale_fall] [--preview DIR]

Painted from the sea's own ground sheets (assets/tiles/sea/ground, Kyle's ST1, KT1, CT1 and AT1):
  THE HUMMING HOLE     lagoon sand and coral rubble on the crack's floor, lit sand where it widens at the bottom; the
                       reef's own rock for the walls, the kelp's dark rock round the bottom
  THE BLADDER GROTTO   canopy fronds and bladder litter on the comb's floors, sunpools in the heart; the kelp wall
  THE PALE MEANDER     bleached coral rubble and reef sand down the folds, the glow meadow in the pockets; ledge rock,
                       with living coral round the Pallid Heart
  THE WHALE FALL       bone ooze and bacterial mat in the body, tube-worm beds round the ribs; trench rock
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_sea_caves as C

G = "sea/ground/"


def _box(cave, name, pad=0):
    x, y, w, h = _rooms(cave)[name]
    return [(x + w / 2, y + h / 2, w / 2 + pad, h / 2 + pad)]


_ROOMS = {}


def _rooms(cave):
    if cave not in _ROOMS:
        zone, _b = C.build(cave)
        _ROOMS[cave] = {s["name"]: (s["x"], s["y"], s["w"], s["h"]) for s in zone.subzones}
    return _ROOMS[cave]


def _cfg(lip_col, foam, ao=0.45, depth=0.86):
    return dict(ao=ao, depth=depth, lip=16, lip_col=lip_col, deep_dark=0.3, foam_col=foam, glows=[])


def spec_hole():
    c = C.HOLE
    return dict(
        build="build", seed=911, slug="humming_hole", lava=False,
        materials={"floor": M(G + "sea_lagoon_sand", G + "sea_coral_rubble"), "lit_f": M(G + "sea_lit_sand"),
                   "wall": M(G + "sea_reef_rock"), "dark_w": M(G + "kf_dark_rock"), "lava": M(G + "sea_lagoon_sand")},
        floor_keys=["floor", "lit_f"], wall_keys=["wall", "dark_w"],
        floors={"lit_f": _box(c, "The Bottom of the Hole", -2)},
        walls={"dark_w": _box(c, "The Bottom of the Hole", 6)},
        pools=[], cfg=_cfg((0.4, 0.55, 0.6), (170, 210, 220)),
    )


def spec_grotto():
    c = C.GROTTO
    return dict(
        build="build", seed=912, slug="bladder_grotto", lava=False,
        materials={"floor": M(G + "kf_canopy_fronds", G + "kf_canopy_bladders"), "sun_f": M(G + "kf_canopy_sunpool"),
                   "wall": M(G + "kf_kelp_wall"), "dark_w": M(G + "kf_dark_rock"), "lava": M(G + "kf_silt")},
        floor_keys=["floor", "sun_f"], wall_keys=["wall", "dark_w"],
        floors={"sun_f": _box(c, "The Stem's Heart", -2)},
        walls={"dark_w": _box(c, "The Stem's Heart", 6)},
        pools=[], cfg=_cfg((0.45, 0.55, 0.3), (180, 210, 150)),
    )


def spec_meander():
    c = C.MEANDER
    return dict(
        build="build", seed=913, slug="pale_meander", lava=False,
        materials={"floor": M(G + "dc_coral_rubble", G + "dc_reef_sand"), "glow_f": M(G + "dc_glow_meadow"),
                   "wall": M(G + "dc_ledge_rock"), "coral_w": M(G + "dc_living_coral"), "lava": M(G + "dc_reef_sand")},
        floor_keys=["floor", "glow_f"], wall_keys=["wall", "coral_w"],
        floors={"glow_f": _box(c, "The Counting Pocket", -1) + _box(c, "The Last Fold", -4)},
        walls={"coral_w": _box(c, "The Last Fold", 4)},
        pools=[], cfg=_cfg((0.6, 0.6, 0.55), (220, 220, 210)),
    )


def spec_fall():
    c = C.FALL
    return dict(
        build="build", seed=914, slug="whale_fall", lava=False,
        materials={"floor": M(G + "ab_bone_ooze", G + "ab_bacterial_mat"), "worm_f": M(G + "ab_tube_worm_bed"),
                   "wall": M(G + "ab_trench_rock"), "glow_w": M(G + "ab_glow_coral_rock"),
                   "lava": M(G + "ab_bone_ooze")},
        floor_keys=["floor", "worm_f"], wall_keys=["wall", "glow_w"],
        floors={"worm_f": _box(c, "The Whalers' Pocket", 0) + _box(c, "The Skull", -3)},
        walls={"glow_w": _box(c, "The Skull", 5)},
        pools=[], cfg=_cfg((0.4, 0.45, 0.55), (160, 180, 210), ao=0.5, depth=0.9),
    )


SPECS = {C.HOLE: spec_hole, C.GROTTO: spec_grotto, C.MEANDER: spec_meander, C.FALL: spec_fall}


class _Shim:
    def __init__(self, cave):
        self.BAKED = C.BAKED[cave]
        self.build = lambda: C.build_baked(cave)


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in C.SLUG.values()]
    for cave, fn in SPECS.items():
        if only and C.SLUG[cave] not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(cave)
        BD.bake_spec(spec["slug"], preview=(pv if pv else None))
