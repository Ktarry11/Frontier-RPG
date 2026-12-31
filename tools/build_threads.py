#!/usr/bin/env python3
"""Threads: data/quests/threads.json out of tools/threads_content.py, with what each creature drops for them. Safe to run again.

    PYTHONPATH=.:tools python3 tools/build_threads.py [--check]

What it holds them to: everybody and every creature's real and where the quest says; nobody gives more than five; the thing wanted is at least two maps away from whoever wants it; the words pass the recruits' and world chains' voice rules; the pay's for the hardest part of the trip.
"""
import collections
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT, DROPS = ROOT / "data/quests/threads.json", ROOT / "data/creatures/quest_drops.json"
RATE, FAR = .75, 2


def country():
    """({map: the maps next to it}, {creature: the maps it's on}, {creature: its level})"""
    import contextlib
    import io
    import re
    from world.zone_keys import zone_key as K
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
    next_to = collections.defaultdict(set)
    for (z, _x, _y), d in zm.portal_manager._lookup.items():
        to = d[0] if isinstance(d, (tuple, list)) else getattr(d, "zone", d)
        next_to[K(z)].add(K(to))
        next_to[K(to)].add(K(z))
    where = collections.defaultdict(set)
    for z, v in json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"].items():
        for m in set(re.findall(r'"([^"]+)"', json.dumps(v))):
            where[m].add(K(z))
    level = {k: (v.get("level_range") or v.get("level") if isinstance(v, dict) else None) for k, v in json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"].items()}
    return next_to, where, level


def steps(next_to, a, b):
    seen, edge, n = {a}, {a}, 0
    while edge:
        if b in seen:
            return n
        edge = set().union(*(next_to[x] for x in edge)) - seen
        seen |= edge
        n += 1
    return 99


def build():
    import build_recruit_quests as B
    from build_world_chains import _pay
    from threads_content import QUESTS
    from world.zone_keys import zone_key as K
    next_to, where, level = country()
    bad, others = [], []
    for f in sorted((ROOT / "data/quests").glob("*.json")):
        if f.name in (OUT.name, "quest_fights.json"):
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        others += [q for q in (d.get("quests", []) if isinstance(d, dict) else d) if isinstance(q, dict)]
    pay = _pay(others)
    lives = {r["npc_id"]: K(r["zone"]) for r in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    names = {r["npc_id"]: r["name"] for r in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    gives = collections.Counter(q.get("giver_npc_id") for q in others if not q.get("repeatable"))
    ids, titles = {q["quest_id"] for q in others}, {q.get("title") for q in others}
    drops, quests, web = collections.defaultdict(list), [], collections.defaultdict(set)
    for q in QUESTS:
        w = q["id"]
        to = q["to"] or q["giver"]
        for who in (q["giver"], to):
            if who not in lives:
                bad.append(f"{w}: nobody called {who}")
        if bad and bad[-1].startswith(f"{w}: nobody"):
            continue
        home = lives[q["giver"]]
        if K(q["zone"]) != home:
            bad.append(f"{w}: {q['giver']} lives in {home}, not {q['zone']}")
        if w in ids or q["title"] in titles:
            bad.append(f"{w}: the id or the title's taken")
        titles.add(q["title"])
        gives[q["giver"]] += 1
        for part in ("text", "accept", "done"):
            bad += B._text_problems(f"{w} {part}", q[part], desc=part == "text")
        goals, grant, reach, hard = [], [], [], q["level"]
        if lives[to] != home:
            reach.append(lives[to])
        for g in q["goals"]:
            goals.append({k: v for k, v in g.items() if not k.startswith("_")})
            bad += B._text_problems(f"{w} {g['_name']}", g["_about"])
            if g["type"] == "deliver":
                from world.zone_levels import _load
                bands = {K(z): b for z, b in _load().items()}
                hard = max(hard, (bands.get(lives[to]) or (0,))[0])
                grant.append({"item_id": g["target"], "name": g["_name"], "description": g["_about"], "count": 1})
                goals[-1]["label"] = f"Take {g['_name']} to {names[to]}"
                continue
            goals[-1]["label"] = g["_name"]
            for c in g["_from"]:
                if c not in level or not where.get(c):
                    bad.append(f"{w}: {c} isn't anywhere")
                    continue
                lv = level[c]
                hard = max(hard, lv[0] if isinstance(lv, list) else int(lv or 0))
                reach.append(min(where[c], key=lambda z: steps(next_to, home, z)))
                drops[c].append({"item_id": g["target"], "name": g["_name"], "category": "quest", "description": g["_about"], "chance": 1.0 if g["count"] == 1 else RATE, "thread": w})
        if len(reach) == 0 or max(steps(next_to, home, z) for z in reach) < FAR:
            bad.append(f"{w}: it never gets further than next door ({[(z, steps(next_to, home, z)) for z in reach]})")
        if any(steps(next_to, home, z) == 99 for z in reach):
            print(f"  (by boat, skiff or wing: {w} {reach})")
        for z in reach:
            web[home].add(z)
            web[z].add(home)
        exp, gold = pay(hard)
        row = {"quest_id": w, "title": q["title"], "giver_npc_id": q["giver"], "zone": home, "level_min": q["level"], "level_max": max(q["level"] + 3, hard), "description": q["text"], "objectives": goals, "accept_text": q["accept"], "turn_in_text": q["done"],
               "next_quest_id": next((n["id"] for n in QUESTS if n["after"] == w), None), "reward_exp": int(exp * (1.4 + .3 * (len(reach) - 1))), "reward_gold": int(gold * (1.5 + .5 * (len(reach) - 1))), "unique_item_defs": []}
        if to != q["giver"]:
            row["turn_in_npc_id"] = to
        if grant:
            row["grant_items"] = {"on_accept": grant}
        if q["after"]:
            row["requires_quests"] = [q["after"]]
        if any(g["type"] == "fetch" for g in q["goals"]):                    # a long errand's worth something to wear
            row["gear_reward_gear_level"], row["gear_reward_rarity"] = hard + 2, "rare"
        quests.append(row)
    for g, n in gives.items():
        if n > 5 and any(q["giver"] == g for q in QUESTS):
            bad.append(f"{g} gives {n} quests")
    return quests, drops, web, bad


def main():
    quests, drops, web, bad = build()
    for b in bad:
        print("  -", b)
    print(f"{len(quests)} threads between {len(web)} places; {len(bad)} to fix")
    if bad or "--check" in sys.argv:
        return 1 if bad else 0
    OUT.write_text(json.dumps({"quests": quests}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    d = json.loads(DROPS.read_text(encoding="utf-8"))
    for c in list(d["drops"]):
        d["drops"][c] = [x for x in d["drops"][c] if not x.get("thread")]
        if not d["drops"][c]:
            del d["drops"][c]
    for c, rows in drops.items():
        d["drops"].setdefault(c, []).extend(rows)
    DROPS.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
