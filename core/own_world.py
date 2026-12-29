"""WHAT ONE CHARACTER HAS FOUND ISN'T THE NEXT ONE'S (Kyle, 29 Dec 2026: "Ensure secrets and storied items are not shared").

The world's built once and lives as long as the game's running, and so do the lists of what's been found in it: the secrets, the opened chests, the scenes
that have been watched and the giants that have been beaten. Loading a save has always put them right. Making a new character didn't, so whoever was made
straight after somebody else had played began with all of that person's secrets found and their caches empty, and saved it as their own.
(The Storied finds were never in it: they're on the character, world/storied.py.)

    fresh(zone_manager)          a new character: nothing's been found by anybody
    put_chests_back(...)         every chest that the last game took off the map is back on it
    mend(data, others)           a save from before this was fixed: takes out what it was handed at birth. Once a save, and a save written since never needs it
"""


def _maps(zone_manager):
    return {n: (e["tilemap"] if isinstance(e, dict) else e) for n, e in zone_manager.zones.items()}


def put_chests_back(zone_manager):
    maps = _maps(zone_manager)
    for zone, x, y in list(zone_manager.chest_manager._looted):
        tm = maps.get(zone)
        if tm is not None and tm.get_tile(x, y, "interaction") is None:
            tm.set_tile(x, y, "chest", "interaction")
    return maps


def fresh(zone_manager):
    from world.cutscenes import get_cutscenes
    from world.roaming import get_roaming
    from world.secrets import get_secrets
    get_cutscenes().load_dict(None)
    get_roaming().load_dict(None)
    maps = None
    if zone_manager is not None:
        maps = put_chests_back(zone_manager)
        zone_manager.chest_manager.fresh()
        zone_manager.last_secret_found = None
    get_secrets().load_dict(None, maps)


# ------------------------------------------------------------------------------------------------ the saves that it's already happened to
def _who(data):
    c = data.get("character") or {}
    return c.get("name"), c.get("class"), c.get("race")


def _been(data):
    """Every zone this save says that its character has stood in. A start counts for everybody, since nobody walks into one."""
    from world.start_zones import START_ZONES
    travel, world = data.get("travel") or {}, data.get("world") or {}
    out = set(travel.get("visited_zones") or []) | {world.get("zone"), (travel.get("bind") or {}).get("zone")}
    starts = START_ZONES.values() if isinstance(START_ZONES, dict) else START_ZONES
    return out | {s.zone_name for s in starts}


def _parts(data):
    """(the secrets it's found, the chests it's opened)"""
    world = data.get("world") or {}
    return set((world.get("secrets") or {}).get("found") or []), {tuple(t) for t in (world.get("chests") or {}).get("looted") or []}


def _strangers(data, zone_of):
    """What it's found in places that it's never been to: nobody does that, so somebody else found it."""
    been, (found, looted) = _been(data), _parts(data)
    return {s for s in found if zone_of.get(s) is not None and zone_of[s] not in been}, {k for k in looted if k[0] not in been}


def needs_mending(data):
    world = data.get("world") or {}
    return bool(world) and not (world.get("secrets") or {}).get("own") and any(_parts(data))


def mend(data, others=()):
    """Changes `data`, a whole save, and gives back how many finds were somebody else's. `others` are the player's other saves.
    A character who was made straight after another one also has that one's chest seed, so two saves with one seed are a parent and a child. The child's the
    one that's found things in places it hasn't been, or the lower level if neither has: whatever they share, it was born with. If that's ever wrong
    then the worst of it is a secret that can be found twice."""
    if not needs_mending(data):
        return 0
    from world.secrets import get_secrets
    zone_of = {s["id"]: s["zone"] for s in get_secrets().secrets}
    world = data["world"]
    found, looted = _parts(data)
    not_mine, not_opened = _strangers(data, zone_of)
    odd = bool(not_mine or not_opened)
    seed, level = (world.get("chests") or {}).get("seed"), (data.get("character") or {}).get("level", 1)
    for o in others:
        if not o or _who(o) == _who(data) or seed is None or ((o.get("world") or {}).get("chests") or {}).get("seed") != seed:
            continue
        theirs = any(_strangers(o, zone_of))
        if odd > theirs or (odd == theirs and level < (o.get("character") or {}).get("level", 1)):
            f, l = _parts(o)
            not_mine |= found & f
            not_opened |= looted & l
    if not_mine or not_opened:
        world["secrets"]["found"] = sorted(found - not_mine)
        chests = world.get("chests") or {}
        gone = not_opened
        chests["looted"] = [t for t in chests.get("looted") or [] if tuple(t) not in gone]
        for k in ("wait", "opens"):
            chests[k] = [t for t in chests.get(k) or [] if tuple(t[:3]) not in gone]
        import random
        chests["seed"] = random.getrandbits(32)                     # and dice of its own from here on
    return len(not_mine) + len(not_opened)
