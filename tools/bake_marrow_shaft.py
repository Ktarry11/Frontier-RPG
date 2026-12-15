"""
Bake the Marrow Shaft (tools/handbuilt_marrow_shaft.py): the climb from bored rock to the island's heart crystal.

    PYTHONPATH=. python3 tools/bake_marrow_shaft.py [--preview DIR]

  bored rock and slime through the tunnels and the Mouth; chewed crystal and grit in the Borings; crystal dust drifted
  over the Grit Mill; fungal mat and spore moss in the warm Brood Halls; the Hangfolk's carved stone in the Swallowed
  Post with its own vault walls; chitin litter where the big ones moult in the Shed Hall; and the Marrow in raw crystal
  with crystal walls, the only room that glows
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_marrow_shaft as MS

CS = "caelora/ground/"
UD = "underdark/materials/"


def _room(name, pad=2):
    spec = MS.SPEC["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec():
    return dict(
        build="build_baked", seed=921, slug="marrow_shaft",
        materials={"floor": M(dim(CS + "cs_bored_rock", 0.7), dim(CS + "cs_gnawer_slime", 0.7)),
                   "borings": M(dim(CS + "cs_chewed_crystal", 0.72), dim(UD + "ud_shard_gravel", 0.72)),
                   "mill": M(dim(CS + "cs_crystal_dust", 0.75)),
                   "brood": M(dim(UD + "ud_fungal_mat", 0.7), dim(UD + "ud_spore_moss", 0.72)),
                   "post": M(dim(CS + "cs_tooth_etched_stone", 0.66)),
                   "shed": M(dim(CS + "cs_chitin_litter", 0.72)),
                   "marrow": M(dim(CS + "cs_gnawed_crystal", 0.8), dim(CS + "cs_sapphire_veins", 0.8)),
                   "wall": M(dim(UD + "ud_rock_wall", 0.55)),
                   "post_w": M(dim(CS + "cs_wall_vault", 0.5)),
                   "marrow_w": M(dim(UD + "ud_crystal_wall_c", 0.6))},
        floor_keys=["floor", "borings", "mill", "brood", "post", "shed", "marrow"],
        wall_keys=["wall", "post_w", "marrow_w"],
        floors={"borings": _room("The Borings", 3), "mill": _room("The Grit Mill", 3),
                "brood": _room("The Brood Halls", 3), "post": _room("The Swallowed Post", 2),
                "shed": _room("The Shed Hall", 3), "marrow": _room("The Marrow", 3)},
        walls={"post_w": _room("The Swallowed Post", 5), "marrow_w": _room("The Marrow", 6)},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.85, 0.92, 1.0), deep_dark=0.38,
                 foam_col=(210, 225, 240), glows=[]),
    )


class _Shim:
    BAKED = MS.BAKED
    build_baked = staticmethod(MS.build_baked)


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec()
    BD.SPECS = {s["slug"]: s}
    BD.C = _Shim()
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
