#!/usr/bin/env python3
"""What feels off? The numbers a player lives with, each beside the others of its own level.

    PYTHONPATH=. python3 tools/feel.py [--part prices,crafting,quests,steps,hits] [--top 25]

Kyle, 24 Dec 2026: "Can monkey's register things that feel off. Like prices, costs of crafting, quest drops? Spawn rate? How hard things
are being hit etc". Nothing here is a rule. It finds the ones that sit far from the rest, for somebody to look at.

  prices     anything a shop sells for less than it buys it back for (free money); a thing priced far off others of its kind and level
  crafting   anything that sells to a vendor for more than its bought materials cost (a money machine); what makes nothing worth its cost
  quests     how many kills a fetch asks for at its real drop rates; coin and experience far off others of that level
  steps      steps between fights in each zone, from the zone's own rates and how much of it is a subzone
  hits       one same-level fight for a tank, a fighter and a caster against every open-world creature: the biggest bite, the turns, who dies
"""
import argparse
import collections
import contextlib
import io
import json
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
OUT = {}


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def off(rows, key, value, name, times=4.0, least=6, band=lambda x: x):
    """The rows whose value is more than `times` over or under the median of their own group."""
    by = collections.defaultdict(list)
    for r in rows:
        if value(r) and value(r) > 0:
            by[key(r)].append(r)
    out = []
    for k, rs in by.items():
        if len(rs) < least:
            continue
        mid = statistics.median(value(r) for r in rs)
        for r in rs:
            x = value(r) / mid if mid else 1
            if x > times or x < 1 / times:
                out.append((max(x, 1 / x), x, k, mid, r))
    return sorted(out, key=lambda t: -t[0])


def say(title, rows, top):
    OUT[title] = rows
    print(f"\n## {title}: {len(rows)}")
    for r in rows[:top]:
        print("  - " + r)
    if len(rows) > top:
        print(f"    ... and {len(rows) - top} more")


def coin(c):
    from entities.coins import coins
    return coins(int(c))


# ------------------------------------------------------------------------------------------------ prices
def shelves():
    """[(vendor, thing, its price)] from every shop's real shelf, the way its screen makes it."""
    from world.vendor_manager import get_vendor_manager
    from ui.screens.vendor_screen import VendorScreen
    from tools.shot_screen import StubSM
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from entities.character import Character
    from entities.party import Party
    hero = Character(name="Kyle", char_class="Warrior", level=60)
    sm = StubSM(hero, Party(hero))
    out = []
    for v in get_vendor_manager().vendors.values():
        try:
            s = VendorScreen(sm, v)
            if s._barter():
                continue
            for i in s.vendor_inventory:
                out.append((v, i, s._unit_price(i)))
        except Exception as e:                                  # noqa: BLE001
            OUT.setdefault("errors", []).append(f"{v.name}: {type(e).__name__} {e}")
    return out


def prices(top):
    with quiet():
        rows = shelves()
    print(f"{len(rows)} things on {len({id(v) for v, _i, _p in rows})} shelves" + (f"; {len(OUT['errors'])} shops fell over: {OUT['errors'][:3]}" if OUT.get("errors") else ""))
    free = sorted({f"{getattr(i, 'name', i)}: bought for {coin(p)}, sells back for {coin(getattr(i, 'sell_price', 0) or 0)} ({v.name})"
                   for v, i, p in rows if p and (getattr(i, "sell_price", 0) or 0) > p})
    say("sold for less than a shop pays for it (free money)", free, top)
    gone = sorted({f"{getattr(i, 'name', i)} ({v.name})" for v, i, p in rows if not p})
    say("free on the shelf", gone, top)
    gear = {(i.name, p): (v, i, p) for v, i, p in rows if hasattr(i, "item_level") and hasattr(i, "slot")}
    bad = off(gear.values(), lambda r: (r[1].rarity, (r[1].item_level or 1) // 5), lambda r: r[2], None, 5)
    say("gear priced far off its item level and quality", [f"{r[1].name} (item level {r[1].item_level} {r[1].rarity}, {r[0].name}): {coin(r[2])}, others {coin(mid)}" for _w, _x, _k, mid, r in bad], top)
    same = collections.defaultdict(list)
    for v, i, p in rows:
        if not hasattr(i, "slot"):
            same[getattr(i, "name", "")].append((p, v.name))
    say("one thing at very different prices", [f"{n}: {coin(min(ps)[0])} at {min(ps)[1]}, {coin(max(ps)[0])} at {max(ps)[1]}" for n, ps in sorted(same.items(), key=lambda t: -max(t[1])[0] / max(1, min(t[1])[0]))
                                               if max(ps)[0] > 2.2 * max(1, min(ps)[0]) and max(ps)[0] > 20], top)
    return rows


# ------------------------------------------------------------------------------------------------ crafting
def crafting(top, rows=None):
    with quiet():
        rows = rows or shelves()
        from world.crafting_manager import get_crafting_manager
        from world.gathering_manager import get_gathering_node_manager
        from world.market import catalog as C
        cm, gm = get_crafting_manager(), get_gathering_node_manager()
    shop = {}
    for _v, i, p in rows:
        for k in (getattr(i, "material_id", None), getattr(i, "consumable_id", None)):
            if k and p:
                shop[k] = min(p, shop.get(k, 1 << 60))
    made, machine, loss, ok = [], [], [], 0
    for prof, rid, r in C.recipes():
        with quiet():
            try:
                thing = cm._make_output(r)
            except Exception as e:                              # noqa: BLE001
                OUT.setdefault("errors", []).append(f"{rid}: {type(e).__name__} {e}")
                continue
        if thing is None or isinstance(thing, list):
            continue
        n = r.get("count", 1) or 1
        back = (getattr(thing, "sell_price", 0) or 0) * n
        worth = {m: (gm.make_material_instance(m).sell_price or 0) if gm.make_material_instance(m) else 0 for m in r.get("inputs") or {}}
        raw = sum(worth[m] * q for m, q in r["inputs"].items())
        bought = sum(shop[m] * q for m, q in r["inputs"].items()) if all(m in shop for m in r["inputs"]) else None
        ok += 1
        if bought and back > bought:
            machine.append((back / bought, f"{r.get('name', rid)} ({prof} {r.get('skill_required', 0)}): {coin(bought)} of shop goods sells for {coin(back)}"))
        made.append((prof, r, thing, back, raw))
        if raw > 0 and back < raw * .2 and r["output"]["kind"] in ("armor", "weapon", "fixed"):
            loss.append((raw / max(1, back), f"{r.get('name', rid)} ({prof} {r.get('skill_required', 0)}): materials would vendor for {coin(raw)}, it vendors for {coin(back)}"))
    print(f"{ok} recipes made once")
    say("a money machine: shop goods in, more coin out", [t for _w, t in sorted(machine, reverse=True)], top)
    say("gear worth a fifth of its materials or less", [t for _w, t in sorted(loss, reverse=True)], top)
    bad = off(made, lambda t: (t[1]["output"]["kind"], t[0], int(t[1].get("skill_required") or 0) // 40), lambda t: t[4], None, 6)
    say("material cost far off the same trade's recipes at that skill", [f"{t[1].get('name')} ({t[0]} {t[1].get('skill_required', 0)}): {coin(t[4])} of materials, others {coin(mid)}" for _w, _x, _k, mid, t in bad], top)
    many = sorted(((max(t[1]["inputs"].values()), t) for t in made if t[1].get("inputs") and max(t[1]["inputs"].values()) > 24), key=lambda x: -x[0])
    say("more than 24 of one material", [f"{t[1].get('name')} ({t[0]} {t[1].get('skill_required', 0)}): {t[1]['inputs']}" for _n, t in many], top)


# ------------------------------------------------------------------------------------------------ quests
def quests(top):
    from sim_campaign import World, quest_level
    w = World()
    kills, pay, xp, none = [], [], [], []
    from world.gathering_manager import get_gathering_node_manager  # noqa: F401
    for q in w.quests:
        lv = quest_level(q)
        n = 0
        for o in q.get("objectives") or []:
            c = int(o.get("count") or 1)
            if o.get("type") in ("kill", "kill_boss"):
                n += c
            elif o.get("type") == "fetch":
                src = w.droppers.get(o.get("target"), [])
                if src:
                    best = max(ch for _c, ch in src)
                    n += c / max(.001, best)
                    if best < .2:
                        none.append((best, f"{q['title']} (level {lv}): {o.get('target')} drops {best:.0%} of the time, {c} wanted"))
        if n:
            kills.append((n, f"{q['title']} (level {lv}, {q.get('zone')}): about {n:.0f} kills"))
        if q.get("reward_exp"):
            xp.append((q, lv))
        coins_ = q.get("reward_copper") or q.get("reward_gold") or q.get("reward_money") or 0
        if coins_:
            pay.append((q, lv, coins_))
    print(f"{len(w.quests)} quests, {len(kills)} that ask for kills, a middling one {statistics.median(k for k, _t in kills):.0f}")
    say("over 28 kills for one quest", [t for n, t in sorted(kills, reverse=True) if n > 28], top)
    say("a drop under one in five", [t for _b, t in sorted(none)], top)
    bad = off(xp, lambda t: t[1] // 3, lambda t: t[0]["reward_exp"], None, 3.5)
    say("experience far off its level", [f"{q['title']} (level {lv}, {q.get('zone')}): {q['reward_exp']}, others {mid:.0f}" for _w, _x, _k, mid, (q, lv) in bad], top)
    bad = off(pay, lambda t: t[1] // 3, lambda t: t[2], None, 4)
    say("coin far off its level", [f"{q['title']} (level {lv}, {q.get('zone')}): {coin(c)}, others {coin(mid)}" for _w, _x, _k, mid, (q, lv, c) in bad], top)


# ------------------------------------------------------------------------------------------------ steps
def steps(top):
    with quiet():
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
    rate = zm.ENCOUNTER_CHANCE
    rows, rnd = [], random.Random(4)
    from world.hidden_zones import is_hidden
    from sim_campaign import World
    w = World()
    for z in sorted(w.enc):
        if is_hidden(z) or z not in zm.zones:
            continue
        with quiet():
            try:
                zm.transition_to_zone(z, via_portal=False)
            except Exception:                                   # noqa: BLE001
                continue
        t = zm.current_zone
        tot = n = 0
        for _ in range(1500):
            zm.player_x, zm.player_y = rnd.randrange(t.width), rnd.randrange(t.height)
            if not t.is_walkable(zm.player_x, zm.player_y):
                continue
            tot += rate.get(zm.get_location_context()[0], .02)
            n += 1
        if n:
            rows.append((n / tot, z, t.width * t.height))
    mid = statistics.median(r[0] for r in rows)
    print(f"{len(rows)} open zones: a fight every {mid:.0f} steps in a middling one, from {min(rows)[0]:.0f} to {max(rows)[0]:.0f}")
    say("fights come thickest", [f"{z}: every {s:.0f} steps" for s, z, _a in sorted(rows)[:12]], top)
    say("fights are rarest", [f"{z}: every {s:.0f} steps" for s, z, _a in sorted(rows, reverse=True)[:12]], top)


# ------------------------------------------------------------------------------------------------ hits
def hits(top, shard="1/1", fights=2):
    import sim_viability as V
    from sim_campaign import World
    from entities.loot_generator import LootGenerator
    import pygame
    pygame.init()
    with quiet():
        gen = LootGenerator()
        w = World()
    who = (("warrior_protection", "tank"), ("rogue_combat", "dps"), ("mage_frost", "dps"))
    made, rows = {}, []
    names = sorted(n for n in w.where)
    a, b = map(int, shard.split("/"))
    for name in names[a - 1::b]:
        zone = w.where[name][0][0]
        foe = w.spawn(name, zone)
        if foe is None:
            continue
        lv = max(1, min(60, foe.level))
        for spec, role in who:
            key = (spec, lv)
            with quiet():
                if key not in made:
                    made[key] = V.make(spec, role, lv, "geared", gen)
                c = made[key]
                bite = turns = left = 0
                dead = 0
                for i in range(fights):
                    random.seed(f"{name}{spec}{i}")
                    c.current_health = c.health
                    if getattr(c, "mana", 0):
                        c.current_mana = c.mana
                    for x in c.get_learned_abilities():
                        x.turns_remaining = 0
                    foe = w.spawn(name, zone, level=lv)
                    big = [0]
                    real = c.take_damage

                    def felt(*p, _real=real, **k):
                        before = c.current_health
                        r = _real(*p, **k)
                        big[0] = max(big[0], before - c.current_health)
                        return r
                    c.take_damage = felt
                    try:
                        won, _d, t, hp = V.fight([c], {id(c): role}, [foe])
                    except Exception as e:                      # noqa: BLE001
                        OUT.setdefault("errors", []).append(f"{name} v {spec}: {type(e).__name__} {e}")
                        continue
                    finally:
                        del c.take_damage
                    bite = max(bite, big[0] / max(1, c.health))
                    turns += t / fights
                    left += hp.get(c.name, 0) / fights
                    dead += not won
            rows.append(dict(name=name, zone=zone, level=lv, spec=spec, bite=bite, turns=turns, left=left, dead=dead / fights, boss=bool(getattr(foe, "is_boss", False))))
    Path(f"/tmp/hits_{a}.json").write_text(json.dumps(rows), encoding="utf-8")
    hits_say(rows, top)


def hits_say(rows, top):
    small = [r for r in rows if not r["boss"]]
    print(f"{len({r['name'] for r in rows})} creatures, {len(rows)} match-ups; ordinary ones take {statistics.median(r['turns'] for r in small):.0f} turns, "
          f"bite {statistics.median(r['bite'] for r in small):.0%} of your health at the worst and leave you {statistics.median(r['left'] for r in small):.0%}")
    for lo in range(1, 61, 10):
        b = [r for r in small if lo <= r["level"] < lo + 10]
        if b:
            print(f"   level {lo:2}-{lo + 9}: turns {statistics.median(r['turns'] for r in b):4.1f}, worst bite {statistics.median(r['bite'] for r in b):4.0%}, "
                  f"health left {statistics.median(r['left'] for r in b):4.0%}, lost {statistics.mean(r['dead'] for r in b):4.0%}")
    f = lambda r: f"{r['name']} (level {r['level']}, {r['zone']}) v {r['spec']}: bite {r['bite']:.0%}, {r['turns']:.0f} turns, {r['left']:.0%} left"  # noqa: E731
    say("ordinary creatures that take over 45% of your health in one go", [f(r) for r in sorted(small, key=lambda r: -r["bite"]) if r["bite"] > .45], top)
    lost = collections.Counter()
    for r in small:
        lost[(r["name"], r["level"], r["zone"])] += r["dead"]
    say("ordinary creatures that beat somebody of their own level", [f"{n} (level {lv}, {z}): {c:.1f} of 3" for (n, lv, z), c in lost.most_common() if c >= 1], top)
    say("over in two turns or less", sorted({r["name"] for r in small if r["turns"] <= 2 and r["level"] > 5}), top)
    say("over 14 turns", [f(r) for r in sorted(small, key=lambda r: -r["turns"]) if r["turns"] > 14], top)
    say("harmless: under 3% a bite", sorted({f"{r['name']} (level {r['level']})" for r in small if r["bite"] < .03}), top)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="prices,crafting,quests,steps,hits")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--shard", default="1/1")
    a = ap.parse_args()
    parts, rows = a.part.split(","), None
    if "prices" in parts:
        rows = prices(a.top)
    if "crafting" in parts:
        crafting(a.top, rows)
    if "quests" in parts:
        quests(a.top)
    if "steps" in parts:
        steps(a.top)
    if "hits" in parts:
        hits(a.top, a.shard)
    if OUT.get("errors"):
        say("things that fell over", OUT["errors"], a.top)


if __name__ == "__main__":
    main()
