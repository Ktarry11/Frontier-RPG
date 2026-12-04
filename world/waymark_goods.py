"""Waymark goods: what the Callboard Quartermasters' shelf sells beyond the Collection (Kyle, 3 Dec 2026).

Kyle: "it'll be mostly crafting recipes, I'd like heirloom gear too. Even cosmetics or mounts. Craftsman codex as well
(an alternative to paying gold from merchanttusk). It should take time to buy things, logically. ... Maybe items to
speed up friendship of recruits? Single use items etc....nothing game breaking but pure quality of life if anything."
And: "The things with callboard marks will never be on AH."

THE RECRUIT ITEMS (single use, from the bags):
  Shared Feast       every recruit in the party gains about a dungeon run and a half of trust;
  Bundle of Letters  every recruit in the party gains about four dungeon runs of trust, once a market week each;
  Story by the Fire  the party's next rest always ends in a group talk (GroupDynamics.on_rest).
None of them can move a recruit past a stage the bond system holds back (Sworn still needs their own quest), and none
touches arcs or the five's story: they only shorten the road to the same places.

THE CODEX: a Craftsman Codex bought with Waymarks is read on the spot, like Tusk's, and counts on the same ladder
(world/craftsman_codex.owned): whichever counter you buy from, the next one costs the next step.

BOUND: is_waymark_good() tells world/market/goods.can_trade that anything on a Waymark shelf can't be auctioned or
mailed, whatever kind of thing it is.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
#: raw trust before the recruit's own warmth and TRUST_RATE: a feast is about a dungeon run and a half (GAIN dungeon 8),
#: letters about four, once a market week each. Acquaintance is 40, Friend 230 (bond_manager.THRESHOLDS).
FEAST_TRUST = 12
LETTERS_TRUST = 30
LETTERS_EVERY_DAYS = 7
#: Waymarks for the next Craftsman Codex, by how many the character has read (Tusk's gold ladder, 100 to 500, at the
#: Waymark pace: about a week of dailies for the first, up to two for the last)
CODEX_WAYMARKS = (500, 750, 1000, 1250)
CODEX_WAYMARKS_CAP = 1500
CODEX_ID = "craftsman_codex_waymark"


def _bonds():
    from world.bond_manager import get_bond_manager
    bm = get_bond_manager()
    party = bm.party or getattr(bm, "_seen_party", None)
    return bm, party


def use_recruit_item(kind):
    """-> (used, message). Nothing is spent when there's nobody to give it to."""
    bm, party = _bonds()
    here = bm._in(party) if party is not None else []
    if not here:
        return False, "There's nobody in the party to share it with."
    if kind == "recruit_feast":
        for b in here:
            bm._trust(b, FEAST_TRUST)
            bm._mood(b, 1)
        return True, "Everyone eats together. The party's closer for it."
    if kind == "recruit_letters":
        from world.callboard import day
        today = day()
        seen = getattr(bm, "letters_day", None)
        if seen is None:
            seen = bm.letters_day = {}
        got = [b for b in here if today - seen.get(b.rid, -10 ** 6) >= LETTERS_EVERY_DAYS]
        if not got:
            return False, "Everyone with you has had letters this week already."
        for b in got:
            bm._trust(b, LETTERS_TRUST)
            seen[b.rid] = today
        names = ", ".join(bm.name_of(b.rid) for b in got)
        return True, f"Letters for {names}. They read them twice, and keep them."
    if kind == "recruit_story":
        bm.rel.groups.force_rest_scene = True
        return True, "You read a tall tale aloud. Tonight's rest will run long."
    return False, "Nothing happens."


def codex_price(character):
    """Waymarks for the next codex, or None when every primary trade already has a slot."""
    from world import craftsman_codex, profession_manager as pm
    if pm.max_primary(character) >= pm.primary_total():
        return None
    n = craftsman_codex.owned(character)
    return CODEX_WAYMARKS[n] if n < len(CODEX_WAYMARKS) else CODEX_WAYMARKS_CAP


def read_codex(character):
    from world import craftsman_codex, profession_manager as pm
    character.codices = craftsman_codex.owned(character) + 1
    return f"You read the {craftsman_codex.NAME}. You can now know {pm.max_primary(character)} professions."


_IDS = None


def waymark_ids():
    """Ids that exist ONLY on a Waymark shelf: the Collection's unlocks and the Waymark goods above. (Recipe scrolls
    also drop from rare creatures and upgrade kits are crafted, so those are bound per copy instead: Item.waymark_bound,
    set when one is bought with Waymarks.)"""
    global _IDS
    if _IDS is None:
        out = set()
        try:
            doc = json.loads((ROOT / "data/consumables/consumable_types.json").read_text(encoding="utf-8"))
            out.update(c["consumable_id"] for c in doc.get("waymark_goods", []))
        except (OSError, ValueError):
            pass
        _IDS = out
    return _IDS


def is_waymark_good(obj):
    if getattr(obj, "waymark_bound", False):
        return True
    if getattr(obj, "collection_id", None):
        return True                       # a Collection unlock is the account's, wherever it came from
    return getattr(obj, "consumable_id", None) in waymark_ids()
