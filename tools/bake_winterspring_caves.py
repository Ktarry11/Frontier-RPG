"""
Bake Winterspring's three caves (tools/handbuilt_winterspring_caves.py).

    PYTHONPATH=. python3 tools/bake_winterspring_caves.py [frostfire_grotto ice_thistle_caves winterfall_deeps]
                                                          [--preview DIR]

Painted from what the game already has (Kyle: "Use what we have before adding more art"):

  THE FROSTFIRE GROTTO    Stonetalon's creek gravel and steaming ground, sulphur crust round the vent, basalt walls;
                          the basins' water is the underdark's pools
  THE ICE THISTLE CAVES   the Frostward Descent's packed snow and frost rock, ice floors in the toes and claws, ice and
                          frost walls; the pad's melt pool frozen over
  THE WINTERFALL DEEPS    packed earth up both den tunnels, the Azshara fel-rot soil in the Rot Hollow, ice from the
                          Throat on into the Ice Cavern; earth walls below, ice walls above
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_winterspring_caves as WC
from tools.bake_durotar_caves import M, dim

STM = "stonetalon/materials/st_"
UD = "underdark/materials/ud_"
AZ = "azshara/ground/az_"
CS = "caves/seamless/"


def _room(cave, rname, pad=0):
    x, y, w, h = WC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_grotto():
    c = WC.GROTTO
    WC.build(c)
    return dict(
        build="build_grotto_baked", seed=621, slug="frostfire_grotto",
        materials={"floor": M(STM + "creek_gravel"), "steam_f": M(STM + "steaming_ground"),
                   "sulphur_f": M(STM + "sulphur"),
                   "water_s": M(UD + "pool_shallow"), "water_d": M(UD + "pool_deep"),
                   "wall": M(dim(STM + "basalt_cliff", 0.8)), "crust_w": M(dim(STM + "sandstone_cliff", 0.7))},
        floor_keys=["floor", "steam_f", "sulphur_f"],
        wall_keys=["wall", "crust_w"],
        floors={"sulphur_f": [_room(c, "The Vent", -2)],
                "steam_f": [(bx, by, 9, 6) for (bx, by) in WC.BASINS] + [_room(c, "The Spokes", -4)]},
        walls={"crust_w": [_room(c, "The Vent", 4)] + [(bx, by, 12, 9) for (bx, by) in WC.BASINS]},
        pools=[WC.POOLS[c]],
        cfg=dict(ao=0.44, depth=0.86, lip=20, lip_col=(0.95, 0.80, 0.55), deep_dark=0.4,
                 foam_col=(235, 240, 235), glows=[]),
    )


def spec_thistle():
    c = WC.THISTLE
    WC.build(c)
    return dict(
        build="build_thistle_baked", seed=627, slug="ice_thistle_caves",
        materials={"floor": M(UD + "snow_pack", UD + "frost_rock"), "ice_f": M(UD + "ice_floor", UD + "ice_cracked"),
                   "water_s": M(UD + "frozen_water"), "water_d": M(UD + "frozen_water"),
                   "wall": M(UD + "frost_wall"), "ice_w": M(UD + "ice_wall")},
        floor_keys=["floor", "ice_f"],
        wall_keys=["wall", "ice_w"],
        floors={"ice_f": [(x, y, 7, 6) for (x, y) in WC.TOES] + [(x, y, 4, 4) for (x, y) in WC.CLAWS]},
        walls={"ice_w": [(x, y, 10, 9) for (x, y) in WC.TOES] + [(x, y, 6, 6) for (x, y) in WC.CLAWS]},
        pools=[WC.POOLS[c]],
        cfg=dict(ao=0.40, depth=0.84, lip=20, lip_col=(0.80, 0.92, 1.0), deep_dark=0.35,
                 foam_col=(230, 245, 255), glows=[]),
    )


def spec_deeps():
    c = WC.DEEPS
    WC.build(c)
    return dict(
        build="build_deeps_baked", seed=631, slug="winterfall_deeps",
        materials={"floor": M(CS + "dg_dirt_a"), "rot_f": M(AZ + "felrot_soil"),
                   "ice_f": M(UD + "ice_floor", UD + "ice_cracked"), "frost_f": M(UD + "frost_rock", UD + "snow_pack"),
                   "water_s": M(UD + "frozen_water"), "water_d": M(UD + "frozen_water"),
                   "wall": M(dim(UD + "rock_wall", 0.75)), "ice_w": M(UD + "ice_wall", UD + "frost_wall")},
        floor_keys=["floor", "rot_f", "ice_f", "frost_f"],
        wall_keys=["wall", "ice_w"],
        floors={"rot_f": [_room(c, "The Rot Hollow", -2)], "frost_f": [_room(c, "The Throat", 0)],
                "ice_f": [_room(c, "The Ice Cavern", 0)]},
        walls={"ice_w": [_room(c, "The Throat", 6), _room(c, "The Ice Cavern", 6)]},
        pools=[WC.POOLS[c]],
        cfg=dict(ao=0.50, depth=0.90, lip=20, lip_col=(0.75, 0.85, 0.70), deep_dark=0.45,
                 foam_col=(220, 235, 220), glows=[]),
    )


SPECS = {"frostfire_grotto": (WC.GROTTO, spec_grotto), "ice_thistle_caves": (WC.THISTLE, spec_thistle),
         "winterfall_deeps": (WC.DEEPS, spec_deeps)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=WC.BAKED[cave], **{spec["build"]: getattr(WC, spec["build"])})
        BD.bake_spec(k, pv)
