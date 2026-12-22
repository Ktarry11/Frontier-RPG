"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.SPRING]
globals().update(C.hand_on(C.SPRING, {_P["door"]: "The Hearthdeep"}))


def build_wellspring_baked():
    return C.build(C.SPRING)


def generate_wellspring():
    return C.generate(C.SPRING)
