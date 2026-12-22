"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.WELL]
globals().update(C.hand_on(C.WELL, {_P["door"]: "The Golem Vault"}))


def build_storm_well_baked():
    return C.build(C.WELL)


def generate_storm_well():
    return C.generate(C.WELL)
