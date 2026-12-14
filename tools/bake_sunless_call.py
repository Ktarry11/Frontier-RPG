"""
Bake the Sunless Call's three hand-built maps (tools/handbuilt_sunless_call.py). The boat is the Return Voyage's raider
deck and keeps its own painting.

    PYTHONPATH=. python3 tools/bake_sunless_call.py [rim descent floor] [--preview DIR]

Painted from the sea's own ground sheets (assets/tiles/sea/ground), as Kyle chose ("Reuse underwater zone art"):
  THE RIM       coral rubble and lit sand on the reef, the old paving where the naga set their stones, reef rock walls;
                the vortex itself the Underdark's deepest dark water, with a pale blue lip
  THE DESCENT   bleached coral and reef sand on the ledges, ledge rock and black coral walls
  THE FLOOR     the naga's: court silt and glowing silt, their old paving in the temple and the summoning chamber, a
                causeway across the seabed, black coral and glowing coral rock for walls
  THE HUSH      his (Kyle: keep "the change in atmosphere between the naga summoning chamber and Tethys's domain"):
                bare trench rock, the glowing silt only at the door where the naga's light
                gives out, nothing that glows past it and the darkest falloff of any map
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_sunless_call as S

G = "sea/ground/"
UD = "underdark/materials/ud_"


def _room(floor, name, pad=2):
    """A room's shape as ellipses for the painter (the rebuilt maps' rects, ovals, rings and funnels)."""
    spec = S.SPEC[floor]["rooms"][name]
    if spec[0] == "trap":
        _k, x0, x1, y0, x2, x3, y1 = spec
        return [((x0 + x1 + x2 + x3) / 4, (y0 + y1) / 2, (max(x1 - x0, x3 - x2)) / 2 + pad, (y1 - y0) / 2 + pad)]
    from tools.bake_underforge import _ell
    return _ell(spec, pad)


def _rooms(floor, names, pad=0):
    return [e for n in names for e in _room(floor, n, pad)]


def _cfg(lip_col, foam, ao=0.45, depth=0.86, glows=()):
    return dict(ao=ao, depth=depth, lip=16, lip_col=lip_col, deep_dark=0.45, foam_col=foam, glows=list(glows))


def spec_rim():
    F = S.RIM
    return dict(
        build="build_rim_baked", seed=931, slug="sunless_rim", lava=True, no_smoothing=True,
        materials={"floor": M(G + "sea_coral_rubble", G + "sea_lit_sand"), "pave_f": M(G + "dc_old_paving"),
                   "sand_f": M(G + "sea_lagoon_sand"),
                   "wall": M(G + "sea_reef_rock"), "rim_w": M(G + "kf_dark_rock"),
                   "lava": M(BD.dim("sky/ground/sk_lake_deep", 0.5))},
        floor_keys=["floor", "pave_f", "sand_f"], wall_keys=["wall", "rim_w"],
        floors={"pave_f": _rooms(F, ["The Lip", "The Pylon Ring", "The Offering Stones"], -2),
                "sand_f": _rooms(F, ["The Landing"], -1)},
        walls={"rim_w": _rooms(F, ["The Lip", "The Drum Camp"], 5)},
        pools=[], cfg=_cfg((0.55, 0.75, 0.9), (200, 225, 240), glows=[("d_lava", (40, 70, 120), 2.0, 0.4)]),
    )


def spec_descent():
    F = S.DESCENT
    return dict(
        build="build_descent_baked", seed=932, slug="sunless_descent", lava=True, no_smoothing=True,
        materials={"floor": M(G + "dc_bleached_coral", G + "dc_reef_sand"), "rubble_f": M(G + "dc_coral_rubble"),
                   "silt_f": M(G + "ab_whisper_silt"),
                   "wall": M(G + "dc_ledge_rock"), "black_w": M(G + "dc_black_coral"),
                   "lava": M(BD.dim("sky/ground/sk_lake_deep", 0.3))},
        floor_keys=["floor", "rubble_f", "silt_f"], wall_keys=["wall", "black_w"],
        floors={"rubble_f": _rooms(F, ["The Wreck Ledge", "The Drowned Ledge"], -1),
                "silt_f": _rooms(F, ["The Bottom of the Wall"], 0)},
        walls={"black_w": _rooms(F, ["The Last Ledge", "The Bottom of the Wall"], 6)},
        pools=[], cfg=_cfg((0.4, 0.55, 0.6), (170, 200, 210)),
    )


def spec_floor():
    """The naga's: their paving, the coral they've grown, the glowing silt they've lit their way with."""
    F = S.FLOOR_
    return dict(
        build="build_floor_baked", seed=933, slug="sunless_floor", lava=True, no_smoothing=True,
        materials={"floor": M(G + "dc_court_silt", G + "ab_glow_silt"), "pave_f": M(G + "dc_old_paving"),
                   "path_f": M(G + "dc_causeway"),
                   "wall": M(G + "dc_black_coral"), "reef_w": M(G + "ab_glow_coral_rock"),
                   "lava": M(UD + "lumen_deep")},
        floor_keys=["floor", "pave_f", "path_f"], wall_keys=["wall", "reef_w"],
        floors={"pave_f": _rooms(F, ["The Temple of the Wrong God", "The Summoning Chamber"], -1)
                + [(80, 60, 36, 7)],
                "path_f": [(80, 22, 3, 22)]},
        walls={"reef_w": _rooms(F, ["The Seabed", "The Temple of the Wrong God"], 6)},
        pools=[], cfg=_cfg((0.45, 0.75, 0.7), (150, 220, 210), ao=0.45, depth=0.86),
    )


def spec_hush():
    """His: bare trench rock, nothing that glows and nothing alive (the vent ash has crabs in it, so it's out). The
    glowing silt is only at the door, the last of it, where the naga's light gives out."""
    F = S.HUSH
    return dict(
        build="build_hush_baked", seed=934, slug="sunless_hush", lava=True, no_smoothing=True,
        materials={"floor": M(G + "ab_trench_rock"), "ash_f": M(G + "ab_trench_rock"),
                   "door_f": M(G + "ab_whisper_silt", G + "ab_trench_rock"),
                   "wall": M(G + "ab_trench_rock"),
                   "lava": M(BD.dim("sky/ground/sk_lake_deep", 0.14))},
        floor_keys=["floor", "ash_f", "door_f"], wall_keys=["wall"],
        floors={"door_f": [(75, 14, 22, 8)], "ash_f": _rooms(F, ["The Hush"], -4)},
        walls={},
        pools=[], cfg=_cfg((0.2, 0.22, 0.3), (80, 85, 110), ao=0.75, depth=0.97),
    )


class _Shim:
    pass


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("rim", "descent", "floor", "hush")]
    for key, fn, floor in (("rim", spec_rim, S.RIM), ("descent", spec_descent, S.DESCENT),
                           ("floor", spec_floor, S.FLOOR_), ("hush", spec_hush, S.HUSH)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        shim = _Shim()
        shim.BAKED = S.BAKED[floor]
        setattr(shim, spec["build"], getattr(S, spec["build"]))
        BD.C = shim
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
