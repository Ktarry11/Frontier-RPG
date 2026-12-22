"""The class books of Dire Maul: which one a kill turns up, and what Lorekeeper Lydros gives for it.

Kyle, 21 Dec 2026: "class books in the Highborne library". One a class, dropped anywhere in the city, traded in the
library for that class's own trinket. It takes ten loose pages and four pieces to rebind one as well (Kyle: "a bit of a
task to get"): the pages are all over the city, and the pieces come off the last boss of each wing and of the evening on
a heroic run. Data: data/items/class_books.json (tools/build_class_books.py).

  roll(name, ...)            what this kill turns up, as a list of loot-item drop definitions
  redeemable(player, party)  every trade Lydros can offer right now
  redeem(player, book, iid)  do one: the book leaves the bag, the trinket goes in
"""
import json
import random
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "items" / "class_books.json"
_DATA = None

#: how often a kill turns one up: about one book a wing from its bosses, and now and then one from everything else
BOSS_CHANCE, TRASH_CHANCE = 0.18, 0.006
#: a loose page: one kill in ten or so, from anything in the city
PAGE_CHANCE = 0.12
#: how often it's a book for somebody in the party. There are thirty-one classes, and a bag of other people's books
#: isn't a reason to come back; the rest of the time it could be anybody's.
FOR_US = 0.75


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            _DATA = {"books": {}, "items": {}, "pieces": {}, "bosses": [], "creatures": []}
        _DATA["_where"] = {**{n: TRASH_CHANCE for n in _DATA["creatures"]}, **{n: BOSS_CHANCE for n in _DATA["bosses"]}}
    return _DATA


def _members(player, party):
    out = [player] if player is not None else []
    return out + [m for m in (getattr(party, "members", None) or []) if m is not player]


def _drop(item_id, d, rarity):
    return {"item_id": item_id, "name": d["name"], "category": "material", "chance": 1.0, "description": d["description"],
            "icon_id": d["icon_id"], "rarity": rarity, "sell_price": 0}


def roll(creature_name, player=None, party=None, heroic=False, rng=random):
    chance = data()["_where"].get(creature_name)
    if not chance:
        return []
    out = []
    if rng.random() < chance:
        books = data()["books"]
        ours = {getattr(m, "char_class", None) for m in _members(player, party)}
        mine = [b for b, d in books.items() if d["class"] in ours]
        book = rng.choice(mine if mine and rng.random() < FOR_US else list(books))
        out.append(_drop(book, books[book], "rare"))
    for pid, d in data()["pieces"].items():
        if (heroic and d["boss"] == creature_name) or (d["boss"] is None and rng.random() < PAGE_CHANCE):
            out.append(_drop(pid, d, "rare" if d["boss"] else "uncommon"))
    return out


def wanted(player):
    """[(piece name, have, need)] for one rebinding."""
    from entities.loot_item import count_loot_items
    return [(d["name"], count_loot_items(player, pid), d["count"]) for pid, d in data()["pieces"].items()]


def still_needs(player):
    """"4 more Loose Pages and a Living Thread", or "" when the bag has the lot."""
    parts = []
    for name, have, need in wanted(player):
        if have < need:
            parts.append(f"{need - have} more {name}{'s' if need - have > 1 else ''}" if need > 1 else name)
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1] if parts else ""


def redeemable(player, party):
    """[(book id, book name, trinket id, trinket, class, who it suits)] - for every book in the bag whose class is in
    the party, each trinket that class can have. Whether the bag has the rest is still_needs()."""
    from entities.loot_item import count_loot_items
    here = {getattr(m, "char_class", None) for m in _members(player, party)}
    out = []
    for book, d in data()["books"].items():
        if d["class"] in here and count_loot_items(player, book) > 0:
            out += [(book, d["name"], iid, i["name"], d["class"], i["suits"])
                    for iid, i in data()["items"].items() if i["class_book"] == d["class"]]
    return out


def redeem(player, book, item_id):
    from entities.loot_item import count_loot_items, remove_loot_items
    from world.vendor_stock import make_unique
    d, i = data()["books"].get(book), data()["items"].get(item_id)
    if not d or not i or i["class_book"] != d["class"] or count_loot_items(player, book) <= 0:
        return False, "You aren't carrying that book."
    short = still_needs(player)
    if short:
        return False, f"I can't rebind it yet. I still need {short}."
    item = make_unique(item_id)
    if item is None or not player.add_to_inventory(item):
        return False, "Your bags are full."
    remove_loot_items(player, book, 1)
    for pid, p in data()["pieces"].items():
        remove_loot_items(player, pid, p["count"])
    try:
        from world.atlas import record
        record().bump("class_book")
    except Exception:          # noqa: BLE001     a tally never costs anybody a trinket
        pass
    return True, f"{d['name']} is back on its shelf, and {item.name} is yours."
