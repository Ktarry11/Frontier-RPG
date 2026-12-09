"""
Bake the Black Ordu's two floors (tools/handbuilt_black_ordu.py).

    PYTHONPATH=. python3 tools/bake_black_ordu.py [ordu kiln] [--preview DIR]

Painted from what the game already has (Kyle: "use old tiles / props"):
  THE BLACK ORDU        the Aspen's charred ground and ash for the hollow, Stonetalon's ash plain trodden through the camp,
                        Stratholme's charred planking under the Khan's great ger; Stonetalon's basalt cliffs for the
                        hollow's walls
  THE KILN BELOW        Ragefire's ash and basalt floors, obsidian in the brood cells and the Bargain Hall, the lava
                        Ragefire uses in the kiln; obsidian and lava-lit walls
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_black_ordu as O

ASP = "aspen/materials/asp_"
ST = "stonetalon/materials/st_"
CS = "caves/seamless/"
DC = "durotar_caves/materials/"


def _room(floor, name, pad=2):
    spec = O.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec_ordu():
    F = O.ORDU
    return dict(
        build="build_ordu_baked", seed=811, slug="black_ordu", lava=False,
        materials={"floor": M(ASP + "char_ground", "ashenvale/materials/av_scorched"), "trod_f": M("tirisfal/materials/tf_ash_ground"),
                   "plank_f": M(DC + "strat_charred_wood_dgsl"),
                   "wall": M(dim(ST + "basalt_cliff", 0.8)), "rim_w": M(ST + "basalt"),
                   "lava": M("tirisfal/materials/tf_ash_ground")},
        floor_keys=["floor", "trod_f", "plank_f"],
        wall_keys=["wall", "rim_w"],
        floors={"trod_f": _room(F, "The Ash Gate", 0) + _room(F, "The Archery Field", 0)
                + _room(F, "The Shaman's Ring", -2) + _room(F, "The Horse Lines", -3),
                "plank_f": _room(F, "The Khan's Great Ger", -6)},
        walls={"rim_w": _room(F, "The Khan's Great Ger", 6) + _room(F, "The Eagle Mews", 5)},
        pools=[],
        cfg=dict(ao=0.42, depth=0.84, lip=16, lip_col=(0.5, 0.45, 0.4), deep_dark=0.36,
                 foam_col=(180, 170, 160), glows=[]),
    )


def spec_kiln():
    F = O.KILN
    return dict(
        build="build_kiln_baked", seed=812, slug="kiln_below", lava=True,
        materials={"floor": M(CS + "rf_ash_floor_a", CS + "rf_basalt_floor_a"), "obs_f": M(ST + "obsidian"),
                   "lava": M(CS + "rf_lava_floor_a"),
                   "wall": M(CS + "rf_obsidian_wall_a"), "lava_w": M(CS + "rf_lava_wall_a")},
        floor_keys=["floor", "obs_f"],
        wall_keys=["wall", "lava_w"],
        floors={"obs_f": _room(F, "The Brood Cells", -1) + _room(F, "The Bargain Hall", -3)},
        walls={"lava_w": _room(F, "The Remaking Kiln", 5) + _room(F, "The Bargain Hall", 6)},
        pools=[],
        cfg=dict(ao=0.5, depth=0.9, lip=16, lip_col=(0.95, 0.5, 0.2), deep_dark=0.2,
                 foam_col=(255, 170, 80), glows=[("d_lava", (255, 120, 30), 2.4, 0.7)]),
    )


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(O, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("ordu", "kiln")]
    for key, fn, floor in (("ordu", spec_ordu, O.ORDU), ("kiln", spec_kiln, O.KILN)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(spec["build"], O.BAKED[floor])
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
