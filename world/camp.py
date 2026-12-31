"""Pitching a tent (Kyle, 31 Dec 2026: "tents to rest in", "I like the tent ideas").

A tent is made once and kept (tools/build_first_aid.py TENTS). Anywhere outdoors that isn't a town, you can pitch it: everybody with you is back to full health and mana, and anybody who's down gets up. Under 60 they
wake rested, the way they do in your own bed (world/town/house.py), and at 60 they get a little Stamina and Spirit for an hour. The better the tent, the better the night. Once every WAIT hours of the market clock,
which is 20 minutes of play. The tent stands beside you with its fire lit until you leave the map or break camp, and whoever's with you might get talking.

The first camp in each country teaches a little Survival, so it goes up by going places. What's kept: Character.camps = {"at": the clock, "places": [map names]}, on the hero.
"""
WAIT = 8.0                 # market hours: 150 seconds each (world/market/market.py)
HOUR = 3600.0
SKILL = 2                  # how much the first camp in a country teaches
RESTED = "survival_rested"

#: what's standing on the map now: {"zone", "x", "y", "picture"}, or None. It isn't saved: you packed it up when you left.
#: "table" is the party's feast or keg, the same way
HERE = {"camp": None, "table": None}


def clock():
    from world.daylight import _real
    return _real()


def _book(hero):
    if not isinstance(getattr(hero, "camps", None), dict):
        hero.camps = {"at": -99.0, "places": []}
    return hero.camps


def minutes_left(hero):
    left = _book(hero)["at"] + WAIT - clock()
    return 0 if left <= 0 or left > WAIT else max(1, int(round(left * 150 / 60)))


def peaceful(zm):
    """A map where nothing ever jumps you is a town (Orgrimmar isn't marked as one)."""
    here = zm.creature_manager.encounters.get(zm.current_zone.name) or {}
    return not zm.is_in_cave() and not (here.get("open_zone") or {}).get("creatures") and not any(s.get("creatures") for s in (here.get("subzones") or {}).values())


def why_not(hero, zm):
    """Why you can't camp here and now, or ""."""
    from world.unmapped import UNMAPPED_ZONE
    zone = getattr(zm, "current_zone", None)
    if zone is None or getattr(zone, "is_town", False) or getattr(zone, "is_player_town", False) or getattr(zone, "is_town_interior", False) or peaceful(zm):
        return "You can't camp in town. There's an inn."
    if getattr(zone, "is_cave", False) or zm.is_in_cave() or zone.name == UNMAPPED_ZONE:
        return "You can only camp outdoors."
    if zm.is_underwater():
        return "You can't pitch a tent underwater."
    kind, sub = zm.get_location_context()
    if kind == "subzone" and zm.creature_manager.is_safe_subzone(zone.name, sub):
        return "You can't camp in town. There's an inn."
    if not _spot(zone, zm.get_player_pos()):
        return "There's no room for a tent here."
    left = minutes_left(hero)
    return f"You've only just camped. You can do it again in {left} minute{'s' if left != 1 else ''}." if left else ""


def _spot(zone, at):
    """The middle of a clear bit of ground a few steps off, for a tent three tiles across. Above you or beside you, never in front."""
    from world.tiles import WATER_BASE_TILES
    px, py = int(at[0]), int(at[1])

    def clear(x, y):
        return zone.is_walkable(x, y) and zone.base_layer[y][x] not in WATER_BASE_TILES and not zone.get_interaction(x, y)
    for dx, dy in ((-3, -1), (3, -1), (0, -2), (-3, 0), (3, 0), (-2, -3), (2, -3), (-4, -2), (4, -2), (0, -4)):
        x, y = px + dx, py + dy
        if all(clear(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0)):
            return x, y
    return None


def pitch(tent, hero, party, zm):
    """Pitch it. (True, what happened) or (False, why not)."""
    no = why_not(hero, zm)
    if no:
        return False, no
    from config import get_exp_needed_for_level
    from world.town.house import NIGHT_REST, rest_cap
    good = float(tent.effect_value or 25)
    data = tent._data()
    zone = zm.current_zone
    who = [m for m in {id(m): m for m in [hero, *(getattr(party, "members", None) or []), *(getattr(party, "bench", None) or [])] if m is not None}.values()]
    rested, up = False, []
    for m in who:
        if not m.is_alive():
            up.append(m.name)
            m.current_health = 1
        if getattr(m, "level", 60) < 60:
            was = int(getattr(m, "rested_xp", 0) or 0)
            m.rested_xp = max(was, min(rest_cap(m), was + int(get_exp_needed_for_level(m.level) * NIGHT_REST * good / 100)))
            rested = rested or m.rested_xp > was
        else:
            from combat.status_effects import EffectType, StatusEffect
            n = int(good // 5)
            m.apply_status_effect(StatusEffect(RESTED, "Well Rested", EffectType.BUFF, 999, stat_mods={"stamina": n, "spirit": n}, source_name=tent.name, real_time_seconds=HOUR))
            m._recalculate_derived_stats()
        m.current_health = m.health                     # after the Stamina, so it's the whole of it
        if hasattr(m, "current_mana"):
            m.current_mana = getattr(m, "mana", 0)
    book = _book(hero)
    book["at"] = clock()
    x, y = _spot(zone, zm.get_player_pos())
    HERE["camp"] = {"zone": zone.name, "x": x, "y": y, "picture": data.get("picture")}
    said = [f"You pitch the {tent.name}, and everybody gets some rest."]
    if up:
        said.append(f"{' and '.join(up)} {'is' if len(up) == 1 else 'are'} back up.")
    if rested:
        said.append("You wake rested.")
    if zone.name not in book["places"]:
        book["places"].append(zone.name)
        from world.atlas import record
        record().bump("camps")
        said += _teach(hero, party)
    _talk(party)
    return True, " ".join(said)


def _teach(hero, party):
    from world.party_trades import gathering
    who = gathering(hero, party, "first_aid", learns=lambda m: m.profession_skills.get("first_aid", 0) < m.profession_cap("first_aid"))
    if not who.knows_profession("first_aid"):
        return []
    was = who.profession_skills.get("first_aid", 0)
    who.gain_profession_skill("first_aid", SKILL)
    now = who.profession_skills.get("first_aid", 0)
    return [f"It's your first camp here, and Survival goes up to {now}."] if now > was else []


def _talk(party):
    """They might get talking round the fire, no more often than at an inn (world/group_dynamics.on_inn_rest)."""
    try:
        from world.banter_manager import get_banter_manager
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        ids = [m.recruit_id for m in bm._members(party)]
        if ids and bm.rel.groups.on_inn_rest(ids):
            get_banter_manager().since_scene = 1e9
    except Exception:                                               # noqa: BLE001 - a quiet night's still a night
        pass


def lay(feast, zm):
    """A party feast's been eaten, or a keg tapped (tools/build_feasts.py): it stands beside you until you leave the map."""
    zone = getattr(zm, "current_zone", None)
    at = _spot(zone, zm.get_player_pos()) if zone is not None and getattr(feast, "party_feast", False) else None
    if at:
        HERE["table"] = {"zone": zone.name, "x": at[0], "y": at[1], "picture": feast._data().get("picture") or ("assets/props/town/fp_feast_table.png" if feast.consumable_type == "meal" else "assets/props/th_barrel_and_mug.png"),
                         "tall": 2.0 if feast.consumable_type == "meal" else 1.7}


def table(zone_name):
    t = HERE["table"]
    if t and t["zone"] != zone_name:
        HERE["table"] = t = None
    return t


def standing(zone_name):
    """The camp on this map, or None. Walk off the map and it's packed up."""
    c = HERE["camp"]
    if c and c["zone"] != zone_name:
        HERE["camp"] = c = None
    return c
