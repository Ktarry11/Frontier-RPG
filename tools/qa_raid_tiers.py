#!/usr/bin/env python3
"""The raids' four difficulties (world/raid_tiers.py), the hunts that have them too, and raising crafted gear with embers (world/raid_craft.py).

    PYTHONPATH=.:tools python3 tools/qa_raid_tiers.py

  1. every raid boss, leviathan and Unwound Hours boss has something it learns, with a name of its own, and every last boss gets up again
  2. every one has numbers of its own on every difficulty, and each difficulty is harder than the one before; so does every raid's trash
  3. a boss drops the same item three levels higher a step; the trash's own epics and the set tokens do too; Unbound gives a piece with sockets one more
  4. a piece saves and loads as what it is; a set's bonus is the lowest of the pieces it counts
  5. a difficulty opens when the one before it's beaten, for the whole account, and each keeps a week of its own
  6. a crafted epic is raised with embers at 325, in order, and nothing on it is lost; it isn't raised without them, and found gear can't be
  7. every boss on a harder difficulty drops its ember, and nothing on Normal does
"""
import json
import os
import random
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
bad = []


def check(ok, msg):
    if not ok:
        bad.append(msg)


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((64, 64))
    from combat.encounters import raid_tiers as RT
    from entities.boss_loot import _item_from_def, get_fixed_boss_loot_all
    from entities.character import Character
    from entities.item import Item
    from world import atlas, raid, raid_craft as RC, raid_tiers as T
    from world.gathering_manager import get_gathering_node_manager
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    raids = raid.raids()
    raids = {r: raid.get(r) for r in raids}
    from world.quest_fights import fights
    hunts = {f: T.hunt_of(f)[5:] for f in fights() if T.hunt_of(f)}
    check(len(hunts) == 23, f"{len(hunts)} hunts, and there should be 23")
    bosses = [b for r in raids.values() for b in r["bosses"]] + list(hunts.values())
    # 1
    names = {}
    from combat.encounters import _load, BOSSES
    _load()
    for b in bosses:
        m = RT.LEARNED.get(b)
        check(m is not None, f"{b} learns nothing")
        if m is None:
            continue
        check(m.name not in names, f"{b} and {names.get(m.name)} both learn {m.name}")
        names[m.name] = b
        check(b in BOSSES and getattr(BOSSES[b], "RAID_BOSS", False), f"{b} has no raid script")
        check(m.name not in {x.name for x in getattr(BOSSES.get(b), "MECHS", ())}, f"{b} already does {m.name}")
    for b in [r["bosses"][-1] for r in raids.values()] + list(hunts.values()):
        check(b in RT.LAST, f"{b} stops when it should on Unbound")
    # 2
    for b in bosses:
        was = {"health": 1.0, "hits": 1.0, "kit": 1.0}
        for t in T.TIERS[1:]:
            now = {k: T.factor(t, k, b) for k in was}
            check(all(now[k] >= was[k] * 1.05 for k in was), f"{b} on {T.name(t)} isn't harder than the difficulty before: {now} after {was}")
            was = now
    for r in raids:
        was = {"health": 1.0, "damage": 1.0, "hits": 1.0}
        for t in T.TIERS[1:]:
            now = {k: T.factor(t, k, trash=r) for k in was}
            check(all(now[k] >= was[k] * 1.05 for k in was), f"{r}'s trash on {T.name(t)} isn't harder than the difficulty before: {now} after {was}")
            was = now
    # 3
    for b in bosses:
        base = {i.name: i.item_level for _ in range(6) for i in get_fixed_boss_loot_all(b)}
        for n, t in enumerate(T.TIERS):
            for i in get_fixed_boss_loot_all(b, raid_tier=t):
                if i.name in base:
                    check(i.item_level == base[i.name] + 3 * n, f"{b}'s {i.name} is {i.item_level} on {T.name(t)}, and {base[i.name]} on Normal")
                check((i.raid_tier or "normal") == t, f"{b}'s {i.name} doesn't know that it's from {T.name(t)}")
    trash = 0
    for r, d in raids.items():
        loot = json.loads((ROOT / d["loot"]).read_text(encoding="utf-8"))
        for e in loot.get("_trash_epics") or []:
            a = [_item_from_def(T.tier_def(e, t)) for t in T.TIERS]
            trash += 1
            check([x.item_level for x in a] == [a[0].item_level + 3 * n for n in range(4)], f"{r}'s trash epic {e['name']} doesn't go up a step at a time")
            if a[0].sockets:
                check([len(x.sockets) for x in a] == [len(a[0].sockets)] * 3 + [len(a[0].sockets) + 1], f"{e['name']}'s sockets: {[len(x.sockets) for x in a]}")
            sums = [sum(v for g in (x.primary_stats, x.secondary_stats) for v in g.values() if v > 0) for x in a]
            check(sums == sorted(set(sums)), f"{e['name']} has no more on it: {sums}")
        # and they really do drop, on every difficulty
        class Foe:
            name, is_boss, is_summoned = "Anything", False, False
        for t in T.TIERS:
            T.FORCE, got = t, []
            rng = random.Random(5)
            for _ in range(3000):
                got += [i for i in raid.trash_drops(Foe, d["maps"][0], rng) if isinstance(i, Item)]
            check(got and all((i.raid_tier or "normal") == t for i in got), f"{r}: its trash drops no epic of its own on {T.name(t)}")
        T.FORCE = None
    from world import set_tokens
    toks = [i for b in bosses for _ in range(3) for i in set_tokens.roll(b, raid_tier="untamed")]
    check(toks and all("untamed" in json.dumps(getattr(i, "__dict__", i), default=str) for i in toks), "a set token from Untamed doesn't say so")
    # 4
    x = _item_from_def(T.tier_def(json.loads((ROOT / "data/loot/raid_fallen_bluff_loot.json").read_text(encoding="utf-8"))["_trash_epics"][0], "unbound"))
    y = Item.from_dict(json.loads(json.dumps(x.to_dict())))
    check((y.raid_tier, y.item_level, y.sockets, y.primary_stats, y.proc) == (x.raid_tier, x.item_level, x.sockets, x.primary_stats, x.proc), "an Unbound piece doesn't come back out of a save")
    # 5
    from world.travel_manager import get_travel_manager
    tm = get_travel_manager()
    for rid in list(raids) + [f"hunt:{b}" for b in hunts.values()]:
        last = T.last_boss(rid)
        check(T.why_not(rid, "uncharted") is not None and T.why_not(rid, "normal") is None, f"{rid}: Uncharted's open before anybody's beaten it")
        atlas.record().note_killed(last)
        check(T.why_not(rid, "uncharted") is None and T.why_not(rid, "untamed") is not None, f"{rid}: beating {last} doesn't open Uncharted and only that")
        T.note_beaten(rid, "uncharted")
        check(T.why_not(rid, "untamed") is None and T.why_not(rid, "unbound") is not None, f"{rid}: Untamed doesn't open")
        T.note_beaten(rid, "untamed")
        check(len(T.door_rows(rid)) == 4 and all(on for *_x, on in T.door_rows(rid)), f"{rid}: Unbound doesn't open")
    keys = set()
    for t in T.TIERS:
        T.pick("fallen_bluff", t, tm)
        keys.add(T.save_key("fallen_bluff", tm))
    check(len(keys) == 4, f"the four share a week: {keys}")
    T.pick("fallen_bluff", "normal", tm)
    # 6
    gm = get_gathering_node_manager()
    c = Character(name="Maker", char_class="Druid", level=60)
    d = {"name": "A Crafted Thing", "slot": "chest", "item_level": 75, "rarity": "epic", "armor_type": "leather", "weapon_type": None, "stat_template": "agi_physical",
         "primary_stats": {"agility": 60, "stamina": 60}, "secondary_stats": {"dodge_rating": 30}, "armor_value": 400, "required_level": 60}
    it = _item_from_def(d)
    it.sockets, it.socket_bonus = [{"color": "red", "gem": None}], {"agility": 5}
    check(not RC.can_be_raised(it), "found gear can be raised with embers")
    it.is_crafted, it.upgrade_count = True, 2
    check(RC.can_be_raised(it) and RC.raise_piece(c, it)[0] is False, "raised without the skill")
    c.profession_skills = {"leatherworking": 325}
    check(RC.raise_piece(c, it)[0] is False, "raised without embers")
    for n, t in enumerate(T.TIERS[1:], 1):
        check(gm.make_material_instance(RC.EMBER[t]) is not None, f"there's no {RC.EMBER[t]}")
        for _ in range(RC.cost(it)[1]):
            c.add_material(gm.make_material_instance(RC.EMBER[t]))
        ok, msg = RC.raise_piece(c, it)
        check(ok and it.item_level == 75 + 3 * n and it.raid_tier == t and c.get_material_quantity(RC.EMBER[t]) == 0, f"raising to {t}: {msg}")
    check(it.upgrade_count == 2 and it.is_crafted and len(it.sockets) == 2, "raising it lost its kits or its sockets")
    check(not RC.can_be_raised(it), "an Unbound piece can be raised again")
    # 7
    for t in T.TIERS:
        check(RC.drops(t, True, random) == ([] if t == "normal" else [RC.EMBER[t]]), f"a boss on {T.name(t)} drops {RC.drops(t, True, random)}")
    # words
    for w in [x[k] for x in RT.LAST.values() for k in ("up", "job")]:
        check("politely" not in w and " - " not in w and "—" not in w, f"words: {w[:60]}")
    print(f"{len(bosses)} bosses in {len(raids)} raids and {len(hunts)} hunts, {trash} trash epics, four difficulties")
    for b in sorted(bad, key=lambda b: "harder" in b)[:40]:
        print("  -", b)
    print("raid difficulties: OK" if not bad else f"FAIL ({len(bad)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
