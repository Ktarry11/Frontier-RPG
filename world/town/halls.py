"""Crafting halls (claude/unmapped_town_design.md, 3.7: "crafting in your own halls gives bonuses", Kyle-confirmed
"+5% proc chance in your own halls, rising with the hall's level"; Kyle, 12 Dec 2026, picked the crafting bonus).

While you're in your town and a finished hall for a profession stands there (catalog.HALLS; blacksmithing's hall is
the smithy), crafting that profession has a HALL_CHANCE % chance to make one more of a material or a consumable, the
same "and one more besides" a specialist's perk gives. It never stacks into two extras: if the perk already made one,
the hall adds nothing. Hall levels come with building upgrades.
"""
import random

HALL_CHANCE = 5.0


def hall_kinds(profession):
    from world.town.catalog import HALLS
    kinds = [k for k, (_n, prof) in HALLS.items() if prof == profession]
    if profession == "blacksmithing":
        kinds.append("smithy")
    return kinds


def _in_town():
    try:
        from world.market.market import _LIVE
        from world.town.town_map import TOWN_ZONE
        zm = _LIVE.get("zone_manager")
        z = getattr(zm, "current_zone", None)
        return z is not None and z.name == TOWN_ZONE
    except Exception:          # noqa: BLE001
        return False


def chance(profession, state=None, in_town=None):
    """The hall's extra chance, in percent, for crafting this profession right now (0 if there's no hall here)."""
    from world.town.state import get_town
    from world.town.catalog import kind_of
    from world.town.works import status
    t = state or get_town()
    if not t.founded or not (in_town if in_town is not None else _in_town()):
        return 0.0
    kinds = set(hall_kinds(profession))
    if any(kind_of(r["item"]) in kinds and status(r) == "done" for r in t.placed):
        return HALL_CHANCE
    return 0.0


def extra(profession, rng=random):
    """1 if the hall makes one more this time, else 0."""
    c = chance(profession)
    return 1 if c and rng.random() < c / 100 else 0
