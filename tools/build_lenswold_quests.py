#!/usr/bin/env python3
"""
The Lenswold's quests (15-23): the open slope, Lowstair, the two caves and the Meridian Athenaeum. Idempotent.

    PYTHONPATH=. python3 tools/build_lenswold_quests.py

The text and the people are in tools/lenswold_quests.py; the brief is docs/lenswold_brief.md. Every rule is the
Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call time, so
this points them at the Lenswold and runs it. Writes data/quests/lenswold.json, the quest drops and the reputation by
giver (every Aetherian giver pays the Aetherians; the physician is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import lenswold_quests as LQ  # noqa: E402

B.SQ = LQ
B.OUT = ROOT / "data/quests/lenswold.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in LQ.AETHERIAN_GIVERS}
B.FACTION_BY_GIVER.update(getattr(LQ, "ENVOY_FACTIONS", {}))
B.ID_PREFIX = "lzx_"
B.ITEM_PREFIX = "lzg_"
B.MAPS = {
    LQ.LZ: ("tools.handbuilt_caelora_lenswold", "START", ("The Lenswold",)),
    LQ.LS: ("tools.handbuilt_caelora_lowstair", "START", None),          # the college: reachability only
    LQ.VAULTS: (None, None, ("The Lenswold", "The Specimen Vaults")),
    LQ.UNDER: (None, None, ("The Lenswold", "The Undercroft")),
    LQ.ACADEMY: (None, None, ("The Lenswold", "The Meridian Athenaeum")),
    LQ.SEALED: (None, None, ("The Lenswold", "The Meridian Athenaeum: The Sealed Wing")),
}
B.CAVES = {LQ.VAULTS, LQ.UNDER, LQ.ACADEMY, LQ.SEALED}

if __name__ == "__main__":
    sys.exit(B.main())
