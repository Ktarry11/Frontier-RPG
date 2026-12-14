"""
Bake the Underforge's four hand-built maps (tools/handbuilt_underforge.py).

    PYTHONPATH=. python3 tools/bake_underforge.py [breach watch foundry heart] [--preview DIR]

Each map gets its own ground, drawn from what the place is:
  THE BREACH        broken quartz granite and fallen seal rubble round the drop; the drop itself is void, darker than
                    anything round it
  THE THANES' WATCH Kharad temple slabs in the hall, the rune slate in the Skald's Ring, quartz granite in the yard;
                    citadel walls, and carved relief walls round the Ring and the gatehouse
  THE FOUNDRY       forge floor and riveted plate, rails down the assembly line, slag in the gallery; foundry pipe and
                    vent brick walls; the pour is molten crystal
  THE STORM HEART   Ilvane's forge floor, then engine plate, then the lightning-cracked ring of the Cradle; storm walls;
                    the pits are open storm
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_underforge as U

SG = "sky/ground/"
G = "underforge/ground/"


def _ell(shape, pad=0):
    k = shape[0]
    if k == "rect":
        _k, x0, y0, x1, y1 = shape[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    if k in ("oval",):
        return [(shape[1], shape[2], shape[3] + pad, shape[4] + pad)]
    if k == "ring":
        return [(shape[1], shape[2], shape[3] + pad, shape[3] + pad)]
    if k == "bays":
        _k, x0, x1, ys, h = shape
        return [((x0 + x1) / 2, y + h / 2, (x1 - x0) / 2 + pad, h / 2 + pad) for y in ys]
    raise ValueError(k)


def _rooms(floor, names, pad=0):
    return [e for n in names for e in _ell(U.SPEC[floor]["rooms"][n], pad)]


def _cfg(lip_col, foam, ao=0.5, depth=0.88, glows=(), deep_dark=0.55):
    return dict(ao=ao, depth=depth, lip=14, lip_col=lip_col, deep_dark=deep_dark, foam_col=foam, glows=list(glows))


def spec_breach():
    F = U.BREACH
    return dict(
        build="build_breach_baked", seed=961, slug="uf_breach", lava=True, no_smoothing=True,
        materials={"floor": M(G + "uf_breach_grit", G + "uf_seal_cracked"), "seal_f": M(G + "uf_seal_cracked"),
                   "shard_f": M(G + "uf_seal_shards", G + "uf_fallen_masonry"),
                   "stair_f": M(G + "uf_hall_slabs_worn"),
                   "wall": M(G + "uf_breach_rock"), "rubble_w": M(G + "uf_rubble_wall"),
                   "lava": M(BD.dim(G + "uf_breach_void", 0.4))},
        floor_keys=["floor", "seal_f", "shard_f", "stair_f"], wall_keys=["wall", "rubble_w"],
        floors={"seal_f": [(60, 50, 27, 25)], "shard_f": [(60, 50, 21, 19)],
                "stair_f": _rooms(F, ["The Seal Stair", "The Kharad Stair"], -1)},
        walls={"rubble_w": [(60, 50, 40, 38)]},
        pools=[], cfg=_cfg((0.12, 0.16, 0.3), (40, 55, 100), ao=0.6, depth=0.9, deep_dark=0.92,
                            glows=[("d_lava", (50, 80, 190), 1.2, 0.22)]),
    )


def spec_watch():
    F = U.WATCH
    return dict(
        build="build_watch_baked", seed=962, slug="uf_watch", lava=False, no_smoothing=True,
        materials={"floor": M(G + "uf_hall_slabs", G + "uf_hall_slabs_worn"), "rune_f": M(G + "uf_hall_runes"),
                   "rush_f": M(G + "uf_hall_rushes"), "yard_f": M(G + "uf_yard_setts"),
                   "wall": M(G + "uf_hall_wall"), "carved_w": M(G + "uf_hall_wall_carved"),
                   "timber_w": M(G + "uf_timber_wall"),
                   "lava": M(G + "uf_breach_void")},
        floor_keys=["floor", "rune_f", "rush_f", "yard_f"], wall_keys=["wall", "carved_w", "timber_w"],
        floors={"rune_f": [(50, 20, 15, 13), (50, 128, 9, 8)],
                "rush_f": _rooms(F, ["The West Alcoves", "The East Alcoves"], 0),
                "yard_f": _rooms(F, ["The Gate Yard"], 0)},
        walls={"carved_w": _rooms(F, ["The Skald's Ring", "The Gatehouse"], 5),
               "timber_w": _rooms(F, ["The West Alcoves", "The East Alcoves"], 4)},
        pools=[], cfg=_cfg((0.5, 0.55, 0.65), (150, 160, 180), ao=0.5, depth=0.86),
    )


def spec_foundry():
    F = U.FOUNDRY
    return dict(
        build="build_foundry_baked", seed=963, slug="uf_foundry", lava=True, no_smoothing=True,
        materials={"floor": M(G + "uf_forge_plates", G + "uf_soot_stone"), "grate_f": M(G + "uf_forge_grate"),
                   "slag_f": M(G + "uf_slag_floor"), "graft_f": M(G + "uf_grafted_floor"),
                   "tile_f": M(G + "uf_crucible_tiles"),
                   "wall": M(G + "uf_foundry_pipes"), "brick_w": M(G + "uf_foundry_brick"),
                   "crystal_w": M(G + "uf_crystal_wall"),
                   "lava": M(G + "uf_molten_crystal", G + "uf_molten_crust")},
        floor_keys=["floor", "grate_f", "slag_f", "graft_f", "tile_f"], wall_keys=["wall", "brick_w", "crystal_w"],
        floors={"grate_f": [(78, 56, 46, 2), (78, 64, 46, 2)], "slag_f": _rooms(F, ["The Assembly Line"], -3),
                "graft_f": _rooms(F, ["The Smiths' Gallery"], -2), "tile_f": [(146, 60, 18, 16)]},
        walls={"brick_w": _rooms(F, ["The Crucible Pit", "The Hammer Floor"], 6),
               "crystal_w": _rooms(F, ["The Smiths' Gallery"], 6)},
        pools=[], cfg=_cfg((1.0, 0.55, 0.2), (255, 170, 80), ao=0.45, depth=0.84,
                            glows=[("d_lava", (255, 120, 40), 2.6, 0.55)]),
    )


def spec_heart():
    F = U.HEART
    return dict(
        build="build_heart_baked", seed=964, slug="uf_heart", lava=True, no_smoothing=True,
        materials={"floor": M(G + "uf_engine_plates", G + "uf_storm_scorch"), "scorch_f": M(G + "uf_storm_scorch"),
                   "vein_f": M(G + "uf_conduit_stone"), "forge_f": M(G + "uf_hot_iron", G + "uf_engine_plates"),
                   "wall": M(G + "uf_storm_wall"), "deep_w": M(G + "uf_deep_rock"),
                   "lava": M(G + "uf_storm_void", G + "uf_storm_void_deep")},
        floor_keys=["floor", "scorch_f", "vein_f", "forge_f"], wall_keys=["wall", "deep_w"],
        floors={"forge_f": [(70, 30, 10, 8)], "vein_f": [(70, 77, 5, 20), (57, 74, 11, 3), (83, 82, 11, 3)],
                "scorch_f": [(70, 128, 36, 36)]},
        walls={"deep_w": _rooms(F, ["Ilvane's Forge"], 6)},
        pools=[], cfg=_cfg((0.45, 0.6, 1.0), (140, 170, 255), ao=0.5, depth=0.88,
                            glows=[("d_lava", (110, 120, 255), 1.6, 0.25)], deep_dark=0.75),
    )


class _Shim:
    pass


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    only = [a for a in sys.argv[1:] if a in ("breach", "watch", "foundry", "heart")]
    for key, fn, floor in (("breach", spec_breach, U.BREACH), ("watch", spec_watch, U.WATCH),
                           ("foundry", spec_foundry, U.FOUNDRY), ("heart", spec_heart, U.HEART)):
        if only and key not in only:
            continue
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        shim = _Shim()
        shim.BAKED = U.BAKED[floor]
        setattr(shim, spec["build"], getattr(U, spec["build"]))
        BD.C = shim
        BD.bake_spec(spec["slug"], preview=(f"{pv}/{spec['slug']}.png" if pv else None))
