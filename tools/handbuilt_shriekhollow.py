"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.SHRIEK]
globals().update(C.hand_on(C.SHRIEK, {_P["door"]: "The Middle Boughs"}))


def build_shriekhollow_baked():
    return C.build(C.SHRIEK)


def generate_shriekhollow():
    return C.generate(C.SHRIEK)
