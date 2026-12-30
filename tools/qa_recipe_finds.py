#!/usr/bin/env python3
"""The places' own patterns (world/recipe_finds.py, tools/build_recipe_finds.py) actually reach a player.

    PYTHONPATH=. python3 tools/qa_recipe_finds.py

  1. every holder is real (a creature that spawns, a cache that exists) and every pattern builds a scroll;
  2. nothing hidden holds one: no hidden zone or hidden creature, and none of the places Kyle keeps for himself;
  3. a rare's pattern drops at its chance and a dungeon boss's at its own, and a creature with none drops nothing;
  4. the exclusive patterns are out of the anonymous pool, the rest still in it;
  5. a hidden cache with a pattern hands it over beside its item, once.
"""
import contextlib
import io
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))


def findings():
    from world import recipe_finds as F
    from world.recipe_manager import make_recipe_scroll, all_recipes_by_source
    from world.difficulty import dungeon_bosses
    from world.hidden_zones import creature_kinds
    from build_recipe_finds import holders, LEFT_ALONE
    bad = []
    d = F.data()
    if len(d.get("creatures", {})) < 500 or len(d.get("caches", {})) < 100:
        bad.append(f"only {len(d.get('creatures', {}))} creatures and {len(d.get('caches', {}))} caches hold a pattern")
    real = {(k, h[1]) for h in holders() for k in [h[0]]}
    keys = {key for _k, key in real}
    # Thunvald's hunts stand out in the open and every one of them carries a pattern (tools/build_thunvald_crafting.py)
    keys |= {n for i, f in json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"].items() if i.startswith("thf_") for n in (f.get("waves") or [[]])[0]}
    for who, rid in list(d["creatures"].items()) + list(d["caches"].items()):
        if who not in keys:
            bad.append(f"{who} holds a pattern but isn't a holder (gone, hidden, or left alone)")
        if make_recipe_scroll(rid) is None:
            bad.append(f"{who}'s pattern {rid} doesn't build a scroll")
    hk = creature_kinds()
    for who in d["creatures"]:
        if who in hk:
            bad.append(f"{who} is a hidden creature and holds a pattern")
    secrets = {s["id"]: s for s in json.loads((ROOT / "data/world/secrets.json").read_text(encoding="utf-8"))["secrets"]}
    for sid in d["caches"]:
        if LEFT_ALONE.search(secrets.get(sid, {}).get("zone", "")):
            bad.append("a cache in a place kept for Kyle holds a pattern")

    class Mob:
        def __init__(self, name):
            self.name = name
    db = set(dungeon_bosses())
    rare = next((n for n in d["creatures"] if n not in db), None)
    boss = next((n for n in d["creatures"] if n in db), None)
    rng = random.Random(7)
    got = sum(1 for _ in range(4000) if F.roll_creature(Mob(rare), rng=rng))
    if not 0.2 < got / 4000 < 0.3:
        bad.append(f"a rare's pattern dropped {got / 4000:.0%} of the time, not about {F.RARE_CHANCE:.0%}")
    got = sum(1 for _ in range(4000) if F.roll_creature(Mob(boss), rng=rng))
    if not 0.09 < got / 4000 < 0.16:
        bad.append(f"a dungeon boss's pattern dropped {got / 4000:.0%} of the time, not about {F.BOSS_CHANCE:.0%}")
    if F.roll_creature(Mob("Nobody At All"), rng=random.Random(1)):
        bad.append("a creature with no pattern dropped one")

    import entities.recipe_drops as RD
    RD._POOL = None
    pool = {rid for _s, rid in RD._pool()}
    ex = F.exclusive_ids()
    if pool & ex:
        bad.append(f"{len(pool & ex)} exclusive patterns are still in the anonymous pool")
    if len(pool) < 300:
        bad.append(f"the anonymous pool is down to {len(pool)} patterns")
    lost = set(all_recipes_by_source("drop")) - pool - F.found_ids()
    if lost:
        bad.append(f"{len(lost)} drop patterns are in neither the pool nor a place")

    from world.chest_manager import ChestManager
    from world.secrets import get_secrets
    sid = next(iter(d["caches"]))
    s = secrets[sid]
    c = s["cache"]

    class Tiles:
        name = s["zone"]

        def set_tile(self, *a):
            pass
    cm = ChestManager()
    with contextlib.redirect_stdout(io.StringIO()):
        get_secrets()
        item = cm.open_secret_cache(Tiles(), c["x"], c["y"], 40)
    if item is None or cm.last_bonus is None or cm.last_bonus.name != make_recipe_scroll(d["caches"][sid]).name:
        bad.append("a cache with a pattern didn't hand it over beside its item")
    if cm.open_secret_cache(Tiles(), c["x"], c["y"], 40) is not None:
        bad.append("a cache opened twice")
    return bad


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        bad = findings()
    if bad:
        print("FAIL")
        for b in bad:
            print("  -", b)
        return 1
    print("recipe finds OK: rares, bosses and caches hand over their own patterns, nothing hidden holds one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
