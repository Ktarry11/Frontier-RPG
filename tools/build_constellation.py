#!/usr/bin/env python3
"""The Prestige constellation: every star, where it is, what it's joined to, and what it does (docs/prestige_constellation.md).

    python3 tools/build_constellation.py            check it and count it
    python3 tools/build_constellation.py --write    data/prestige/constellation.json

The content is written by hand in tools/stars/ (specs_a, specs_b, classes, deep). This lays it out and turns the little language into effects
that the game reads and a sentence that says exactly the same thing, so the words can't disagree with the numbers.

THE LITTLE LANGUAGE, atoms joined by ";":
  d:<ability>:12     deals 12% more            h: heals 12% more         c: 12% more likely to crit     x: 12% harder crits
  k:<ability>:1      cooldown 1 turn shorter   l: lasts 1 turn longer    p: 12% stronger                $: costs 12% less   t: hits 1 more enemy
  g:<key>:<n>        a key of the talent pool, in whole percent or points (GLOBAL below has the units and the words)
  law:<name>:<n>     a rule of combat/laws.py (LAWS below, or one of the families there: if_, per_ and the rest), or <what>_from_<stat>: n% of a stat added to another
  r:<stat>:<n>       the stat itself, as much as this at level 60 (RAW below)
A star about one ability is for everybody: whoever hasn't got that ability gets something like it instead (_else).
  @<when> <chance> <turns between> [ability+ability] > <what>      a thing that happens (WHEN and _what below)

THE GATES (Kyle, 25 Dec 2026: "heroic, mythic, T1, T1.5, T2....etc"; "a bit slower, but that's the idea"): 1 a heroic, 2 a mythic, 3 a raid,
4 the Fallen Bluffs, 5 to 8 raids that aren't in the game yet (T2, T3, T4, T5).

WHAT'S WHERE, from the middle out: the heart, the Keystone Ring, the corridors, the belt, each class's specs, the lane between the classes' first stars (with
the abilities they lend, tools/stars/shelves.py, and the landings, which are all one step from each other), the pictures, and the outer sky (tools/stars/outer.py).
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT = ROOT / "data" / "prestige" / "constellation.json"

from combat import laws as RULES          # noqa: E402
from stars import choices, classes, deep, more, outer, shelves, specs_a, specs_b, titles          # noqa: E402

F, P = 0.01, 1           # a fraction in the pool, or percent and points as they are
GLOBAL = {
    "strength_pct": (P, "your Strength by {n}%"), "agility_pct": (P, "your Agility by {n}%"), "intellect_pct": (P, "your Intellect by {n}%"),
    "spirit_pct": (P, "your Spirit by {n}%"), "stamina_pct": (P, "your Stamina by {n}%"), "all_stats_pct": (P, "all your stats by {n}%"),
    "max_health_pct": (F, "your maximum health by {n}%"), "max_mana_pct": (F, "your maximum mana by {n}%"),
    "physical_damage": (F, "your physical damage by {n}%"), "spell_damage": (F, "your spell damage by {n}%"), "all_damage": (F, "all damage you deal by {n}%"),
    "dot_damage": (F, "your damage over time by {n}%"), "aoe_damage": (F, "the damage of your area attacks by {n}%"),
    "crit_chance": (P, "your critical strike chance by {n}%"), "crit_damage_pct": (F, "the damage of all your critical strikes by {n}%"),
    "crit_damage_physical": (F, "the damage of your physical critical strikes by {n}%"), "crit_damage_spell": (F, "the damage of your spell critical strikes by {n}%"),
    "haste": (P, "your haste by {n}%"), "hit_rating": (P, "your chance to hit by {n}%"), "dodge": (P, "your chance to dodge by {n}%"),
    "parry": (P, "your chance to parry by {n}%"), "block": (P, "your chance to block by {n}%"), "block_value_pct": (F, "the amount you block by {n}%"),
    "armor_pct": (P, "your armor by {n}%"), "armor_penetration_pct": (P, "your armor penetration by {n}%"), "spell_penetration": (P, "your spell penetration by {n}"),
    "offhand_damage_pct": (F, "the damage of your off hand by {n}%"), "threat_generation_pct": (F, "the threat you make by {n}%"),
    "low_health_damage_pct": (F, "your damage to enemies below 35% health by {n}%"), "low_health_healing_pct": (F, "your healing on allies below 35% health by {n}%"),
    "pet_damage": (F, "the damage of your pets and summons by {n}%"), "pet_health": (F, "the health of your pets and summons by {n}%"),
    "pet_armor": (F, "the armor of your pets and summons by {n}%"), "healing_power_pct": (P, "your healing power by {n}%"),
    "stun_duration_reduction_pct": (F, None), "all_ability_cost_pct": (F, None), "heal_cost_pct": (F, None),
    "damage_taken_pct": (F, "the damage you take by {n}%"), "physical_damage_taken_pct": (F, "the physical damage you take by {n}%"),
    "magic_damage_taken_pct": (F, "the magic damage you take by {n}%"), "healing_received_pct": (F, "the healing you receive by {n}%"),
    "star_healing": (F, "your healing by {n}%"), "star_hot": (F, "your healing over time by {n}%"),
}
for _s in ("fire", "frost", "nature", "shadow", "holy", "arcane"):
    GLOBAL[f"{_s}_damage_pct"] = (F, f"your {_s.capitalize()} damage by {{n}}%")
#: the stats themselves: how they're said, and the name of a small star that gives one
RAW = {"strength": "Strength", "agility": "Agility", "intellect": "Intellect", "spirit": "Spirit", "stamina": "Stamina", "attack_power": "Attack Power", "spell_power": "Spell Power",
       "healing_power": "Healing Power", "armor": "Armor", "crit_rating": "Critical Strike Rating", "haste_rating": "Haste Rating", "mp5": "Mana every 5 seconds", "hp5": "Health every 5 seconds",
       "block_value": "Block Value"}
INTO = {"attack_power": "Attack Power", "spell_power": "Spell Power", "healing_power": "Healing Power", "armor": "Armor", "block_value": "Block Value", "haste": "Haste Rating", "crit": "Critical Strike Rating"}
#: the sheet shows spell power and healing on the item scale, and a conversion's lifted onto it (entities/power_scale.py)
LIFTED = {"spell_power": 1.875, "healing_power": 2.5}
ALIAS = {"healing_done_star": "star_healing", "hot_star": "star_hot", "healing_taken_pct": "healing_received_pct"}
LAWS = {
    "wounded_fury": "You deal up to {n}% more damage as your health falls.",
    "same_target": "Each hit in a row on the same enemy deals {n}% more, up to {n5}%. Hitting somebody else resets it.",
    "first_strike": "Your first hit on each enemy deals {n}% more damage.",
    "hardening": "Each hit you take lowers the damage you take by {n}% until you've had your next turn, up to {n5}%.",
    "every_third": "Every third damaging or healing ability you use is {n}% stronger.",
    "every_fourth": "Every fourth damaging or healing ability you use is {n}% stronger.",
    "fourth_free": "Every fourth ability you use costs nothing.",
    "death_save": "Once a fight, a blow that would kill you leaves you alive and heals you for {n}% of your maximum health.",
    "rested": "You deal {n}% more damage while you're above 70% health.",
    "overheal_shield": "{n}% of your healing past full health becomes a shield on whoever you healed for 4 turns, up to 30% of their maximum health.",
    "afflicted": "You deal {n}% more damage to enemies that are suffering from one of your damage over time effects.",
    "blood_price": "Your abilities cost {n}% less, and each one that costs anything takes 2% of your maximum health.",
    "reaping": "Each enemy that dies in a fight raises your damage by {n}% until the fight ends, up to {n4}%.",
    "alone": "You deal {n}% more damage while you have no pets or summons out.",
    "relentless": "Each turn in a row that you use a damaging ability raises your damage by {n}%, up to {n5}%. A turn without one resets it.",
    "fresh": "You take {n}% less damage while you're above 80% health.",
    "no_crit": "Your damage can't critically strike. You deal {n}% more damage.",
    "heal_no_crit": "Your heals can't critically heal. You heal for {n}% more.",
    "first_cc": "The first stun, fear, silence or root in each fight does nothing to you.",
    "single_worse": "Your attacks on a single enemy deal {n}% less damage.",
    "single_better": "Your attacks on a single enemy deal {n}% more damage.",
    "triage": "You heal allies below 35% health for {n}% more.",
    "healthy_less": "You heal allies above 75% health for {n}% less.",
    "kill_heal": "Killing an enemy heals you for {n}% of your maximum health.",
}
WHEN = {"hit": ("on_damage_cast", "Your damaging abilities"), "crit": ("on_crit", "Your critical strikes"), "heal": ("on_heal_cast", "Your heals"),
        "healcrit": ("on_heal_cast", "Your critical heals"), "swing": ("on_weapon_swing", "Your weapon swings"), "hurt": ("on_damage_taken", "Hits that you take"),
        "block": ("on_block", "Your blocks"), "avoid": ("on_avoid", "Your dodges and parries"), "kill": ("on_kill", "Your kills")}
BUFFS = {"dmg": ("damage_dealt_pct", "your damage"), "haste": ("haste", "your haste"), "crit": ("crit_chance", "your critical strike chance"),
         "dodge": ("dodge", "your chance to dodge"), "taken": ("damage_taken_pct", "the damage you take")}
FOES = {"taken": ("damage_taken_pct", "the damage they take"), "dealt": ("damage_dealt_pct", "the damage they deal"), "haste": ("haste", "their haste")}
SMALL_COST, COST = 1, {"small": 1, "notable": 3, "road": 3, "choice": 5, "great": 8, "belt": 1, "corridor": 3, "crossing": 6, "comet": 5,
                       "keystone": 8, "deep": 2, "herald": 6, "legend": 12, "centre": 20, "landing": 5, "borrow": 6, "discipline": 4, "beyond": 10}


def slug(c):
    return c.lower().replace(" ", "_")


def _abilities():
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("ability_id"):
                out[o["ability_id"]] = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in (ROOT / "data" / "abilities").glob("*.json"):
        walk(json.loads(f.read_text(encoding="utf-8")))
    return out


AB, PROBLEMS = _abilities(), []


def bad(what):
    PROBLEMS.append(what)


def _and(names):
    names = list(names)
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _turns(n):
    return f"{n} turn" + ("" if n == 1 else "s")


def _num(s):
    return float(s) if "." in s else int(s)


def parse(payload, prefix, name, where):
    """(effects, procs, text, else) of one star's payload. `prefix`: the class, for its abilities' ids. `else`: what somebody without the ability gets."""
    eff, procs, said, order, other = {}, [], [], {}, {}

    def ab(short):
        for i in (f"{prefix}_{short}", short):
            if i in AB:
                return i
        bad(f"{where} '{name}': no ability called {prefix}_{short}")
        return f"{prefix}_{short}"
    family = {}
    lines = []                                                  # (kind, n) -> the abilities it's for, so two of a kind share a sentence
    for atom in [a.strip() for a in payload.split(";") if a.strip()]:
        if atom[0] == "@":
            head, what = [x.strip() for x in atom[1:].split(">", 1)]
            bits = head.split()
            when, chance, icd = bits[0], int(bits[1]), int(bits[2])
            only = [ab(x) for x in bits[3].split("+")] if len(bits) > 3 else []
            procs.append(_proc(when, chance, icd, only, what, name, ab, where))
            if only:
                q = _proc(when, max(5, chance // 2), icd, [], what, name, ab, where)
                if "reset_cooldown" not in q or isinstance(q["reset_cooldown"], dict):
                    procs[-1]["else"] = q
            lines.append(("proc", procs[-1]["describe"]))
            continue
        kind, key, n = atom.split(":")
        n = _num(n)
        if kind == "g":
            key = ALIAS.get(key, key)
            if key not in GLOBAL:
                bad(f"{where} '{name}': no key {key}")
                continue
            unit, words = GLOBAL[key]
            eff[key] = round(eff.get(key, 0) + n * unit, 4)
            if key == "all_ability_cost_pct":
                lines.append(("say", f"Your abilities cost {abs(n)}% {'less' if n > 0 else 'more'}."))
            elif key == "heal_cost_pct":
                lines.append(("say", f"Your healing spells cost {n}% less."))
            elif key == "stun_duration_reduction_pct":
                lines.append(("say", f"Stuns on you are {n}% shorter."))
            else:
                lines.append(("up" if n > 0 else "down", words.format(n=abs(n))))
        elif kind == "r":
            if key not in RAW:
                bad(f"{where} '{name}': no stat {key}")
                continue
            eff[f"raw_{key}"] = eff.get(f"raw_{key}", 0) + n
            lines.append(("raw", f"{n} {RAW[key]}"))
        elif kind == "law" and "_from_" in key:
            into, src = key.split("_from_")
            eff[f"{key}_pct"] = round(n / 100 / LIFTED.get(into, 1), 5)
            lines.append(("say", f"{n}% of your {RAW[src]} is added to your {INTO[into]}."))
        elif kind == "law":
            said_ = LAWS[key].format(n=n, n4=n * 4, n5=n * 5) if key in LAWS else RULES.words(key, n)
            if said_ is None:
                bad(f"{where} '{name}': no law {key}")
                continue
            eff[f"law_{key}"] = eff.get(f"law_{key}", 0) + n
            fam, _, rest = key.partition("_")
            about, _, what_ = rest.rpartition("_")
            if fam in ("if", "per") and key not in LAWS:             # two about the same thing share a sentence
                if (fam, about) not in family:
                    family[(fam, about)] = {}
                    lines.append(("family", (fam, about)))
                family[(fam, about)][what_] = family[(fam, about)].get(what_, 0) + n
            else:
                lines.append(("say", said_))
        else:
            i = ab(key)
            a = AB.get(i, {})
            suffix, val = {"d": ("damage", n * F), "h": ("healing", n * F), "c": ("crit", n), "x": ("crit_damage", n * F), "k": ("cooldown", n), "l": ("duration", n),
                           "p": ("potency", n * F), "$": ("cost_pct", n * F), "t": ("extra_targets", n)}[kind]
            _sane(kind, n, i, a, name, where)
            k = f"ability_{i}_{suffix}"
            eff[k] = round(eff.get(k, 0) + val, 4)
            lines.append((kind + str(n), a.get("name", i)))
            _else(other.setdefault(i, {}), kind, n, a)
    # say it: same kind together
    for kind, what in lines:
        order.setdefault(kind, []).append(what)
    for kind, whats in order.items():
        if kind in ("say", "proc"):
            said += whats
        elif kind == "family":
            said += [RULES.words_together(*w, family[w]) for w in whats]
        elif kind == "raw":
            said.append("Adds " + _and(whats) + ".")
        elif kind in ("up", "down"):
            said.append(("Increases " if kind == "up" else "Reduces ") + _and(whats) + ".")
        else:
            k, n, them = kind[0], kind[1:], _and(whats)
            many = len(whats) > 1
            said.append({"d": f"{them} {'deal' if many else 'deals'} {n}% more damage.", "h": f"{them} {'heal' if many else 'heals'} for {n}% more.",
                         "c": f"{them} {'have' if many else 'has'} a {n}% higher critical strike chance.", "x": f"Critical strikes with {them} deal {n}% more damage.",
                         "k": f"{them} {'have' if many else 'has'} a cooldown {_turns(int(n)) if k == 'k' else n} shorter.",
                         "l": f"{them} {'last' if many else 'lasts'} {_turns(int(n)) if k == 'l' else n} longer.", "p": f"{them} {'are' if many else 'is'} {n}% stronger.",
                         "$": f"{them} {'cost' if many else 'costs'} {n}% less.", "t": f"{them} {'hit' if many else 'hits'} {n} more enemy."}[k])
    return eff, procs, " ".join(said), other


def _else(out, kind, n, a):
    """What a star about one ability gives to somebody who hasn't got it: {pool key: amount}, about a third as much of something wider."""
    t, area, school = a.get("effect_type"), a.get("target_type") in ("enemy_aoe", "party"), str(a.get("damage_school") or "physical")
    if kind == "d":
        key = "dot_damage" if t in ("dot", "spell_dot") else "aoe_damage" if area else "physical_damage" if school == "physical" else f"{school}_damage_pct"
        k, v = (key if key in GLOBAL else "spell_damage"), max(1, round(n / 4)) * F
    elif kind == "h":
        k, v = "star_hot" if t == "hot" else "star_healing", max(1, round(n / 5)) * F
    elif kind == "c":
        k, v = "crit_chance", max(1, round(n / 8))
    elif kind == "x":
        k, v = "crit_damage_pct", max(1, round(n / 4)) * F
    elif kind == "k":
        k, v = "haste", min(3, 1 + n)
    elif kind == "$":
        k, v = "all_ability_cost_pct", max(1, round(n / 8)) * F
    elif kind == "t":
        k, v = "aoe_damage", 4 * F
    elif t in ("dot", "spell_dot"):
        k, v = "dot_damage", 4 * F
    elif t == "hot":
        k, v = "star_hot", 4 * F
    elif t == "debuff":
        k, v = "haste", 2
    else:
        k, v = "max_health_pct", 2 * F
    out[k] = round(out.get(k, 0) + v, 4)


def say_effects(e):
    """A plain pool of effects, in words."""
    up, down, more = [], [], []
    for k, v in e.items():
        unit, w = GLOBAL[k]
        n = round(abs(v) / unit)
        if k == "all_ability_cost_pct":
            more.append(f"Your abilities cost {n}% less.")
        else:
            (up if v > 0 else down).append(w.format(n=n))
    return " ".join((["Increases " + _and(up) + "."] if up else []) + (["Reduces " + _and(down) + "."] if down else []) + more)


CAPS = {"first_cc": 1, "fourth_free": 1, "beacon_ticks": 100, "recall": 25, "refund": 30, "blood_price": 50, "death_save": 70}


def scale(payload, f):
    """The same thing, `f` times as much of it. What happens now and then stays as it's written, but happens more often."""
    out = []
    for atom in [a.strip() for a in payload.split(";") if a.strip()]:
        if atom[0] == "@":
            head, what = atom[1:].split(">", 1)
            b = head.split()
            b[1] = str(max(5, min(100, round(int(b[1]) * f))))
            out.append("@" + " ".join(b) + " >" + what)
            continue
        kind, key, n = atom.split(":")
        v = _num(n) * f
        v = (1 if v > 0 else -1) * max(1, round(abs(v)))
        if kind in ("k", "l", "t"):
            v = _num(n)                                      # turns are turns
        if kind == "law":
            v = min(v, CAPS.get(key, 10 ** 6))
            if key.endswith("_taken"):
                v = min(v, 45 if key.startswith("if_") else 6)
        out.append(f"{kind}:{key}:{v}")
    return "; ".join(out)


def together(*payloads):
    """Payloads in one, with two of the same thing added up."""
    got, rest = {}, []
    for p in payloads:
        for atom in [a.strip() for a in p.split(";") if a.strip()]:
            if atom[0] == "@":
                rest.append(atom)
            else:
                k, _, n = atom.rpartition(":")
                got[k] = got.get(k, 0) + _num(n)
    for k in got:
        if k.startswith("law:"):
            got[k] = min(got[k], CAPS.get(k[4:], 10 ** 6))
    return "; ".join([f"{k}:{n}" for k, n in got.items()] + rest)


HURTS = ("damage", "spell_damage", "ranged_damage", "dot", "spell_dot", "damage_and_heal", "damage_and_restore_mana")
MENDS = ("heal", "hot", "damage_and_heal")


def _sane(kind, n, i, a, name, where):
    """The kinds of thing that would do nothing: a cooldown that isn't there, a heal that doesn't heal."""
    t, cd = a.get("effect_type"), a.get("cooldown") or 0
    if kind == "k" and cd - n < 1:
        bad(f"{where} '{name}': {i}'s cooldown is {cd}, so {n} off it leaves nothing")
    if kind == "d" and t not in HURTS:
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't deal damage")
    if kind == "h" and t not in MENDS:
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't heal")
    if kind in ("c", "x") and t not in HURTS + MENDS:
        bad(f"{where} '{name}': {i} is a {t}, and it can't crit")
    if kind in ("c",) and t in ("dot", "spell_dot", "hot"):
        bad(f"{where} '{name}': {i} is a {t}, and those don't crit")
    if kind == "p" and t not in ("buff", "debuff"):
        bad(f"{where} '{name}': {i} is a {t}, and potency's for buffs")
    if kind == "l" and t not in ("buff", "debuff", "dot", "spell_dot", "hot", "shapeshift"):
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't last")
    if kind == "t" and a.get("target_type") != "enemy_aoe":
        bad(f"{where} '{name}': {i} hits one enemy")


def _proc(when, chance, icd, only, what, name, ab, where):
    trig, who = WHEN[when]
    p = {"trigger": trig, "chance": chance, "icd": icd, "power": "none"}
    if when == "healcrit":
        p["crit_only"] = True
    if only:
        p["ability_filter"] = only
        verb = {"crit": "Critical strikes with ", "heal": "Healing with "}.get(when, "")
        who = verb + _and(AB.get(i, {}).get("name", i) for i in only)
    b = what.split()
    k = b[0]
    of = {"heal": "the healing", "healcrit": "the healing", "hurt": "the damage"}.get(when, "the damage dealt")
    eid = "star_" + re.sub(r"\W+", "_", name.lower()).strip("_")
    if k == "buff":
        key, words = BUFFS[b[1]]
        n, t = int(b[2]), int(b[3])
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "buff", "duration": t, "on_target": False,
                             "stat_mods": {"crit_chance_physical": n, "crit_chance_spell": n} if b[1] == "crit" else {key: n / 100 if key == "damage_taken_pct" else n}}
        does = f"{'raise' if n > 0 else 'lower'} {words} by {abs(n)}% for {_turns(t)}"
    elif k == "foe":
        key, words = FOES[b[1]]
        n, t = int(b[2]), int(b[3])
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "debuff", "duration": t, "on_target": True, "stat_mods": {key: n / 100 if key == "damage_taken_pct" else n}}   # (that one's read as a fraction)
        does = (f"{'raise' if n > 0 else 'lower'} the enemy's haste by {abs(n)}% for {_turns(t)}" if b[1] == "haste"
                else f"make the enemy {'take' if b[1] == 'taken' else 'deal'} {abs(n)}% {'more' if n > 0 else 'less'} damage for {_turns(t)}")
    elif k == "res":
        if b[2].endswith("%"):
            p["grant_resource"] = {"resource": b[1], "pct_max": int(b[2][:-1]) / 100}
            does = f"give you {b[2]} of your {b[1]}"
        else:
            p["grant_resource"] = {"resource": b[1], "amount": int(b[2])}
            does = f"give you {b[2]} {b[1].replace('_', ' ').title()}"
    elif k == "reset":
        ids = [ab(x) for x in b[1].split("+")]
        p["reset_cooldown"] = ids
        does = f"make {_and(AB.get(i, {}).get('name', i) for i in ids)} ready again"
    elif k == "turn":
        n = int(b[2])
        if b[1] == "all":
            p["reset_cooldown"] = {"all": True, "turns": n}
            does = f"take {_turns(n)} off all your cooldowns"
        else:
            ids = [ab(x) for x in b[1].split("+")]
            p["reset_cooldown"] = {"abilities": ids, "turns": n}
            does = f"take {_turns(n)} off the cooldown of {_and(AB.get(i, {}).get('name', i) for i in ids)}"
    elif k == "leech":
        p["leech_pct"] = int(b[1]) / 100
        does = f"heal you for {b[1]}% of {of}"
    elif k == "smart":
        p["leech_pct"] = {"pct": int(b[1]) / 100, "smart": True}
        does = f"heal the most hurt person in your party for {b[1]}% of {of}"
    elif k == "splash":
        p["splash_damage"] = {"pct": int(b[1]) / 100, "max_targets": 3, "school": "same"}
        does = f"deal {b[1]}% of the damage to up to 3 other enemies"
    elif k == "spread":
        p["splash_heal"] = {"pct": int(b[1]) / 100, "max_targets": 3, "lowest": True}
        does = f"heal up to 3 other allies for {b[1]}% of the healing"
    elif k == "shield":
        p["shield_pct"] = {"pct": int(b[1]) / 100, "duration": 3, "effect_id": eid, "name": name}
        does = f"shield you for {b[1]}% of {of}"
    elif k == "ward":
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "buff", "duration": 3, "on_target": False, "stat_mods": {}, "absorb_pct_max_health": int(b[1]) / 100}
        does = f"shield you for {b[1]}% of your maximum health for 3 turns"
    elif k == "bonus":
        p["bonus_pct"] = int(b[1]) / 100
        does = f"hit again for {b[1]}% of the damage"
    elif k.startswith("bonus"):
        p["damage_flat"], p["school"] = int(b[1]), k[5:]
        does = f"burn whoever hit you for {b[1]} {k[5:].capitalize()} damage" if p["school"] == "fire" else f"strike back for {b[1]} {k[5:].capitalize()} damage"
    elif k == "extra":
        p["extra_attack"] = True
        does = "give you an extra attack"
    else:
        bad(f"{where} '{name}': what's '{what}'?")
        does = "?"
    one = bool(only) and (len(only) == 1 and when not in ("crit",) or when in ("heal", "healcrit"))
    if chance == 100 and one:
        v, _, rest = does.partition(" ")
        does = f"{v}s {rest}"
    an = "an" if str(chance)[0] == "8" or chance in (11, 18) else "a"
    p["describe"] = f"{who} {('has' if one else 'have') + f' {an} ' + str(chance) + '% chance to ' if chance < 100 else ''}{does}." + (f" (Once every {'turn' if icd == 1 else f'{icd} turns'}.)" if icd else "")
    return p


# ------------------------------------------------------------------------------------------------ the sky
NODES, LINKS = {}, set()
RC = 5300.0                    # where the pictures' centres are
UNIT, STEP = 27.0, 72.0
RJ, RROAD, RBELT, RWHEEL, RCROSS, RKEY = 4290.0, 4160.0, 3650.0, 3060.0, 2700.0, 2100.0


def wander(tag, most):
    """Somewhere between -most and most, the same every time for the same tag."""
    import zlib
    return ((zlib.crc32(("w" + tag).encode()) % 2001) / 1000 - 1) * most


def bend(x, y):
    """Where the sky really puts a point. Kyle, 26 Dec 2026: "The constellations don't need to be symmetrical either". Slow waves, so that what's close
    together stays about as close as it was."""
    f = min(1.0, 0.25 + math.hypot(x, y) / 7000)
    dx = 300 * math.sin(y / 1310 + 0.7) + 210 * math.sin((x + y) / 1730 + 2.1) + 120 * math.sin((x - 2 * y) / 1510 + 4.0)
    dy = 280 * math.sin(x / 1190 + 1.9) + 230 * math.sin((x - y) / 1890 + 0.4) + 120 * math.sin((2 * x + y) / 1610 + 5.2)
    return x + dx * f, y + dy * f


def bend_all():
    """Bend everything at once, at the end. A class's picture moves and turns in one piece, so that it's still a picture."""
    n, homes = len(classes.RING), []
    for k in range(n):
        a = 2 * math.pi * k / n
        c = polar(RC, a)
        p, q = bend(c[0] - 40 * math.cos(a), c[1] - 40 * math.sin(a)), bend(c[0] + 40 * math.cos(a), c[1] + 40 * math.sin(a))
        homes.append((c, bend(*c), math.atan2(q[1] - p[1], q[0] - p[0]) - a))
    for s in NODES.values():
        x, y = s["x"], s["y"]
        bx, by = bend(x, y)
        (cx, cy), (tx, ty), t = min(homes, key=lambda h: (h[0][0] - x) ** 2 + (h[0][1] - y) ** 2)
        d = math.hypot(x - cx, y - cy)
        if d < 620:
            t = (t + math.pi) % (2 * math.pi) - math.pi
            u, v = x - cx, y - cy
            rx, ry = tx + u * math.cos(t) - v * math.sin(t), ty + u * math.sin(t) + v * math.cos(t)
            w = max(0.0, min(1.0, (d - 300) / 320))
            w = w * w * (3 - 2 * w)
            bx, by = rx + (bx - rx) * w, ry + (by - ry) * w
        s["x"], s["y"] = round(bx), round(by)
    # and anything that ended up too close to something else is nudged off it
    for _ in range(60):
        grid, moved = {}, 0
        for s in NODES.values():
            grid.setdefault((int(s["x"] // 40), int(s["y"] // 40)), []).append(s)
        for s in NODES.values():
            gx, gy = int(s["x"] // 40), int(s["y"] // 40)
            for ax in (-1, 0, 1):
                for ay in (-1, 0, 1):
                    for o in grid.get((gx + ax, gy + ay), ()):
                        if o["id"] <= s["id"]:
                            continue
                        need = 34 if s["cost"] < 3 and o["cost"] < 3 else 42
                        dx, dy = o["x"] - s["x"], o["y"] - s["y"]
                        d = math.hypot(dx, dy)
                        if d < need:
                            if d < 0.5:
                                dx, dy, d = 1.0, 0.3, 1.04
                            k = (need - d) / 2 + 1
                            s["x"], s["y"], o["x"], o["y"], moved = s["x"] - dx / d * k, s["y"] - dy / d * k, o["x"] + dx / d * k, o["y"] + dy / d * k, moved + 1
        if not moved:
            break
    for s in NODES.values():
        s["x"], s["y"] = round(s["x"]), round(s["y"])


def polar(r, a):
    return r * math.sin(a), -r * math.cos(a)


def frame(a, v, u):
    """A point `u` out from the picture's centre and `v` round, for the class at angle a."""
    cx, cy = polar(RC, a)
    return cx + v * math.cos(a) + u * math.sin(a), cy + v * math.sin(a) - u * math.cos(a)


def star(sid, xy, kind, gate, region, **kw):
    if sid in NODES:
        bad(f"two stars called {sid}")
    NODES[sid] = {"id": sid, "x": round(xy[0]), "y": round(xy[1]), "kind": kind, "gate": gate, "region": region, "cost": COST[kind], **kw}
    return sid


def link(a, b, **kw):
    if a != b:
        LINKS.add((min(a, b), max(a, b)))


def thing(name, payload, prefix, where):
    e, p, t, o = parse(payload, prefix, name, where)
    said = [f"If you don't have {_and(AB.get(i, {}).get('name', i) for i in ids)}: {' '.join(w)}" for ids, w in _other_words(o, p)]
    return {"text": t, **({"effects": e} if e else {}), **({"procs": p} if p else {}), **({"else": o} if o else {}), **({"else_text": " ".join(said)} if said else {})}


def _other_words(o, procs):
    rows = {}
    for i, e in o.items():
        rows.setdefault(say_effects(e), []).append(i)
    out = {}
    for w, ids in rows.items():
        out.setdefault(tuple(ids), []).append(w)
    for q in procs:
        if q.get("else"):
            out.setdefault(tuple(q["ability_filter"]), []).append(q["else"]["describe"])
    return out.items()


def give(sid, name, payload, prefix, where):
    NODES[sid].update(name=name, **thing(name, payload, prefix, where))


def options(sid, opts, prefix, where, name=None):
    out = []
    for n, pay in opts:
        out.append({"name": n, **thing(n, pay, prefix, where)})
    NODES[sid].update(name=name or " or ".join(n for n, _ in opts), text="Pick one.", options=out)


class Pool:
    """Small stars, handed out so that no two in a row are the same and every spec gets an even mix. `mix`: what every other one comes from."""

    def __init__(self, atoms, mix=(), name=None):
        a, m = list(dict.fromkeys(atoms)), list(dict.fromkeys(mix))
        self.atoms, self.i, self.name = [x for i in range(max(len(a), len(m))) for x in (a[i % len(a)], *((m[i % len(m)],) if m else ()))], 0, name
        self.straight = bool(m)

    def next(self):
        self.i += 1
        if self.straight:
            return self.atoms[self.i % len(self.atoms)]
        return self.atoms[(self.i * 5 + self.i // len(self.atoms)) % len(self.atoms)] if len(self.atoms) % 5 else self.atoms[(self.i * 3) % len(self.atoms)]


def small(sid, xy, gate, region, pool, kind="small"):
    star(sid, xy, kind, gate, region)
    pay = pool.next()
    key = pay.split(";")[0].split(":")[1]
    give(sid, getattr(pool, "name", None) if pay[:3] == "law" and getattr(pool, "name", None) else RAW.get(key) if pay[0] == "r" else deep.SMALL_NAMES.get(key) or ODD.get(key, "Star"), pay, "", sid)
    return sid


#: names for the small stars that carry a little of a rule
ODD = {"thorns": "Thorns", "opening_shield": "Head Start", "refund": "Spare Change", "mend": "Share It Out", "if_boss_dmg": "Big Game", "if_early_dmg": "Quick Start", "if_hurt_taken": "Stubborn",
       "if_crowd_dmg": "Elbow Room", "kill_heal": "A Good Breakfast", "if_change_dmg": "Something New", "if_swift_dmg": "Light Feet", "if_slow_dmg": "Take Your Time", "burn": "Clean Fire",
       "if_shielded_dmg": "Well Wrapped", "pulse": "Steady Drip", "second_wind": "Second Wind", "per_turns_dmg": "Long Way Home", "selfish": "Some for Me", "dodge": "Dodge", "parry": "Parry",
       "block": "Block", "crit_chance": "Critical Strikes", "aoe_damage": "Wide Swings", "offhand_damage_pct": "The Other Hand", "star_healing": "Healing", "star_hot": "Healing Over Time", "hot_star": "Healing Over Time"}
#: what's mixed in with the percents, by what somebody's there to do: the stats themselves, and a little of a rule
MIX = {
 "str_physical": ["r:strength:4", "r:attack_power:7", "law:if_boss_dmg:1", "r:crit_rating:8", "law:thorns:3", "r:stamina:5"], "agi_physical": ["r:agility:4", "r:attack_power:7", "law:if_early_dmg:2", "r:crit_rating:8", "law:if_change_dmg:1", "r:haste_rating:8"],
 "int_caster": ["r:intellect:4", "r:spell_power:5", "law:refund:1", "r:haste_rating:8", "law:if_slow_dmg:2", "r:mp5:3"], "str_int_hybrid": ["r:strength:4", "r:intellect:4", "law:if_change_dmg:1", "r:stamina:5", "law:mend:1", "r:crit_rating:8"],
 "agi_int_hybrid": ["r:agility:4", "r:intellect:4", "law:if_change_dmg:1", "r:stamina:5", "law:if_swift_dmg:2", "r:haste_rating:8"], "spi_healer": ["r:spirit:5", "r:spell_power:5", "law:refund:1", "r:mp5:3"],
 "tank": ["r:stamina:6", "r:armor:70", "law:thorns:4", "r:hp5:5", "law:opening_shield:2", "law:if_hurt_taken:2", "r:block_value:4"], "healer": ["r:healing_power:7", "r:mp5:3", "r:spirit:4", "law:burn:3", "law:refund:1", "r:intellect:4", "law:opening_shield:2"]}


def road(tag, a, b, gate, region, pool, step=STEP, kind="small", via=None, join=None):
    """Small stars from star a to star b. `via`: a function 0..1 -> (x, y) when it isn't straight. Returns them in order."""
    ax, ay, bx, by = NODES[a]["x"], NODES[a]["y"], NODES[b]["x"], NODES[b]["y"]
    via = via or (lambda t: (ax + (bx - ax) * t, ay + (by - ay) * t))
    pts = [via(i / 40) for i in range(41)]
    n = max(1, round(sum(math.dist(p, q) for p, q in zip(pts, pts[1:])) / step))
    last, out = a, []
    for i in range(1, n):
        here = near(via(i / n), join) if join else None         # where two lines of a picture cross, they share a star
        s = here if here and math.dist(via(i / n), (NODES[here]["x"], NODES[here]["y"])) < 40 else small(f"{tag}{i}", via(i / n), gate, region, pool, kind)
        link(last, s)
        out.append(s)
        last = s
    link(last, b)
    return out


def arc(r, a0, a1):
    return lambda t: polar(r, a0 + (a1 - a0) * t)


#: eight stars round a middle, and none of them has to be a circle: how far out each one is, and how far round it's slid
LOOKS = [((1, .72, 1, .72, 1, .72, 1, .72), 0), ((1, 1.16, .82, 1.16, 1, 1.16, .82, 1.16), 0), ((1.1, .9, .66, .9, 1.1, .9, .66, .9), 0), ((1, 1, 1, 1, 1, 1, 1, 1), 0), ((1.14, .95, .8, .95, .9, 1.16, .78, .72), 0),
         ((.9, .72, 1.1, 1.18, .95, 1.18, 1.1, .72), 0), ((1.05, 1.2, 1.12, .8, 1, .7, .8, .95), 0), ((1.2, .7, .9, 1.1, .8, 1.1, .9, .7), 0), ((.85, 1.15, 1.2, 1.0, .85, .8, .75, .8), 0)]


def wheel(tag, at, gate, region, pool, n=8, r=76, turn=0.0, kind="small", shape=None):
    """n small stars in a ring round a middle (made by the caller as tag + 'c'). `shape`: a tag that says which of LOOKS it is, and how it's tilted."""
    import zlib
    ring, base = [], r
    look = LOOKS[zlib.crc32(shape.encode()) % len(LOOKS)][0] if shape else None
    tilt = wander(shape + "t", 0.22) if shape else 0
    for i in range(n):
        a = turn + 2 * math.pi * i / n + tilt
        r = base * (look[i % 8] if look else 1)
        ring.append(small(f"{tag}{i}", (at[0] + r * math.sin(a), at[1] - r * math.cos(a)), gate, region, pool, kind))
    for i in range(n):
        link(ring[i], ring[(i + 1) % n])
    return ring


def near(xy, ids):
    return min(ids, key=lambda i: math.dist(xy, (NODES[i]["x"], NODES[i]["y"])))


def spec_pool(spec, job=None):
    from world.spec_gear_needs import SPEC_GEAR
    _a, template, role = SPEC_GEAR[spec][:3]
    job = job or ("tank" if role == "tank" else "healer" if role == "healer" else "dps")
    if job == "tank":
        return Pool(deep.SMALL["tank"] + deep.SMALL[template][:2], MIX["tank"])
    if job == "healer":
        return Pool(deep.SMALL["healer"], MIX["healer"])
    return Pool(deep.SMALL[template], MIX[template])


def _points(line):
    return [tuple(float(v) for v in p.split(",")) for p in line.split()]


def build_class(k, c, specs, a=None, beside=None):
    """`a`: which way it lies, and `beside`: which way the spec that grows upward does, when it isn't the k-th of the ring (classes.LATE)."""
    n = len(classes.RING)
    a, cls, pre = 2 * math.pi * k / n if a is None else a, c["cls"], slug(c["cls"])
    mine = [s for s in specs if s.startswith(pre + "_") and s[len(pre) + 1:].count("_") <= 1 and _owner(s) == pre]
    pool = Pool([x for s in mine for x in spec_pool(s).atoms[:7]])
    place = {}

    def at(p):
        return frame(a, p[0] * UNIT, p[1] * UNIT)
    key = {tuple(_points(c["start"])[0]): "start", tuple(_points(c["star"])[0]): "star", tuple(_points(c["key"])[0]): "great"}
    count = [0]

    def corner(p):
        if p in place:
            return place[p]
        what = key.get(p)
        if what == "start":
            sid = star(f"{pre}.start", at(p), "small", 1, cls, name=cls, text=f"Every {cls} starts here. It's free.", start=True)
            NODES[sid]["cost"] = 0
        elif what == "star":
            sid = star(f"{pre}.star", at(p), "notable", 1, cls)
            options(sid, wider(c["notable"], pre), pre, cls, name=c["notable"][0])
        elif what == "great":
            sid = star(f"{pre}.great", at(p), "great", 3, cls)
            options(sid, c["great"] + tuned(outer.GREAT[cls], f=0.8), pre, cls, name=titles.GREAT[cls])
            NODES[sid]["use"] = "Great Star"
        else:
            count[0] += 1
            sid = small(f"{pre}.p{count[0]}", at(p), 1, cls, pool)
        place[p] = sid
        return sid
    lines = [_points(x) for x in c["shape"] + c.get("extra", [])]
    corners = {p for ln in lines for p in ln} | set(key)
    seg = 0
    for ln in lines:
        for p, q in zip(ln, ln[1:]):
            # a line that runs through another line's corner meets it there
            mid = sorted((r for r in corners if r not in (p, q) and _on(p, q, r)), key=lambda r: math.dist(p, r))
            for u, v in zip([p, *mid], [*mid, q]):
                A, B = corner(u), corner(v)
                if (min(A, B), max(A, B)) in LINKS or any(f"{pre}.l{i}_1" in NODES and _same(pre, i, A, B) for i in range(1, seg + 1)):
                    continue
                seg += 1
                made = road(f"{pre}.l{seg}_", A, B, 1, cls, pool, join=[i for i in NODES if i.startswith(pre + ".")])
                SEGS[(pre, seg)] = {A, B}
                del made
    for want in key:
        if want not in place:
            bad(f"{cls}: {key[want]} at {want} isn't on the picture")
    # the specs, in a fan below where you begin; one that does two jobs has a place in it for each
    from world.spec_gear_needs import SPEC_GEAR
    cols = []
    for sp in mine:
        role = SPEC_GEAR[sp][2]
        cols.append((sp, "tank" if role == "tank" else "healer" if role == "healer" else "dps", ""))
        if sp in choices.SECOND:
            cols.append((sp, choices.SECOND[sp], "_" + choices.SECOND[sp]))
    m = len(cols)
    # one of them grows up into the gap beside the picture, toward the outer sky, and the others go down (Kyle: "The start can let players have a choice
    # to go up or down")
    import zlib
    above = zlib.crc32(pre.encode()) % m
    below = [i for i in range(m) if i != above]
    wide, rad = {2: 350, 3: 300, 4: 262}[m - 1], 76
    start = f"{pre}.start"
    J = star(f"{pre}.gate", frame(a, 0, RJ - RC), "small", 2, cls)
    give(J, "The Way Out", "g:max_health_pct:2", pre, cls)
    a_ = a
    for i, (s, job, more) in enumerate(cols):
        up_ = i == above
        v = 0 if up_ else (below.index(i) - (m - 2) / 2) * wide + wander(pre + str(i) + "v", 14)
        side = 88
        a = (2 * math.pi * (k - 0.5) / n if beside is None else beside) if up_ else a_
        up, down = wander(f"{pre}{i}", 44), wander(f"{pre}{i}b", 40)        # no two of them at the same depth
        n1, n2, oa, ob = SPECS[s]
        sp, tag = spec_pool(s, job), f"{pre}.{s[len(pre) + 1:]}{more}"
        template = SPEC_GEAR[s][1]
        phys = "physical" in template or ("hybrid" in template and "melee" in SPEC_GEAR[s][2])
        hand = {"n1": [n1], "n2": [n2], "c": [oa, ob]}
        if s in choices.SECOND:                                      # what was written for its other job goes there
            hand = {p: [o for o in ops if (o[0] in choices.HAND_SECOND) == bool(more)] for p, ops in hand.items()}
        kit = choices.Kit(s, job, pre, AB, _own_abilities(s, pre))
        if kit.missing:
            bad(f"{s}: no abilities called {kit.missing}")
        got = {p: tuned(ops, len(hand.get(p, ()))) for p, ops in choices.nodes(kit, phys, hand).items()}
        for part, ops in got.items():
            if len(ops) != 4:
                bad(f"{tag}.{part} has {len(ops)} options")

        words = dict(PARTS, n1="{}: Heals") if job == "healer" else PARTS

        def big(part, at, kind, gate):
            sid = star(f"{tag}.{part}", at, kind, gate, cls, spec=s, job=job)
            options(sid, got[part], pre, s, name=titles.SPEC[tag][list(PARTS).index(part)])
            NODES[sid]["use"] = words[part].format(_spec_name(s, job, more))
            return sid
        ua, ub = (62 + up * 0.4, 352 + down * 0.6) if up_ else (-500 + up, -800 + down)
        out_ = 1 if up_ else -1                                     # which way it grows
        ca, cb = frame(a, v, ua), frame(a, v, ub)
        half = (ua + ub) / 2
        A = wheel(tag + ".a", ca, 1, cls, sp, turn=a + (math.pi if up_ else 0), r=rad, shape=tag)
        mid = big("n1", ca, "notable", 1)
        link(mid, A[0]), link(mid, A[4])
        road(tag + ".r", start, A[0], 1, cls, sp, step=104 if up_ else STEP, join=[i for i in NODES if i.startswith(pre + ".") and NODES[i]["cost"] == 1] if up_ else None)
        two = big("n2", frame(a, v, half), "notable", 1)
        link(A[4], two)
        B = wheel(tag + ".b", cb, 2, cls, sp, turn=a + (math.pi if up_ else 0), r=rad, shape=tag + "b")
        link(two, B[0])
        ch = big("c", cb, "choice", 2)
        link(ch, B[2]), link(ch, B[6])
        m1, m2 = big("m1", frame(a, v + side * out_, half + wander(tag + 'm', 20)), "notable", 1), big("m2", frame(a, v - side * out_, half + wander(tag + 'n', 20)), "notable", 1)
        link(A[5], m1), link(m1, B[7]), link(A[3], m2), link(m2, B[1])
        if up_:
            UP.append((tag, B[4], cls, sp))                         # joined to the outer sky when there is one
        else:
            road(tag + ".o", B[4], J, 2, cls, sp)
    return a_


SEGS, SPECS, OWN, UP = {}, {}, {}, []
PARTS = {"n1": "{}: Attacks", "n2": "{}: Fighting Style", "c": "{}: Specialty", "m1": "{}: Survival", "m2": "{}: Stats"}
JOB_WORD = {"dps": "Damage", "tank": "Tank", "healer": "Healer"}


def _spec_name(s, job, more):
    pre = _owner(s)
    return f"{s[len(pre) + 1:].replace('_', ' ').title()} {pre.replace('_', ' ').title().replace(' Of ', ' of ')}" + (f" {JOB_WORD[job]}" if s in choices.SECOND else "")


def _own_abilities(s, pre):
    """The abilities that are this spec's own: its data says so, or its tree teaches them."""
    if not OWN:
        def walk(o, t):
            if isinstance(o, dict):
                t = o.get("tree_id", t)
                u = o["effects"].get("unlock_ability") if isinstance(o.get("effects"), dict) else None
                for x in ([u] if isinstance(u, str) else u or []):
                    OWN.setdefault(t, set()).add(x)
                for v in o.values():
                    walk(v, t)
            elif isinstance(o, list):
                for v in o:
                    walk(v, t)
        for f in sorted((ROOT / "data" / "talents").rglob("*.json")):
            walk(json.loads(f.read_text(encoding="utf-8")), None)
    return [i for i, a in AB.items() if i.startswith(pre + "_") and (s in (a.get("specs") or ()) or i in OWN.get(s, ()))]


#: how strong what's made from the lists is, next to how it's written there (tools/sim_prestige.py: 1.0 gave x2.5 at 120 points)
TUNE = 0.62


def tuned(ops, keep=0, f=TUNE):
    return [o if i < keep else (o[0], scale(o[1], f)) for i, o in enumerate(ops)]


def wider(own, key, f=1.0):
    """A star that belongs to nobody's spec: what was written for it, and three more that anybody could want (a way to hurt, a way to mend, a way to last)."""
    import zlib
    k, out = zlib.crc32(key.encode()), [own]
    for row, by in ((choices.AFTER, 1), (choices.AFTER_HEAL + choices.SAVING[:6], 29), (choices.LAST + choices.KEEP, 37)):
        for j in range(len(row)):
            n, pay = row[(k // by + j) % len(row)]
            if n not in [o[0] for o in out]:
                out.append((n, scale(pay, f * TUNE)))
                break
    return out


def _same(pre, i, A, B):
    return SEGS.get((pre, i)) == {A, B}


def _on(p, q, r):
    d = math.dist(p, q)
    return d > 0 and abs(math.dist(p, r) + math.dist(r, q) - d) < 0.02


def _owner(spec):
    best = ""
    for c in classes.RING + classes.LATE:
        s = slug(c["cls"])
        if spec.startswith(s + "_") and len(s) > len(best):
            best = s
    return best


def build():
    SPECS.update(specs_a.S), SPECS.update(specs_b.S)
    from world.spec_gear_needs import SPEC_GEAR
    order = [s for s in SPEC_GEAR if s in SPECS or s != "_unassigned"]
    for s in order:
        if s != "_unassigned" and s not in SPECS:
            bad(f"nothing written for {s}")
    for s in SPECS:
        if s not in SPEC_GEAR:
            bad(f"no spec called {s}")
    n = len(classes.RING)
    ang = {}
    for k, c in enumerate(classes.RING):
        ang[c["cls"]] = build_class(k, c, [s for s in order if s in SPECS])
    # the roads between neighbours, with a star in the middle that belongs to both
    for k, c in enumerate(classes.RING):
        d = classes.RING[(k + 1) % n]
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        A, B = f"{slug(c['cls'])}.gate", f"{slug(d['cls'])}.gate"
        mid = star(f"road.{slug(c['cls'])}", polar(RROAD, (a0 + a1) / 2), "road", 2, f"{c['cls']} and {d['cls']}")
        options(mid, wider(c["road"], "road" + c["cls"]), slug(c["cls"]), "road", name=c["road"][0])
        pool = Pool(["g:max_health_pct:1", "g:stamina_pct:1", "g:haste:1", "g:all_stats_pct:1", "g:healing_taken_pct:1", "g:threat_generation_pct:3"])
        for tag, x, y, t0, t1 in (("a", A, mid, a0, (a0 + a1) / 2), ("b", mid, B, (a0 + a1) / 2, a1)):
            rr = (lambda t, t0=t0, t1=t1, tag=tag: polar(RJ + (RROAD - RJ) * (t if tag == "a" else 1 - t), t0 + (t1 - t0) * t))
            road(f"road.{slug(c['cls'])}.{tag}", x, y, 2, NODES[mid]["region"], pool, via=rr)
    # the belt: one ring of small stars, a stretch for each corridor
    owner = {}
    for cor in deep.CORRIDORS:
        for m in cor["members"]:
            owner.setdefault(m, []).append(cor["id"])
    COR = {c["id"]: c for c in deep.CORRIDORS}
    home = {}
    for c in classes.RING:
        if c["cls"] not in owner:
            bad(f"{c['cls']} is in no corridor")
        home[c["cls"]] = owner[c["cls"]][0]
    pools = {c["id"]: Pool(c["pool"], COR_MIX[c["id"]]) for c in deep.CORRIDORS}
    total = n * 10
    belt = []
    for i in range(total):
        cls = classes.RING[((i + 5) // 10) % n]["cls"]
        cor = home[cls]
        belt.append(small(f"belt.{i}", polar(RBELT, 2 * math.pi * i / total), 3, COR[cor]["name"], pools[cor], "belt"))
    for i in range(total):
        link(belt[i], belt[(i + 1) % total])
    for k, c in enumerate(classes.RING):
        road(f"{slug(c['cls'])}.down", f"{slug(c['cls'])}.gate", belt[k * 10], 3, COR[home[c["cls"]]]["name"], pools[home[c["cls"]]])
    # the corridors' own wheels, and the crossing where you pick
    keys = []
    for i, (name, pay) in enumerate(deep.KEYSTONES):
        sid = star(f"key.{i}", polar(RKEY, 2 * math.pi * i / len(deep.KEYSTONES)), "keystone", 4, "The Keystone Ring")
        give(sid, name, pay, "", "keystone")
        keys.append(sid)
    ring_pool = Pool(["g:all_stats_pct:1", "g:max_health_pct:1", "g:all_damage:1", "g:healing_done_star:1", "g:haste:1", "g:damage_taken_pct:-1", "g:crit_damage_pct:2"])
    for i, sid in enumerate(keys):
        a0, a1 = (2 * math.pi * j / len(keys) for j in (i, i + 1))
        road(f"ring.{i}_", sid, keys[(i + 1) % len(keys)], 4, "The Keystone Ring", ring_pool, via=arc(RKEY, a0, a1), step=78)
    for cor in deep.CORRIDORS:
        mem = [m for m in cor["members"] if home[m] == cor["id"]] or cor["members"]
        idx = [next(k for k, c in enumerate(classes.RING) if c["cls"] == m) for m in mem]
        idx = [i if i - idx[0] >= -1 else i + n for i in idx]
        lo, hi = 2 * math.pi * min(idx) / n, 2 * math.pi * max(idx) / n
        if min(idx) == 0 and any(c == "Tinker" for c in mem):            # the stretch that goes over the top of the ring
            lo = -2 * math.pi / n
            hi = 2 * math.pi * max(i for i in idx if i < n - 1) / n
        centre, span = (lo + hi) / 2, min(hi - lo, 0.95)
        pool, wheels = pools[cor["id"]], []
        for j, (name, pay) in enumerate(cor["wheels"]):
            aa = centre + (j - 1.5) / 3 * span * 0.92
            at, tag = polar(RWHEEL, aa), f"{cor['id']}.w{j}"
            ring = wheel(tag + "_", at, 3, cor["name"], pool, n=9, r=88, turn=aa, kind="belt", shape=tag)
            mid = star(tag, at, "corridor", 3, cor["name"])
            options(mid, wider((name, pay), tag, 1.1), "", cor["name"], name=name)
            link(mid, ring[0]), link(mid, ring[4])
            b = near(polar(RBELT, aa), belt)
            road(tag + "up", b, near((NODES[b]["x"], NODES[b]["y"]), ring), 3, cor["name"], pool, kind="belt")
            wheels.append((aa, ring))
        cross = star(f"{cor['id']}.cross", polar(RCROSS, centre), "crossing", 3, cor["name"])
        options(cross, cor["choice"] + tuned(outer.CROSS[cor["id"]], f=0.8), "", cor["name"], name=titles.CROSSING[deep.CORRIDORS.index(cor)])
        for j, (aa, ring) in enumerate(wheels):
            here = near(polar(RCROSS, aa), ring)
            road(f"{cor['id']}.in{j}_", here, cross, 3, cor["name"], pool, kind="belt")
        road(f"{cor['id']}.deep", cross, near(polar(RKEY, centre), keys), 4, "The Keystone Ring", ring_pool)
        for j in (0, 3):
            aa, ring = wheels[j]
            road(f"{cor['id']}.deep{j}_", near(polar(RKEY, aa), ring), near(polar(RKEY, aa), keys), 4, "The Keystone Ring", ring_pool)
    # the comets
    for i, (x, y, name, pay) in enumerate(deep.COMETS):
        ends = []
        for cls in (x, y):
            pre = slug(cls)
            at = frame(ang[cls], 118, RJ - RC - 96)
            sid = star(f"comet.{i}.{pre}", at, "comet", 4, "The Comets", comet=True)
            give(sid, name, pay, "", "comet")
            link(f"{pre}.gate", sid)
            ends.append(sid)
        link(*ends)
        NODES[ends[0]]["to"], NODES[ends[1]]["to"] = ends[1], ends[0]
    # the heart
    legends = []
    for i, d in enumerate(deep.HEART):
        aa = 2 * math.pi * (i + 0.5) / 6
        pool = Pool(d["pool"])
        rings = []
        for j, (name, pay) in enumerate(d["wheels"]):
            at, tag = polar(1290, aa + (j - 0.5) * 0.36), f"{d['id']}.w{j}"
            ring = wheel(tag + "_", at, 5, d["name"], pool, n=10, r=106, turn=aa, kind="deep", shape=tag)
            mid = star(tag, at, "herald", 5, d["name"])
            options(mid, wider((name, pay), tag, 2.0), "", d["name"], name=name)
            link(mid, ring[0]), link(mid, ring[5])
            k = near(polar(RKEY, aa + (j - 0.5) * 0.5), keys)
            road(tag + "in", k, near((NODES[k]["x"], NODES[k]["y"]), ring), 5, d["name"], pool, kind="deep")
            rings.append(ring)
        L = star(f"{d['id']}.legend", polar(900, aa), "legend", 5, d["name"])
        options(L, d["legends"] + outer.LEGENDS[d["id"]], "", d["name"], name=titles.LEGEND[deep.HEART.index(d)])
        for j, ring in enumerate(rings):
            road(f"{d['id']}.to{j}_", near((NODES[L]["x"], NODES[L]["y"]), ring), L, 5, d["name"], pool, kind="deep")
        legends.append((aa, L, pool, d))
    inner = []
    cp = Pool(["g:all_stats_pct:2", "g:max_health_pct:2", "g:all_damage:2", "g:healing_done_star:2", "g:damage_taken_pct:-2"])
    for i in range(18):
        inner.append(small(f"heart.{i}", polar(360, 2 * math.pi * i / 18), 6, "The Heart", cp, "deep"))
    for i in range(18):
        link(inner[i], inner[(i + 1) % 18])
    for aa, L, pool, d in legends:
        road(f"{d['id']}.last", L, near(polar(360, aa), inner), 6, "The Heart", cp, kind="deep")
    c = star("heart.first", (0, 0), "centre", 6, "The Heart")
    give(c, *deep.CENTRE, "", "centre")
    for i in range(0, 18, 3):
        s = small(f"heart.s{i}", polar(180, 2 * math.pi * i / 18), 6, "The Heart", cp, "deep")
        link(inner[i], s), link(s, c)


    lanes()
    outer_sky(ang)
    bend_all()
    late(order)


#: what the corridors' small stars have besides their percents
COR_MIX = {
 "warpath": ["r:strength:5", "r:armor:90", "law:thorns:4", "r:attack_power:9", "law:if_crowd_dmg:2"], "covenant": ["r:healing_power:9", "r:spirit:5", "law:burn:4", "r:mp5:4", "law:selfish:4"],
 "pact": ["r:spell_power:6", "r:stamina:6", "law:kill_heal:1", "r:haste_rating:10", "law:if_late_dmg:2"], "predator": ["r:agility:5", "r:crit_rating:10", "law:if_early_dmg:3", "r:attack_power:9", "law:if_boss_dmg:2"],
 "primal": ["r:spirit:5", "r:hp5:7", "law:mend:2", "r:agility:5", "law:if_change_dmg:2"], "nexus": ["r:intellect:5", "r:spell_power:6", "law:refund:1", "r:haste_rating:10", "law:if_slow_dmg:3"]}


def clear(places, gap):
    """The first of some places with nothing within `gap` of it, or the clearest."""
    best, far = None, -1
    for xy in places:
        d = min(math.hypot(xy[0] - s["x"], xy[1] - s["y"]) for s in NODES.values())
        if d >= gap:
            return xy
        if d > far:
            best, far = xy, d
    return best


def lanes():
    """From each class's first star to the next one's, with what the two of them lend along the way, and the landings."""
    n = len(classes.RING)
    for k, c in enumerate(classes.RING):
        d = classes.RING[(k + 1) % n]
        x, y, a = slug(c["cls"]), slug(d["cls"]), 2 * math.pi * k / n
        A, B, mid = f"{x}.start", f"{y}.start", 2 * math.pi * (k + 0.5) / n
        both = f"{c['cls']} and {d['cls']}"
        hub = star(f"lane.{x}", polar(5085, mid), "notable", 1, both)
        options(hub, wider(("Half of Each", "g:all_stats_pct:2; law:per_classes_dmg:1; law:per_classes_heal:1"), "lane" + x), "", both, name="Halfway There")
        pool = Pool(["g:all_stats_pct:1", "g:max_health_pct:1", "g:haste:1", "g:crit_chance:1", "g:healing_taken_pct:1"], ["r:stamina:6", "r:crit_rating:10", "law:refund:1", "r:haste_rating:10", "law:if_change_dmg:1", "r:hp5:6"])
        r0 = math.hypot(NODES[A]["x"], NODES[A]["y"])
        r1 = math.hypot(NODES[B]["x"], NODES[B]["y"])
        mine = [i for i in NODES if i.startswith((x + ".", y + "."))]
        ways = []
        for tag, p, q, t0, t1, ra, rb in (("a", A, hub, a, mid, r0, 5085), ("b", hub, B, mid, 2 * math.pi * (k + 1) / n, 5085, r1)):
            via = (lambda t, t0=t0, t1=t1, ra=ra, rb=rb: polar(ra + (rb - ra) * t, t0 + (t1 - t0) * t))
            ways.append(road(f"lane.{x}.{tag}", p, q, 1, both, pool, via=via, join=mine, step=76))
        for cls, j, way, turn in ((c["cls"], 0, ways[0], 1), (d["cls"], 1, ways[1][::-1], -1)):
            name, ids = shelves.S[cls][j]
            pre, w = slug(cls), way[min(3, len(way) - 1)]
            sx, sy = NODES[w]["x"], NODES[w]["y"]
            aw = math.atan2(sx, -sy)
            rr = math.hypot(sx, sy)
            at = clear([polar(rr + u, aw + turn * v / 5000) for u in (100, 120, 140, 90, 160, -100) for v in (40, 70, 0, 100)], 62)
            sid = star(f"{pre}.lend{j}", at, "borrow", 1, cls)
            NODES[sid].update(name=name, lender=cls, text="Pick one to borrow.", options=[lent(f"{pre}_{i}", cls) for i in ids.split()])
            link(w, sid)
    landings = []
    for k, c in enumerate(classes.RING):
        pre, a = slug(c["cls"]), 2 * math.pi * k / n
        s = NODES[f"{pre}.start"]
        lx, u0 = 0, math.hypot(s["x"], s["y"]) - RC
        at = clear([frame(a, v, u0 + u) for u in (-62, -80, -50, -95, 60) for v in (0, -26, 26, -60, 60, -90, 90)], 50)
        sid = star(f"{pre}.landing", at, "landing", 1, c["cls"])
        NODES[sid].update(name=f"The {c['cls']}'s Landing", text="This connects straight to every other class's landing, so you can jump across the sky.")
        link(f"{pre}.start", sid)
        landings.append(sid)
    del lx
    return landings


def late(order):
    """The classes that came after the sky was drawn (classes.LATE), last of all and after everything's been bent, so that not one of the older stars moves."""
    global RC, RJ
    spines = [i for i in NODES if re.fullmatch(r"arm\.\d+\.\d+", i)]
    for c in classes.LATE:
        pre, cls = slug(c["cls"]), c["cls"]
        a, was, ups = math.radians(c["at"][0]), (RC, RJ), len(UP)
        RC, RJ = c["at"][1], c["at"][1] - 1010.0
        build_class(0, c, [s for s in order if s in SPECS], a, a - 560.0 / RC)
        # the landing, and what it lends, beside where it begins
        u0 = math.hypot(NODES[f"{pre}.start"]["x"], NODES[f"{pre}.start"]["y"]) - RC
        land = star(f"{pre}.landing", clear([frame(a, v, u0 + u) for u in (-62, -80, -50, -95, 60) for v in (0, -26, 26, -60, 60, -90, 90)], 50), "landing", 1, cls)
        NODES[land].update(name=f"The {cls}'s Landing", text="This connects straight to every other class's landing, so you can jump across the sky.")
        link(f"{pre}.start", land)
        for j, turn in enumerate((-1, 1)):
            name, ids = shelves.S[cls][j]
            at = clear([frame(a, turn * v, u0 + u) for v in (170, 200, 140, 230) for u in (0, 30, -30, 60)], 62)
            sid = star(f"{pre}.lend{j}", at, "borrow", 1, cls)
            NODES[sid].update(name=name, lender=cls, text="Pick one to borrow.", options=[lent(f"{pre}_{i}", cls) for i in ids.split()])
            link(f"{pre}.start", sid)
        # and the way to the nearest arm of the spiral from the far end of it, with a star halfway
        gate = NODES[f"{pre}.gate"]
        for (tag, b, _c, sp), end in [*((u, "o") for u in UP[ups:]), ((f"{pre}.arm", f"{pre}.gate", cls, Pool(["g:max_health_pct:1", "g:stamina_pct:1", "g:haste:1", "g:all_stats_pct:1", "g:healing_taken_pct:1"])), "")]:
            x = near((NODES[b]["x"], NODES[b]["y"]), spines)
            deep_ = NODES[x]["gate"]
            if end:
                road(f"{tag}.o", b, x, deep_, "The Six Arms", sp, kind="deep", step=84)
                continue
            mid = star(f"road.{pre}", ((gate["x"] + NODES[x]["x"]) / 2, (gate["y"] + NODES[x]["y"]) / 2), "road", 2, cls)
            options(mid, wider(c["road"], "road" + cls), pre, "road", name=c["road"][0])
            road(f"road.{pre}.a", b, mid, 2, cls, sp)
            road(f"road.{pre}.b", mid, x, deep_, "The Six Arms", sp, kind="deep", step=84)
        RC, RJ = was
        for i in [i for i in NODES if i.startswith((pre + ".", f"road.{pre}"))]:
            NODES[i]["x"], NODES[i]["y"] = round(NODES[i]["x"]), round(NODES[i]["y"])


def lent(i, cls):
    """One ability on a class's shelf."""
    a = AB.get(i)
    if a is None:
        bad(f"{cls} can't lend {i}")
        return {"name": i, "text": "?"}
    t = a["effect_type"]
    if t in HURTS or t in MENDS:
        own = {f"ability_{i}_{k}": 0.15 for k, them in (("damage", HURTS), ("healing", MENDS)) if t in them}
        say = f"{a['name']} is 15% stronger."
    elif t == "summon_pet":
        own, say = {"pet_damage": 0.12, "pet_health": 0.12}, "Your pets and summons have 12% more health and deal 12% more damage."
    elif (a.get("cooldown") or 0) >= 3:
        own, say = {f"ability_{i}_cooldown": 1}, f"{a['name']} has a cooldown 1 turn shorter."
    elif t in ("buff", "debuff"):
        own, say = {f"ability_{i}_duration": 1, "max_health_pct": 0.02}, f"{a['name']} lasts 1 turn longer. Increases your maximum health by 2%."
    else:
        own, say = {"all_stats_pct": 2}, "Increases all your stats by 2%."
    return {"name": a["name"], "borrow": i, "text": a.get("description") or a["name"], "own": own, "own_text": say}


# ------------------------------------------------------------------------------------------------ the outer sky
def _ring_shape(n, r):
    return [(r * math.sin(2 * math.pi * i / n), -r * math.cos(2 * math.pi * i / n)) for i in range(n)], [(i, (i + 1) % n) for i in range(n)], [0, n // 2]


def _star_shape(n, r):
    p = [((r if i % 2 == 0 else r * 0.62) * math.sin(math.pi * i / n), -(r if i % 2 == 0 else r * 0.62) * math.cos(math.pi * i / n)) for i in range(2 * n)]
    return p, [(i, (i + 1) % (2 * n)) for i in range(2 * n)], [1, 1 + n - n % 2]


def _poly_shape(n, r, each=3):
    c = [(r * math.sin(2 * math.pi * i / n), -r * math.cos(2 * math.pi * i / n)) for i in range(n)]
    p = [(c[i][0] + (c[(i + 1) % n][0] - c[i][0]) * j / each, c[i][1] + (c[(i + 1) % n][1] - c[i][1]) * j / each) for i in range(n) for j in range(each)]
    return p, [(i, (i + 1) % len(p)) for i in range(len(p))], [each // 2, len(p) // 2 + each // 2]


def _spiral_shape(r):
    p = []
    for i in range(12):
        a, d = i * 0.62, r * (0.52 + 0.052 * i)
        p.append((d * math.sin(a), -d * math.cos(a)))
    return p, [(i, i + 1) for i in range(11)], [0]


def _cross_shape(r):
    p = [(math.sin(q * math.pi / 2) * d, -math.cos(q * math.pi / 2) * d) for q in range(4) for d in (r * 0.42, r * 0.72, r)]
    d = r * 0.72
    p += [(math.sin(q * math.pi / 2 + math.pi / 4) * d, -math.cos(q * math.pi / 2 + math.pi / 4) * d) for q in range(4)]
    return p, [(q * 3 + j, q * 3 + j + 1) for q in range(4) for j in (0, 1)] + [(q * 3 + 1, 12 + q) for q in range(4)] + [((q * 3 + 4) % 12, 12 + q) for q in range(4)], [0, 6]


def _moon_shape(r):
    out = [(r * math.sin(a), -r * math.cos(a)) for a in (0.5 + i * (2 * math.pi - 1.0) / 8 for i in range(9))]
    p = out + [(r * 0.62 * math.sin(a), -r * 0.62 * math.cos(a)) for a in (1.2, 2.6, 3.7, 5.08)]
    return p, [(i, i + 1) for i in range(8)] + [(0, 9), (9, 10), (10, 11), (11, 12), (12, 8)], [10, 11]


SHAPES = [lambda r: _ring_shape(10, r), lambda r: _star_shape(6, r * 1.12), lambda r: _poly_shape(3, r * 1.2, 4), lambda r: _spiral_shape(r * 1.05), lambda r: _poly_shape(4, r * 1.1), lambda r: _moon_shape(r),
          lambda r: _cross_shape(r * 1.1), lambda r: _poly_shape(6, r, 2)]


def rule_options(about, i, f):
    """The options of a discipline that's about one of the families, `f` times the first ring's."""
    how, key = about.split(":")
    if how == "from":
        return [(nm, f"law:{into}_from_{key}:{round(n * f)}") for nm, into, n in outer.FROM[key]]
    n = (outer.IF_WORTH if how == "if" else outer.PER_WORTH)[key] * f
    can = RULES.IF[key][1] if how == "if" else "dht"
    k = lambda what, m: f"law:{how}_{key}_{what}:{max(1, round(n * m))}"         # noqa: E731
    out = [(outer.HITS[i % 4], k("dmg", 1)) if "d" in can else outer.SPARE[1], (outer.HEALS[i % 4], k("heal", 1)) if "h" in can else outer.SPARE[0]]
    if "t" in can:
        out.append((outer.STAYS[i % 4], k("taken", 0.55 if how == "if" else 0.4)))
        out.append((outer.MIXED[i % 4], "; ".join([k("dmg", 0.5), k("heal", 0.5), k("taken", 0.3)])))
    else:
        out.append(outer.SPARE[2])
        it = "dmg" if "d" in can else "heal"
        out.append(("And Quickly", f"{k(it, 0.6)}; g:haste:{round(4 * f)}"))
    return out


def themed(name, ops, f):
    """The small stars of a discipline: a little of each thing that's in the middle, and a stat to go with it."""
    bits = []
    for _n, pay in ops:
        for atom in [a.strip() for a in pay.split(";")]:
            if atom[0] == "@" or atom.split(":")[1] in ("first_cc", "fourth_free", "death_save", "every_third", "every_fourth", "first_strike", "beacon_ticks", "second_wind"):
                continue
            kind, key, n = atom.split(":")
            v = _num(n)
            v = (1 if v > 0 else -1) * max(1, round(abs(v) * 0.13 * f))
            if kind == "law" and "_from_" in key:
                v = max(1, round(_num(n) * 0.2))
            if f"law:{key}"[:7] == "law:per" and kind == "law":
                continue                                          # one more of each is a big star's work
            bits.append(f"{kind}:{key}:{v}")
    bits = list(dict.fromkeys(bits)) or ["g:all_stats_pct:1", "g:max_health_pct:1", "g:haste:1"]
    raw = [scale(x, f) for x in ("r:stamina:5", "r:strength:4", "r:crit_rating:9", "r:agility:4", "r:haste_rating:9", "r:intellect:4", "r:hp5:5", "r:spirit:4", "r:attack_power:7", "r:spell_power:5", "r:armor:70", "r:healing_power:7", "r:mp5:3")]
    import zlib
    z = zlib.crc32(name.encode()) % len(raw)
    return Pool(bits, [raw[(z + j * 4) % len(raw)] for j in range(4)], name=name)


def discipline(tag, name, ops, at, a, gate, shape, r, pool, kind, small_kind):
    pts, lines, doors = SHAPES[shape % len(SHAPES)](r)
    c, s = math.cos(a), math.sin(a)
    ids = [small(f"{tag}.{i}", (at[0] + x * c - y * s, at[1] + x * s + y * c), gate, name, pool, small_kind) for i, (x, y) in enumerate(pts)]
    for i, j in lines:
        link(ids[i], ids[j])
    mid = star(tag, at, kind, gate, name)
    options(mid, ops, "", name, name=name)
    for d in doors:
        link(mid, ids[d])
    return ids


def outer_sky(ang):
    n = len(classes.RING)
    first = {nm: ab for nm, ab in outer.FIRST}
    order = [nm for c in classes.RING for nm in outer.BESIDE[c["cls"]]]
    if sorted(order) != sorted(first) or len(outer.SECOND) != 62 or len(outer.THIRD) != 31:
        bad(f"the first ring's names and who they're beside don't match: {sorted(set(order) ^ set(first))}")
    # what's over a class on the second ring is the same kind of thing as what's under it on the first, on the far side of the sky
    pair = {a[0]: b for a, b in zip(outer.FIRST, outer.SECOND)}
    second = [pair[order[(j + 31) % 62]] for j in range(62)]
    third = [(nm, tuned(ops)) for nm, ops in outer.THIRD]
    import zlib
    rings, gaps = [], []
    RAD, S = {2: 6130, 3: 6830, 4: 7540, 5: 8330, 6: 9080, 7: 9830, 8: 10580}, {}

    def ops_of(about, i, f):
        return rule_options(about, i, f * TUNE) if isinstance(about, str) else tuned(about)
    rows = [(2, [(nm, ops_of(first[nm], i, 1.0), 1.0) for i, nm in enumerate(order)], 0.5), (3, [(nm, ops_of(ab, i, 1.45), 1.4) for i, (nm, ab) in enumerate(second)], 1.0),
            (4, [(nm, ab, 1.0) for i, (nm, ab) in enumerate(third)], 0.5)]
    for gate, row, off in rows:
        m, cells = len(row), []
        for i, (nm, ops, f) in enumerate(row):
            a = 2 * math.pi * (i + off + wander(f"a{gate}{i}", 0.13)) / m
            here_r = RAD[gate] + wander(f"r{gate}{i}", 130)
            pool = themed(nm, ops, f)
            S[(gate, i)] = (a, discipline(f"out{gate}.{i}", nm, ops, polar(here_r, a), a + wander(nm, 1.2), gate, i * 3 + gate, (116 if gate < 4 else 140) + wander(nm + "s", 16), pool, "discipline", "small" if gate == 2 else "belt"), pool)
            cells.append((nm, ops))
        for i in range(m):
            (a0, ids, p), (a1, jds, _q) = S[(gate, i)], S[(gate, (i + 1) % m)]
            a1 += 2 * math.pi if a1 < a0 else 0
            x, y = near(polar(RAD[gate], (a0 + a1) / 2), ids), near(polar(RAD[gate], (a0 + a1) / 2), jds)
            rr = [math.hypot(NODES[q]["x"], NODES[q]["y"]) for q in (x, y)]
            aa = [math.atan2(NODES[q]["x"], -NODES[q]["y"]) % (2 * math.pi) for q in (x, y)]
            aa[1] += 2 * math.pi if aa[1] < aa[0] else 0
            wave = 26 if gate < 4 else 70
            if zlib.crc32(f"gap{gate}{i}".encode()) % 5 < 2:                # a gap: no ring goes all the way round
                gaps.append((gate, i))
                continue
            rings += [(gate, road(f"arc{gate}.{i}_", x, y, gate, "The Outer Sky", p, kind="small" if gate == 2 else "belt", step=74 if gate < 4 else 92,
                                  via=lambda t, rr=rr, aa=aa, w=wave: polar(rr[0] + (rr[1] - rr[0]) * t + w * math.sin(math.pi * t * 2), aa[0] + (aa[1] - aa[0]) * t)))]
    on = {g: [i for gg, row in rings if gg == g for i in row] + [i for (gg, _i), v in S.items() if gg == g for i in v[1]] for g in (2, 3, 4)}
    # up from the top of every picture, and on from ring to ring
    for k, c in enumerate(classes.RING):
        pre, a = slug(c["cls"]), 2 * math.pi * k / n
        top = max((i for i in NODES if i.startswith(pre + ".") and i.split(".")[1][0] in "pgl" and "lend" not in i and "landing" not in i and math.hypot(NODES[i]["x"], NODES[i]["y"]) > RC),
                  key=lambda i: math.hypot(NODES[i]["x"], NODES[i]["y"]) - abs(math.dist((NODES[i]["x"], NODES[i]["y"]), frame(a, 0, 240))) * 0.8)
        p2, p3, p4 = S[(2, 2 * k)][2], S[(3, (2 * k) % 62)][2], S[(4, k)][2]
        road(f"up2.{k}_", top, near(polar(RAD[2] - 60, a), on[2]), 2, "The Outer Sky", p2)
        road(f"up3.{k}_", near(polar(RAD[2] + 60, a), on[2]), near(polar(RAD[3] - 90, a), on[3]), 3, "The Outer Sky", p3, kind="belt")
        b = 2 * math.pi * (k + 0.5) / n
        road(f"up4.{k}_", near(polar(RAD[3] + 90, b), on[3]), near(polar(RAD[4] - 100, b), on[4]), 4, "The Outer Sky", p4, kind="belt")
    for gate, i in gaps:                                        # where there's a gap, a crooked way out instead
        if gate == 4:
            continue
        m, a = 62, S[(gate, i)][0]
        j = (i + (1 if i % 2 else 2)) % 62
        g2, t = (gate + 1, j) if gate == 2 else (4, (j // 2) % 31)
        x = near(polar(RAD[gate] + 200, a + 0.03), S[(gate, i)][1])
        road(f"way{gate}.{i}_", x, near((NODES[x]["x"], NODES[x]["y"]), S[(g2, t)][1]), g2, "The Outer Sky", S[(gate, i)][2], kind="belt", step=84)
    for tag, b, cls, sp in UP:                                  # the spec that grew upward comes out here
        x, y = NODES[b]["x"], NODES[b]["y"]
        road(tag + ".o", b, near((x * 1.1, y * 1.1), on[2]), 2, cls, sp)
    # past what's in the game: sixteen for each tier. Where they go is the spiral's business (`arms`)
    for gate, names in outer.FAR.items():
        f = {5: 1.25, 6: 1.6, 7: 2.0, 8: 2.5}[gate]
        for i, nm in enumerate(names):
            ops = []
            for j in range(4):
                x, y = third[(i * 5 + j * 7 + gate * 3) % 31][1][(i + j) % 4], third[(i * 11 + j * 3 + gate * 2 + 9) % 31][1][(j + gate) % 4]
                j2 = 0
                while x[0] in [o[0] for o in ops]:
                    j2 += 1
                    x = third[(i * 5 + j * 7 + gate * 3 + j2) % 31][1][(i + j) % 4]
                ops.append((x[0], scale(together(x[1], scale(y[1], 0.6)), f)))
            FAR_OPS.setdefault(gate, []).append((f"far{gate}.{i}", nm, ops, i + gate * 5))
    arms(on[4])
    the_dark()


# ------------------------------------------------------------------------------------------------ the spiral, and the dark
# Kyle, 27 Dec 2026: "just say fuck it and add in an additional 3000+ outwards AND inwards. just go ham", and "Make it a slightly gorgeous spiral shape if you can".
# Six arms run out from the middle of the sky. Past the rings they're all there is: a line of small stars down each one and constellations to either side.
# Nearer in, what's new is put where there was nothing, and as near to where the arms would run as it can be.
FAR_OPS, SPINES = {}, []
ARMS, TWIST = 6, 0.30                                             # how many, and how tightly they're wound (r grows by e^TWIST in a radian)
ARM_FROM, ARM_ITEMS, ARM_GAP = 8010.0, (7, 8, 7, 7, 7), 415.0     # where they start, how many constellations of each tier (4 to 8), and how far apart
#: how much stronger than the first ring's, by gate
AS_STRONG = {2: 1.0, 3: 1.4, 4: 2.0, 5: 3.0, 6: 3.8, 7: 4.8, 8: 6.0}


def arm_angle(j, r):
    """Which way arm j lies at this distance from the middle."""
    return 2 * math.pi * j / ARMS + math.log(max(r, 120.0) / ARM_FROM) / TWIST


def _petal_shape(r):
    n = 10
    p = [(r * (1.0 if i % 2 == 0 else 0.5) * math.sin(2 * math.pi * i / n), -r * (1.0 if i % 2 == 0 else 0.5) * math.cos(2 * math.pi * i / n)) for i in range(n)]
    return p, [(i, (i + 1) % n) for i in range(n)], [1, 5]


def _glass_shape(r):
    p = [(-r * .8, -r), (0, -r), (r * .8, -r), (r * .42, -r * .5), (r * .42, r * .5), (r * .8, r), (0, r), (-r * .8, r), (-r * .42, r * .5), (-r * .42, -r * .5)]
    return p, [(i, (i + 1) % 10) for i in range(10)], [3, 8]


def _arrow_shape(r):
    p = [(0, -r), (r * .55, -r * .45), (r, 0), (r * .42, 0), (r * .42, r * .55), (r * .42, r), (-r * .42, r), (-r * .42, r * .55), (-r * .42, 0), (-r, 0), (-r * .55, -r * .45)]
    return p, [(i, (i + 1) % 11) for i in range(11)], [3, 8]


def _wing_shape(r):
    p = [(r * .38, -r * .2), (r * .9, -r * .85), (r * 1.15, -r * .2), (r * .8, r * .3), (r * .38, r * .25), (r * .55, r * .9)]
    p += [(-x, y) for x, y in p]
    return p, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (4, 5), (6, 7), (7, 8), (8, 9), (9, 10), (10, 6), (10, 11), (5, 11), (0, 6)], [0, 10]


def _crown_shape(r):
    p = [(-r, r * .6), (-r, -r * .1), (-r * .95, -r * .8), (-r * .5, -r * .2), (0, -r), (r * .5, -r * .2), (r * .95, -r * .8), (r, -r * .1), (r, r * .6), (r * .35, r * .75), (-r * .35, r * .75)]
    return p, [(i, (i + 1) % 11) for i in range(11)], [3, 9]


def _wheel_shape(r):
    p = [(r * math.sin(2 * math.pi * i / 9), -r * math.cos(2 * math.pi * i / 9)) for i in range(9)] + [(r * .48 * math.sin(2 * math.pi * i / 3), -r * .48 * math.cos(2 * math.pi * i / 3)) for i in range(3)]
    return p, [(i, (i + 1) % 9) for i in range(9)] + [(9, 0), (10, 3), (11, 6)], [9, 10]


#: (kept apart from SHAPES, since which of those a constellation gets goes by how many there are)
MORE_SHAPES = [_petal_shape, _glass_shape, _arrow_shape, _wing_shape, _crown_shape, _wheel_shape]


def draw_shape(k, r):
    every = MORE_SHAPES + SHAPES
    return every[k % len(every)](r)


def a_place(tag, name, ops, at, a, gate, shape, r, kind, small_kind):
    """A discipline of any of the shapes, old or new. -> its small stars, and what they're made of."""
    pool = themed(name, ops, 1.6 if gate > 4 else 1.2)
    pts, lines, doors = draw_shape(shape, r)
    c, s = math.cos(a), math.sin(a)
    ids = [small(f"{tag}.{i}", (at[0] + x * c - y * s, at[1] + x * s + y * c), gate, name, pool, small_kind) for i, (x, y) in enumerate(pts)]
    for i, j in lines:
        link(ids[i], ids[j])
    mid = star(tag, at, kind, gate, name)
    options(mid, ops, "", name, name=name)
    for d in doors:
        link(mid, ids[d])
    return ids, pool


def stronger(ops, gate):
    return [(n, scale(p, AS_STRONG[gate] * TUNE)) for n, p in ops]


def arms(rim):
    """The six arms. `rim`: the outermost stars there are already."""
    queue = {4: [], 5: [], 6: [], 7: [], 8: []}
    mine = more.rows(more.OUTWARD)[more.AMONG:]
    for i, (nm, ops) in enumerate(mine):
        g = 4 if i < ARMS * ARM_ITEMS[0] else 5
        queue[g].append((f"arm{g}.{i}", nm, stronger(ops, g), i))
    for g, them in FAR_OPS.items():
        queue[g] += them
    left = more.rows(more.FARTHER)
    for i, (nm, ops) in enumerate(left):
        g = min((g for g in (5, 6, 7, 8) if len(queue[g]) < ARMS * ARM_ITEMS[g - 4]), key=lambda g: len(queue[g]) / ARM_ITEMS[g - 4], default=8)
        queue[g].append((f"wide.{i}", nm, stronger(ops, g), i * 5 + 2))
    for g, n in zip((4, 5, 6, 7, 8), ARM_ITEMS):
        if len(queue[g]) != ARMS * n:
            bad(f"the arms have places for {ARMS * n} constellations of tier {g}, and there are {len(queue[g])}")
    tips = more.rows(more.TIPS)
    along = math.sqrt(1 + 1 / TWIST ** 2)                         # how far you go along an arm for each step outward

    def at(j, d, off=0.0):
        r = ARM_FROM + d / along
        a = arm_angle(j, r)
        x, y = polar(r, a)
        return x + off * math.sin(a - math.atan(TWIST)), y - off * math.cos(a - math.atan(TWIST))
    for j in range(ARMS):
        items = [(g, queue[g][j::ARMS][k]) for g, n in zip((4, 5, 6, 7, 8), ARM_ITEMS) for k in range(min(n, len(queue[g][j::ARMS])))]
        whole = ARM_GAP * (len(items) + 0.8)
        placed = []
        for i, (g, (tag, nm, ops, sh)) in enumerate(items):
            d, side = ARM_GAP * (i + 0.7), 1 if i % 2 else -1
            r = 118 + 34 * i / len(items) + wander(nm + "s", 18)
            off = side * (r + 104 + wander(nm + "o", 26) + 46 * math.sin(math.pi * i / len(items)))
            ids, pool = a_place(tag, nm, ops, at(j, d + wander(nm + "d", 40), off), arm_angle(j, ARM_FROM + d / along) + wander(nm, 0.9), g, sh, r, "discipline" if g == 4 else "beyond", "belt" if g == 4 else "deep")
            placed.append((d, g, ids, pool))
        # the line down the middle of it, that sways a little
        spine, n = [], round(whole / 88)
        for k in range(n + 1):
            d = whole * k / n
            _d, g, _ids, pool = min(placed, key=lambda q: abs(q[0] - d))
            spine.append(small(f"arm.{j}.{k}", at(j, d, 26 * math.sin(d / 390 + j)), g, "The Six Arms", pool, "belt" if g == 4 else "deep"))
            if k:
                link(spine[-2], spine[-1])
        for i, (d, g, ids, pool) in enumerate(placed):
            for lean in (-120, 120):                              # two ways in, so that it isn't a dead end
                x = near(at(j, d + lean), spine)
                road(f"arm.{j}.in{i}{'a' if lean < 0 else 'b'}", x, near((NODES[x]["x"], NODES[x]["y"]), ids), max(g, NODES[x]["gate"]), "The Six Arms", pool, kind="belt" if g == 4 else "deep", step=84)
            if i + 2 < len(placed) and i % 3 != 2:                # and along the outside from one to the next but one
                _e, g2, jds, _p = placed[i + 2]
                far = at(j, d + ARM_GAP, (1 if i % 2 else -1) * 330)
                x, y = near(far, ids), near(far, jds)
                road(f"arm.{j}.by{i}", x, y, g2, "The Six Arms", pool, kind="belt" if g2 == 4 else "deep", step=92)
        first = spine[0]
        road(f"arm.{j}.root", near((NODES[first]["x"], NODES[first]["y"]), rim), first, 4, "The Six Arms", placed[0][3], kind="belt", step=84)
        nm, ops = tips[j]
        tip = star(f"arm.{j}.tip", at(j, whole + 190), "legend", 8, nm)
        options(tip, ops, "", nm, name=nm)
        ring = wheel(f"arm.{j}.tip.", at(j, whole + 190), 8, nm, themed(nm, [(n_, scale(p, 0.4)) for n_, p in ops], 1.6), n=9, r=112, turn=j, kind="deep")
        link(tip, ring[0]), link(tip, ring[3]), link(tip, ring[6])
        link(spine[-1], near((NODES[spine[-1]]["x"], NODES[spine[-1]]["y"]), ring))
        SPINES.append(spine)
    # the snakes and the ladders: from where there's a gap on the outside of one arm, to a gap on the inside of the one that comes round past it
    for j, (what, nm, low, high) in enumerate(more.CROSSINGS):
        arm, far = (j, 0) if j < ARMS else ((j - ARMS) * 2 + 1, 5)                 # one to an arm, and then two farther out
        k, up = (arm - 1) % ARMS, (32 if j % 2 == 0 else 26) + far
        ends = []
        for end, of, d, off, pay, away in (("low", arm, ARM_GAP * (6.7 + far * 1.4), 330, low, "top"), ("high", k, ARM_GAP * (up + 1.7), -330, high, "bottom")):
            xy = at(of, d, off)
            root = near(xy, SPINES[of])
            sid = star(f"cross.{j}.{end}", xy, "comet", NODES[root]["gate"], "The Snakes and Ladders", bridge=what)
            give(sid, nm, pay, "", "crossings")
            NODES[sid]["text"] += f" It's one step from here to the {away} of the {what}."
            road(f"cross.{j}.{end}_", root, sid, NODES[root]["gate"], "The Six Arms", themed(nm, [(nm, pay)], 1.0), kind="belt" if NODES[root]["gate"] == 4 else "deep", step=92)
            ends.append(sid)
        link(*ends)
        NODES[ends[0]]["to"], NODES[ends[1]]["to"] = ends[1], ends[0]


class Ink:
    """What's already drawn: every star, and every line between two of them."""

    def __init__(self):
        self.g = {}
        for s in NODES.values():
            self.add(s["x"], s["y"], 1)
        for a, b in LINKS:
            self.line(a, b)

    def add(self, x, y, star_=0):
        self.g.setdefault((int(x // 120), int(y // 120)), []).append((x, y, star_))

    def line(self, a, b):
        p, q = NODES[a], NODES[b]
        n = int(math.hypot(p["x"] - q["x"], p["y"] - q["y"]) // 30)
        for i in range(1, n):
            self.add(p["x"] + (q["x"] - p["x"]) * i / n, p["y"] + (q["y"] - p["y"]) * i / n)

    def room(self, x, y, need, skip=()):
        """Is there nothing within `need` of here? (`skip`: the ends of the line that's being drawn.)"""
        k = int(need // 120) + 1
        cx, cy = int(x // 120), int(y // 120)
        for i in range(cx - k, cx + k + 1):
            for j in range(cy - k, cy + k + 1):
                for px, py, _s in self.g.get((i, j), ()):
                    if (px - x) ** 2 + (py - y) ** 2 < need * need and not any((px - u) ** 2 + (py - v) ** 2 < 62 * 62 for u, v in skip):
                        return False
        return True


def the_dark():
    """Everything else that's new, wherever there was nothing: the middle of the sky, and the gaps among the rings."""
    import random
    rng, ink, n = random.Random(271226), Ink(), len(classes.RING)
    ruled = [(nm, rule_options(ab, i, 1.0)) for i, (nm, ab) in enumerate(more.RULED)]
    inside = [("meet", i, nm, ops) for i, (nm, ops) in enumerate(more.rows(more.MEETINGS))] + [("in", i, nm, ops) for i, (nm, ops) in enumerate(more.rows(more.INWARD))]
    among = [("among", i, nm, ops) for i, (nm, ops) in enumerate(more.rows(more.OUTWARD)[:more.AMONG] + ruled)]
    solid = [s for s in NODES.values() if s["kind"] in ("small", "belt", "deep") and not s.get("start")]

    def gate_at(r, outside):
        if outside:
            return 2 if r < 6450 else 3 if r < 7150 else 4
        return 6 if r < 520 else 5 if r < 1980 else 4 if r < 2660 else 3

    def reach(ids, at, gate, tag, pool, kind):
        """One or two ways in, that don't go over anything."""
        near_ = sorted((s for s in solid if s["gate"] <= gate and 0 < math.hypot(s["x"] - at[0], s["y"] - at[1]) < 640), key=lambda s: math.hypot(s["x"] - at[0], s["y"] - at[1]))[:60]
        ways = []
        for s in near_:
            y = near((s["x"], s["y"]), ids)
            p, q = (s["x"], s["y"]), (NODES[y]["x"], NODES[y]["y"])
            d, turn = math.dist(p, q), math.atan2(p[1] - at[1], p[0] - at[0])
            if any(abs((turn - t + math.pi) % (2 * math.pi) - math.pi) < 1.5 for _s, _y, t in ways):
                continue
            m = max(2, int(d // 26))
            if all(ink.room(p[0] + (q[0] - p[0]) * i / m, p[1] + (q[1] - p[1]) * i / m, 33, (p, q)) for i in range(1, m)):
                ways.append((s["id"], y, turn))
                if len(ways) == 2:
                    break
        for i, (x, y, _t) in enumerate(ways):
            for sid in [x, *road(f"{tag}.w{i}_", x, y, gate, NODES[y]["region"], pool, kind=kind, step=80), y][:-1]:
                if NODES[sid] not in solid:
                    solid.append(NODES[sid])
                    ink.add(NODES[sid]["x"], NODES[sid]["y"], 1)
            m = max(2, int(math.dist((NODES[x]["x"], NODES[x]["y"]), (NODES[y]["x"], NODES[y]["y"])) // 30))
            for k in range(m):
                ink.add(NODES[x]["x"] + (NODES[y]["x"] - NODES[x]["x"]) * k / m, NODES[x]["y"] + (NODES[y]["y"] - NODES[x]["y"]) * k / m)
        return bool(ways)
    lost = []
    for what, i, nm, ops in inside + among:
        outside = what == "among"
        tag, done = f"{what}.{i}", False
        for tries in range(2600):
            size = (112 if outside else 100) * (1.0 - 0.30 * tries / 2600) + wander(nm + "s", 10)
            j, wide = rng.randrange(ARMS), 0.05 + 0.5 * tries / 2600
            if what == "meet":                                    # on the way from one of the two to the other, past the middle
                a = 2 * math.pi * i / n + math.pi * (tries % 2) + rng.uniform(-1, 1) * (0.10 + 0.9 * tries / 2600)
                r = rng.uniform(1450, 3560)
            elif outside:
                r = rng.uniform(5950, 7950)
                a = arm_angle(j, r) + rng.uniform(-1, 1) * wide
            else:
                r = math.sqrt(rng.uniform(430 ** 2, 3580 ** 2))
                a = arm_angle(j, r) + rng.uniform(-1, 1) * wide
            at = polar(r, a)
            if not ink.room(*at, size + 48):
                continue
            g = gate_at(r, outside)
            before = set(NODES), set(LINKS)
            ids, pool = a_place(tag, nm, stronger(ops, g), at, rng.uniform(0, 6.28), g, rng.randrange(97), size, "discipline" if g < 5 else "beyond", "small" if g == 2 else "belt" if g < 5 else "deep")
            if reach(ids, at, g, tag, pool, "small" if g == 2 else "belt" if g < 5 else "deep"):
                for sid in ids + [tag]:
                    ink.add(NODES[sid]["x"], NODES[sid]["y"], 1)
                    if sid != tag:
                        solid.append(NODES[sid])
                for a_, b_ in LINKS - before[1]:
                    ink.line(a_, b_)
                done = True
                break
            for sid in set(NODES) - before[0]:
                del NODES[sid]
            LINKS.clear()
            LINKS.update(before[1])
        if not done:
            lost.append(nm)
    if lost:
        bad(f"no room in the dark for {len(lost)}: {lost}")


def check():
    names = {}
    for s in NODES.values():
        for nm in [s["name"]] if s["kind"] not in ("small", "belt", "deep") and not s.get("comet") and not s.get("bridge") and not s["id"].startswith("lane.") else []:
            names.setdefault(nm.lower(), []).append(s["id"])
        o_ = [o["name"] for o in s.get("options", [])]
        if len(set(o_)) != len(o_) or (o_ and s["kind"] != "borrow" and len({o["text"] for o in s["options"]}) != len(o_)):
            bad(f"{s['id']}: two options the same: {o_}")
        if o_ and len(o_) < 4:
            bad(f"{s['id']} has only {len(o_)} options")
        for t in [s.get("text", "")] + [o[k] for o in s.get("options", []) for k in ("text", "else_text", "own_text") if k in o]:
            if "\u2014" in t or "  " in t or "{" in t or not t:
                bad(f"{s['id']}: '{t}'")
    for nm, ids in names.items():
        if len(ids) > 1 and not all(i.endswith(".great") for i in ids):
            bad(f"{ids} are all called {nm}")
    # one piece, and nothing on top of anything else
    near_ = {}
    for a, b in LINKS:
        near_.setdefault(a, []).append(b)
        near_.setdefault(b, []).append(a)
    seen, todo = {"warrior.start"}, ["warrior.start"]
    while todo:
        for b in near_[todo.pop()]:
            if b not in seen:
                seen.add(b)
                todo.append(b)
    if len(seen) != len(NODES):
        bad(f"{len(NODES) - len(seen)} stars can't be reached: {sorted(set(NODES) - seen)[:6]}")
    grid = {}
    for s in NODES.values():
        grid.setdefault((s["x"] // 60, s["y"] // 60), []).append(s)
    close = 0
    for (gx, gy), here in grid.items():
        for s in here:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for o in grid.get((gx + dx, gy + dy), ()):
                        if o["id"] > s["id"] and math.dist((s["x"], s["y"]), (o["x"], o["y"])) < 27:
                            close += 1
                            if close < 9:
                                bad(f"{s['id']} and {o['id']} are on top of each other")
    if close >= 9:
        bad(f"{close} pairs of stars on top of each other")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    build()
    check()
    for p in PROBLEMS[:60]:
        print("  -", p)
    kinds = {}
    for s in NODES.values():
        kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"{len(NODES)} stars, {len(LINKS)} lines, {kinds}")
    print("by gate:", {g: sum(s["gate"] == g for s in NODES.values()) for g in range(1, 9)}, " points for all of it:", sum(s["cost"] for s in NODES.values()))
    if PROBLEMS:
        print(f"FAILED ({len(PROBLEMS)})")
        return 1
    if args.write:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        out = {"_notes": "Written by tools/build_constellation.py from tools/stars/. Read by world/constellation.py.",
               "corridors": [{k: c[k] for k in ("id", "name", "about", "members")} for c in deep.CORRIDORS], "districts": [{k: d[k] for k in ("id", "name", "about")} for d in deep.HEART],
               "ring": [c["cls"] for c in classes.RING + classes.LATE], "laws": LAWS, "stars": list(NODES.values()), "lines": sorted(LINKS), "landings": [f"{slug(c['cls'])}.landing" for c in classes.RING + classes.LATE]}
        OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("written", OUT.stat().st_size // 1024, "KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
