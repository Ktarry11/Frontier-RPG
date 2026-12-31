"""Tracking (Survival; Kyle, 31 Dec 2026: "I like the tent ideas and tracking.").

Read the ground where you're standing and it says what lives here. Pick one, and you'll meet it a lot more often until you stop, leave the map, or pick something else: 3 times as often, and up to 6 at 300 skill. A rare one
goes from 6 fights in a hundred to 18. It only ever lists what's already met at random where you stand, so it can't point at anybody's secret, and a rare that you've never beaten is only "Something rare".
"""
TRADE = "first_aid"
RARE_AT = 75               # the skill it takes to follow a rare one
ON = {"name": None, "zone": None}


def skill(hero, party):
    from world.party_trades import doing
    who = doing(hero, party, TRADE)
    return int(who.profession_skills.get(TRADE, 0) or 0) if who.knows_profession(TRADE) else 0


def how_much(level):
    """How many times as often, at this skill."""
    return round(min(6.0, 3.0 + level / 100.0), 1)


def _where(zm):
    kind, sub = zm.get_location_context()
    zone = zm.current_zone
    return (getattr(zone, "region", None) if zm.is_in_cave() else zone.name), kind, sub


def here(zm):
    """[(creature, is it a rare one, have you beaten it)] for the ground you're on, commonest first and the rare ones last. Nothing in a town or a dungeon."""
    zone = zm.current_zone
    if zone is None or getattr(zone, "is_town", False) or zm.has_fixed_spawns():
        return []
    cm = zm.creature_manager
    place, kind, sub = _where(zm)
    if kind == "subzone" and cm.is_safe_subzone(place, sub):
        return []
    table = cm.get_encounter_table(place, kind, sub) or cm.get_encounter_table(place, "open_zone")
    wanted = set(zm.active_kill_targets() or ())
    out = []
    for name, weight in sorted(table.items(), key=lambda r: -r[1]):
        c = cm.creatures.get(name) or {}
        if c.get("quest_only") and name not in wanted:
            continue
        rare = bool(c.get("is_boss"))
        if rare and kind != "subzone" or not rare and weight <= 0:
            continue
        out.append((name, rare, not rare or beaten(name)))
    return [r for r in out if not r[1]] + [r for r in out if r[1]]


def beaten(name):
    try:
        from world.atlas import record
        return bool(record().has_killed(name, "normal"))
    except Exception:                                               # noqa: BLE001
        return False


def follow(name, zone_name):
    ON["name"], ON["zone"] = (None, None) if ON["name"] == name else (name, zone_name)
    return ON["name"]


def following(zone_name=None):
    """What you're tracking, or None. It stops when you leave the map."""
    if zone_name is not None and ON["zone"] not in (None, zone_name):
        ON["name"] = ON["zone"] = None
    return ON["name"]
