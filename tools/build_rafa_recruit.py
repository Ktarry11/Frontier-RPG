#!/usr/bin/env python3
"""Add Rafa (Claude's own recruit, claude/recruit_profile_rafa.md) to data/npcs/recruits.json and his kit to
data/npcs/personal_kits.json. Idempotent. Runs on tools/build_sheet6_recruits.py's builder.

    PYTHONPATH=. python3 tools/build_rafa_recruit.py            # dry run
    PYTHONPATH=. python3 tools/build_rafa_recruit.py --write

Kyle, 5 Dec 2026: "you can pick the looks, class, spec. Everything", "You can bypass the class lock to be anything you
want". Guardian (Inspiration), the battle bard: guardian_inspiration had one companion (Iker, 30). He works the bar of
Ratchet's tavern, beside Tavern Keeper Molka. His bond, relationships, banter, group lines and Sworn skill are in the
usual places; his special lines with the five (bench included) are world/group_dynamics.RAFA.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

import build_sheet6_recruits as S6  # noqa: E402
from build_sheet4_recruits import A, P  # noqa: E402
from writing.rafa_recruit import BATCH  # noqa: E402

ROSTER = {"rafa_guardian": ("Rafa", "guardian_inspiration", "Guardian", 24, "Ratchet", "male", "#9A2A3A", "front")}
PINNED = {"rafa_guardian": (17, 40)}     # by the bar, beside Tavern Keeper Molka
KITS = {
    "rafa_guardian": (P("Eleven Hundred First Dances", "'He's seen eleven hundred first dances, give or take'",
                        crit_chance_physical=3, haste=3), [
        A("rafa_guardian", "Last Chorus", "'halfway through the last chorus of a first dance, microphone up'",
          "existing (party buff stat_mods)", "buff", "party", 12, 3, 100,
          "He brings the whole room in for the last chorus. For 3 turns every ally deals 15% more damage.",
          stat_mods={"damage_dealt_pct": 15}),
        A("rafa_guardian", "Read the Room", "'he can tell you which couples were going to make it from the second verse'",
          "live: reveals_intent and sure_target", "debuff", "enemy", 12, 3, 0,
          "He clocks what's coming before it happens. For 3 turns, shows what the target will do next, and the "
          "party's attacks on it cannot miss.", reveals_intent="all", sure_target=True),
        A("rafa_guardian", "Next Round's on Me", "'he never forgets an order'",
          "live: heals_party_pct_max and party_resource_pct", "heal", "party", 15, 0, 40,
          "He sends a round down the line. Heals the party for 20% of their maximum health and gives back 15% of "
          "their resource.", heals_party_pct_max=20, party_resource_pct=15),
    ]),
}

if __name__ == "__main__":
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
