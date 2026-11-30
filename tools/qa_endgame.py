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
  5. The crush lands on the one it was raised over, and nothing interrupts it; an affliction lands in its school,
     grows when it lands again and a dispel of that school takes it off; every heroic boss has a trick.
  6. The normal dungeon ramp multiplies a normal dungeon's monsters and nothing else, and the top normals' bosses carry
     the gentle wind-up.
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

    # 1 and 2: the wind-up, released and broken (on a boss whose trick is the wind-up)
    import combat.boss_tricks as BT
    BOSS = next(b for b, e in BT.assignments().items() if e.get("tricks") == ["windup"])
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

    # 5: the crush (combat/boss_tricks.py): raised over its target, not broken by a kick, lands on that one only
    import combat.boss_tricks as BT
    tricks = BT.assignments()
    crusher = next((b for b, e in tricks.items() if e.get("tricks") == ["crush"]), None)
    if crusher is None:
        bad.append("no heroic boss runs the crush (rerun tools/build_heroic_tricks.py)")
    else:
        chars, foe, eng = party_vs(crusher)
        BT.tricks_of(foe)
        foe._trick_turns = int((D.table()["heroic"]["crush"]).get("first", 2)) - 1
        eng.current_actor = foe
        with quiet():
            eng.execute_monster_action()
        target = BT.bracing_on(foe)
        if target is None:
            bad.append(f"{crusher} didn't raise its crush on schedule")
        else:
            rogue = chars[1]
            rogue.current_energy = 100
            eng.execute_ability(rogue, "rogue_kick", foe)
            if BT.bracing_on(foe) is None:
                bad.append("a kick broke a raised crush (nothing should)")
            for c in chars[:2]:
                eng.current_actor = c
                with quiet():
                    eng._end_turn(c)
            for c in chars:
                c.current_health = c.health
            eng.current_actor = foe
            with quiet():
                eng.execute_monster_action()
            hurt = [c for c in chars if c.current_health < c.health]
            if any(c is not target for c in hurt):
                bad.append("the crush hit someone other than its target")

    # 6: an affliction lands in its school, grows when it lands again, and a dispel of that school removes it
    for school in ("curse", "magic", "disease"):
        boss = next((b for b, e in tricks.items() if e.get("dispel") == school and e.get("tricks") == ["affliction"]),
                    None)
        if boss is None:
            continue
        chars, foe, eng = party_vs(boss)
        cfg = dict(D.table()["heroic"]["affliction"], dispel=school)
        random.seed(1)
        BT._afflict(eng, foe, dict(cfg, targets=5))
        marked = [c for c in chars if any(str(getattr(e, "effect_id", "")).startswith("heroic_affliction_")
                                          for e in c.active_effects)]
        if len(marked) != len(chars):
            bad.append(f"{school} affliction didn't land on everyone it was sent to")
            continue
        first = next(e for e in marked[0].active_effects if e.effect_id.startswith("heroic_affliction_")).potency
        BT._afflict(eng, foe, dict(cfg, targets=5))
        again = next(e for e in marked[0].active_effects if e.effect_id.startswith("heroic_affliction_")).potency
        if again <= first:
            bad.append(f"{school} affliction didn't grow when it landed again ({first} -> {again})")
        eff = next(e for e in marked[0].active_effects if e.effect_id.startswith("heroic_affliction_"))
        if eff.dispel_type != school:
            bad.append(f"{school} affliction carries dispel school {eff.dispel_type!r}")
        if school in ("magic", "disease"):
            priest = chars[2]
            dispel = next((a for a in V._dispels(priest, school)), None)
            if dispel is not None:
                priest.current_mana = priest.mana
                eng.execute_ability(priest, dispel.ability_id, marked[0])
                if any(str(getattr(e, "effect_id", "")).startswith("heroic_affliction_")
                       for e in marked[0].active_effects):
                    bad.append(f"{dispel.name} didn't remove a {school} affliction")
    counts = {}
    for e in tricks.values():
        for t in e.get("tricks", []):
            counts[t] = counts.get(t, 0) + 1
    if len(tricks) < 200 or min(counts.get(t, 0) for t in ("windup", "crush", "affliction")) < 30:
        bad.append(f"heroic_tricks.json looks thin: {len(tricks)} bosses, {counts}")

    # 7: the normal dungeon ramp: on a normal dungeon's monsters only, never a heroic, gentle wind-up from 45
    nb = next((b for d, b, lv in E.dungeon_bosses(cm) if lv >= 58), None)
    norm = E.spawn(cm, nb, 60, False)
    norm.spawn_zone = next(d for d, b, lv in E.dungeon_bosses(cm) if b == nb)
    if not D.in_normal_dungeon(norm) or D.dungeon_ramp(norm, "health") <= 1.0:
        bad.append(f"the normal dungeon ramp doesn't reach {nb} at 60")
    hero = E.spawn(cm, nb, 60, True)
    import os as _os
    _os.environ["FRONTIER_DUNGEON_RAMP"] = "off"
    flat = D.factor(norm, "health")
    _os.environ.pop("FRONTIER_DUNGEON_RAMP")
    if abs(D.factor(norm, "health") / flat - D.dungeon_ramp(norm, "health")) > 0.01:
        bad.append("the ramp isn't what multiplies a normal dungeon boss's health")
    ramp_row = D.table().get("dungeon_ramp") or {}
    if BT.tricks_of(norm) != [("windup", ramp_row.get("windup"))]:
        bad.append(f"a level-60 normal boss doesn't carry the gentle wind-up: {BT.tricks_of(norm)}")
    low = next((b for d, b, lv in E.dungeon_bosses(cm) if lv <= 30), None)
    lowm = E.spawn(cm, low, 30, False)
    if BT.tricks_of(lowm):
        bad.append(f"{low} (level 30) winds up; the normal wind-up starts at 45")
    from world.creature_manager import CreatureManager as _CM  # noqa: F401
    openm = E.spawn(cm, "Altiplano Puma", 30, False) if "Altiplano Puma" in cm.creatures else None
    if openm is not None and D.in_normal_dungeon(openm):
        bad.append("an open-world creature counts as a dungeon one")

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
    import os as _os2
    _os2.environ["FRONTIER_DUNGEON_RAMP"] = "off"      # a heroic never takes the normal ramp; compare without it
    got = D.factor(foe, "damage") / max(1e-9, D.factor(plain, "damage"))
    _os2.environ.pop("FRONTIER_DUNGEON_RAMP")
    if abs(got - want) > 0.01:
        bad.append(f"a heroic boss's damage factor is x{got:.2f} over normal, expected x{want:.2f}")

    if bad:
        print(f"{len(bad)} problem(s):")
        for b in bad:
            print("  -", b)
        print("FAIL")
        return 1
    print(f"wind-up, crush, afflictions, {len(tanks)} tank taunts, the heroic rows and the normal ramp checked")
    print("endgame OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
