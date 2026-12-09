"""
Bake the Wetlands' two caves (tools/handbuilt_wetlands_caves.py).

    PYTHONPATH=. python3 tools/bake_wetlands_caves.py [thelgen_rock drowned_pens] [--preview DIR]

Painted from what the game already has (Kyle, 8 Dec 2026: "use old tiles / props"):

  THELGEN ROCK      Silverpine's cave floor and walls, Tirisfal's plague slime round the pits and the wellspring, the
                    dig floored in old flagstone where the dwarves cut it; the ooze is Tirisfal's sewer water
  THE DROWNED PENS  Tirisfal's crypt floor and stone walls for the built row and the barracks, Silverpine's bog mud on
                    the breeding floor; the flood is the bayou's own duckweed water
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_wetlands_caves as WC
from tools.bake_durotar_caves import M, dim

SP = "silverpine/materials/sp_"
TF = "tirisfal/materials/tf_"
SV = "stranglethorn/materials/stv_"


def _room(cave, rname, pad=0):
    x, y, w, h = WC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_thelgen():
    c = WC.THELGEN
    WC.build(c)
    return dict(
        build="build_thelgen_baked", seed=711, slug="thelgen_rock",
        materials={"floor": M(SP + "cave_floor"), "slime_f": M(TF + "plague_slime"),
                   "dig_f": M(SP + "flagstone"),
                   "water_s": M(TF + "sewer_water"), "water_d": M(TF + "sewer_water"),
                   "wall": M(dim(SP + "cave_wall", 0.8)), "dig_w": M(SP + "rock_wall")},
        floor_keys=["floor", "slime_f", "dig_f"],
        wall_keys=["wall", "dig_w"],
        floors={"slime_f": [_room(c, "The Slime Pits", -2), _room(c, "The Wellspring", -3)],
                "dig_f": [_room(c, "The Dwarven Dig", -2)]},
        walls={"dig_w": [_room(c, "The Dwarven Dig", 4)]},
        pools=[WC.POOLS[c]],
        cfg=dict(ao=0.48, depth=0.88, lip=20, lip_col=(0.70, 0.90, 0.55), deep_dark=0.4,
                 foam_col=(200, 235, 180), glows=[]),
    )


def spec_pens():
    c = WC.PENS
    WC.build(c)
    return dict(
        build="build_pens_baked", seed=717, slug="drowned_pens",
        materials={"floor": M(TF + "crypt_floor"), "mud_f": M(SP + "bog_mud"),
                   "water_s": M(SV + "swamp"), "water_d": M(TF + "pond_deep"),
                   "wall": M(dim(TF + "stone_wall", 0.75)), "rock_w": M(dim(SP + "cave_wall", 0.8))},
        floor_keys=["floor", "mud_f"],
        wall_keys=["wall", "rock_w"],
        floors={"mud_f": [_room(c, "The Breeding Floor", -2), _room(c, "The Last Cell", 0)]},
        walls={"rock_w": [_room(c, "The Last Cell", 4)]},
        pools=[WC.POOLS[c]],
        cfg=dict(ao=0.46, depth=0.86, lip=20, lip_col=(0.70, 0.80, 0.60), deep_dark=0.45,
                 foam_col=(210, 225, 200), glows=[]),
    )


SPECS = {"thelgen_rock": (WC.THELGEN, spec_thelgen), "drowned_pens": (WC.PENS, spec_pens)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=WC.BAKED[cave], **{spec["build"]: getattr(WC, spec["build"])})
        BD.bake_spec(k, pv)
