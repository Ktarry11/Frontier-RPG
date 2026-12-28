"""Everything somebody's stars add up to, in words, for the constellation's My Totals (27 Dec 2026, Kyle: "we should have an option to see a total count of what stats
we got from our prestige for each character").

    totals(character) -> [(heading, [(what, how much or None)])]      a row without an amount is a whole sentence

It reads the same pool that the fight does (world/constellation.effects), so it can't say anything that isn't so: a star about an ability that they haven't got shows up as what
it gave them instead.
"""
from combat import laws
from world import constellation as C

F, P, N = 100, 1, 0             # a share of 1, percent, or a plain number
LABELS = {
    "Stats": {"strength": ("Strength", N), "agility": ("Agility", N), "intellect": ("Intellect", N), "spirit": ("Spirit", N), "stamina": ("Stamina", N), "strength_pct": ("Strength", P), "agility_pct": ("Agility", P),
              "intellect_pct": ("Intellect", P), "spirit_pct": ("Spirit", P), "stamina_pct": ("Stamina", P), "all_stats_pct": ("All stats", P), "attack_power": ("Attack Power", N), "spell_power": ("Spell Power", N),
              "healing_power": ("Healing Power", N), "healing_power_pct": ("Healing Power", P), "crit_chance": ("Critical strike chance", P), "haste": ("Haste", P), "hit_rating": ("Chance to hit", P), "max_mana_pct": ("Maximum mana", F),
              "mp5": ("Mana each turn", N), "hp5": ("Health each turn", N), "armor_penetration_pct": ("Armor penetration", P), "spell_penetration": ("Spell penetration", N)},
    "Damage and healing": {"all_damage": ("All damage", F), "physical_damage": ("Physical damage", F), "spell_damage": ("Spell damage", F), "dot_damage": ("Damage over time", F), "aoe_damage": ("Area damage", F),
                           "crit_damage_pct": ("Critical strike damage", F), "crit_damage_physical": ("Physical critical damage", F), "crit_damage_spell": ("Spell critical damage", F), "offhand_damage_pct": ("Off-hand damage", F),
                           "low_health_damage_pct": ("Damage below 35% health", F), "pet_damage": ("Pet damage", F), "star_healing": ("Healing", F), "star_hot": ("Healing over time", F), "low_health_healing_pct": ("Healing below 35% health", F),
                           "all_ability_cost_pct": ("Cost of abilities", -F), "heal_cost_pct": ("Cost of heals", -F), "threat_generation_pct": ("Threat", F),
                           **{f"{s}_damage_pct": (f"{s.capitalize()} damage", F) for s in ("fire", "frost", "nature", "shadow", "holy", "arcane")}},
    "Staying alive": {"max_health_pct": ("Maximum health", F), "armor": ("Armor", N), "armor_pct": ("Armor", P), "dodge": ("Dodge", P), "parry": ("Parry", P), "block": ("Block", P), "block_value": ("Block Value", N), "block_value_pct": ("Amount blocked", F),
                      "damage_taken_pct": ("Damage taken", F), "physical_damage_taken_pct": ("Physical damage taken", F), "magic_damage_taken_pct": ("Magic damage taken", F), "healing_received_pct": ("Healing received", F),
                      "stun_duration_reduction_pct": ("Length of stuns on you", -F), "pet_health": ("Pet health", F), "pet_armor": ("Pet armor", F)},
}
#: what a star does to one ability: how it's said, and its unit
ABILITY = {"damage": ("{} damage", F), "healing": ("{} healing", F), "crit": ("{} critical chance", P), "crit_damage": ("{} critical damage", F), "cooldown": ("{} cooldown", "-turns"), "duration": ("{} length", "turns"),
           "potency": ("{} strength", F), "cost_pct": ("{} cost", -F), "extra_targets": ("{} targets", N)}


def amount(v, unit):
    if unit in ("turns", "-turns"):
        n = round(v) * (-1 if unit[0] == "-" else 1)
        return f"{n:+d} turn{'' if abs(n) == 1 else 's'}"
    if unit == N:
        return f"{round(v):+,d}"
    n = v * unit
    n = round(n, 1)
    return f"{int(n) if n == int(n) else n:+}%"


def _ability(key):
    """('Fireball damage', 100) for ability_mage_fireball_damage."""
    body = key[8:]
    for suffix in sorted(ABILITY, key=len, reverse=True):
        if body.endswith("_" + suffix):
            it = C.lent_ability(body[:-len(suffix) - 1])
            if it is not None:
                words, unit = ABILITY[suffix]
                return words.format(it.name), unit
    return None


def _turned(name, n):
    """'12% of your Agility is added to your Armor.', for one stat that feeds another; None for anything else."""
    if name.endswith("_pct") and "_from_" in name:
        into, _, src = name[:-4].partition("_from_")
        lift = {"spell_power": 1.875, "healing_power": 2.5}.get(into, 1)
        said = {"haste": "Haste Rating", "crit": "Critical Strike Rating"}.get(into, into.replace("_", " ").title())
        return f"{round(n * 100 * lift)}% of your {src.title()} is added to your {said}."
    return None


def _rule(key, n):
    name = key[4:]
    text = (C.sky().get("laws") or {}).get(name)
    whole = int(n) if n == int(n) else round(n, 1)
    return text.format(n=whole, n4=whole * 4, n5=whole * 5) if text else laws.words(name, whole)


def _families(eff):
    """Two or three rules about the same thing in one sentence, the way the stars say them."""
    fam, rest = {}, []
    for k, n in eff.items():
        name = k[4:]
        head, _, what = name.rpartition("_")
        kind, _, key = head.partition("_")
        if kind in ("if", "per") and what in laws.WHAT and key in (laws.IF if kind == "if" else laws.PER):
            fam.setdefault((kind, key), {})[what] = int(n) if n == int(n) else round(n, 1)
        else:
            rest.append((k, n))
    return [laws.words_together(kind, key, {w: got[w] for w in ("dmg", "heal", "taken") if w in got}) for (kind, key), got in fam.items()], rest


def totals(character):
    eff, out = {k: v for k, v in C.effects(character).items() if v}, []
    for heading, them in LABELS.items():
        rows = {}
        for k, (label, unit) in them.items():                    # "+32, +1%", for a stat that some stars add to and others lift
            if k in eff:
                rows[label] = rows[label] + ", " + amount(eff[k], unit) if label in rows else amount(eff[k], unit)
        if rows:
            out.append((heading, list(rows.items())))
    rows = []
    for k in sorted(k for k in eff if k.startswith("ability_")):
        got = _ability(k)
        if got:
            rows.append((got[0], amount(eff[k], got[1])))
    if rows:
        out.append(("Your abilities", rows))
    said = [_turned(k, v) for k, v in eff.items() if "_from_" in k and not k.startswith("law_")]
    more, rest = _families({k: v for k, v in eff.items() if k.startswith("law_")})
    said += more + [t for t in (_rule(k, n) for k, n in rest) if t]
    if said:
        out.append(("Rules of your own", [(t, None) for t in said]))
    known, happens = C.knows(character), []
    for _k, name, thing in C._live(character):
        for q in thing.get("procs") or ():
            lost = q.get("ability_filter") and not any(i in known for i in q["ability_filter"])
            q = q.get("else") if lost else q
            if q and q.get("describe"):
                happens.append(f"{name}: {q['describe']}")
    if happens:
        out.append(("What can happen", [(t, None) for t in happens]))
    lent = [C.star(s)["options"][C.picks(character).get(s, 0)]["name"] for s in C.owned(character) if (C.star(s) or {}).get("kind") == "borrow" and C.slug(C.star(s)["lender"]) != C.slug(character.char_class)]
    if lent:
        out.append(("Borrowed", [(", ".join(lent) + ".", None)]))
    return out
