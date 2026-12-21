#!/usr/bin/env python3
"""A fresh 60 doesn't live past about 50% avoidance or crit, and raid gear is what takes them there.

    PYTHONPATH=. python3 tools/qa_fresh_60.py

Kyle, 21 Dec 2026: "I never said 50% avoidance cap or crit cap. I said fresh 60s should never just get above 45% to 50%
avoidance or crit etc." So nothing is capped, and this measures the rates instead. Every tank is dressed in every slot
in its own armour and weapons, two ways:
    main     its main stat and stamina, the way a set comes
    stacked  a further 40% of every piece in defense and dodge rating, which no real set manages
and eight damage specs with 30% of every piece in crit. Greens are item level 60, blues 63, epics 75.

Holds: greens at most 52 stacked; blues at most 50 on main stats and 60 stacked; crit in blues at most 55; every tank
avoids more in raid epics than in blues; and "N% of a stat as dodge" is counted once.
"""
import json
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

SLOTS = ("head", "shoulder", "chest", "hands", "waist", "legs", "feet", "wrist", "back", "neck", "ring", "ring",
         "main_hand", "off_hand")
MAIN = {"str_physical": "strength", "agi_physical": "agility", "spi_healer": "spirit", "int_caster": "intellect",
        "str_int_hybrid": "strength", "agi_int_hybrid": "agility"}
TIERS = (("greens", "uncommon", 60), ("blues", "rare", 63), ("epics", "epic", 75))
CRIT = (("rogue_combat", "crit_chance_physical"), ("warrior_fury", "crit_chance_physical"),
        ("hunter_marksmanship", "crit_chance_physical"), ("ranger_archery", "crit_chance_physical"),
        ("mage_fire", "crit_chance_spell"), ("warlock_destruction", "crit_chance_spell"),
        ("shaman_elemental", "crit_chance_spell"), ("tideweaver_tempest", "crit_chance_spell"))


def wear(char, mix, spec, rarity, il):
    import build_arathi_boss_loot as A
    import curve_pass as C
    from entities.item import Item
    for k in list(char.equipment.slots):
        char.equipment.slots[k] = None
    A.BLENDS["_fresh"] = mix
    for n, slot in enumerate(SLOTS):
        d = dict(name=f"qa {n}", slot=slot, item_level=il, rarity=rarity, required_level=60, item_id=f"qa{n}")
        if slot in ("main_hand", "off_hand"):
            if not spec["weapons"][slot]:
                continue
            d["weapon_type"] = spec["weapons"][slot]
        elif slot not in ("neck", "ring"):
            d["armor_type"] = "cloth" if slot == "back" else spec["armor_type"]
        A._solve(d, "_fresh")
        for b in ("primary_stats", "secondary_stats"):
            d[b] = {k: max(1, round(v)) for k, v in d[b].items()}
        C.fit_stats(d)
        C.fix_armour(d)
        item = Item(**d)
        char.inventory.append(item)
        char.equip_item(item)
    char._recalculate_derived_stats()


def main():
    import sim_tank_survival as T
    from entities.loot_generator import LootGenerator
    from tools import sim_role_balance as SR
    from tools.sim_class_balance import dress
    plans = json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8"))
    bad = []
    with T.quiet():
        gen = LootGenerator()
    for sid in T.DEFAULT_TANKS + ["tideweaver_leviathan"]:
        sp, got = plans[sid], {}
        m = MAIN[sp["stat_template"]]
        for how, mix in (("main", {m: .6, "stamina": .4}),
                         ("stacked", {m: .35, "stamina": .25, "defense_rating": .2, "dodge_rating": .2})):
            for tier, rarity, il in TIERS:
                random.seed(1)
                t = T.make_tank(sid, 60, gen, "rare")
                with T.quiet():
                    wear(t, mix, sp, rarity, il)
                got[how, tier] = t.dodge + t.parry
        print(f"  {sid:27}" + "  ".join(f"{h} {t} {v:3.0f}" for (h, t), v in got.items()))
        for key, most in ((("stacked", "greens"), 52), (("main", "blues"), 50), (("stacked", "blues"), 60)):
            if got[key] > most:
                bad.append(f"{sid}: {got[key]:.0f}% avoidance, {key[0]} {key[1]} (at most {most})")
        if got["main", "epics"] <= got["main", "blues"]:
            bad.append(f"{sid}: raid epics don't raise its avoidance")
    for sid, stat in CRIT:
        sp = plans[sid]
        random.seed(1)
        with T.quiet():
            c = SR.build(sid, 60, gen, dress)
            c = c[0] if isinstance(c, tuple) else c
            wear(c, {MAIN[sp["stat_template"]]: .55, stat: .3, "stamina": .15}, sp, "rare", 63)
        v = getattr(c, stat)
        print(f"  {sid:27}crit stacked blues {v:3.0f}")
        if v > 55:
            bad.append(f"{sid}: {v:.0f}% crit in blues (at most 55)")
    from entities.character import Character
    both = {"dodge", "parry"} & set(Character.CONVERSION_TARGETS)
    if both:
        bad.append(f"{sorted(both)} from a stat is converted twice")
    print("\n".join(["FAIL"] + ["  - " + b for b in bad]) if bad else "fresh 60s OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
