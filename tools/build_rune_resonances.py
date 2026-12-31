#!/usr/bin/env python3
"""Soul resonances, capstone pacts and living runes (Runecrafting past the ladder).

    PYTHONPATH=. python3 tools/build_rune_resonances.py

Kyle, 11 Dec 2026: "runes are on the soul bro, not item" and "for runestones i want to keep the 3 runes", then of the
ideas: "resonance is a cool idea, so does capstone pacts. living is also cool...", "we can have more resonances, since
we have a lot of runes, why not", "just build the things. overhealing as a shield is actually a good idea bro."

  RESONANCES  the three runes on the soul, read together. Any three of one role (an "Anyone" rune counts as every
              role) wake a role resonance; a named trio of families wakes its own, on top. Its numbers scale with the
              trio's lowest rank (a third at rank 1, all of it at rank 3).
  PACTS       a Capstone whose three runes agree with it: its drawback eases, or its strength grows.
  LIVING      a rune grows from kills while it's on a soul (Awakened 100, Attuned 300, Ascendant 750): its upside
              +10/20/30%, never its drawback, never past its rank. UPSIDE names, per family, the effect keys that are
              the good half (a rune's procs are always its good half).

Everything here is effect keys and proc shapes the game already runs (world/runes.py folds them in).
Writes data/runecrafting/resonances.json.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/runecrafting/resonances.json"

ROLE = {
    "damage": ("Warpath", {"all_damage": 0.03}, "Three damage runes: you deal 3% more damage."),
    "tank": ("Bulwark", {"damage_taken_pct": -0.03}, "Three tanking runes: you take 3% less damage."),
    "healing": ("Wellspring", {"healing_done": 0.03}, "Three healing runes: your heals are 3% stronger."),
    "balance": ("Balance", {"all_damage": 0.02, "healing_done": 0.02, "damage_taken_pct": -0.02},
                "A damage, a tanking and a healing rune: 2% more damage and healing, 2% less damage taken."),
}


def _buff(eid, name, mods, dur=3, chance=100, icd=0, trigger="on_kill", **kw):
    p = {"trigger": trigger, "chance": chance, "icd": icd,
         "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": dur, "stat_mods": mods,
                          "on_target": False}}
    p.update(kw)
    return p


#: (id, name, three families, effects, procs, text)
NAMED = [
    # ---- damage
    ("reaper", "The Reaper", ["execution", "devastation", "bloodlust"], {"low_health_damage_pct": 0.10},
     [{"trigger": "on_kill", "chance": 100, "icd": 0, "reset_cooldown": {"all": True, "turns": 1}}],
     "10% more damage to targets under 35% health, and every kill takes a turn off all your cooldowns."),
    ("tempest", "The Tempest", ["thunder", "chain_reaction", "precision"], {"crit_chance": 1},
     [{"trigger": "on_crit", "chance": 100, "icd": 1, "damage_flat": 80, "school": "nature"}],
     "+1% crit, and every crit calls a second bolt of lightning for 80."),
    ("wildfire", "Wildfire", ["sweeping", "chain_reaction", "rupture"], {"aoe_damage": 0.10}, [],
     "Your area attacks do 10% more."),
    ("plague", "The Plague", ["rot", "lingering", "piercing"], {"dot_damage": 0.12, "spell_penetration": 15}, [],
     "Your DoTs do 12% more and your spells ignore 15 more resistance."),
    ("overmind", "The Overmind", ["overload", "focus", "wellspring"], {"all_damage": 0.04},
     [{"trigger": "on_cast", "chance": 10, "icd": 3, "grant_resource": {"resource": "mana", "amount": 60}}],
     "4% more damage, and casting can give back 60 mana."),
    ("hunters_moon", "Hunter's Moon", ["pack", "bloodlust", "reaping"], {"pet_damage": 0.15},
     [{"trigger": "on_kill", "chance": 100, "icd": 0, "grant_resource": {"resource": "mana", "amount": 100}}],
     "Your pets do 15% more, and kills give 100 mana."),
    ("bloodthirst", "Bloodthirst", ["devourer", "bloodlust", "blood_pact"], {"max_health_pct": 0.04},
     [{"trigger": "on_kill", "chance": 100, "icd": 0, "heal_flat": 150}],
     "4% more health, and every kill heals you for 150."),
    ("glasswork", "Glasswork", ["precision", "devastation", "focus"], {"crit_chance": 1, "crit_damage_pct": 0.10}, [],
     "+1% crit and your crits do 10% more."),
    ("executioners_wake", "Executioner's Wake", ["execution", "rupture", "thunder"], {"low_health_damage_pct": 0.05},
     [{"trigger": "on_damage_cast", "chance": 10, "icd": 2, "damage_flat": 80}],
     "5% more damage to wounded targets, and your attacks can tear for 80 more."),
    ("siphon", "The Siphon", ["wellspring", "reaping", "piercing"], {"max_mana_pct": 0.06, "spell_penetration": 10}, [],
     "6% more mana and 10 more spell penetration."),
    ("fortunes_favour", "Fortune's Favour", ["fortune", "precision", "rupture"], {"gold_find_pct": 0.15, "crit_chance": 1},
     [], "15% more gold and +1% crit."),
    ("avalanche", "The Avalanche", ["sweeping", "overload", "chain_reaction"], {"aoe_damage": 0.08, "all_damage": 0.02},
     [], "Your area attacks do 8% more, and everything 2% more."),
    ("hunger_of_the_pack", "Hunger of the Pack", ["pack", "devourer", "rupture"], {"pet_damage": 0.10},
     [{"trigger": "on_damage_cast", "chance": 10, "icd": 2, "heal_flat": 60}],
     "Your pets do 10% more, and your attacks can heal you for 60."),
    ("long_night", "The Long Night", ["rot", "condensing", "execution"], {"dot_damage": 0.08, "low_health_damage_pct": 0.05},
     [], "Your DoTs do 8% more and 5% more to wounded targets."),
    # ---- tanking
    ("thornwall", "The Thornwall", ["thorns", "riposte", "rampart"], {"magic_damage_taken_pct": -0.04},
     [{"trigger": "on_block", "chance": 100, "icd": 0, "damage_flat": 90, "school": "physical"}],
     "4% less magic damage taken, and every block strikes back for 90."),
    ("paid_in_full", "Paid in Full", ["retaliation", "thorns", "flinch"], {"retaliation_pct": 0.10}, [],
     "Your Retaliation, and anything else of yours that strikes back at whoever hit you, does 10% more damage."),
    ("fortress", "The Fortress", ["bulwark", "ironhide", "bastion"], {"physical_damage_taken_pct": -0.04, "armor": 300},
     [], "4% less physical damage taken and +300 armour."),
    ("spellwall", "The Spellwall", ["warding", "steadfast", "last_stand"],
     {"magic_damage_taken_pct": -0.05, "stun_duration_reduction_pct": 0.2}, [],
     "5% less magic damage taken, and stuns on you are 20% shorter."),
    ("the_dance", "The Dance", ["evasion", "riposte", "second_wind"], {"dodge_rating": 2},
     [{"trigger": "on_avoid", "chance": 100, "icd": 1, "heal_flat": 80}],
     "+2 dodge, and every dodge or parry heals you for 80."),
    ("unbreakable", "Unbreakable", ["last_stand", "second_wind", "bastion"],
     {"low_health_damage_reduction_pct": 0.10, "healing_received_pct": 0.06}, [],
     "10% less damage taken below 35% health, and heals on you are 6% stronger."),
    ("juggernaut", "The Juggernaut", ["menace", "ironhide", "steadfast"], {"threat_generation_pct": 0.25, "armor": 200}, [],
     "25% more threat and +200 armour."),
    ("wildheart", "Wildheart", ["wild_hide", "evasion", "thorns"], {"dodge_rating": 2, "healing_received_pct": 0.05}, [],
     "+2 dodge, and heals on you are 5% stronger."),
    ("bastion_of_light", "The Bastion of Light", ["rampart", "bulwark", "warding"], {"damage_taken_pct": -0.03}, [],
     "3% less damage taken from everything."),
    ("iron_vow", "The Iron Vow", ["ironhide", "menace", "rampart"], {"armor": 300, "threat_generation_pct": 0.15}, [],
     "+300 armour and 15% more threat."),
    ("stormguard", "The Stormguard", ["thunder", "riposte", "warding"], {},
     [{"trigger": "on_avoid", "chance": 100, "icd": 1, "damage_flat": 90, "school": "nature"}],
     "Every dodge or parry calls lightning on your attacker for 90."),
    ("deep_roots", "Deep Roots", ["bastion", "wild_hide", "second_wind"], {"max_health_pct": 0.05},
     [{"trigger": "on_damage_taken", "chance": 10, "icd": 3, "heal_flat": 120}],
     "5% more health, and being hit can heal you for 120."),
    # ---- healing
    ("the_choir", "The Choir", ["communion", "radiance", "atonement"], {},
     [{"trigger": "on_heal_cast", "chance": 100, "icd": 0,
       "apply_effect": {"effect_id": "res_choir_ward", "name": "Choir's Ward", "effect_type": "buff", "duration": 2,
                        "stat_mods": {"overheal_to_shield": 1}, "on_target": False, "on_healed": True}}],
     "Your healing past full health becomes a shield on whoever you heal (up to 30% of their health)."),
    ("mercy", "Mercy", ["triage", "martyr", "serenity"], {"low_health_healing_pct": 0.15, "heal_cost_pct": 0.05}, [],
     "Heals 15% stronger on the badly wounded, and they cost 5% less."),
    ("lifeline", "The Lifeline", ["triage", "communion", "radiance"], {"low_health_healing_pct": 0.10, "healing_done": 0.03},
     [], "Heals 10% stronger on the badly wounded, and 3% stronger on everyone."),
    ("penitence", "Penitence", ["atonement", "martyr", "devourer"], {"healing_done": 0.05},
     [{"trigger": "on_damage_cast", "chance": 100, "icd": 0, "splash_heal": {"pct": 0.08, "max_targets": 1}}],
     "Heals 5% stronger, and your damage heals an ally for 8% of it."),
    ("still_waters", "Still Waters", ["serenity", "wellspring", "lingering"], {"heal_cost_pct": 0.06},
     [{"trigger": "on_cast", "chance": 10, "icd": 3, "grant_resource": {"resource": "mana", "amount": 60}}],
     "Heals cost 6% less, and casting can give back 60 mana."),
    ("sacrifice", "Sacrifice", ["martyr", "blood_pact", "bastion"], {"healing_done": 0.06, "max_health_pct": 0.06}, [],
     "Heals 6% stronger and 6% more health."),
    ("halo_of_mercy", "Halo of Mercy", ["radiance", "triage", "serenity"], {"heal_cost_pct": 0.05},
     [{"trigger": "on_heal_cast", "chance": 15, "icd": 2, "smart_heal_pct": 20}],
     "Heals cost 5% less and can send a fifth as much again to your most wounded ally."),
    # ---- across roles
    ("slow_burn", "The Slow Burn", ["lingering", "rot", "sweeping"], {"dot_damage": 0.10}, [],
     "Your DoTs do 10% more."),
    ("quickening", "The Quickening", ["condensing", "rupture", "overload"], {"all_ability_cost_pct": 0.06,
                                                                             "all_damage": 0.03}, [],
     "Abilities cost 6% less, and you deal 3% more damage."),
    ("golden_hour", "The Golden Hour", ["fortune", "reaping", "bloodlust"], {"gold_find_pct": 0.20},
     [{"trigger": "on_kill", "chance": 100, "icd": 0, "grant_resource": {"resource": "mana", "amount": 80}}],
     "20% more gold, and kills give 80 mana."),
    ("battle_medic", "The Battle Medic", ["atonement", "bastion", "steadfast"], {"healing_done": 0.04, "max_health_pct": 0.04},
     [], "Heals 4% stronger and 4% more health."),
    ("wardens_oath", "The Warden's Oath", ["menace", "rampart", "communion"], {"threat_generation_pct": 0.10,
                                                                               "healing_received_pct": 0.08}, [],
     "10% more threat, and heals on you are 8% stronger."),
    ("blood_and_iron", "Blood and Iron", ["blood_pact", "ironhide", "devourer"], {"armor": 250, "all_ability_cost_pct": 0.04},
     [], "+250 armour, and abilities cost 4% less."),
]

#: capstone family (or kind for the element conversions) -> (role the three runes must share, effects, text)
PACTS = {
    "glass_cannon": ("damage", {"damage_taken_pct": -0.10}, "With three damage runes, you take 15% more instead of 25%."),
    "dancer": ("tank", {"physical_damage_taken_pct": -0.15}, "With three tanking runes, the extra physical damage is halved."),
    "anvil": ("tank", {"physical_damage_taken_pct": -0.05, "armor": 300},
              "With three tanking runes, a further 5% less physical damage and +300 armour."),
    "grudge": ("tank", {"all_damage": 0.10}, "With three tanking runes, everything you do deals 10% more damage."),
    "colossus": ("tank", {"healing_received_pct": 0.17}, "With three tanking runes, the heal penalty is halved."),
    "mirror": ("tank", {"physical_damage_taken_pct": -0.10}, "With three tanking runes, the extra physical damage is halved."),
    "blood_rite": ("healing", {"max_health_pct": 0.10}, "With three healing runes, the health penalty is halved."),
    "hunger": ("healing", {"max_mana_pct": 0.17}, "With three healing runes, the mana penalty is halved."),
    "renewal": ("healing", {"healing_done": 0.10}, "With three healing runes, your heals are 10% stronger."),
    "surge": ("healing", {"healing_done": 0.10}, "With three healing runes, your heals are 10% stronger."),
    "echo": ("damage", {"all_damage": 0.03}, "With three damage runes, you deal 3% more damage."),
    "detonation": ("damage", {"dot_damage": 0.10}, "With three damage runes, your DoTs do 10% more."),
    "gambler": ("damage", {"crit_chance": 2}, "With three damage runes, +2% crit."),
    "chaos": ("damage", {"all_damage": 0.06}, "With three damage runes, you deal 6% more damage."),
    "convert": ("damage", {"all_damage": 0.05}, "With three damage runes, you deal 5% more damage."),
}

#: per family: the effect keys that are its upside (procs are always upside)
UPSIDE = {
    "riposte": [], "thorns": [], "retaliation": ["retaliation_pct"], "flinch": [], "patience": [], "bulwark": ["physical_damage_taken_pct"], "warding": ["magic_damage_taken_pct"],
    "bastion": ["max_health_pct"], "ironhide": ["armor"], "evasion": ["dodge_rating"],
    "last_stand": ["low_health_damage_reduction_pct"], "second_wind": [], "rampart": [], "wild_hide": [],
    "menace": ["threat_generation_pct"], "steadfast": ["stun_duration_reduction_pct"],
    "execution": ["low_health_damage_pct"], "rupture": [], "bloodlust": [], "precision": ["crit_chance"],
    "devastation": ["crit_damage_pct"], "thunder": [], "chain_reaction": [], "focus": ["all_damage"],
    "sweeping": ["aoe_damage"], "overload": ["all_damage"], "rot": ["dot_damage"], "piercing": ["spell_penetration"],
    "wellspring": [], "reaping": [], "devourer": [], "pack": ["pet_damage"], "condensing": ["rune_condense"],
    "lingering": ["rune_linger"], "communion": [], "radiance": [], "triage": ["low_health_healing_pct"],
    "serenity": ["heal_cost_pct"], "martyr": ["healing_done"], "atonement": [],
    "blood_pact": ["all_ability_cost_pct"], "fortune": ["gold_find_pct"],
}
GROWTH = [(100, "Awakened", 0.10), (300, "Attuned", 0.20), (750, "Ascendant", 0.30)]


def main():
    runes = json.loads((ROOT / "data/runecrafting/runes.json").read_text(encoding="utf-8"))["runes"]
    families = {v["family"] for v in runes.values() if not v["capstone"]}
    bad = [f"{rid}: unknown family {f}" for rid, _n, fams, *_ in NAMED for f in fams if f not in families]
    bad += [f"no upside tags for {f}" for f in families if f not in UPSIDE]
    seen = set()
    for rid, _n, fams, *_ in NAMED:
        key = frozenset(fams)
        if len(key) != 3:
            bad.append(f"{rid}: needs three different families")
        if key in seen:
            bad.append(f"{rid}: the same trio twice")
        seen.add(key)
    if bad:
        raise SystemExit("\n".join(bad))
    doc = {"_doc": __doc__.strip().splitlines()[0] + " Built by tools/build_rune_resonances.py.",
           "role": {k: {"name": n, "effects": e, "text": t} for k, (n, e, t) in ROLE.items()},
           "named": {rid: {"name": n, "families": f, "effects": e, "procs": p, "text": t}
                     for rid, n, f, e, p, t in NAMED},
           "pacts": {k: {"role": r, "effects": e, "text": t} for k, (r, e, t) in PACTS.items()},
           "upside": UPSIDE, "growth": [{"kills": k, "name": n, "bonus": b} for k, n, b in GROWTH]}
    OUT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(ROLE)} role resonances, {len(NAMED)} named, {len(PACTS)} pacts, {len(UPSIDE)} living families")


if __name__ == "__main__":
    main()
