"""The Legionnaire does what it says he does.

    PYTHONPATH=. python3 tools/qa_legionnaire.py

Kyle, 28 Dec 2026: "Remember this tank is a retaliation tank before anything else! So it will have an element of passive play. With elemental complexity."

  1  in Payback Stance every blow is answered, whatever button he pressed, and his temper leaves its mark; without the stance nothing is
  2  a Requital who only ever braces still does about half the damage or better of one who's played well
  3  the talents that do something by themselves, each with it and without it: Overflowing Force, Shield Retaliation, Still Here, Who's Next?, Quick Throw, Keep Rolling; and Storm's Eye
"""
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
import sim_dps_parity as D  # noqa: E402
import sim_legionnaire as L  # noqa: E402
import sim_matrix as M  # noqa: E402
from combat import force as F  # noqa: E402
from combat.combat_engine import CombatEngine  # noqa: E402
from entities.loot_generator import LootGenerator  # noqa: E402
from entities.party import Party  # noqa: E402
from world.creature_manager import CreatureManager  # noqa: E402

P, bad, done = "legionnaire_", [], 0
with D.quiet():
    GEN, CM = LootGenerator(), CreatureManager()


def check(ok, what):
    global done
    done += 1
    if not ok:
        bad.append(what)


def fight(spec, foes=2, hp=10 ** 8, **talents):
    random.seed(5)
    c = M.build(P + spec, "tank" if spec == "requital" else "dps", 60, "geared", GEN)
    real = c.get_talent_effect
    off = {P + k: 0 for k in ("spills_over", "kill_refund", "quick_ground", "rolls_on", "answer_twice", "finisher_keeps", "both_ways", "still_here")}
    off.update({P + k: v for k, v in talents.items()})
    c.get_talent_effect = lambda key, *a, **k: off[key] if key in off else real(key, *a, **k)
    with D.quiet():
        them = [CM.spawn_creature(D.target_name(CM, 60), level=60) for _ in range(foes)]
        for f in them:
            D.neutralize(CM, 60, f)
            f.max_health = f.current_health = hp
        en = CombatEngine(c, them[0], party=Party(c), enemies=them)
    return c, en, them


def struck(c, en, foe, lost=300):
    """One blow lands on him. -> what the enemy lost over it"""
    snap = F.snapshot([c])
    c.current_health = max(1, c.current_health - lost)
    was = foe.current_health
    with D.quiet():
        F.after_enemy_action(en, foe, snap)
    c.current_health = c.health
    return was - foe.current_health


def cast(c, en, foe, skill):
    ab = c.ability_book.get_ability(P + skill)
    c.current_rage = max(c.current_rage, 60)
    foe.current_health = max(foe.current_health, 1)
    with D.quiet():
        F.after_cast(en, c, ab, foe, {id(foe): (foe, foe.current_health + 500)})


c, en, them = fight("requital")
c.tank_stance = None
check(struck(c, en, them[0]) == 0, "he hits back without Payback Stance")
with D.quiet():
    c.toggle_tank_stance()
check(F.in_payback(c), "Payback Stance doesn't go on")
hits = [struck(c, en, them[0]) for _ in range(20)]
check(sum(h > 0 for h in hits) >= 16, f"{sum(h <= 0 for h in hits)} blows of 20 weren't answered (a few get dodged)")
for temper, school in F.TEMPERS.items():
    cast(c, en, them[0], temper[len(P):])
    F._put(c, temper, "Temper", 99, c)
    struck(c, en, them[0])
    check(F._has(them[0], F.STATUS[school]), f"{temper} leaves no mark")
    check(F.tempers_on(c) == [school], f"{temper}: on are {F.tempers_on(c)}")

for got in (0, 1):
    c, en, them = fight("requital", 4, spills_over=got)         # four of them, since any one might dodge
    with D.quiet():
        c.toggle_tank_stance()
    c.current_rage = 80
    was = [f.current_health for f in them[1:]]
    struck(c, en, them[0])
    lost = sum(was) - sum(f.current_health for f in them[1:])
    check((lost > 0) == bool(got), f"Overflowing Force {got}: the others lost {lost}")
    if got:
        c.current_rage, was = 80, sum(f.current_health for f in them[1:])
        struck(c, en, them[0])
        check(sum(f.current_health for f in them[1:]) == was, "Overflowing Force twice in a turn")

    c, en, them = fight("requital", both_ways=got * .3)
    with D.quiet():
        c.toggle_tank_stance()
    F._put(c, P + "frost_temper", "Frost Temper", 99, c)
    cast(c, en, them[0], "edge_of_the_shield")
    check(bool(F._has(them[0], F.STATUS["frost"])) == bool(got), f"Shield Retaliation {got}: the mark on what he hits")

    c, en, them = fight("requital", still_here=got * .24)
    c.current_health = int(c.health * .3) + 300
    snap = F.snapshot([c])
    c.current_health -= 300
    F.after_enemy_action(en, them[0], snap)
    check((c.current_health > .5 * c.health) == bool(got), f"Still Here {got}: at {c.current_health / c.health:.0%}")

    c, en, them = fight("ravager", kill_refund=got)
    c.current_rage, them[0].current_health = 90, 0
    ab = c.ability_book.get_ability(P + "executioners_fall")
    with D.quiet():
        F.after_cast(en, c, ab, them[0], {id(them[0]): (them[0], 500)})
    check((c.current_rage >= 85) == bool(got), f"Who's Next? {got}: at {c.current_rage} Force")

    c, en, them = fight("cataclysm", quick_ground=got)
    cast(c, en, them[0], "faultline")
    check(bool(F._has(c, P + "broken_ground")) == bool(got), f"Quick Throw {got}: the ground")

    c, en, them = fight("cataclysm", rolls_on=got)
    c.ability_book.get_ability(P + "faultline")._last_crit = True
    cast(c, en, them[0], "faultline")
    check(F.draws(c) == got, f"Keep Rolling {got}: {F.draws(c)} draws")

c, en, them = fight("cataclysm")
check(F.draws(c) == 0, "drawn before anything's happened")
F._put(c, P + "eye_of_it", "Storm's Eye", 3, c)
check(F.draws(c) == 1, "Storm's Eye doesn't count as a draw")


def braces(ch, force, foes):
    if not force.in_payback(ch):
        yield "payback_stance"
    if not force._has(ch, P + "fire_temper"):
        yield "fire_temper"
    yield from ("grit_your_teeth", "lean_into_it", "bad_footing", "edge_of_the_shield")


for lv in (20, 40, 60):
    well, easy = (statistics.mean(L.run(P + "requital", play, lv, 16, GEN, CM, i, 2)[0] for i in range(3)) for play in (L.requital("fire_temper"), braces))
    check(easy >= .45 * well, f"level {lv}: only bracing does {easy / well:.0%} of what playing him well does")

print("\n".join("  - " + b for b in bad) if bad else f"legionnaire OK: {done} checks")
sys.exit(bool(bad))
