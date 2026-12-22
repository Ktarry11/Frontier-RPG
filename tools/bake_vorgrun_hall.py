"""
Bake Vorgrun Hall's two wings (tools/handbuilt_vorgrun_upper.py, tools/handbuilt_vorgrun_deep.py), off their plans (tools/cave_kit.py).

    PYTHONPATH=. python3 tools/bake_vorgrun_hall.py [upper deep] [--preview DIR]
"""
import sys

from tools import handbuilt_vorgrun_deep as VD
from tools import handbuilt_vorgrun_upper as VU

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in ("upper", "deep")] or ["upper", "deep"]
    for key, m in (("upper", VU), ("deep", VD)):
        if key in want:
            m.KIT.bake(m.NAME, pv)
