"""
Bake the Searing Gorge's two caves (tools/handbuilt_searing_gorge_caves.py).

    PYTHONPATH=. python3 tools/bake_searing_gorge_caves.py [slave_tunnels seam_below] [--preview DIR]

Painted from what the game already has (Kyle, 8 Dec 2026: "use old tiles / props"):

  THE SLAVE TUNNELS  Ragefire's ore floor and Stonetalon's basalt for the cut galleries, scaffold planks in the
                     overseer's office, basalt walls dimmed
  THE SEAM BELOW     Stonetalon's scoria and obsidian along the tube, Ragefire's molten floor for the lake and its
                     lava walls round Lathoric's altar
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_searing_gorge_caves as SC
from tools.bake_durotar_caves import M, dim

CS = "caves/seamless/"
ST = "stonetalon/materials/st_"


def _room(cave, rname, pad=0):
    x, y, w, h = SC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_tunnels():
    c = SC.TUNNELS
    SC.build(c)
    return dict(
        build="build_tunnels_baked", seed=771, slug="slave_tunnels",
        materials={"floor": M(CS + "rf_ore_floor_a", ST + "basalt"), "office_f": M(CS + "rf_scaffold_floor_a"),
                   "pen_f": M(CS + "rf_trogg_floor_a"),
                   "water_s": M(ST + "obsidian"), "water_d": M(CS + "rf_lava_floor_a"),
                   "wall": M(dim(ST + "basalt_cliff", 0.75)), "brick_w": M(CS + "rf_brick_wall_a")},
        floor_keys=["floor", "office_f", "pen_f"],
        wall_keys=["wall", "brick_w"],
        floors={"office_f": [_room(c, "The Overseer's Office", -3)], "pen_f": [_room(c, "The Slave Pen", -2)]},
        walls={"brick_w": [_room(c, "The Overseer's Office", 4)]},
        pools=[SC.POOLS[c]],
        cfg=dict(ao=0.48, depth=0.88, lip=18, lip_col=(0.85, 0.55, 0.35), deep_dark=0.3,
                 foam_col=(240, 160, 90), glows=[]),
    )


def spec_below():
    c = SC.BELOW
    SC.build(c)
    return dict(
        build="build_below_baked", seed=777, slug="seam_below", lava=True,
        materials={"floor": M(ST + "scoria", ST + "basalt"), "obs_f": M(ST + "obsidian"),
                   "water_s": M(ST + "obsidian"), "water_d": M(CS + "rf_lava_floor_a"),
                   "lava": M(CS + "rf_lava_floor_a"),
                   "wall": M(CS + "rf_basalt_wall_a"), "lava_w": M(CS + "rf_lava_wall_a")},
        floor_keys=["floor", "obs_f"],
        wall_keys=["wall", "lava_w"],
        floors={"obs_f": [_room(c, "The Lake of Fire", 0)]},
        walls={"lava_w": [_room(c, "Lathoric's Altar", 4)]},
        pools=[SC.POOLS[c]],
        cfg=dict(ao=0.5, depth=0.9, lip=16, lip_col=(0.95, 0.5, 0.2), deep_dark=0.2,
                 foam_col=(255, 170, 80), glows=[("pool_d", (255, 120, 30), 2.4, 0.7)]),
    )


SPECS = {"slave_tunnels": (SC.TUNNELS, spec_tunnels), "seam_below": (SC.BELOW, spec_below)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=SC.BAKED[cave], **{spec["build"]: getattr(SC, spec["build"])})
        BD.bake_spec(k, pv)
