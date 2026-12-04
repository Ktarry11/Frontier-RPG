"""
Shaman totem system. Real WOTLK: 4 elements (Earth/Fire/Water/Air), one totem active per element at a time, and from
level 40 "Call of the Ancestors", which casts your whole saved loadout (up to one totem per element) in a single action.

TOTEM_ELEMENTS maps each totem ability_id to its element, so the loadout screen and the combat totem bar can group
choices, and the totem_loadout effect_type (combat/abilities.py) knows which saved ability_ids to cast. Every Shaman
totem is here, under its WoW element (30 Nov 2026: the list knew five, carried Earth Shield, which isn't a totem, and
three resistance totems sat under the wrong element).

ONE PER ELEMENT, IN COMBAT. A caster carries active_totems: element -> {"id", "name", "turns", "max"}. Casting a totem
records it (Ability.use calls record_cast); a different totem of the same element takes its place and the old one's
effects come off everyone, as dropping a new totem in WoW destroys the old one. The turns count down on the caster's
own turns (CombatEngine, beside the cooldowns), and a fresh fight starts with none down.
"""

TOTEM_ELEMENTS = {
    # earth
    "shaman_strength_of_earth_totem": "earth",
    "shaman_stoneskin_totem": "earth",
    "shaman_stoneclaw_totem": "earth",
    "shaman_earthbind_totem": "earth",
    # fire
    "shaman_searing_totem": "fire",
    "shaman_magma_totem": "fire",
    "shaman_totem_of_wrath": "fire",
    "shaman_frost_resistance_totem": "fire",
    # water
    "shaman_mana_spring_totem": "water",
    "shaman_mana_tide_totem": "water",
    "shaman_fire_resistance_totem": "water",
    # air
    "shaman_windfury_totem": "air",
    "shaman_grounding_totem": "air",
    "shaman_nature_resistance_totem": "air",
}

#: Which totem_ids are legal to slot for each element - the loadout screen and the totem bar only offer these, and
#: Character.totem_loadout never holds anything outside this mapping (Character.set_totem, and the load cleans it).
ELEMENTS = ("earth", "fire", "water", "air")
ELEMENT_LABELS = {"earth": "Earth", "fire": "Fire", "water": "Water", "air": "Air"}
ELEMENT_COLORS = {"earth": (140, 100, 50), "fire": (190, 70, 30), "water": (40, 110, 180), "air": (150, 160, 190)}


def element_of(totem_ability_id):
    return TOTEM_ELEMENTS.get(totem_ability_id)


def totems_for_element(element):
    """Every totem ability_id of one element, in a stable order."""
    return [tid for tid, el in TOTEM_ELEMENTS.items() if el == element]


def clean_loadout(loadout):
    """A saved loadout with anything that's no longer a totem of its slot taken out (old saves held Earth Shield)."""
    return {el: tid for el, tid in (loadout or {}).items() if el in ELEMENTS and element_of(tid) == el}


def _everyone(caster, engine, party):
    people = []
    if engine is not None:
        people += list(getattr(engine, "allies", None) or []) + list(getattr(engine, "pets", None) or [])
        people += list(getattr(engine, "enemies", None) or [])
    else:
        people += list(party or []) + [caster]
    seen, out = set(), []
    for p in people:
        if p is not None and id(p) not in seen:
            seen.add(id(p))
            out.append(p)
    return out


def _take_down(caster, totem_id, engine=None, party=None):
    """Take a totem's effects off everyone it touched (a buff on the party, a burn or a snare on the enemies)."""
    name = getattr(caster, "name", None)
    for p in _everyone(caster, engine, party):
        effects = p._effects() if hasattr(p, "_effects") else None
        if effects is None:
            continue
        before = len(effects)
        effects[:] = [e for e in effects if not (e.effect_id == totem_id
                                                and (getattr(e, "source_name", "") or name) == name)]
        if len(effects) != before and hasattr(p, "_recalculate_derived_stats"):
            p._recalculate_derived_stats()


def record_cast(caster, ability, engine=None, party=None):
    """A totem landed: it takes its element's place. Returns the name of the totem it replaced, or None."""
    element = element_of(getattr(ability, "ability_id", None))
    if element is None or not hasattr(caster, "active_totems"):
        return None
    turns = max(1, int(getattr(ability, "duration", 0) or 1))
    prev = caster.active_totems.get(element)
    replaced = None
    if prev and prev.get("id") != ability.ability_id:
        _take_down(caster, prev["id"], engine, party)
        replaced = prev.get("name")
    caster.active_totems[element] = {"id": ability.ability_id, "name": ability.name, "turns": turns, "max": turns}
    return replaced


def tick(caster):
    """One of the caster's turns went by: every totem down loses a turn, and a spent one is gone."""
    active = getattr(caster, "active_totems", None)
    if not active:
        return
    for element in list(active):
        active[element]["turns"] -= 1
        if active[element]["turns"] <= 0:
            del active[element]
