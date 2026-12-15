"""
Bake the Stonefallen's underground (tools/handbuilt_caelora_stonefallen_caves.py). Each cave has a part that doesn't look
like the rest (Kyle, 14 Dec 2026: "zones in zones").

    PYTHONPATH=. python3 tools/bake_caelora_stonefallen_caves.py [sleeping_tomb rime_cellars snapped_chain] [--preview DIR]

  THE SLEEPING TOMB  frosted stone down the landings, temple floor in the Sleeping Chamber, old dressed-stone walls;
                     the Ice Breach in cracked ice with ice walls, where the giants' work stops
  THE RIME CELLARS   frosted stone in the cellars and the cross halls, vault floor in the Granary Hall, cut stone
                     walls; the Bored Warren in clear ice and frozen water with frost-rock walls
  THE SNAPPED CHAIN  glacier ice down the channel, cracked ice and frost rock in the grottoes, ice walls throughout;
                     the Torn Anchor in the Kharad's gravity-cracked stone, with dressed stone round the socket
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_stonefallen_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
UD = "underdark/materials/"
SK = "sky/ground/"
CL = "cold_lands/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_tomb():
    CC.build_tomb_full()
    R = CC.TOMB_ROOMS
    return dict(
        build="build_tomb_full", seed=931, slug="sleeping_tomb",
        materials={"floor": M(dim(CL + "cl_stone_frost", 0.74)),
                   "chamber": M(dim(SK + "kh_temple_floor_clean", 0.7)),
                   "breach": M(dim(UD + "ud_ice_cracked", 0.72), dim(UD + "ud_ice_floor", 0.72)),
                   "wall": M(dim(SK + "sk_ancient_wall", 0.36)),
                   "ice_w": M(dim(UD + "ud_ice_wall", 0.55))},
        floor_keys=["floor", "chamber", "breach"],
        wall_keys=["wall", "ice_w"],
        floors={"chamber": [_room(R, "The Sleeping Chamber", 0)], "breach": [_room(R, "The Ice Breach", 1)]},
        walls={"ice_w": [_room(R, "The Ice Breach", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.85, 0.93, 1.0), deep_dark=0.38,
                 foam_col=(220, 232, 245), glows=[]),
    )


def spec_cellars():
    CC.build_cellars_full()
    R = CC.CELLARS_ROOMS
    return dict(
        build="build_cellars_full", seed=933, slug="rime_cellars",
        materials={"floor": M(dim(CL + "cl_stone_frost", 0.74)),
                   "granary": M(dim(CS + "cs_vault_floor", 0.68)),
                   "warren": M(dim(UD + "ud_ice_floor", 0.74), dim(UD + "ud_frozen_water", 0.72)),
                   "wall": M(dim(CS + "cs_wall_cut_face", 0.4)),
                   "frost_w": M(dim(UD + "ud_frost_wall", 0.55))},
        floor_keys=["floor", "granary", "warren"],
        wall_keys=["wall", "frost_w"],
        floors={"granary": [_room(R, "The Granary Hall", 0)], "warren": [_room(R, "The Bored Warren", 1)]},
        walls={"frost_w": [_room(R, "The Bored Warren", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.88, 0.93, 1.0), deep_dark=0.38,
                 foam_col=(225, 232, 240), glows=[]),
    )


def spec_chain():
    CC.build_chain_full()
    R = CC.CHAIN_ROOMS
    return dict(
        build="build_chain_full", seed=935, slug="snapped_chain",
        materials={"floor": M(dim(CL + "cl_glacier_ice", 0.74), dim(CL + "cl_river_ice", 0.72)),
                   "grotto": M(dim(UD + "ud_ice_cracked", 0.7), dim(UD + "ud_frost_rock", 0.66)),
                   "anchor": M(dim(SK + "kh_gravity_cracks", 0.68)),
                   "wall": M(dim(UD + "ud_ice_wall", 0.55)),
                   "stone_w": M(dim(SK + "sk_ancient_wall", 0.42))},
        floor_keys=["floor", "grotto", "anchor"],
        wall_keys=["wall", "stone_w"],
        floors={"grotto": [_room(R, n, 1) for n in CC.GROTTOES], "anchor": [_room(R, "The Torn Anchor", 0)]},
        walls={"stone_w": [_room(R, "The Torn Anchor", 5)]},
        pools=[],
        cfg=dict(ao=0.44, depth=0.72, lip=12, lip_col=(0.82, 0.94, 1.0), deep_dark=0.36,
                 foam_col=(220, 236, 248), glows=[]),
    )


SPECS = {"sleeping_tomb": (CC.TOMB, spec_tomb, CC.TOMB_BAKED),
         "rime_cellars": (CC.CELLARS, spec_cellars, CC.CELLARS_BAKED),
         "snapped_chain": (CC.CHAIN, spec_chain, CC.CHAIN_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
