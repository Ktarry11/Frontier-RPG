"""
Bake the Tilting Fields' three caves (tools/handbuilt_caelora_tilting_fields_caves.py). Since the rebuild of 22 Dec 2026 the painting is
tools/cave_kit.py's, and this is the short way to run it.

    PYTHONPATH=. python3 tools/bake_caelora_tilting_fields_caves.py [seedvault slip_hollow anchor_pit] [--preview DIR]
"""
import sys

from tools.handbuilt_caelora_tilting_fields_caves import KIT

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in KIT.plans.values()}]
    for n, p in KIT.plans.items():
        if not want or p["slug"] in want:
            KIT.bake(n, pv)
