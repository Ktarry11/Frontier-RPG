#!/usr/bin/env python3
"""
The Rootdark's quests (25-31): the two ways down, Lanternhang, the mats, the rock, the three caves and the Marrow Shaft.
Idempotent.

    PYTHONPATH=. python3 tools/build_rootdark_quests.py

The text and the people are in tools/rootdark_quests.py; the brief is the project doc claude/caelora_24_48_brief.md.
Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals
at call time, so this points them at the Rootdark and runs it. Writes data/quests/rootdark.json, the quest drops and
the reputation by giver (every Hangfolk giver pays the Aetherians; Dolores Vega is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import rootdark_quests as RQ  # noqa: E402

B.SQ = RQ
B.OUT = ROOT / "data/quests/rootdark.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in RQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "rdx_"
B.ITEM_PREFIX = "rdg_"
B.MAPS = {
    RQ.RD: ("tools.handbuilt_caelora_rootdark", "START", ("The Rootdark",)),
    RQ.TOWN: ("tools.handbuilt_caelora_lanternhang", "START", None),          # the town: reachability only
    RQ.SPORE: (None, None, ("The Rootdark", "The Spore Gallery")),
    RQ.SOCKET: (None, None, ("The Rootdark", "The Chain Socket")),
    RQ.DEEP: (None, None, ("The Rootdark", "The Wardens' Deep")),
    RQ.SHAFT: (None, None, ("The Rootdark", "The Marrow Shaft")),
}
B.CAVES = {RQ.SPORE, RQ.SOCKET, RQ.DEEP, RQ.SHAFT}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
