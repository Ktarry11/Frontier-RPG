"""
Tempest Isle's two dungeons, baked together. Since the rebuild of 22 Dec 2026 each paints itself off its own plan (tools/cave_kit.py).

    PYTHONPATH=. python3 tools/bake_tempest_dungeons.py [--preview DIR]
"""
import sys

from tools.handbuilt_emberdeep import KIT as EMBERDEEP
from tools.handbuilt_khaz_varun import KIT as KHAZ_VARUN

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    for kit in (KHAZ_VARUN, EMBERDEEP):
        for name in kit.plans:
            kit.bake(name, preview=pv)
