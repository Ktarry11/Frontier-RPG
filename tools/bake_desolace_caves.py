"""
Bake Desolace's three caves (tools/handbuilt_desolace_caves.py).

    PYTHONPATH=. python3 tools/bake_desolace_caves.py [hoofrock_hollow salt_sink hollow_of_masks] [--preview DIR]

Painted from Kyle's DS1 ground (claude/desolace_art_prompts.md) and nothing new (Kyle, 20 Dec 2026: "use existing for
what we can before going for new art too"):

  HOOFROCK HOLLOW      the Kolkar's trampled hoof ground through the den, grey pebbles in the khan's hall, spring mud
                       round the windcaller's spring, grey cliff walls darkened for the dark
  THE SALT SINK        white borax crust on the flat, salt mud round the lake and in the west lobe, salt cliffs for the walls, the spring's
                       water for the brine
  THE HOLLOW OF MASKS  fel-scorched basin ground through the face, fel salt in the eyes and the mouth, grey cliff walls
                       darkened, ridge stone round the mouth
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_desolace_caves as DC
from tools.bake_durotar_caves import M, dim

DSG = "desolace/ground/ds_"


def _room(cave, rname, pad=0):
    x, y, w, h = DC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_hoof():
    c = DC.HOOF
    DC.build(c)
    return dict(
        build="build_hoof_baked", seed=851, slug="hoofrock_hollow",
        materials={"floor": M(DSG + "hoof_trampled"), "hall_f": M(DSG + "grey_pebbles"),
                   "spring_f": M(DSG + "spring_mud"),
                   "water_s": M(DSG + "spring_water"), "water_d": M(DSG + "spring_water"),
                   "wall": M(dim(DSG + "grey_cliff", 0.72)), "hall_w": M(dim(DSG + "ridge_stone", 0.66))},
        floor_keys=["floor", "hall_f", "spring_f"],
        wall_keys=["wall", "hall_w"],
        floors={"hall_f": [_room(c, "The Khan's Hall", -2)], "spring_f": [_room(c, "The Windcaller's Spring", -3)]},
        walls={"hall_w": [_room(c, "The Khan's Hall", 4)]},
        pools=[DC.POOLS[c]],
        cfg=dict(ao=0.48, depth=0.86, lip=20, lip_col=(0.70, 0.66, 0.60), deep_dark=0.35,
                 foam_col=(200, 200, 190), glows=[]),
    )


def spec_sink():
    c = DC.SINK
    DC.build(c)
    return dict(
        build="build_sink_baked", seed=857, slug="salt_sink",
        materials={"floor": M(DSG + "borax_crust"), "shore_f": M(DSG + "salt_mud"),
                   "water_s": M(DSG + "mirror_pools"), "water_d": M(DSG + "spring_water"),
                   "wall": M(dim(DSG + "salt_cliff", 0.8)), "deep_w": M(dim(DSG + "salt_cliff", 0.62))},
        floor_keys=["floor", "shore_f"],
        wall_keys=["wall", "deep_w"],
        floors={"shore_f": [_room(c, "The Brine Lake", -2), _room(c, "The West Lobe", -3)]},
        walls={"deep_w": [_room(c, "The Brine Lake", 4)]},
        pools=[DC.POOLS[c]],
        cfg=dict(ao=0.42, depth=0.84, lip=18, lip_col=(0.86, 0.84, 0.80), deep_dark=0.4,
                 foam_col=(235, 235, 230), glows=[]),
    )


def spec_masks():
    c = DC.MASKS
    DC.build(c)
    return dict(
        build="build_masks_baked", seed=863, slug="hollow_of_masks",
        materials={"floor": M(DSG + "fel_basin"), "felsalt_f": M(DSG + "fel_salt"),
                   "water_s": M(DSG + "fel_salt"), "water_d": M(DSG + "fel_basin"),
                   "wall": M(dim(DSG + "grey_cliff", 0.6)), "mouth_w": M(dim(DSG + "ridge_stone", 0.55))},
        floor_keys=["floor", "felsalt_f"],
        wall_keys=["wall", "mouth_w"],
        floors={"felsalt_f": [_room(c, "The Mouth", -2), _room(c, "The Left Eye", -3), _room(c, "The Right Eye", -3)]},
        walls={"mouth_w": [_room(c, "The Mouth", 4)]},
        pools=[DC.POOLS[c]],
        cfg=dict(ao=0.52, depth=0.88, lip=20, lip_col=(0.55, 0.85, 0.40), deep_dark=0.4,
                 foam_col=(170, 240, 120), glows=[]),
    )


SPECS = {"hoofrock_hollow": (DC.HOOF, spec_hoof), "salt_sink": (DC.SINK, spec_sink),
         "hollow_of_masks": (DC.MASKS, spec_masks)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=DC.BAKED[cave], **{spec["build"]: getattr(DC, spec["build"])})
        BD.bake_spec(k, pv)
