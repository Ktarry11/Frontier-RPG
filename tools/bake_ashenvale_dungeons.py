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


CS = "caves/seamless/"


class _C:
    BAKED = "assets/tiles/{}/baked"

    @staticmethod
    def build_timbermaw_baked():
        from tools import handbuilt_timbermaw_tunnel as TT
        return TT.build_tunnel_baked()

    @staticmethod
    def pool_fields(pools, gx, gy):
        from tools.handbuilt_vot_caves import pool_fields
        return pool_fields(pools, gx, gy)


BD.C = _C
SPEC_FNS = {"timbermaw_tunnel": spec_timbermaw}
if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    if pv in args:
        args.remove(pv)
    for k in (args or list(SPEC_FNS)):
        BD.SPECS[k] = SPEC_FNS[k]()
        BD.bake_spec(k, pv)
