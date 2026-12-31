#!/usr/bin/env python3
"""Whole dungeon runs on normal: every pack and every boss in the order a tank would pull them, health and mana carried.

    PYTHONPATH=. python3 tools/sim_dungeon_runs.py [--runs 3] [--only "Wailing Caverns,..."] [--shard 0/2]
                                                  [--json out.json]

Kyle, 5 Dec 2026, after the boss sweep (tools: every boss alone, fresh, at its level): "Now I guess we need to screen
Dungeons". A playtester had walked into Mutanus low on mana; a boss on a full bar is not what a party meets.

THE RUN. The dungeon's real map and spawns (CaveSpawnManager.populate, as ZoneManager does on entry). From the
entrance the tank pulls the nearest pack left, walking the real path to it; bosses are pulled where they stand. A pull
is a real fight (tools/sim_viability.fight, the standard five at the dungeon's top level, geared), but everyone keeps
the health and mana they had: walking regenerates at the game's out-of-combat rate (Character.
tick_out_of_combat_regen, 0.1 s a tile). Between pulls the dead are raised at a quarter health if the healer lives.
A wipe ends the run there.

TWO PARTIES.
  chain    walks straight into the next pull. Since 5 Dec 2026 recruits drink for themselves under 40% mana
           (world/recruit_upkeep.py): the best vendor drink of their level, for only as long as the walk and the
           looting take (LOOT_SECONDS), since the next pull breaks it. The player's character (the tank) doesn't.
  rests    eats and drinks back to full whenever anyone is under 60% health or a mana user under 60% mana, and always
           before a boss: what a player does who feeds the party from the bags (F and Q).
Both play carelessly in the fight itself (sim_viability POLICY careless): this measures the dungeon, not the tactics.

REPORTED per dungeon and party: runs cleared, where wipes happened, the healer's mana walking into each boss, and the
median actions per party member on a trash pull and a boss.
"""
import argparse
import collections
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

SECONDS_PER_TILE = 0.1
LOOT_SECONDS = 8.0
RECRUIT_DRINK_BELOW = 0.40
#: the vendor drinks (data/consumables), (level, mana restored, seconds): a recruit drinks the best of its level
DRINKS = [(1, 420, 20), (10, 736, 22), (20, 1391, 24), (30, 2101, 26), (38, 2861, 30), (46, 3854, 34), (55, 5357, 38)]


GEAR = "geared"


def drink_for(level):
    return max((d for d in DRINKS if d[0] <= level), key=lambda d: d[0])
REST_BELOW = float(os.environ.get("REST_BELOW", 0.6))
RAISE_AT = 0.25


def bfs(t, start):
    dist = {start: 0}
    q = collections.deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in dist and 0 <= n[0] < t.width and 0 <= n[1] < t.height and t.is_walkable(*n):
                dist[n] = dist[(x, y)] + 1
                q.append(n)
    return dist


def route(t, spawns):
    """Greedy nearest-pull-first from the entrance -> [(spawn, tiles walked to it)]."""
    portals = [(x, y) for y in range(t.height) for x in range(t.width) if t.interaction_layer[y][x] == "portal"]
    walk = [(x, y) for y in range(t.height) for x in range(t.width) if t.is_walkable(x, y)]
    if not walk:
        return []
    here = min(walk, key=lambda p: min(((p[0] - a) ** 2 + (p[1] - b) ** 2 for a, b in portals), default=0))
    left = list(spawns)
    out = []
    while left:
        dist = bfs(t, here)

        def d(s):
            return min((dist.get((m[0], m[1]), 10 ** 6) for m in s.members), default=10 ** 6)
        nxt = min(left, key=d)
        out.append((nxt, d(nxt) if d(nxt) < 10 ** 6 else 0))
        here = (nxt.x, nxt.y) if t.is_walkable(nxt.x, nxt.y) else here
        left.remove(nxt)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--only", default="")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--gear", default="geared", help="the party's gear (tools/sim_endgame.py): h71 is raid gear, which is what anybody in Thunvald has got")
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    global GEAR
    GEAR = args.gear
    import sim_endgame as SE
    import sim_viability as V
    from entities.loot_generator import LootGenerator
    from tools.build_fast_exits import load_world
    from world.cave_spawns import CaveSpawnManager
    from world.zone_classification import DUNGEONS
    with SE.quiet():
        zones = load_world()
        gen = LootGenerator()
    from world.creature_manager import CreatureManager
    with SE.quiet():
        cm = CreatureManager()
    levels = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))
    levels = levels.get("zones") or levels
    V.BUFFS, V.CONSUMABLES, V.POLICY = True, False, "careless"

    # keep the health and mana a pull is started with (sim_viability.prepull fills everyone up after the buffs).
    # Carried as FRACTIONS of the bar: the party buffs raise maximum health 25-40%, so a raw number taken before
    # them started every pull at about 70%.
    real_prepull = V.prepull
    carried = {}

    def prepull(chars, engine):
        real_prepull(chars, engine)
        for c in chars:
            if id(c) in carried:
                hp, mp = carried[id(c)]
                c.current_health = int(c.health * hp)
                if getattr(c, "mana", 0):
                    c.current_mana = int(c.mana * mp)
    V.prepull = prepull

    only = [s.strip() for s in args.only.split(",") if s.strip()]
    k, n = (int(x) for x in args.shard.split("/"))
    # --only may also name a cave (11 Dec 2026, the sea's caves): its trash is laid out the way a dungeon's is, which
    # stands in for the trash a party meets walking through it
    names = ([d for d in only if d in zones and getattr(zones[d], "is_cave", False)] if only
             else [d for d in DUNGEONS if d in zones])
    names = sorted(names)[k::n]
    out = {}
    for name in names:
        t = zones[name]
        lv = levels.get(name)
        top = min(60, (lv[1] if lv else 60))
        res = {"level": top}
        for party_kind in ("chain", "rests"):
            runs = []
            for rep in range(args.runs):
                random.seed(1000 * rep + 7)
                csm = CaveSpawnManager(cm)
                try:
                    with SE.quiet():
                        csm.populate(t, getattr(t, "region", None), boss_position=getattr(t, "boss_position", None),
                                     boss_positions=getattr(t, "boss_positions", None), place_trash=True)
                except Exception as e:                       # noqa: BLE001
                    runs.append({"error": f"populate: {type(e).__name__}: {e}"[:200]})
                    break
                if not csm.spawns:
                    runs.append({"error": "no spawns"})
                    break
                with SE.quiet():
                    chars = [V.make(s, r, top, GEAR, gen) for r, s in SE.PARTY]
                for i, c in enumerate(chars):
                    c.name = f"P{i}"
                roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
                healer = next(c for c, (r, _s) in zip(chars, SE.PARTY) if r == "healer")
                for c in chars:
                    carried[id(c)] = (1.0, 1.0)
                log = {"pulls": [], "bosses": {}, "wiped_at": None, "deaths": 0}
                for sp, tiles in route(t, csm.spawns):
                    # walking there
                    for c in chars:
                        hp, mp = carried[id(c)]
                        if hp <= 0:
                            continue
                        c.current_health, c.in_combat = max(1, int(c.health * hp)), False
                        if getattr(c, "mana", 0):
                            c.current_mana = int(c.mana * mp)
                        try:
                            c.tick_out_of_combat_regen(tiles * SECONDS_PER_TILE, True)
                        except Exception:                    # noqa: BLE001
                            pass
                        carried[id(c)] = (c.current_health / max(1, c.health),
                                          c.current_mana / max(1, c.mana) if getattr(c, "mana", 0) else 1.0)
                    if party_kind == "chain":
                        _lv, amount, secs = drink_for(top)
                        for c in chars[1:]:
                            hp, mp = carried[id(c)]
                            if hp > 0 and getattr(c, "mana", 0) and mp < RECRUIT_DRINK_BELOW:
                                got = amount / secs * min(secs, tiles * SECONDS_PER_TILE + LOOT_SECONDS)
                                carried[id(c)] = (hp, min(1.0, mp + got / c.mana))
                    if party_kind == "rests" and sp.is_boss:
                        for c in chars:
                            if carried[id(c)][0] > 0:
                                carried[id(c)] = (1.0, 1.0)
                    if party_kind == "rests":
                        def low(x):
                            hp, mp = carried[id(x)]
                            return hp > 0 and (hp < REST_BELOW or mp < REST_BELOW)
                        if any(low(x) for x in chars):
                            for c in chars:
                                if carried[id(c)][0] > 0:
                                    carried[id(c)] = (1.0, 1.0)
                    # pulling it
                    with SE.quiet():
                        foes = []
                        for (_mx, _my, mname, mlv) in sp.members:
                            mlevel = mlv or cm.creatures[mname]["level_range"][-1]
                            f = SE.spawn(cm, mname, mlevel, False) if cm.creatures[mname].get("is_boss") \
                                else cm.spawn_creature(mname, level=mlevel)
                            f.location_type = "cave"
                            foes.append(f)
                    if sp.is_boss:
                        log["bosses"][sp.creature_name] = round(carried[id(healer)][1], 2)
                    for c in chars:
                        c.current_health = max(0, int(c.health * carried[id(c)][0]))
                    try:
                        with SE.quiet():
                            won, d, turns, _ = V.fight(chars, roles, foes)
                    except Exception as e:                   # noqa: BLE001
                        log["error"] = f"{sp.creature_name}: {type(e).__name__}: {e}"[:200]
                        break
                    living = sum(1 for c in chars if c.current_health > 0)
                    log["pulls"].append({"boss": bool(sp.is_boss), "who": sp.creature_name, "n": len(foes),
                                         "won": bool(won), "actions": round(turns / 5, 1), "dead": 5 - living})
                    if not won:
                        log["wiped_at"] = ("boss: " if sp.is_boss else "trash: ") + sp.creature_name
                        break
                    log["deaths"] += 5 - living
                    for c in chars:
                        carried[id(c)] = (max(0, c.current_health) / max(1, c.health),
                                          c.current_mana / max(1, c.mana) if getattr(c, "mana", 0) else 1.0)
                    if healer.current_health > 0:
                        for c in chars:
                            if carried[id(c)][0] <= 0:
                                carried[id(c)] = (RAISE_AT, RAISE_AT)
                log["cleared"] = log["wiped_at"] is None and "error" not in log
                runs.append(log)
            res[party_kind] = runs
        out[name] = res
        r = res.get("chain", [])
        print(f"{name:40} L{top:2} chain {sum(1 for x in r if x.get('cleared'))}/{len(r)} "
              f"rests {sum(1 for x in res.get('rests', []) if x.get('cleared'))}/{len(res.get('rests', []))} "
              f"{[x.get('wiped_at') or x.get('error') for x in r if not x.get('cleared')]}", flush=True)
        if args.json:
            Path(args.json).write_text(json.dumps(out), encoding="utf-8")


if __name__ == "__main__":
    main()
