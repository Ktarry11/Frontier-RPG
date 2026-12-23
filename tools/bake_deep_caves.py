"""
Bake the last thirteen of the old caves (tools/handbuilt_deep_caves.py). Since the rebuild of 23 Dec 2026 the painting is
tools/cave_kit.py's, and this is the short way to run it.

    PYTHONPATH=. python3 tools/bake_deep_caves.py [howling_barrows moonwell_hollow boulder_lode_mine rotvine_hollow veilfall_cave drowned_shrine drownbell dry_deep undercrust hollow_geode weeping_ice drowning_floor frostward_descent] [--preview DIR]
"""
import sys

from tools.handbuilt_deep_caves import KIT

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in KIT.plans.values()}]
    for n, p in KIT.plans.items():
        if not want or p["slug"] in want:
            KIT.bake(n, pv)
