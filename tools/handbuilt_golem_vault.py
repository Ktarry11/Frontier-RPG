"""
The cave's plan, and what's in it, is in tools/handbuilt_worldtree_caves.py since the rebuild of 22 Dec 2026. This hands it on under the
names the rest of the game asks for.
"""
from tools import handbuilt_worldtree_caves as C

_P = C.KIT.plans[C.VAULT]
globals().update(C.hand_on(C.VAULT, {_P["door"]: "The Celestial Expanse", C.DOWN[C.VAULT][0]: "The Storm-Well"}))


def build_golem_vault_baked():
    return C.build(C.VAULT)


def generate_golem_vault():
    return C.generate(C.VAULT)
