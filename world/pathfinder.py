"""The Pathfinder's Lantern: carry it and the ground you can walk on lights up for two tiles round you.

Kyle, 27 Nov 2026: "a brand new item sold for about 1500g that, when you own it, it lights up any path within a 2x2
radius of you (to prevent you from needing to walk into every single wall to find hidden secrets)."

It lights every walkable tile within two tiles (a circle, 21 tiles), whatever it's drawn as, so a passage that's drawn
as rock or trees but can be walked (world/secrets.py) glows like the ground beside it. It shows nothing further away
and puts nothing on the map: you still have to walk past the wall to see it. Owned means anywhere the party keeps
things: a member's bags, what they're wearing, or the bank. Sold by Scout Windrider in Orgrimmar.
"""
import time

LANTERN_ID = "pathfinders_lantern"
RADIUS = 2
#: how often ownership is looked up again (a bank search every frame would be wasteful)
RECHECK_SECONDS = 1.0

_cache = {"at": -1e9, "owned": False}


def _party():
    try:
        from world.market.market import _LIVE
        return _LIVE.get("party")
    except Exception:
        return None


def _carried(party, player):
    """Everything the party has: gear bags, the consumables bag (a bought lantern lands there; Kyle, 2 Dec 2026: "the
    lattern from org doesnt work", because only the gear bags were looked in), worn gear, and the bank."""
    from world.collection import _all_items
    yield from _all_items(party, player)
    who = list(getattr(party, "members", None) or []) + list(getattr(party, "bench", None) or []) if party else []
    if player is not None and player not in who:
        who.append(player)
    for m in who:
        yield from (getattr(m, "consumables", None) or [])


def owns_lantern(player=None, party=None, now=None):
    now = time.monotonic() if now is None else now
    if party is None and now - _cache["at"] < RECHECK_SECONDS:
        return _cache["owned"]
    owned = any(getattr(it, "consumable_id", None) == LANTERN_ID or getattr(it, "item_id", None) == LANTERN_ID
                for it in _carried(party if party is not None else _party(), player))
    if party is None:
        _cache.update(at=now, owned=owned)
    return owned


_atlas = {"at": -1e9, "owned": False}
ATLAS_ID = "surveyors_atlas"


def owns_atlas(now=None):
    """The Surveyor's Atlas (a cartographer's, tools/build_market_rows.py): carried anywhere in the party, the world map
    counts each zone's secrets. Counts only, never places."""
    now = time.monotonic() if now is None else now
    if now - _atlas["at"] < RECHECK_SECONDS:
        return _atlas["owned"]
    owned = any(getattr(it, "consumable_id", None) == ATLAS_ID or getattr(it, "item_id", None) == ATLAS_ID
                for it in _carried(_party(), None))
    _atlas.update(at=now, owned=owned)
    return owned


def forget():
    """Look again next frame (after buying or selling one)."""
    _cache["at"] = -1e9
    _atlas["at"] = -1e9


def lit_tiles(tilemap, px, py, radius=RADIUS):
    """[(x, y, strength)] for every walkable tile within `radius` of (px, py); strength is 1 at your feet, less out
    toward the edge."""
    out = []
    r2 = radius * radius + 1          # a round circle: the 5 by 5 square without its four corners
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            d2 = dx * dx + dy * dy
            if d2 > r2:
                continue
            x, y = px + dx, py + dy
            if tilemap.is_walkable(x, y):
                out.append((x, y, 1.0 - 0.18 * (d2 ** 0.5)))
    return out
