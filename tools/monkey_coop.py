#!/usr/bin/env python3
"""Two monkeys in one co-op game: two whole games on one line, both played at random (tools/monkey_play.py), while this
program keeps throwing them together: grouping, walking into the same places, dungeon and raid runs, trades, mail, town
visits, shared quests, and lines that drop and come back.

    bash tools/monkey_copy.sh /tmp/mkc && cd /tmp/mkc && PYTHONPATH=. python3 tools/monkey_coop.py --seed 1 --minutes 8

What breaks in either game is written to --out-0.txt and --out-1.txt. A game that stops answering is a failure too.
"""
import argparse
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from coop_player import Player  # noqa: E402

SETUP = '''
import sys
from tools.monkey_play import Monkey, Ear
mk = Monkey(%d, %r)
open(mk.out, "w", encoding="utf-8").close()
mk.attach(sm, zm, screen)
sys.stdout = sys.stderr = Ear(mk)
mk.fill_bags()
sm.get_party().add_currency(5000000)
def bot():
    if fights.guest is not None or fights.hosting is not None:
        if mk.rng.random() < 0.7:
            try:
                fight_bot()
            except Exception:
                mk.caught("fight_bot")
            return
    mk.one()
def x():
    from coop.exchange import get_exchange
    return get_exchange()
def friend():
    return next(iter(co.peers.values()), None)
def safe(what, f):
    mk.trail.append("co-op " + what)
    try:
        return f()
    except Exception:
        mk.caught("co-op " + what)
def weak():
    e = sm.states[GameState.COMBAT].combat_engine
    for f in (e.enemies if e else []):
        if f.is_alive():
            f.current_health = max(1, f.current_health // 6)
def home():
    if sm.current_state != GameState.COMBAT:
        sm.current_state = GameState.OVERWORLD
    for c in sm.get_party().members:
        c.current_health = c.health
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--minutes", type=float, default=6)
    ap.add_argument("--port", type=int, default=47750)
    ap.add_argument("--out", default="/tmp/monkey_coop")
    a = ap.parse_args()
    if (ROOT / ".git").exists():
        raise SystemExit("Run it on a copy: bash tools/monkey_copy.sh DIR")
    rng = random.Random(a.seed)
    from smoke_play_all_classes import all_classes
    cl = sorted(all_classes())
    lv = rng.choice([12, 30, 45, 60, 60])
    ps = [Player(n, rng.choice(cl), lv, [(f"{n[0]}pal", rng.choice(cl)), (f"{n[0]}mate", rng.choice(cl))]) for n in ("Kyle", "Marco")]
    k, m = ps
    did = {}
    try:
        for i, p in enumerate(ps):
            p.start()
            p.do(SETUP % (a.seed * 10 + i, f"{a.out}-{i}.txt"))
        k.do(f"co.host(port={a.port}, bind='127.0.0.1')")
        join = f"co.join('127.0.0.1:{a.port}')"
        m.do(join)
        k.wait("co.peers", 15)
        zones = k.do("from coop.dungeon import run_of; out = [[z, bool(run_of(z))] for z in sorted(zm.zones)]")
        runs, land = [z for z, r in zones if r], [z for z, r in zones if not r]
        for p in ps:
            p.do("globals()['bot'] = bot")

        def group():
            k.do("safe('invite', lambda: friend() and groups.invite(friend()))")
            time.sleep(0.6)
            m.do("safe('answer', lambda: groups.answer(True))")

        def together():
            z = rng.choice(runs if rng.random() < 0.6 else land)
            for p in rng.sample(ps, 2):
                p.do(f"home(); safe('to ' + {z!r}, lambda: go({z!r}))")
                time.sleep(0.4)

        def pull():
            p = rng.choice(ps)
            p.do("""
home()
def _pull():
    live = [i for i, s in enumerate(zm.cave_spawns.spawns) if not s.defeated]
    if not live or sm.current_state != GameState.OVERWORLD: return
    sp = zm.cave_spawns.spawns[mk.rng.choice(live)]
    if runs.following(where()): return runs.pull(where(), sp)
    foes = zm.cave_spawns.build_monsters(sp); sp.defeated = True; zm.pending_spawn = sp
    if foes:
        sm.current_enemy, sm.current_enemies = foes[0], foes
        sm.transition_to(GameState.COMBAT)
safe('pull', _pull)
""")

        def weaken():
            for p in ps:
                p.do("safe('weak', weak)")

        def trade():
            for p in ps:
                p.do("home(); safe('to town', lambda: go('Orgrimmar', 60, 60))")
            time.sleep(0.5)
            k.do("safe('ask trade', lambda: friend() and x().ask_trade(friend()))")
            time.sleep(0.6)
            m.do("safe('answer trade', lambda: x().answer(True))")
            time.sleep(0.4)
            for p in ps:
                p.do("safe('offer', lambda: [x().put_up(i) for i in list(sm.player.inventory)[:mk.rng.randint(0, 3)]]); safe('coin', lambda: x().set_copper(mk.rng.randint(0, 5000)))")
            time.sleep(0.4)
            for p in rng.sample(ps, 2):
                p.do("safe('accept', lambda: x().accept())")

        def post():
            rng.choice(ps).do("""
def _post():
    f = friend()
    if f is None or not sm.player.inventory: return
    from world.market import goods as G
    it = mk.rng.choice(sm.player.inventory)
    if G.can_trade(it):
        good = G.pack(it); sm.player.inventory.remove(it)
        x().send_mail(f.name, 'For you', 'Here.', [good], 100)
safe('post', _post)
""")

        def drop():
            who = rng.choice(ps)
            if who is m or rng.random() < 0.5:
                m.do("safe('drop', lambda: co.stop())")
                time.sleep(rng.choice([0.2, 1.5, 4]))
                m.do("safe('rejoin', lambda: " + join + ")")
            else:
                k.do("safe('host drops', lambda: co.stop())")
                time.sleep(rng.choice([0.5, 3]))
                k.do(f"safe('host again', lambda: co.host(port={a.port}, bind='127.0.0.1'))")
                time.sleep(0.5)
                m.do("safe('rejoin', lambda: " + join + ")")
            time.sleep(1.5)
            group()

        def lead():
            for p in ps:
                p.do("safe('promote', lambda: groups.is_leader() and friend() and groups.promote(friend()))")

        def leave():
            rng.choice(ps).do("safe('leave', lambda: groups.leave())")
            time.sleep(0.5)
            group()

        def visit():
            rng.choice(ps).do("""
def _visit():
    from coop.towns import get_towns
    f = friend()
    if f: get_towns().ask(f.id)
safe('visit', _visit)
""")

        def talk():
            rng.choice(ps).do("safe('say', lambda: co.say(''.join(mk.rng.choice('abc [](){}%s\\\\\\'\"é漢') for _ in range(mk.rng.randint(1, 300)))))")

        group()
        acts = [(together, 5), (pull, 9), (weaken, 6), (trade, 3), (post, 3), (drop, 1.2), (lead, 1), (leave, 1), (visit, 1), (talk, 1)]
        end = time.time() + a.minutes * 60
        while time.time() < end:
            f = rng.choices([x for x, _ in acts], [w for _, w in acts])[0]
            did[f.__name__] = did.get(f.__name__, 0) + 1
            f()
            time.sleep(rng.choice([0.3, 1, 2]))
        for p in ps:
            print(p.name, p.do("out = f'{sm.player.char_class} {sm.player.level}: {mk.steps} steps, screens {dict(mk.seen_states)}'"))
            for key, n in p.do("out = [[list(k), n] for k, n in mk.count.most_common()]"):
                print(f"   {n:4d}x {key[0]}: {key[1]}")
        print("did", did)
    finally:
        for p in ps:
            p.stop()


if __name__ == "__main__":
    main()
