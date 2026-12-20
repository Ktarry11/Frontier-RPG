"""
Bake Maraudon's mouth and three wings (tools/handbuilt_maraudon.py).

    PYTHONPATH=. python3 tools/bake_maraudon.py [mouth orange purple inner] [--preview DIR]

  THE MOUTH        grey pebbles and ridge stone, white borax seams (the graft's salt in Maraudon's stone)
  THE WICKED       red and gold badland clay, honey clay in the satyrs' court, spring mud by the orange pool,
  GROTTO           badland cliff walls
  FOULSPORE        violet rubble and lilac moss, ooze mud round the poisoned pools, crystal vault walls, the pools
  CAVERN           violet over fel
  EARTH SONG       mossy limestone, mossy stones in patches, wet limestone round the shore, the lake itself, the princess's seat on
  FALLS            sacred flags, grey cliff walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_maraudon as MR

DS = "desolace/ground/ds_"
CG = "caelora/ground/cs_"


def _sub(floor, name, pad=0):
    x0, y0, w, h = MR.scaled(floor)["subzones"][name]
    r = min(w, h) / 2 + pad
    return [(x0 + w / 2, y0 + h / 2, w / 2 + pad, h / 2 + pad)] if r > 0 else []


def spec_mouth():
    return dict(
        build="build_mouth_baked", seed=1144, slug=MR.SLUG[MR.MOUTH],
        materials={"floor": M(dim(DS + "grey_pebbles", 0.6), dim(DS + "ridge_stone", 0.58)),
                   "salt_f": M(dim(DS + "borax_crust", 0.56)),
                   "wall": M(dim(DS + "ridge_stone", 0.45))},
        floor_keys=["floor", "salt_f"], wall_keys=["wall"],
        floors={"salt_f": [(36, 46, 6, 3), (60, 34, 5, 3), (48, 28, 4, 2)]},
        walls={}, pools=[],
        cfg=dict(ao=0.46, depth=0.86, lip=12, lip_col=(0.6, 0.56, 0.62), deep_dark=0.3,
                 foam_col=(170, 160, 180), glows=[]),
    )


def spec_orange():
    F = MR.ORANGE
    return dict(
        build="build_orange_baked", seed=1145, slug=MR.SLUG[F],
        materials={"floor": M(dim(DS + "badland_red", 0.56), dim(DS + "badland_gold", 0.56)),
                   "court_f": M(dim("azshara/ground/az_honey_clay", 0.58)),
                   "pool_f": M(dim(DS + "spring_mud", 0.58)),
                   "barrow_f": M(dim(DS + "grey_pebbles", 0.56)),
                   "water_s": M(DS + "spring_water"), "water_d": M(dim(DS + "spring_water", 0.7)),
                   "wall": M(dim(DS + "badland_cliff", 0.48))},
        floor_keys=["floor", "court_f", "pool_f", "barrow_f"], wall_keys=["wall"],
        floors={"court_f": _sub(F, "Vyletongue's Court", -4), "pool_f": _sub(F, "The Orange Pool", -6),
                "barrow_f": _sub(F, "The Khans' Rest", -4) + _sub(F, "Maraudos's Barrow", -3)},
        walls={}, pools=[MR.scaled(F)["pools"]],
        cfg=dict(ao=0.48, depth=0.86, lip=14, lip_col=(0.7, 0.5, 0.3), deep_dark=0.34,
                 foam_col=(220, 190, 140), glows=[]),
    )


def spec_purple():
    F = MR.PURPLE
    return dict(
        build="build_purple_baked", seed=1146, slug=MR.SLUG[F],
        materials={"floor": M(dim(CG + "violet_rubble", 0.56), dim(CG + "lilac_moss", 0.56)),
                   "ooze_f": M(dim("deadwind/ground/dw_ooze_mud", 0.58)),
                   "garden_f": M(dim(CG + "lilac_moss", 0.6)),
                   "water_s": M(CG + "violet_pool"), "water_d": M(dim(DS + "fel_basin", 0.75)),
                   "wall": M(dim(CG + "wall_crystal_vault", 0.42))},
        floor_keys=["floor", "ooze_f", "garden_f"], wall_keys=["wall"],
        floors={"ooze_f": _sub(F, "The Noxious Pools", -4) + _sub(F, "The Foulspore Heart", -6),
                "garden_f": _sub(F, "Veshka's Garden", -4)},
        walls={}, pools=[MR.scaled(F)["pools"]],
        cfg=dict(ao=0.5, depth=0.88, lip=16, lip_col=(0.62, 0.45, 0.75), deep_dark=0.4,
                 foam_col=(200, 160, 230), glows=[]),
    )


def spec_inner():
    F = MR.INNER
    return dict(
        build="build_inner_baked", seed=1147, slug=MR.SLUG[F],
        materials={"floor": M(dim("glittervein/_materials/cen_limestone_moss", 0.56)),
                   "moss_f": M(dim("feralas/ground/fe_moss_stones", 0.56)),
                   "shore_f": M(dim("glittervein/_materials/cen_limestone_wet", 0.58)),
                   "seat_f": M(dim("mulgore/ground/mu_sacred_flags", 0.58)),
                   "camp_f": M(dim(DS + "grey_pebbles", 0.56)),
                   "water_s": M("ashenvale/materials/av_lake_shallow"),
                   "water_d": M("ashenvale/materials/av_lake_deep"),
                   "wall": M(dim(DS + "grey_cliff", 0.46))},
        floor_keys=["floor", "moss_f", "shore_f", "seat_f", "camp_f"], wall_keys=["wall"],
        floors={"moss_f": [(MR._s(x), MR._s(y), rx * MR.SCALE, ry * MR.SCALE)
                           for (x, y, rx, ry) in ((66, 60, 10, 7), (110, 62, 9, 7), (64, 88, 8, 6), (110, 90, 9, 6))],
                "shore_f": [(MR._s(88), MR._s(74), 24 * MR.SCALE, 15 * MR.SCALE)], "seat_f": _sub(F, "The Seat of Theradras", -6),
                "camp_f": _sub(F, "Gizlock's Camp", -4)},
        walls={}, pools=[MR.scaled(F)["pools"]],
        cfg=dict(ao=0.46, depth=0.86, lip=16, lip_col=(0.5, 0.6, 0.55), deep_dark=0.4,
                 foam_col=(190, 220, 210), glows=[]),
    )


SPECS = {"mouth": (MR.MOUTH, spec_mouth), "orange": (MR.ORANGE, spec_orange), "purple": (MR.PURPLE, spec_purple),
         "inner": (MR.INNER, spec_inner)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        floor, fn = SPECS[k]
        spec = fn()
        BD.SPECS = {spec["slug"]: spec}
        BD.C = types.SimpleNamespace(BAKED=MR.BAKED[floor], **{spec["build"]: getattr(MR, spec["build"])})
        BD.bake_spec(spec["slug"], pv)
