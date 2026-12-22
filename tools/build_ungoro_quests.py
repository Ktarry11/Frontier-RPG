#!/usr/bin/env python3
"""
Un'Goro Crater's quests (48-55): the three outside maps, the Understory, the caves and the two dungeons. Idempotent.

    PYTHONPATH=. python3 tools/build_ungoro_quests.py

The text is tools/ungoro_quests.py; the rules are the shared zone builder's (tools/build_shattered_reaches_quests.py, the
way tools/build_desolace_quests.py uses it). Writes data/quests/ungoro.json, the quest drops and the reputation by giver.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import ungoro_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/ungoro.json"
B.FACTION_BY_GIVER = dict(SQ.FACTIONS)
B.FACTION_BY_STARTER = {}
B.DEFAULT_FACTION = None
B.ID_PREFIX = "ugx_"
B.ITEM_PREFIX = "ugg_"
B.XP = lambda lvl: 80 * lvl - 360          # noqa: E731
B.GOLD = lambda lvl: 300 * lvl - 600       # noqa: E731
B.MAX_PER_GIVER = 6                        # Brunna's chain is the crater's story, five parts and a lead
B.MAPS = {
    SQ.BASIN: ("tools.handbuilt_ungoro_basin", "START", ("The Lakkari Basin",)),
    SQ.RUN: ("tools.handbuilt_ungoro_run", "START", ("The Terror Run",)),
    SQ.RIDGE: ("tools.handbuilt_ungoro_ridge", "START", ("Fire Plume Ridge",)),
    SQ.UNDER: ("tools.handbuilt_ungoro_understory", "START", ("The Understory",)),
    SQ.TOWN: ("tools.handbuilt_marshals_refuge", "START", None),
    SQ.SEEP: (None, None, ("The Lakkari Basin", "The Dripping Seep")),
    SQ.HOLLOW: (None, None, ("The Terror Run", "The Steaming Hollow")),
    SQ.PIPES: (None, None, ("Fire Plume Ridge", "The Glass Pipes")),
    SQ.THROAT: (None, None, ("Fire Plume Ridge", "The Plume's Throat")),
    SQ.HALL: (None, None, ("The Understory", "The Hall of Sorting")),
}
B.CAVES = {SQ.SEEP, SQ.HOLLOW, SQ.PIPES, SQ.THROAT, SQ.HALL}


def main():
    B.HUB_SHARE = 0.6
    rc = B.main()
    if rc == 0:
        import json
        from tools.build_tempest_quests import voice_problems
        path = ROOT / "data/quests/quest_fights.json"
        raw = path.read_text(encoding="utf-8")
        d = json.loads(raw)
        for fid, f in SQ.FIGHTS.items():
            for line in [f["intro"], f["won"], *f["between"]]:
                if voice_problems(line):
                    print("FAILED - fight line:", fid, voice_problems(line))
                    return 1
            d["fights"][fid] = f
        path.write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")
        for args in (["curve_pass.py"], ["pass_leveling_variety.py", "--only", "data/quests/ungoro.json"]):
            subprocess.run([sys.executable, str(ROOT / "tools" / args[0])] + args[1:], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
