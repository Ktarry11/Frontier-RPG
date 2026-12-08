"""
QA: leveling gear isn't one stat roll under a hundred names (Kyle, 8 Dec 2026: "I suggest going through leveling gear
too bro. It's systemic tbh"; tools/pass_leveling_variety.py).

For quest rewards, dungeon boss drops and crafted gear from item level 20 to 59:
  1. at most 5% of the pieces share their exact stats with a differently named piece of the same slot, armour or
     weapon, and level;
  2. no one stat mix holds more than 15% of a source's pieces, and each source uses at least 25 mixes;
  3. the procedural reward sets aren't all cloth caster, leather agility, mail caster, plate strength.
"""
import collections
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    import pass_leveling_variety as P
    bad = []
    items = P.gear_items()
    for src in ("quest", "boss", "recipe"):
        groups = collections.defaultdict(set)
        ids = collections.Counter()
        n = 0
        for _path, _doc, owner, it in items:
            if not owner.startswith(src) or not P.MIN_LEVEL <= int(it.get("item_level") or 0) <= P.MAX_LEVEL:
                continue
            n += 1
            groups[P.sig(it)].add(it.get("name"))
            if it.get("identity"):
                ids[it["identity"]] += 1
        if not n:
            continue
        clones = sum(len(v) for v in groups.values() if len(v) > 1)
        if clones > n * 0.05:
            bad.append(f"{src}: {clones} of {n} leveling pieces share their exact stats with another name")
        top, c = ids.most_common(1)[0] if ids else (None, 0)
        if c > n * 0.15:
            bad.append(f"{src}: {top} is {c} of {n} pieces")
        if len(ids) < 25:
            bad.append(f"{src}: only {len(ids)} stat mixes")
    from world.quest import varied_plan
    plans = {tuple(varied_plan("chest", f"q{i}")) for i in range(40)}
    wplans = {tuple(varied_plan("weapon", f"q{i}")) for i in range(40)}
    if len(plans) < 8 or len(wplans) < 15:
        bad.append(f"procedural reward sets come in only {len(plans)} armour and {len(wplans)} weapon shapes")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("leveling variety OK: quest, boss and crafted gear at 20-59 aren't clones, and the stat mixes spread")
    return 0


if __name__ == "__main__":
    sys.exit(main())
