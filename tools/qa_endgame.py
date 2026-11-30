#!/usr/bin/env python3
"""The level-60 endgame's moving parts (29 Nov 2026), checked in real fights.

    PYTHONPATH=. python3 tools/qa_endgame.py

Kyle, 29 Nov 2026: "not being an idiot and using CC should matter. Hard but not impossible. Brains and tactics and
preparing makes it doable." tools/sim_endgame.py measures the balance; this holds the mechanics it rests on:

  1. A heroic boss winds up (combat/windup.py): it gathers on its second turn, says so by name, can't let go until two
     party turns have passed, and lets go on the whole party for about half of each member's own health.
  2. A kick breaks the gathered cast though the boss shrugs off the stun itself, and the turn it spent is wasted.
  3. Every tank spec has a taunt (tools/add_tank_taunts.py), and a taunt takes the top of the threat table: the boss
     turns on the tank even after a damage dealer has piled up far more threat.
  4. Heroic bosses read their own row (monster_difficulty.json heroic -> boss) and the per-boss normaliser
     (data/balance/heroic_bosses.json); heroic trash reads the top-level row.
"""
import contextlib
import io
import json
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

BOSS = "Herod"


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def main():
    import sim_endgame as E
    import sim_viability as V
    import sim_role_balance as R
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    from world import difficulty as D
    random.seed(29)
    with quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    bad = []

    def party_vs(boss, specs=(("tank", "warrior_protection"), ("dps", "rogue_combat"), ("healer", "priest_holy"))):
        with quiet():
            chars = [V.make(s, r, 60, "fresh", gen) for r, s in specs]
        for i, c in enumerate(chars):
            c.name = f"{c.name}#{i}"
        foe = E.spawn(cm, boss, 60, True)
        p = Party(chars[0])
        for c in chars[1:]:
            p.members.append(c)
        with quiet():
            eng = CombatEngine(chars[0], foe, party=p, enemies=[foe])
        return chars, foe, eng

    # 1 and 2: the wind-up, released and broken
    chars, foe, eng = party_vs(BOSS)
    cfg = (D.table().get("heroic") or {}).get("windup") or {}
    if not cfg:
        bad.append("heroic -> windup is missing from monster_difficulty.json")
    first = int(cfg.get("first", 2))
    for _ in range(first):
        eng.current_actor = foe
        with quiet():
            eng.execute_monster_action()
    if not getattr(foe, "_windup", None):
        bad.append(f"{BOSS} didn't start gathering on its turn {first}")
    elif not any("begins gathering" in line for line in eng.combat_log):
        bad.append("the wind-up wasn't announced in the log")
    else:
        if "interrupt it" not in (eng.intent_of(foe) or ""):
            bad.append(f"foresight doesn't show the wind-up: {eng.intent_of(foe)!r}")
        # the boss's next turn comes before two party turns: it must not let go yet
        eng.current_actor = foe
        with quiet():
            eng.execute_monster_action()
        if not getattr(foe, "_windup", None):
            bad.append("the wind-up was let go before two party turns had passed")
        for c in chars[:2]:
            eng.current_actor = c
            with quiet():
                eng._end_turn(c)
        before = {c.name: (c.current_health, c.health) for c in chars}
        for c in chars:
            c.current_health = c.health
        eng.current_actor = foe
        with quiet():
            eng.execute_monster_action()
        if getattr(foe, "_windup", None):
            bad.append("the wind-up didn't release once the window had passed")
        share = float(cfg.get("power", 0.5))
        for c in chars:
            taken = (c.health - max(0, c.current_health)) / max(1, c.health)
            # armour is bypassed; resistances, dodge and block can still take some off
            if taken > share + 0.02:
                bad.append(f"{c.name} took {taken:.0%} from the release, more than its {share:.0%}")
        if all(c.current_health >= c.health for c in chars):
            bad.append("the release hit nobody")

    chars, foe, eng = party_vs(BOSS)
    for _ in range(first):
        eng.current_actor = foe
        with quiet():
            eng.execute_monster_action()
    rogue = chars[1]
    rogue.current_energy = 100
    ok, msg = eng.execute_ability(rogue, "rogue_kick", foe)
    if not ok:
        bad.append(f"Kick was refused on a winding boss: {msg}")
    elif getattr(foe, "_windup", None):
        bad.append("Kick landed but the wind-up wasn't broken")
    eng.current_actor = rogue
    with quiet():
        eng._end_turn(rogue)
    if not any("fizzles" in line for line in eng.combat_log):
        bad.append("the interrupt wasn't logged")
    if any(getattr(e, "is_stun", False) for e in getattr(foe, "active_effects", [])):
        bad.append("the boss was stunned by the kick (bosses shrug off the stun itself)")
    ok, _ = eng.execute_ability(rogue, "rogue_kick", foe)
    if ok:
        bad.append("Kick landed on a boss that wasn't winding up (it should be refused as a stun)")

    # 3: every tank spec has a taunt that takes the top of the table
    tanks = sorted(s for s, r in R.SPEC_ROLES.items() if "tank" in ((r,) if isinstance(r, str) else r))
    for spec in tanks:
        try:
            chars, foe, eng = party_vs(BOSS, (("tank", spec), ("dps", "rogue_combat")))
        except Exception as e:                                  # noqa: BLE001
            bad.append(f"{spec}: couldn't build ({type(e).__name__}: {e})")
            continue
        tank, rogue = chars
        V.prepull(chars, eng)
        taunts = [a for a in tank.get_learned_abilities() if (getattr(a, "stat_mods", None) or {}).get("taunt")]
        if not taunts:
            bad.append(f"{spec} has no taunt")
            continue
        eng.gain_threat(tank, foe, 1000)
        eng.gain_threat(rogue, foe, 250000)
        eng._aggro[foe] = rogue
        ok, msg = False, "no taunt usable"
        for a in taunts:
            rt = getattr(a, "resource_type", None)
            if rt is not None and hasattr(tank, "set_resource"):
                tank.set_resource(rt, tank.get_resource_max(rt))
            a.turns_remaining = 0
            ok, msg = eng.execute_ability(tank, a.ability_id, foe)
            if ok:
                break
        if not ok:
            bad.append(f"{spec}'s taunt failed: {msg}")
        elif eng.threat_weighted_target(foe, chars, commit=False) is not tank:
            bad.append(f"{spec} taunted, but the boss stayed on the damage dealer")

    # 4: the heroic rows
    t = D.table().get("heroic") or {}
    if not isinstance(t.get("boss"), dict):
        bad.append("heroic -> boss row is missing")
    norm = json.loads((ROOT / "data/balance/heroic_bosses.json").read_text(encoding="utf-8")).get("bosses") or {}
    if len(norm) < 200:
        bad.append(f"heroic_bosses.json covers only {len(norm)} bosses; rerun tools/calibrate_heroic_bosses.py")
    foe = E.spawn(cm, BOSS, 60, True)
    want = float(t["boss"]["damage"]) * D.heroic_norm(BOSS, "damage")
    plain = E.spawn(cm, BOSS, 60, False)
    got = D.factor(foe, "damage") / max(1e-9, D.factor(plain, "damage"))
    if abs(got - want) > 0.01:
        bad.append(f"a heroic boss's damage factor is x{got:.2f} over normal, expected x{want:.2f}")

    if bad:
        print(f"{len(bad)} problem(s):")
        for b in bad:
            print("  -", b)
        print("FAIL")
        return 1
    print(f"wind-up, interrupts, {len(tanks)} tank taunts and the heroic rows checked")
    print("endgame OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
