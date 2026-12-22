"""
Bake Un'Goro's two dungeons and three caves (tools/handbuilt_ungoro_deeps.py), the way Dire Maul is baked.

    PYTHONPATH=. python3 tools/bake_ungoro_deeps.py [hall throat seep hollow pipes] [--preview DIR]

Every surface is one the game already had (Kyle, 21 Dec 2026: "Use old art and props first"): the sky isles' carved stone
for the Titans, Stonetalon's and the Gorge's burned rock for the volcano, the Zukk'ash Hive's resin for the hive.
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_ungoro_deeps as UD
from tools.bake_durotar_caves import M, dim

S, SK, U = "stonetalon/materials/st_", "sky/ground/", "underdark/materials/ud_"
#: surface -> (tile under assets/tiles, how bright it's laid)
FLOOR = {"slabs": (SK + "sk_ancient_slabs", .80), "temple": (SK + "kh_temple_floor_clean", .66), "inlay": (SK + "sk_broken_inlay", .86),
         "runes": (SK + "vy_rune_platform", 1.0), "bronze": (SK + "sk_ancient_bronze", .96), "rubble": (SK + "sk_ruin_rubble", .74),
         "resin": ("feralas/ground/fe_resin_crust", .74), "ash": (S + "ash_plain", .84), "sulphur": (S + "sulphur", .74),
         "scoria": (S + "scoria", .84), "basalt": (S + "basalt", .92), "crust": (SK + "ab_slag_stone", .74),
         "molten": (SK + "ab_molten_cracks", .95), "tarmud": ("ungoro/ground/ug_tar_mud", 1.7), "cavemud": ("feralas/ground/fe_river_mud", .84), "wetrock": ("feralas/ground/fe_cave_grit", .95),
         "travertine": ("caelora/ground/cs_travertine", .74), "glow": (SK + "wt_glow_floor", .95), "glass": (S + "obsidian", 1.15)}
WALL = {"wall_r": (SK + "vy_rune_wall", .55), "wall_rock": (U + "rock_wall", .8), "wall_hive": ("broodspiral/materials/resin_wall", .6)}
#: the caves' and the volcano's plain walls are rock, not carved stone
ROCK = {UD.THROAT: (S + "basalt_cliff", .6), UD.PIPES: (S + "basalt_cliff", .6), UD.SEEP: (U + "rock_wall", .8),
        UD.HOLLOW: ("stranglethorn/materials/stv_cliff_b", .6)}
SEED = dict(zip(UD.FLOORS, range(1201, 1206)))
WATER = {"lava": ("stonetalon/materials/st_scoria", .7, "sky/ground/ab_molten_crystal", .82),
         "tar": ("ungoro/ground/ug_tar_mud", 1.0, "ungoro/ground/ug_tar", 1.1),
         "spring": (S + "crater_shallow", .92, S + "crater_deep", .9)}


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
    if plan["pool_kind"] in ("lava", "tar"):
        cfg["foam_col"] = (255, 150, 60) if plan["pool_kind"] == "lava" else (40, 36, 44)
    return dict(build="build_baked", seed=SEED[name], slug=UD.SLUG[name], materials=mats, floor_keys=fk,
                wall_keys=["w_" + k for k in wk], floors={}, walls={}, floor_masks=floors,
                wall_masks={"w_" + k: g for k, g in walls.items()}, no_smoothing=True,
                pools=[plan["pools"]] if plan["pools"] else [], cfg=cfg)


KEYS = dict(zip(("hall", "throat", "seep", "hollow", "pipes"), UD.FLOORS))

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    for k in [a for a in sys.argv[1:] if a in KEYS] or list(KEYS):
        f = KEYS[k]
        sp = spec(f)
        BD.SPECS = {sp["slug"]: sp}
        BD.C = types.SimpleNamespace(BAKED=UD.BAKED[f], build_baked=lambda f=f: (UD.build_floor(f)[0], None))
        BD.bake_spec(sp["slug"], pv)
