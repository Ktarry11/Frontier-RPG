"""Every innkeeper sells food and water (Kyle, 31 Dec 2026, from a friend who couldn't find any: "All innkeepers should sell food and water! Always within level band
and big cities selling from 1 to 60").

51 of the 130 innkeepers, Razor Hill's and Orgrimmar's among them, had no shop at all, and the rest had whatever their town's builder gave them. Now it's one rule, worked
out from the levels of the place they're in, so a new innkeeper has it without anybody writing a shelf:

    shelf(npc)      the food and drink they sell
    shop_of(npc)    the shop to open for an innkeeper who isn't a vendor
"""
import json
from functools import lru_cache
from pathlib import Path

from world.training_manager import CAPITALS

ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def _larder():
    """{id: (kind, level)} of everything plain that an inn can sell: the food and water you sit down with, and the meals that make you stronger."""
    d = json.loads((ROOT / "data/consumables/consumable_types.json").read_text(encoding="utf-8"))
    out = {}
    for kind in ("meals", "food", "drinks"):
        for c in d.get(kind, []):
            if (c.get("vendor_price") or 0) > 0 and c["consumable_id"] != "meal_house_jerky":
                out[c["consumable_id"]] = (kind, c.get("required_level") or 1)
    return out


def is_innkeeper(npc):
    from world.travel_manager import travel_data
    who = getattr(npc, "vendor_id", None) or getattr(npc, "npc_id", None)
    return "inn" in travel_data()["services"].get(who, ())


def levels(npc):
    """(low, high) of the place they're in; a big city is for everybody."""
    from world.zone_keys import zone_key
    zone = getattr(npc, "zone", "") or ""
    if zone_key(zone) in CAPITALS:
        return 1, 60
    from entities.epic_drops import zone_band
    band = zone_band(zone)
    if band:
        return band
    at = getattr(npc, "gear_level", None) or 1
    return max(1, at - 4), at + 4


@lru_cache(maxsize=None)
def _for(low, high):
    out = []
    for kind in ("meals", "drinks", "food"):
        mine = sorted((lv, cid) for cid, (k, lv) in _larder().items() if k == kind)
        under = [lv for lv, _c in mine if lv <= low]
        first = under[-1] if under else mine[0][0]                # the best that somebody at the bottom of the band can eat
        out += [cid for lv, cid in mine if first <= lv <= max(high, first)]
    return tuple(out)


def shelf(npc):
    return list(_for(*levels(npc)))


def stocked(npc, sells):
    """A vendor's own list with the inn's food and water on it: theirs first, and nothing plain that's for some other level."""
    want = shelf(npc)
    keep = [s for s in sells if s not in _larder()]
    return want + keep


def shop_of(npc):
    """The shop to open for an innkeeper who isn't a vendor (data/npcs/ambient_npcs.json): their own name and face, and the inn's shelf."""
    from world.vendor_manager import VendorNPC
    shop = getattr(npc, "_inn_shop", None)
    if shop is None:
        shop = VendorNPC(npc.npc_id, npc.name, npc.zone, npc.x, npc.y, getattr(npc, "tile_sprite", "npc"), shelf(npc), True, getattr(npc, "faction", "neutral") or "neutral",
                         gear_level=levels(npc)[1], sells_gear=False, race=getattr(npc, "race", None), gender=getattr(npc, "gender", "male"),
                         appearance_variant=getattr(npc, "appearance_variant", 0), facing=getattr(npc, "facing", "down"), greeting=getattr(npc, "greeting", ""))
        shop.shop_type = "innkeeper"
        for k, v in (("tabs", None), ("tab_by_id", None), ("lines", None), ("line_by_id", {}), ("shelf", None), ("barter", None), ("creature_sprite", None), ("price_mult", 1.0), ("route", []), ("hidden", False),
                     ("appears_after", []), ("gone_after", [])):
            setattr(shop, k, v)
        npc._inn_shop = shop
    return shop
