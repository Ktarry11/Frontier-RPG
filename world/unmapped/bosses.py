"""Who waits at the end of every depth (Kyle, 12 Dec 2026: "each floor ends In a boss. Not every floor needs original
bosses. They can be from anywhere").

Any boss in the game can be pulled out of its place and stood at the end of a depth: open-world bosses and rares,
dungeon and heroic bosses, quest fights' bosses and the Unmapped's own twenty originals. They're scaled to the party's
level (their kits follow, world/creature_manager.rescale_kit) and to the depth.

Left out:
  * a boss from a hidden place, until that character has beaten it where it lives (nothing leaks);
  * raid bosses, until the raids are built (they'd give the raid away);
  * a boss with no art, which couldn't be drawn.
The Unmapped's own originals (um_*) are always in the pool, and come a little more often than any one other boss.
"""
import json
import os
import random
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORIGINAL_WEIGHT = 3


@lru_cache(maxsize=1)
def _creatures():
    return json.loads((ROOT / "data" / "creatures" / "creatures.json").read_text(encoding="utf-8"))["creatures"]


def _has_art(name):
    try:
        from creature_sprites import sprite_file, sprite_path
        sid = sprite_file(name, (_creatures().get(name) or {}).get("template"))
        return bool(sid) and os.path.exists(str(sprite_path(sid)))
    except Exception:                       # noqa: BLE001
        return True


@lru_cache(maxsize=1)
def candidates():
    """Every boss that could ever stand at the end of a depth: [(name, is_hidden, is_original)]."""
    from world.hidden_zones import creature_kinds
    hidden = creature_kinds()
    out = []
    for name, c in _creatures().items():
        if not c.get("is_boss") or c.get("raid_boss") or not _has_art(name):
            continue
        out.append((name, name in hidden, name.startswith("um_") or c.get("unmapped_original", False)))
    return out


def beaten(name):
    try:
        from world.atlas import record
        r = record()
        return r.has_killed(name, "normal") or r.has_killed(name, "heroic")
    except Exception:                       # noqa: BLE001
        return False


def pool(depth=None):
    """[(name, weight)] for a run right now. From depth 200 down the originals outnumber the world's bosses
    (world/unmapped/weird.original_share): their weight is set so they make up that share of the pool."""
    rows = [(name, original) for name, hidden, original in candidates() if not (hidden and not beaten(name))]
    weight = ORIGINAL_WEIGHT
    if depth is not None:
        from world.unmapped.weird import original_share
        share = original_share(depth)
        n_orig = sum(1 for _n, o in rows if o)
        n_world = len(rows) - n_orig
        if share and n_orig and n_world:
            weight = max(ORIGINAL_WEIGHT, share * n_world / ((1 - share) * n_orig))
    return [(name, weight if original else 1) for name, original in rows]


def pick(rng=random, avoid=(), depth=None):
    p = [(n, w) for n, w in pool(depth) if n not in avoid]
    if not p:
        return None
    names, weights = zip(*p)
    return rng.choices(names, weights=weights, k=1)[0]


def native_level(name):
    c = _creatures().get(name) or {}
    lo, hi = (c.get("level_range") or [1, 1])[:2]
    return int(c.get("kit_level") or round((lo + hi) / 2))


def display(name):
    """A boss's name as the doors show it."""
    return name
