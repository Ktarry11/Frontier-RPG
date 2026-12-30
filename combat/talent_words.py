"""A talent's plain numbers in plain words, read off what it really does (30 Dec 2026). Kyle: "Let's make every talent crystal clear", and "don't be weird or clever".

    say(effects, ranks, book) -> "Forked Lightning, Conjure Storm and Electrocute deal 16% more damage. Increases your haste by 15%."

None when there's something in there that it hasn't got words for: then the talent's own sentence is what's shown. Lord of Lightning's sentence said that it splashed 16% of the damage, and it had been splashing 40%. It can't happen
to a line that's written from the number.
"""

#: effect -> (what's said, what one point of the number is worth in it)
F, P = 100, 1
UP = {
    "haste": ("Increases your haste by {}%", P), "crit_chance": ("Increases your chance to strike critically by {}%", P), "crit_chance_physical": ("Increases your physical critical strike chance by {}%", P),
    "crit_chance_spell": ("Increases your spell critical strike chance by {}%", P), "crit_damage_spell": ("Your spell critical strikes deal {}% more damage", F), "crit_damage_physical": ("Your physical critical strikes deal {}% more damage", F),
    "crit_damage_pct": ("Your critical strikes deal {}% more damage", F), "hit_rating": ("Increases your chance to hit by {}%", P), "spell_hit_rating": ("Increases your chance to hit with spells by {}%", P),
    "expertise": ("Increases your expertise by {}", P), "dodge": ("Increases your chance to dodge by {}%", P), "parry": ("Increases your chance to parry by {}%", P), "block": ("Increases your chance to block by {}%", P),
    "block_value_pct": ("Your shield blocks {}% more damage", F), "all_damage": ("Increases all the damage you deal by {}%", F), "physical_damage": ("Increases your Physical damage by {}%", F),
    "spell_damage": ("Increases your spell damage by {}%", F), "dot_damage": ("Your damage over time effects deal {}% more damage", F), "aoe_damage": ("Increases your area damage by {}%", F),
    "pet_damage": ("Your pet deals {}% more damage", F), "pet_health": ("Your pet has {}% more health", F), "pet_armor": ("Your pet has {}% more armor", F),
    "stamina_pct": ("Increases your Stamina by {}%", P), "strength_pct": ("Increases your Strength by {}%", P), "agility_pct": ("Increases your Agility by {}%", P), "intellect_pct": ("Increases your Intellect by {}%", P),
    "spirit_pct": ("Increases your Spirit by {}%", P), "all_stats_pct": ("Increases all your stats by {}%", P), "armor_pct": ("Increases your armor by {}%", P), "attack_power_pct": ("Increases your Attack Power by {}%", P),
    "healing_power_pct": ("Increases your Healing Power by {}%", P), "max_health_pct": ("Increases your maximum health by {}%", F), "max_mana_pct": ("Increases your maximum Mana by {}%", F),
    "healing_done": ("Increases your healing by {}%", F), "healing_taken_pct": ("Increases the healing you receive by {}%", F), "threat_generation_pct": ("Increases the threat you cause by {}%", F),
    "heal_threat_reduction_pct": ("Your healing causes {}% less threat", F), "damage_taken_pct": ("Reduces all damage you take by {}%", F), "magic_damage_taken_pct": ("Reduces the magic damage you take by {}%", F),
    "spell_damage_taken_pct": ("Reduces the magic damage you take by {}%", F), "physical_damage_taken_pct": ("Reduces the Physical damage you take by {}%", F), "all_ability_cost_pct": ("Your skills cost {}% less", F),
    "stun_duration_reduction_pct": ("Stuns on you last {}% shorter", F), "low_health_damage_pct": ("You deal {}% more damage to enemies below 35% health", F), "armor_penetration_pct": ("Your attacks ignore {}% of an enemy's armor", P),
    "hot_duration_pct": ("Your heal over time effects last {}% longer", F), "dot_duration_pct": ("Your damage over time effects last {}% longer", F), "armor_penetration": ("Your attacks ignore {} of an enemy's armor", P), "mp5": ("Restores {} Mana every turn", P), "crit_taken_reduction": ("Reduces the chance that enemies strike you critically by {}%", P),
    "low_health_damage_reduction_pct": ("You take {}% less damage while below 35% health", F), "healing_spell_cost_pct": ("Your healing skills cost {}% less", F), "heal_cost_pct": ("Your healing skills cost {}% less", F),
    "mana_regen_while_casting": ("{}% of the Mana that your Spirit restores keeps coming while you cast", F), "offhand_damage_pct": ("Your off-hand weapon deals {}% more damage", F), "shield_armor_pct": ("Your shield gives you {}% more armor", F),
    "frost_fire_arcane_damage_pct": ("Increases your Frost, Fire and Arcane damage by {}%", F), "imbue_potency": ("Your weapon imbues are {}% stronger", F), "party_aura_crit_chance_spell": ("Increases the spell critical strike chance of everyone in your party by {}%", P),
    "intellect": ("Increases your Intellect by {}", P), "frost_damage_pct": ("Increases your Frost damage by {}%", F), "fire_frost_damage_pct": ("Increases your Fire and Frost damage by {}%", F), "shadow_damage_taken_pct": ("Reduces the Shadow damage you take by {}%", F),
    "arcane_fire_frost_nature_damage_pct": ("Increases your Arcane, Fire, Frost and Nature damage by {}%", F), "holy_fire_spell_damage": ("Increases your Holy and Fire damage by {}%", F), "shadow_crit_damage_pct": ("Your Shadow critical strikes deal {}% more damage", F),
    "frost_crit_damage_pct": ("Your Frost critical strikes deal {}% more damage", F), "fire_crit_damage_pct": ("Your Fire critical strikes deal {}% more damage", F), "high_mana_healing_pct": ("You heal for {}% more while above 65% Mana", F),
    "low_mana_healing_pct": ("You heal for {}% more while below 35% Mana", F), "death_threat_retention_pct": ("You keep {}% of your threat when you die", F), "exposed_flesh_rage_pct": ("Exposed Flesh generates {}% more Rage", F),
    "low_health_healing_pct": ("You heal allies below 35% health for {}% more", F), "spell_penetration": ("Your spells ignore {} of an enemy's resistance", P),
    **{f"{s}_spell_damage": (f"Increases your {s.title()} damage by {{}}%", F) for s in ("fire", "frost", "arcane", "shadow", "nature", "holy")},
}
#: what's said when the number goes the other way
DOWN = {"healing_taken_pct": ("Reduces the healing you receive by {}%", F), "threat_generation_pct": ("You cause {}% less threat", F), "dot_damage": ("Your damage over time effects deal {}% less damage", F)}
#: two that say one thing when they're the same size
PAIRS = (("hit_rating", "spell_hit_rating", "Increases your chance to hit with attacks and spells by {}%", P), ("crit_chance_physical", "crit_chance_spell", "Increases your critical strike chance with attacks and spells by {}%", P),
         ("crit_damage_physical", "crit_damage_spell", "All your critical strikes deal {}% more damage", F), ("pet_damage", "pet_health", "Your pet deals {0}% more damage and has {0}% more health", F),
         ("pet_health", "pet_armor", "Your pet has {0}% more health and {0}% more armor", F), ("physical_damage", "spell_damage", "Increases your Physical damage and spell damage by {}%", F),
         ("strength_pct", "intellect_pct", "Increases your Strength and Intellect by {}%", P), ("agility_pct", "intellect_pct", "Increases your Agility and Intellect by {}%", P), ("stamina_pct", "strength_pct", "Increases your Stamina and Strength by {}%", P),
         ("shadow_spell_damage", "fire_spell_damage", "Increases your Shadow and Fire damage by {}%", F), ("fire_spell_damage", "frost_spell_damage", "Increases your Fire and Frost damage by {}%", F))
SCALING = {"ap": "Attack Power", "block_value": "block value", "crit": "critical strike rating", "spell_power": "spell power", "healing_power": "Healing Power", "attack_power": "Attack Power", "armor": "armor", "haste": "haste", "crit_chance_spell": "spell critical strike rating", "crit_chance": "critical strike rating",
           "dodge": "dodge rating", "parry": "parry rating", "block": "block rating", "ranged_ap": "ranged Attack Power", "spell_damage": "spell power"}
STATS = {"str_int": "Strength and Intellect", "weapon": "main-hand weapon's average damage", "attack_power": "Attack Power", "spirit": "Spirit", "intellect": "Intellect", "strength": "Strength", "agility": "Agility", "stamina": "Stamina", "ap": "Attack Power"}
SKILL = {"damage": ("{who} deal{s} {n}% more damage", F), "healing": ("{who} heal{s} for {n}% more", F), "cost_pct": ("{who} cost{s} {n}% less", F), "crit": ("Increases the critical strike chance of {who} by {n}%", P),
         "crit_damage": ("Critical strikes with {who} deal {n}% more damage", F), "cooldown_pct": ("Reduces the cooldown of {who} by {n} turn{t}", P), "cooldown": ("Reduces the cooldown of {who} by {n} turn{t}", P),
         "cost": ("{who} cost{s} {n} less {power}", P), "targets": ("{who} hit{s} {n} more target{t}", P),
         "duration": ("{who} last{s} {n} turn{t} longer", P), "potency": ("{who} {is_} {n}% stronger", F)}


def _names(ids, book, word="and"):
    out = list(dict.fromkeys(book[i].name for i in ids))
    return out[0] if len(out) == 1 else ", ".join(out[:-1]) + f" {word} " + out[-1]


def _turns(what, v, ranks, ability):
    """What's counted in whole ones, the way the game rounds it: a cooldown never goes under one turn, so three ranks on a two-turn one are 1 turn."""
    if what not in ("cooldown", "cooldown_pct", "duration", "cost", "targets"):
        return None
    base = {"cooldown": ability.cooldown, "duration": ability.duration}.get(what) or 0
    if what == "cooldown_pct":
        base = ability.cooldown or 0
        steps = [base - max(1, int(round(base * (1 - min(.9, v * i))))) if base else 0 for i in range(1, ranks + 1)]
    elif what == "cooldown":
        steps = [base - max(1, int(round(base - v * i))) if base else 0 for i in range(1, ranks + 1)]
    else:
        steps = [int(round(base + v * i)) - int(round(base)) for i in range(1, ranks + 1)]
    return str(steps[0]) if len(set(steps)) == 1 else "/".join(map(str, steps))


def say(effects, ranks, book):
    from combat.talent_text import ladder
    skills, out, effects = {}, [], dict(effects or {})
    for a, b, text, worth in PAIRS:
        if isinstance(effects.get(a), (int, float)) and effects.get(a) == effects.get(b) and effects[a] > 0:
            out.append(text.format(ladder(round(effects.pop(a) * worth, 2), ranks)))
            effects.pop(b)
    below = round(effects.pop("low_health_threshold_pct", 0.35) * 100)          # where "badly hurt" starts, when a talent sets its own
    wards = {k: effects.pop(k) for k in list(effects) if k in ("fire_resistance", "frost_resistance", "nature_resistance", "shadow_resistance", "arcane_resistance", "holy_resistance")}
    if len(wards) == 6 and len(set(wards.values())) == 1:
        out.append(f"Increases all your resistances by {ladder(next(iter(wards.values())), ranks)}")
    elif wards:
        out += [f"Increases your {k.split('_')[0].title()} resistance by {ladder(v, ranks)}" for k, v in wards.items()]
    for key, v in effects.items():
        if key == "spell_damage_taken_pct" and v > 0:
            out.append(f"Increases the magic damage you take by {ladder(round(v * 100, 2), ranks)}%")
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not v:
            return None
        if key.startswith("ability_"):
            aid = max((a for a in book if key[8:].startswith(a + "_")), key=len, default=None)
            what = key[8 + len(aid) + 1:] if aid else None
            if what not in SKILL or v < 0:
                return None
            turns = _turns(what, v, ranks, book[aid])
            skills.setdefault((what, None if turns else v, turns), []).append(aid)
            continue
        if key in UP:
            text, worth = UP[key]
            n = v * worth
            if key.endswith("taken_pct") and key != "healing_taken_pct":
                n = -n
            if n < 0:
                if key not in DOWN:
                    return None
                text, n = DOWN[key][0], -n
            out.append(text.format(ladder(round(n, 2), ranks)).replace("35% health", f"{below}% health"))
            continue
        gain, _, src = key.removesuffix("_pct").rpartition("_from_")
        if key.endswith("_pct") and gain in SCALING and src in STATS:
            out.append(f"You gain {SCALING[gain]} equal to {ladder(round(v * 100, 2), ranks)}% of your {STATS[src]}")
            continue
        return None
    for (what, v, turns), ids in skills.items():
        text, worth = SKILL[what]
        many = len(set(ids)) > 1
        n = turns or ladder(round(v * worth, 2), ranks)
        out.append(text.format(power=book[ids[0]].resource_type.value.replace("_", " ").title(), who=_names(ids, book), s="" if many else "s", n=n, t="" if n == "1" else "s", is_="are" if many else "is"))
    return ". ".join(out) + "." if out else ""


#: what an effect does to whoever has it, as a sentence: {s} is the verb's s for anybody but you
DOES = {"damage_dealt_pct": "deal{s} {n}% {more} damage", "healing_done_pct": "heal{s} for {n}% {more}", "healing_taken_pct": "receive{s} {n}% {more} healing", "damage_taken_pct": "take{s} {n}% {more} damage",
        "physical_damage_taken_pct": "take{s} {n}% {more} Physical damage", "magic_damage_taken_pct": "take{s} {n}% {more} magic damage", "spell_damage_taken_pct": "take{s} {n}% {more} magic damage", "cc_immune": "can't be stunned or controlled",
        **{f"{x}_damage_taken_pct": f"take{{s}} {{n}}% {{more}} {x.title()} damage" for x in ("fire", "frost", "nature", "shadow", "arcane", "holy")}}
LABEL = {"crit_chance_spell": "spell critical strike chance", "crit_chance_physical": "physical critical strike chance", "crit_chance": "critical strike chance", "hit_rating": "chance to hit", "spell_hit_rating": "chance to hit with spells",
         "haste": "haste", "block": "chance to block", "parry": "chance to parry", "dodge": "chance to dodge", "armor": "armor", "armor_pct": "armor", "magic_resistance": "magic resistance", "block_value_pct": "block value",
         "max_health_pct": "maximum health", "armor_penetration": "armor penetration", "armor_penetration_pct": "armor penetration", "ranged_ap": "ranged Attack Power", "spell_power": "spell power"}


def feels(mods, whose="you"):
    """{"damage_dealt_pct": 15, "haste": 30} -> "you deal 15% more damage and gain 30% haste". `whose`: "you", "the target", "that ally"."""
    from combat.stat_text import amount, label_for
    s, apart, together, gains = "" if whose == "you" else "s", [], [], {}
    for key, v in mods.items():
        sign, n, unit = amount(key, v)
        if key == "all_ability_cost_pct":
            apart.append(f"{'your' if whose == 'you' else 'its'} skills cost {'nothing' if n == '100' else n + '% ' + ('less' if sign == '-' else 'more')}")
        elif key == "pet_damage":
            apart.append(f"your pet deals {abs(v) * 100:g}% more damage")
        elif key in DOES:
            together.append(DOES[key].format(s=s, n=n, more="more" if sign == "+" else "less"))
        else:
            gains.setdefault(sign, []).append(f"{n + unit} {LABEL.get(key) or label_for(key)}")
    for sign, what in gains.items():
        together.append(f"{'gain' if sign == '+' else 'lose'}{s} {_and(what)}")
    return _and(([f"{whose} {_and(together)}"] if together else []) + apart)


def _and(words):
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]
