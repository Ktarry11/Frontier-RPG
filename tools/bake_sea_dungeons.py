"""
Bake the sea's five dungeons (tools/handbuilt_sea_dungeons.py).

    PYTHONPATH=. python3 tools/bake_sea_dungeons.py [drowned_fleet tide_spire coral_throne black_chimneys drowned_lantern]
                                                    [--preview DIR]

Painted from the sea's own ground sheets (assets/tiles/sea/ground, Kyle's ST1, KT1, CT1 and AT1):
  THE DROWNED FLEET     coral rubble and lagoon sand on the floor, Pearlwatch's boardwalk planks through the decks and
                        the cabin, reef rock for the walls
  THE TIDE-SPIRE        kelp-forest silt and hall litter, the coral's old paving in the Spire Heart and the Audience,
                        walls of the kelp's own dark rock with the kelp wall in the outer ring
  THE CORAL THRONE      court silt, the causeway down the avenue, old paving in the Older City and the throne room;
                        ledge rock, with living coral round the royal rooms
  THE BLACK CHIMNEYS    vent ash and basalt, mineral crust round the stacks, Ragefire's lava for the vent-fire; trench
                        rock walls
  THE DROWNED LANTERN   the Oaren's paving in the streets, whisper silt and glow silt; trench rock, and glowing coral
                        rock round the well
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_sea_dungeons as D

G = "sea/ground/"
CS = "caves/seamless/"


def _room(floor, name, pad=2):
    spec = D.FLOOR[floor]["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def _rooms(floor, names, pad=0):
    return [e for n in names for e in _room(floor, n, pad)]


def _cfg(lip_col, foam, ao=0.45, depth=0.86, glows=()):
    return dict(ao=ao, depth=depth, lip=16, lip_col=lip_col, deep_dark=0.3, foam_col=foam, glows=list(glows))


def spec_fleet():
    F = D.FLEET
    return dict(
        build="build", seed=901, slug="drowned_fleet", lava=False,
        materials={"floor": M(G + "sea_coral_rubble", G + "sea_lagoon_sand"), "plank_f": M(G + "pw_boardwalk"),
                   "sand_f": M(G + "sea_lit_sand"),
                   "wall": M(G + "sea_reef_rock"), "rim_w": M(G + "kf_dark_rock"),
                   "lava": M(G + "sea_lagoon_sand")},
        floor_keys=["floor", "plank_f", "sand_f"], wall_keys=["wall", "rim_w"],
        floors={"plank_f": _rooms(F, ["The Gun Deck"], -2),
                "sand_f": _rooms(F, ["The Grave Gate", "The Bow Garden"], -1)},
        walls={"rim_w": _rooms(F, ["The Counting Room", "The Drowned Chapel"], 5)},
        pools=[], cfg=_cfg((0.4, 0.5, 0.45), (170, 200, 190)),
    )


def spec_spire():
    F = D.SPIRE
    return dict(
        build="build", seed=902, slug="tide_spire", lava=False,
        materials={"floor": M(G + "kf_silt", G + "kf_hall_litter"), "pave_f": M(G + "dc_old_paving"),
                   "root_f": M(G + "kf_holdfast_roots"),
                   "wall": M(G + "kf_dark_rock"), "kelp_w": M(G + "kf_kelp_wall"),
                   "lava": M(G + "ab_whisper_silt")},
        floor_keys=["floor", "pave_f", "root_f"], wall_keys=["wall", "kelp_w"],
        floors={"pave_f": _rooms(F, ["The Spire Heart", "The Queen's Hand's Audience", "The Root Gate"], -2),
                "root_f": _rooms(F, ["The Holdfast Hall", "The Brood Pools"], -2)},
        walls={"kelp_w": _rooms(F, ["The Holdfast Hall", "The Barracks Ring", "The Net Loft", "The Brood Pools"], 6)},
        pools=[], cfg=_cfg((0.4, 0.55, 0.35), (170, 200, 150)),
    )


def spec_throne():
    F = D.THRONE
    return dict(
        build="build", seed=903, slug="coral_throne", lava=False,
        materials={"floor": M(G + "dc_court_silt", G + "dc_reef_sand"), "way_f": M(G + "dc_causeway"),
                   "old_f": M(G + "dc_old_paving"),
                   "wall": M(G + "dc_ledge_rock"), "coral_w": M(G + "dc_living_coral"),
                   "lava": M(G + "dc_garden_bed")},
        floor_keys=["floor", "way_f", "old_f"], wall_keys=["wall", "coral_w"],
        floors={"way_f": _rooms(F, ["The Avenue of Coral", "The Gate Hall"], -1),
                "old_f": _rooms(F, ["The Older City", "The Throne Room", "The Prince's Court"], -2)},
        walls={"coral_w": _rooms(F, ["The Throne Room", "The Prince's Court", "The Song Court", "The Pearl Library"],
                                 6)},
        pools=[], cfg=_cfg((0.55, 0.45, 0.4), (200, 180, 160)),
    )


def spec_chimneys():
    F = D.CHIMNEYS
    return dict(
        build="build", seed=904, slug="black_chimneys", lava=True,
        materials={"floor": M(G + "ab_vent_ash", G + "ab_vent_basalt"), "crust_f": M(G + "ab_mineral_crust"),
                   "worm_f": M(G + "ab_tube_worm_bed"),
                   "lava": M(CS + "rf_lava_floor_a"),
                   "wall": M(G + "ab_trench_rock"), "vent_w": M(G + "ab_vent_basalt")},
        floor_keys=["floor", "crust_f", "worm_f"], wall_keys=["wall", "vent_w"],
        floors={"crust_f": _rooms(F, ["The Smoker Stacks", "The Kettle", "The Brood Vents"], -2),
                "worm_f": _rooms(F, ["The Drift", "The Lost Camp"], -2)},
        walls={"vent_w": _rooms(F, ["The Kettle", "The Smoker Stacks", "The Glass Field"], 6)},
        pools=[], cfg=_cfg((0.95, 0.5, 0.2), (255, 170, 80), ao=0.5, depth=0.9,
                           glows=[("d_lava", (255, 120, 30), 2.4, 0.7)]),
    )


def spec_lantern():
    F = D.LANTERN
    return dict(
        build="build", seed=905, slug="drowned_lantern", lava=False,
        materials={"floor": M(G + "ab_oaren_paving", G + "ab_whisper_silt"), "silt_f": M(G + "ab_whisper_silt"),
                   "glow_f": M(G + "ab_glow_silt"),
                   "wall": M(G + "ab_trench_rock"), "glow_w": M(G + "ab_glow_coral_rock"),
                   "lava": M(G + "ab_bone_ooze")},
        floor_keys=["floor", "silt_f", "glow_f"], wall_keys=["wall", "glow_w"],
        floors={"silt_f": _rooms(F, ["The Lamp Streets West", "The Lamp Streets East", "The Lamp Streets North"], -2),
                "glow_f": _rooms(F, ["The Lantern Well", "The Council Steps"], -2)},
        walls={"glow_w": _rooms(F, ["The Lantern Well", "The Inner Ring"], 6)},
        pools=[], cfg=_cfg((0.4, 0.5, 0.6), (160, 190, 220), ao=0.5, depth=0.9),
    )


SPECS = {D.FLEET: spec_fleet, D.SPIRE: spec_spire, D.THRONE: spec_throne, D.CHIMNEYS: spec_chimneys,
         D.LANTERN: spec_lantern}


class _Shim:
    def __init__(self, floor):
        self.BAKED = D.BAKED[floor]
        self.build = D.BUILD[floor]


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in D.SLUG.values()]
    for floor, fn in SPECS.items():
        if only and D.SLUG[floor] not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = _Shim(floor)
        BD.bake_spec(spec["slug"], preview=(pv if pv else None))
