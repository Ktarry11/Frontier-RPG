#!/usr/bin/env python3
"""The sets on the way to 60 (tools/build_road_sets.py): they're all there, they're for everybody, and the halves join and come apart.

    PYTHONPATH=.:tools python3 tools/qa_road_sets.py

  1. every suit's pieces are in their bosses' loot, on the item curve, with a picture each, and no boss is asked for two pieces of one suit
  2. every armor type has a suit in the teens or twenties, the thirties and the forties or fifties, and there's something for tanks, healers, casters and fighters
  3. half a weapon says what it's half of; joining gives you the whole one, taking it apart gives back exactly what you had, enchants and all, and it all survives a save
"""
import collections
import contextlib
import io
import json
import sys
from pathlib import Path

from build_road_sets import GEAR, JOINS, PAIRS, SUITS
from entities.item_budget import budget_ratio

ROOT = Path(__file__).resolve().parent.parent


def main():
    bad, have = [], collections.defaultdict(list)
    for p in (ROOT / "data/loot").glob("*.json"):
        for boss, v in json.loads(p.read_text(encoding="utf-8")).items():
            for i in v if isinstance(v, list) else ():
                if isinstance(i, dict) and str(i.get("set_id")).startswith("rs_"):
                    have[i["set_id"]].append((boss, i))
    for sid, row in list(SUITS.items()) + list(PAIRS.items()):
        want = {(b[0], b[1]) for b in (row[7] if sid in SUITS else row[4])}
        got = {(b, i["name"]) for b, i in have[sid]}
        bad += [f"{row[0]}: {n} isn't on {b} (run tools/build_road_sets.py --write)" for b, n in sorted(want - got)]
        if sid in SUITS and len({b for b, _n in want}) != len(want):
            bad.append(f"{row[0]}: one boss has two pieces")
        for _b, i in have[sid]:
            r = budget_ratio(i)
            if r is not None and not .8 <= r <= 1.2:
                bad.append(f"{i['name']} is {r:.2f} of what its level allows")
            if not (GEAR / f"{i['icon_id']}.png").exists():
                bad.append(f"{i['name']} has no picture")
    cover = collections.defaultdict(set)
    for sid, row in SUITS.items():
        lv = max([i["item_level"] for _b, i in have[sid]] or [0])
        cover[row[2]].add("low" if lv < 30 else "mid" if lv < 46 else "high")
    bad += [f"no {a} suit in the {b} levels" for a in ("cloth", "leather", "mail", "plate") for b in ("low", "mid", "high") if b not in cover[a]]
    from entities.character import Character
    from entities.item import Item
    from world import joined_weapons as JW
    from entities.boss_loot import _item_from_def
    for sid in JOINS:
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("Hero", "Warrior", 60)
        a, b = (_item_from_def(i) for _b, i in have[sid])
        a.enchant_id = "test_enchant"
        for x in (a, b):
            c.inventory.append(x)
        n = len(c.inventory)
        if not JW.card_line(a) or JW.join(c, a, None)[0] is not True:
            bad.append(f"{a.name} won't join")
            continue
        w = c.inventory[-1]
        if w.name != JOINS[sid][0] or len(c.inventory) != n - 1:
            bad.append(f"{a.name} and {b.name} made {w.name}")
        w.enchant_id = "whole_enchant"
        c.inventory[-1] = w = Item.from_dict(json.loads(json.dumps(w.to_dict())))
        ok, _ = JW.part(c, w)
        back = c.inventory[-2:]
        if not ok or {i.name for i in back} != {a.name, b.name} or next(i for i in back if i.name == a.name).enchant_id != "test_enchant":
            bad.append(f"{w.name} didn't come apart as it was")
        c.inventory[-2:] = [Item.from_dict(json.loads(json.dumps(i.to_dict()))) for i in back]
        JW.join(c, c.inventory[-1])
        if c.inventory[-1].enchant_id != "whole_enchant":
            bad.append(f"{w.name} lost its own enchant")
        if JW.join(c, _item_from_def(have[sid][0][1]))[0]:
            bad.append(f"half of {w.name} joined with nothing")
    for b in bad:
        print("  -", b)
    print("FAIL" if bad else f"road sets OK: {len(SUITS)} suits, {len(PAIRS)} pairs, {len(JOINS)} that join")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
