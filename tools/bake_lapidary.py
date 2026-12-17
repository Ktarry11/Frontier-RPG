"""
Bake the Lapidary (tools/handbuilt_lapidary.py), in the Shardcut's CS tiles.

    PYTHONPATH=. python3 tools/bake_lapidary.py [--preview DIR]

  THE BLAST HOLE         violet rubble and quarry spoil inside the raw cut face: the crews' way in
  THE BREACH CAMP        trodden camp floor and spoil, the crews' tarps on it
  THE CUTTING FLOOR      crystal dust and grit off nine hundred years of cutting
  THE WASH PITS          wet stone and wet blue rock, where the cutting water ran off
  THE SINGING GALLERY    violet flagstones between amethyst walls
  THE GRAND LENS HALL    silver marble dusted with crystal under the lens, inside crystal-vault walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools.bake_admiralty_yards import _cover, _room

from tools import handbuilt_lapidary as LP

CS = "caelora/ground/"


def spec_lapidary():
    S = LP.SPEC
    return dict(
        build="build_baked", seed=1013, slug="lapidary",
        materials={"floor": M(dim(CS + "cs_amethyst_veins", 0.7), dim(CS + "cs_amethyst_gravel", 0.7)),
                   "blast": M(dim(CS + "cs_violet_rubble", 0.72), dim(CS + "cs_quarry_spoil", 0.72)),
                   "camp": M(dim(CS + "cs_camp_floor", 0.62), dim(CS + "cs_quarry_spoil", 0.7)),
                   "cut": M(dim(CS + "cs_crystal_dust", 0.72), dim(CS + "cs_inlay_grit", 0.7)),
                   "wet": M(dim(CS + "cs_wet_stone", 0.7), dim(CS + "cs_wet_blue_rock", 0.7)),
                   "gallery": M(dim(CS + "cs_violet_flagstones", 0.72)),
                   "lens": M(dim(CS + "cs_silver_marble", 0.7), dim(CS + "cs_crystal_dust", 0.72)),
                   "wall": M(dim(CS + "cs_wall_amethyst", 0.55)),
                   "face_w": M(dim(CS + "cs_wall_cut_face", 0.52)),
                   "vault_w": M(dim(CS + "cs_wall_crystal_vault", 0.55))},
        floor_keys=["floor", "blast", "camp", "cut", "wet", "gallery", "lens"],
        wall_keys=["wall", "face_w", "vault_w"],
        floors={"blast": _cover(S, "The Blast Hole", 2), "camp": _cover(S, "The Breach Camp"),
                "cut": _cover(S, "The Cutting Floor"), "wet": _cover(S, "The Wash Pits", 2),
                "gallery": _cover(S, "The Singing Gallery"), "lens": _cover(S, "The Grand Lens Hall")},
        walls={"face_w": _room(S, "The Blast Hole", 6) + _room(S, "The Breach Camp", 4),
               "vault_w": _room(S, "The Grand Lens Hall", 6)},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.88, 0.80, 1.0), deep_dark=0.36,
                 foam_col=(222, 204, 240), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec_lapidary()
    BD.SPECS = {s["slug"]: s}
    BD.C = types.SimpleNamespace(BAKED=LP.BAKED, build_baked=LP.build_baked)
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
