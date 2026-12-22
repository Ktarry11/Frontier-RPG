"""
Bake the Stormbelt's underground (tools/handbuilt_caelora_stormbelt_caves.py) and its dungeon
(tools/handbuilt_thunderwell.py). Each cave has a part that doesn't look like the rest (Kyle: "zones in zones").

    PYTHONPATH=. python3 tools/bake_caelora_stormbelt_caves.py [strikeglass_hollow flooded_adit thunderwell] [--preview DIR]

  STRIKEGLASS HOLLOW  storm rock down the rays with lightning-struck rock between, the glass pockets in storm glass, and
                      the crater where the bolt landed in fused glass, the only bright floor in the cave
  THE FLOODED ADIT    dug gravel and slate chips down the incline and the drifts, cut stone walls; the flooded gallery and the pumping
                      chamber in rain-pool water over wet rock, with raw wet walls where the rain got in
  THE THUNDERWELL     the Ascendancy's engine plate through the traces, bronze grates over the coil banks, rail floor
                      down the charging rail, forge floor in the artificers' gallery, iron plate in the relay, and the
                      well itself on the gravity well's stone; foundry pipe walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_caelora_stormbelt_caves as CC
from tools import handbuilt_thunderwell as TW

CS = "caelora/ground/"
UD = "underdark/materials/"
SK = "sky/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_thunderwell():
    return dict(
        build="build_baked", seed=955, slug="thunderwell",
        materials={"floor": M(dim(SK + "ae_engine_plates", 0.7)),
                   "banks": M(dim(SK + "ae_bronze_grate", 0.72)),
                   "rail": M(dim(SK + "ab_rail_floor", 0.72)),
                   "gallery": M(dim(SK + "ae_forge_floor", 0.7)),
                   "relay": M(dim(SK + "ab_iron_plates", 0.74)),
                   "well": M(dim(SK + "ae_gravity_well", 0.76)),
                   "wall": M(dim(SK + "ab_wall_foundry_pipes", 0.42))},
        floor_keys=["floor", "banks", "rail", "gallery", "relay", "well"],
        wall_keys=["wall"],
        floors={"banks": [_rect_room("The Capacitor Banks")], "rail": [_rect_room("The Charging Rail", 0)],
                "gallery": [_rect_room("The Artificers' Gallery")], "relay": [_rect_room("The Relay")],
                "well": [_rect_room("The Well")]},
        walls={},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.92, 0.80), deep_dark=0.38,
                 foam_col=(230, 220, 205), glows=[]),
    )


class _Thunderwell:
    BAKED = TW.BAKED
    build_baked = staticmethod(TW.build_baked)


SPECS = {"thunderwell": (spec_thunderwell, TW.BAKED, None)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or ([] if len(sys.argv) > 1 and not pv else list(SPECS))
    for k in keys:
        fn, _baked, _mod = SPECS[k]
        BD.SPECS = {k: fn()}
        BD.C = _Thunderwell()
        BD.bake_spec(k, preview=(f"{pv}/{k}.png" if pv else None))
    # the two caves are painted by tools/cave_kit.py since their rebuild (22 Dec 2026)
    for n, plan in CC.KIT.plans.items():
        if plan["slug"] in sys.argv[1:] or not any(a in SPECS or a in {p["slug"] for p in CC.KIT.plans.values()} for a in sys.argv[1:]):
            CC.KIT.bake(n, pv)
