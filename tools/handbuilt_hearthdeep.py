"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.HEARTH]
globals().update(C.hand_on(C.HEARTH, {_P["door"]: "The Fading Firmament", C.DOWN[C.HEARTH][0]: "The Wellspring"}))


def build_hearthdeep_baked():
    return C.build(C.HEARTH)


def generate_hearthdeep():
    return C.generate(C.HEARTH)
