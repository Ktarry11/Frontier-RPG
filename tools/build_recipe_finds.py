#!/usr/bin/env python3
"""Give the world's rares, cave bosses, dungeon bosses and a share of its hidden caches a recipe of their own.

    PYTHONPATH=. python3 tools/build_recipe_finds.py

Writes data/professions/recipe_finds.json (world/recipe_finds.py reads it). Kyle, 2 Dec 2026: "People should be
rewarded for exploring!"

Who holds what:
  - every dungeon boss: a pattern near its level, the best gear of the band first (rare and epic outputs);
  - every open-world rare and cave boss: a pattern near its level, in a trade that suits it (a spider's a tailor's
    find, an ooze an alchemist's, an ogre warlord a smith's);
  - CACHE_SHARE of the hidden caches: whatever the band has left.
Patterns are drop-source recipes; each place gets its own, and none is used twice until the band runs dry (then at
most twice). The placed patterns that make rare or epic gear are the places' alone ("exclusive"): they leave the
anonymous drop pool. Everything else placed can still turn up anywhere, just far less often than at its place. Left alone, on purpose: hidden zones and hidden creatures, Azshara, Hearthglen, the Undercroft, the
Crossing and the Anchorage, and Mulgore's 60s (Kyle: "Do not just assume, we will talk"). The output says counts only,
never which rare or cache holds what.
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT = ROOT / "data/professions/recipe_finds.json"
CACHE_SHARE = 1 / 3
MAX_USES = 2
SKILL_PER_LEVEL = 5
LEFT_ALONE = re.compile(r"Azshara|Hearthglen|Undercroft|The Crossing|Bloodsail Anchorage|Eclipsed Taurajo|"
                        r"Quillboar Ground")

#: trades by creature template, best fit first
BY_TEMPLATE = {
    "beast": ["leatherworking", "cooking", "alchemy"],
    "humanoid_warrior": ["blacksmithing", "leatherworking", "engineering", "jewelcrafting"],
    "humanoid_caster": ["tailoring", "enchanting", "alchemy", "runecrafting", "jewelcrafting"],
    "humanoid_rogue": ["leatherworking", "engineering", "alchemy", "woodworking"],
    "humanoid_ranged": ["woodworking", "leatherworking", "engineering"],
    "elemental": ["jewelcrafting", "alchemy", "enchanting", "blacksmithing"],
    "undead": ["tailoring", "runecrafting", "alchemy", "enchanting"],
    "vermin": ["alchemy", "cooking", "tailoring"],
    "aquatic": ["cooking", "alchemy", "jewelcrafting"],
    "demon": ["enchanting", "runecrafting", "tailoring"],
}
#: a name says more than a template does
BY_NAME = [
    (r"spider|weaver|silk|widow|lattice", ["tailoring"]),
    (r"ooze|slime|sap|glut|blight|spore", ["alchemy"]),
    (r"treant|bark|root|bough|ancient|thorn|vine", ["woodworking", "alchemy"]),
    (r"gnome|goblin|mechan|engineer|clockwork|gear|tinker|powder|cannon|bomb|sapper|scrap", ["engineering"]),
    (r"dragon|drake|whelp|wyrm|wyvern", ["leatherworking", "jewelcrafting"]),
    (r"crystal|gem|glass|stone|shard|golem|geode|quartz", ["jewelcrafting", "blacksmithing"]),
    (r"forge|smith|iron|anvil|steel|ore|miner|foreman", ["blacksmithing", "jewelcrafting"]),
    (r"cook|chef|fish|crab|murloc|turtle|shark|boar|kodo", ["cooking", "leatherworking"]),
    (r"rune|arcane|magister|mage|sorcer|scribe|lens", ["enchanting", "runecrafting"]),
    (r"witch|hex|apothecar|alchem|plague|venom|scorpid", ["alchemy"]),
    (r"tailor|seamstress|shroud|cloth", ["tailoring"]),
    (r"bow|archer|ranger|hunter|trapper", ["woodworking", "leatherworking"]),
]


def _h(s):
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)


def trades_for(name, template):
    out = []
    low = name.lower()
    for rx, ts in BY_NAME:
        if re.search(rx, low):
            out += [t for t in ts if t not in out]
    key = next((k for k in BY_TEMPLATE if template.startswith(k)), None)
    for t in BY_TEMPLATE.get(key, []):
        if t not in out:
            out.append(t)
    return out


def quality(r):
    o = r.get("output") or {}
    it = o.get("item") or {}
    rar = it.get("rarity") or o.get("rarity")
    gear = o.get("kind") in ("armor", "weapon")
    return {"epic": 3, "rare": 2, "uncommon": 1}.get(rar, 0) + (1 if gear else 0)


def holders():
    """[(kind, key, name, level, template)] in the order they choose: dungeon bosses, rares, caves, caches."""
    from world.difficulty import dungeon_bosses
    from world.hidden_zones import creature_kinds
    cr = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))
    cr = cr.get("creatures", cr)
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    hidden = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    where = collections.defaultdict(set)

    def walk(node, zone, cave):
        if isinstance(node, dict):
            for c in node.get("creatures") or []:
                if isinstance(c, str):
                    where[c].add((zone, cave))
            for k, v in node.items():
                if k != "creatures":
                    walk(v, zone, cave or k == "caves")
        elif isinstance(node, list):
            for v in node:
                walk(v, zone, cave)

    for z, t in enc.items():
        walk(t, z, False)
    # rares placed from their own side ("rare_in": the sea's second and third, tools/build_sea_more_rares.py)
    # (only the sea's: Mulgore's bounty elites are rare_in too, and Mulgore's 60s are left alone)
    sea = {"The Pearl Lagoon", "The Outer Reef", "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts",
           "The Reef Wall", "The Coral Gardens", "The Brine Marches", "The Glow Plains", "The Lantern Trench"}
    for n, d in cr.items():
        for z, _sub in d.get("rare_in") or ():
            if z in sea:
                where[n].add((z, False))
    # the sea's raid-level leviathans live at their lairs (tools/build_leviathan_raids.py), the three added later
    # (11 Dec 2026) in no encounter table at all
    fights = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    for f in fights.values():
        for n in (f.get("waves") or [[]])[0]:
            if f.get("zone") in sea and (cr.get(n) or {}).get("raid_boss"):
                where[n].add((f["zone"], False))
    hk = creature_kinds()
    db = set(dungeon_bosses())
    out = []
    for n, d in cr.items():
        if not d.get("is_boss") or n in hk:
            continue
        w = where.get(n)
        if not w or any(z in hidden or LEFT_ALONE.search(z) for z, _c in w):
            continue
        lo, hi = d["level_range"]
        kind = "boss" if n in db else ("cave" if all(c for _z, c in w) else "rare")
        out.append((kind, n, n, hi, d["template"]))
    secrets = json.loads((ROOT / "data/world/secrets.json").read_text(encoding="utf-8"))["secrets"]
    caches = [s for s in secrets if s.get("cache") and s["zone"] not in hidden and not LEFT_ALONE.search(s["zone"])]
    caches = [s for s in caches if _h(s["id"]) % 1000 < CACHE_SHARE * 1000]
    for s in caches:
        out.append(("cache", s["id"], s["zone"], s["cache"].get("level", 30), ""))
    order = {"boss": 0, "rare": 1, "cave": 2, "cache": 3}
    out.sort(key=lambda h: (order[h[0]], h[3], h[1]))
    return out


def main():
    from world.recipe_manager import all_recipes_by_source
    from entities.material_tiers import HIGH_TIER_FLOOR
    pool = all_recipes_by_source("drop")
    uses = collections.Counter()
    creatures, caches = {}, {}
    misses = 0
    # PLACED BY HAND ("found_on": the sea's patterns, tools/build_sea_patterns.py): each on its own creature, and out of
    # the pool for everyone else
    for rid, (_prof, r) in sorted(pool.items()):
        if r.get("found_on"):
            creatures[r["found_on"]] = rid
            uses[rid] += 1
    placed = set(creatures)
    pool = {rid: v for rid, v in pool.items() if not v[1].get("found_on")}
    for kind, key, name, level, template in holders():
        if key in placed:
            continue
        target = min(300, level * SKILL_PER_LEVEL) if level < HIGH_TIER_FLOOR else 300
        want = trades_for(name, template) if kind != "cache" else []
        best = None
        # a trade that suits the holder first (a little further from its level if need be), then anything
        passes = ([(True, 1, 50), (True, MAX_USES, 50)] if want else []) + [(False, 1, 35), (False, MAX_USES, 35)]
        for suited, cap, below in passes:
            for rid, (prof, r) in pool.items():
                sk = r.get("skill_required", 0)
                if uses[rid] >= cap or not (target - below <= sk <= target + 10):
                    continue
                if suited and prof not in want:
                    continue
                if level < HIGH_TIER_FLOOR and rid.startswith("m60_"):
                    continue                     # the Master tier is the pure 60 zones' own
                fit = (len(want) - want.index(prof)) if prof in want else 0
                score = (fit * 4 if kind != "boss" else fit * 2) + (quality(r) * (3 if kind == "boss" else 1))
                score -= abs(target - sk) / 15
                tie = _h(key + rid) % 997
                cand = (score, tie, rid)
                if best is None or cand > best:
                    best = cand
            if best:
                break
        if not best:
            misses += 1
            continue
        uses[best[2]] += 1
        (creatures if kind != "cache" else caches)[key] = best[2]
    _all = all_recipes_by_source("drop")
    OUT.write_text(json.dumps({"_notes": "tools/build_recipe_finds.py writes this; world/recipe_finds.py reads it. "
                                         "Don't hand-edit: rerun the builder.",
                               "exclusive": sorted(rid for rid in uses if quality(_all[rid][1]) >= 3),
                               "creatures": dict(sorted(creatures.items())),
                               "caches": dict(sorted(caches.items()))}, indent=1) + "\n", encoding="utf-8")
    kinds = collections.Counter(k for k, *_r in holders())
    left = sum(1 for rid in pool if rid not in uses or quality(pool[rid][1]) < 3)
    print(f"{len(creatures)} creatures and {len(caches)} caches hold a pattern of their own "
          f"(holders: {dict(kinds)}, none found for {misses})")
    print(f"  {len(uses)} patterns placed, {sum(1 for n in uses.values() if n > 1)} of them in two places; "
          f"{left} stay in the anonymous drop pool")
    return 0


if __name__ == "__main__":
    sys.exit(main())
