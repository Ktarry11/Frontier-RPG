"""Speed runs (co-op #26, claude/coop_design.md).

Kyle, 20 Dec 2026: time dungeon clears, raids and the Unmapped's checkpoints; the clock is real time; solo and group
times are kept apart; and you compare with all your friends (the Leaderboard's Speed runs view, coop/profile "speed").

THE CLOCK is play time: it runs in every screen but the menus that pause the game (core/game_state.update, the same
rule as the market clock), fights and talks included, and it stops while the game's closed.

A DUNGEON CLEAR starts when you walk in through its entrance from outside and ends when the last of its bosses goes
down, in any order (world/atlas.bosses_for, so a heroic clear takes its heroic-only bosses too). Leaving the dungeon,
for any reason, calls the attempt off. Normal, heroic and timewalking are timed apart.

A RAID is the same from its first map to its last boss down, but only from a fresh week (no boss down yet this
lockout), since a raid's kills stay dead until the reset.

THE UNMAPPED: the fastest five depths (any checkpoint to the next, from the gate or a checkpoint), and the time to
reach depths 25, 50 and 100 in a run that started at depth 1. Each track (levelling and 60) is timed apart.

SOLO OR GROUP: a time is a group time if a co-op group mate was in the same dungeon, raid or run with you at any
point in it.

Saved with the character (core/save_system world state "speedruns").
"""
import time

#: the Unmapped's milestones, from depth 1
MILESTONES = (25, 50, 100)

_STATE = {"bests": {}, "attempt": None}
_NOTICES = []


def reset():
    _STATE["bests"] = {}
    _STATE["attempt"] = None
    del _NOTICES[:]


def to_dict():
    return {"bests": {k: dict(v) for k, v in _STATE["bests"].items()}}


def load_dict(d):
    reset()
    for k, v in ((d or {}).get("bests") or {}).items():
        if isinstance(v, dict):
            _STATE["bests"][str(k)] = {m: float(t) for m, t in v.items() if m in ("solo", "group") and _num(t)}


def _num(t):
    try:
        return float(t) > 0
    except (TypeError, ValueError):
        return False


def bests():
    """{key: {"solo": seconds, "group": seconds}}"""
    return _STATE["bests"]


def attempt():
    return _STATE["attempt"]


def pop_notice():
    """A line to show once (the overworld picks them up)."""
    return _NOTICES.pop(0) if _NOTICES else None


# ---------------------------------------------------------------------- names and times in words
def clock(seconds):
    s = int(round(float(seconds)))
    h, rest = divmod(s, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def label(key):
    """A key in words: "Ragefire Chasm (heroic)", "The Unmapped to depth 25 (levelling)"."""
    kind, _, rest = key.partition("|")
    if kind == "dungeon":
        run, _, diff = rest.rpartition("|")
        try:
            from world.atlas import display_name, catalogue, record
            d = next((d for d in catalogue() if d["run"] == run), None)
            rec = record()
            if d is not None and d["hidden"] and run not in rec.discovered and \
                    not any(p in rec.discovered for p in d["parts"]):
                run = "A hidden dungeon"       # a friend's time doesn't give away one you haven't found
            else:
                run = display_name(run)
        except Exception:                      # noqa: BLE001
            pass
        return run if diff == "normal" else f"{run} ({diff})"
    if kind == "raid":
        try:
            from world.raid import get
            return (get(rest) or {}).get("name") or rest
        except Exception:                      # noqa: BLE001
            return rest
    if kind == "unmapped":
        what, _, track = rest.partition("|")
        track = "level 60" if track == "60" else "levelling"
        if what == "five":
            return f"Five depths of the Unmapped ({track})"
        return f"The Unmapped to depth {what} ({track})"
    return key


def _record(key, seconds, group, notice=True):
    """Note a finished time. Returns the line to show (and queues it for the overworld unless notice is False)."""
    slot = "group" if group else "solo"
    rec = _STATE["bests"].setdefault(key, {})
    old = rec.get(slot)
    new = old is None or seconds < old
    if new:
        rec[slot] = round(float(seconds), 1)
    line = f"{label(key)} in {clock(seconds)}{' with your group' if group else ''}."
    if new and old is not None:
        line += f" That's your best, by {clock(old - seconds)}."
    elif new:
        line += " That's your first time on the board."
    else:
        line += f" Your best is {clock(old)}."
    if notice:
        _NOTICES.append(line)
    if new:
        try:                                   # your group hears about a new best (coop/speedruns.py)
            from coop.speedruns import tell
            tell(key, seconds, group)
        except Exception:                      # noqa: BLE001
            pass
    return line


# ---------------------------------------------------------------------- the clock
def tick(dt):
    """Play time passing (only while the game isn't paused)."""
    a = _STATE["attempt"]
    if a is not None:
        a["t"] += dt
        if not a["group"] and _mate_in(a["parts"]):
            a["group"] = True
    try:
        from world.unmapped.run import current
        run = current()
    except Exception:                          # noqa: BLE001
        run = None
    if run is not None:
        run.speed_clock = getattr(run, "speed_clock", 0.0) + dt
        if not getattr(run, "speed_group", False) and _run_with_mates(run):
            run.speed_group = True


def _run_with_mates(run):
    """A co-op group is in this Unmapped run: we follow a friend's, or a friend is in ours."""
    if getattr(run, "following", False):
        return True
    try:
        from coop.unmapped import get_group_runs
        gr = get_group_runs()
        return bool(gr is not None and gr.leading() and gr.mates_in_run())
    except Exception:                          # noqa: BLE001
        return False


def _mate_in(parts):
    try:
        from coop.group import get_groups
        g = get_groups()
        if not g.co.connected or not g.mine():
            return False
        return any(p.zone in parts for p in g.mates())
    except Exception:                          # noqa: BLE001
        return False


# ---------------------------------------------------------------------- dungeons and raids
def _run_parts(zone):
    """(kind, id, parts in order) for a zone inside a dungeon or a raid, else None."""
    try:
        from world.raid import raid_of_zone, get
        rid = raid_of_zone(zone)
        if rid:
            return "raid", rid, list((get(rid) or {}).get("maps") or [])
    except Exception:                          # noqa: BLE001
        pass
    try:
        from world.atlas import run_of_zone, catalogue
        run = run_of_zone(zone)
        if run:
            d = next((d for d in catalogue() if d["run"] == run), None)
            if d:
                return "dungeon", run, list(d["parts"])
    except Exception:                          # noqa: BLE001
        pass
    return None


def on_zone(zone, from_zone=None):
    """You've arrived somewhere: start an attempt at an entrance from outside, call one off when you leave."""
    a = _STATE["attempt"]
    if a is not None and zone not in a["parts"]:
        _STATE["attempt"] = None
        a = None
    if a is not None:
        return
    got = _run_parts(zone)
    if got is None:
        return
    kind, rid, parts = got
    if not parts or zone != parts[0] or (from_zone in parts):
        return
    if kind == "raid":
        try:
            from world.raid import bosses_down
            if bosses_down(rid):
                return                       # a raid's speed run starts from a fresh week
        except Exception:                    # noqa: BLE001
            return
    _STATE["attempt"] = {"kind": kind, "id": rid, "parts": parts, "t": 0.0, "group": _mate_in(parts),
                         "started": time.time()}


def on_boss_killed(boss, heroic=False):
    """A boss went down (combat/combat_engine's victory). The clear's done once every boss of it has gone down in
    this attempt, in any order. Returns the line to show, or None."""
    a = _STATE["attempt"]
    if a is None:
        return None
    a.setdefault("killed", [])
    if boss not in a["killed"]:
        a["killed"].append(boss)
    if a["kind"] == "raid":
        from world.raid import get
        need = list((get(a["id"]) or {}).get("bosses") or [])
        key = f"raid|{a['id']}"
    else:
        from world.atlas import bosses_for, catalogue
        diff = "mythic" if heroic == "mythic" else "heroic" if heroic else "normal"
        d = next((d for d in catalogue() if d["run"] == a["id"]), None)
        need = bosses_for(d, diff)
        try:
            from world.timewalking import active as _tw
            if _tw():
                diff = "timewalking"
        except Exception:                    # noqa: BLE001
            pass
        key = f"dungeon|{a['id']}|{diff}"
    if not need or boss not in need or not set(need) <= set(a["killed"]):
        return None
    _STATE["attempt"] = None
    return _record(key, a["t"], a["group"] or _mate_in(a["parts"]))


# ---------------------------------------------------------------------- the Unmapped
def on_unmapped_depth(run):
    """A depth was cleared (world/unmapped/run.Run.clear): a checkpoint closes a five-depth stretch, and a milestone
    closes a run's time to it."""
    from world.unmapped.run import CHECKPOINT
    t = float(getattr(run, "speed_clock", 0.0) or 0.0)
    group = bool(getattr(run, "speed_group", False))
    said = []
    if run.depth % CHECKPOINT == 0:
        # five depths, checkpoint to checkpoint; a run from depth 1 starts its first stretch at the gate, and a run
        # started at a checkpoint replays that depth first, so its first stretch starts once that's cleared
        since = getattr(run, "speed_mark", 0.0 if run.start_depth == 1 else None)
        if since is not None:
            said.append(_record(f"unmapped|five|{run.track}", t - since, group, notice=False))
        run.speed_mark = t
    if run.start_depth == 1 and run.depth in MILESTONES:
        said.append(_record(f"unmapped|{run.depth}|{run.track}", t, group, notice=False))
    return said
