"""Two halves that make one weapon (Kyle, 30 Dec 2026: "Even the 3 piece combo from ZF with the swords").

Right-click on either half, in your bags or in your hands, with the other one on you as well, and they're one weapon. Right-click on that and they're two again, each with the enchant and the gems that it
had. What you've put into the whole one stays with the halves until the next time. The halves, and what they make, are written by tools/build_road_sets.py (data/items/joined_weapons.json).
"""
import copy
import json
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "items" / "joined_weapons.json"
_OWN = ("enchant_id", "attachment", "sockets")


@lru_cache(maxsize=1)
def everything():
    try:
        return json.loads(PATH.read_text(encoding="utf-8")).get("joins") or {}
    except (OSError, ValueError):
        return {}


@lru_cache(maxsize=1)
def _halves():
    return {h: whole for whole, r in everything().items() for h in r["halves"]}


def whole_of(item):
    """The name of what this is half of, or None."""
    return _halves().get(getattr(item, "name", None))


def is_joined(item):
    return bool(getattr(item, "joined", None))


def other_half(item):
    whole = whole_of(item)
    return next((h for h in everything()[whole]["halves"] if h != item.name), None) if whole else None


def make(whole, level=None):
    """The whole weapon. Halves off a heroic run make a heroic one (`level` is the lower of the two)."""
    from entities.boss_loot import _item_from_def
    d = copy.deepcopy(everything()[whole]["item"])
    if level and level > d["item_level"]:
        from world.heroic import heroic_def
        d = heroic_def(d, level)
    return _item_from_def(d)


def _find(character, bag, name):
    """(the item, the slot it's worn in or None)"""
    for slot, it in character.equipment.slots.items():
        if it is not None and it.name == name:
            return it, slot
    return next((i for i in bag.inventory if getattr(i, "name", None) == name), None), None


def _drop(character, bag, item, slot):
    if slot:
        character.equipment.slots[slot] = None
    else:
        bag.inventory.remove(item)


def _bound(item):
    return bool(getattr(item, "waymark_bound", False))


def join(character, item, bag=None):
    """-> (ok, words)"""
    bag, whole, name = bag or character, whole_of(item), other_half(item)
    if whole is None:
        return False, "It isn't half of anything."
    mine = next((s for s, i in character.equipment.slots.items() if i is item), None)
    other, there = _find(character, bag, name)
    if other is None:
        return False, f"This is one half of something. The other half's called {name}."
    new = make(whole, min(item.item_level, other.item_level))
    halves = [item.to_dict(), other.to_dict()]
    kept = next((h.pop("whole", None) for h in halves if h.get("whole")), None) or {}
    for k, v in kept.items():
        setattr(new, k, copy.deepcopy(v))
    new.joined = halves
    new.waymark_bound = _bound(item) or _bound(other)
    _drop(character, bag, item, mine)
    _drop(character, bag, other, there)
    bag.inventory.append(new)
    character._recalculate_derived_stats()
    try:
        from world.atlas import record
        if not record().count(f"joined:{whole}"):
            record().bump(f"joined:{whole}")                    # for the achievements
    except Exception:                                           # noqa: BLE001
        pass
    return True, f"They go together with a click. It's {new.name} now, and it's in the bags."


def part(character, item, bag=None):
    """Take it apart. -> (ok, words)"""
    from entities.item import Item
    bag = bag or character
    if not is_joined(item):
        return False, "It doesn't come apart."
    slot = next((s for s, i in character.equipment.slots.items() if i is item), None)
    if len(bag.inventory) + (2 if slot else 1) > bag.inventory_capacity:
        return False, "Make some room in your bags first."
    halves = [Item.from_dict(h) for h in item.joined]
    halves[0].whole = {k: copy.deepcopy(getattr(item, k, None)) for k in _OWN if getattr(item, k, None)}
    for h in halves:
        h.waymark_bound = _bound(h) or _bound(item)
    _drop(character, bag, item, slot)
    bag.inventory.extend(halves)
    character._recalculate_derived_stats()
    return True, f"It comes apart in your hands: {halves[0].name} and {halves[1].name}."


def card_line(item):
    """What an item card says about it, or None."""
    if is_joined(item):
        return "Right-click to take it apart."
    whole = whole_of(item)
    return f"Right-click to join it with {other_half(item)}. They make {whole}." if whole else None
