"""
Bake storm_well: tools/bake_worldtree_caves.py does it since the rebuild of 22 Dec 2026, and this is the old way to ask.

    PYTHONPATH=. python3 tools/bake_storm_well.py
"""
from tools.handbuilt_worldtree_caves import BAKED, KIT, SLUG

if __name__ == "__main__":
    for name, slug in SLUG.items():
        if slug in ('storm_well',):
            KIT.bake(name)
