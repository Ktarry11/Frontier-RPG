#!/usr/bin/env python3
"""Is the level-60 endgame a challenge but not a wall? A party of five through the real engine.

    PYTHONPATH=. python3 tools/sim_endgame.py [--content normal60,heroic] [--configs fresh,fresh_buffed,...]
                                              [--sample 40] [--fights 2] [--seed 1] [--json out.json]

Kyle, 29 Nov 2026: "My goal is a game that is a challenge but not frustrating. New content requires buffs and proper
skills or strategies... like you can't just get lvl 60 and steamroll raids and heroics. So a proper end game."

The party is tools/sim_viability's standard five (Protection Warrior, Holy Priest, Fire Mage, Combat Rogue,
Marksmanship Hunter) playing its sensible-but-plain rotation: the healer heals under 80%, everyone uses defensives under
60%, nobody reads a boss's intent. If THAT party walks through something, a real player will too.

CONTENT
  normal60   every five-player dungeon boss at level 54 or higher, at its own level, normal difficulty
  heroic_trash  a three-monster pull of each dungeon's trash, heroic
  heroic     every dungeon boss (all 54 dungeons), spawned the way a heroic run spawns it: level 60, elite
             (world/heroic.active() switched on around the spawn, so the heroic row and boss rows all apply)

CONFIGS (party gear and preparation; every config is level 60)
  fresh          rare item level 60 (a fresh 60 in dungeon blues), no stances, buffs or consumables
  fresh_buffed   the same gear, stances, aspects and long party buffs on
  fresh_full     the same gear, buffs on, the best elixir, food and oil for each role
  h66            rare item level 66 (heroic boss gear), buffs on
  h66_full       the same, with the full consumable loadout
  t1             epic item level 75 (T1 sets), buffs, consumables and enchants
  fresh_prepared fresh blues, buffs, consumables, every slot enchanted (the crafting-savvy fresh 60)
  h66_prepared   heroic gear, the same

THE TARGET (Kyle's words, turned into numbers to argue with):
  normal60  fresh_buffed   wins most fights, a death now and then
  heroic    fresh          should mostly fail: you can't walk in fresh and steamroll
  heroic    fresh_full     winnable, but it costs: some wipes, deaths common
  heroic    h66            comfortable, a death sometimes
  heroic    t1             easy (the raids are the next wall)

It measures; it does not tune. Read the per-boss outliers before touching a multiplier.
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
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import sim_matrix as M        # noqa: E402
import sim_viability as V     # noqa: E402

M.GEAR.setdefault("fresh", ("rare", 0))
M.GEAR.setdefault("green", ("uncommon", 0))
M.GEAR.setdefault("h66", ("rare", 6))
M.GEAR.setdefault("h71", ("epic", 11))     # what somebody has on for a prestige 1 heroic, and h73 for a Mythic +1 or a prestige 5 heroic
M.GEAR.setdefault("h73", ("epic", 13))
M.GEAR.setdefault("h83", ("epic", 23))     # what the quests of Thunvald's step 4 leave you in, for its heroics
M.GEAR.setdefault("t1", ("epic", 15))      # T1 is item level 75 since 7 Dec 2026

CONFIGS = {
    # (gear tier, class buffs, consumables, enchants)
    "fresh": ("fresh", False, False),
    "green_buffed": ("green", True, False),       # a levelling group: at-level greens, class buffs
    "fresh_buffed": ("fresh", True, False),
    "fresh_full": ("fresh", True, True),
    "h66": ("h66", True, False),
    "h66_full": ("h66", True, True),
    "h71_full": ("h71", True, True),
    "h73_full": ("h73", True, True),
    "h83_full": ("h83", True, True),
    "t1": ("t1", True, True, True),
    "fresh_prepared": ("fresh", True, True, True),
    "h66_prepared": ("h66", True, True, True),
}


def enchant_all(c, role):
    """Every slot that takes one gets the enchantment that suits the role best (world/enchanting.py): what a player
    with an enchanter friend wears. Same stat weights as the consumable picker."""
    from world import enchanting as EN
    w = V.consumable_weights(c, role)
    allx = EN.data().get("enchants", EN.data())
    eq = getattr(c, "equipment", None)
    slots = getattr(eq, "slots", None) or {}
    done = 0
    for slot, item in list(slots.items()):
        if item is None:
            continue
        groups = EN.groups_for(item)
        best, score = None, 0
        for eid, e in allx.items():
            if e.get("group") not in groups or (e.get("level") or 0) > c.level or e.get("faction"):
                continue
            sc = sum(v * w.get(k, 0) for k, v in (e.get("stats") or {}).items() if isinstance(v, (int, float)))
            if e.get("proc"):
                sc = max(sc, 40)
            if sc > score:
                best, score = eid, sc
        if best:
            item.enchant_id = best
            done += 1
    if hasattr(c, "_sync_equipment_procs"):
        c._sync_equipment_procs()
    c._recalculate_derived_stats()
    return done
#: bosses fought together: spawning one spawns the other
TWINS = {"Pourmaster Ilka": "Pourmaster Dov"}
#: level bands the normal-dungeon report splits by
BANDS = [(10, 24), (25, 39), (40, 49), (50, 54), (55, 57), (58, 60)]
PARTY = [("tank", V.BASE_PARTY["tank"]), ("healer", V.BASE_PARTY["healer"])] + \
        [("dps", s) for s in V.BASE_PARTY["dps"]]


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def dungeon_bosses(cm):
    """[(dungeon, boss, level)] for every non-hidden boss in a five-player dungeon."""
    from world.zone_classification import DUNGEONS
    from world.hidden_zones import creature_kinds
    hid = creature_kinds()
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
    names = set(DUNGEONS)
    seen, out = set(), []

    def walk(node, key):
        if isinstance(node, dict):
            nm = node.get("name") or key
            if isinstance(node.get("creatures"), dict) and nm in names:
                for c in node["creatures"]:
                    info = cm.creatures.get(c) or {}
                    if info.get("is_boss") and c not in hid and c not in seen and info.get("level_range"):
                        seen.add(c)
                        out.append((nm, c, int(info["level_range"][1])))
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    return out


def spawn(cm, boss, level, heroic):
    from world import heroic as H
    real = H.active
    try:
        if heroic:
            H.active = lambda *a, **k: True
        with quiet():
            foe = cm.spawn_creature(boss, level=level)
    finally:
        H.active = real
    foe.location_type = "cave"
    return foe


def dungeon_trash(cm):
    """{dungeon: [trash names]} for the five-player dungeons (not hidden, not bosses)."""
    from world.zone_classification import DUNGEONS
    from world.hidden_zones import creature_kinds
    hid = creature_kinds()
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
    names, out = set(DUNGEONS), {}

    def walk(node, key):
        if isinstance(node, dict):
            nm = node.get("name") or key
            if isinstance(node.get("creatures"), dict) and nm in names:
                for c in node["creatures"]:
                    info = cm.creatures.get(c) or {}
                    if not info.get("is_boss") and c not in hid and info.get("level_range"):
                        out.setdefault(nm, set()).add(c)
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    return {k: sorted(v) for k, v in out.items()}


def one(cm, gen, boss, level, heroic, cfg, pack=None, rep=0, party_level=60, zone=None):
    """One fight. pack: a list of trash names to pull instead of the boss. The gear rolls are seeded from the boss
    and the repeat number (common random numbers), so fresh, h66 and t1 meet the same item mixes: the gear's own
    random spread (a T1 tank anywhere from 3,900 to 8,500 health) buried the difference between tiers."""
    import zlib
    random.seed(zlib.crc32(f"{boss}|{rep}".encode()))
    tier, buffs, cons, *rest = CONFIGS[cfg]
    V.BUFFS, V.CONSUMABLES = buffs, cons
    with quiet():
        chars = [V.make(s, r, party_level, tier, gen) for r, s in PARTY]
        if rest and rest[0]:
            for c, (r, _s) in zip(chars, PARTY):
                enchant_all(c, r)
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    roles = {id(c): r for c, (r, _s) in zip(chars, PARTY)}
    foes = [spawn(cm, n, level, heroic) for n in pack] if pack else [spawn(cm, boss, level, heroic)]
    if not pack and boss in TWINS:
        # a twin fight pulls both (the Pourmasters are one fight)
        foes.append(spawn(cm, TWINS[boss], level, heroic))
    if zone:
        from world.difficulty import apply_health
        for f in foes:
            f.spawn_zone = zone
            apply_health(f)
    won, deaths, turns, hp = V.fight(chars, roles, foes)
    return won, deaths, turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", default="normal60,heroic")
    ap.add_argument("--configs", default=",".join(CONFIGS))
    ap.add_argument("--sample", type=int, default=0, help="heroic: this many bosses at random (0 = all)")
    ap.add_argument("--fights", type=int, default=1)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--only", help="comma list of boss names (or ; separated when a name has a comma)")
    ap.add_argument("--policies", default="plain", help="comma list of careless, plain, smart (sim_viability.POLICY)")
    ap.add_argument("--heroic-health", type=float, help="try this heroic health multiplier instead of the file's")
    ap.add_argument("--heroic-damage", type=float, help="try this heroic damage multiplier instead of the file's")
    ap.add_argument("--boss-health", type=float, help="try this heroic BOSS health multiplier (heroic -> boss)")
    ap.add_argument("--boss-damage", type=float, help="try this heroic BOSS damage multiplier (heroic -> boss)")
    ap.add_argument("--windup-power", type=float)
    ap.add_argument("--windup-every", type=int)
    ap.add_argument("--ramp", help="try a dungeon_ramp: JSON for monster_difficulty.json's dungeon_ramp")
    ap.add_argument("--json")
    args = ap.parse_args()
    if args.ramp:
        import world.difficulty as D
        real_t = D.table
        ramp = json.loads(args.ramp)
        base = real_t()
        base["dungeon_ramp"] = ramp
        D.table = lambda: base
    if args.heroic_health or args.heroic_damage or args.boss_health or args.boss_damage or args.windup_power or args.windup_every:
        import world.difficulty as D
        real_table = D.table
        cached = real_table()

        def table():
            t = dict(cached)
            h = dict(t.get("heroic") or {})
            if args.heroic_health:
                h["health"] = args.heroic_health
            if args.heroic_damage:
                h["damage"] = args.heroic_damage
            b = dict(h.get("boss") or {})
            if args.boss_health:
                b["health"] = args.boss_health
            if args.boss_damage:
                b["damage"] = args.boss_damage
            h["boss"] = b
            w = dict(h.get("windup") or {})
            if args.windup_power:
                w["power"] = args.windup_power
            if args.windup_every:
                w["every"] = args.windup_every
            h["windup"] = w
            t["heroic"] = h
            return t
        D.table = table
    random.seed(args.seed)
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    with quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    allb = dungeon_bosses(cm)
    if args.only:
        # ";" separates when a name has a comma in it ("Jen'shala, the House Favourite")
        want = {n.strip() for n in args.only.split(";" if ";" in args.only else ",") if n.strip()}
        allb = [b for b in allb if b[1] in want]
    rows = []
    for content in args.content.split(","):
        packs = {}
        plevel = {}
        if content == "normal":
            # every dungeon boss at its own level, the party at that level too (an at-level group)
            pool = [(d, b, lv, False) for d, b, lv in allb if b not in TWINS.values()]
            plevel = {b: lv for d, b, lv in allb}
        elif content == "normal_trash":
            rng = random.Random(args.seed)
            trash = dungeon_trash(cm)
            pool = []
            for d in sorted(trash):
                key = f"{d}: pack"
                names = [rng.choice(trash[d]) for _ in range(V.PULL["dungeon"])]
                lv = max(int((cm.creatures[n].get("level_range") or [1, 1])[1]) for n in names)
                packs[key] = names
                plevel[key] = lv
                pool.append((d, key, lv, False))
            if args.sample and len(pool) > args.sample:
                pool = rng.sample(pool, args.sample)
        elif content == "normal60":
            pool = [(d, b, lv, False) for d, b, lv in allb if lv >= 54]
        elif content == "heroic_trash":
            rng = random.Random(args.seed)
            trash = dungeon_trash(cm)
            pool = []
            for d in sorted(trash):
                key = f"{d}: pack"
                packs[key] = [rng.choice(trash[d]) for _ in range(V.PULL["dungeon"])]
                pool.append((d, key, 60, True))
            if args.sample and len(pool) > args.sample:
                pool = rng.sample(pool, args.sample)
        else:
            pool = [(d, b, 60, True) for d, b, _lv in allb if b not in TWINS.values()]
            if args.sample and len(pool) > args.sample:
                pool = random.Random(args.seed).sample(pool, args.sample)
        for cfg, pol in [(c, p) for p in args.policies.split(",") for c in args.configs.split(",")]:
            V.POLICY = pol
            res = []
            for d, b, lv, hero in pool:
                for rep in range(args.fights):
                    try:
                        won, deaths, turns = one(cm, gen, b, lv, hero, cfg, packs.get(b), rep, plevel.get(b, 60), d if content.startswith("normal") else None)
                    except Exception as e:                   # noqa: BLE001
                        print(f"  {b}: {type(e).__name__}: {e}")
                        continue
                    res.append(dict(content=content, config=cfg, policy=pol, dungeon=d, boss=b, won=won,
                                    deaths=deaths, turns=turns, level=lv))
            rows += res
            if not res:
                continue
            w = sum(r["won"] for r in res) / len(res)
            clean = sum(r["won"] and r["deaths"] == 0 for r in res) / len(res)
            dd = statistics.mean(r["deaths"] for r in res if r["won"]) if any(r["won"] for r in res) else 5
            t = statistics.median(r["turns"] for r in res)
            if content in ("normal", "normal_trash"):
                for lo, hi in BANDS:
                    sub = [r for r in res if lo <= r["level"] <= hi]
                    if sub:
                        ww = sum(r["won"] for r in sub) / len(sub)
                        cl = sum(r["won"] and r["deaths"] == 0 for r in sub) / len(sub)
                        tt = statistics.median(r["turns"] for r in sub)
                        print(f"   {content} {pol:8} {cfg:13} levels {lo:2}-{hi:2}  fights {len(sub):3}  win {ww:5.0%}  "
                              f"no deaths {cl:5.0%}  median party turns {tt:.0f}", flush=True)
            print(f"{content:9} {pol:8} {cfg:13} fights {len(res):4}  win {w:5.0%}  no deaths {clean:5.0%}  "
                  f"deaths when won {dd:3.1f}  median party turns {t:.0f}", flush=True)
    if args.json:
        Path(args.json).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
