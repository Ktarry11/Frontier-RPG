"""The world buff: every week something pays more experience, for everybody (Kyle, 27 Dec 2026: "rotating weekly bonuses. Like every week it cycles through something like '200%
more exp from crafting' or '50% more exp from quests' ... so something like a world buff").

The week is the callboard's (world/callboard.week), so it turns with the raids and the commendations, and they come round in this order.

    now() -> the row that's on           pct(source) -> how much more that source pays, in percent
Only for somebody who's prestiged (Kyle, the same evening: "these ONLY appear after the first prestige"): `on`.
SOURCES  craft (world/challenges.craft_xp)   quest (Quest.get_exp_reward)   open, dungeon, unmapped (`where`, asked by CombatEngine._calculate_exp_reward; a cleared depth too)
"""
WEEKS = (
    {"id": "tales", "name": "The Storytellers' Week", "source": "quest", "pct": 50, "text": "Quests give 50% more experience.", "icon": "ui/spellbook", "word": "Quests"},
    {"id": "hunt", "name": "The Hunters' Week", "source": "open", "pct": 50, "text": "Monsters in the open world give 50% more experience.", "icon": "coa/target_acquired", "word": "Hunting"},
    {"id": "makers", "name": "The Makers' Week", "source": "craft", "pct": 200, "text": "Crafting and gathering give 200% more experience.", "icon": "talents/paladin_protection_improved_hammer_of_justice", "word": "Crafting"},
    {"id": "delvers", "name": "The Delvers' Week", "source": "dungeon", "pct": 25, "text": "Monsters in dungeons give 25% more experience.", "icon": "quest_items/raid_key_underforge", "word": "Dungeons"},
    {"id": "strange", "name": "The Week of Strange Maps", "source": "unmapped", "pct": 50, "text": "Monsters and cleared depths in the Unmapped give 50% more experience.", "icon": "consumables/device_compass", "word": "Unmapped"},
)


def now(week=None):
    if week is None:
        try:
            from world.callboard import week as _week
            week = _week()
        except Exception:                                           # noqa: BLE001 - nobody's playing yet
            week = 0
    return WEEKS[int(week) % len(WEEKS)]


def on(party=None):
    """Whether they get it at all: once the player's prestiged."""
    if party is None:
        from world.player_difficulty import _PARTY as party
    return int(getattr(getattr(party, "player", None), "prestige_level", 0) or 0) > 0


def after():
    """Next week's."""
    return WEEKS[(WEEKS.index(now()) + 1) % len(WEEKS)]


def days_left():
    from world.callboard import WEEK_DAYS, day
    return WEEK_DAYS - day() % WEEK_DAYS


def pct(source):
    w = now()
    if not on():
        return 0
    return w["pct"] if source is not None and w["source"] == source else 0


def times(source):
    return 1 + pct(source) / 100.0


def where(monster):
    """Which of open, dungeon and unmapped a fight counts as, or None (a raid pays nobody experience by the week)."""
    if getattr(monster, "_unmapped", False) or _in_the_unmapped():
        return "unmapped"
    from world.player_difficulty import category
    return {"open": "open", "dungeon": "dungeon"}.get(category(monster))


def _in_the_unmapped():
    try:
        from world.unmapped import run
        return run.current() is not None
    except Exception:                                               # noqa: BLE001
        return False


def fresh(party):
    """The week's line, once, when it turns: a name and what it does. None when they've been told."""
    w, had = now(), getattr(party, "buff_week", None)
    if not on(party):
        return None
    if had == w["id"]:
        return None
    party.buff_week = w["id"]
    return f"{w['name']}. {w['text']}"
