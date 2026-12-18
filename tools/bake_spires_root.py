"""
Bake the Spire's Root's three floors (tools/handbuilt_spires_root.py), in the sky's oldest stone.

    PYTHONPATH=. python3 tools/bake_spires_root.py [vaults braces heart] [--preview DIR]

  THE UNDERVAULTS   the palace's foundation slabs and temple floor down the nave, silver marble in the vaults, wet
                    flags in the old cistern
  THE BRACE HALLS   starry gravity paving round the anchor's shaft (a black drop), and each brace hall in its people's
                    stone: the Kharad brace in giant temple blocks, the Aetherian in white stone, the Veyr in slate gravel down to the cut
  THE ANCHOR HEART  a bronze bridge over the drop, crystal veins and glass round the anchor (the anchor is the map's crystal prop)
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_spires_root as O

SK = "sky/ground/"
CG = "caelora/ground/cs_"


def _room(floor, name, pad=2):
    spec = O.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def _strip(floor, name, pad=4):
    """A long hall covered end to end: patches down its long axis, as tall as the hall."""
    _k, x0, y0, x1, y1 = O.FLOOR[floor]["rooms"][name][:5]
    w, h = x1 - x0, y1 - y0
    r = min(w, h) / 2 + pad
    n = max(1, int(2.5 * max(w, h) / max(1.0, r)))          # overlapped well past each other, so no edge shows
    out = []
    for i in range(n + 1):
        t = i / n
        out.append((x0 + w * t if w >= h else (x0 + x1) / 2, (y0 + y1) / 2 if w >= h else y0 + h * t, r, r))
    return out


def _box(r, shrink=1):
    x0, y0, x1, y1 = r
    return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 - shrink, (y1 - y0) / 2 - shrink)]


def spec_vaults():
    F = O.VAULTS
    return dict(
        build="build_vaults_baked", seed=1060, slug="spires_root",
        materials={"floor": M(dim(SK + "sk_ancient_slabs", 0.6), dim(SK + "kh_temple_floor_clean", 0.55)),
                   "vault_f": M(dim(CG + "silver_marble", 0.5)),
                   "cistern_f": M(dim(SK + "vy_wet_flags", 0.58)),
                   "gate_f": M(dim(SK + "kh_temple_floor_clean", 0.6)),
                   "wall": M(dim(SK + "sk_ancient_wall", 0.42))},
        floor_keys=["floor", "vault_f", "cistern_f", "gate_f"],
        wall_keys=["wall"],
        floors={"vault_f": _room(F, "The West Vaults", -1) + _room(F, "The East Vaults", -1)
                + _room(F, "The Record Vault", -1) + _room(F, "The Treasury Vault", -1),
                "cistern_f": _room(F, "The Old Cistern", -1),
                "gate_f": _room(F, "The Foundation Gate", -2)},
        walls={},
        pools=[],
        cfg=dict(ao=0.42, depth=0.84, lip=12, lip_col=(0.6, 0.56, 0.5), deep_dark=0.3,
                 foam_col=(170, 165, 160), glows=[]),
    )


def spec_braces():
    F = O.BRACES
    return dict(
        build="build_braces_baked", seed=1061, slug="spires_root_braces",
        materials={"floor": M(dim(SK + "kh_temple_floor_clean", 0.55), dim(SK + "sk_ancient_slabs", 0.55)),
                   "rotunda_f": M(dim(SK + "kh_gravity_paving_clean", 0.66)),
                   "kharad_f": M(dim(SK + "kh_temple_floor_clean", 0.62)),
                   "aether_f": M(dim(SK + "sk_white_stone", 0.6)),
                   "veyr_f": M(dim(SK + "vy_slate_gravel_clean", 0.58), dim(SK + "vy_wet_flags", 0.56)),
                   "wall": M(dim(SK + "sk_ancient_wall", 0.4)),
                   "shaft_w": M(dim(CG + "wet_stone", 0.12))},
        floor_keys=["floor", "rotunda_f", "kharad_f", "aether_f", "veyr_f"],
        wall_keys=["wall", "shaft_w"],
        floors={"rotunda_f": _room(F, "The Rotunda", 2),
                "kharad_f": _strip(F, "The Kharad Brace"),
                "aether_f": _strip(F, "The Aetherian Brace"),
                "veyr_f": _strip(F, "The Veyr Brace") + _strip(F, "The Cut")},
        walls={"shaft_w": _box(O.SHAFT)},
        pools=[],
        cfg=dict(ao=0.44, depth=0.86, lip=12, lip_col=(0.55, 0.6, 0.75), deep_dark=0.3,
                 foam_col=(170, 180, 200), glows=[]),
    )


def spec_heart():
    F = O.HEART
    cx, cy, rx, ry = O.DIAMOND
    return dict(
        build="build_heart_baked", seed=1062, slug="spires_root_heart",
        materials={"floor": M(dim(SK + "sk_crystal_veins", 0.6), dim(CG + "sapphire_veins", 0.58)),
                   "bridge_f": M(dim(SK + "sk_ancient_bronze", 0.55)),
                   "ledge_f": M(dim(SK + "kh_temple_floor_clean", 0.55)),
                   "heart_f": M(dim(SK + "sk_crystal_glass", 0.62), dim(CG + "crystal_dust", 0.56)),
                   "wall": M(dim(CG + "sapphire_veins", 0.3))},
        floor_keys=["floor", "bridge_f", "ledge_f", "heart_f"],
        wall_keys=["wall"],
        floors={"bridge_f": _room(F, "The Long Bridge", 0),
                "ledge_f": _room(F, "The Choir Ledge", -1),
                "heart_f": [(cx, cy, rx * 0.62, ry * 0.62)]},
        walls={},
        pools=[],
        cfg=dict(ao=0.36, depth=0.8, lip=12, lip_col=(0.6, 0.75, 1.0), deep_dark=0.24,
                 foam_col=(180, 210, 255), glows=[]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(O, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("vaults", "braces", "heart")]
    for key, fn, floor in (("vaults", spec_vaults, O.VAULTS), ("braces", spec_braces, O.BRACES),
                           ("heart", spec_heart, O.HEART)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], O.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
