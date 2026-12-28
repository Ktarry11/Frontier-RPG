"""Where a quest wants you, in a shape that the map can draw (Kyle, 27 Dec 2026: "anyway we can click the blue thing and it shows where the subzone is? im lazy").

    look_at(quest_manager, zone_manager, quest, objective) -> {"zone": the map to open, "names": the named places on it to light up, "doors": [(x, y)] ways in, "words": what the banner says} or None

It shows what the journal's blue line already says and no more: a named place, or the door of a cave. It never marks the thing itself, and a door that's a secret stays one.
"""
from world.quest import ObjectiveType


def _plain(s):
    return str(s or "").replace("_", " ").replace("'", "").strip().lower().removeprefix("the ")


def _name_of(zones, said):
    """The map's own name, from however the quest wrote it."""
    want = _plain(said)
    return next((n for n in zones if _plain(n) == want), None)


def _doors(zm, zone, to):
    """[(x, y)] of the doors on `zone`'s map that go to `to`, leaving out the ones that nobody's meant to be told about."""
    from world.secrets import get_secrets
    quiet = set(get_secrets().hidden_points(zone))
    pm = zm.portal_manager
    return [(x, y) for x, y in pm.get_portal_positions(zone) if (x, y) not in quiet and (pm.get_destination(zone, x, y) or (None,))[0] == to]


def _way_in(zm, inside, prefer=None):
    """(map, doors) for the way into a cave or a dungeon floor: from the floor that you're on if it opens off it, and else from the open air, however many floors
    up that is."""
    here, seen, now = getattr(zm.current_zone, "name", None), {inside}, [inside]
    while now:
        ups = [(up, doors) for to in now for up in zm.zones if up not in seen for doors in [_doors(zm, up, to)] if doors]
        for up, doors in sorted(ups, key=lambda u: (u[0] != here, u[0] != prefer, u[0])):
            if up == here or not getattr(zm.zones[up]["tilemap"], "is_cave", False):
                return up, doors
        now = [up for up, _d in ups]
        seen.update(now)
    return None


def _creatures(zones, zm, who, only):
    """{map: (names, doors)} for some creatures. `only` is the one zone that counts, if there is one."""
    from world.quest_locator import everywhere
    index, out = everywhere(), {}
    for creature in who:
        for kind, place, region, _rare in index.get(creature, []):
            at, inside = _name_of(zones, region), _name_of(zones, place)
            if only and not any(_plain(only) in _plain(x) for x in (place, region)):
                continue
            if kind == "subzone" and at:                            # a few tables are for the ground between the named places, and then it's only the map
                out.setdefault(at, (set(), set()))[0].update(s["name"] for s in zones[at]["tilemap"].subzones if place in (s["name"], s["table_key"]))
            elif kind == "open" and (at or inside):
                out.setdefault(at or inside, (set(), set()))
            elif inside:                                            # a cave or a dungeon: the way in, on whichever map it's on
                way = _way_in(zm, inside, at)
                if way:
                    out.setdefault(way[0], (set(), set()))[1].update(way[1])
    if only and not out:                                            # the zone it's written down for isn't one that they live in: show where they do
        return _creatures(zones, zm, who, None)
    return out


def _region_at(tilemap, x, y):
    hit = [s for s in tilemap.subzones if s["x"] <= x < s["x"] + s["w"] and s["y"] <= y < s["y"] + s["h"]]
    return min(hit, key=lambda s: s["w"] * s["h"])["name"] if hit else None


def _person(npc_id):
    from world.ambient_npc_manager import get_ambient_npc_manager
    from world.vendor_manager import get_vendor_manager
    return get_ambient_npc_manager().npcs.get(npc_id) or get_vendor_manager().get_vendor(npc_id)


def look_at(zm, quest, objective=None):
    zones, here = zm.zones, getattr(zm.current_zone, "name", None)
    found, words = {}, quest.title
    kind = objective.objective_type if objective is not None else None
    if kind in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
        found = _creatures(zones, zm, [objective.target, *(getattr(objective, "alt_targets", None) or [])], getattr(objective, "zone", None))
        words = objective.display_label()
    elif kind in (ObjectiveType.FETCH, ObjectiveType.GATHER):
        from world.quest_locator import item_sources
        found = _creatures(zones, zm, item_sources(str(objective.target)), None)
        words = objective.display_label()
    elif kind == ObjectiveType.FIGHT:
        from world.quest_fights import fights
        f = fights().get(str(objective.target), {})
        zone = _name_of(zones, f.get("zone"))
        if zone:
            at = f.get("at") or f.get("spot")
            name = _region_at(zones[zone]["tilemap"], *at[:2]) if at else None
            found, words = {zone: ({name} if name else set(), set())}, str(f.get("where") or quest.title)
    elif kind in (ObjectiveType.DELIVER, ObjectiveType.DIALOGUE, None):
        who = _person(quest.collector_npc_id)
        zone = _name_of(zones, getattr(who, "zone", None)) if who is not None else None
        if zone:
            name = _region_at(zones[zone]["tilemap"], who.x, who.y)
            found, words = {zone: ({name} if name else set(), {(who.x, who.y)})}, who.name
    elif kind == ObjectiveType.EXPLORE:
        zone = _name_of(zones, objective.target)
        if zone:
            found, words = {zone: (set(), set())}, quest.title
    if not found:
        return None
    # this map if it's here, else the one with the most to show, and a cave you'd have to find your way into is shown from outside
    zone = here if here in found else max(found, key=lambda z: (len(found[z][0]) + len(found[z][1]), z))
    names, doors = found[zone]
    if zones[zone]["tilemap"].width and getattr(zones[zone]["tilemap"], "is_cave", False) and zone != here:
        way = _way_in(zm, zone)
        if way:
            return {"zone": way[0], "names": set(), "doors": way[1], "words": f"{words}: {zone}"}
    where = ", ".join(sorted(names)[:3])
    return {"zone": zone, "names": names, "doors": sorted(doors), "words": f"{words}: {where or zone}"}
