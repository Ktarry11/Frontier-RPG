#!/usr/bin/env python3
"""
The Stormbelt's quests (29-33): the Breakwater, Rodhaven, the Glass Fields, the Press Yards, the Drowned Terraces, the
Rod Forest, the Eyewall, the Eye and the two caves. Idempotent.

    PYTHONPATH=. python3 tools/build_stormbelt_quests.py

The text and the people are in tools/stormbelt_quests.py; the brief is the project doc claude/caelora_24_48_brief.md.
Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals
at call time, so this points them at the Stormbelt and runs it. Writes data/quests/stormbelt.json, the quest drops
and the reputation by giver (the Aetherians pay the Aetherians; the Kharad and the Earthborn pay nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import stormbelt_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/stormbelt.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in SQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "sbx_"
B.ITEM_PREFIX = "sbg_"
B.MAPS = {
    SQ.SB: ("tools.handbuilt_caelora_stormbelt", "START", ("The Stormbelt",)),
    SQ.TOWN: ("tools.handbuilt_caelora_rodhaven", "START", None),             # the town: reachability only
    SQ.GLASS: (None, None, ("The Stormbelt", "Strikeglass Hollow")),
    SQ.ADIT: (None, None, ("The Stormbelt", "The Flooded Adit")),
}
B.CAVES = {SQ.GLASS, SQ.ADIT}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
