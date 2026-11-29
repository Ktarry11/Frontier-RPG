#!/usr/bin/env python3
"""
The Gilded Canopy's quests (10-16): the open map, Loftwood, the Glimmerpools and Rootmother's Hollow. Idempotent.

    PYTHONPATH=. python3 tools/build_gilded_canopy_quests.py

The text and the people are in tools/gilded_canopy_quests.py; the brief is docs/gilded_canopy_brief.md. Every rule is
the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call time,
so this points them at the Canopy and runs it. Writes data/quests/gilded_canopy.json, the quest drops and the
reputation by giver (every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import gilded_canopy_quests as GQ  # noqa: E402

B.SQ = GQ
B.OUT = ROOT / "data/quests/gilded_canopy.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in GQ.AETHERIAN_GIVERS}
B.FACTION_BY_GIVER.update(getattr(GQ, "ENVOY_FACTIONS", {}))
B.ID_PREFIX = "gcx_"
B.ITEM_PREFIX = "gcg_"
B.MAPS = {
    GQ.GC: ("tools.handbuilt_caelora_gilded_canopy", "START", ("The Gilded Canopy",)),
    GQ.LW: ("tools.handbuilt_caelora_loftwood", "START", None),          # the village: reachability only
    GQ.POOLS: (None, None, ("The Gilded Canopy", "The Glimmerpools")),
    GQ.HOLLOW: (None, None, ("The Gilded Canopy", "Rootmother's Hollow")),
}
B.CAVES = {GQ.POOLS, GQ.HOLLOW}

if __name__ == "__main__":
    sys.exit(B.main())
