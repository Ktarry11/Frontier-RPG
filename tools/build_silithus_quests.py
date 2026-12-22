#!/usr/bin/env python3
"""
Silithus's quests (55-60): Cenarion Hold, the three outside maps and the two dungeons. Idempotent.

    PYTHONPATH=. python3 tools/build_silithus_quests.py

The text is tools/silithus_quests.py; the rules are the shared zone builder's (tools/build_shattered_reaches_quests.py, the
way tools/build_desolace_quests.py uses it). Writes data/quests/silithus.json, the quest drops and the reputation by giver.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import silithus_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/silithus.json"
B.FACTION_BY_GIVER = dict(SQ.FACTIONS)
B.FACTION_BY_STARTER = {}
B.DEFAULT_FACTION = None
B.ID_PREFIX = "six_"
B.ITEM_PREFIX = "sig_"
B.XP = lambda lvl: 80 * lvl - 360          # noqa: E731
B.GOLD = lambda lvl: 300 * lvl - 600       # noqa: E731
B.MAX_PER_GIVER = 6
B.MAPS = {
    SQ.EAST: ("tools.handbuilt_silithus_east", "START", ("The Salt Road",)),
    SQ.SOUTH: ("tools.handbuilt_silithus_south", "START", ("The Drowned Dunes",)),
    SQ.WEST: ("tools.handbuilt_silithus_west", "START", ("The Hivelands",)),
    SQ.TOWN: ("tools.handbuilt_cenarion_hold", "START", None),
    SQ.RIDGE: ("tools.handbuilt_ungoro_ridge", "START", ("Fire Plume Ridge",)),
    SQ.TAMAT: (None, None, ("The Drowned Dunes", "Tin Tamat")),
    SQ.THROAT: (None, None, ("The Hivelands", "The Hive's Throat")),
    SQ.MOUTHS: (None, None, ("The Hivelands", "The Hive's Throat: The Hundred Mouths")),
}
B.CAVES = {SQ.TAMAT, SQ.THROAT, SQ.MOUTHS}

#: the Unjoined's own lines, which are broken on purpose (Kyle, 22 Dec 2026: "Like a bug trying")
_voice = B.voice_problems
_BROKEN = {t for q in SQ.build() for t in (
    [q["description"], q["accept_text"]] if q["giver_npc_id"] in SQ.UNJOINED else []) + (
    [q["turn_in_text"]] if q.get("turn_in_npc_id", q["giver_npc_id"]) in SQ.UNJOINED else [])}
B.voice_problems = lambda text: [] if text in _BROKEN else _voice(text)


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
        for args in (["curve_pass.py"], ["pass_leveling_variety.py", "--only", "data/quests/silithus.json"]):
            subprocess.run([sys.executable, str(ROOT / "tools" / args[0])] + args[1:], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
