"""
Bake Winterspring's two dungeons, four floors (tools/handbuilt_winterspring_dungeons.py).

    PYTHONPATH=. python3 tools/bake_winterspring_dungeons.py [maz lair dwg rift] [--preview DIR]

Painted from what the game already has (Kyle: "Use what we have before adding more art"):
  MAZTHORIL, THE ICE HALLS  the Frostward Descent's ice floors, packed snow at the Frozen Gate, rune floor in the
                            Warden's Hall, blue crystal down the Gallery and in the Nursery; ice and crystal walls; the
                            rune-pool frozen deep
  THE DEEP LAIR             frost rock and cracked ice, the hoard's ground glittering crystal; the melt is deep water
  DARKWHISPER GORGE         black basalt and ash, the Seal's old paving at the door, fel earth round the Whisperer and
                            the Pit; basalt and obsidian walls; the pit is fel water with a green light off it
  THE RIFT                  rift ground and fel earth, the corrupted ground at the Breach; the rift itself fel water
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_winterspring_dungeons as WD

UD = "underdark/materials/ud_"
CS = "caves/seamless/"
AV = "ashenvale/materials/av_"
STM = "stonetalon/materials/st_"


def _room(floor, name, pad=2):
    spec = WD.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_maz():
    F = WD.MAZ
    return dict(
        build="build_maz_baked", seed=651, slug="mazthoril_halls", lava=True,
        materials={"floor": M(UD + "ice_floor", UD + "ice_cracked"), "snow_f": M(UD + "snow_pack", UD + "frost_rock"),
                   "rune_f": M(UD + "rune_floor"), "crys_f": M(UD + "crystal_floor_v", UD + "crystal_floor_c"),
                   "wall": M(UD + "ice_wall", UD + "frost_wall"), "crys_w": M(UD + "crystal_wall_v", UD + "crystal_wall_c"),
                   "lava": M(UD + "frozen_water")},
        floor_keys=["floor", "snow_f", "rune_f", "crys_f"],
        wall_keys=["wall", "crys_w"],
        floors={"snow_f": _room(F, "The Frozen Gate"), "rune_f": _room(F, "The Warden's Hall", 0),
                "crys_f": _room(F, "The Crystal Gallery", 0) + _room(F, "The Shard Nursery", 0)},
        walls={"crys_w": _room(F, "The Crystal Gallery", 6) + _room(F, "The Shard Nursery", 5)},
        pools=[],
        cfg=dict(ao=0.42, depth=0.84, lip=18, lip_col=(0.75, 0.90, 1.0), deep_dark=0.38,
                 foam_col=(225, 240, 255), glows=[("d_lava", (90, 160, 230), 2.2, 0.5)]),
    )


def spec_lair():
    F = WD.LAIR
    return dict(
        build="build_lair_baked", seed=652, slug="mazthoril_lair", lava=True,
        materials={"floor": M(UD + "frost_rock", UD + "ice_cracked"), "ice_f": M(UD + "ice_floor", UD + "ice_cracked"),
                   "crys_f": M(UD + "crystal_floor_c", UD + "geode_core"),
                   "wall": M(UD + "frost_wall", UD + "ice_wall"), "crys_w": M(UD + "crystal_wall_c"),
                   "lava": M(UD + "pool_deep")},
        floor_keys=["floor", "ice_f", "crys_f"],
        wall_keys=["wall", "crys_w"],
        floors={"crys_f": _room(F, "The Hoard", 0), "ice_f": _room(F, "The Clutch Cavern", 0)},
        walls={"crys_w": _room(F, "The Clutch Cavern", 6)},
        pools=[],
        cfg=dict(ao=0.45, depth=0.86, lip=18, lip_col=(0.75, 0.90, 1.0), deep_dark=0.45,
                 foam_col=(225, 240, 255), glows=[("d_lava", (70, 130, 200), 2.0, 0.45)]),
    )


def spec_dwg():
    F = WD.DWG
    return dict(
        build="build_dwg_baked", seed=653, slug="darkwhisper_gorge", lava=True,
        materials={"floor": M(STM + "basalt", STM + "scoria"), "ash_f": M(CS + "rf_ash_floor_a"),
                   "seal_f": M(UD + "rune_floor"), "fel_f": M(AV + "fel_earth", AV + "corrupt_ground"),
                   "wall": M(dim(STM + "basalt_cliff", 0.8)), "obs_w": M(CS + "rf_obsidian_wall_a"),
                   "lava": M(AV + "fel_pool_water")},
        floor_keys=["floor", "ash_f", "seal_f", "fel_f"],
        wall_keys=["wall", "obs_w"],
        floors={"seal_f": _room(F, "The Broken Seal", -2), "ash_f": _room(F, "The Whispering Narrows", 0),
                "fel_f": _room(F, "The Whisperer's Hollow", 0) + _room(F, "The Pit", 0)},
        walls={"obs_w": _room(F, "The Pit", 6) + _room(F, "The Whisperer's Hollow", 5)},
        pools=[],
        cfg=dict(ao=0.52, depth=0.90, lip=16, lip_col=(0.60, 0.85, 0.45), deep_dark=0.40,
                 foam_col=(200, 230, 150), glows=[("d_lava", (90, 200, 40), 2.6, 0.75)]),
    )


def spec_rift():
    F = WD.RIFT
    return dict(
        build="build_rift_baked", seed=654, slug="darkwhisper_rift", lava=True,
        materials={"floor": M(STM + "basalt", STM + "scoria"), "fel_f": M(AV + "fel_earth"),
                   "corrupt_f": M(AV + "corrupt_ground", UD + "rift_ground"),
                   "wall": M(CS + "rf_obsidian_wall_a"), "fel_w": M(dim(STM + "basalt_cliff", 0.7)),
                   "lava": M(AV + "fel_pool_water")},
        floor_keys=["floor", "fel_f", "corrupt_f"],
        wall_keys=["wall", "fel_w"],
        floors={"fel_f": _room(F, "The Watcher's Chains", 0), "corrupt_f": _room(F, "The Breach", 0)},
        walls={"fel_w": _room(F, "The Breach", 6)},
        pools=[],
        cfg=dict(ao=0.52, depth=0.90, lip=16, lip_col=(0.60, 0.85, 0.45), deep_dark=0.42,
                 foam_col=(200, 230, 150), glows=[("d_lava", (100, 210, 40), 2.8, 0.8)]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(WD, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("maz", "lair", "dwg", "rift")]
    for key, fn, floor in (("maz", spec_maz, WD.MAZ), ("lair", spec_lair, WD.LAIR), ("dwg", spec_dwg, WD.DWG),
                           ("rift", spec_rift, WD.RIFT)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], WD.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
