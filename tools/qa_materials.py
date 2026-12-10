#!/usr/bin/env python3
"""Nothing the world hands you is a dead end.

    PYTHONPATH=. python3 tools/qa_materials.py [--all]

Kyle, 2026-10-28: "We need to ensure each harvestable is being used... the higher level or different
materials cant end up being useless."

THE RAW NUMBER LIES, WHICH IS WHY THIS TOOL IS NOT A ONE-LINE GREP. 151 of 260 materials are never a
recipe input, and that sounds like a catastrophe. It is not:

  * upgrade kits are OUTPUTS - you make them and apply them to gear, they were never meant to be an
    input to anything;
  * most dead tiers drop at levels 45-99, and the game's real ceiling is 40 (the Crystalline Underdark
    is 32-40, and no vendor anywhere is geared above 38). Material ladders were authored out to the
    endgame years before the zones.

So the honest question is narrower: of the things a player can ACTUALLY OBTAIN at a level they can
actually reach, how many have nowhere to go? That is what this reports. --all shows the full picture
including the forward tiers, for when the level cap moves.

When it last failed, the answer was four, all cloth, and the cause was one missing link rather than a
missing profession: tailoring has 113 recipes but the chain is cloth -> BOLT -> armour, and the
cloth-to-bolt ladder stopped at seven tiers while cloth kept dropping.
"""
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

#: The level the game actually reaches. Raise it when a zone does.
LEVEL_CAP = 42


def recipe_graph():
    """(materials consumed by some recipe, materials produced by some recipe)."""
    used, produced = set(), set()

    def scan(recipes):
        if not isinstance(recipes, dict):
            return
        for _rid, r in recipes.items():
            if not isinstance(r, dict):
                continue
            used.update((r.get("inputs") or {}).keys())
            out = r.get("output")
            if isinstance(out, dict) and out.get("material_id"):
                produced.add(out["material_id"])

    for f in sorted(ROOT.glob("data/*/recipes.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "professions" in d:
            for _p, b in d["professions"].items():
                if isinstance(b, dict):
                    scan(b.get("recipes", {}))
        else:
            scan(d.get("recipes", d))
    sm = json.loads((ROOT / "data/gathering/smelting_recipes.json").read_text(encoding="utf-8"))
    scan(sm.get("recipes", sm))
    return used, produced


def obtainable():
    from world.zone_keys import zone_key as _zk
    """{material_id: lowest level it can first be obtained}."""
    first = defaultdict(lambda: 999)
    pools = json.loads((ROOT / "data/gathering/node_pools.json").read_text(encoding="utf-8"))["zones"]
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    creatures = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]

    def zone_floor(zone_key):
        for zn, zd in enc.items():
            # the game's own zone key, which drops a leading "The" ("The Pearl Lagoon" -> pearl_lagoon): the
            # old hand-rolled match missed every "The ..." zone and read it as obtainable from level 1
            if _zk(zn) != zone_key and zn.lower().replace(" ", "_").replace("'", "") != zone_key:
                continue
            lv = []
            for t in [zd.get("open_zone", {})] + list(zd.get("subzones", {}).values()) \
                    + list(zd.get("caves", {}).values()):
                for n in t.get("creatures", {}):
                    r = creatures.get(n, {}).get("level_range")
                    if r:
                        lv += list(r)
            if lv:
                return min(lv)
        return 1

    for zkey, v in pools.items():
        floor = zone_floor(zkey)
        for mid in v.get("table", {}):
            first[mid] = min(first[mid], floor)
    # Drop tables carry their own bands in the source.
    for mod in ("entities/skinning_drops.py", "entities/cloth_drops.py", "entities/meat_drops.py"):
        src = (ROOT / mod).read_text(encoding="utf-8")
        for lo, _hi, tbl in re.findall(r"\((\d+),\s*(\d+),\s*(\{[^}]*\})\)", src):
            for mid in re.findall(r'"([a-z_]+)"', tbl):
                first[mid] = min(first[mid], int(lo))
    # A BAND IS NOT A PROMISE. Both drop modules filter high tiers out of every roll below level 60
    # (entities/material_tiers), so reading the bands alone reports tiers as obtainable that the
    # world will not hand anybody until then. Ask the module, do not re-derive it.
    from entities.material_tiers import HIGH_TIER, HIGH_TIER_FLOOR
    for mid in HIGH_TIER:
        first[mid] = max(first.get(mid, HIGH_TIER_FLOOR), HIGH_TIER_FLOOR)
    return first


ITEM_KINDS = {"armor", "weapon", "consumable", "bag"}
TERMINAL_TYPES = {"upgrade_kit", "kit"}


def _recipe_index():
    """{material: [recipe, ...]} for everything that consumes it, plus each recipe's output."""
    consumers = defaultdict(list)

    def scan(recipes, origin):
        if not isinstance(recipes, dict):
            return
        for rid, r in recipes.items():
            if not isinstance(r, dict):
                continue
            for m in (r.get("inputs") or {}):
                consumers[m].append((rid, r))

    for f in sorted(ROOT.glob("data/*/recipes.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "professions" in d:
            for _p, b in d["professions"].items():
                if isinstance(b, dict):
                    scan(b.get("recipes", {}), f)
        else:
            scan(d.get("recipes", d), f)
    sm = json.loads((ROOT / "data/gathering/smelting_recipes.json").read_text(encoding="utf-8"))
    scan(sm.get("recipes", sm), "smelting")
    return consumers


_CONSUMERS = None


def _output_of(r):
    """(kind, material_id) for a recipe, coping with smelting's bare-string output."""
    o = r.get("output")
    if isinstance(o, str):
        return "material", o
    o = o or {}
    return o.get("kind"), o.get("material_id")


def _reaches_item(mat, seen=None):
    global _CONSUMERS
    if _CONSUMERS is None:
        _CONSUMERS = _recipe_index()
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))
    mats = mats.get("materials", mats)
    seen = seen if seen is not None else set()
    for rid, r in _CONSUMERS.get(mat, []):
        if rid in seen:
            continue
        seen.add(rid)
        kind, nxt = _output_of(r)
        if kind in ITEM_KINDS:
            return True
        if nxt:
            if mats.get(nxt, {}).get("material_type") in TERMINAL_TYPES:
                return True
            if _reaches_item(nxt, seen):
                return True
    return False


def main():
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))
    mats = mats.get("materials", mats)
    used, produced = recipe_graph()
    first = obtainable()
    show_all = "--all" in sys.argv

    inband = {m: lv for m, lv in first.items() if lv <= LEVEL_CAP}
    dead = sorted((lv, m) for m, lv in inband.items() if m not in used and m not in produced)

    # CONSUMED SOMEWHERE IS NOT THE SAME AS LEADING ANYWHERE. The check above only asks whether some
    # recipe takes the material. Four cloths passed it while the chain they fed - cloth to BOLT to
    # nothing - never reached a wearable item, because the bolt-to-armour ladder stopped at Silk.
    # So this walks the chain instead and asks whether it ends at something a player can equip, use
    # or carry. An upgrade kit counts as an ending: a kit is applied to gear, it was never meant to
    # be an input, and treating it as a dead end flags the whole kit ladder as broken.
    stranded = sorted((lv, m) for m, lv in inband.items() if not _reaches_item(m))
    forward = sorted((lv, m) for m, lv in first.items()
                     if lv > LEVEL_CAP and m not in used and m not in produced)

    print(f"== {len(mats)} materials, {len(used)} consumed by a recipe, "
          f"{len(first)} obtainable in the world\n")
    print(f"IN REACH (first obtainable at or below level {LEVEL_CAP}): {len(inband)}")
    print(f"  of those, with no recipe that consumes them: {len(dead)}")
    for lv, m in dead:
        print(f"     from level {lv:>2}   {m:<28}{mats.get(m, {}).get('material_type', '?')}")

    print(f"\nFORWARD TIERS (first obtainable above {LEVEL_CAP}): {len(forward)} unused")
    if show_all:
        for lv, m in forward:
            print(f"     from level {lv:>2}   {m}")
    else:
        print("  (not a failure - these are ladders authored past the level cap. --all to list)")

    print("\n== every profession has somewhere to spend its own output")
    by_prof = defaultdict(lambda: [0, 0])
    for m, data in mats.items():
        p = data.get("profession")
        if not p:
            continue
        by_prof[p][0] += 1
        if m in used:
            by_prof[p][1] += 1
    for p in sorted(by_prof):
        n, u = by_prof[p]
        print(f"  {p:<18}{u:>3}/{n:<4} of its materials are consumed somewhere")

    print(f"\n== of the {len(inband)} in reach, {len(stranded)} never reach an item a player can use")
    for lv, m in stranded:
        print(f"     from level {lv:>2}   {m}")

    print()
    if stranded:
        print(f"FAIL ({len(stranded)})")
        for lv, m in stranded:
            print(f"  - {m} is obtainable from level {lv} and no chain of recipes turns it into "
                  f"anything a player can equip, use or carry")
        return 1
    if dead:
        print(f"FAIL ({len(dead)})")
        for lv, m in dead:
            print(f"  - {m} drops from level {lv} and no recipe anywhere consumes it")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
