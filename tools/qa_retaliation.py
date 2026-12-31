#!/usr/bin/env python3
"""Runes and scrolls of Retaliation do what they say (tools/build_retaliation.py).

  1. a Legionnaire's Retaliation grows by what the rune, the scroll and the Capstone say, and they add up;
  2. so does a plain strike back (the Rune of Thorns), on somebody who isn't a Legionnaire;
  3. the Flinch lands on whoever hit you, and not on you;
  4. the Capstone leaves everything else weaker;
  5. every one of them can be made: its materials are real, its picture's there, and what needs Thunvald is shut.

    PYTHONPATH=.:tools python3 tools/qa_retaliation.py
"""
import contextlib
import io
import random
import sys
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parent.parent


def main():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        import sim_endgame  # noqa: F401  (it knows the gear)
        import sim_viability as V
        from build_retaliation import ENCH, ENCH_REC, KEY, MATS, RUNE_REC, RUNES, load
        from combat import force
        from entities.loot_generator import LootGenerator
        from world import runes as R
        gen = LootGenerator()
        him = V.make("legionnaire_requital", "tank", 60, "h71", gen)
        other = V.make("warrior_protection", "tank", 60, "h71", gen)

    class Foe:
        """Something to hit back at: it only writes down what it's dealt."""
        name, level, is_monster = "Post", 60, True

        def __init__(self):
            self.took, self.effects = 0, []

        def is_alive(self):
            return True

        def take_damage(self, n, *_a, **_k):
            self.took += n
            return n

        def add_status_effect(self, e, *_a, **_k):
            self.effects.append(e)
        apply_status_effect = add_status_effect

    def soul(c, *ids):
        c.soul_runes = (list(ids) + [None] * 4)[:4]
        R.refresh(c)

    def answers(c):
        foe = Foe()
        random.seed(4)
        eng = NS(living_enemies=lambda: [foe], combat_log=[])
        for _ in range(400):
            force.answer(eng, c, foe)
        return foe.took

    soul(him)
    base = answers(him)
    for ids, want in (((None, None, None, None), 0), (("rune_retaliation_3",), .25), (("rune_retaliation_3", None, None, "capstone_grudge_3"), .75)):
        soul(him, *ids)
        got = answers(him) / base - 1
        if abs(got - want) > .03:
            bad.append(f"{[i for i in ids if i]} makes Retaliation {got:+.0%}, and it should be {want:+.0%}")
    if him.get_talent_effects().get("all_damage", 0) > -.1:
        bad.append("the Grudge doesn't cost anything")
    soul(him)
    chest = him.equipment.slots["chest"]
    was, chest.enchant_id = chest.enchant_id, "enchant_chest_major_retaliation"
    him._recalculate_derived_stats()
    if abs(him.get_talent_effects().get(KEY, 0) - .04) > 1e-6 or abs(answers(him) / base - 1.04) > .02:
        bad.append("the scroll on the chest does nothing")
    chest.enchant_id = was
    him._recalculate_derived_stats()

    def struck(c, times=60):
        foe = Foe()
        random.seed(9)
        for _ in range(times):
            c.fire_proc_trigger("on_damage_taken", {"amount": 100, "target": foe}, None)
            for e in c._effects():
                e.proc_icd_remaining = 0
        return foe

    soul(other)
    plain = struck(other).took
    soul(other, "rune_thorns_3")
    one = struck(other).took - plain
    soul(other, "rune_thorns_3", "rune_retaliation_3")
    two = struck(other).took - plain
    if one <= 0 or not 1.2 <= two / one <= 1.45:
        bad.append(f"Thorns gives back {one}, and {two} with the Rune of Retaliation on")
    soul(other, "rune_flinch_3")
    foe = struck(other)
    if not any(getattr(e, "effect_id", "") == "rune_flinch" for e in foe.effects) or any(getattr(e, "effect_id", "") == "rune_flinch" for e in other._effects()):
        bad.append("the Flinch isn't on whoever did the hitting")
    soul(other)
    # gems, an elixir and a potion: whole percents, off whoever's wearing or drinking them
    from combat.retaliation import more
    from combat.status_effects import EffectType, StatusEffect
    from entities.consumable_manager import get_consumable_manager
    from world import jewelcrafting as J
    start = more(him)
    chest.sockets = [{"color": "red", "gem": "cut_spiteful_star_ruby"}]
    him._recalculate_derived_stats()
    if abs(more(him) - start - .02) > 1e-6:
        bad.append(f"a Spiteful Star Ruby gives {more(him) - start:+.0%}")
    db = get_consumable_manager().consumables_db
    him.battle_buff = (NS(stat_bonuses=db["ret_elixir_kicked_hive"]["stat_bonuses"], buff_category="battle"), 600)
    him._recalculate_derived_stats()
    if abs(more(him) - start - .12) > 1e-6:
        bad.append(f"the gem and the elixir together give {more(him) - start:+.0%}")
    fx = db["ret_potion_try_me"]["apply_effect"]
    him.apply_status_effect(StatusEffect(fx["effect_id"], fx["name"], EffectType.BUFF, fx["duration"], stat_mods=fx["stat_mods"]))
    if abs(more(him) - start - .52) > 1e-6 or not J.cut("cut_grudging_amethyst"):
        bad.append(f"with the potion on top it's {more(him) - start:+.0%}")

    runes, rec, mats, ench, erec = load(RUNES)["runes"], load(RUNE_REC)["recipes"], load(MATS)["materials"], load(ENCH)["enchants"], load(ENCH_REC)["recipes"]
    mine = [k for k, v in runes.items() if v["family"] in ("retaliation", "flinch", "grudge")] + [k for k, v in ench.items() if v["family"] in ("retaliation", "payback")]
    for k in mine:
        r = rec.get("rc_" + k) or erec.get("ench_" + k[8:])
        bad += [f"{k} takes {m}, and there's no such thing" for m in r["inputs"] if m not in mats]
        if (r["skill_required"] > 325) != bool(r.get("needs_zone")):
            bad.append(f"{k} is open and shut in the wrong place")
        if k in runes and not (ROOT / f"assets/gathering_nodes/runes/{k}.png").exists():
            bad.append(f"{k} has no picture")
    for b in bad:
        print("  -", b)
    print(f"Retaliation: {len(mine)} runes and scrolls, the gems and the bottles: {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
