"""
Bake the Sundered Bastion's two wings (tools/handbuilt_sundered_bastion.py), in the wall's own pale stone.

    PYTHONPATH=. python3 tools/bake_sundered_bastion.py [keep footings] [--preview DIR]

  THE KEEP      the wall's grand paving down the passages, the garrison yard in the Bailey, straw in the Kennels and
                the Stores, the vault floor in the Great Hall and the Solar, the temple flags in the Chapel Tower,
                broken cobble and Veyr nest floor in the Broken Tower, and planks on the Span. The Sundering
                shows the cloud far below
  THE FOOTINGS  cellar flags and fissured rock, wet blue rock in the Cistern,
                the vault floor round the Keystone, slate gravel on the Brink, ash in the Demolition
                Works; the open crack is the cloud under the bastion
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_sundered_bastion as S

CG = "caelora/ground/cs_"
SK = "sky/ground/"


def _cover(x0, y0, x1, y1, pad=3):
    """A rect covered end to end: overlapping patches down its long axis, as wide as it is, so the material fills the
    whole room and never shows as a blob (the Spire's Root's lesson, 17 Dec 2026)."""
    w, h = x1 - x0, y1 - y0
    r = min(w, h) / 2 + pad
    n = max(1, int(2.5 * max(w, h) / max(1.0, r)))
    return [(x0 + w * i / n if w >= h else (x0 + x1) / 2, (y0 + y1) / 2 if w >= h else y0 + h * i / n, r, r)
            for i in range(n + 1)]


def _room(floor, name, pad=3):
    _k, x0, y0, x1, y1 = S.FLOOR[floor]["rooms"][name][:5]
    return _cover(x0, y0, x1, y1, pad)


def _rects(rs, pad=0):
    return [c for r in rs for c in _cover(*r, pad=pad)]


def spec_keep():
    F = S.KEEP
    x0, y0, x1, y1 = S.SPAN
    return dict(
        build="build_keep_baked", seed=1039, slug="sundered_keep",
        materials={"floor": M(dim(SK + "ae_grand_paving", 0.62), dim(SK + "sk_ancient_slabs", 0.6)),
                   "yard_f": M(dim(CG + "garrison_yard", 0.64)),
                   "straw_f": M(dim(CG + "camp_straw", 0.62)),
                   "hall_f": M(dim(CG + "vault_floor", 0.62)),
                   "chapel_f": M(dim(SK + "sk_temple_flags", 0.62)),
                   "broken_f": M(dim("deadwind/ground/dw_broken_cobble", 0.66), dim(SK + "vy_nest_floor", 0.66)),
                   "span_f": M(dim(SK + "sk_deck_planks", 0.62)),
                   "wall": M(dim(CG + "wall_ivory_brick", 0.44)),
                   "crack_w": M(dim(SK + "sk_cloud_shadow", 0.72))},
        floor_keys=["floor", "yard_f", "straw_f", "hall_f", "chapel_f", "broken_f", "span_f"],
        wall_keys=["wall", "crack_w"],
        floors={"yard_f": _room(F, "The Bailey"),
                "straw_f": _room(F, "The Kennels") + _room(F, "The Stores"),
                "hall_f": _room(F, "The Great Hall") + _room(F, "The Solar"),
                "chapel_f": _room(F, "The Chapel Tower"),
                "broken_f": _room(F, "The Broken Tower"),
                "span_f": _cover(x0 + 1, y0 + 3, x1 - 1, y1 - 3, 0)},
        walls={"crack_w": _rects(S.CRACK, 1)},
        pools=[],
        cfg=dict(ao=0.42, depth=0.84, lip=12, lip_col=(0.58, 0.55, 0.5), deep_dark=0.3,
                 foam_col=(170, 165, 160), glows=[]),
    )


def spec_footings():
    F = S.FOOTINGS
    return dict(
        build="build_footings_baked", seed=1041, slug="sundered_footings",
        materials={"floor": M(dim(CG + "cellar_flags", 0.6), dim(CG + "fissured_rock", 0.58)),
                   "cistern_f": M(dim(CG + "wet_blue_rock", 0.58), dim(CG + "wet_stone", 0.56)),
                   "vault_f": M(dim(CG + "vault_floor", 0.6)),
                   "brink_f": M(dim(SK + "vy_slate_gravel_clean", 0.6)),
                   "works_f": M(dim("deadwind/ground/dw_ash_floor", 0.62), dim(CG + "cellar_flags", 0.56)),
                   "wall": M(dim(CG + "wall_cellar", 0.38)),
                   "sky_w": M(dim(SK + "sk_cloud_shadow", 0.78))},
        floor_keys=["floor", "cistern_f", "vault_f", "brink_f", "works_f"],
        wall_keys=["wall", "sky_w"],
        floors={"cistern_f": _room(F, "The Cistern"),
                "vault_f": _room(F, "The Keystone Vault"),
                "brink_f": _room(F, "The Brink") + _room(F, "The Windward Ledge"),
                "works_f": _room(F, "The Demolition Works")},
        walls={"sky_w": _rects([S.OPEN_CRACK], 2)},
        pools=[],
        cfg=dict(ao=0.48, depth=0.88, lip=12, lip_col=(0.48, 0.47, 0.5), deep_dark=0.34,
                 foam_col=(150, 150, 160), glows=[]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(S, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("keep", "footings")]
    for key, fn, floor in (("keep", spec_keep, S.KEEP), ("footings", spec_footings, S.FOOTINGS)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], S.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
