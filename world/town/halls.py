"""Crafting halls (claude/unmapped_town_design.md, 3.7: "crafting in your own halls gives bonuses", Kyle-confirmed
"+5% proc chance in your own halls, rising with the hall's level"; Kyle, 12 Dec 2026, picked the crafting bonus).

While you're in your town and a finished hall for a profession stands there (catalog.HALLS; blacksmithing's hall is
the smithy, First Aid's is the healer's house), crafting that profession has a HALL_CHANCE % chance to make one more of a material or a consumable, the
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
    if profession == "first_aid":
        kinds.append("healer_house")
    return kinds


def _in_town():
    from world.town.state import visiting
    if visiting() is not None:
        return False             # a friend's halls are theirs: the bonus is for crafting in your own
    try:
        from world.market.market import _LIVE
        from world.town.town_map import TOWN_ZONE
        zm = _LIVE.get("zone_manager")
        z = getattr(zm, "current_zone", None)
        # inside one of the town's buildings counts too: you craft at your hall's benches, indoors
        return z is not None and (z.name == TOWN_ZONE or bool(getattr(z, "is_town_interior", False)))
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


def has_hall(profession, state=None, in_town=None):
    """(ok, why not): are you in your town with a finished hall for this profession? Reworking found gear is done
    there (world/rework.py; Kyle, 12 Dec 2026: "You, at your town's hall")."""
    from world.town.state import get_town
    from world.town.catalog import HALLS
    t = state or get_town()
    names = [HALLS[k][0] for k in hall_kinds(profession) if k in HALLS]
    hall = names[0] if names else "Healer's House" if profession == "first_aid" else "Smithy"
    if not t.founded:
        return False, "Reworking is done at a crafting hall in your own town."
    if not (in_town if in_town is not None else _in_town()):
        return False, f"Reworking is done at your town's {hall}."
    if not chance(profession, t, True):
        return False, f"Your town needs a finished {hall} to rework this."
    return True, ""

