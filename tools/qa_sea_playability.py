#!/usr/bin/env python3
"""The sea's playability pass holds (11 Dec 2026; Kyle: "ensure full playability of underwater zone. Dungeons, open
world, abundant quests. Things to do. Callboard quests.").

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_sea_playability.py

Holds, so none of it quietly slips back:
  * every tier keeps at least 30 story quests, and each of its givers is a real person in a sea town or bell;
  * every board in the four sea towns exists, and on any day the board carries a set for each of the ten sea maps;
  * the leviathan weeklies aren't offered until their scouting quest is done, and are once it is;
  * each sea map has crafted sets and found patterns, and every sea rare holds one.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

TIERS = ("sea_shallows", "sea_kelp", "sea_coral", "sea_abyss")
FLOOR = 30
SEA_MAPS = ("pearl_lagoon", "outer_reef", "sunlit_canopy", "kelp_halls", "holdfasts", "reef_wall", "coral_gardens",
            "brine_marches", "glow_plains", "lantern_trench")
SEA_TOWNS = ("pearlwatch", "bellmoor", "tidelight", "lastglow")
SEA_PLACES = set(SEA_TOWNS) | set(SEA_MAPS)


def _load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def findings():
    bad = []
    npcs = {r["npc_id"]: r for r in _load("data/npcs/ambient_npcs.json")["npcs"]}
    vendors = {v["vendor_id"]: v for v in _load("data/npcs/vendors.json")["vendors"]}
    for t in TIERS:
        qs = _load(f"data/quests/{t}.json")["quests"]
        if len(qs) < FLOOR:
            bad.append(f"{t}: {len(qs)} story quests, the floor is {FLOOR}")
        for q in qs:
            g = q["giver_npc_id"]
            if g.startswith("item:"):
                continue
            who = npcs.get(g) or vendors.get(g)
            if who is None:
                bad.append(f"{q['quest_id']}: giver {g} doesn't exist")
            elif str(who.get("zone")) not in SEA_PLACES:
                bad.append(f"{q['quest_id']}: giver {g} stands in {who.get('zone')}, not the sea")
    # the boards and the day's sets
    for town in SEA_TOWNS:
        if f"callboard_{town}" not in npcs:
            bad.append(f"no callboard in {town}")
    from world import callboard as CB
    cb = {q["quest_id"]: q for q in _load("data/quests/callboard.json")["quests"]}
    for d in (0, 1, 2, 9, 30):
        shown = {cb[qid]["callboard"]["zone"] for qid in CB.today(on_day=d) if qid in cb
                 and cb[qid]["callboard"].get("tab") == "zone"}
        missing = [m for m in SEA_MAPS if m not in shown]
        if missing:
            bad.append(f"day {d}: the board shows nothing for {missing}")
    # the weeklies wait on their scouting quest
    from world.quest_manager import get_quest_manager
    from world.quest import QuestStatus
    with contextlib.redirect_stdout(io.StringIO()):
        qm = get_quest_manager()
    for q in _load("data/quests/sea_leviathans.json")["quests"]:
        giver, need = q["giver_npc_id"], q["requires_quests"][0]
        scout = qm.quests.get(need)
        if scout is None:
            bad.append(f"{q['quest_id']}: no scouting quest {need}")
            continue
        before = scout.status
        try:
            scout.status = QuestStatus.NOT_STARTED
            if any(x.quest_id == q["quest_id"] for x in qm.get_offerable_quests(giver, 60)):
                bad.append(f"{q['quest_id']}: offered before {need} is done")
            scout.status = QuestStatus.COMPLETED
            if not any(x.quest_id == q["quest_id"] for x in qm.get_offerable_quests(giver, 60)):
                bad.append(f"{q['quest_id']}: not offered once {need} is done")
        finally:
            scout.status = before
    # crafting: the sea's sets and found patterns
    sets = _load("data/items/crafted_sets.json")
    sets = sets.get("sets", sets)
    sea_sets = [k for k in sets if k.startswith(("craft_sea_", "craft_tidewoven", "craft_darklight", "craft_sharkskin",
                                                  "craft_stingray", "craft_kelpweave", "craft_deephide",
                                                  "craft_reefscale", "craft_leviathan", "craft_brinecall",
                                                  "craft_brinesilver", "craft_reefiron", "craft_deepfire",
                                                  "craft_coralforged"))]
    if len(sea_sets) < 14:
        bad.append(f"only {len(sea_sets)} sea crafted sets")
    finds = _load("data/professions/recipe_finds.json")["creatures"]
    more = [n for n in _load("data/loot/sea_more_rares_loot.json") if not n.startswith("_")]
    for n in more + ["Grandmother Coil", "The Pale Shark", "The Lure", "The Trench Ghost", "The Walking Hill",
                     "The Bell Mother", "The Boiling Fist"]:
        if not str(finds.get(n, "")).startswith("sea_"):
            bad.append(f"{n} holds no sea pattern")
    # the caves (tools/handbuilt_sea_caves.py; Kyle: "build some caves", "Ensure good loot distribution and difficulty"):
    # one off each tier, its doors both ways, its table under its map, its bosses' loot spread across the roles, and
    # a quest that sends you in
    from tools import handbuilt_sea_caves as SC
    from world.portal_manager import PortalManager
    from spread_boss_loot import leans
    enc = _load("data/creatures/encounters.json")["zones"]
    loot = _load("data/loot/sea_caves_boss_loot.json")
    pm = PortalManager()
    links = pm._links
    if sorted(SC.TIER[c] for c in SC.CAVES) != sorted(["shallows", "kelp", "coral", "abyss"]):
        bad.append("not one cave off each tier")
    quests = [q for f in ("sea_shallows", "sea_kelp", "sea_coral", "sea_abyss")
              for q in _load(f"data/quests/{f}.json")["quests"]]
    for c in SC.CAVES:
        parent, door, back = SC.OUTSIDE[c]
        table = (enc.get(parent, {}).get("caves") or {}).get(c)
        if not table:
            bad.append(f"{c}: no table under {parent}")
            continue
        bosses = [n for n, w in table["creatures"].items() if w == 0]
        if len(bosses) < 3:
            bad.append(f"{c}: {len(bosses)} bosses")
        for b in bosses:
            if b not in loot:
                bad.append(f"{c}: {b} drops nothing")
            elif leans(loot[b]):
                bad.append(f"{c}: {b}'s loot leans to one role")
        if links:
            out = (links.get(parent) or {}).get(tuple(door))
            if not out or out[0] != c:
                bad.append(f"{c}: {parent}'s door at {door} doesn't lead in")
            if not any(v[0] == parent for v in (links.get(c) or {}).values()):
                bad.append(f"{c}: no way back out to {parent}")
        if not any(o.get("type") == "kill_boss" and o.get("target") in bosses for q in quests
                   for o in q.get("objectives", [])):
            bad.append(f"{c}: no quest sends you in")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "sea playability OK")
    sys.exit(1 if b else 0)
