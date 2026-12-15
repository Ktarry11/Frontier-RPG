#!/usr/bin/env python3
"""
The Stonefallen's quests (31-38): the Hollow Stair, Kindlewatch, the Steps, the Rimefields, the Frozen Cloud, the
Chainfall, Vorgrun's doors and the three caves. Idempotent.

    PYTHONPATH=. python3 tools/build_stonefallen_quests.py

The text and the people are in tools/stonefallen_quests.py; the brief is the project doc claude/caelora_24_48_brief.md.
Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals
at call time, so this points them at the Stonefallen and runs it. Writes data/quests/stonefallen.json, the quest drops
and the reputation by giver (the Aetherians pay the Aetherians; the Kharad and the Earthborn pay nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import stonefallen_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/stonefallen.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in SQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "sfx_"
B.ITEM_PREFIX = "sfg_"
B.MAPS = {
    SQ.SF: ("tools.handbuilt_caelora_stonefallen", "START", ("The Stonefallen",)),
    SQ.TOWN: ("tools.handbuilt_caelora_kindlewatch", "START", None),          # the camp: reachability only
    SQ.TOMB: (None, None, ("The Stonefallen", "The Sleeping Tomb")),
    SQ.CELLARS: (None, None, ("The Stonefallen", "The Rime Cellars")),
    SQ.CHAIN: (None, None, ("The Stonefallen", "The Snapped Chain")),
}
B.CAVES = {SQ.TOMB, SQ.CELLARS, SQ.CHAIN}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
