"""What you pick up after a fight, and what you leave lying there (Kyle, 24 Dec 2026: "options for auto loot or to ignore items below white/green/blue (include or
exclude vendor trash). So if our inventory is full we don't just lose shit we can toss garbage or items to pick up loot").

    rules_of(player)        {"auto": True, "floor": "poor", "trash": True}: the character's own, kept in the save
    passes(player, item)    whether it's picked up without being asked for
    Left                    one thing that's still on the ground when the victory window opens (combat/combat_engine.py fills loot_left, ui/victory_window.py shows it)

Only gear answers to the floor. Quest things, patterns, materials, marks, mounts and charms are always picked up.
"""
FLOORS = ("poor", "common", "uncommon", "rare")
FLOOR_WORDS = {"poor": "Everything", "common": "White and up", "uncommon": "Green and up", "rare": "Blue and up"}
ORDER = ("poor", "common", "uncommon", "rare", "epic", "legendary")
DEFAULT = {"auto": True, "floor": "poor", "trash": True}


def rules_of(player):
    got = getattr(player, "loot_rules", None)
    if not isinstance(got, dict):
        got = {}
    return {k: got.get(k, v) for k, v in DEFAULT.items()}


def set_rule(player, key, value):
    player.loot_rules = dict(rules_of(player), **{key: value})


def rank(item):
    r = getattr(item, "rarity", "common")
    return ORDER.index(r) if r in ORDER else 1


def is_trash(item):
    return getattr(item, "category", None) == "trash"


def answers_to_the_floor(item):
    return bool(getattr(item, "is_gear", False)) and not getattr(item, "bag_capacity", 0) and not getattr(item, "recipe_id", None)


def passes(player, item):
    rules = rules_of(player)
    if is_trash(item):
        return bool(rules["trash"])
    return not answers_to_the_floor(item) or rank(item) >= ORDER.index(rules["floor"])


class Left:
    """`why` is "full" (no room for it), "rule" (your own rules leave it) or "wait" (you've turned picking up by itself off)."""

    def __init__(self, item, sender, why, take=None, amount=1, blue=True):
        self.item, self.sender, self.why, self.amount, self.blue = item, sender, why, amount, blue
        self._take = take

    def take(self, player):
        ok = self._take() if self._take else player.add_to_inventory(self.item)
        if not ok:
            self.why = "full"
        return bool(ok)


def left_loot_item(player, sender, args, why="full"):
    """A Left for something that stacks (a quest thing, a bit of vendor trash): `args` are entities.loot_item.add_loot_item's."""
    from entities.loot_item import LootItem, add_loot_item

    def held():
        return sum(i.quantity for i in player.inventory if isinstance(i, LootItem) and i.item_id == args["item_id"])
    show = LootItem(args["item_id"], args["name"], category=args.get("category", "quest"), description=args.get("description", ""), icon_id=args.get("icon_id"),
                    sell_price=args.get("sell_price", 0), rarity=args.get("rarity"), starts_quest_id=args.get("starts_quest_id"))
    show.quantity = args.get("amount", 1)

    def take():
        had = held()
        ok = add_loot_item(player, **dict(args, amount=show.quantity))
        show.quantity -= held() - had                       # what did fit isn't on the ground any more
        return ok
    return Left(show, sender, why, take, blue=False)


def put_down(pile, left):
    """Onto the pile; three of the same claw are one line."""
    same = next((x for x in pile if getattr(x.item, "item_id", None) and getattr(x.item, "item_id", None) == getattr(left.item, "item_id", None) and x.why == left.why), None)
    if same is not None and hasattr(same.item, "quantity") and same._take and left._take:
        same.item.quantity += left.item.quantity
    else:
        pile.append(left)
