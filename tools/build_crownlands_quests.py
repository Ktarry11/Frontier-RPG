#!/usr/bin/env python3
"""
The Crownlands' quests (18-24): the Sun Road and its islands, Ardenhall and the two caves. Idempotent.

    PYTHONPATH=. python3 tools/build_crownlands_quests.py

The text and the people are in tools/crownlands_quests.py; the brief is docs/crownlands_brief.md. Every rule is the
Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call time, so
this points them at the Shardcut and runs it. Writes data/quests/crownlands.json, the quest drops and the reputation by
giver (every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import crownlands_quests as LQ  # noqa: E402

B.SQ = LQ
B.OUT = ROOT / "data/quests/crownlands.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in LQ.AETHERIAN_GIVERS}
B.FACTION_BY_GIVER.update(getattr(LQ, "ENVOY_FACTIONS", {}))
B.ID_PREFIX = "cwx_"
B.ITEM_PREFIX = "cwg_"
B.MAPS = {
    LQ.CL: ("tools.handbuilt_caelora_crownlands", "START", ("The Crownlands",)),
    LQ.TOWN: ("tools.handbuilt_caelora_ardenhall", "START", None),           # the estate: reachability only
    LQ.GROTTOES: (None, None, ("The Crownlands", "The Folly Grottoes")),
    LQ.VAULTS: (None, None, ("The Crownlands", "The Levy Vaults")),
    LQ.DEEP: (None, None, ("The Crownlands", "The Founders' Deep")),
}
B.CAVES = {LQ.GROTTOES, LQ.VAULTS, LQ.DEEP}

if __name__ == "__main__":
    sys.exit(B.main())
