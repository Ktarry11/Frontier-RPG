#!/usr/bin/env python3
"""The Caverns of Time's seven bosses (tools/build_caverns_bosses.py).

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_caverns_bosses.py

Holds: none of them comes up in an ordinary roll; each is fought at a walkable spot that nobody's standing on, for a weekly that waits on
its own quest in the story; each has a script, a picture and a page in the Atlas; and each drops three of eleven epics at item level 75
that don't lean to one role.
"""
import contextlib
import io
import json
import os
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def findings():
    from combat.encounters import scripted
    from creature_sprites import sprite_for
    from entities import boss_loot
    from qa_leviathans import _role
    from qa_sea_shallows import _zm
    from tools.build_caverns_bosses import LAIRS, PAGE, WEEKLIES
    from world import atlas
    from world.creature_manager import CreatureManager
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        cm, zm = CreatureManager(), _zm()
    fights = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    loot = json.loads((ROOT / "data/loot/caverns_boss_loot.json").read_text(encoding="utf-8"))
    quests = {q["quest_id"]: q for f in ("caverns_bosses", "caverns") for q in json.loads((ROOT / f"data/quests/{f}.json").read_text(encoding="utf-8"))["quests"]}
    npcs = json.loads((ROOT / "data/npcs/npcs.json").read_text(encoding="utf-8")) if (ROOT / "data/npcs/npcs.json").exists() else {}
    everyone = set(json.dumps(npcs).split('"')) if npcs else None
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
        if not 10 <= len(items) <= 12 or any(i["rarity"] != "epic" or i["item_level"] != 75 for i in items):
            bad.append(f"{b}: not 10 to 12 epics at 75")
        if boss_loot.MULTI_DROP.get(b) != 3:
            bad.append(f"{b}: doesn't drop three")
        roles = Counter(_role(i) for i in items)
        bad += [f"{b}: only {roles[r]} {r} pieces" for r, least in (("tank", 1), ("heal", 2), ("cast", 2), ("phys", 3)) if roles[r] < least]
        if max(roles.values(), default=0) > 5:
            bad.append(f"{b}: leans to one role {dict(roles)}")
        for i in items:
            sch = [k for k in (i.get("secondary_stats") or {}) if k.endswith("_spell_power") and k != "spell_power"]
            if len(sch) == 1:
                bad.append(f"{i['name']}: boosts {sch[0]} alone")
            pr = i.get("proc") or {}
            if pr and not (pr.get("chance") and "icd" in pr):
                bad.append(f"{i['name']}: a proc without its chance and cooldown")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join("  - " + b for b in out) or "the Caverns' seven bosses OK")
    sys.exit(1 if out else 0)
