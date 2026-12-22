"""
Bake Silithus's two dungeons (tools/handbuilt_silithus_deeps.py), the way Dire Maul is baked.

    PYTHONPATH=. python3 tools/bake_silithus_deeps.py [tamat throat mouths] [--preview DIR]

Every surface is one the game already had: Tanaris's sand and sandstone, the Shimmering Flats' hive, Dire Maul's carpet.
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_silithus_deeps as UD
from tools.bake_durotar_caves import M, dim

SF, SN, DM_ = "shimmering_flats/materials/", "southern_needles/materials/", "dire_maul/ground/dm_"
#: surface -> (tile under assets/tiles, how bright it's laid)
FLOOR = {"sand": (SF + "tan_sand_gold", .74), "dune": (SF + "tan_dune_ripple", .86), "street": (SF + "tan_hardpan_orange", .62),
         "flags": (SF + "tan_flagstone_buried", .74), "floor": (SF + "tan_sandstone_floor", .66), "carved": (SF + "tan_paving_carved", .78),
         "boards": (DM_ + "herringbone", .8), "salt": (SF + "sf_salt_plates", .78), "carpet": (DM_ + "carpet_w", .62),
         "spoil": (SF + "tan_harbour_dirt", .92), "chitin": (SF + "sf_chitin_plate", .86), "hive": (SF + "sf_hive_floor", 1.25),
         "resin": (SF + "sf_resin_grit", .72), "film": (SF + "sf_hive_film", .8), "molten": ("broodspiral/materials/resin_wall", 1.15),
         "chalk": (SF + "sf_dust_hardpan", .74)}
WALL = {"wall_r": (SN + "sn_layered_stone", .5), "wall_hive": (SF + "sf_hive_floor", .62)}
ROCK = {}
SEED = dict(zip(UD.FLOORS, (1301, 1302, 1303)))
WATER = {"resin": (SF + "sf_resin_grit", .8, SF + "sf_resin_poured", .95)}


def spec(name):
    floors, walls, _e = UD.regions(name)
    plan = UD.PLAN[name]
    fk, wk = list(floors), list(walls)
    mats = {k: M(dim(*FLOOR[k])) for k in fk}
    mats.update({"w_" + k: M(dim(*(ROCK.get(name, WALL[k]) if k == "wall_r" else WALL[k]))) for k in wk})
    if plan["pools"]:
        a, la, b, lb = WATER[plan["pool_kind"]]
        mats["water_s"], mats["water_d"] = M(dim(a, la)), M(dim(b, lb))
    cfg = dict(ao=0.42, depth=0.86, lip=16, lip_col=(0.85, 0.82, 0.74), deep_dark=0.3, foam_col=(200, 215, 205), glows=[])
    if plan["pool_kind"] in ("lava", "tar", "resin"):
        cfg["foam_col"] = (255, 150, 60) if plan["pool_kind"] in ("lava", "resin") else (40, 36, 44)
    return dict(build="build_baked", seed=SEED[name], slug=UD.SLUG[name], materials=mats, floor_keys=fk,
                wall_keys=["w_" + k for k in wk], floors={}, walls={}, floor_masks=floors,
                wall_masks={"w_" + k: g for k, g in walls.items()}, no_smoothing=True,
                pools=[plan["pools"]] if plan["pools"] else [], cfg=cfg)


KEYS = dict(zip(("tamat", "throat", "mouths"), UD.FLOORS))

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    for k in [a for a in sys.argv[1:] if a in KEYS] or list(KEYS):
        f = KEYS[k]
        sp = spec(f)
        BD.SPECS = {sp["slug"]: sp}
        BD.C = types.SimpleNamespace(BAKED=UD.BAKED[f], build_baked=lambda f=f: (UD.build_floor(f)[0], None))
        BD.bake_spec(sp["slug"], pv)
