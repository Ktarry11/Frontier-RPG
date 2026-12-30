#!/usr/bin/env python3
"""The small sets (data/items/small_sets.json): every piece can be had, and wearing them pays.

    PYTHONPATH=. python3 tools/qa_small_sets.py

Kyle, 23 Dec 2026: "smaller 2 or 3 piece set bonuses". For every set: two or three pieces, each one a real item that says it's
in the set, a bonus at the full count, a proc that says what it does in digits, and the bonus arrives when it's worn.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def pieces():
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("set_id") and o.get("name") and o.get("slot"):
                out.setdefault(o["set_id"], {})[o["name"]] = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for p in [ROOT / "data/items/faction_rewards.json", ROOT / "data/items/heroic_rewards.json"] + sorted((ROOT / "data/loot").glob("*.json")) \
            + sorted((ROOT / "data/quests").glob("*.json")):
        walk(json.loads(p.read_text(encoding="utf-8")))
    return out


def main():
    from entities.character import Character
    from entities.item import Item
    from world import gear_sets
    bad, have = [], pieces()
    sets = json.loads((ROOT / "data/items/small_sets.json").read_text(encoding="utf-8"))["sets"]
    for sid, s in sets.items():
        names, got = set(s["pieces"].values()), have.get(sid, {})
        if not 2 <= len(s["pieces"]) <= (5 if s.get("road") else 3):
            bad.append(f"{s['name']}: {len(s['pieces'])} pieces")
        for n in names - set(got):
            bad.append(f"{s['name']}: {n} isn't an item anybody can get")
        for n in set(got) - names:
            bad.append(f"{s['name']}: {n} says it's in the set and the set doesn't know it")
        if str(len(s["pieces"])) not in s["bonuses"]:
            bad.append(f"{s['name']}: nothing for wearing all of it")
        for b in s["bonuses"].values():
            for p in [b.get("proc")] + (b.get("procs") or []):
                if p and not any(ch.isdigit() for ch in p.get("describe", "")):
                    bad.append(f"{s['name']}: its proc doesn't say how much")
        if names - set(got):
            continue
        hero = Character("Hero", "Warrior", 60)
        for i, (slot, n) in enumerate(s["pieces"].items()):
            it = Item.from_dict(dict(got[n], item_id=f"{sid}_{i}"))
            hero.equipment.slots[slot] = it
        hero.recalculate_stats() if hasattr(hero, "recalculate_stats") else None
        if gear_sets.count(hero, sid) != len(s["pieces"]):
            bad.append(f"{s['name']}: wearing all of it counts {gear_sets.count(hero, sid)}")
        want = sum(1 for b in s["bonuses"].values() if b.get("proc")) + sum(len(b.get("procs") or []) for b in s["bonuses"].values())
        if len([1 for k, _n, _p in gear_sets.active_procs(hero) if f"set_{sid}_" in k]) != want:
            bad.append(f"{s['name']}: its proc doesn't come on")
    print(f"{len(sets)} small sets, {sum(len(s['pieces']) for s in sets.values())} pieces")
    for b in bad:
        print("  - FAIL " + b)
    print("small sets OK" if not bad else f"FAIL {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
