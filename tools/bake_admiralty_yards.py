"""
Bake the Admiralty Yards, both wings (tools/handbuilt_admiralty_slipways.py and tools/handbuilt_admiralty_flagship.py). Since the
rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's.

    PYTHONPATH=. python3 tools/bake_admiralty_yards.py [admiralty_slipways admiralty_flagship] [--preview DIR]
"""
import sys

from tools.handbuilt_admiralty_flagship import KIT as FLAGSHIP
from tools.handbuilt_admiralty_slipways import KIT as SLIPWAYS

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    for kit in (SLIPWAYS, FLAGSHIP):
        for n, p in kit.plans.items():
            if p["slug"] in sys.argv[1:] or not any(a.startswith("admiralty") for a in sys.argv[1:]):
                kit.bake(n, pv)
