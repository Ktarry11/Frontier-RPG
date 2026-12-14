"""
Bake Gallery Zero, the Underdark raid (tools/handbuilt_gallery_zero.py).

    PYTHONPATH=. python3 tools/bake_gallery_zero.py [--preview DIR]

Rebuilt 13 Dec 2026 with the map. Each act has its own ground: the Dig is the Codex's (boards, gravel and rock), the
Breach the first cut stone, the Halls the builders' (mosaic, the lattice, bronze), the Threshold their oldest (seamed
stone). The raid's own sheet, GZG1 (claude/raid_gallery_zero_ground_prompt.md), goes in assets/tiles/gallery_zero/
ground; until a tile's there, the Underdark's nearest stands in for it.
"""
import sys
from pathlib import Path

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_gallery_zero as GZ

ROOT = Path(__file__).resolve().parent.parent
UD = "underdark/materials/ud_"
OWN = "gallery_zero/ground/"


def T(own, stand_in):
    """The raid's own tile if its sheet has come in, else the Underdark's stand-in."""
    return OWN + own if (ROOT / "assets/tiles" / (OWN + own + ".png")).exists() else UD + stand_in


def spec():
    return dict(
        build="build_baked", seed=671, slug="gallery_zero", lava=True, no_smoothing=True,
        materials={"floor": M(T("gz_dig_gravel", "shard_gravel"), T("gz_dig_mud", "dim_ground")),
                   "board_f": M(T("gz_dig_boards", "camp_boards")),
                   "crys_f": M(T("gz_crystal_rubble", "crystal_floor_v"), T("gz_dig_gravel", "geode_floor")),
                   "cut_f": M(T("gz_cut_stone", "bastion_floor")),
                   "mosaic_f": M(T("gz_mosaic", "dalaran_floor"), T("gz_mosaic_gold", "dalaran_cracked")),
                   "latt_f": M(T("gz_lattice_floor", "lattice_floor")),
                   "bronze_f": M(T("gz_bronze_inlay", "rune_floor")),
                   "mirror_f": M(T("gz_mirror_stone", "dalaran_floor")),
                   "seam_f": M(T("gz_seam_stone", "seam_floor"), T("gz_kept_floor", "rune_floor")),
                   "wall": M(T("gz_dig_rock", "rock_wall"), T("gz_shored_rock", "geode_wall")),
                   "cut_w": M(T("gz_cut_wall", "dalaran_wall")),
                   "latt_w": M(T("gz_lattice_wall", "lattice_wall")),
                   "vein_w": M(T("gz_seam_wall", "vein_wall"), T("gz_crystal_vein_rock", "crystal_wall_v")),
                   "lava": M(T("gz_black_water", "pool_deep"))},
        floor_keys=["floor", "board_f", "crys_f", "cut_f", "mosaic_f", "latt_f", "bronze_f", "mirror_f", "seam_f"],
        wall_keys=["wall", "cut_w", "latt_w", "vein_w"],
        floors={"board_f": [(75, 13, 16, 10), (113, 33, 22, 5)],
                "crys_f": [(75, 62, 22, 11), (57, 66, 9, 7), (93, 57, 9, 7)],
                "cut_f": [(75, 89, 13, 8)],
                "mosaic_f": [(75, 104, 50, 7)],
                "latt_f": [(28, 128, 15, 13)],
                "bronze_f": [(120, 128, 15, 13)],
                "mirror_f": [(75, 130, 18, 15)],
                "seam_f": [(75, 152, 20, 7), (75, 163, 19, 8), (75, 181, 24, 10)]},
        walls={"cut_w": [(75, 89, 16, 11), (75, 104, 56, 12)],
               "latt_w": [(28, 128, 19, 17), (120, 128, 19, 17), (75, 130, 22, 19)],
               "vein_w": [(75, 152, 24, 10), (75, 163, 24, 11), (75, 181, 28, 13)]},
        pools=[],
        cfg=dict(ao=0.5, depth=0.88, lip=16, lip_col=(0.6, 0.45, 0.95), deep_dark=0.6,
                 foam_col=(190, 160, 250), glows=[("d_lava", (130, 80, 220), 1.8, 0.4)]),
    )


class _Shim:
    BAKED = GZ.BAKED
    build_baked = staticmethod(GZ.build_baked)


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec()
    BD.SPECS = {s["slug"]: s}
    BD.C = _Shim
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
