"""
Bake The Scarlet Monastery's grounds and four wings (tools/handbuilt_scarlet_monastery.py). Since the rebuild of 22 Dec 2026 the painting is
tools/cave_kit.py's, and this is the short way to run it.

    PYTHONPATH=. python3 tools/bake_scarlet_monastery.py [grounds graveyard library armory cathedral] [--preview DIR]
"""
import sys

from tools.handbuilt_scarlet_monastery import KIT



def bake_grounds(pv=None):
    """The close: a lawn, a burial ground, and the Cathedral's window lying across the grass in colours."""
    from tools import bake_durotar_caves as BD
    from tools import handbuilt_scarlet_monastery as SM
    from tools.bake_durotar_caves import M, dim, tint
    L, T = "durotar_caves/materials/", "tirisfal/materials/"
    G = T + "tf_withered_meadow"

    class C:
        BAKED = SM.BAKED[SM.GROUNDS]
        build_grounds_baked = staticmethod(SM.build_grounds_baked)
    BD.C = C
    BD.SPECS = {"grounds": dict(
        build="build_grounds_baked", seed=811, slug="sm_grounds", wall_tile="wall", no_smoothing=True,
        materials={"lawn": M(dim(G, 0.72)), "earth": M(dim(T + "tf_graveyard_earth", 0.80)), "walk": M(dim(T + "tf_grave_gravel", 0.80)), "steps": M(L + "pl_hearthglen_cobble_sl"), "lead": M(dim(G, 0.34)),
                   "red": M(tint(G, (2.0, .55, .50), "sm_red")), "blue": M(tint(G, (.55, .90, 2.1), "sm_blue")), "gold": M(tint(G, (2.2, 1.65, .60), "sm_gold")), "green": M(tint(G, (.55, 1.65, .85), "sm_green")),
                   "who": M(tint(G, (2.3, 2.2, 2.0), "sm_white")), "wall": M(L + "sp_keep_wall_dim60")},
        floor_keys=["lawn", "earth", "walk", "steps", "lead", "red", "blue", "gold", "green", "who"], wall_keys=["wall"], floors={}, walls={}, pools=[],
        floor_shapes={"earth": SM.EARTH, "walk": SM.WALKS, "steps": SM.STEPS, "lead": SM.WINDOW, **SM.PANES, "who": SM._who},
        glow_floors=("red", "blue", "gold", "green", "who"),
        cfg=dict(ao=0.42, depth=0.90, lip=12, lip_col=(0.62, 0.55, 0.50), deep_dark=0.52, foam_col=(180, 170, 160),
                 glows=[("d_red", (90, 14, 12), 1.0, .5), ("d_blue", (14, 34, 95), 1.0, .5), ("d_gold", (90, 62, 14), 1.0, .5), ("d_green", (14, 70, 30), 1.0, .5), ("d_who", (70, 66, 56), 1.4, .6)]))}
    BD.bake_spec("grounds", pv)


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in KIT.plans.values()}]
    if not want or "grounds" in sys.argv:
        bake_grounds(pv)
    if want == [] and "grounds" in sys.argv:
        sys.exit(0)
    for n, p in KIT.plans.items():
        if not want or p["slug"] in want:
            KIT.bake(n, pv)
