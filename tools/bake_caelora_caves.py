"""
Bake the White Expanse's two caves (tools/handbuilt_caelora_caves.py).

    PYTHONPATH=. python3 tools/bake_caelora_caves.py [wellstone_cistern shardlight_grotto] [--preview DIR]

Kyle, 28 Nov 2026: "a cave is a cave", so the ground is what the game already has:

  THE WELLSTONE CISTERN   the Aetherians' own stone: marble cobbles down the channel walks, engraved stone in the
                          sluice hall, a rune floor in the heart and old slabs in the gauge room; the channels' low
                          water over the river shallows and the heart's deep pool; pipe walls through the works and
                          lit walls round the heart (sheets SK and AE, and Kyle's CS2 vault wall)
  THE SHARDLIGHT GROTTO   the Underdark's crystal: geode floor and rubble, crystal floor in the bubbles, a lattice in
                          the Queen's geode, glowing lumen water in the low pools; geode and crystal walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_caves as CC
from tools.bake_durotar_caves import M, dim

SK = "sky/ground/"
CS = "caelora/ground/"
UD = "underdark/materials/"


def _room(cave, rname, pad=0):
    x, y, w, h = CC.ROOM_NAMES[cave][rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_cistern():
    c = CC.CISTERN
    CC.build(c)
    return dict(
        build="build_cistern_baked", seed=711, slug="wellstone_cistern",
        materials={"floor": M(SK + "ae_marble_cobbles"), "sluice_f": M(SK + "ae_engraved_stone"),
                   "heart_f": M(SK + "ae_rune_floor"), "gauge_f": M(SK + "sk_ancient_slabs"),
                   "water_s": M(CS + "cs_wellstone_dim"), "water_d": M(dim(CS + "cs_wellstone_water", 0.7)),
                   "wall": M(dim(SK + "ae_pipe_wall", 0.8)), "heart_w": M(CS + "cs_wall_vault")},
        floor_keys=["floor", "sluice_f", "heart_f", "gauge_f"],
        wall_keys=["wall", "heart_w"],
        floors={"sluice_f": [_room(c, "The Sluice Hall")], "heart_f": [_room(c, "The Heart", -2)],
                "gauge_f": [_room(c, "The Gauge Room")]},
        walls={"heart_w": [_room(c, "The Heart", 6)]},
        pools=[], tile_water=True,            # the channels are built, square water: read from the tiles
        cfg=dict(ao=0.40, depth=0.80, lip=18, lip_col=(0.75, 0.88, 1.0), deep_dark=0.45,
                 foam_col=(215, 235, 245), glows=[]),
    )


def spec_grotto():
    c = CC.GROTTO
    CC.build(c)
    return dict(
        build="build_grotto_baked", seed=713, slug="shardlight_grotto",
        materials={"floor": M(UD + "ud_geode_floor", UD + "ud_geode_rubble"),
                   "crystal": M(UD + "ud_crystal_floor_v", UD + "ud_crystal_floor_c"),
                   "lattice": M(UD + "ud_lattice_floor"),
                   "water_s": M(UD + "ud_lumen_shallow"), "water_d": M(UD + "ud_lumen_deep"),
                   "wall": M(UD + "ud_geode_wall"), "crys_w": M(UD + "ud_crystal_wall_v", UD + "ud_crystal_wall_c")},
        floor_keys=["floor", "crystal", "lattice"],
        wall_keys=["wall", "crys_w"],
        floors={"crystal": [_room(c, "The Middle Geode"), _room(c, "The High Bubbles"), _room(c, "The West Bubble"),
                            _room(c, "The East Bubble")],
                "lattice": [_room(c, "The Queen's Geode", -3)]},
        walls={"crys_w": [_room(c, "The Queen's Geode", 6), _room(c, "The Middle Geode", 6)]},
        pools=[CC.POOLS[c]],
        cfg=dict(ao=0.30, depth=0.62, lip=14, lip_col=(0.80, 0.85, 1.0), deep_dark=0.35,
                 foam_col=(200, 225, 245), glows=[]),
    )


SPECS = {"wellstone_cistern": (CC.CISTERN, spec_cistern), "shardlight_grotto": (CC.GROTTO, spec_grotto)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        cave, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=CC.BAKED[cave], **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
