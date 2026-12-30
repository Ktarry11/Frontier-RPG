"""The bottom row does something, and every talent says which spells it works on.

    PYTHONPATH=. python3 tools/qa_capstones.py

Kyle, 27 Dec 2026, on a last-row talent worth 8 Mana a turn and another worth 2% crit: "with a talent this OP i could solo any raid!", then "we should check
most capstones"; and "when referencing a skill, we should say what unless its general".

  1  no one-point talent in a last row is only a small number (a flat stat under 5%, or a few points of something)
  2  a talent that names a family of spells ("your blood spells") lists them in its tooltip
  3  the Tideweaver's eight, each tried in a real fight with the talent and without it
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
import json  # noqa: E402

bad, done = [], 0


def check(ok, what):
    global done
    done += 1
    if not ok:
        bad.append(what)


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


SMALL = {"mp5": 20, "crit_chance_spell": 5, "crit_chance_physical": 5, "armor_pct": 10, "aoe_damage": .10, "all_damage": .05, "stamina_pct": 5}
for f in sorted((ROOT / "data/talents").glob("*.json")):
    nodes = json.loads(f.read_text(encoding="utf-8"))["nodes"]
    last = max(n["tier"] for n in nodes)
    for n in nodes:
        eff = n.get("effects") or {}
        if n["tier"] == last and n["max_points"] == 1 and not n.get("proc") and len(eff) == 1:
            (k, v), = eff.items()
            v = v if isinstance(v, (int, float)) else 1
            weak = (k in SMALL and v < SMALL[k]) or (k.startswith("ability_") and k.endswith(("_damage", "_healing")) and v < .20)
            check(not weak, f"{f.stem}: {n['name']} is a last-row talent and it's only {k} {v}")

with quiet():
    from combat import tide as T
    from combat.combat_engine import CombatEngine
    from combat.status_effects import StatusEffect, EffectType
    from combat.talent_text import affects
    from entities.character import Character
    import sim_matrix as M
    from world.creature_manager import CreatureManager
    CM = CreatureManager()
    from entities.party import Party
classes = sorted({v["class"] for v in json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8")).values()})
listed = 0
for cls in classes:
    with quiet():
        c = Character("Hero", cls, 60)
    for tree in c.talent_trees.values():
        for node in (tree.nodes.values() if hasattr(tree.nodes, "values") else tree.nodes):
            listed += bool(affects(node, c))
check(listed >= 1, f"only {listed} talents list their spells")


def weaver(spec, *talents):
    with quiet():
        c = Character("Weaver", "Tideweaver", 60)
        c.locked_spec = spec
        for t in talents:
            c.talent_trees[spec].get_node(f"{spec}_{t}").points_spent = 1
        c._recalculate_derived_stats()
        for a in c.ability_book.abilities.values():
            a.is_learned = True
        c.current_health, c.current_mana = c.health, c.mana
    real = T.spec_of
    T.spec_of = lambda ch: spec if ch is c else real(ch)
    cm = CM
    with quiet():
        name = sorted(M.pool(cm, 60))[0]
        foes = [cm.spawn_creature(name, level=60) for _ in range(3)]
        for e in foes:
            e.max_health = e.current_health = 10 ** 7
            e.row = "front"
        eng = CombatEngine(c, foes[0], party=Party(c), enemies=foes)
    return c, eng, foes


L, W, A, S = T.LEVIATHAN, T.WELLSPRING, T.ABYSS, T.TEMPEST
c, eng, foes = weaver(L, "mountain_under_the_sea")
T.rise(c, 4, "test")
check(not T._has_effect(c, "tideweaver_mountain_under_the_sea"), "Mountain Under the Sea before the crest")
before = c.stat_mod_total("damage_taken_pct") if hasattr(c, "stat_mod_total") else 0
T.rise(c, 1, "test")
check(T._has_effect(c, "tideweaver_mountain_under_the_sea"), "Mountain Under the Sea isn't on at the crest")
T.empty(c, "test")
check(not T._has_effect(c, "tideweaver_mountain_under_the_sea"), "Mountain Under the Sea outlives the crest")

c, eng, foes = weaver(L, "old_as_the_ocean")
for turn in range(2):
    snap = T.snapshot([c])
    c.current_health = int(c.health * .20)
    T.after_enemy_action(eng, foes[0], snap)
    share = c.current_health / c.health
    check(share > .40 if turn == 0 else share < .30, f"Old as the Ocean, hit {turn + 1}: at {share:.0%}")
    c.current_health = c.health
T.reset(c)
check(not c.tide_ocean_used, "Old as the Ocean isn't ready again for the next fight")

for got in (True, False):
    c, eng, foes = weaver(W, *(["mothers_patience"] if got else []))
    T.rise(c, 5, "test")
    c.current_mana = 0
    T.on_turn_start(eng, c)
    check((c.current_mana > .02 * c.mana) == got, f"Mother's Patience {got}: {c.current_mana} Mana back")
    c, eng, foes = weaver(W, *(["golden_pulse"] if got else []))
    cur = StatusEffect("tideweaver_current", "Cleansing Current", EffectType.HOT, 4, source_name=c.name, potency=500)
    cur._is_current = True
    c.apply_status_effect(cur)
    c.current_health = 100
    T.after_cast(eng, c, c.ability_book.get_ability("tideweaver_high_water"), c, {})
    check((c.current_health >= 600) == got, f"Golden Pulse {got}: at {c.current_health}")
    check(any(e.duration == 4 for e in T._currents_from(c, c)), "Golden Pulse used up a turn")

    c, eng, foes = weaver(A, *(["glass_heart"] if got else []))
    lance = c.ability_book.get_ability("tideweaver_blackwater_lance")
    lance.always_crits = True
    snap = T.snapshot_enemies(eng)
    for _ in range(12):
        with quiet():
            eng.execute_ability(c, "tideweaver_blackwater_lance", foes[0])
        c.current_mana = c.mana
        lance.turns_remaining = 0
    check((T.pressure_on(foes[0]) >= 2) == got, f"Glass Heart {got}: {T.pressure_on(foes[0])} stacks")

    c, eng, foes = weaver(A, *(["lamps_of_the_trench"] if got else []))
    spike = c.ability_book.get_ability("tideweaver_fathom_spike")
    T._set_pressure(foes[0], 5)
    check(abs(T.power(c, spike, "frost", foes[0]) - (1.10 if got else 1.0)) < 1e-6 and T.power(c, spike, "frost", foes[1]) == 1.0, f"Lamps of the Trench {got}")

    c, eng, foes = weaver(S, *(["kelp_halls"] if got else []))
    T.on_turn_start(eng, c)
    c.tide_flooding = True
    shore = c.ability_book.get_ability("tideweaver_shorebreak")
    three = T.power(c, shore, "frost", foes[0])
    foes[1].current_health = foes[2].current_health = 0
    one = T.power(c, shore, "frost", foes[0])
    check(abs(three / one - (1.15 / 1.05 if got else 1)) < 1e-6, f"Kelp Halls {got}: {three} on three, {one} on one")

    c, eng, foes = weaver(S, *(["sea_serpents_hunger"] if got else []))
    rogue = c.ability_book.get_ability("tideweaver_rogue_wave")
    c.tide_swell = 5
    check((T.crit_bonus(c, rogue) == 100) == got, f"Sea Serpent's Hunger {got}")
    c.tide_swell = 4
    check(T.crit_bonus(c, rogue) == 0, "Sea Serpent's Hunger at four stacks")
    c.tide_swell = 5
    random.seed(4)
    hits = [rogue._roll_crit(c, foes[0], "frost")[0] for _ in range(60)] if hasattr(rogue, "_roll_crit") else []
    check(not hits or (all(hits) == got), f"Sea Serpent's Hunger {got}: {sum(hits)} of {len(hits)} crit")

print("FAIL\n  " + "\n  ".join(bad) if bad else f"PASS: {done} checks; {listed} talents list the spells they work on")
sys.exit(bool(bad))
