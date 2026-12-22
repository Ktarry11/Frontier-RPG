"""
Bake golem_vault: tools/bake_worldtree_caves.py does it since the rebuild of 22 Dec 2026, and this is the old way to ask.

    PYTHONPATH=. python3 tools/bake_golem_vault.py
"""
from tools.handbuilt_worldtree_caves import BAKED, KIT, SLUG

if __name__ == "__main__":
    for name, slug in SLUG.items():
        if slug in ('golem_vault',):
            KIT.bake(name)
