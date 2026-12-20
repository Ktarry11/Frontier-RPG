"""Your town's first steps (data/quests/town_intro.json; claude/unmapped_town_design.md, section 1).

Kyle's six beats, as four quests: the deed (claim your land at a capital's waystone; the tent goes up with it), room to
breathe (clear your first wild chunk), somewhere to work (build a workshop) and past the last map (raise the Unmapped
gate). The first settler is waiting when you arrive: Mabry Thistlewood, a trapper who's lived on this ground since
before it was there.

"town" objectives read the town's own state through town_done(), never a count of events, so nothing is missed if you
claimed the land before reading the letter or cleared it before taking the quest. QuestManager.refresh_town() moves a
quest to ready when its town objectives hold; the town calls it whenever something changes.
"""
from world.town.state import get_town
from world.town.town_map import TOWN_ZONE, to_map

#: the deed letter: a mail starter built in code (world/quest_mail.letter_for) and posted by world/town.deliver_deed
DEED_ROW = {
    "id": "town_deed",
    "quest_id": "town_the_deed",
    "sender": "T.",
    "subject": "A deed, and a place to put it",
    "item": {"id": "town_deed", "name": "A Deed of Claim",
             "description": "A plain deed on thick paper, naming a stretch of ground past the edge of every map. "
                            "It's yours.",
             "icon": "qi_letter"},
}

#: town goods each quest pays at turn-in (world/town/economy.py goods)
REWARDS = {
    "town_the_deed": {"town_timber": 40, "town_stone": 15, "town_cloth": 5, "town_iron": 5},
    "town_room_to_breathe": {"town_timber": 30, "town_stone": 10, "town_iron": 8},
    "town_somewhere_to_work": {"charted_fragment": 25},
    "town_past_the_last_map": {"charted_fragment": 15, "town_timber": 20},
}

#: Mabry stands just east of where your first tent goes up (world tiles)
MABRY_AT = (0, -2)


def mabry(state=None):
    """Mabry stands a little to the side of your waystone, wherever you've moved it (MABRY_AT is his spot beside it
    where the stone first stands)."""
    t = state or get_town()
    from world.town.state import WAYSTONE_AT
    sx, sy = t.waystone_at()
    wx, wy = sx + MABRY_AT[0] - WAYSTONE_AT[0], sy + MABRY_AT[1] - WAYSTONE_AT[1]
    from world.town.build import occupied
    taken = occupied(t)
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (-2, 1), (0, 2), (-3, 0)):
        from world.town.roads import is_water
        if t.is_open(wx + dx, wy + dy) and not is_water(t, wx + dx, wy + dy) and to_map(wx + dx, wy + dy) not in taken:
            wx, wy = wx + dx, wy + dy
            break
    x, y = to_map(wx, wy)
    return {"npc_id": "town_settler_mabry", "name": "Mabry Thistlewood", "zone": TOWN_ZONE, "x": x, "y": y,
            "race": "human", "gender": "male", "appearance_variant": 3, "facing": "down",
            "greeting": "Mabry pulls his pipe out of his mouth and nods. \"Morning. Ground's still here, so that's "
                        "something.\""}


def town_done(target):
    """True when the town's state satisfies a 'town' objective target. Always your own town, even while you're
    looking round a friend's."""
    from world.town.state import own_town
    t = own_town()
    if target == "founded":
        return t.founded
    if target == "cleared":
        from world.town.state import START_CHUNKS
        return len(t.chunks) > len(START_CHUNKS)
    if isinstance(target, str) and target.startswith("built:"):
        from world.town.works import status
        want = target.split(":", 1)[1]
        return any(r["item"] == want and status(r) == "done" for r in t.placed)
    return False


def on_turn_in(quest_id, player, party):
    """Hand over the quest's town goods."""
    goods = REWARDS.get(quest_id)
    if not goods or player is None:
        return
    from world.town.economy import Wallet
    Wallet(party, player).give(goods)


def refresh_quests():
    """Ask the quest manager to re-check every active quest's town objectives."""
    try:
        from world.quest_manager import get_quest_manager
        get_quest_manager().refresh_town()
    except Exception:          # noqa: BLE001
        pass
