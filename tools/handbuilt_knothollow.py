"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.KNOT]
globals().update(C.hand_on(C.KNOT, {_P["door"]: "The Lower Boughs"}))


def build_knothollow_baked():
    return C.build(C.KNOT)


def generate_knothollow():
    return C.generate(C.KNOT)
