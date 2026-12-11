#!/usr/bin/env python3
"""The leviathans, raid level, and the sea's extra rares (tools/build_leviathan_raids.py, tools/build_sea_more_rares.py).

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_leviathans.py

Holds: no leviathan ever comes up in an ordinary roll, each is fought at a walkable lair by a weekly that waits on its
scouting quest and can't be done twice in a week (but can the next), the story never asks for a leviathan kill, each
drops three of 10 to 12 epics at item level 75 and has its boss script; every sea map has three rares, each with a sprite,
five pieces of loot and a place it can actually come up.
"""
import json
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

LEVS = {"Grandmother Coil": "The Kelp Halls", "The Pale Shark": "The Reef Wall", "The Lure": "The Glow Plains",
        "The Trench Ghost": "The Lantern Trench", "The Walking Hill": "The Holdfasts",
        "The Bell Mother": "The Coral Gardens", "The Boiling Fist": "The Brine Marches"}
SEA_MAPS = ["The Pearl Lagoon", "The Outer Reef", "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts",
            "The Reef Wall", "The Coral Gardens", "The Brine Marches", "The Glow Plains", "The Lantern Trench"]


def _role(i):
    """tank, heal, cast or phys, from what the piece's stats spend on."""
    s = {**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}
    if s.get("healing_power"):
        return "heal"
    main = s.get("agility", 0) + s.get("strength", 0)
    if s.get("defense_rating") or s.get("parry_rating") or s.get("dodge_rating") and s.get("stamina", 0) > main \
            or s.get("stamina", 0) > main and not s.get("intellect"):
        return "tank"
    spell = s.get("intellect", 0) + sum(v for k, v in s.items() if k.endswith("spell_power"))
    return "cast" if spell > main + s.get("attack_power", 0) else "phys"


def findings():
    bad = []
    import glob
    from world.creature_manager import CreatureManager
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    cr = cm.creatures
    # no ambush: a thousand rolls in every subzone of the leviathans' maps
    random.seed(7)
    for lev, zone in LEVS.items():
        if not cr[lev].get("quest_only"):
            bad.append(f"{lev}: not quest_only, so it can ambush")
        for sub in cm.get_available_subzones(zone):
            with contextlib.redirect_stdout(io.StringIO()):
                seen = {getattr(cm.get_random_creature(zone, "subzone", sub), "name", None) for _ in range(300)}
            if lev in seen:
                bad.append(f"{lev}: came up in an ordinary roll in {sub}")
    # the lairs and the weeklies
    fights = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    weeklies = json.loads((ROOT / "data/quests/sea_leviathans.json").read_text(encoding="utf-8"))["quests"]
    by_lev = {}
    for q in weeklies:
        fid = q["objectives"][0]["target"]
        f = fights.get(fid)
        if not f:
            bad.append(f"{q['quest_id']}: no fight {fid}")
            continue
        by_lev[f["waves"][0][0]] = q
        if not q.get("faction_daily", {}).get("weekly"):
            bad.append(f"{q['quest_id']}: not a weekly")
        if not q.get("requires_quests"):
            bad.append(f"{q['quest_id']}: doesn't wait on its scouting quest")
    if set(by_lev) != set(LEVS):
        bad.append(f"weeklies cover {sorted(by_lev)}")
    # the world the sea's other QA already built (one ZoneManager for the whole gate, or it runs out of memory)
    sys.path.insert(0, str(ROOT / "tools"))
    from qa_sea_shallows import _zm
    zm = _zm()
    for lev, q in by_lev.items():
        f = fights[q["objectives"][0]["target"]]
        with contextlib.redirect_stdout(io.StringIO()):
            t = zm.get_zone_by_name(f["zone"])
        t = getattr(t, "tilemap", t)
        if t is None or not t.is_walkable(*f["at"]):
            bad.append(f"{lev}: its lair {f['at']} in {f['zone']} isn't walkable")
    # the week: done this week -> not offered; next week -> offered again
    from world import faction_dailies as FD
    from world.quest_manager import get_quest_manager
    with contextlib.redirect_stdout(io.StringIO()):
        qm = get_quest_manager()
    q = qm.quests.get("lev_wk_the_lure")
    if q is None:
        bad.append("lev_wk_the_lure isn't loaded")
    else:
        real = FD._day
        try:
            FD._day = lambda: 70
            if FD.why_not(qm, q):
                bad.append(f"the weekly isn't on offer: {FD.why_not(qm, q)}")
            FD.on_turned_in(qm, q)
            FD._day = lambda: 76
            if not FD.why_not(qm, q):
                bad.append("the weekly can be done twice in one week")
            FD._day = lambda: 77
            if FD.why_not(qm, q):
                bad.append("the weekly didn't come back the next week")
        finally:
            FD._day = real
    # the story never asks for a kill
    for path in glob.glob(str(ROOT / "data/quests/*.json")):
        if path.endswith("sea_leviathans.json") or path.endswith("callboard.json"):
            continue
        try:
            qs = json.loads(Path(path).read_text(encoding="utf-8")).get("quests", [])
        except (ValueError, AttributeError):
            continue
        for qq in qs:
            for o in qq.get("objectives", []):
                if o.get("target") in LEVS or set(o.get("alt_targets") or ()) & set(LEVS):
                    bad.append(f"{qq['quest_id']}: asks for a leviathan kill")
    # loot and scripts
    from entities import boss_loot
    from combat.encounters import scripted
    loot = json.loads((ROOT / "data/loot/sea_leviathan_loot.json").read_text(encoding="utf-8"))
    for lev in LEVS:
        items = loot.get(lev) or []
        if not 10 <= len(items) <= 12 or any(i["rarity"] != "epic" or i["item_level"] != 75 for i in items):
            bad.append(f"{lev}: not 10 to 12 epics at 75")
        if boss_loot.MULTI_DROP.get(lev) != 3:
            bad.append(f"{lev}: doesn't drop three")
        # Kyle, 11 Dec: "ensure that each boss doesnt lean too much to one style. the lure has all the healing shit"
        from collections import Counter
        roles = Counter(_role(i) for i in items)
        for r, least in (("tank", 1), ("heal", 2), ("cast", 2), ("phys", 3)):
            if roles[r] < least:
                bad.append(f"{lev}: only {roles[r]} {r} pieces")
        # Kyle, 11 Dec: "dont go hard with single spell schools bro, use 1-2 in a set if you do"
        schooled = [i["name"] for i in items
                    if any(k.endswith("_spell_power") for k in (i.get("secondary_stats") or {}))]
        if len(schooled) > 2:
            bad.append(f"{lev}: {len(schooled)} single-school pieces {schooled}")
        # and a school piece boosts two schools a class casts together (Kyle: "nature alone would fuck ele shamans
        # who use lavaburst"): nature and fire, fire and frost, holy and shadow, and so on
        for i in items:
            sch = [k for k in (i.get("secondary_stats") or {}) if k.endswith("_spell_power") and k != "spell_power"]
            if len(sch) == 1:
                bad.append(f"{i['name']}: boosts {sch[0]} alone")
        if max(roles.values()) > 5:
            bad.append(f"{lev}: leans to one role {dict(roles)}")
        for i in items:
            pr = i.get("proc") or {}
            if pr and pr.get("trigger") not in ("on_kill",) and not (pr.get("chance") and "icd" in pr):
                bad.append(f"{i['name']}: a proc without its chance and cooldown")
        if not scripted(lev):
            bad.append(f"{lev}: no boss script")
    # three rares a map, each with a sprite, five items and a place to come up
    more = json.loads((ROOT / "data/loot/sea_more_rares_loot.json").read_text(encoding="utf-8"))
    from creature_sprites import sprite_for
    for zone in SEA_MAPS:
        rares = set()
        for sub in cm.get_available_subzones(zone):
            for n in cm.get_encounter_table(zone, "subzone", sub):
                c = cr.get(n, {})
                if c.get("is_boss") and not c.get("quest_only"):
                    rares.add(n)
        if len(rares) < 3:
            bad.append(f"{zone}: {len(rares)} rares, wants three")
    for n, items in more.items():
        if n.startswith("_"):
            continue
        if len(items) != 5:
            bad.append(f"{n}: {len(items)} items")
        p = sprite_for(n)
        if not p or "sea_rare_" not in str(p):
            bad.append(f"{n}: sprite resolves to {p}")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "leviathans and sea rares OK")
    sys.exit(1 if b else 0)
