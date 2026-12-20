"""Group runs of the Unmapped in co-op: the leader's run, shared floors (claude/coop_design.md, answer #18).

Kyle, 19 Dec 2026: group mates come in only at the start; each player keeps their own finds; the leader makes the
run's choices; each player's own loadout blessings cover their own characters.

STARTING. The group leader steps through their own town's gate as ever. Every group mate standing in their own town
is asked "Go with Kyle?". Saying yes while the leader is still on the run's first depth puts them on it with the
leader: the leader's game sends the depth as a recipe (world/unmapped/run.Run.spec: the door, the map's seed, the
groups of enemies as they were dressed, the chest, the event and the run's shared state) and their game builds the
very same depth from it (Run.enter_spec, checked tile for tile by tools/qa_coop_unmapped_spec.py). Once the leader
goes through a door, nobody else can join.

EACH PLAYER'S OWN. Every group mate has a run of their own (world/unmapped/run.start_follow): what they carry and bank,
their records, the exp for a cleared depth and their loadout are theirs. Kills pay each player's own game as any group
fight does, through the run's own kill payout, so each player finds their own Fragments, goods and gear. A curse
arriving is taken by their own run, so the Unbanked or Inheritance works on their own banking.

THE LEADER DECIDES: the doors, curses, shrines and events, and the chest. A group mate at the gate, a shrine or the
chest is told so. What the leader's choice does reaches everyone: an event's heals and hurts land on each player's own
party and the Fragments it finds are found by each player (Run.apply_effects); the chest opened gives each player
their own chest; a cleared depth clears each player's own run (banking at a checkpoint), and the doors take everyone
to the next depth. Leaving through the gate takes everyone home; a wipe ends the run for everyone in the fight.

FIGHTS are the leader's game's, as in a shared dungeon run: a group mate walking into a group of enemies asks the
leader's game to start it, and everyone in the run is called in wherever they stand. Each player's own loadout covers
their own characters in it (combat/encounters/unmapped.UnmappedRule.L).

A LEADER WHO DROPS is waited for up to two minutes; then each group mate banks what they're carrying (the run ended
through no fault of theirs) and walks home.

Messages: u_invite {depth, track}; u_join; u_no {text}; u_depth {spec, first}; u_live {packs, shared, event_done,
chest_opened}; u_pull {i}; u_busy {text}; u_clear; u_event {effects}; u_chest; u_end {why}.
"""
import time

ASK_FOR = 90.0             # how long an invite stands
WAIT_FOR = 120.0           # a dropped leader is waited for this long
RESEND_EVERY = 4.0


def _R():
    from world.unmapped import run as R
    return R


def _zone():
    from world.unmapped import UNMAPPED_ZONE
    return UNMAPPED_ZONE


class GroupRuns:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups
        self.sm = None
        # leading
        self.run = None             # our Run, while we lead a group run
        self.members = set()        # pids in it with us
        self.opened_at = 0.0
        self._sig = None
        self._sent_at = 0.0
        self._depth_sig = None
        self._cleared = False
        self._event_done = False
        self._chest_opened = False
        # following
        self.leader = None          # (pid, name) of the run we're in
        self.asked = None           # (pid, name, depth, when): an invite waiting for an answer
        self.waiting_since = None
        for t in ("u_invite", "u_join", "u_no", "u_depth", "u_live", "u_pull", "u_busy", "u_clear", "u_event",
                  "u_chest", "u_end"):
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
        self.co._system(text)
        self.co.toasts.append((text, colour))

    def _me(self):
        return getattr(getattr(self.sm, "player", None), "name", None) or self.co._name or "Your leader"

    # ------------------------------------------------------------------ queries for the game
    def leading(self):
        return self.run is not None

    def following(self):
        return self.leader is not None

    def mates_in_run(self):
        """As the leader: the group mates in the run with us, standing in it and free (Kyle: fights are ours)."""
        if self.run is None:
            return None
        return [p for p in self.groups.mates() if p.id in self.members and getattr(p, "zone", None) == _zone()
                and p.busy is None]

    def blocked(self):
        """A line for a group mate who tries the gate, a shrine or the chest: those are the leader's to decide."""
        if self.leader is None:
            return None
        if self.waiting_since is not None:
            return f"Waiting for {self.leader[1]} to come back."
        return f"{self.leader[1]} decides that for the group."

    # ------------------------------------------------------------------ the leader starts a run
    def begin(self, run):
        """We just went through our gate: ask every group mate who's in their own town to come too."""
        if not self.co.connected or not self.groups.is_leader() or not self.groups.mates():
            return []
        from world.town.town_map import TOWN_ZONE
        self.run, self.members, self.opened_at = run, set(), time.monotonic()
        self._depth_sig = self._sig = None
        self._cleared = self._event_done = self._chest_opened = False
        asked, away = [], []
        for p in self.groups.mates():
            if getattr(p, "zone", None) == TOWN_ZONE and p.busy is None:
                self.co.send_to(p.id, {"t": "u_invite", "depth": run.depth, "track": run.track})
                asked.append(p.name)
            else:
                away.append(p.name)
        lines = []
        if asked:
            lines.append(f"You've asked {_names(asked)} to come with you. They can join on this first depth.")
        if away:
            lines.append(f"{_names(away)} {'is' if len(away) == 1 else 'are'} not in town, so they can't come in.")
        for t in lines:
            self._say(t)
        if not asked:
            self.run = None
        return lines

    def _on_join(self, peer, msg):
        run = self.run
        R = _R()
        if run is None or R.current() is not run or peer.id not in {p.id for p in self.groups.mates()}:
            self.co.send_to(peer.id, {"t": "u_no", "text": f"{self._me()} isn't in the Unmapped any more."})
            return
        if run.depth != run.start_depth or run.cleared or time.monotonic() - self.opened_at > ASK_FOR:
            self.co.send_to(peer.id, {"t": "u_no", "text": f"{self._me()}'s run has gone on past its first depth, "
                                                           f"so it can't be joined now."})
            return
        self.members.add(peer.id)
        self.co.send_to(peer.id, {"t": "u_depth", "spec": run.spec(self._zm()), "first": True})
        self._say(f"{peer.name} comes through the gate with you.")

    def _on_pull(self, peer, msg):
        from core.game_states import GameState
        run, sm, zm = self.run, self.sm, self._zm()
        if run is None or peer.id not in self.members or sm is None or zm is None:
            return
        try:
            sp = zm.cave_spawns.spawns[int(msg.get("i"))]
        except (IndexError, TypeError, ValueError):
            return
        if sp.defeated:
            return
        from coop.fight import get_fights
        fights = get_fights()
        if sm.current_state != GameState.OVERWORLD or fights.hosting is not None or fights.guest is not None:
            self.co.send_to(peer.id, {"t": "u_busy", "text": f"{self._me()} can't start that fight right now. "
                                                             f"They're waiting for you."})
            return
        foes = zm.cave_spawns.build_monsters(sp)
        if not foes:
            return
        zm.cave_spawns.consume(sp)
        zm.pending_spawn = sp
        sm.current_enemy, sm.current_enemies = foes[0], foes
        sm.transition_to(GameState.COMBAT)

    def _live(self):
        run, zm = self.run, self._zm()
        tm = (zm.zones.get(_zone()) or {}).get("tilemap") if zm is not None else None
        packs = [bool(sp.defeated) for sp in (getattr(tm, "unmapped_spawns", None) or [])]
        return {"packs": packs, "shared": run.shared(), "event_done": bool(run.event and run.event.get("done")),
                "chest_opened": bool(run.chest and run.chest.get("opened"))}

    def _send(self, msg):
        for pid in list(self.members):
            if pid in self.co.peers:
                self.co.send_to(pid, msg)

    def _lead_tick(self):
        R = _R()
        run = self.run
        if R.current() is not run:
            # our run's over: through the gate home, or a wipe (everyone in the fight wiped with us)
            self._send({"t": "u_end", "why": "left"})
            self.run, self.members = None, set()
            return
        if not self.groups.is_leader():
            self._send({"t": "u_end", "why": "lead"})
            self.run, self.members = None, set()
            return
        self.members &= set(self.co.peers)
        zm = self._zm()
        depth_sig = (run.depth, getattr(run, "build_seed", None))
        if depth_sig != self._depth_sig:
            if self._depth_sig is not None and zm is not None and getattr(zm.current_zone, "name", None) == _zone():
                self._send({"t": "u_depth", "spec": run.spec(zm), "first": False})
                self._cleared = self._event_done = self._chest_opened = False
            if zm is not None and getattr(zm.current_zone, "name", None) == _zone():
                self._depth_sig = depth_sig
        if run.cleared and not self._cleared:
            self._cleared = True
            self._send({"t": "u_clear"})
        live = self._live()
        if live["event_done"] and not self._event_done:
            self._event_done = True
            self._send({"t": "u_event", "effects": list(getattr(run, "effects", []) or [])})
        if live["chest_opened"] and not self._chest_opened:
            self._chest_opened = True
            self._send({"t": "u_chest", "mimic": bool(run.chest.get("mimic"))})
        sig = repr(live)
        if sig != self._sig or time.monotonic() - self._sent_at > RESEND_EVERY:
            self._sig, self._sent_at = sig, time.monotonic()
            self._send(dict(live, t="u_live"))

    # ------------------------------------------------------------------ a group mate's side
    def _on_invite(self, peer, msg):
        g = self.groups.mine()
        if not g or g.get("leader") != peer.id or self.leader is not None or _R().current() is not None:
            return
        self.asked = (peer.id, peer.name, int(msg.get("depth") or 1), time.monotonic())
        self.co._system(f"{peer.name} is going into the Unmapped at depth {self.asked[2]}.")

    def answer(self, yes):
        """Our answer to the invite banner."""
        a, self.asked = self.asked, None
        if a is None:
            return None
        if not yes:
            return None
        from core.game_states import GameState
        from world.town.town_map import TOWN_ZONE
        zm = self._zm()
        if zm is None or getattr(zm.current_zone, "name", None) != TOWN_ZONE or \
                getattr(self.sm, "current_state", None) != GameState.OVERWORLD:
            return "You need to be in your town to go through the gate."
        self.co.send_to(a[0], {"t": "u_join"})
        self.leader = (a[0], a[1])
        self.pending_first = True
        return None

    def _mine(self, peer):
        return self.leader is not None and peer.id == self.leader[0]

    def _on_no(self, peer, msg):
        # only a join still on its way is called off: a run we're already in carries on
        if self._mine(peer) and _R().current() is None:
            self.leader = None
        self._say(str(msg.get("text") or "")[:160], (235, 200, 140))

    def _on_depth(self, peer, msg):
        if not self._mine(peer):
            return
        R = _R()
        spec = msg.get("spec") if isinstance(msg.get("spec"), dict) else None
        zm, sm = self._zm(), self.sm
        if spec is None or zm is None or sm is None:
            return
        if msg.get("first"):
            if R.current() is not None:
                return
            from world.unmapped.clips import place_name
            run = R.start_follow(zm, sm.player, spec, party=sm.get_party())
            if run is None:
                self.leader = None
                self._say("The gate wouldn't take you through. Try again from the gate.", (235, 200, 140))
                return
            self._say(f"Depth {run.depth} with {self.leader[1]}. This was part of {place_name(run.clip)} once.",
                      (210, 190, 255))
            return
        if R.current() is None or not getattr(R.current(), "following", False):
            return
        if R.go_follow(zm, spec):
            self.co._system(f"{self.leader[1]} leads the way on to depth {spec.get('depth')}.")

    def _on_live(self, peer, msg):
        run = _R().current()
        if not self._mine(peer) or run is None or not getattr(run, "following", False):
            return
        zm = self._zm()
        tm = (zm.zones.get(_zone()) or {}).get("tilemap") if zm is not None else None
        spawns = getattr(tm, "unmapped_spawns", None) or []
        for sp, dead in zip(spawns, msg.get("packs") or []):
            sp.defeated = bool(dead)
        run.take_shared(msg.get("shared"))

    def _on_busy(self, peer, msg):
        if self._mine(peer):
            self._say(str(msg.get("text") or "")[:160], (235, 200, 140))

    def _on_clear(self, peer, msg):
        run = _R().current()
        if not self._mine(peer) or run is None or not getattr(run, "following", False):
            return
        for line in run.clear():
            self.co._system(line)
            self.co.toasts.append((line, (240, 215, 150)))
        self.co._system(f"{self.leader[1]} is choosing the way on.")

    def _on_event(self, peer, msg):
        run = _R().current()
        if not self._mine(peer) or run is None or not getattr(run, "following", False):
            return
        if run.event:
            run.event["done"] = True
        run.apply_effects(msg.get("effects"))

    def _on_chest(self, peer, msg):
        R = _R()
        run = R.current()
        if not self._mine(peer) or run is None or not getattr(run, "following", False) or not run.chest:
            return
        if run.chest.get("opened"):
            return
        run.chest["opened"] = True
        R._drop_landmark(self._zm(), R.CHEST_ART, run.chest["x"], run.chest["y"])
        if msg.get("mimic"):
            return                       # the chest was a mimic: the leader's fight pays it (coop/payout.py)
        import random
        for line in run._chest_loot(random):
            self.co.toasts.append((line, (240, 215, 150)))
            self.co._system(line)

    def _on_end(self, peer, msg):
        if self._mine(peer):
            self._finish(str(msg.get("why") or "left"))

    def _finish(self, why):
        R = _R()
        lead, self.leader, self.waiting_since = self.leader, None, None
        run = R.current()
        if run is None or not getattr(run, "following", False):
            return
        zm = self._zm()
        if why == "drop":
            for line in run.bank():
                self.co._system(line)
            self._say(f"You lost {lead[1]}, so you've walked home with everything you were carrying.",
                      (235, 200, 140))
        elif why == "lead":
            self._say(f"{lead[1]} isn't leading any more, so the run's over and you've walked home.", (235, 200, 140))
        if zm is not None:
            R.leave(zm)

    def _follow_tick(self):
        lead = self.leader
        if self.asked is not None and time.monotonic() - self.asked[3] > ASK_FOR:
            self.asked = None
        if lead is None:
            return
        R = _R()
        run = R.current()
        if run is None and not getattr(self, "pending_first", False):
            self.leader = None                      # our run ended our side (a wipe, or we walked out)
            return
        if run is not None:
            self.pending_first = False
        if lead[0] not in self.co.peers:
            if self.waiting_since is None:
                self.waiting_since = time.monotonic()
                self._say(f"{lead[1]} lost touch. Waiting up to two minutes for them to come back.", (235, 200, 140))
            elif time.monotonic() - self.waiting_since > WAIT_FOR:
                self._finish("drop")
            return
        if self.waiting_since is not None:
            self.waiting_since = None
            self._say(f"{lead[1]} is back.")
        g = self.groups.mine()
        if not g or g.get("leader") != lead[0]:
            self._finish("lead")

    def tick(self):
        if self.sm is None:
            return
        if not self.co.connected:
            self.run, self.members, self.asked = None, set(), None
            if self.leader is not None:
                # the leader's game was the one we joined, and it's gone: nobody's left to run the fights
                self._finish("drop")
            return
        if self.run is not None:
            self._lead_tick()
        self._follow_tick()

    def pull(self, sp):
        """We walked into one of the depth's groups of enemies: the leader's game fights it."""
        if self.leader is None:
            return False
        sp.lurking = True
        if self.waiting_since is not None:
            self._say(f"Waiting for {self.leader[1]} to come back before anything else is fought.", (235, 200, 140))
            return True
        zm = self._zm()
        try:
            i = zm.cave_spawns.spawns.index(sp)
        except (AttributeError, ValueError):
            return True
        self.co.send_to(self.leader[0], {"t": "u_pull", "i": i})
        return True


def _names(names):
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


_GR = None


def get_group_runs():
    global _GR
    from coop.session import get_session
    co = get_session()
    if _GR is None or _GR.co is not co:
        _GR = GroupRuns(co)
    return _GR
