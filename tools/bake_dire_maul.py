"""
Bake Dire Maul's mouth, three wings and the evening under the city (tools/handbuilt_dire_maul.py).

    PYTHONPATH=. python3 tools/bake_dire_maul.py [mouth east west north deep] [--preview DIR]

Every floor and wall comes from Kyle's DM1 sheet, which paints most surfaces twice: ruined and whole. Which one a tile
gets comes straight from its room (handbuilt_dire_maul.regions), so a seam between the ruin and the evening is a real
line on the floor. The evening's rooms are brighter and carry a warm lamp glow that spills a little over the seam.
"""
import sys
import types

import numpy as np

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_dire_maul as DM

T = "dire_maul/ground/dm_"
#: how bright each material is laid: the ruin is dimmer than the evening
LIT = {"marble_r": .74, "marble_w": .84, "checker_r": .74, "checker_w": .86, "teal_r": .86, "teal_w": 1.0, "path_r": .74,
       "path_w": .86, "soil_r": .72, "soil_w": .9, "lawn": .86, "leaves": .76, "roots": .72, "prison_live": .8,
       "prison_dead": .84, "bloodstone": .7, "herringbone": .84, "carpet_r": .72, "carpet_w": .92, "ogre_straw": .72,
       "ogre_dirt": .74, "channel": .7, "glass": .74, "ogre_hides": .74, "ogre_planks": .74, "ogre_ash": .74}
WALL = {"wall_r": .5, "wall_w": .66, "wall_roots": .5, "hedge": .6, "wall_ogre": .54, "plaster": .74}
SEED = {DM.MOUTH: 1190, DM.EAST: 1191, DM.WEST: 1192, DM.NORTH: 1193, DM.DEEP: 1194}
WATER = {"pond_r": ("pond_r", .82, .62), "pond_w": ("pond_w", .9, .72)}


def spec(name):
    floors, walls, eve = DM.regions(name)
    plan = DM.PLAN[name]
    fk, wk = list(floors), list(walls)
    mats = {k: M(dim(T + k, LIT[k])) for k in fk}
    mats.update({"w_" + k: M(dim(T + k, WALL[k])) for k in wk})
    if plan["pools"]:
        tex, a, b = WATER[plan["pool_kind"]]
        mats["water_s"], mats["water_d"] = M(dim(T + tex, a)), M(dim(T + tex, b))
    # the evening's glow needs a floor of its own to be measured from: the tiles where it's still that evening
    glow = eve if eve.any() else None
    s = dict(build="build_baked", seed=SEED[name], slug=DM.SLUG[name], materials=mats, floor_keys=fk,
             wall_keys=["w_" + k for k in wk], floors={}, walls={}, floor_masks=floors,
             wall_masks={"w_" + k: g for k, g in walls.items()}, no_smoothing=True,
             pools=[plan["pools"]] if plan["pools"] else [],
             cfg=dict(ao=0.42, depth=0.86, lip=16, lip_col=(0.85, 0.82, 0.74), deep_dark=0.3, foam_col=(200, 215, 205),
                      glows=[("d_evening", (255, 196, 118), 1.7, 0.10)] if glow is not None else []))
    if glow is not None:
        s["glow_floors"] = ("evening",)
        s["glow_masks"] = {"evening": glow}
    return s


KEYS = dict(zip(("mouth", "east", "west", "north", "deep"), DM.FLOORS))

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    for k in [a for a in sys.argv[1:] if a in KEYS] or list(KEYS):
        f = KEYS[k]
        sp = spec(f)
        BD.SPECS = {sp["slug"]: sp}
        BD.C = types.SimpleNamespace(BAKED=DM.BAKED[f], build_baked=lambda f=f: (DM.build_floor(f)[0], None))
        BD.bake_spec(sp["slug"], pv)
