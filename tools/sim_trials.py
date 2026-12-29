#!/usr/bin/env python3
"""The class weapons' fights (data/quests/quest_fights.json clw_*, combat/encounters/trials.py) against a party of five that has the class in it.

    PYTHONPATH=.:tools python3 tools/sim_trials.py [clw_long_night ...] [--gear fresh,h66,h71] [--fights 12] [--careless] [--tune '{"health": 2}']

What they're meant to be: h71 (heroic gear and a raid boss or two, which the chain has asked for by then) wins about four in five when the rule's played, h66 about half, and
--careless (nobody heals the man in the bed, stops the breath, turns the runner or slows the beast) loses most of the time.
"""
import argparse
import json
import random
import sys
import zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import sim_endgame as SE                                    # noqa: E402
import sim_viability as V                                   # noqa: E402

def specs_of(m):
    """[(role in the party, the tree, the build)] for each of a class's builds."""
    from world.builds import builds
    every, out = builds(), []
    for f in m.FORMS:
        b = next(d for d in every.values() if d["class"] == m.CLASS and d["label"] == f["label"])
        out.append(("tank" if b["role"] == "tank" else "healer" if b["role"] == "healer" else "dps", b["spec"], f["label"]))
    return out


TIERS = {"fresh": ("fresh", True, False), "h66": ("h66", True, False), "h71": ("h71", True, True), "h73": ("h73", True, True)}


def party_with(role, spec):
    rows = list(SE.PARTY)
    i = next(i for i, (r, _s) in enumerate(rows) if r == role)
    rows[i] = (role, spec)
    return rows


def use(engine, who, abilities, target):
    return any(engine.execute_ability(who, a.ability_id, target)[0] for a in abilities)


def one(fid, rows, tier, rep, careless, gen, cm):
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    from tools.sim_class_balance import plan
    from world import quest_fights as QF
    random.seed(zlib.crc32(f"{fid}|{rows}|{tier}|{rep}".encode()))
    gear, V.BUFFS, V.CONSUMABLES = TIERS[tier]
    f, r = QF.fights()[fid], QF.runner()
    with SE.quiet():
        chars = [V.make(s, role, 60, gear, gen) for role, s in rows]
        for i, c in enumerate(chars):
            c.name = f"{c.name}#{i}"
        party = Party(chars[0])
        for c in chars[1:]:
            party.members.append(c)
        r.fight_id = None
        foes = r.start(fid, cm, party)
    roles, turns = {id(c): rows[i][0] for i, c in enumerate(chars)}, 0
    plans = {id(c): plan(c) for c in chars}
    ints = {id(c): V.interrupts_of(c) for c in chars}
    while foes:
        with SE.quiet():
            engine = CombatEngine(chars[0], foes[0], party=party, enemies=foes)
            V.prepull(chars, engine)
        trial = engine._encounters[0] if f.get("trial") else None
        for _ in range(400000):
            with SE.quiet():
                engine.update(V.TICK)
                if not engine.is_active:
                    break
                a = engine.current_actor
                if a is None:
                    continue
                if a not in chars:
                    if a in engine.enemies:
                        engine.execute_monster_action()
                    elif getattr(a, "_trial_guest", False):
                        engine._end_turn(a)
                    else:
                        engine.execute_pet_action()
                    continue
                turns += 1
                turn(engine, a, trial, f.get("trial"), careless, roles, plans, ints, chars)
        won = bool(engine.victory)
        with SE.quiet():
            if won:
                foes = r.won_wave(cm)
            else:
                r.lost()
                foes = None
    assert len(party.members) == 5, "the guest's still here"
    why = "won" if won else "wiped" if not any(c.is_alive() for c in chars) else "the rule"
    return won, turns / 5, why, sum(not c.is_alive() for c in chars)


def turn(engine, a, trial, kind, careless, roles, plans, ints, chars):
    heals, attacks, _s, guards = plans[id(a)]
    up = [e for e in engine.enemies if e.is_alive()]
    if not up:
        return engine.execute_defend(a)
    boss = trial.boss if trial is not None and trial.boss.is_alive() else None
    foe = min((e for e in up if e is not boss), key=lambda e: e.current_health, default=boss)
    him = getattr(trial, "him", None)
    pool = [c for c in chars if c.is_alive()] + ([him] if him is not None and not careless else [])
    hurt = min(pool, key=lambda c: c.current_health / c.health)
    healer = roles[id(a)] == "healer"
    if not careless:
        for e in up:
            if getattr(e, "_windup", None) and ints[id(a)] and use(engine, a, ints[id(a)], e):
                return None
        if kind == "gate":
            foe = trial.runner if trial.runner is not None and trial.runner.is_alive() else boss if trial.shove is not None and boss else foe
        if hasattr(trial, "focus"):
            foe = trial.focus() or foe
        if kind == "challenge" and trial.who is a and not trial.ready(a):
            if not use(engine, a, guards, a):
                engine.execute_defend(a)
            return None
        if kind == "alarm" and foe is not None and getattr(foe, "_trial_role", None) == "lookout" and use(engine, a, ints[id(a)] or [], foe):
            return None
        if kind == "hunt" and boss is not None and trial.gap <= 2:
            holds = [x for x in a.get_learned_abilities() if trial.held_by(x)]
            if use(engine, a, holds, boss):
                return None
    if heals and hurt.current_health / hurt.health < (.82 if healer else .3) and (healer or hurt is a) and use(engine, a, heals, hurt):
        return None
    if a.current_health / a.health < .4 and use(engine, a, guards, a):
        return None
    if roles[id(a)] == "tank":                             # keep them off the others
        loose = [e for e in up if engine._aggro.get(e) is not a]
        taunts = [x for x in a.get_learned_abilities() if getattr(x, "is_taunt", False) or getattr(x, "effect_type", "") == "taunt"]
        if loose and use(engine, a, taunts, loose[0]):
            return None
    if use(engine, a, attacks, foe):
        return None
    if engine.is_active and engine.current_actor is a:
        engine.execute_attack(a, foe) if hasattr(engine, "execute_attack") else engine.execute_defend(a)
    if engine.is_active and engine.current_actor is a:
        engine.execute_defend(a)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fights_", nargs="*")
    ap.add_argument("--gear", default="fresh,h66,h71")
    ap.add_argument("--fights", type=int, default=12)
    ap.add_argument("--careless", action="store_true")
    ap.add_argument("--tune")
    ap.add_argument("--boss", help="health,damage for every boss in it")
    a = ap.parse_args()
    from entities.loot_generator import LootGenerator
    from entities.monster import Monster
    from tools.build_class_weapons import chains
    from world.creature_manager import CreatureManager
    from world.quest_fights import fights
    with SE.quiet():
        cm, gen = CreatureManager(), LootGenerator()
        Monster._creature_manager = cm
    for m in chains():
        for f in m.FIGHTS:
            if a.fights_ and f["id"] not in a.fights_:
                continue
            if a.boss:
                from world import difficulty as D
                D.creature_tune("Vethkar the Bonecaller", "health")          # reads the file, once
                h, d = map(float, a.boss.split(","))
                for n, b in m.CREATURES.items():
                    if b[4] == "boss":
                        D._TUNES[n] = {"health": h, "damage": d}
            if a.tune:
                fights()[f["id"]]["tune"] = json.loads(a.tune)
            for role, spec, label in specs_of(m):
                out = []
                for g in a.gear.split(","):
                    rows = [one(f["id"], party_with(role, spec), g, i, a.careless, gen, cm) for i in range(a.fights)]
                    w = Counter(r[2] for r in rows)
                    out.append(f"{g} {100 * w['won'] // len(rows)}% ({sum(r[1] for r in rows) / len(rows):.0f} rounds, {sum(r[3] for r in rows) / len(rows):.1f} down, wiped {w['wiped']}, rule {w['the rule']})")
                print(f"{f['id']:20} {label:20} " + " | ".join(out), flush=True)


if __name__ == "__main__":
    main()
