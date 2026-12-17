#!/usr/bin/env python3
"""
The Drydock Reach's quests (40-47): the March road in, Ribhold, the Felling and the Hollow Bole, the Long Slips, the
Breakers' Yard and the Ballast Hold, the Foundry and the Slag Run, the Admiralty Academy and the Great Slip. Idempotent.

    PYTHONPATH=. python3 tools/build_drydock_reach_quests.py

The text and the people are in tools/drydock_reach_quests.py; the brief is the project doc claude/caelora_24_48_brief.md.
Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals
at call time, so this points them at the Reach and runs it. Writes data/quests/drydock_reach.json, the quest drops and
the reputation by giver (the Aetherians pay the Aetherians; the Earthborn pay nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import drydock_reach_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/drydock_reach.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in SQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "ddx_"
B.ITEM_PREFIX = "ddg_"
B.MAPS = {
    SQ.DR: ("tools.handbuilt_caelora_drydock_reach", "START", ("The Drydock Reach",)),
    SQ.TOWN: ("tools.handbuilt_caelora_ribhold", "START", None),              # the town: reachability only
    SQ.BOLE: (None, None, ("The Drydock Reach", "The Hollow Bole")),
    SQ.HOLD: (None, None, ("The Drydock Reach", "The Ballast Hold")),
    SQ.SLAG: (None, None, ("The Drydock Reach", "The Slag Run")),
}
B.CAVES = {SQ.BOLE, SQ.HOLD, SQ.SLAG}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
