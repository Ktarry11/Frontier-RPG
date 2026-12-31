"""What every stat on the character sheet does for this character, WoW style, on hover.

Kyle, 16 Nov 2026: "spellpower by school is weird.... lets do it wow style where you HOVER OVER the spell power and it
breaks it down by school", then: "we should be able to hover over ALL stats and see what they offer? Crit? mana?
HP....etc".

THE NUMBERS ARE MEASURED, NOT RESTATED. A tooltip that hard-codes "1 Stamina = 8 health" is right until the formula
moves and then lies forever. Instead `gives()` takes the stat away (the same bonus pool gear uses, so talents, set
bonuses and buffs all come through it as they do in play), recalculates, and reads what changed: "Your 140 Stamina
gives +1,120 health" is the difference the 140 actually makes. The character is put back exactly as it was.
"""
import contextlib

#: what the sheet calls each derived number, and how to print it
DERIVED = [
    ("health", "health", False), ("mana", "mana", False), ("attack_power", "Attack Power", False),
    ("ranged_attack_power", "Ranged Attack Power", False), ("spell_power", "Spell Power", False),
    ("healing_power", "Healing Power", False), ("crit_chance_physical", "physical crit", True),
    ("crit_chance_spell", "spell crit", True), ("dodge", "Dodge", True), ("parry", "Parry", True),
    ("block_chance", "Block chance", True), ("block_value", "Block value", False), ("armor", "Armor", False),
    ("haste", "Haste", True),
]
SCHOOLS = (("Arcane", "arcane"), ("Fire", "fire"), ("Frost", "frost"), ("Nature", "nature"),
           ("Shadow", "shadow"), ("Holy", "holy"))


def _snapshot(m):
    out = {k: float(getattr(m, k, 0) or 0) for k, _l, _p in DERIVED}
    with contextlib.suppress(Exception):
        out["mana_per_turn"] = float(m.mana_per_turn())
    with contextlib.suppress(Exception):
        out["hp5"] = float(m.hp5_total())
    return out


def gives(member, stat, amount=None):
    """{derived key: change} that `amount` of `stat` makes (default: all the member has of it)."""
    eq = getattr(member, "equipment", None)
    if eq is None or not hasattr(member, "_recalculate_derived_stats"):
        return {}
    if amount is None:
        amount = float(getattr(member, f"effective_{stat}", getattr(member, stat, 0)) or 0)
    if not amount:
        return {}
    keep = (getattr(member, "current_health", None), getattr(member, "current_mana", None))
    real = eq.get_total_stat_bonuses
    before = _snapshot(member)
    try:
        def less():
            b = dict(real())
            b[stat] = b.get(stat, 0) - amount
            return b
        eq.get_total_stat_bonuses = less
        member._recalculate_derived_stats()
        after = _snapshot(member)
    finally:
        eq.get_total_stat_bonuses = real
        member._recalculate_derived_stats()
        if keep[0] is not None:
            member.current_health = keep[0]
        if keep[1] is not None:
            member.current_mana = keep[1]
    return {k: before[k] - after[k] for k in before if abs(before[k] - after[k]) > 1e-6}


def _fmt(v, pct):
    if pct:
        return f"+{round(v * 100) / 100:g}%"
    return f"+{int(round(v)):,}"


def _gives_lines(member, stat, label):
    amount = float(getattr(member, f"effective_{stat}", getattr(member, stat, 0)) or 0)
    d = gives(member, stat, amount)
    names = {k: (lbl, pct) for k, lbl, pct in DERIVED}
    names["mana_per_turn"] = ("mana per turn", False)
    names["hp5"] = ("health per turn", False)
    lines = [(f"{label} {int(round(amount))}", "title")]
    if not d:
        lines.append((f"Your {label} adds nothing a {getattr(member, 'char_class', 'class')} uses.", "dim"))
        return lines
    lines.append((f"Your {int(round(amount))} {label} gives:", "body"))
    for k, _l, _p in DERIVED + [("mana_per_turn", "", False), ("hp5", "", False)]:
        if k in d and d[k] > 0:
            lbl, pct = names[k]
            lines.append((f"  {_fmt(d[k], pct)} {lbl}", "good"))
    return lines


def _school_lines(member):
    base = float(getattr(member, "spell_power", 0) or 0)
    heal = float(getattr(member, "healing_power", 0) or 0)
    lines = [(f"Spell Power {int(round(base))}", "title"), ("Adds to the damage of your spells.", "body"), *_from_lines(member, "spell_power")]
    if not any(float(getattr(member, f"{key}_spell_power", 0) or 0) for _n, key in SCHOOLS):
        return lines + [("It's the same for every school: Arcane, Fire, Frost, Nature, Shadow and Holy.", "dim"), (f"  Healing: {int(round(heal))}", "body")]
    lines.append(("Some of your gear adds more to one school:", "body"))
    for name, key in SCHOOLS:
        extra = float(getattr(member, f"{key}_spell_power", 0) or 0)
        total = base + extra
        tail = f"  ({int(round(base))} + {int(round(extra))} {name})" if extra else ""
        lines.append((f"  {name}: {int(round(total))}{tail}", "good" if extra else "body"))
    lines.append((f"  Healing: {int(round(heal))}", "body"))
    return lines


#: WHERE EACH NUMBER COMES FROM. Kyle, 26 Dec 2026: "if we go to dodge % it will say something like (n agility gives x% dodge. N dodge rating gives x% dodge) - same with crit, haste, regen, etc. Don't make it
#: confusing or convoluted." One short line for each thing that gives some of it, measured as everything here is, and one for the rest. {the number: the stats that can give it, by the name the pool has for them}
COMES_FROM = {
    "dodge": ("agility", "spirit", "strength", "dodge_rating", "dodge", "defense_rating"), "parry": ("strength", "agility", "spirit", "parry_rating", "defense_rating"),
    "block_chance": ("strength", "block_rating", "defense_rating"), "block_value": ("strength", "block_value"),
    "crit_chance_physical": ("agility", "strength", "crit_chance_physical"), "crit_chance_spell": ("intellect", "spirit", "crit_chance_spell"), "haste": ("agility", "intellect", "haste"),
    "attack_power": ("strength", "agility", "attack_power"), "ranged_attack_power": ("agility", "strength", "ranged_attack_power", "attack_power"),
    "spell_power": ("intellect", "spirit", "spell_power", "healing_power"), "healing_power": ("intellect", "spirit", "healing_power", "spell_power"),
    "health": ("stamina",), "mana": ("intellect", "spirit"), "mana_per_turn": ("spirit", "intellect", "mp5"), "hp5": ("spirit", "stamina", "hp5"), "armor": ("agility", "stamina"),
}
_PRIMARY = ("strength", "agility", "stamina", "intellect", "spirit")
_KEPT = {}


def comes_from(member, key):
    """["480 Agility gives 9.2%", "210 Dodge Rating gives 6.4%", "Everything else gives 5%"] for one number on the sheet."""
    eq = getattr(member, "equipment", None)
    if eq is None:
        return []
    pool = eq.get_total_stat_bonuses()
    sig = (id(member), key, round(_snapshot(member).get(key, 0), 3), tuple(int(getattr(member, f"effective_{s}", 0) or 0) for s in _PRIMARY), tuple(pool.get(s, 0) for s in COMES_FROM.get(key, ())))
    if _KEPT.get("sig") == sig:                         # it's asked for on every frame the mouse is there
        return _KEPT["lines"]
    from entities.power_scale import item_stat_label
    pct = {k: p for k, _l, p in DERIVED}.get(key, False)
    total = _snapshot(member).get(key, 0.0)
    say = (lambda v: f"{round(v, 1):g}%") if pct else (lambda v: f"{int(round(v)):,}")
    least = max(0.05 if pct else 0.5, total * 0.01)     # nothing that's only a hundredth of it
    found = []
    for stat in COMES_FROM.get(key, ()):
        have = float(getattr(member, f"effective_{stat}", 0) or 0) if stat in _PRIMARY else float(pool.get(stat, 0) or 0)
        got = gives(member, stat, have).get(key, 0.0) if have > 0 else 0.0
        if got >= least:
            found.append((stat, have, got))
    told = sum(g for _s, _h, g in found)
    fit = min(1.0, total / told) if told else 1.0       # a stat that a talent multiplies measures a hair over what it gave
    lines = [f"{int(round(h)):,} {item_stat_label(st)} gives {say(g * fit)}" for st, h, g in found]
    if total - told * fit >= least:
        lines.append(f"{'Base, talents and buffs' if lines else 'Your class, talents and buffs'} give {say(total - told)}")
    _KEPT.update(sig=sig, lines=lines)
    return lines


def _from_lines(member, key):
    return [("  " + t, "good") for t in comes_from(member, key)]


def _pct(member, key):
    return float(getattr(member, key, 0) or 0)


def _uses_mana(member):
    from combat.abilities import ResourceType, get_class_resource
    return get_class_resource(getattr(member, "char_class", None)) == ResourceType.MANA


def stat_tooltip(member, stat_id):
    """[(text, kind)] for one row of the sheet; kind is title / body / good / dim."""
    if stat_id in ("strength", "agility", "stamina", "intellect", "spirit"):
        label = stat_id.title()
        lines = _gives_lines(member, stat_id, label)
        # a caster's other stat says where the power comes from, every class the same way (Kyle, 27 Dec 2026: "so we dont need to say "every other class"")
        cls = str(getattr(member, "char_class", ""))
        if stat_id == ("intellect" if cls == "Tideweaver" else "spirit") and _uses_mana(member):
            lines.append((f"{'An' if cls[:1] in 'AEIOU' else 'A'} {cls}'s spell power and spell crit come from {'Spirit' if cls == 'Tideweaver' else 'Intellect'}.", "dim"))
        return lines
    if stat_id in ("health", "mana"):
        return [(f"{stat_id.title()} {int(round(_pct(member, stat_id))):,}", "title"),
                ("How much you can take before you go down." if stat_id == "health" else "What your spells are paid for with.", "body"), *_from_lines(member, stat_id)]
    if stat_id == "magic_resistance":
        lines = [(f"Magic Resistance {int(round(_pct(member, 'magic_resistance'))):,}", "title")]
        with contextlib.suppress(Exception):
            lines.append((f"Takes {member.get_magic_reduction_percent():.1f}% off the damage of every spell, whatever school it is. It comes from gear, talents and buffs.", "body"))
        return lines
    if stat_id == "block":
        both = stat_tooltip(member, "block_chance") + stat_tooltip(member, "block_value")
        return both if getattr(member, "block_chance", 0) else both[:2] + [("You need a shield to block.", "dim")]
    if stat_id == "retaliation":
        from combat import force as _force
        from combat.retaliation import more
        n = _force.shown(member)
        lines = [(f"Retaliation {n:,}", "title"), (f"While you're in Payback Stance, an enemy that hits you takes {n:,} damage, reduced by its armor.", "body"),
                 (f"If you dodge or parry the attack, it takes {int(n * _force.RIPOSTE):,} damage instead.", "body"),
                 ("Your weapon damage, Attack Power and Force all increase this.", "dim")]
        if more(member) > 0:
            lines.append((f"Your gear, gems and runes increase it by {more(member) * 100:.0f}%.", "good"))
        return lines
    if stat_id == "expertise":
        from entities.monster import expertise_of
        n = expertise_of(member)
        return [(f"Expertise {n:g}", "title"), (f"Each point takes 1% off the chance that a creature dodges or parries your blows. It comes from gear and talents.", "body")]
    if stat_id == "spell_power":
        return _school_lines(member)
    if stat_id == "healing_power":
        return [(f"Healing Power {int(round(_pct(member, 'healing_power')))}", "title"),
                ("Adds to every heal and heal over time you cast.", "body"), *_from_lines(member, "healing_power")]
    if stat_id in ("attack_power", "ranged_attack_power"):
        name = "Attack Power" if stat_id == "attack_power" else "Ranged Attack Power"
        total = _pct(member, stat_id)
        lines = [(f"{name} {int(round(total))}", "title"),
                 ("Adds to the damage of your weapon attacks and the abilities that use them." if stat_id ==
                  "attack_power" else "Adds to the damage of your bows, guns, crossbows and thrown weapons.", "body")]
        lines += _from_lines(member, stat_id)
        return lines
    if stat_id in ("crit_chance_physical", "crit_chance_spell"):
        kind = "physical" if stat_id.endswith("physical") else "spell"
        total = _pct(member, stat_id)
        lines = [(f"{'Physical' if kind == 'physical' else 'Spell'} crit {round(total * 100) / 100:g}%", "title"),
                 ("The chance your weapon attacks land a critical strike for extra damage." if kind == "physical"
                  else "The chance your spells land a critical strike: extra damage, and extra healing on a heal.",
                  "body")]
        lines += _from_lines(member, stat_id)
        return lines
    if stat_id == "haste":
        return [(f"Haste {round(_pct(member, 'haste') * 100) / 100:g}%", "title"),
                ("Your turns come around sooner: the higher it is, the more often you act.", "body"), *_from_lines(member, "haste")]
    if stat_id == "armor":
        lines = [(f"Armor {int(round(_pct(member, 'armor'))):,}", "title")]
        with contextlib.suppress(Exception):
            lines.append((f"Reduces physical damage taken by {member.get_physical_reduction_percent():.1f}% from an "
                          f"attacker of your level.", "body"))
        lines += _from_lines(member, "armor")
        return lines
    if stat_id in ("dodge", "parry", "block_chance"):
        name = {"dodge": "Dodge", "parry": "Parry", "block_chance": "Block chance"}[stat_id]
        what = {"dodge": "The chance to step aside from a physical attack and take nothing.",
                "parry": "The chance to turn a melee attack aside with your weapon and take nothing.",
                "block_chance": "The chance to catch a physical attack on your shield, taking your block value "
                                "less."}[stat_id]
        lines = [(f"{name} {round(_pct(member, stat_id) * 100) / 100:g}%", "title"), (what, "body")]
        lines += _from_lines(member, stat_id)
        return lines
    if stat_id == "block_value":
        return [(f"Block value {int(round(_pct(member, 'block_value')))}", "title"),
                ("How much damage a blocked attack loses.", "body"), *_from_lines(member, "block_value")]
    if stat_id in ("mana_per_turn", "mana_per_turn_casting"):
        lines = [("MP5 (mana per 5)", "title"),
                 ("Mana that comes back every turn. Mana per 5 from gear works while you're casting too, and Spirit's "
                  "share is smaller then. The more you've got, the less each point adds.",
                  "body")]
        with contextlib.suppress(Exception):
            lines.append((f"  {int(round(member.mana_per_turn()))} a turn when you're not casting", "body"))
            lines.append((f"  {int(round(member.mana_per_turn(casting=True)))} a turn while casting", "body"))
        lines += _from_lines(member, "mana_per_turn")
        return lines
    if stat_id == "hp5":
        return [("HP5 (health per 5)", "title"), ("Health that comes back every turn, in a fight or out of one.",
                                               "body"), *_from_lines(member, "hp5")]
    if stat_id == "spell_penetration":
        cap = getattr(member, "SPELL_PEN_USEFUL_MAX", 30)
        per = getattr(member, "SPELL_PEN_PER_RESIST", 2)
        raw = _pct(member, "spell_penetration_raw") or _pct(member, "spell_penetration")
        lines = [(f"Spell penetration {int(round(min(raw, cap)))} / {cap} cap", "title"),
                 (f"Each point ignores {per} of a target's resistance to your spells.", "body"),
                 (f"{cap} cancels the strongest resistance in the game. Below level 60 no "
                  f"creature resists more than {cap * per // 2}, so {cap // 2} is enough there.", "dim")]
        if raw > cap + 1e-9:
            lines.append((f"{raw - cap:.0f} over the cap does nothing.", "body"))
        return lines
    if stat_id in ("hit_rating", "spell_hit_rating"):
        spell = stat_id == "spell_hit_rating"
        have = getattr(member, "spell_hit_rating_total" if spell else "hit_rating_total", 0.0) or 0.0
        dual = bool(getattr(member, "is_dual_wielding", False))
        cap = member.SPELL_HIT_CAP if spell else (member.HIT_RATING_CAP if dual else member.ABILITY_HIT_CAP)
        lines = [(f"{'Spell hit' if spell else 'Hit'} {have:.1f}%", "title"),
                 ("Lowers the chance your spells miss." if spell else
                  "Lowers the chance your weapon swings, abilities and shots miss.", "body"),
                 (f"Cap against a boss: {cap:.0f}%." + ("" if spell or dual else
                  f" {member.HIT_RATING_CAP:.0f}% for a dual wielder's swings."), "dim")]
        if have > cap + 1e-9:
            lines.append((f"{have - cap:.1f}% over the cap does nothing.", "body"))
        return lines
    if stat_id.startswith("hit_"):
        kind = {"hit_main_hand": "white", "hit_off_hand": "white", "hit_ability": "ability",
                "hit_spell": "spell", "hit_ranged": "ranged"}.get(stat_id)
        what = {"hit_main_hand": "main hand swing", "hit_off_hand": "off hand swing",
                "hit_ability": "weapon ability", "hit_spell": "spell", "hit_ranged": "ranged shot"}.get(stat_id)
        if not kind:
            return []
        lines = [(f"Chance to hit: {what}", "title")]
        with contextlib.suppress(Exception):
            lines.append((f"{member.hit_chance_vs(kind, gap=0):.1f}% against a target of your level, "
                          f"{member.hit_chance_vs(kind, gap=member.BOSS_LEVEL_GAP):.1f}% against a boss "
                          f"{member.BOSS_LEVEL_GAP} levels up.", "body"))
        if stat_id == "hit_off_hand":
            lines.append(("Only the off hand's own swing pays the dual wield penalty.", "dim"))
        return lines
    if stat_id == "armor_penetration":
        return [(f"Armor penetration {(getattr(member, 'armor_penetration_pct', 0.0) or 0.0) * 100:.0f}%", "title"),
                ("Ignores that share of a target's armor on your physical hits.", "body")]
    if stat_id.startswith("buff_"):
        buff = getattr(member, stat_id[5:], None)
        if not buff:
            return []
        item, secs = buff
        lines = [(getattr(item, "name", "Buff"), "title")]
        for stat, amount in (getattr(item, "stat_bonuses", None) or {}).items():
            lines.append((f"+{amount:g} {stat.replace('_', ' ')}", "good"))
        desc = getattr(item, "description", "")
        if desc:
            lines.append((desc, "dim"))
        return lines
    if stat_id.startswith("resist_"):
        school = stat_id[7:]
        lines = [(f"{school.title()} resistance", "title")]
        with contextlib.suppress(Exception):
            lines.append((f"Reduces {school} damage taken by {member.get_resistance_percent(school):.1f}% from an "
                          f"attacker of your level.", "body"))
        lines.append(("It comes from gear, buffs, and some races.", "dim"))
        return lines
    return []
