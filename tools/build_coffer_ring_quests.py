#!/usr/bin/env python3
"""
The Coffer Ring's quests (18-22): the open ring, Farbeacon and the two caves. Idempotent.

    PYTHONPATH=. python3 tools/build_coffer_ring_quests.py

The text and the people are in tools/coffer_ring_quests.py; the brief is docs/coffer_ring_brief.md. Every rule is the
Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call time, so
this points them at the Coffer Ring and runs it. Writes data/quests/coffer_ring.json, the quest drops and the reputation by
giver (every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import coffer_ring_quests as LQ  # noqa: E402

B.SQ = LQ
B.OUT = ROOT / "data/quests/coffer_ring.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in LQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "crx_"
B.ITEM_PREFIX = "crg_"
B.MAPS = {
    LQ.CR: ("tools.handbuilt_caelora_coffer_ring", "START", ("The Coffer Ring",)),
    LQ.UNDERHANG: (None, None, ("The Coffer Ring", "The Underhang")),
    LQ.VAULTS: (None, None, ("The Coffer Ring", "The Bonded Vaults")),
}
B.CAVES = {LQ.UNDERHANG, LQ.VAULTS}

if __name__ == "__main__":
    sys.exit(B.main())
