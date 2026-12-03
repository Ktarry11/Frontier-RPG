"""Crafting specialisations: one per trade, chosen at skill 225, switched for gold and a quest.

Kyle, 2 Dec 2026, on the draft (claude/crafting_specialisations_draft.md): "these work. can switch for gold + quest.
some exclusive recipies. unlock at 225, yes". The data is data/professions/specialisations.json.

WHAT A SPECIALISATION DOES
  * EXCLUSIVE RECIPES. A recipe with "specialisation": <id> can only be learned and crafted by that specialist
    (allowed()). Every other recipe in the trade stays open to everyone.
  * ONE PERK, small and stated plainly (perk_text). Gear perks are applied to the piece as it's made (finish()):
    more armour, more weapon damage, more of the power or main stat, more resistance, more of every stat on
    jewellery. Extra-chance perks give a second unit of a potion, elixir, bolt, gem or transmute. The two engineering
    perks apply when the thing is USED, because a bag stacks bombs and gadgets by kind: Goblin bombs hit 10% harder
    (bomb_multiplier), Gnomish gadgets' effects last a turn longer (gadget_extra_turns).

HOW YOU GET ONE
  choose() makes you a specialist: skill 225, level 40, and nothing else chosen in that trade. The quest chain each
  trade's master gives is what calls it (stage 3 of the build). switch() is the same, for gold
  (switch_cost_copper_per_level x level) as well as the shorter quest; skill and ordinary recipes are kept, and the
  old specialisation's exclusive recipes stay known but can't be crafted until you switch back.
"""
import json
import random
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "professions" / "specialisations.json"
_DOC = None


def data():
    global _DOC
    if _DOC is None:
        try:
            _DOC = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _DOC = {"specialisations": {}}
    return _DOC


def all_specs():
    return data()["specialisations"]


def spec(spec_id):
    return all_specs().get(spec_id)


def for_trade(trade):
    """{id: spec} for one trade, in the data's order."""
    return {k: v for k, v in all_specs().items() if v["trade"] == trade}


def of(character, trade):
    """The character's specialisation id in this trade, or None."""
    return (getattr(character, "profession_specs", None) or {}).get(trade)


# ---------------------------------------------------------------------------------------------- recipes
def allowed(character, trade, recipe):
    """(ok, message): may this character learn or craft this recipe, as far as specialisations go?"""
    need = (recipe or {}).get("specialisation")
    if not need:
        return True, ""
    if of(character, trade) == need:
        return True, ""
    s = spec(need) or {}
    return False, f"Requires {s.get('name', need)}."


# ---------------------------------------------------------------------------------------------- choosing
def can_choose(character, trade, spec_id):
    s = spec(spec_id)
    if not s or s["trade"] != trade:
        return False, "No such specialisation."
    d = data()
    if not character.knows_profession(trade):
        return False, f"You haven't learned {trade.title()}."
    if character.profession_skills.get(trade, 0) < d["unlock_skill"]:
        return False, f"Requires {trade.title()} skill {d['unlock_skill']}."
    if getattr(character, "level", 1) < d["unlock_level"]:
        return False, f"Requires level {d['unlock_level']}."
    if of(character, trade) == spec_id:
        return False, f"You're already a {s['name']}."
    return True, ""


def switch_cost(character):
    return data()["switch_cost_copper_per_level"] * max(1, getattr(character, "level", 1))


def choose(character, trade, spec_id, party=None):
    """Become this specialist. A first choice is free; a switch costs switch_cost() from the party's purse.
    -> (ok, message)."""
    ok, msg = can_choose(character, trade, spec_id)
    if not ok:
        return False, msg
    if of(character, trade):
        cost = switch_cost(character)
        purse = getattr(party, "gold", None) if party is not None else getattr(character, "gold", None)
        if purse is None or purse < cost:
            return False, f"Switching costs {cost // 10000}g."
        if party is not None:
            party.gold -= cost
        else:
            character.gold -= cost
    if not hasattr(character, "profession_specs") or character.profession_specs is None:
        character.profession_specs = {}
    character.profession_specs[trade] = spec_id
    return True, f"You've taken up {spec(spec_id)['name']}."


# ---------------------------------------------------------------------------------------------- perks
_SCHOOL_POWER = {"fire": "fire_spell_power", "frost": "frost_spell_power", "arcane": "arcane_spell_power",
                 "shadow": "shadow_spell_power", "nature": "nature_spell_power", "holy": "holy_spell_power",
                 "any": "spell_power"}
_POWER = ["healing_power", "spell_power", "fire_spell_power", "frost_spell_power", "arcane_spell_power",
          "shadow_spell_power", "nature_spell_power", "holy_spell_power", "attack_power"]
_MAIN = ["agility", "strength", "intellect", "spirit", "stamina"]
_RESISTS = ("fire_resistance", "frost_resistance", "nature_resistance", "shadow_resistance", "arcane_resistance",
            "holy_resistance")


def _matches(match, recipe, product):
    out = (recipe or {}).get("output") or {}
    kind = out.get("kind")
    if match.get("kind") and match["kind"] != kind:
        if not (match.get("or_weapon_type") and getattr(product, "weapon_type", None) in match["or_weapon_type"]):
            return False
    armour = getattr(product, "armor_type", None) or out.get("armor_type")
    if match.get("armor_type") and armour not in match["armor_type"]:
        if not (match.get("or_weapon_type") and getattr(product, "weapon_type", None) in match["or_weapon_type"]):
            return False
    if match.get("weapon_type") and getattr(product, "weapon_type", None) not in match["weapon_type"]:
        return False
    if match.get("templates") and (getattr(product, "stat_template", None) or out.get("stat_template")) \
            not in match["templates"]:
        return False
    if match.get("slots") and (getattr(product, "slot", None) or out.get("slot")) not in match["slots"]:
        return False
    if match.get("schools"):
        sec = getattr(product, "secondary_stats", None) or {}
        if not any(_SCHOOL_POWER[s] in sec for s in match["schools"]):
            return False
    if match.get("id_prefix"):
        mid = out.get("material_id") or ""
        if not mid.startswith(tuple(match["id_prefix"])):
            return False
    if match.get("types"):
        ctype = getattr(product, "consumable_type", None)
        if ctype not in match["types"]:
            return False
    return True


def _bump(stats, key, pct):
    v = stats.get(key)
    if isinstance(v, (int, float)) and v > 0:
        stats[key] = int(v + max(1, round(v * pct / 100)))
        return True
    return False


def finish(character, trade, recipe, product, rng=random):
    """Apply the crafter's perk to what they just made. Returns the number of EXTRA units to hand over (0 or 1) for
    an extra-chance perk; gear perks change the product in place."""
    sid = of(character, trade)
    s = spec(sid) if sid else None
    if not s or product is None:
        return 0
    perk = s["perk"]
    if not _matches(perk.get("match") or {}, recipe, product):
        return 0
    kind, value = perk["kind"], perk["value"]
    if kind == "extra_chance":
        return 1 if rng.random() < value / 100 else 0
    prim = getattr(product, "primary_stats", None)
    sec = getattr(product, "secondary_stats", None)
    if kind == "armour_pct" and getattr(product, "armor_value", 0):
        product.armor_value = int(product.armor_value + max(1, round(product.armor_value * value / 100)))
    elif kind == "weapon_damage_pct" and getattr(product, "weapon_damage_max", 0):
        # at least a point, so a low-level weapon's 4% doesn't round away
        product.weapon_damage_min = int(product.weapon_damage_min + max(1, round(product.weapon_damage_min * value / 100)))
        product.weapon_damage_max = int(product.weapon_damage_max + max(1, round(product.weapon_damage_max * value / 100)))
    elif kind == "power_pct" and sec is not None:
        for key in _POWER:
            if _bump(sec, key, value):
                break
        else:
            for key in ("intellect", "spirit", "strength", "agility"):
                if prim and _bump(prim, key, value):
                    break
    elif kind == "main_stat_pct" and prim is not None:
        lead = max((k for k in _MAIN if (prim.get(k) or 0) > 0), key=lambda k: prim[k], default=None)
        if lead:
            _bump(prim, lead, value)
    elif kind == "resist_flat":
        for bag in (prim, sec):
            for key in _RESISTS:
                if bag and (bag.get(key) or 0) > 0:
                    bag[key] += value
    elif kind == "all_stats_pct":
        for bag in (prim, sec):
            for key in list((bag or {}).keys()):
                _bump(bag, key, value)
    else:
        return 0
    return 0


def bomb_multiplier(character):
    """Goblin Engineering: the thrower's bombs hit harder."""
    s = spec(of(character, "engineering") or "")
    return 1 + s["perk"]["value"] / 100 if s and s["perk"]["kind"] == "bomb_damage_pct" else 1.0


def gadget_extra_turns(character):
    """Gnomish Engineering: the user's gadget effects last longer."""
    s = spec(of(character, "engineering") or "")
    return int(s["perk"]["value"]) if s and s["perk"]["kind"] == "gadget_turns" else 0
