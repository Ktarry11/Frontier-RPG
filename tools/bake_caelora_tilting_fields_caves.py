"""
Bake the Tilting Fields' underground (tools/handbuilt_caelora_tilting_fields_caves.py). Kyle, 14 Dec 2026: "zones in
zones", so each cave has a part that doesn't look like the rest.

    PYTHONPATH=. python3 tools/bake_caelora_tilting_fields_caves.py [seedvault slip_hollow anchor_pit] [--preview DIR]

  THE SEEDVAULT   cellar flags in the aisles, worn vault floor in the Receiving Hall, cellar walls; the Cold Store in
                  powder snow with glacier ice on its walls; the Sprouting Room in rootlet loam with roots in its walls
  SLIP HOLLOW     fissured rock and split earth down the tear, orchard earth on the Fallen Acre, sapphire veins in the
                  Crystal Seam, sawn crystal on the Sapper's Post (cut, not broken) and cut-face walls round it
  THE ANCHOR PIT  hardpan and drifted sand on the ramp (the dust bowl blows down the shaft), gravity paving in the
                  Anchor Root, sawn crystal in the Saw Gallery; cut-face walls, gravity-cracked stone round the root
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_tilting_fields_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
SK = "sky/ground/"
CL = "cold_lands/ground/"
FT = "frontier_town/ground/"
TN = "shimmering_flats/materials/"
MU = "mulgore/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_seedvault():
    CC.build_seedvault_full()
    R = CC.SEED_ROOMS
    return dict(
        build="build_seedvault_full", seed=901, slug="seedvault",
        materials={"floor": M(dim(CS + "cs_cellar_flags", 0.72), dim(CS + "cs_vault_floor", 0.72)),
                   "hall": M(dim(CS + "cs_vault_floor", 0.72)),
                   "snow": M(dim(FT + "ft_snow_powder", 0.8)),
                   "loam": M(dim(CS + "cs_rootlet_loam", 0.7)),
                   "wall": M(dim(CS + "cs_wall_cellar", 0.36)),
                   "ice_w": M(dim(CL + "cl_glacier_wall", 0.6)),
                   "root_w": M(dim(CS + "cs_wall_deep_bark", 0.55))},
        floor_keys=["floor", "hall", "snow", "loam"],
        wall_keys=["wall", "ice_w", "root_w"],
        floors={"hall": [_room(R, "The Receiving Hall", 0)], "snow": [_room(R, "The Cold Store", 1)],
                "loam": [_room(R, "The Sprouting Room", 1), _room(R, "The Burrows", 0)]},
        walls={"ice_w": [_room(R, "The Cold Store", 4)], "root_w": [_room(R, "The Sprouting Room", 4)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.95, 0.92, 0.85), deep_dark=0.38,
                 foam_col=(220, 230, 235), glows=[]),
    )


def spec_slip():
    CC.build_slip_full()
    R = CC.SLIP_ROOMS
    return dict(
        build="build_slip_full", seed=903, slug="slip_hollow",
        materials={"floor": M(dim(CS + "cs_fissured_rock", 0.72), dim(CS + "cs_fissure_earth", 0.7)),
                   "acre": M(dim(MU + "na_orchard_earth", 0.75)),
                   "seam": M(dim(CS + "cs_sapphire_veins", 0.8)),
                   "cut": M(dim(CS + "cs_sawn_crystal_floor", 0.72)),
                   "wall": M(dim(SK + "sk_island_underside", 0.55)),
                   "cut_w": M(dim(CS + "cs_wall_cut_face", 0.55))},
        floor_keys=["floor", "acre", "seam", "cut"],
        wall_keys=["wall", "cut_w"],
        floors={"acre": [_room(R, "The Fallen Acre", 0)], "seam": [_room(R, "The Crystal Seam", 0)],
                "cut": [_room(R, "The Sapper's Post", 0)]},
        walls={"cut_w": [_room(R, "The Sapper's Post", 4)]},
        pools=[],
        cfg=dict(ao=0.44, depth=0.72, lip=12, lip_col=(0.85, 0.92, 1.0), deep_dark=0.36,
                 foam_col=(220, 230, 240), glows=[]),
    )


def spec_pit():
    CC.build_pit_full()
    R = CC.PIT_ROOMS
    return dict(
        build="build_pit_full", seed=905, slug="anchor_pit",
        materials={"floor": M(dim(TN + "tan_hardpan_orange", 0.72), dim(TN + "tan_scrub_sand", 0.7)),
                   "root": M(dim("sky/ground/kh_gravity_paving_clean", 0.75)),
                   "cut": M(dim(CS + "cs_sawn_crystal_floor", 0.72)),
                   "bay": M(dim(TN + "tan_sand_pebble", 0.72)),
                   "wall": M(dim(CS + "cs_wall_cut_face", 0.55)),
                   "grav_w": M(dim("sky/ground/kh_gravity_cracks", 0.6))},
        floor_keys=["floor", "root", "cut", "bay"],
        wall_keys=["wall", "grav_w"],
        floors={"root": [_room(R, "The Anchor Root", 0)], "cut": [_room(R, "The Saw Gallery", 0)],
                "bay": [_room(R, "The Hauling Bay", 0)]},
        walls={"grav_w": [_room(R, "The Anchor Root", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.9, 0.75), deep_dark=0.38,
                 foam_col=(230, 215, 195), glows=[]),
    )


SPECS = {"seedvault": (CC.SEEDVAULT, spec_seedvault, CC.SEED_BAKED),
         "slip_hollow": (CC.SLIP, spec_slip, CC.SLIP_BAKED),
         "anchor_pit": (CC.PIT, spec_pit, CC.PIT_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
