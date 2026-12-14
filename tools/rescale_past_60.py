#!/usr/bin/env python3
"""ONE-SHOT (5 Dec 2026): put every authored item past item level 60 on the steeper curve, keeping its place on it.

    PYTHONPATH=. python3 tools/rescale_past_60.py [--dry]

Kyle, 5 Dec 2026: "Lets steepen it. I want a sense of progression", "lets do 6%". entities/item_budget went from 3.5% a
level past 60 (blues at three quarters of that) to 6% (blues at the full rate), and armour, block and weapon damage now
bend with the stats (item_budget.gear_level). The generator, the crafting builder and the heroic rebuild read the
curve when they make an item, but authored items carry fixed numbers, so each one past 60 is scaled here by
new budget level / old budget level for its stats (whole numbers, ratings never under 5), and new bend / its own level
for armour, block value and weapon damage, which never bent before. An item that sat 5% over its line still sits 5% over it.

Run ONCE. Running it again would scale everything a second time, so it refuses when the stamp file says it's done.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from entities.item_budget import budget_level, MIN_RATING  # noqa: E402
from entities.power_scale import RATING_KEYS  # noqa: E402

STAMP = ROOT / "data/items/.rescaled_past_60"
DIRS = ["data/loot", "data/items", "data/crafting", "data/leatherworking", "data/blacksmithing", "data/quests",
        "data/jewelcrafting", "data/gathering", "data/npcs", "data/factions"]
#: tools/curve_pass.PROTECTED's two files (Kyle's hidden content, which its shield rule leaves alone) were left out of
#: the first run and done the same way straight after (5 Dec 2026): curve_pass fits their stats like everyone else's,
#: and left on the old curve the hidden rewards sat 20-35% under the line, behind ordinary drops of their level.
PROTECTED = set()
#: THE SETS were done by hand on 5 Dec 2026, not by this walk (a set keeps its item level per slot and its stats per
#: version, so no single dict looks like an item): T1 was rebuilt on the new curve (tools/build_t1_sets.py reads the
#: generator, power lift included), and only T0's slots past 60 (item level 61 and 62) were scaled in place, because
#: re-running the older tools/build_t0_sets.py would drop the spell power and rating lift tools/rescale_power_stats.py
#: put on T0 afterwards (it measured 40% of T0's stats).
REBUILT = {"gear_sets.json"}
OLD_RATE = 1.035
OLD_STEEP = {"rare": 0.75, "epic": 1.0, "legendary": 1.15}


def old_level(lv, rarity):
    k = OLD_STEEP.get(rarity)
    if not k or lv <= 60:
        return float(lv)
    return max(float(lv), 60 * OLD_RATE ** ((lv - 60) * k))


def factor(item):
    """(stats, armour, weapon damage) factors, or None for an item the change doesn't reach. The stats were on the old
    bend; armour, block and weapon damage were on the old STRAIGHT line (they never bent before), so theirs is the new
    bend over the item's own level."""
    lv, r = item.get("item_level"), item.get("rarity")
    if not isinstance(lv, (int, float)) or lv <= 60 or r not in OLD_STEEP:
        return None
    new = budget_level(lv, r)
    return new / old_level(lv, r), new / lv, (new * 1.1 + 6.4) / (lv * 1.1 + 6.4)


def is_item(o):
    return isinstance(o, dict) and o.get("item_level") and o.get("rarity") and (
        o.get("primary_stats") or o.get("secondary_stats") or o.get("armor_value") or o.get("weapon_damage_max"))


def scale(item, fs):
    f, fa, fw = fs
    for group in ("primary_stats", "secondary_stats"):
        stats = item.get(group) or {}
        for k, v in list(stats.items()):
            if not isinstance(v, (int, float)) or v <= 0:
                continue
            nv = v * f
            if k in RATING_KEYS:
                stats[k] = max(MIN_RATING, int(round(nv)))
            elif isinstance(v, int) or float(v).is_integer():
                stats[k] = max(1, int(round(nv)))
            else:
                stats[k] = round(nv, 1)
    for k in ("armor_value", "block_value"):
        if isinstance(item.get(k), (int, float)) and item[k] > 0:
            item[k] = max(1, int(round(item[k] * fa)))
    if item.get("weapon_damage_max"):
        lo = max(1, int(round(item.get("weapon_damage_min", 0) * fw)))
        item["weapon_damage_min"] = lo
        item["weapon_damage_max"] = max(lo + 1, int(round(item["weapon_damage_max"] * fw)))


def walk(o, hits):
    if isinstance(o, dict):
        if is_item(o):
            f = factor(o)
            if f:
                hits.append((o, f))
        for v in o.values():
            walk(v, hits)
    elif isinstance(o, list):
        for v in o:
            walk(v, hits)


def main():
    dry = "--dry" in sys.argv
    if STAMP.exists() and not dry:
        print(f"already done ({STAMP.read_text(encoding="utf-8").strip()}); refusing to scale twice")
        return 1
    total, per = 0, {}
    for d in DIRS:
        for p in sorted((ROOT / d).rglob("*.json")):
            text = p.read_text(encoding="utf-8")
            try:
                data = json.loads(text)
            except ValueError:
                continue
            if p.name in PROTECTED or p.name in REBUILT:
                continue
            hits = []
            walk(data, hits)
            if not hits:
                continue
            per[str(p.relative_to(ROOT))] = len(hits)
            total += len(hits)
            if not dry:
                for it, f in hits:
                    scale(it, f)
                indent = 1 if text.startswith("{\n \"") else 2
                p.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, v in sorted(per.items(), key=lambda kv: -kv[1]):
        print(f"  {v:5}  {k}")
    print(f"{total} items past 60 in {len(per)} files" + (" (dry run)" if dry else " rescaled"))
    if not dry:
        STAMP.write_text("rescaled 5 Dec 2026: 3.5% (blues 3/4) -> 6% (blues full rate)\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
