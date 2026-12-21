#!/usr/bin/env python3
"""
Desolace's quests (30-40, the dungeons to 52): the three open maps, Shadowprey Village, the caves, Thunder Axe Fortress
and Maraudon. Idempotent.

    PYTHONPATH=. python3 tools/build_desolace_quests.py

The text and the people are in tools/desolace_quests.py; the brief is the project doc claude/desolace_brief.md. Every
rule is the Shattered Reaches' (tools/build_shattered_reaches_quests.py): that builder reads its module globals at call
time, so this points them at Desolace and runs it. Writes data/quests/desolace.json, the quest drops and the reputation
by giver (Shadowprey pays the Darkspear, the Ghost Walkers Thunder Bluff, the grunt on the gate Orgrimmar; the
Earthborn pay nobody).

Rewards sit on the Kalimdor and Eastern Kingdoms 30-40 scale (the Shimmering Flats and the Badlands), not the sky
islands' gentler one.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import desolace_quests as SQ  # noqa: E402

B.SQ = SQ
B.OUT = ROOT / "data/quests/desolace.json"
B.FACTION_BY_GIVER = dict(SQ.FACTIONS)
B.DEFAULT_FACTION = None
B.ID_PREFIX = "dsx_"
B.ITEM_PREFIX = "dsg_"
B.XP = lambda lvl: 80 * lvl - 360          # noqa: E731  (the Shimmering Flats: 2440 at 35)
B.GOLD = lambda lvl: 300 * lvl - 600       # noqa: E731  (9900 at 35)
B.MAPS = {
    SQ.DN: ("tools.handbuilt_desolace_north", "START", ("Desolace North",)),
    SQ.DM: ("tools.handbuilt_desolace_middle", "START", ("Desolace Middle",)),
    SQ.DSO: ("tools.handbuilt_desolace_south", "START", ("Desolace South",)),
    SQ.TOWN: ("tools.handbuilt_shadowprey_village", "START", None),            # the town: reachability only
    SQ.HOOF: (None, None, ("Desolace North", "Hoofrock Hollow")),
    SQ.TAF: (None, None, ("Desolace North", "Thunder Axe Fortress")),
    SQ.SINK: (None, None, ("Desolace Middle", "The Salt Sink")),
    SQ.MASKS: (None, None, ("Desolace South", "The Hollow of Masks")),
    SQ.GROTTO: (None, None, ("Desolace South", "Maraudon: The Wicked Grotto")),
    SQ.FOULSPORE: (None, None, ("Desolace South", "Maraudon: Foulspore Cavern")),
    SQ.FALLS: (None, None, ("Desolace South", "Maraudon: Earth Song Falls")),
    SQ.HB_BURIAL: (None, None, ("Desolace Middle", "The Hollow Below: The Ancient Burial Grounds")),
    SQ.HB_DEPTHS: (None, None, ("Desolace Middle", "The Hollow Below: The Hidden Depths")),
    SQ.HB_SANCTUARY: (None, None, ("Desolace Middle", "The Hollow Below: The Forgotten Sanctuary")),
}
B.CAVES = {SQ.HOOF, SQ.TAF, SQ.SINK, SQ.MASKS, SQ.GROTTO, SQ.FOULSPORE, SQ.FALLS, SQ.HB_BURIAL, SQ.HB_DEPTHS,
           SQ.HB_SANCTUARY}


def repay():
    """Move the quests in SQ.PAYS onto the faction named there (the shared builder pays by giver)."""
    import json
    path = ROOT / "data/factions/factions.json"
    t = path.read_text(encoding="utf-8")
    fd = json.loads(t)
    for fid, f in fd["factions"].items():
        qr = f.get("quest_rep") or {}
        if "also" in qr:
            qr["also"] = [q for q in qr["also"] if q not in SQ.PAYS]
    for qid, fid in SQ.PAYS.items():
        fd["factions"][fid]["quest_rep"].setdefault("also", []).append(qid)
    path.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + ("\n" if t.endswith("\n") else ""), encoding="utf-8")


def main():
    rc = B.main()
    if rc == 0:
        repay()
        # the reward items onto the game's one curve (the push's own check holds every item to it)
        import subprocess
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
        # and varied, so no reward rolls the same stats as another piece under a different name
        # (tools/qa_leveling_variety.py, part of the push); only this zone's file is written
        subprocess.run([sys.executable, str(ROOT / "tools/pass_leveling_variety.py"), "--only",
                        "data/quests/desolace.json"], check=True, stdout=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    sys.exit(main())
