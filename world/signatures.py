"""What only they can make (Kyle, 31 Dec 2026: "I'd be fine with signature recipes but maybe around 75, 150, 225, and 300. Nothing for raid level", then "Can we get 2 signature crafts at each tier? But split. So 50, 75, 125, 150, 200, 225, 275, and 300").

Every recruit has eight, two to a tier, out of who they were on Earth, and thinks each one up as their trade gets there: something that the trade really makes, so an enchanter has enchantments and a smith has steel. A gatherer has nothing to craft, so his come out of his second trade. tools/signature_list.py is where they're written and tools/build_signatures.py makes data/crafting/signatures.json.
They aren't in the ordinary recipe lists, so nothing in the world can sell one, drop one or teach one, and nobody else can ever learn it. The Professions screen has a tab for them when a recruit's face is picked.
"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "crafting" / "signatures.json"
TAB = "signature"
STEPS = (50, 75, 125, 150, 200, 225, 275, 300)
_DATA = None
#: things that somebody's just thought up, for the overworld to say: [line]
NEWS = []


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _DATA = {"recipes": {}, "consumables": {}, "materials": {}, "enchants": {}, "runes": {}, "gems": {}}
    return _DATA


def recipe(recipe_id):
    return data()["recipes"].get(recipe_id) if str(recipe_id).startswith("sig_") else None


def consumable(consumable_id):
    return data()["consumables"].get(consumable_id) if str(consumable_id).startswith("sig_") else None


def _of(kind, i):
    return (data().get(kind) or {}).get(i) if str(i).startswith("sig_") else None


def enchant(i):
    return _of("enchants", i)


def rune(i):
    return _of("runes", i)


def gem(i):
    return _of("gems", i)


def material(i):
    return _of("materials", i)


class Shelf(dict):
    """The materials everybody knows, and a signature scroll, rune or gem when it's asked for by name. Going through the list never turns one up, so nothing can stock it, drop it or teach it."""

    def get(self, key, default=None):
        return super().get(key) or material(key) or default

    def __missing__(self, key):
        m = material(key)
        if m is None:
            raise KeyError(key)
        return m


def trade_of(character):
    """The trade that their signatures come out of: their main one, or a gatherer's second."""
    return next((r["trade"] for r in of(character).values()), None)


def of(character):
    """{id: recipe}: the eight that are theirs, whether or not they've thought of them yet."""
    rid = getattr(character, "recruit_id", None)
    return {f"sig_{rid}_{n}": data()["recipes"][f"sig_{rid}_{n}"] for n in STEPS if f"sig_{rid}_{n}" in data()["recipes"]} if rid else {}


def knows(character, recipe_id):
    r = recipe(recipe_id)
    if r is None or r["recruit"] != getattr(character, "recruit_id", None):
        return False
    return (character.profession_skills.get(r["trade"], 0) or 0) >= r["skill_required"]


def reached(character, trade, was, now):
    """Their skill's gone from was to now: say so if that's one of theirs."""
    for r in of(character).values():
        if r["trade"] == trade and was < r["skill_required"] <= now:
            NEWS.append(f"{str(character.name).split()[0]} has thought up something of their own: {r['name']}. It's on their Signature page.")
