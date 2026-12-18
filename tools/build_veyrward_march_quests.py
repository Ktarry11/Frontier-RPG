#!/usr/bin/env python3
"""
The Veyrward March's quests (36-41): the roads in, Wardenrise, the North Bastion, the Trenches, the Fallen Bastion,
the Talon Camps, the Roost Spires and the three caves. Idempotent.

    PYTHONPATH=. python3 tools/build_veyrward_march_quests.py

The text and the people are in tools/veyrward_march_quests.py; the brief is the project doc claude/caelora_24_48_brief.md.
Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals
at call time, so this points them at the March and runs it. Writes data/quests/veyrward_march.json, the quest drops
and the reputation by giver (the Aetherians pay the Aetherians; the Earthborn and the Veyr pay nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import veyrward_march_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/veyrward_march.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in SQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "vmx_"
B.ITEM_PREFIX = "vmg_"
B.MAPS = {
    SQ.VM: ("tools.handbuilt_caelora_veyrward_march", "START", ("The Veyrward March",)),
    SQ.TOWN: ("tools.handbuilt_caelora_wardenrise", "START", None),           # the fortress: reachability only
    SQ.SALLY: (None, None, ("The Veyrward March", "The Sallyports")),
    SQ.CROFT: (None, None, ("The Veyrward March", "The Bastion Undercroft")),
    SQ.NEST: (None, None, ("The Veyrward March", "The Hollow Nest")),
    SQ.KEEP: (None, None, ("The Veyrward March", "The Sundered Bastion: The Keep")),          # 17 Dec 2026
    SQ.FOOTINGS: (None, None, ("The Veyrward March", "The Sundered Bastion: The Footings")),
}
B.CAVES = {SQ.SALLY, SQ.CROFT, SQ.NEST, SQ.KEEP, SQ.FOOTINGS}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
