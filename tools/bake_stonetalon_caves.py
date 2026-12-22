"""
Bake Stonetalon's one dungeon, the Eldest Sequoia (tools/handbuilt_eldest_sequoia.py). The trunk's painted off its plan (tools/cave_kit.py); the
crown isn't a cave (no walls, open air off every branch: Kyle, 15 Nov 2026) and has its own baker, tools/bake_eldest_crown.py. The Ashvent and
Windshear Mine have their own too.

    PYTHONPATH=. python3 tools/bake_stonetalon_caves.py [trunk crown] [--preview DIR]
"""
import sys

from tools.handbuilt_eldest_sequoia import KIT, TRUNK

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in ("trunk", "crown")] or ["trunk", "crown"]
    if "trunk" in want:
        KIT.bake(TRUNK, pv)
    if "crown" in want:
        from tools.bake_eldest_crown import bake
        bake()
