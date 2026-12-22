#!/usr/bin/env python3
"""
Dire Maul's quests (58-60) and the three people who stand inside it. Idempotent.

    PYTHONPATH=. python3 tools/build_dire_maul_quests.py

The text is tools/dire_maul_quests.py; the rules are the shared zone builder's (tools/build_shattered_reaches_quests.py,
the way tools/build_desolace_quests.py uses it). Writes data/quests/dire_maul.json, the quest drops, the reputation by
giver and the new people (data/npcs/ambient_npcs.json).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import dire_maul_quests as SQ  # noqa: E402
from tools import handbuilt_dire_maul as DM  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/dire_maul.json"
B.FACTION_BY_GIVER = dict(SQ.FACTIONS)
B.FACTION_BY_STARTER = {"dm_a_letter_for_the_morning": "feathermoon_sentinels"}
B.DEFAULT_FACTION = None
B.ID_PREFIX = "dm_"
B.ITEM_PREFIX = "dmr_"
B.XP = lambda lvl: 80 * lvl - 360          # noqa: E731
B.GOLD = lambda lvl: 300 * lvl - 600       # noqa: E731
B.MAX_PER_GIVER = 4
P = DM.REGION
B.MAPS = {k: (None, None, (P, f)) for k, f in ((SQ.EAST, DM.EAST), (SQ.WEST, DM.WEST), (SQ.NORTH, DM.NORTH),
                                               (SQ.DEEP, DM.DEEP))}
B.CAVES = set()                            # who may give a dungeon quest is checked below instead


def _zones():
    """The shared reader wants open maps; these are dungeon floors, so walk them here."""
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"][P]["caves"]
    from tools.handbuilt_lapidary import _reach
    out = {}
    for key, f in ((SQ.COURT, DM.MOUTH), (SQ.EAST, DM.EAST), (SQ.WEST, DM.WEST), (SQ.NORTH, DM.NORTH), (SQ.DEEP, DM.DEEP)):
        z, _b = DM.build_floor(f)
        out[key] = (_reach(z, DM.START[f]), set((enc.get(f) or {}).get("creatures", {})))
    return out


B._zones = _zones


def people():
    path = ROOT / "data/npcs/ambient_npcs.json"
    t = path.read_text(encoding="utf-8")
    d = json.loads(t)
    ids = {p["npc_id"] for p in SQ.PEOPLE}
    d["npcs"] = [n for n in d["npcs"] if n["npc_id"] not in ids] + [dict(p) for p in SQ.PEOPLE]
    zones = {SQ.COURT: DM.MOUTH, SQ.WEST: DM.WEST}
    from tools.handbuilt_lapidary import _reach
    for p in SQ.PEOPLE:
        z, _b = DM.build_floor(zones[p["zone"]])
        if (p["x"], p["y"]) not in _reach(z, DM.START[zones[p["zone"]]]):
            raise SystemExit(f"{p['name']} stands in a wall or a prop at {p['x']},{p['y']}")
    path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ("\n" if t.endswith("\n") else ""), encoding="utf-8")


def main():
    people()
    qs = SQ.build()
    town = sum(1 for q in qs if q["giver_npc_id"] in SQ.TOWN_GIVERS)
    # Kyle: givers standing in dungeons are the exception
    if town < 0.6 * len(qs):
        print(f"FAILED: only {town} of {len(qs)} quests are given in a town")
        return 1
    B.HUB_SHARE = 0.6
    rc = B.main()
    if rc == 0:
        import subprocess
        for args in (["curve_pass.py"], ["pass_leveling_variety.py", "--only", "data/quests/dire_maul.json"]):
            subprocess.run([sys.executable, str(ROOT / "tools" / args[0])] + args[1:], check=True,
                           stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
