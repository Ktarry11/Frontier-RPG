"""The Unmapped's gear is gear from the game (Kyle, 13 Dec 2026: "The unmapped drops stuff that is found in game,
nothing new....so it's an alternative to raiding or Dungeons").

Every piece it drops is a real, hand-made item from somewhere in the world (a dungeon's boss, a raid's, a cave's, a
named rare's), rebuilt at the depth's item level on the level-60 track, or taken as it is near the party's level on
the levelling track. It replaces the generator's random rolls ("Superior Ring of the Whale"), so a run pays in the
same items the rest of the game does, by another road.

Kept out: anything from a hidden place (nothing found down here may give one away), set pieces and set tokens (sets
have their own roads), and anything already above the level it would be rebuilt to.
"""
import json
import random
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

#: the levelling track takes items from this far either side of the party's level
LEVEL_WINDOW = (4, 2)


@lru_cache(maxsize=1)
def _maps():
    armour = json.loads((ROOT / "data/items/armor_types.json").read_text(encoding="utf-8"))["class_armor_map"]
    weapons = json.loads((ROOT / "data/items/weapon_types.json").read_text(encoding="utf-8")).get("class_weapon_map",
                                                                                                    {})
    return armour, weapons


@lru_cache(maxsize=1)
def _hidden_bosses():
    out = set()
    try:
        from world.hidden_zones import registry, creature_kinds
        for z in registry().values():
            out.update(z.get("bosses") or [])
        out.update(creature_kinds())
    except Exception:                       # noqa: BLE001
        pass
    return out


@lru_cache(maxsize=1)
def pool():
    """Every hand-made item the Unmapped may drop: [(boss, item_def)]."""
    from entities.boss_loot import _load_boss_loot_tables
    hidden = _hidden_bosses()
    out = []
    for boss, defs in _load_boss_loot_tables().items():
        if boss in hidden or not isinstance(defs, list):
            continue
        for d in defs:
            if not isinstance(d, dict) or not d.get("slot") or not d.get("item_level"):
                continue
            if d.get("set_id") or str(d.get("slot")).startswith("token"):
                continue
            out.append((boss, d))
    return out


@lru_cache(maxsize=64)
def _leads(char_class):
    """The main stats this class's specs gear for (world/spec_gear_needs), so a drop suits one of its specs."""
    from world.spec_gear_needs import SPEC_GEAR, wanted_stats
    key = char_class.lower().replace(" ", "_") + "_"
    leads = {wanted_stats(t)[0] for s, (_a, t, _r, _w) in SPEC_GEAR.items() if s.startswith(key)}
    return frozenset(leads)


STAT_STICKS = {"wand", "totem", "libram", "idol", "tome", "shield"}


def fits(d, char_class):
    """Can this class use it, and does it suit one of its specs? Its own armour type (or none), a weapon its class
    carries, and the main stat one of its specs gears for (a stat stick it can hold is always fine)."""
    armour, weapons = _maps()
    wt = d.get("weapon_type")
    if wt:
        if wt not in weapons.get(char_class, []):
            return False
        if wt in STAT_STICKS:
            return True
    else:
        at = d.get("armor_type")
        if at and at != "accessory" and at != armour.get(char_class):
            return False
    leads = _leads(char_class)
    return not leads or bool(leads & set((d.get("primary_stats") or {})))


def pick(char_class, item_level, rarity, levelling=False, rng=random):
    """A real item for this class, at this item level (rebuilt up to it at 60), or None."""
    p = [d for _b, d in pool() if fits(d, char_class)]
    if levelling:
        lo, hi = item_level - LEVEL_WINDOW[0], item_level + LEVEL_WINDOW[1]
        near = [d for d in p if lo <= d["item_level"] <= hi]
        want = [d for d in near if d.get("rarity") == rarity] or [d for d in near if d.get("rarity") in ("rare", "epic")]
        if not want:
            return None
        return _item(dict(rng.choice(want)), None)
    p = [d for d in p if d["item_level"] <= item_level and d["item_level"] >= 40]
    if not p:
        return None
    return _item(dict(rng.choice(p)), item_level, rarity)


def _item(d, item_level, rarity=None):
    from entities.boss_loot import _item_from_def
    if item_level is not None:
        from world.heroic import heroic_def
        if rarity:
            d["rarity"] = rarity
        d = heroic_def(d, item_level=item_level)
        d.pop("heroic", None)
        d["required_level"] = min(60, d.get("required_level", 60))
    it = _item_from_def(d)
    if it is not None:
        it.unmapped_found = True
    return it
