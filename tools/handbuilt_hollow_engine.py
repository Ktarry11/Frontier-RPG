"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.ENGINE]
globals().update(C.hand_on(C.ENGINE, {_P["door"]: "The Fading Firmament"}))


def build_hollow_engine_baked():
    return C.build(C.ENGINE)


def generate_hollow_engine():
    return C.generate(C.ENGINE)
