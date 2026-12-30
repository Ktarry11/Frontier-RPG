"""The skills and effects that a talent names, each with its own card (30 Dec 2026). Kyle: "If there's a talent that impacts something, we embedded a hyperlink that you can hover over", "Obviously if it's something like "frost damage" you don't
link every spell...like within reason", "One uniform colour though".

    find(text, character) -> [(start, end, name)]        what's a link in a line
    card(name, character) -> [title, line, line...]      what hovering it shows
"""
import re

#: words that a skill may be called and a sentence may use for something else
PLAIN = {"strength", "agility", "intellect", "spirit", "stamina", "armor", "fire", "frost", "nature", "shadow", "arcane", "holy", "physical", "mana", "rage", "energy", "force", "increases", "reduces", "your", "critical", "during", "after", "each", "when", "haste", "block"}
#: what an effect does, for the ones that a skill's own card explains: (its name in a talent, the skill that puts it there)
FROM_A_SKILL = {"Legionnaire": {"Scorched": "legionnaire_fire_temper", "Crushed": "legionnaire_stone_temper", "Frostbitten": "legionnaire_frost_temper", "Conductive": "legionnaire_storm_temper"}}
#: and a rule of the class's own by another of its names
OTHER_NAMES = {"Legionnaire": {"Broken Ground": "What It Leaves", "Scorched Ground": "What It Leaves", "Live Air": "What It Leaves", "ground effects": "What It Leaves", "ground effect": "What It Leaves"},
               "Tideweaver": {"Currents": "Full Spring", "currents": "Full Spring"}}
FAMILIES = {"heal over time effects": "hot", "damage over time effects": "dot"}

_KEPT = {}


def _book(character):
    from combat.abilities import get_class_abilities
    return getattr(get_class_abilities(character.char_class), "abilities", {})


def _rules(character):
    from world.personal_kits import _class_passives
    return {p["name"]: p["text"] for p in _class_passives().get(character.char_class, [])}


def _family(character, kind):
    """The skills this character has that leave a heal (or damage) over time."""
    have = getattr(getattr(character, "ability_book", None), "abilities", {}) or {}
    return sorted({a.name for a in have.values() if getattr(a, "effect_type", None) == kind or any(isinstance(e, dict) and e.get("effect_type") == kind for e in _effects(a))})


def _effects(ability):
    proc = getattr(ability, "active_proc", None)
    e = proc.get("apply_effect") if isinstance(proc, dict) else None
    return e if isinstance(e, list) else [e] if e else []


def _table(character):
    who = character.char_class
    if who not in _KEPT:
        names = {}
        for word, aid in FROM_A_SKILL.get(who, {}).items():
            names[word] = ("effect", aid)
        rules = _rules(character)
        for name in rules:
            names[name] = ("rule", name)
        for word, rule in OTHER_NAMES.get(who, {}).items():
            names[word] = ("rule", rule)
        for aid, a in _book(character).items():
            if a.name.lower() not in PLAIN:
                names.setdefault(a.name, ("skill", aid))
        for word, kind in FAMILIES.items():
            names[word] = ("family", kind)
        ways = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
        _KEPT[who] = names, re.compile(r"(?<![\w'])(?:" + ways + r")(?!\w)")
    return _KEPT[who]


def find(text, character, but=()):
    """Every link in a line, longest name first where two overlap. `but`: names that aren't links here (the talent's own)."""
    names, ways = _table(character)
    out = []
    for m in ways.finditer(text or ""):
        if m[0] in but or names[m[0]][0] == "family" and not _family(character, names[m[0]][1]):
            continue
        out.append((m.start(), m.end(), m[0]))
    return out


def card(name, character):
    kind, what = _table(character)[0][name]
    if kind == "family":
        return [name[:1].upper() + name[1:], "Your skills that do this: " + ", ".join(_family(character, what)) + "."]
    if kind == "rule":
        from world.personal_kits import _filled
        return [what, _filled(_rules(character)[what], character)]
    a = _book(character)[what]
    a.refresh_rank_for_level(max(character.level, a.ranks[0].get("level_req", 1)))
    said = a.get_tooltip_lines(character)
    return [name, f"From {a.name}: {a.description}"] if kind == "effect" else said
