"""
Bake the Ashenvale dungeon paintings (Moonwell Hollow, Howling Barrows, the Timbermaw tunnel) from the real Ashenvale
materials in assets/tiles/ashenvale/materials (av_*.png, 256px seamless), through the Durotar cave baker.

    PYTHONPATH=. python3 tools/bake_ashenvale_dungeons.py [moonwell_hollow|howling_barrows|timbermaw_tunnel ...] [--preview DIR]
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim

AV = "ashenvale/materials/av_"


def _a(name):
    return AV + name


def spec_moonwell():
    from tools import handbuilt_moonwell_hollow as MH
    R = MH.ROOMS
    return dict(
        build="build_moonwell_baked", seed=311, slug="moonwell_hollow",
        materials={
            "floor": M(_a("root_earth"), _a("forest_floor")),
            "fern": M(_a("fern_floor")),
            "cobble": M(_a("mossy_cobble")),
            "rim": M(_a("moon_rim")),
            "water_s": M(_a("moon_water")),
            "water_d": M(_a("moon_water")),
            "wall": M(_a("rock_wall")),
            "roots": M(_a("corrupt_root_wall")),
            "cliff": M(_a("cliff_b")),
        },
        floor_keys=["floor", "fern", "cobble", "rim"],
        wall_keys=["wall", "roots", "cliff"],
        floors={
            "fern": [(R["grotto"][0], R["grotto"][1] + 1, 24, 11), (R["lantern"][0], R["lantern"][1], 8, 6),
                     (R["alcove"][0], R["alcove"][1], 8, 6)],
            "cobble": [(R["sanctum"][0], R["sanctum"][1] - 2, 30, 13)],
            "rim": [(R["sanctum"][0], R["sanctum"][1] + 3, 13, 8)],
        },
        walls={
            "roots": [(R["sanctum"][0], R["sanctum"][1] - 6, 30, 12), (R["alcove"][0], R["alcove"][1], 10, 8)],
            "cliff": [(R["grotto"][0], R["grotto"][1] + 8, 24, 8)],
        },
        pools=[MH.MH_POOLS],
        cfg=dict(ao=0.44, depth=0.80, lip=22, lip_col=(0.55, 0.78, 0.95), deep_dark=0.18,
                 foam_col=(200, 225, 255), glows=[]),
    )


def spec_timbermaw():
    """The Timbermaw Tunnel (17 Nov 2026): Moonwell Hollow's root earth and rock, with ferns at the spring."""
    from tools import handbuilt_timbermaw_tunnel as TT
    R = TT.ROOMS
    return dict(
        build="build_timbermaw_baked", seed=517, slug="timbermaw_tunnel",
        materials={
            "floor": M(_a("root_earth"), _a("forest_floor")),
            "fern": M(_a("fern_floor")),
            "water_s": M(_a("lake_shallow")),
            "water_d": M(_a("lake_shallow")),
            "wall": M(_a("rock_wall")),
            "cliff": M(_a("cliff_b")),
        },
        floor_keys=["floor", "fern"],
        wall_keys=["wall", "cliff"],
        floors={"fern": [(R["spring"][0], R["spring"][1], 9, 7), (R["elders"][0], R["elders"][1] + 2, 12, 6)]},
        walls={"cliff": [(R["mouth"][0], R["mouth"][1] + 4, 14, 6)]},
        pools=[TT.POOLS],
        cfg=dict(ao=0.44, depth=0.80, lip=20, lip_col=(0.55, 0.78, 0.95), deep_dark=0.2,
                 foam_col=(200, 225, 255), glows=[]),
    )


def spec_barrows():
    from tools import handbuilt_howling_barrows as HB
    R = HB.ROOMS
    return dict(
        build="build_barrows_baked", seed=412, slug="howling_barrows",
        materials={
            "floor": M(_a("barrows_floor")),
            "bone": M(_a("bone_hall_floor")),
            "wall": M(_a("barrows_wall")),
            "ossuary": M(_a("bone_hall_wall")),
            "cliff": M(_a("cliff_a")),
            "water_s": M(_a("barrows_floor")),
            "water_d": M(_a("barrows_floor")),
        },
        floor_keys=["floor", "bone"],
        wall_keys=["wall", "ossuary", "cliff"],
        floors={
            "bone": [(R["west"][0], R["west"][1], 10, 8), (R["east"][0], R["east"][1], 10, 8),
                     (R["hall"][0], R["hall"][1] - 1, 19, 10)],
        },
        walls={
            "ossuary": [(R["west"][0], R["west"][1], 13, 11), (R["east"][0], R["east"][1], 13, 11),
                        (R["gallery"][0], R["gallery"][1], 14, 9)],
            "cliff": [(R["gate"][0], R["gate"][1], 13, 8), (R["alcove_w"][0], R["alcove_w"][1], 8, 6)],
        },
        pools=[],
        cfg=dict(ao=0.50, depth=0.78, lip=18, lip_col=(0.70, 0.86, 1.0), deep_dark=0.2,
                 foam_col=(220, 235, 255), glows=[]),
    )


CS = "caves/seamless/"


class _C:
    BAKED = "assets/tiles/{}/baked"

    @staticmethod
    def build_moonwell_baked():
        from tools import handbuilt_moonwell_hollow as MH
        return MH.build_moonwell_baked()

    @staticmethod
    def build_timbermaw_baked():
        from tools import handbuilt_timbermaw_tunnel as TT
        return TT.build_tunnel_baked()

    @staticmethod
    def build_barrows_baked():
        from tools import handbuilt_howling_barrows as HB
        return HB.build_barrows_baked()

    @staticmethod
    def pool_fields(pools, gx, gy):
        from tools.handbuilt_vot_caves import pool_fields
        return pool_fields(pools, gx, gy)


BD.C = _C
SPEC_FNS = {"moonwell_hollow": spec_moonwell, "howling_barrows": spec_barrows,
            "timbermaw_tunnel": spec_timbermaw}
if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    if pv in args:
        args.remove(pv)
    for k in (args or list(SPEC_FNS)):
        BD.SPECS[k] = SPEC_FNS[k]()
        BD.bake_spec(k, pv)
