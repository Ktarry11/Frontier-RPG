#!/usr/bin/env python3
"""
The Shardcut's quests (9-17): the North and South Shardcut, the Cutters' Post, Low Hoist and the two caves. Idempotent.

    PYTHONPATH=. python3 tools/build_shardcut_quests.py

The text and the people are in tools/shardcut_quests.py; the brief is docs/shardcut_brief.md. Every rule is the
Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call time, so
this points them at the Shardcut and runs it. Writes data/quests/shardcut.json, the quest drops and the reputation by
giver (every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import shardcut_quests as LQ  # noqa: E402

B.SQ = LQ
B.OUT = ROOT / "data/quests/shardcut.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in LQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "scx_"
B.ITEM_PREFIX = "scg_"
B.MAPS = {
    LQ.NORTH: ("tools.handbuilt_caelora_shardcut_north", "START", ("The North Shardcut",)),
    LQ.SOUTH: ("tools.handbuilt_caelora_shardcut_south", "START", ("The South Shardcut",)),
    LQ.TOWN: ("tools.handbuilt_caelora_low_hoist", "START", None),          # the camp: reachability only
    LQ.WORKINGS: (None, None, ("The North Shardcut", "The Old Workings")),
    LQ.HEART: (None, None, ("The South Shardcut", "The Seam Heart")),
    LQ.LAPIDARY: (None, None, ("The South Shardcut", "The Lapidary")),
}
B.CAVES = {LQ.WORKINGS, LQ.HEART, LQ.LAPIDARY}

if __name__ == "__main__":
    sys.exit(B.main())
