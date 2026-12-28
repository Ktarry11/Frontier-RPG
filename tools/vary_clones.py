#!/usr/bin/env python3
"""No two authored items are the same item under another name. Idempotent.

    PYTHONPATH=. python3 tools/vary_clones.py            # report
    PYTHONPATH=. python3 tools/vary_clones.py --write    # fix
    PYTHONPATH=. python3 tools/vary_clones.py --check    # exit 1 if any are left

Kyle, 21 Dec 2026: "No fractional stats and no drip stats. And no reskinned same item over and over." Twenty-odd zone
builders author their quest rewards from the same handful of stat plans, so a level 60 healer's mace came out as the
same intellect 6, spirit 7, healing 32 in five zones under five names.

A CLONE is the same slot, type, item level, rarity and exact stats under a different name. The first keeps its stats.
Each of the others keeps its main stats and its job and takes a different set of secondaries for that job, solved on
the item's own line (tools/curve_pass.fit_stats): whole numbers, ratings of at least 5, no drips.

Under item level 23 pieces are left alone: finer stat mixes start at level 20 (Kyle, 7 Dec 2026), and below that there
isn't the room on an item for them.
"""
import copy
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import curve_pass as C  # noqa: E402
import drip_stats as D  # noqa: E402
from qa_leviathans import _role  # noqa: E402

FLOOR = 23
HANDS_OFF = {"azshara.json", "secret_uniques.json"}
PRIMARY = ("strength", "agility", "intellect", "spirit", "stamina")

#: secondaries for a job: {stat: share of the item}. Whatever's left goes to the main stats.
MIXES = {
    "heal": [{"healing_power": .40, "mp5": .18}, {"healing_power": .40, "crit_chance_spell": .20},
             {"healing_power": .40, "haste": .20}, {"healing_power": .60}, {"healing_power": .28, "haste": .25},
             {"healing_power": .28, "crit_chance_spell": .25}, {"healing_power": .28, "mp5": .25},
             {"healing_power": .50, "mp5": .12}, {"healing_power": .72}, {"mp5": .22, "haste": .22}, {"crit_chance_spell": .22, "mp5": .22}, {"healing_power": .18, "mp5": .32}],
    "cast": [{"spell_power": .38, "crit_chance_spell": .20}, {"spell_power": .38, "haste": .20},
             {"spell_power": .38, "spell_hit_rating": .20}, {"spell_power": .60}, {"crit_chance_spell": .25, "haste": .25},
             {"spell_power": .25, "spell_hit_rating": .28}, {"spell_power": .25, "crit_chance_spell": .30},
             {"spell_power": .25, "haste": .30}, {"spell_power": .72}, {"crit_chance_spell": .38}, {"haste": .38}, {"spell_hit_rating": .25, "haste": .25}],
    "phys": [{"attack_power": .32, "crit_chance_physical": .20}, {"attack_power": .32, "haste": .20},
             {"attack_power": .32, "hit_rating": .20}, {"crit_chance_physical": .25, "hit_rating": .22},
             {"crit_chance_physical": .25, "haste": .22}, {"attack_power": .55}, {"haste": .25, "hit_rating": .22},
             {"crit_chance_physical": .35}, {"hit_rating": .35}, {"haste": .35}],
    "tank": [{"defense_rating": .25, "dodge_rating": .20}, {"defense_rating": .25, "parry_rating": .20},
             {"dodge_rating": .25, "parry_rating": .20}, {"defense_rating": .40}, {"dodge_rating": .40},
             {"parry_rating": .40}, {"defense_rating": .20, "hit_rating": .22}],
}


def sig(i):
    st = tuple(sorted((k, v) for b in ("primary_stats", "secondary_stats") for k, v in (i.get(b) or {}).items() if v))
    return (i["slot"], i.get("armor_type"), i.get("weapon_type"), i["item_level"], i["rarity"]), st


def _walk(o, out):
    if isinstance(o, dict):
        if o.get("slot") and o.get("item_level") and o.get("name") and ("primary_stats" in o or "secondary_stats" in o):
            out.append(o)
        for v in o.values():
            _walk(v, out)
    elif isinstance(o, list):
        for v in o:
            _walk(v, out)


def load():
    files = {}
    for p in sorted((ROOT / "data/quests").glob("*.json")) + sorted((ROOT / "data/loot").glob("*.json")):
        if p.name in HANDS_OFF:
            continue
        text = p.read_text(encoding="utf-8")
        data = json.loads(text)
        items = []
        _walk(data, items)
        if items:
            files[p] = (text, data, items)
    return files


#: the fitted curve reads haste and parry as nearly free (0.22 a point), so solving on it alone puts 113 haste on a
#: staff. They're sized here like the ratings they sit beside.
COST = {"haste": 1.45, "parry_rating": 1.1}
#: the most of a stat a hand-made piece carries at item level 61 (the 95th percentile of what was in the game on
#: 21 Dec 2026): (two-handers, everything else)
MOST = {"spell_hit_rating": (31, 13), "haste": (23, 14), "crit_chance_physical": (30, 13), "crit_chance_spell": (30, 13), "hit_rating": (30, 12),
        "defense_rating": (59, 20), "dodge_rating": (47, 14), "parry_rating": (40, 15), "mp5": (11, 5),
        "attack_power": (83, 37), "spell_power": (83, 37), "healing_power": (104, 45)}
LEAST = {"mp5": 3}
TWO_HAND = {"staff", "axe_2h", "sword_2h", "mace_2h", "polearm"}


def solve(item, mix, lean):
    """A copy of the item with this mix; None if it can't carry it cleanly."""
    from entities.item_budget import STAT_MOD
    new = copy.deepcopy(item)
    prim = {k: v for k, v in (item.get("primary_stats") or {}).items() if v}
    if not prim:                                                    # a healer's piece that's all healing and mana: give it some body too
        prim = ({"intellect": 1, "stamina": 1}, {"intellect": 1, "spirit": 1}, {"stamina": 1, "spirit": 1})[lean]
        if _role(item) not in ("heal", "cast"):
            return None
        lean = 0
    if lean == 2:                                                   # still nothing: spirit for stamina, or the other way about
        swap = {"spirit": "stamina", "stamina": "spirit"}
        if len({swap.get(k, k) for k in prim}) < len(prim) or not set(prim) & set(swap) or "intellect" not in prim:
            return None
        prim = {swap.get(k, k): v for k, v in prim.items()}
    elif lean and len(prim) > 1:
        ks = list(prim)
        prim = dict(zip(ks, [prim[k] for k in ks[1:] + ks[:1]]))        # the same stats, weighted the other way
    rest, tot = 1 - sum(mix.values()), sum(prim.values())

    def at(size):
        new["primary_stats"] = {k: max(1, int(round(size * rest * v / tot))) for k, v in prim.items()}
        new["secondary_stats"] = {k: int(round(size * w / COST.get(k, STAT_MOD.get(k, 1.0)))) for k, w in mix.items()}
        r = C.budget_ratio(new)
        return worth(new) / worth(item) if r is None else r / C.target_for(new)      # held things have no line of their own, so they keep the worth they had

    def worth(i):
        return sum((i.get("primary_stats") or {}).values()) + sum(v * COST.get(k, STAT_MOD.get(k, 1.0)) for k, v in (i.get("secondary_stats") or {}).items())

    lo, hi = 1.0, 400.0
    for _ in range(24):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at(mid) < 1.0 else (lo, mid)
    if not 0.93 <= at(hi) <= 1.07:
        return None
    big = 0 if item.get("weapon_type") in TWO_HAND else 1
    for k, v in new["secondary_stats"].items():
        least = LEAST.get(k, 5)
        most = max(least + 1, MOST[k][big] * (item["item_level"] / 61.0 if item["item_level"] <= 61 else min(2.5, (item["item_level"] / 61.0) ** 5)))   # raid and mythic pieces carry a good deal more
        if not least <= v <= most:
            return None
    if D.drips(new) or C.fit_stats(copy.deepcopy(new)) or _role(new) != _role(item):
        return None
    return new


def close(a, b):
    """Two stat lines nobody could tell apart: the same stats, every one within 15%."""
    a, b = dict(a), dict(b)
    return set(a) == set(b) and all(abs(a[k] - b[k]) <= max(1, .15 * max(a[k], b[k])) for k in a)


#: the newest loot gives way: what's already in the game (and in somebody's bags) keeps its stats
NEWEST = ("caverns_deeps_boss_loot.json", "caverns_boss_loot.json")


def groups(files):
    g = defaultdict(list)
    for p, (_t, _d, items) in files.items():
        for i in items:
            k = sig(i)
            if k[1] and i["item_level"] >= FLOOR and i["slot"] != "trinket":
                g[k].append(i)
    return {k: v for k, v in g.items() if len({i["name"] for i in v}) > 1}


def fix(files):
    taken = defaultdict(set)
    for (_t, _d, items) in files.values():
        for i in items:
            base, st = sig(i)
            taken[base].add(st)
    changed, stuck = 0, []
    new = {i["name"] for p, (_t, _d, items) in files.items() if p.name in NEWEST for i in items}
    for key, items in sorted(groups(files).items(), key=lambda kv: str(kv[0])):
        names = sorted({i["name"] for i in items}, key=lambda x: (x in (new or ()), x))
        for n, name in enumerate(names[1:]):
            same = [i for i in items if i["name"] == name]
            mixes = MIXES[_role(same[0])]
            mixes = mixes + [{k: round(w * f, 3) for k, w in m.items()} for f in (.8, 1.25, .6, .45) for m in mixes]
            done = None
            for lean in (0, 1, 2):
                for j in range(len(mixes)):
                    new = solve(same[0], mixes[(n + j) % len(mixes)], lean)
                    if new and not any(close(sig(new)[1], st) for st in taken[key[0]]):
                        done = new
                        break
                if done:
                    break
            if not done:
                stuck.append(name)
                continue
            taken[key[0]].add(sig(done)[1])
            for i in same:                       # the same named item offered twice stays one item
                i["primary_stats"], i["secondary_stats"] = dict(done["primary_stats"]), dict(done["secondary_stats"])
            changed += 1
    return changed, stuck


def main():
    files = load()
    g = groups(files)
    n = sum(len({i["name"] for i in v}) - 1 for v in g.values())
    print(f"{sum(len(x[2]) for x in files.values())} authored items; {n} are another item under a new name")
    if "--check" in sys.argv:
        return 1 if n else 0
    changed, stuck = fix(files)
    print(f"{changed} given stats of their own; {len(stuck)} couldn't be: {stuck[:8]}")
    if "--write" in sys.argv:
        k = 0
        for p, (text, data, _i) in files.items():
            if json.loads(text) == data:
                continue
            ind = len(text.split("\n", 2)[1]) - len(text.split("\n", 2)[1].lstrip(" "))
            p.write_text(json.dumps(data, indent=ind, ensure_ascii="\\u" in text) + ("\n" if text.endswith("\n") else ""),
                         encoding="utf-8")
            k += 1
        print(f"wrote {k} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
