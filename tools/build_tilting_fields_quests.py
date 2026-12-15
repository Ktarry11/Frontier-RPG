#!/usr/bin/env python3
"""
The Tilting Fields' quests (24-29): the West Gate, the seven islands, Bracewell and the three caves. Idempotent.

    PYTHONPATH=. python3 tools/build_tilting_fields_quests.py

The text and the people are in tools/tilting_fields_quests.py; the brief is the project doc
claude/caelora_24_48_brief.md. Every rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that
builder reads its module globals at call time, so this points them at the Fields and runs it. Writes
data/quests/tilting_fields.json, the quest drops and the reputation by giver (every Aetherian giver pays the
Aetherians; Kwame Asante and Sergeant Dele Okafor are Earthborn and pay nobody).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import tilting_fields_quests as TQ  # noqa: E402

B.SQ = TQ
B.OUT = ROOT / "data/quests/tilting_fields.json"
B.FACTION_BY_GIVER = {g: "aetherians" for g in TQ.AETHERIAN_GIVERS}
B.ID_PREFIX = "tfx_"
B.ITEM_PREFIX = "tfg_"
B.MAPS = {
    TQ.TF: ("tools.handbuilt_caelora_tilting_fields", "START", ("The Tilting Fields",)),
    TQ.TOWN: ("tools.handbuilt_caelora_bracewell", "START", None),            # the town: reachability only
    TQ.SEED: (None, None, ("The Tilting Fields", "The Seedvault")),
    TQ.SLIP: (None, None, ("The Tilting Fields", "Slip Hollow")),
    TQ.PIT: (None, None, ("The Tilting Fields", "The Anchor Pit")),
}
B.CAVES = {TQ.SEED, TQ.SLIP, TQ.PIT}


def main():
    rc = B.main()
    if rc == 0:
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
