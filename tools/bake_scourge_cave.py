"""Bake the Scourge Cave (tools/handbuilt_last_caves.py). The other seven bake the same way: tools/bake_last_caves.py.

    PYTHONPATH=. python3 tools/bake_scourge_cave.py
"""
from tools.handbuilt_last_caves import KIT, SCOURGE

if __name__ == "__main__":
    KIT.bake(SCOURGE)
