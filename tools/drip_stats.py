#!/usr/bin/env python3
"""Drip stats on hand-authored gear: find them, fold them away. Kyle, 30 Nov 2026.

    PYTHONPATH=. python3 tools/drip_stats.py           # report every item in data/ carrying a drip
    PYTHONPATH=. python3 tools/drip_stats.py --fix     # fold them into each item's main stat, in place

"We can do an audit of drip stats on old gear, now DO KEEP IN MIND i dont mean every gear is one stats....and hybrid
gear does exist....but we dont want to see a blue item thats like... +str/int/stam and then... +0.1 haste."

So a DRIP is a stat that is BOTH under the smallest size that reads as a real stat (drip_floor: power under a quarter
of the item level and never under 8, mp5 under 4, a primary or a rating under 5) AND worth under a tenth of the
item's stat budget. A hybrid's second primary is neither, and stays. The item's top stat (by budget) is never a drip,
and what a drip was worth goes to it, so nothing loses power, only clutter. Procedurally generated items are not in
data/ and are not touched (entities/loot_generator.py already folds a sliver of a rating into the main stat).

tools/qa_drip_stats.py runs the same check in the QA gate, so a builder re-run that puts drips back fails loudly.
Epics are held to a stricter line in tools/build_epic_drops.py (DRIP_SHARE).
"""
import io
import contextlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

SHARE = 0.10
POWER = {"attack_power", "spell_power", "healing_power", "fire_spell_power", "frost_spell_power",
         "shadow_spell_power", "nature_spell_power", "arcane_spell_power", "holy_spell_power"}
PRIMARY = {"strength", "agility", "intellect", "stamina", "spirit"}
_COSTS = None


def drip_floor(stat, item_level):
    if stat in POWER:
        return max(8, int(item_level) // 4)
    if stat == "mp5":
        return 4
    if stat in ("armor", "block_value"):
        return 0
    return 5


def costs():
    global _COSTS
    if _COSTS is None:
        with contextlib.redirect_stdout(io.StringIO()):
            from entities.loot_generator import LootGenerator
            _COSTS = LootGenerator().stat_budget_costs
    return _COSTS


def is_item(o):
    return isinstance(o, dict) and o.get("name") and o.get("item_level") and (
        isinstance(o.get("primary_stats"), dict) or isinstance(o.get("secondary_stats"), dict))


def drips(o):
    """[(group, stat, value)] the drips on one item dict."""
    il = int(o.get("item_level") or 0)
    if il < 10:
        return []
    c = costs()
    st = [(g, k, v) for g in ("primary_stats", "secondary_stats") for k, v in (o.get(g) or {}).items()
          if isinstance(v, (int, float)) and v > 0]
    if len(st) < 2:
        return []
    worth = {(g, k): v * c.get(k, 1.0) for g, k, v in st}
    total = sum(worth.values())
    top = max(st, key=lambda s: worth[(s[0], s[1])])
    return [(g, k, v) for g, k, v in st
            if (g, k) != (top[0], top[1]) and v < drip_floor(k, il) and worth[(g, k)] < SHARE * total]


def fold(o):
    """Take the drips off one item dict and give their worth to its top stat. Returns what came off."""
    d = drips(o)
    if not d:
        return []
    c = costs()
    freed = sum(v * c.get(k, 1.0) for _g, k, v in d)
    for g, k, _v in d:
        o[g].pop(k, None)
    st = [(g, k, v) for g in ("primary_stats", "secondary_stats") for k, v in (o.get(g) or {}).items()
          if isinstance(v, (int, float)) and v > 0]
    g, k, v = max(st, key=lambda s: s[2] * c.get(s[1], 1.0))
    o[g][k] = int(round(v + freed / c.get(k, 1.0)))
    return [f"+{v} {k}" for _g, k, v in d]


def files():
    for f in sorted((ROOT / "data").rglob("*.json")):
        if "saves" in f.parts:
            continue
        yield f


def walk(o, hit):
    if is_item(o):
        hit(o)
    if isinstance(o, dict):
        for v in o.values():
            walk(v, hit)
    elif isinstance(o, list):
        for v in o:
            walk(v, hit)


def scan():
    """[(path, item name, [drips])] across data/."""
    out = []
    for f in files():
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        walk(data, lambda o, f=f: out.append((f, o["name"], drips(o))) if drips(o) else None)
    return out


def fix():
    total = 0
    for f in files():
        raw = f.read_text(encoding="utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            continue
        n = []
        walk(data, lambda o: n.append(1) if fold(o) else None)
        if n:
            indent = 2 if raw.startswith('{\n  "') or raw.startswith('[\n  ') else (1 if raw.startswith("{\n \"") else None)
            text = json.dumps(data, indent=indent, ensure_ascii=False)
            f.write_text(text + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
            print(f"  {f.relative_to(ROOT)}: {len(n)} item(s)")
            total += len(n)
    print(f"folded the drips off {total} item(s)")


if __name__ == "__main__":
    if "--fix" in sys.argv:
        fix()
    else:
        found = scan()
        for f, name, d in found:
            print(f"{f.relative_to(ROOT)}: {name}: {', '.join(f'+{v} {k}' for _g, k, v in d)}")
        print(f"{len(found)} item(s) carry a drip")
