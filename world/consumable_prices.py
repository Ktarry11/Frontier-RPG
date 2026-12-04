"""The floor under what a vendor charges for a potion, an elixir or a flask, by the level it needs.

Kyle, 3 Dec 2026, at an alchemist's shelf: "some of these vendor flasks are waaaaaaay too cheap!", "4 silver for a lvl
30 flask? fuck no" and "no point in AH if this is this cheap". A median quest at 30 pays about 1g, at 40 about 1g30s
and at 50 about 1g60s (data/quests), and a level 48 healing potion cost 6s75c: two hundred of them for one quest.

THE CURVE. A healing or mana potion costs 25c + 2.2c x level squared: 2s45c at 10, 14s at 25, 35s at 40, 51s at 48,
79s at 60, so a stack of five is about a quest's pay at 40. A battle or guardian elixir costs 1.4 times that, and a
flask, which lasts longer and survives death, 4 times. These are floors: an item already dearer keeps its price.
Selling back is untouched (sell_price), so nothing bought here can be sold for a profit.
"""

POTION = ("health_potions", "mana_potions")
ELIXIR = ("elixirs",)


def _nice(c):
    if c < 100:
        return int(round(c / 5.0) * 5)
    if c < 1000:
        return int(round(c / 25.0) * 25)
    return int(round(c / 100.0) * 100)


def floor_for(category, entry):
    """The least a vendor may charge for this consumable, in copper, or None if it isn't priced here."""
    level = int(entry.get("required_level") or 1)
    base = 25 + 2.2 * level * level
    if category in POTION:
        mult = 1.0
    elif category in ELIXIR:
        is_flask = (str(entry.get("consumable_id", "")).startswith(("flask", "spc_flask"))
                    or str(entry.get("name", "")).startswith("Flask"))
        mult = 4.0 if is_flask else 1.4
    else:
        return None
    return _nice(base * mult)
