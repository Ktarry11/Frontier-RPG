"""Shop types, rotating shelves, limited stock and prices that move (claude/shop_revamp_design.md).

Kyle, 19 Dec 2026: "Shops still feel... lack luster ... I want variations. Like yes we still have food/drink shops,
trade goods, etc. But weapons, armor, bower, rare vendors. Exotic ones etc. Also shops that have limited supply or
rotating inventory so it's not always the same." His answers: every shop type; WoW-style limited stock that restocks;
a rotating shelf; prices that shift a little with supply; 1-2 vendor-unique blues per gear shop, in about 1 day in 4.

THE TYPE comes from data/npcs/shop_types.json (tools/build_shop_types.py), worked out the same way for a vendor it
doesn't name. A gear shop's type decides what its gear shelf holds: a weaponsmith sells weapons, an armourer mail and
plate and shields, a bowyer what goes in the ranged slot, an outfitter cloth, a leatherworker leather, a jeweller
rings, necks and trinkets, a smithy half weapons and half heavy armour. Anyone else who sells gear keeps the old mixed
shelf, and quartermasters, hidden sellers and barter shelves are left exactly as they were.

THE DAY is the market's (world/callboard.day: 24 market hours, about an hour of play). A gear shelf is rolled from a
seed of the vendor and the day, so it's the same all day (close the shop and open it again, load a save: the same
shelf) and different tomorrow. Part of it changes each day; that's the rotation.

LIMITED STOCK: each piece of gear is one of its kind, patterns and bags are two a day, and a vendor's unique is one.
What you've bought is kept on the party (party.shops), per vendor, and forgotten when the day turns: everything's back
in the morning. Your other characters have their own.

PRICES drift a little from day to day, each thing on its own (0.93 to 1.08 of its price), and the last one of
something costs a tenth more. Never under what the vendor pays you back.
"""
import json
import random
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: type -> how the shop names itself on its screen, and the backdrop key it asks for (ui/backdrops)
TYPES = {
    "general": ("General Goods", "shop_general"),
    "provisioner": ("Food and Drink", "shop_food"),
    "trade": ("Trade Goods", "shop_trade"),
    "apothecary": ("Apothecary", "shop_apothecary"),
    "innkeeper": ("The Inn", "shop_inn"),
    "smithy": ("Smithy", "shop_smithy"),
    "weaponsmith": ("Weaponsmith", "shop_weapons"),
    "armourer": ("Armourer", "shop_armour"),
    "bowyer": ("Bowyer", "shop_bowyer"),
    "outfitter": ("Outfitter", "shop_outfitter"),
    "leatherworker": ("Leatherworker", "shop_leather"),
    "jeweller": ("Jeweller", "shop_jeweller"),
    "enchanter": ("Enchanter", "shop_enchanter"),
    "exotic": ("Exotic Goods", "shop_exotic"),
    "pedlar": ("Wandering Pedlar", "shop_pedlar"),
    "quartermaster": ("Quartermaster", None),
    "hidden": (None, None),
    "barter": (None, None),
}

#: the gear shops, and what their shelves hold: [(classes, slots, weapon types or None)], taken in turn, then at random.
#: A weapon goes to a class that would carry it, so its stats suit someone (a dagger rolls a rogue's)
_CLOTH, _LEATHER = ["Priest", "Mage", "Warlock"], ["Rogue", "Druid"]
_MAIL, _PLATE = ["Shaman", "Hunter"], ["Warrior", "Paladin"]
_ARMOUR = ["head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet"]
WIELDERS = {"sword_1h": ["Warrior", "Rogue", "Paladin"], "sword_2h": ["Warrior", "Paladin"],
            "axe_1h": ["Warrior", "Shaman", "Hunter"], "axe_2h": ["Warrior", "Shaman", "Paladin"],
            "mace_1h": ["Paladin", "Shaman", "Priest"], "mace_2h": ["Paladin", "Warrior", "Shaman"],
            "dagger": ["Rogue", "Mage", "Warlock"], "fist_weapon": ["Rogue", "Shaman"],
            "staff": ["Mage", "Priest", "Druid", "Warlock"], "polearm": ["Warrior", "Hunter", "Druid"],
            "bow": ["Hunter"], "gun": ["Hunter", "Warrior"], "crossbow": ["Hunter", "Rogue"],
            "thrown": ["Rogue", "Warrior"], "shield": ["Warrior", "Paladin", "Shaman"]}
_ONE = ["sword_1h", "axe_1h", "mace_1h", "dagger", "fist_weapon"]
_TWO = ["sword_2h", "axe_2h", "mace_2h", "staff", "polearm"]
GEAR = {
    "weaponsmith": [(None, ["main_hand"], _ONE), (None, ["main_hand"], _TWO)],
    "armourer": [(_MAIL + _PLATE, _ARMOUR, None), (_MAIL + _PLATE, _ARMOUR, None), (_MAIL + _PLATE, _ARMOUR, None),
                 (None, ["off_hand"], ["shield"])],
    "bowyer": [(None, ["ranged"], ["bow", "gun", "crossbow"]), (None, ["ranged"], ["bow", "crossbow", "thrown"])],
    "outfitter": [(_CLOTH, _ARMOUR + ["back"], None)],
    "leatherworker": [(_LEATHER, _ARMOUR + ["back"], None)],
    "jeweller": [(_CLOTH + _LEATHER + _MAIL + _PLATE, ["neck", "ring", "trinket"], None)],
    "smithy": [(None, ["main_hand"], _ONE + _TWO), (_MAIL + _PLATE, _ARMOUR, None)],
}
#: pieces on a gear shop's shelf a day (a mixed shelf keeps world/vendor_manager.VENDOR_GEAR_COUNT)
GEAR_COUNT = {"weaponsmith": 8, "armourer": 8, "bowyer": 6, "outfitter": 8, "leatherworker": 8, "jeweller": 6,
              "smithy": 8}
#: what a gear shop's pieces come as: mostly whites and greens, a blue now and then
RARITY = {"common": 40, "uncommon": 50, "rare": 10}

DAY_TURN = 1.10      # the last one costs a tenth more
DRIFT = (0.93, 1.08)

_TYPES = None


def _overlay():
    global _TYPES
    if _TYPES is None:
        try:
            _TYPES = json.loads((ROOT / "data/npcs/shop_types.json").read_text(encoding="utf-8"))["types"]
        except (OSError, ValueError, KeyError):
            _TYPES = {}
    return _TYPES


def shop_type(vendor):
    vid = getattr(vendor, "vendor_id", None)
    t = getattr(vendor, "shop_type", None) or _overlay().get(vid)
    if t:
        return t
    try:
        from tools.build_shop_types import classify
        return classify({"vendor_id": vid or "", "name": getattr(vendor, "name", ""),
                         "sells": list(getattr(vendor, "sells", []) or []), "hidden": getattr(vendor, "hidden", False),
                         "barter": getattr(vendor, "barter", None), "tabs": getattr(vendor, "tabs", None),
                         "tab_by_id": getattr(vendor, "tab_by_id", None), "lines": getattr(vendor, "lines", None)})
    except Exception:                                   # noqa: BLE001 - a shop must open whatever the tool does
        return "general"


def label(vendor):
    return TYPES.get(shop_type(vendor), (None, None))[0]


def backdrop(vendor):
    return TYPES.get(shop_type(vendor), (None, None))[1]


def is_gear_shop(vendor):
    return shop_type(vendor) in GEAR


def untouched(vendor):
    """Quartermasters, hidden sellers and barter shelves keep their own rules."""
    return shop_type(vendor) in ("quartermaster", "hidden", "barter")


def day():
    try:
        from world.callboard import day as _d
        return int(_d())
    except Exception:                                   # noqa: BLE001
        return 0


def _rng(*parts):
    return random.Random(zlib.crc32("|".join(str(p) for p in parts).encode("utf-8")))


# ---------------------------------------------------------------------- the gear shelf
def gear_stock(vendor, loot_generator, on_day=None):
    """Today's gear for a typed gear shop: rolled from the vendor and the day, the same all day. None for a vendor
    whose gear isn't typed (world/vendor_manager keeps its mixed shelf)."""
    t = shop_type(vendor)
    if t not in GEAR:
        return None
    d = day() if on_day is None else on_day
    cache = getattr(vendor, "_typed_gear", None)
    if cache is not None and cache[0] == d:
        return cache[1]
    rng = _rng(vendor.vendor_id, "gear", d)
    state = random.getstate()
    random.seed(rng.random())                           # the generator rolls stats with the module's random
    items = []
    try:
        level = int(getattr(vendor, "gear_level", 10) or 10)
        rules = GEAR[t]
        for i in range(GEAR_COUNT.get(t, 6)):
            classes, slots, wtypes = rules[i % len(rules)]
            slot = rng.choice(slots)
            wt = rng.choice(wtypes) if wtypes else None
            cls = rng.choice(WIELDERS.get(wt) or classes or ["Warrior"])
            rarity = rng.choices(list(RARITY), weights=list(RARITY.values()))[0]
            lvl = max(1, level + rng.randint(-2, 1))
            try:
                it = loot_generator.generate_item_for_class(cls, lvl, slot=slot, rarity=rarity, player_level=lvl,
                                                            weapon_type=wt)
            except Exception:                           # noqa: BLE001 - a slot this class can't fill: skip it
                it = None
            if it is None:
                continue
            it._sells_id = f"gear:{d}:{i}"
            items.append(it)
    finally:
        random.setstate(state)
    # the shop's own pieces, when they're in (about one day in four each)
    items = uniques_today(vendor, loot_generator, d) + items
    vendor._typed_gear = (d, items)
    return items


# ---------------------------------------------------------------------- limited stock
def limit(vendor, item):
    """How many of this the vendor has in a day, or None for no limit."""
    if untouched(vendor):
        return None
    sid = getattr(item, "_sells_id", None) or ""
    if sid.startswith("gear:") or sid.startswith("shopunique:"):
        return 1
    if getattr(item, "recipe_id", None):
        return 2
    if getattr(item, "slot", None) == "bag":
        return 2
    return None


def _book(party, vendor):
    shops = getattr(party, "shops", None)
    if shops is None:
        shops = party.shops = {}
    d = day()
    rec = shops.get(vendor.vendor_id)
    if rec is None or rec.get("day") != d:
        rec = shops[vendor.vendor_id] = {"day": d, "sold": {}}
    return rec


def left(party, vendor, item):
    n = limit(vendor, item)
    if n is None:
        return None
    sid = getattr(item, "_sells_id", None) or getattr(item, "name", "")
    return max(0, n - int(_book(party, vendor)["sold"].get(sid, 0)))


def take(party, vendor, item, qty=1):
    if limit(vendor, item) is None:
        return
    sid = getattr(item, "_sells_id", None) or getattr(item, "name", "")
    sold = _book(party, vendor)["sold"]
    sold[sid] = int(sold.get(sid, 0)) + int(qty)


def tidy(party):
    """Drop books from other days (called on save, so the save never carries yesterday's)."""
    d = day()
    shops = getattr(party, "shops", None) or {}
    for vid in [k for k, rec in shops.items() if rec.get("day") != d]:
        shops.pop(vid, None)
    return shops


# ---------------------------------------------------------------------- prices
def price(vendor, item, base, party=None):
    """base, moved by the day's drift and by being the last one. Never under what the vendor pays back."""
    if untouched(vendor) or not base:
        return base
    sid = getattr(item, "_sells_id", None) or getattr(item, "name", "")
    f = _rng(vendor.vendor_id, sid, "price", day()).uniform(*DRIFT)
    if party is not None:
        n = left(party, vendor, item)
        if n == 1 and (limit(vendor, item) or 0) > 1:
            f *= DAY_TURN
    out = int(round(base * f))
    floor = int(getattr(item, "sell_price", 0) or 0) + 1
    return max(out, floor, 1)


def drift_word(vendor, item):
    """'cheap today' / 'dear today' when the drift is at its ends, else ''."""
    if untouched(vendor):
        return ""
    sid = getattr(item, "_sells_id", None) or getattr(item, "name", "")
    f = _rng(vendor.vendor_id, sid, "price", day()).uniform(*DRIFT)
    if f <= 0.95:
        return "cheap today"
    if f >= 1.06:
        return "dear today"
    return ""


# ---------------------------------------------------------------------- vendor uniques
#: how often a unique is on the shelf (Kyle: "1-2 per gear shop, ~1 in 4 days")
UNIQUE_CHANCE = 0.25
#: a unique costs this much more than a blue of its kind
UNIQUE_PRICE = 1.5
_QUALITY = ("Plain", "Simple", "Sturdy", "Well-Made", "Hardened", "Reinforced", "Superior", "Masterwork",
            "Battleworn", "Fine", "Heavy", "Crude", "Worn")
_UNIQ = None


def base_noun(name):
    """"Superior Blade of the Gladiator" -> "Blade"."""
    head = name.split(" of ")[0]
    ws = head.split()
    while ws and ws[0] in _QUALITY:
        ws = ws[1:]
    return " ".join(ws) or head


def make_unique_piece(loot_generator, spec):
    """The piece a unique describes, rolled from its own seed: the same stats every time."""
    state = random.getstate()
    random.seed(spec["seed"])
    try:
        return loot_generator.generate_item_for_class(spec["cls"], spec["level"], slot=spec["slot"], rarity="rare",
                                                      player_level=spec["level"], weapon_type=spec.get("weapon_type"))
    except Exception:                                   # noqa: BLE001
        return None
    finally:
        random.setstate(state)


def uniques_of(vendor):
    global _UNIQ
    if _UNIQ is None:
        try:
            _UNIQ = json.loads((ROOT / "data/items/shop_uniques.json").read_text(encoding="utf-8"))["uniques"]
        except (OSError, ValueError, KeyError):
            _UNIQ = {}
    return _UNIQ.get(getattr(vendor, "vendor_id", None), [])


def unique_in(vendor, spec, on_day=None):
    d = day() if on_day is None else on_day
    return _rng(vendor.vendor_id, spec["id"], "in", d).random() < UNIQUE_CHANCE


def uniques_today(vendor, loot_generator, on_day=None):
    d = day() if on_day is None else on_day
    out = []
    for spec in uniques_of(vendor):
        if not unique_in(vendor, spec, d):
            continue
        it = make_unique_piece(loot_generator, spec)
        if it is None:
            continue
        it.name = spec["name"]
        it.flavor_text = spec.get("flavor", "")
        it._sells_id = f"shopunique:{spec['id']}"
        it._shop_unique = True
        if getattr(it, "vendor_price", None):
            it.vendor_price = int(it.vendor_price * UNIQUE_PRICE)
        out.append(it)
    return out
