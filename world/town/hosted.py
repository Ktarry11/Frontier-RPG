"""Parties your settlers throw themselves (Kyle, 12 Dec 2026: "Settler-led parties. A first year in town, someone
becoming Sworn: settlers throw the party themselves, with their own lines", and "needs to be exceptional writing!").

Two reasons a settler throws a party:
  * YEAR: a market year (seasons.LENGTH x 4 days) after they moved in;
  * SWORN: the first time they're Sworn to you while living in town.

The party is the town's party evening (world/town/festival.py: everybody round the waystone from FROM, gifts by mail),
with a host. The host gives their own toast when the party starts (data/town/settlers.json 'party_year' and
'party_sworn', written for each settler from their own story), and the guests talk about them in the lines of
data/town/parties.json. The toast also comes as the letter in the party's parcel, so it can be read again.

Only a settler whose toast is written throws one, so a settler without lines yet simply doesn't. One party at a time:
a rank-up party or a festival evening always comes first, and the next host waits for a free evening.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PARTIES = ROOT / "data" / "town" / "parties.json"
KINDS = ("sworn", "year")          # a Sworn party first, when both are due


def year_hours():
    from world.town.seasons import LENGTH
    return LENGTH * 4 * 24.0


_GUESTS = None


def guest_lines(kind):
    global _GUESTS
    if _GUESTS is None:
        try:
            _GUESTS = json.loads(PARTIES.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _GUESTS = {}
    return list((_GUESTS.get(kind) or []))


def toast(rid, kind):
    """The host's toast for this kind of party, or None if it isn't written yet."""
    from world.town.settlers import lines
    return (lines().get(rid) or {}).get(f"party_{kind}")


def _sworn(rid):
    try:
        from world.bond_manager import get_bond_manager
        b = get_bond_manager().get(rid)
        return b is not None and int(getattr(b, "stage", 0)) >= 4
    except Exception:          # noqa: BLE001
        return False


def due(clock, state=None):
    """(rid, kind) of the next settler due a party, or None."""
    from world.town.state import get_town
    t = state or get_town()
    for kind in KINDS:
        for rid, rec in sorted(t.settlers.items(), key=lambda kv: kv[1].get("since", 0)):
            if rec.get(f"partied_{kind}") or not toast(rid, kind):
                continue
            if kind == "year" and float(clock) - float(rec.get("since", clock)) < year_hours():
                continue
            if kind == "sworn" and not _sworn(rid):
                continue
            return rid, kind
    return None


def plan(clock, state=None):
    """If the town's evening is free and a settler is due a party, give them it (festival.schedule sets the day and
    says so). Returns (rid, kind) when one was planned."""
    from world.town.state import get_town
    t = state or get_town()
    if not t.founded or t.festival:
        return None
    got = due(clock, t)
    if not got:
        return None
    rid, kind = got
    t.settlers[rid][f"partied_{kind}"] = True
    t.festival = {"host": rid, "kind": kind, "day": None}
    return got


def news(rid, kind, when, state=None):
    from world.bond_manager import get_bond_manager
    from world.town.state import get_town
    t = state or get_town()
    who = get_bond_manager().name_of(rid) or "One of your settlers"
    first = who.split()[0]
    if kind == "year":
        return (f"It's a year since {first} moved into {t.name}, and they're throwing a party {when}. Everyone's "
                f"invited round the waystone from the early evening, and {first} has asked for you by name.")
    return (f"{first} is throwing a party {when}, round the waystone, because they're Sworn to you now. They'd like "
            f"you there, and they've said so to everybody twice.")


def letter_subject(rid, kind):
    from world.bond_manager import get_bond_manager
    first = (get_bond_manager().name_of(rid) or "Your settler").split()[0]
    return f"{first}'s party" if kind == "sworn" else f"A year in town, from {first}"
