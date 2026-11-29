"""
Bake the Meridian Athenaeum's two layers (tools/handbuilt_meridian_athenaeum.py).

    PYTHONPATH=. python3 tools/bake_meridian_athenaeum.py [academy sealed] [--preview DIR]

  THE ACADEMY      silver marble through the halls, the library's mosaic and boards in the Great Library, the star
                   tiles under the Observatory Dome, the rune circle in the Dean's Court; college walls, bookshelves in
                   the library
  THE SEALED WING  lab tile in the sealed labs, chewed crystal in the Gnawer Breach, the observatory floor down the
                   Instrument of the Deep, the vault floor in the Founders' Vault; vault walls, crystal-vault walls deep down
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

from tools import handbuilt_meridian_athenaeum as MA

CS = "caelora/ground/"
SK = "sky/ground/"


def _room(floor, name, pad=2):
    spec = MA.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_academy():
    A = MA.ACADEMY
    return dict(
        build="build_academy_baked", seed=771, slug="athenaeum_academy",
        materials={"floor": M(dim(CS + "cs_silver_marble", 0.8)),
                   "library_f": M(dim(CS + "cs_library_mosaic", 0.8), dim(CS + "cs_library_wood", 0.8)),
                   "star_f": M(dim(CS + "cs_star_tiles", 0.8)),
                   "court_f": M(dim(CS + "cs_rune_circle_marble", 0.8)),
                   "works_f": M(dim(SK + "ae_bronze_floor", 0.75)),
                   "wall": M(dim(CS + "cs_wall_college", 0.6)),
                   "shelf_w": M(dim(CS + "cs_wall_bookshelves", 0.6))},
        floor_keys=["floor", "library_f", "star_f", "court_f", "works_f"],
        wall_keys=["wall", "shelf_w"],
        floors={"library_f": _room(A, "The Great Library", 0) + _room(A, "The Reading Room", 0),
                "star_f": _room(A, "The Observatory Dome", 0),
                "court_f": _room(A, "The Dean's Court", 0),
                "works_f": _room(A, "The Artifice Works", 0)},
        walls={"shelf_w": _room(A, "The Great Library", 6)},
        pools=[],
        cfg=dict(ao=0.40, depth=0.70, lip=14, lip_col=(0.85, 0.92, 1.0), deep_dark=0.35,
                 foam_col=(210, 225, 240), glows=[]),
    )


def spec_sealed():
    S = MA.SEALED
    return dict(
        build="build_sealed_baked", seed=772, slug="athenaeum_sealed_wing",
        materials={"floor": M(dim(CS + "cs_cellar_flags", 0.7)),
                   "lab_f": M(dim(CS + "cs_lab_tile", 0.72)),
                   "breach_f": M(dim(CS + "cs_chewed_crystal", 0.7), dim(CS + "cs_bored_rock", 0.7)),
                   "deep_f": M(dim(SK + "ae_observatory_floor", 0.72)),
                   "vault_f": M(dim(CS + "cs_vault_floor", 0.78)),
                   "wall": M(dim(CS + "cs_wall_vault", 0.55)),
                   "deep_w": M(dim(CS + "cs_wall_crystal_vault", 0.5))},
        floor_keys=["floor", "lab_f", "breach_f", "deep_f", "vault_f"],
        wall_keys=["wall", "deep_w"],
        floors={"lab_f": _room(S, "The Sealed Laboratories", 0),
                "breach_f": _room(S, "The Gnawer Breach", 0),
                "deep_f": _room(S, "The Instrument of the Deep", 0),
                "vault_f": _room(S, "The Founders' Vault", 0)},
        walls={"deep_w": _room(S, "The Founders' Vault", 8) + _room(S, "The Instrument of the Deep", 6)},
        pools=[],
        cfg=dict(ao=0.45, depth=0.76, lip=12, lip_col=(0.80, 0.90, 1.0), deep_dark=0.40,
                 foam_col=(200, 220, 240), glows=[]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(MA, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("academy", "sealed")]
    for key, fn, floor in (("academy", spec_academy, MA.ACADEMY), ("sealed", spec_sealed, MA.SEALED)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], MA.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
