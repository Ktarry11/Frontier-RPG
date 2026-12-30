#!/usr/bin/env python3
"""The Nine of Thunvald (tools/build_t2_hunts.py).

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_t2_hunts.py

Holds: none of them comes up in an ordinary roll; each is fought at a walkable spot that nobody's standing on, for a weekly that waits on
its own quest in the story; each has a script, a picture and a page in the Atlas; and each drops three of nine epics at item level 86.
They're shut while Thunvald is.
"""
import contextlib
import io
import json
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


THERE = ("haugland", "tordenvik", "stenmel", "holmgang", "sunnavang", "kongsfall", "glodmark", "vidmark", "sotviken")


def findings():
    from combat.encounters import scripted
    from creature_sprites import sprite_for
    from entities import boss_loot
    from qa_sea_shallows import _zm
    from tools.build_t2_hunts import LAIRS, PAGE, WEEKLIES
    from world import atlas
    from world.zone_gates import sealed
    from world.creature_manager import CreatureManager
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        cm, zm = CreatureManager(), _zm()
    fights = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    loot = json.loads((ROOT / "data/loot/t2_hunts_loot.json").read_text(encoding="utf-8"))
    quests = {q["quest_id"]: q for f in ("t2_hunts", *THERE) for q in json.loads((ROOT / f"data/quests/{f}.json").read_text(encoding="utf-8"))["quests"]}
    npcs = json.loads((ROOT / "data/npcs/npcs.json").read_text(encoding="utf-8")) if (ROOT / "data/npcs/npcs.json").exists() else {}
    everyone = set(json.dumps(npcs).split('"')) if npcs else None
    if PAGE in {r["run"] for r in atlas.raid_runs()} and not sealed(PAGE):
        bad.append("their page of the Atlas is open, and Thunvald isn't")
    pages = {r["run"]: r["bosses"] for r in atlas.raid_runs()}
    random.seed(7)
    for qid, (_t, fid, giver, after, *_x) in WEEKLIES.items():
        b, zone, at = LAIRS[fid][:3]
        q, f = quests.get(qid), fights.get(fid)
        if not q or not f:
            bad.append(f"{b}: no weekly or no fight")
            continue
        if after not in quests or q["requires_quests"] != [after]:
            bad.append(f"{qid}: waits on {after}, which isn't a quest")
        if not q["faction_daily"].get("weekly"):
            bad.append(f"{qid}: isn't a weekly")
        if everyone is not None and giver not in everyone:
            bad.append(f"{qid}: nobody's called {giver}")
        for sub in cm.get_available_subzones(zone):
            with contextlib.redirect_stdout(io.StringIO()):
                if b in {getattr(cm.get_random_creature(zone, "subzone", sub), "name", None) for _ in range(200)}:
                    bad.append(f"{b}: came up in an ordinary roll in {sub}")
        with contextlib.redirect_stdout(io.StringIO()):
            z = zm.get_zone_by_name(zone)
        t = getattr(z, "tilemap", z)
        if t is None or not t.is_walkable(*at):
            bad.append(f"{b}: {at} in {zone} isn't walkable")
        elif sum(t.is_walkable(at[0] + dx, at[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)) < 7:
            bad.append(f"{b}: {at} in {zone} is hemmed in")
        if not scripted(b):
            bad.append(f"{b}: no boss script")
        if not sprite_for(b):
            bad.append(f"{b}: no picture")
        if b not in pages.get(PAGE, []) or any(b in v for k, v in pages.items() if k != PAGE):
            bad.append(f"{b}: isn't on its own page of the Atlas")
        items = loot.get(b) or []
        if len(items) != 9 or any(i["rarity"] != "epic" or i["item_level"] != 86 for i in items):
            bad.append(f"{b}: not nine epics at 86")
        if boss_loot.MULTI_DROP.get(b) != 3:
            bad.append(f"{b}: doesn't drop three")
        for i in items:
            pr = i.get("proc") or {}
            if pr and not (pr.get("chance") and "icd" in pr):
                bad.append(f"{i['name']}: a proc without its chance and cooldown")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join("  - " + b for b in out) or "the Nine of Thunvald OK")
    sys.exit(1 if out else 0)
