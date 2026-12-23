"""
Bake the caves of Durotar, Deathknell and the Echo Isles (tools/handbuilt_first_caves.py). Since the rebuild of 23 Dec 2026 the painting is
tools/cave_kit.py's, and this is the short way to run it.

    PYTHONPATH=. python3 tools/bake_first_caves.py [bbc dustwind thunder_ridge tiragarde skull_rock drygulch crypt temple_grotto hollow] [--preview DIR]
"""
import sys

from tools.handbuilt_first_caves import KIT

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in KIT.plans.values()}]
    for n, p in KIT.plans.items():
        if not want or p["slug"] in want:
            KIT.bake(n, pv)
