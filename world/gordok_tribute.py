"""The Gordok's tribute: beat their king on a heroic run with his guards still standing, and the ogres pay you for it.

Kyle, 21 Dec 2026, on Dire Maul's tribute run: "Yes, but heroic only". It counts the five guards of the Gordok Commons
still alive when King Gordok falls (world/cave_spawns). Nothing marks them off for you: you see them, and you go round.

  1 or 2 standing   Frontier Marks for each
  3 or 4            and a piece the king's court gives nobody else
  all five          and a piece from the king's own chair-side, an epic

Data: data/items/gordok_tribute.json (tools/build_gordok_tribute.py).
"""
import json
import random
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "items" / "gordok_tribute.json"
_DATA = None
KING, HALL = "King Gordok", "Dire Maul: The Gordok Commons"
GUARDS = ("Guard Mol'dar", "Stomper Kreeg", "Guard Fengus", "Guard Slip'kik", "Captain Kromcrush")
MARKS_EACH = 2


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            _DATA = {"items": {}, "court": [], "crown": []}
    return _DATA


def standing(zm=None):
    """The king's guards still alive in the hall the party is in."""
    if zm is None:
        from world import zone_manager
        zm = getattr(zone_manager, "LIVE", None)
    if zm is None or getattr(getattr(zm, "current_zone", None), "name", None) != HALL:
        return []
    alive = {n for sp in zm.cave_spawns.spawns if not sp.defeated for (_x, _y, n, _l) in sp.members}
    return [g for g in GUARDS if g in alive]


def pay(alive, rng=random):
    """(marks, [items], the line for the log) for this many guards left standing."""
    from world.vendor_stock import make_unique
    n = len(alive)
    if not n:
        return 0, [], ""
    picks = []
    if n >= 3:
        picks.append(rng.choice(data()["court"]))
    if n >= len(GUARDS):
        picks.append(rng.choice(data()["crown"]))
    items = [i for i in (make_unique(p) for p in picks) if i is not None]
    if n >= len(GUARDS):
        line = "The king's down, and all five of his guards are still on their feet. The Gordok cheer until dust falls off the ceiling. You're king now, they've decided, and kings get presents."
    elif n >= 3:
        line = f"{n} of the king's guards never had to fight you, and they're delighted about it. They've brought tribute."
    else:
        who = " and ".join(alive)
        line = f"{who} never had to fight you. {'They bring' if n > 1 else 'He brings'} you something for the king's chair."
    return n * MARKS_EACH, items, line


def note(alive):
    """The achievements' counts (world/achievements.py)."""
    from world.atlas import record
    if len(alive) >= 3:
        record().bump("gordok_tribute")
    if len(alive) >= len(GUARDS):
        record().bump("gordok_tribute_all")
