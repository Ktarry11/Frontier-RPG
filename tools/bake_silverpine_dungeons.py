"""
Bake Silverpine's: Widow's Lair, Ambermill Tower, Shadowpine Altar and Shadowfang Keep. Since the rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's, and each has a baker of its own as well.

    PYTHONPATH=. python3 tools/bake_silverpine_dungeons.py [slug ...] [--preview DIR]
"""
import sys

from tools.handbuilt_ambermill_tower import KIT as AMBERMILL
from tools.handbuilt_shadowfang_keep import KIT as SHADOWFANG
from tools.handbuilt_shadowpine_altar import KIT as SHADOWPINE
from tools.handbuilt_widows_lair import KIT as WIDOWS

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    kits = (AMBERMILL, SHADOWFANG, SHADOWPINE, WIDOWS)
    known = {p["slug"] for kit in kits for p in kit.plans.values()}
    want = [a for a in sys.argv[1:] if a in known]
    for kit in kits:
        for n, p in kit.plans.items():
            if not want or p["slug"] in want:
                kit.bake(n, pv)
