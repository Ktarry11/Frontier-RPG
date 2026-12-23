"""
Bake Hillsbrad's: Durnholde Keep and Dun Garok. Since the rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's, and each has a baker of its own as well.

    PYTHONPATH=. python3 tools/bake_hillsbrad_caves.py [slug ...] [--preview DIR]
"""
import sys

from tools.handbuilt_dun_garok import KIT as DUN_GAROK
from tools.handbuilt_durnholde import KIT as DURNHOLDE

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    kits = (DUN_GAROK, DURNHOLDE)
    known = {p["slug"] for kit in kits for p in kit.plans.values()}
    want = [a for a in sys.argv[1:] if a in known]
    for kit in kits:
        for n, p in kit.plans.items():
            if not want or p["slug"] in want:
                kit.bake(n, pv)
