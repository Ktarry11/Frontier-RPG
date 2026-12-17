"""
Bake the Drydock Reach's underground (tools/handbuilt_caelora_drydock_reach_caves.py). Each cave has a part that
doesn't look like the rest (Kyle: "zones in zones").

    PYTHONPATH=. python3 tools/bake_caelora_drydock_reach_caves.py [hollow_bole ballast_hold slag_run] [--preview DIR]

  THE HOLLOW BOLE     heartwood floors down the trunk, the bark for walls; the root ball dark root soil inside bark
                      and moss, the pith at its middle rotten wood
  THE BALLAST HOLD    the upper deck's planking, the hull's timber for walls; the hold below it dark and sooty, and
                      the bilge's wet muck where the salvagers keep their take
  THE SLAG RUN        soot stone down the channels, foundry brick along the furnace gallery; the casting pit hot iron
                      and slag where it never cools, the broad run slag floor
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_caelora_drydock_reach_caves as CC

WT = "worldtree/ground/"
UF = "underforge/ground/"
SK = "sky/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_bole():
    CC.build_bole_full()
    R = CC.BOLE_ROOMS
    return dict(
        build="build_bole_full", seed=971, slug="hollow_bole",
        materials={"floor": M(dim(WT + "wt_heartwood_floor", 0.66)),
                   "roots": M(dim("deadwind/ground/dw_root_soil", 0.7), dim(WT + "wt_root_mat", 0.66)),
                   "pith": M(dim(WT + "wt_root_moss", 0.62)),
                   "wall": M(dim(WT + "wt_root_bark", 0.5)),
                   "moss_w": M(dim(WT + "wt_bark_moss", 0.5))},
        floor_keys=["floor", "roots", "pith"],
        wall_keys=["wall", "moss_w"],
        floors={"roots": [_room(R, "The Root Ball", 1)], "pith": [_room(R, "The Pith", -1)]},
        walls={"moss_w": [_room(R, "The Root Ball", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.94, 0.80), deep_dark=0.38,
                 foam_col=(220, 210, 190), glows=[]),
    )


def spec_hold():
    CC.build_hold_full()
    R = CC.HOLD_ROOMS
    return dict(
        build="build_hold_full", seed=973, slug="ballast_hold",
        materials={"floor": M(dim(SK + "sk_deck_planks", 0.62)),
                   "hold": M(dim(UF + "uf_soot_stone", 0.66)),
                   "bilge": M(dim("gallery_zero/ground/gz_dig_mud", 0.7)),
                   "wall": M(dim(UF + "uf_timber_wall", 0.5))},
        floor_keys=["floor", "hold", "bilge"],
        wall_keys=["wall"],
        floors={"hold": [(48, CC.HOLD_Y, 46, CC.HOLD_HALF + 4)], "bilge": [_room(R, "The Bilge", 0)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.5, depth=0.76, lip=12, lip_col=(1.0, 0.92, 0.80), deep_dark=0.42,
                 foam_col=(220, 206, 190), glows=[]),
    )


def spec_slag():
    CC.build_slag_full()
    R = CC.SLAG_ROOMS
    return dict(
        build="build_slag_full", seed=975, slug="slag_run",
        materials={"floor": M(dim(UF + "uf_soot_stone", 0.7)),
                   "run": M(dim(UF + "uf_slag_floor", 0.8)),
                   "pit": M(dim(UF + "uf_hot_iron", 0.86), dim(SK + "ab_slag_stone", 0.8)),
                   "gallery": M(dim(UF + "uf_foundry_brick", 0.66)),
                   "wall": M(dim(SK + "sk_storm_rock", 0.42)),
                   "brick_w": M(dim(UF + "uf_foundry_brick", 0.46))},
        floor_keys=["floor", "run", "pit", "gallery"],
        wall_keys=["wall", "brick_w"],
        floors={"run": [_room(R, "The Broad Run", 1)], "pit": [_room(R, "The Casting Pit", -1)],
                "gallery": [_room(R, "The Furnace Gallery", 0)]},
        walls={"brick_w": [_room(R, "The Furnace Gallery", 4)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.86, 0.70), deep_dark=0.36,
                 foam_col=(230, 200, 170), glows=[]),
    )


SPECS = {"hollow_bole": (spec_bole, CC.BOLE_BAKED),
         "ballast_hold": (spec_hold, CC.HOLD_BAKED),
         "slag_run": (spec_slag, CC.SLAG_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
