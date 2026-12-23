"""
Bake the Stormbelt's two caves (tools/handbuilt_stormbelt_caves.py). The Thunderwell has its own: tools/bake_thunderwell.py. Since the
rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's.

    PYTHONPATH=. python3 tools/bake_caelora_stormbelt_caves.py [slug] [--preview DIR]
"""
import sys

from tools import handbuilt_caelora_stormbelt_caves as CC

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in CC.KIT.plans.values()}]
    for n, p in CC.KIT.plans.items():
        if not want or p["slug"] in want:
            CC.KIT.bake(n, pv)
