"""
Bake the Burning Steppes' three caves (tools/handbuilt_burning_steppes_caves.py).

    PYTHONPATH=. python3 tools/bake_burning_steppes_caves.py [dreadmaul_den kurgan ember_clutch] [--preview DIR]

Painted from what the game already has (Kyle, 8 Dec 2026: "use old tiles / props"):

  THE DREADMAUL DEN  the ogres' dug earth (the trogg floor) and rough cave rock, the warlord's hall in ash
  THE KURGAN         grey rock and rubble for the passage and graves, old flagstones in the central tomb, dark
                     dressed stone round it
  THE EMBER CLUTCH   Ragefire's ash and basalt floors, its molten floor for the hot pools, obsidian walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_burning_steppes_caves as SC
from tools.bake_durotar_caves import M, dim

CS = "caves/seamless/"
ST = "stonetalon/materials/st_"


def _room(cave, rname, pad=0):
    x, y, w, h = SC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_den():
    c = SC.DEN
    SC.build(c)
    return dict(
        build="build_den_baked", seed=781, slug="dreadmaul_den",
        materials={"floor": M(CS + "rf_trogg_floor_a", CS + "dg_dirt_a"), "hall_f": M(CS + "rf_ash_floor_a"),
                   "water_s": M(CS + "dg_dirt_a"), "water_d": M(CS + "dg_dirt_a"),
                   "wall": M(dim(CS + "cave_wall_2_a", 0.8)), "hall_w": M(CS + "dg_wall_a")},
        floor_keys=["floor", "hall_f"],
        wall_keys=["wall", "hall_w"],
        floors={"hall_f": [_room(c, "The Warlord's Hall", -3)]},
        walls={"hall_w": [_room(c, "The Warlord's Hall", 4)]},
        pools=[SC.POOLS[c]],
        cfg=dict(ao=0.48, depth=0.86, lip=16, lip_col=(0.7, 0.55, 0.4), deep_dark=0.3,
                 foam_col=(200, 180, 150), glows=[]),
    )


def spec_kurgan():
    c = SC.KURGAN
    SC.build(c)
    return dict(
        build="build_kurgan_baked", seed=787, slug="kurgan",
        materials={"floor": M(CS + "cave_floor_rock_2_a", CS + "rubble_strewn_floor_a"), "tomb_f": M(CS + "castle_floor_a"),
                   "water_s": M(CS + "cave_floor_rock_2_a"), "water_d": M(CS + "cave_floor_rock_2_a"),
                   "wall": M(dim(CS + "cave_wall_1_b", 0.8)), "tomb_w": M(dim(CS + "castle_wall_dark_a", 0.85))},
        floor_keys=["floor", "tomb_f"],
        wall_keys=["wall", "tomb_w"],
        floors={"tomb_f": [_room(c, "The Central Tomb", -3)]},
        walls={"tomb_w": [_room(c, "The Central Tomb", 4)]},
        pools=[SC.POOLS[c]],
        cfg=dict(ao=0.5, depth=0.9, lip=14, lip_col=(0.6, 0.6, 0.55), deep_dark=0.3,
                 foam_col=(200, 200, 190), glows=[]),
    )


def spec_clutch():
    c = SC.CLUTCH
    SC.build(c)
    return dict(
        build="build_clutch_baked", seed=793, slug="ember_clutch", lava=True,
        materials={"floor": M(CS + "rf_ash_floor_a", CS + "rf_basalt_floor_a"), "brood_f": M(ST + "obsidian"),
                   "water_s": M(ST + "obsidian"), "water_d": M(CS + "rf_molten_floor_a"),
                   "lava": M(CS + "rf_lava_floor_a"),
                   "wall": M(CS + "rf_obsidian_wall_a"), "lava_w": M(CS + "rf_lava_wall_a")},
        floor_keys=["floor", "brood_f"],
        wall_keys=["wall", "lava_w"],
        floors={"brood_f": [_room(c, "The Brood Chamber", -2)]},
        walls={"lava_w": [_room(c, "The Brood Chamber", 5)]},
        pools=[SC.POOLS[c]],
        cfg=dict(ao=0.5, depth=0.9, lip=16, lip_col=(0.95, 0.5, 0.2), deep_dark=0.2,
                 foam_col=(255, 170, 80), glows=[("pool_d", (255, 120, 30), 2.4, 0.7)]),
    )


SPECS = {"dreadmaul_den": (SC.DEN, spec_den), "kurgan": (SC.KURGAN, spec_kurgan),
         "ember_clutch": (SC.CLUTCH, spec_clutch)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=SC.BAKED[cave], **{spec["build"]: getattr(SC, spec["build"])})
        BD.bake_spec(k, pv)
