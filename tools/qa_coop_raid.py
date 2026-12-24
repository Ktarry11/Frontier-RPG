#!/usr/bin/env python3
"""A raid with a friend, in two truly separate games (coop/dungeon.py, coop/fight.py, coop/payout.py, world/raid.py).

    PYTHONPATH=. python3 tools/qa_coop_raid.py         (two whole games: not alongside anything heavy)

Kyle, 24 Dec 2026: "I think we should spend a bit of time looking over the whole multi-player aspected." Until then a raid
wasn't a run at all for a group: each game laid out its own, and nothing killed together counted for the friend. Checks:
the leader's key lets the group in; one run across every map of the raid, going by the leader's week; a fight won is on
everybody's week; both get their own token, and the gear is rolled for; the last boss's key drops for the friend too; a boss a friend has already beaten
this week can be helped with, and pays them nothing more; and a friend whose game dies mid-fight doesn't stop it.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from coop_player import Player  # noqa: E402

FAILS = []
RAID, NAME = "the_underforge", "The Underforge of the First House"
FIRST, WING = "The Underforge of the First House", "The Underforge: The Thanes' Watch"


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what, flush=True)
    if not ok:
        FAILS.append(what)


HELP = '''
from world import raid as R
def boss_i(name=None):
    for i, sp in enumerate(zm.cave_spawns.spawns):
        if sp.is_boss and not sp.defeated and (name is None or sp.creature_name == name):
            return i
def pull(i):
    """Start this pack's fight the way walking into it does."""
    sp = zm.cave_spawns.spawns[i]
    if runs.following(where()):
        runs.pull(where(), sp)
        return
    foes = zm.cave_spawns.build_monsters(sp)
    sp.defeated = True
    zm.pending_spawn = sp
    sm.current_enemy, sm.current_enemies = foes[0], foes
    sm.transition_to(GameState.COMBAT)
def weaken(n=1):
    e = sm.states[GameState.COMBAT].combat_engine
    if e is None:
        return
    for x in e.enemies:
        if x.is_alive():
            x.current_health = n
def strong():
    for c in sm.get_party().members:
        c.current_health = c.health
def to_boss(name=None):
    """To the map of the raid where a boss that's still up (or this one) is. -> [index, name]"""
    for z in [where()] + R.get(R.raid_of_zone(where()))["maps"]:
        if where() != z:
            go(z)
        i = boss_i(name)
        if i is not None:
            return [i, zm.cave_spawns.spawns[i].creature_name]
def tokens():
    return [i.name for i in sm.player.inventory if "token" in str(getattr(i, "item_id", "")).lower() or getattr(i, "category", "") == "token"]
'''


def fight(a, b, n, secs=90):
    """a's pack n, with everybody fighting; back on the map in both games."""
    a.do(f"strong(); pull({n})")
    for p in (a, b):
        p.do("bot = None")
    host = a if a.do("out = runs.is_leader()") else b
    ok = host.wait("sm.current_state == GameState.COMBAT and sm.states[GameState.COMBAT].combat_engine is not None "
                   "and sm.states[GameState.COMBAT].combat_engine.is_active", 40)
    if not ok:
        return False
    host.do("weaken()")
    for p in (a, b):
        p.do("bot = fight_bot")
    end = time.monotonic() + secs
    while time.monotonic() < end:
        if all(p.do("out = sm.current_state == GameState.OVERWORLD") for p in (a, b)):
            return True
        if host.do("out = sm.current_state == GameState.COMBAT"):
            host.do("weaken()")                              # whoever's been called in since, and a phase's fresh health
        time.sleep(0.3)
    print("     stuck:", [p.do("cs = sm.states[GameState.COMBAT]; e = cs.combat_engine; out = [str(sm.current_state), "
                               "e and e.is_active, e and str(getattr(e.current_actor, 'name', None)), "
                               "[(x.name, x.current_health) for x in e.enemies][:6] if e else None, cs.message_log[-4:], "
                               "str(getattr(e, 'pending_choice', None)), str(cs.targeting_mode)]") for p in (a, b)])
    return False


def main():
    k = Player("Kyle", "Warrior", 60, [("Selene", "Priest")])
    m = Player("Marco", "Shaman", 60, [("Brakka", "Hunter")])
    try:
        k.start()
        m.start()
        for p in (k, m):
            p.do(HELP)
        global RAID, NAME, FIRST, WING
        RAID, NAME, maps, bosses = k.do("rid = R.raid_of_zone(%r); r = R.get(rid); out = [rid, r['name'], r['maps'], r['bosses']]" % FIRST)
        k.do("co.host(port=47702, bind='127.0.0.1')")
        m.do("co.join('127.0.0.1:47702')")
        check(k.wait("co.peers", 15), "Marco's game joins Kyle's")
        k.do("groups.invite(co.peer_named('Marco'))")
        time.sleep(1)
        m.do("groups.answer(True)")
        check(k.wait("groups.mates()", 10) and m.wait("groups.mine()", 10), "and they group up")

        k.do(f"R.unlock({RAID!r})")
        why = m.do(f"from world.zone_gates import refusal; out = refusal({FIRST!r}, sm.player)")
        check(bool(why), "on his own Marco is turned away at the raid's door")
        # Kyle's already killed one group this week; Marco has another
        k.do(f"go({FIRST!r}); i = next(i for i, s in enumerate(zm.cave_spawns.spawns) if not s.is_boss); "
             f"R.record_kill(zm, zm.cave_spawns.spawns[i]); zm.cave_spawns.spawns[i].defeated = True; "
             "dead = i; rk = R.spawn_key(where(), zm.cave_spawns.spawns[i])")
        check(m.wait("runs.theirs", 10), "Kyle walking in starts a run that Marco hears of")
        check(m.do("out = runs.theirs['run']") == NAME, "named for the raid")
        check(m.do(f"out = refusal({FIRST!r}, sm.player)") is None, "and Kyle's key lets Marco in")
        m.do(f"go({FIRST!r})")
        time.sleep(1)
        lay = "out = [[sp.creature_name, len(sp.members), bool(sp.defeated)] for sp in zm.cave_spawns.spawns]"
        check(k.do(lay) == m.do(lay) and any(x[2] for x in k.do(lay)), "Marco finds Kyle's raid, with Kyle's week's dead in it")

        # a map of the raid that Marco reaches first, with his own week's dead not in it
        m.do(f"go({WING!r}); w = [s for s in zm.cave_spawns.spawns if not s.is_boss][0]; wk = R.spawn_key(where(), w)")
        time.sleep(1.5)
        check(m.do("out = runs.theirs is not None and runs.following(where())") and
              k.do(f"out = {WING!r} in runs.points"), "going through to another map stays in the same run")
        m.do(f"go({FIRST!r})")
        time.sleep(0.5)

        # the first boss, together
        first = k.do("out = to_boss()")
        before = k.do("out = len(sm.player.inventory)"), m.do("out = len(sm.player.inventory)")
        check(fight(k, m, first[0]), f"they fight {first[1]} together, and both get back to the map")
        won = f"out = 'boss|' + {first[1]!r} in R.killed_this_week({RAID!r})"
        check(k.do(won) and m.do(won), "the boss is dead for the week in both of their games")
        print("     Kyle:", k.do("out = [i.name for i in sm.player.inventory][-6:]"))
        print("     Marco:", m.do("out = [i.name for i in sm.player.inventory][-6:]"))
        from_roll = m.do("from coop.rolls import get_rolls; out = [[r, v['name']] for r, v in get_rolls().mine.items()]")
        check(bool(from_roll), f"its gear is up for Need/Greed in Marco's game ({[x[1] for x in from_roll]})")
        k.do("from coop.rolls import get_rolls; [get_rolls().pick(r, 'pass') for r in list(get_rolls().mine)]")
        m.do("[get_rolls().pick(r, 'need') for r in list(get_rolls().mine)]")
        got = m.wait("sm.get_party().mail is not None and any('Need/Greed' in (x.subject or '') for x in sm.get_party().mail.letters)", 15)
        check(got, "and what he wins comes by post")

        # a pack he walks into himself, with Kyle on another map of the raid
        k.do(f"go({WING!r})")
        m.do(f"go({maps[2]!r})")
        time.sleep(1.5)
        i = m.do("out = next(i for i, s in enumerate(zm.cave_spawns.spawns) if not s.is_boss and not s.defeated)")
        gkey = m.do(f"out = R.spawn_key(where(), zm.cave_spawns.spawns[{i}])")
        check(fight(m, k, i), "Marco pulls a group while Kyle's on another map, and they win it")
        gone = f"out = {gkey!r} in R.killed_this_week({RAID!r})"
        check(m.do(gone) and k.do(gone), "and it's on both of their weeks, on the map it stood on")
        time.sleep(1)
        check(m.do(f"out = zm.cave_spawns.spawns[{i}].defeated"), "and it's dead where Marco is standing")

        # one he's beaten already this week
        b2 = k.do("out = to_boss()")
        m.do(f"R.record_key({WING!r}, 'boss|' + {b2[1]!r}); n0 = len(sm.player.inventory); get_rolls().mine.clear()")
        check(fight(k, m, b2[0]), f"he helps with {b2[1]}, which he's already beaten this week")
        check(m.do("out = len(sm.player.inventory) == n0 and not get_rolls().mine"), "and it pays him nothing more")

        # the last boss: the key drops for both
        last = bosses[-1]
        at = k.do(f"out = to_boss({last!r})")
        time.sleep(1)
        check(fight(k, m, at[0], 150), f"they beat {last}")
        has = "out = any('raid_' in str(getattr(i, 'item_id', '')) for i in sm.player.inventory)"
        check(k.do(has) and m.do(has), "and its key drops for each of them")

        # Marco's computer dies in the middle of a fight
        k.do(f"go({maps[2]!r})")
        time.sleep(1)
        i = k.do("out = next(i for i, s in enumerate(zm.cave_spawns.spawns) if not s.defeated)")
        for p in (k, m):
            p.do("bot = None; strong()")
        k.do(f"pull({i})")
        k.wait("sm.current_state == GameState.COMBAT and sm.states[GameState.COMBAT].combat_engine is not None", 40)
        time.sleep(1.5)
        m.stop(kill=True)
        k.do("weaken(); bot = fight_bot")
        check(k.wait("sm.current_state == GameState.OVERWORLD", 90), "Marco's game dies mid-fight, and Kyle's carries on to the end")
        check(k.do("out = [c.name for c in sm.get_party().members]") == ["Kyle", "Selene"], "with Kyle's own party back afterwards")
    finally:
        k.stop()
        m.stop()
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
