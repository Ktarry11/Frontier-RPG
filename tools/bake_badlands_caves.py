"""
Bake the Badlands' two caves (tools/handbuilt_badlands_caves.py).

    PYTHONPATH=. python3 tools/bake_badlands_caves.py [dustbelch_grotto bone_hollow] [--preview DIR]

Painted from what the game already has (Kyle, 8 Dec 2026: "use old tiles / props"):

  DUSTBELCH GROTTO  the Needles' red ground for a dug warren: churned dirt in the tunnels and the pit, trodden camp dirt in the
                    feasting hall, the undercut red rock for the walls; the pit's muck is the Needles' wet sand
  THE BONE HOLLOW   Stonetalon's blast-zone ash and obsidian for the cult's fire, the Needles' scree down the spine,
                    basalt walls going black towards the skull
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_badlands_caves as BC
from tools.bake_durotar_caves import M, dim

SN = "southern_needles/materials/sn_"
ST = "stonetalon/materials/st_"


def _room(cave, rname, pad=0):
    x, y, w, h = BC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_grotto():
    c = BC.GROTTO
    BC.build(c)
    return dict(
        build="build_grotto_baked", seed=741, slug="dustbelch_grotto",
        materials={"floor": M(SN + "hoof_churned"), "hall_f": M(SN + "camp_dirt"), "den_f": M(SN + "shaded_red"),
                   "water_s": M(SN + "wet_sand"), "water_d": M(SN + "wet_sand"),
                   "wall": M(dim(SN + "undercut", 0.8)), "den_w": M(dim(SN + "layered_stone", 0.7))},
        floor_keys=["floor", "hall_f", "den_f"],
        wall_keys=["wall", "den_w"],
        floors={"hall_f": [_room(c, "The Feasting Hall", -3)], "den_f": [_room(c, "The Chieftains' Den", -2)]},
        walls={"den_w": [_room(c, "The Chieftains' Den", 4)]},
        pools=[BC.POOLS[c]],
        cfg=dict(ao=0.46, depth=0.86, lip=20, lip_col=(0.80, 0.62, 0.45), deep_dark=0.35,
                 foam_col=(220, 190, 150), glows=[]),
    )


def spec_hollow():
    c = BC.HOLLOW
    BC.build(c)
    return dict(
        build="build_hollow_baked", seed=747, slug="bone_hollow",
        materials={"floor": M(SN + "scree"), "ash_f": M(ST + "ash_plain"), "obs_f": M(ST + "obsidian"),
                   "water_s": M(SN + "wet_sand"), "water_d": M(SN + "wet_sand"),
                   "wall": M(dim(SN + "undercut", 0.7)), "basalt_w": M(dim(ST + "basalt_cliff", 0.75))},
        floor_keys=["floor", "ash_f", "obs_f"],
        wall_keys=["wall", "basalt_w"],
        floors={"ash_f": [_room(c, "The Heart Cavity", -2)], "obs_f": [_room(c, "The Skull", -3)]},
        walls={"basalt_w": [_room(c, "The Skull", 6), _room(c, "The Heart Cavity", 4)]},
        pools=[BC.POOLS[c]],
        cfg=dict(ao=0.5, depth=0.88, lip=20, lip_col=(0.85, 0.5, 0.3), deep_dark=0.4,
                 foam_col=(230, 170, 120), glows=[]),
    )


SPECS = {"dustbelch_grotto": (BC.GROTTO, spec_grotto), "bone_hollow": (BC.HOLLOW, spec_hollow)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=BC.BAKED[cave], **{spec["build"]: getattr(BC, spec["build"])})
        BD.bake_spec(k, pv)
