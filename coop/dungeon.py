"""Shared dungeon runs in co-op: the group leader's run, which everyone walks into (claude/coop_design.md).

Kyle's answers: "Whose dungeon: the leader's: everyone follows them in, their game runs it"; "Walk or fly only"; on a
dropped leader, "Pause and wait (up to two minutes), then back to the door". And, 19 Dec 2026: you get into the
leader's run by walking to the dungeon's door in your own world; every fight in a shared run is run by the leader's
game, with everyone grouped in the run in it wherever they're standing; when the leader walks out the run ends and
everyone still inside is put outside the door.

THE RUN is the leader's: a dungeon of the Atlas (world/atlas.run_of_zone), every part of it, and how it was entered
(normal, heroic or timewalking). Its LAYOUT is every pack in each part, alive or dead, kept by the leader's game:
the leader's own game lays out a part as it always does when the leader walks into it, and a follower who walks into
a part first sends the layout their game laid out, which becomes the run's. After that the part keeps its layout for
the whole run, so a pack killed stays dead in everyone's game, and walking back into a part doesn't bring it back.
The leader's game sends the run whenever the layout changes and every few seconds besides.

A RAID is one run too, every map of it (24 Dec 2026). It goes by the leader's week: what they've killed stays dead, their
doors are open, and their key lets the group in. What the group kills there is on everybody's own week afterwards, and a
friend who has already beaten a boss this week can help with it again but gets nothing more from it (coop/fight.py).

A FOLLOWER (anyone else in the group) walking through the door of the leader's dungeon goes in the way the leader
did: heroic if it's a heroic run (taking the day's heroic lockout, as solo), timewalking if it's that, normal
otherwise. Inside, their game shows the run's packs instead of laying out its own. Walking into a pack asks the
leader's game to start the fight (coop/fight.py runs it there, calling everyone in the run); if the leader's game
can't right now, the follower is told so and the pack waits.

THE LEADER LEAVING: walking out of the dungeon ends the run, and each follower still inside is put outside its door
in their own world. Passing the lead on ends the run without moving anyone: the followers carry on in their own copy
of the dungeon from where they stand. A leader whose game drops: followers' pulls wait, for up to two minutes, for
them to come back and lead the run again; then everyone still inside is put outside the door.

Messages: d_run {run, mode, parts: {zone: [pack]}}; d_seed {zone, packs}; d_pull {zone, i}; d_busy {text}; d_end
{why: "left" | "lead"}. A pack is {"m": [[x, y, name, level]], "n": name, "l": level, "b": boss, "d": defeated}.
"""
import time

RESEND_EVERY = 4.0         # seconds between the leader's run updates when nothing's changed
WAIT_FOR = 120.0           # a dropped leader is waited for this long (Kyle's answer #27)


def run_of(zone):
    """The Atlas run a dungeon zone belongs to (every part of a run gives the same name), or None when the zone isn't
    a dungeon (open world, caves and towns are never shared)."""
    if not zone:
        return None
    try:
        from world.raid import raid_of_zone, get
        rid = raid_of_zone(zone)                             # a RAID is one run, whichever of its maps you're on
        if rid is not None:
            return get(rid).get("name") or rid
        from world.zone_classification import is_dungeon
        if not is_dungeon(zone):
            return None
        from world.atlas import run_of_zone
        return run_of_zone(zone) or zone
    except Exception:                                        # noqa: BLE001
        return None


def raid_id_of(run):
    """The raid a run is, or None."""
    from world.raid import raids
    return next((rid for rid, r in raids().items() if r.get("name") == run), None)


def pack_of(sp):
    d = {"m": [[int(x), int(y), str(n), int(lv) if lv is not None else None] for (x, y, n, lv) in sp.members],
         "n": sp.creature_name, "l": sp.level, "b": bool(sp.is_boss), "d": bool(sp.defeated)}
    at = getattr(sp, "raid_origin", None)
    if at:
        d["o"] = [int(at[0]), int(at[1])]                    # what a raid's weekly save knows it by (world/raid.spawn_key)
    return d


def point_of(d):
    from world.cave_spawns import SpawnPoint
    members = [(int(m[0]), int(m[1]), str(m[2]), m[3]) for m in (d.get("m") or []) if isinstance(m, list) and len(m) == 4]
    if not members:
        return None
    sp = SpawnPoint(members[0][0], members[0][1], str(d.get("n") or members[0][2]), is_boss=bool(d.get("b")),
                    level=d.get("l"), members=members)
    sp.defeated = bool(d.get("d"))
    if isinstance(d.get("o"), list) and len(d["o"]) == 2:
        sp.raid_origin = (int(d["o"][0]), int(d["o"][1]))
    return sp


def _sig(points):
    return tuple((sp.defeated, len(sp.members)) for sp in points)


def outside_door(zm, run):
    """(zone, x, y) just outside the door into `run` in this world, or None."""
    try:
        from world.atlas import build_catalogue
        from world.raid import raids
        parts = next((r["maps"] for r in raids().values() if r.get("name") == run), None) or \
            next((r.get("parts") or [run] for r in build_catalogue() if r.get("run") == run), [run])
    except Exception:                                        # noqa: BLE001
        parts = [run]
    inside = set(parts)
    best = None
    for (src, x, y), (dest, _dx, _dy) in zm.portal_manager._lookup.items():
        if dest in inside and src not in inside and src not in zm.cave_names:
            best = (src, x, y)
            break
    if best is None:
        return None
    zone = zm.zones.get(best[0])
    zone = zone["tilemap"] if isinstance(zone, dict) else zone
    taken = set(k[1:] for k in zm.portal_manager._lookup if k[0] == best[0])
    for r in (1, 2, 3):
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                nx, ny = best[1] + dx, best[2] + dy
                if (nx, ny) in taken:
                    continue
                try:
                    if zone is not None and zone.is_walkable(nx, ny):
                        return (best[0], nx, ny)
                except Exception:                            # noqa: BLE001
                    continue
    return best


def _travel():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


class Runs:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups
        self.sm = None
        # as leader: our run
        self.run = None             # run name
        self.mode = "normal"
        self.points = {}            # zone -> [SpawnPoint], the run's layout (ours, the leader's)
        self._sent_sig = None
        self._sent_at = 0.0
        # as a follower: the leader's run
        self.theirs = None          # {"run", "mode", "parts": {zone: [pack]}, "leader": pid, "name": str}
        self.waiting_since = None   # when the leader dropped
        self.notes = []             # lines for the overworld to show
        for t in ("d_run", "d_seed", "d_pull", "d_busy", "d_end"):
            session.handlers[t] = getattr(self, "_on_" + t[2:])

    def bind(self, sm):
        self.sm = sm

    @property
    def groups(self):
        if self._groups is None:
            from coop.group import get_groups
            return get_groups()
        return self._groups

    def _zm(self):
        from core.game_states import GameState
        ow = self.sm.states.get(GameState.OVERWORLD) if self.sm is not None else None
        return getattr(ow, "zone_manager", None)

    def _say(self, text, colour=(150, 210, 255)):
        self.notes.append(text)
        self.co._system(text)
        self.co.toasts.append((text, colour))

    def is_leader(self):
        return bool(self.groups.mine()) and self.groups.is_leader()

    # ------------------------------------------------------------------ queries for the game
    def leading(self, zone=None):
        """True when we lead a shared run (and, given a zone, it's one of its parts)."""
        return self.run is not None and (zone is None or run_of(zone) == self.run)

    def following(self, zone=None):
        """True when we're in the leader's run (and, given a zone, standing in one of its parts)."""
        t = self.theirs
        return t is not None and (zone is None or run_of(zone) == t["run"])

    def run_at_door(self, dest_zone):
        """The leader's run (name, mode, leader's name) if dest_zone is its dungeon and we'd be following, else None."""
        t = self.theirs
        if t is None or self.waiting_since is not None or run_of(dest_zone) != t["run"]:
            return None
        return t["run"], t["mode"], t["name"]

    def mates_in_run(self, zone):
        """As the run's leader: every group mate standing in the run, wherever (Kyle: "always the leader's")."""
        if not self.leading(zone):
            return None
        return [p for p in self.groups.mates() if run_of(getattr(p, "zone", None)) == self.run and p.busy is None]

    # ------------------------------------------------------------------ the zone changed (world/zone_manager)
    def on_zone(self, zm):
        if not self.co.connected or zm is None or zm.current_zone is None:
            return
        zone = zm.current_zone.name
        here = run_of(zone)
        if self.is_leader() and self.theirs is None:
            if here is not None:
                mode = self._mode_now(zone)
                if self.run != here:
                    self.run, self.mode, self.points = here, mode, {}
                    self._sent_sig = None
                if zone in self.points:
                    zm.cave_spawns.spawns = self.points[zone]       # the run keeps what's been killed here
                else:
                    self.points[zone] = zm.cave_spawns.spawns
                self.send()
            elif self.run is not None:
                self.end("left")
            return
        t = self.theirs
        if t is not None and here == t["run"]:
            packs = t["parts"].get(zone)
            if packs is not None:
                self._adopt(zm, zone, packs)
            else:
                self.co.send_to(t["leader"], {"t": "d_seed", "zone": zone,
                                              "packs": [pack_of(sp) for sp in zm.cave_spawns.spawns]})

    def _mode_now(self, zone):
        try:
            from world import heroic, timewalking
            from world import mythic
            from world.raid import raid_of_zone
            if raid_of_zone(zone) is not None:               # a raid's difficulty (world/raid_tiers.py)
                from world.raid_tiers import of_zone
                return of_zone(zone, tm=_travel())
            if mythic.active(zone):
                return f"mythic+{mythic.key_level(zone)}"          # and the key that it's being run at
            if heroic.active(zone):
                return "heroic"
            if timewalking.active(zone):
                return "timewalk"
        except Exception:                                    # noqa: BLE001
            pass
        return "normal"

    # ------------------------------------------------------------------ the leader's side
    def send(self, force=True):
        if self.run is None:
            return
        parts = {z: [pack_of(sp) for sp in pts] for z, pts in self.points.items()}
        msg = {"t": "d_run", "run": self.run, "mode": self.mode, "parts": parts}
        rid = raid_id_of(self.run)
        if rid is not None:                                  # the raid's doors and its Darkened wing go by our week
            from world.raid import bosses_down
            msg["down"] = bosses_down(rid)
        for p in self.groups.mates():
            self.co.send_to(p.id, msg)
        self._sent_sig = {z: _sig(pts) for z, pts in self.points.items()}
        self._sent_at = time.monotonic()

    def end(self, why):
        if self.run is None:
            return
        for p in self.groups.mates():
            self.co.send_to(p.id, {"t": "d_end", "why": why, "run": self.run})
        self.run, self.points, self._sent_sig = None, {}, None

    def _on_seed(self, peer, msg):
        zone = str(msg.get("zone") or "")
        if self.run is None or run_of(zone) != self.run or zone in self.points:
            return
        pts = [p for p in (point_of(d) for d in (msg.get("packs") or [])[:200] if isinstance(d, dict)) if p]
        if raid_id_of(self.run) is not None:
            from world.raid import apply_save
            for sp in pts:
                sp.defeated = False                          # theirs had their own week's dead in it: it's our week that counts
            apply_save(zone, pts)
        self.points[zone] = pts
        self.send()

    def _on_pull(self, peer, msg):
        from core.game_states import GameState
        zone = str(msg.get("zone") or "")
        sm = self.sm
        if self.run is None or run_of(zone) != self.run or sm is None:
            return
        try:
            i = int(msg.get("i"))
            sp = self.points[zone][i]
        except (KeyError, IndexError, TypeError, ValueError):
            return
        if sp.defeated:
            self.send()
            return
        from coop.fight import get_fights
        fights = get_fights()
        if sm.current_state != GameState.OVERWORLD or fights.hosting is not None or fights.guest is not None:
            who = getattr(getattr(sm, "player", None), "name", None) or self.co._name or "The leader"
            self.co.send_to(peer.id, {"t": "d_busy", "text": f"{who} can't start that fight right now. "
                                                             f"The pack waits for you."})
            return
        zm = self._zm()
        foes = zm.cave_spawns.build_monsters(sp)
        for m in foes:
            m.spawn_zone = zone
        if not foes:
            return
        sp.defeated = True
        zm.pending_spawn = sp
        sm.coop_fight_zone = zone                            # its kills count in the part it stood in
        sm.current_enemy, sm.current_enemies = foes[0], foes
        sm.transition_to(GameState.COMBAT)

    # ------------------------------------------------------------------ a follower's side
    def _adopt(self, zm, zone, packs):
        """Show the run's packs in this part, keeping which ones we've just walked away from."""
        old = list(zm.cave_spawns.spawns)
        pts = [p for p in (point_of(d) for d in packs if isinstance(d, dict)) if p]
        for i, sp in enumerate(pts):
            if i < len(old) and getattr(old[i], "lurking", False):
                sp.lurking = True
        zm.cave_spawns.spawns = pts

    def _on_run(self, peer, msg):
        g = self.groups.mine()
        if not g or g.get("leader") != peer.id or self.is_leader():
            return
        run = str(msg.get("run") or "")
        parts = msg.get("parts") if isinstance(msg.get("parts"), dict) else {}
        first = self.theirs is None or self.theirs.get("run") != run
        self.theirs = {"run": run, "mode": str(msg.get("mode") or "normal"), "parts": parts,
                       "leader": peer.id, "name": peer.name,
                       "down": [str(b) for b in (msg.get("down") or [])][:40]}
        if self.waiting_since is not None:
            self.waiting_since = None
            self._say(f"{peer.name} is back. The run carries on.")
        elif first:
            self.co._system(f"{peer.name} is in {run}. Walk in through its door to join the run.")
        zm = self._zm()
        if zm is not None and zm.current_zone is not None and run_of(zm.current_zone.name) == run:
            packs = parts.get(zm.current_zone.name)
            if packs is not None:
                self._adopt(zm, zm.current_zone.name, packs)

    def _on_busy(self, peer, msg):
        self._say(str(msg.get("text") or "")[:140], (235, 200, 140))

    def _on_end(self, peer, msg):
        t = self.theirs
        if t is None or peer.id != t["leader"]:
            return
        self._finish(str(msg.get("why") or "left"))

    def _finish(self, why):
        t, self.theirs, self.waiting_since = self.theirs, None, None
        if t is None:
            return
        zm = self._zm()
        inside = zm is not None and zm.current_zone is not None and run_of(zm.current_zone.name) == t["run"]
        if why == "lead":
            if inside:
                self._say(f"{t['name']} isn't leading any more. You carry on in your own {t['run']}.")
            return
        if not inside:
            return
        out = outside_door(zm, t["run"])
        if why == "drop":
            self._say(f"{t['name']} didn't come back, so you've left {t['run']}.", (235, 200, 140))
        else:
            self._say(f"{t['name']} left {t['run']}, so the run's over and you're back outside.")
        if out is not None:
            zm.transition_to_zone(out[0], out[1], out[2], via_portal=False)

    def pull(self, zone, sp):
        """A follower walked into one of the run's packs: the leader's game runs the fight."""
        t = self.theirs
        zm = self._zm()
        if t is None or zm is None:
            return False
        sp.lurking = True                                    # until we step away, or the fight comes
        if self.waiting_since is not None:
            self._say(f"Waiting for {t['name']} to come back before anything else is pulled.", (235, 200, 140))
            return True
        try:
            i = zm.cave_spawns.spawns.index(sp)
        except ValueError:
            return True
        self.co.send_to(t["leader"], {"t": "d_pull", "zone": zone, "i": i})
        return True

    # ------------------------------------------------------------------ once a frame
    def tick(self):
        if self.sm is None:
            return
        if not self.co.connected:
            self.run, self.points, self.theirs, self.waiting_since = None, {}, None, None
            return
        if self.run is None and self.theirs is None and self.is_leader():
            zm = self._zm()
            zone = getattr(getattr(zm, "current_zone", None), "name", None)
            if zone and run_of(zone) and self.groups.mates():
                self.on_zone(zm)                             # grouped up while already inside: it's our run now
        if self.run is not None:
            if not self.is_leader():
                self.end("lead")
            else:
                sig = {z: _sig(pts) for z, pts in self.points.items()}
                if sig != self._sent_sig or time.monotonic() - self._sent_at > RESEND_EVERY:
                    self.send()
        t = self.theirs
        if t is None:
            return
        if t["leader"] not in self.co.peers:
            if self.waiting_since is None:
                self.waiting_since = time.monotonic()
                self._say(f"{t['name']} lost touch. Waiting up to two minutes for them to come back.",
                          (235, 200, 140))
            elif time.monotonic() - self.waiting_since > WAIT_FOR:
                self._finish("drop")
            return
        g = self.groups.mine()
        if not g or g.get("leader") != t["leader"]:
            self._finish("lead")


_RUNS = None


def get_runs():
    global _RUNS
    from coop.session import get_session
    co = get_session()
    if _RUNS is None or _RUNS.co is not co:
        _RUNS = Runs(co)
    return _RUNS
