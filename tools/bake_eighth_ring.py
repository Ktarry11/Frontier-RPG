"""
Bake the Eighth Ring (tools/handbuilt_eighth_ring.py), in Aurelion's own grounds and the sky's cloud.

    PYTHONPATH=. python3 tools/bake_eighth_ring.py [--preview DIR]

  THE RING       the ring's worn paving and its rubble, down every piece of the arc
  THE CROSSINGS  a bright bank of cloud where the ring broke apart
  THE PASTURE    the grazing gone wild, and the upper pasture out over the edge
  THE CAMP       the Ascendancy's salvage boards round their winches at the Breach
  THE HALLS      old slabs in the gate tower and the magistracy
  THE SOCKET     crystal veins round the cracked anchor
  OFF THE ARC    the deep cloud the ring is caught in
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools.bake_admiralty_yards import _cover

from tools import handbuilt_eighth_ring as ER

SK = "sky/ground/"


def _along(a0, a1, pad=1.0):
    """Patches down the middle of the arc between two angles, as wide as the band."""
    mid = (ER.ARC_R[0] + ER.ARC_R[1]) / 2
    half = (ER.ARC_R[1] - ER.ARC_R[0]) / 2 + pad
    out = []
    for d in range(a0, a1 + 1, 2):
        for rr in (mid - half / 2, mid + half / 2):
            x, y = ER.arc_pt(d, rr)
            out.append((x, y, half / 1.6, half / 1.6))
    return out


def spec_eighth_ring():
    S = ER.SPEC
    P = ER.PIECES
    crossings = []
    for (a0, a1) in ER.CLOUD:
        crossings += _along(a0, a1, pad=-2)
    return dict(
        build="build_baked", seed=1049, slug="eighth_ring",
        materials={"floor": M(dim(SK + "sk_white_stone", 0.66), dim(SK + "sk_ruin_rubble", 0.66)),
                   "cloud": M(dim(SK + "sk_cloud_thin", 0.82)),
                   "pasture": M(dim(SK + "sk_wind_grass", 0.7), dim(SK + "sk_ruin_moss", 0.66)),
                   "camp": M(dim(SK + "sk_torn_boards", 0.68), dim(SK + "sk_broken_inlay", 0.66)),
                   "hall": M(dim("caelora/ground/cs_abandoned_marble", 0.66)),
                   "socket": M(dim(SK + "sk_crystal_veins", 0.72)),
                   "nest": M(dim(SK + "sk_cloud_storm", 0.62)),
                   "wall": M(dim(SK + "sk_cloud_solid", 0.44))},
        floor_keys=["floor", "cloud", "pasture", "camp", "hall", "socket", "nest"],
        wall_keys=["wall"],
        floors={"cloud": crossings,
                "pasture": _along(*P["The Pasture"]) + _cover(S, "The Upper Pasture", 2),
                "camp": _cover(S, "The Salvage Camp", 2) + _along(P["The Breach"][0] + 8, P["The Breach"][1] - 2),
                "hall": _cover(S, "The Gate Tower", 2) + _cover(S, "The Magistracy Hall", 2),
                "socket": _cover(S, "The Socket", 2) + _along(P["The Anchor Socket"][0] + 14, P["The Anchor Socket"][1]),
                "nest": _cover(S, "The Nest", 2)},
        walls={},
        pools=[],
        cfg=dict(ao=0.34, depth=0.5, lip=10, lip_col=(0.92, 0.94, 1.0), deep_dark=0.25,
                 foam_col=(230, 236, 246), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec_eighth_ring()
    BD.SPECS = {s["slug"]: s}
    BD.C = types.SimpleNamespace(BAKED=ER.BAKED, build_baked=ER.build_baked)
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
