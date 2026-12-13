"""What recruits say about the Unmapped (data/npcs/unmapped_lines.json, tools/unmapped_recruit_lines.py).

  first     the first time each recruit goes through the gate with you
  remember  at the start of a later run, about the deepest run you've had together (now and then)
  deep      when you clear a depth deeper than you've ever been
  wipe      when the Unmapped puts you out (it never counts toward walking out, world/bond_manager.on_wipe)

One recruit speaks at a time, through the usual banter bubble (world/bond_manager.say), so it never piles up.
"""
import json
import random
from pathlib import Path

PATH = Path(__file__).resolve().parents[2] / "data" / "npcs" / "unmapped_lines.json"
REMEMBER_CHANCE = 0.5
_LINES = None


def lines():
    global _LINES
    if _LINES is None:
        try:
            _LINES = json.loads(PATH.read_text(encoding="utf-8")).get("lines", {})
        except (OSError, ValueError):
            _LINES = {}
    return _LINES


def line(rid, key, **fill):
    t = (lines().get(rid) or {}).get(key, "")
    return t.format(**fill) if t and fill else t


def _here(party):
    out = []
    for m in (list(getattr(party, "members", []) or []) if party is not None else []):
        rid = getattr(m, "recruit_id", None)
        if rid and rid in lines():
            out.append(rid)
    return out


def _say(rid, text):
    if not text:
        return False
    try:
        from world.bond_manager import get_bond_manager
        get_bond_manager().say(rid, text)
        return True
    except Exception:                       # noqa: BLE001
        return False


def on_start(party, records, rng=random):
    """A run begins: someone new to it says what they make of it, or someone who's been deep with you remembers.
    Returns (rid, key) for whoever spoke, or None."""
    here = _here(party)
    if not here:
        return None
    heard = records.setdefault("heard_first", [])
    new = [r for r in here if r not in heard]
    if new:
        rid = rng.choice(new)
        heard.append(rid)
        return (rid, "first") if _say(rid, line(rid, "first")) else None
    withs = records.get("with", {})
    old = [r for r in here if int((withs.get(r) or {}).get("reached", 0)) >= 5]
    if old and rng.random() < REMEMBER_CHANCE:
        rid = rng.choice(old)
        return (rid, "remember") if _say(rid, line(rid, "remember", depth=withs[rid]["reached"])) else None
    return None


def on_deepest(party, rng=random):
    here = _here(party)
    if not here:
        return None
    rid = rng.choice(here)
    return (rid, "deep") if _say(rid, line(rid, "deep")) else None


def on_wipe(party, rng=random):
    here = _here(party)
    if not here:
        return None
    rid = rng.choice(here)
    return (rid, "wipe") if _say(rid, line(rid, "wipe")) else None
