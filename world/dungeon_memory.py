"""What's dead stays dead until you walk out of the dungeon, and a hidden wing's way out doesn't make you miss the last boss.

Kyle, 27 Dec 2026: "also the mythic secondary area takes you out of the dungeon? i missed the final boss since the hidden wing was before the final boss"

THE MEMORY   Every map of a dungeon used to lay itself out fresh whenever you came through its door, so going up a floor (or into a wing and back) filled it again. Now the maps that you've been on
             this run are kept as you left them, until you're outside. A friend's group run did that already (coop/dungeon.py), and a raid keeps its week (world/raid.py).
THE WAY OUT  Past the last boss of a mythic wing or a hidden level there's a way straight out to the open world. If the dungeon's own last boss is still standing then it puts you back at the
             wing's door instead, with everything dead that you'd killed.
"""


def _signature():
    from world.travel_manager import get_travel_manager
    tm = get_travel_manager()
    return tuple(str(getattr(tm, k, None)) for k in ("mythic_run", "mythic_key", "heroic_run", "timewalk"))


def on_enter(zm):
    """Called when a map's spawns have been laid out: put back what this run left, or remember what's new."""
    if not zm.is_in_cave():
        zm.run_memory = None
        return False
    from world.unmapped import UNMAPPED_ZONE
    if zm.current_zone.name == UNMAPPED_ZONE:            # every depth of the Unmapped is the same map laid out again, and it's a new place each time
        zm.run_memory = None
        return False
    name, sig = zm.current_zone.name, _signature()
    mem = getattr(zm, "run_memory", None)
    if not mem or mem["sig"] != sig:
        mem = zm.run_memory = {"sig": sig, "maps": {}}
    kept = mem["maps"].get(name)
    if kept is not None:
        zm.cave_spawns.spawns = kept
        return True
    mem["maps"][name] = zm.cave_spawns.spawns
    return False


def killed(zm, boss):
    """Whether this boss has gone down since you came in."""
    mem = getattr(zm, "run_memory", None) or {"maps": {}}
    return any(sp.defeated and any(m[2] == boss for m in sp.members) for pts in mem["maps"].values() for sp in pts)


def _home(zm, zone):
    """(the dungeon, (its map, x, y) at the door that this wing or hidden level is entered by), or None."""
    from world.mythic import WING_ZONES
    run = WING_ZONES.get(zone)
    if run:
        from tools.handbuilt_mythic_wings import OUTSIDE
        where, _door, back = OUTSIDE[run]
        return run, (where, *back)
    from world.hidden_zones import registry
    from world.zone_classification import is_dungeon
    info = registry().get(zone) or {}
    parent = info.get("parent")
    if info.get("kind") != "layer" or not parent or not is_dungeon(parent):
        return None
    for x, y in zm.portal_manager.get_portal_positions(zone):
        to = zm.portal_manager.get_destination(zone, x, y)
        if to and to[0] == parent:
            return parent, tuple(to)
    return None


def onward(zm, zone, x, y, dest):
    """Where this portal really goes: `dest`, or back into the dungeon when it's a wing's way out and the dungeon isn't finished. -> (dest, what to say or None)"""
    if dest is None:
        return dest, None
    from world.hidden_zones import fast_exits
    if (zone, x, y) not in {(e[0], e[1], e[2]) for e in fast_exits()}:
        return dest, None
    home = _home(zm, zone)
    if home is None:
        return dest, None
    run, back = home
    from world.mythic import final_boss
    last = final_boss(run)
    if not last or killed(zm, last):
        return dest, None
    return back, f"You come back out by the door that you went in at. {last} is still here."
