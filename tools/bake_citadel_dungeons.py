"""
Bake the Citadel of Ascent's two dungeons (tools/handbuilt_gravity_foundry.py and tools/handbuilt_ascendant_spire.py). Since the
rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's.

    PYTHONPATH=. python3 tools/bake_citadel_dungeons.py [slug ...] [--preview DIR]
"""
import sys

from tools.handbuilt_ascendant_spire import KIT as SPIRE
from tools.handbuilt_gravity_foundry import KIT as FOUNDRY

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    known = {p["slug"] for kit in (FOUNDRY, SPIRE) for p in kit.plans.values()}
    want = [a for a in sys.argv[1:] if a in known]
    for kit in (FOUNDRY, SPIRE):
        for n, p in kit.plans.items():
            if not want or p["slug"] in want:
                kit.bake(n, pv)
