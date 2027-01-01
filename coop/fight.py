"""Group fights in co-op (the combat screen runs both sides: the fight on its host, the mirror in a friend's game).

Kyle's answers (claude/coop_design.md): up to 5 real players in a fight, the rest of the five filled with recruits
split evenly (the leader commands the odd one); no turn timer; full XP for everyone; shared kills count and quest
drops are shared ("NEVER punish group questing. Hard rule."); Need/Greed for gear.

ONE GAME RUNS THE FIGHT: the game whose player walked into it (the "fight host"). Grouped friends in the same zone,
within PULL_RANGE tiles and not busy, are called in. Each answers with their own character and their active
recruits, as save data; the fight host picks who fights (`allot`), rebuilds those characters, and runs the
fight with them in it. Only the fight host rolls anything, so the fight can never disagree with itself.

A FRIEND PLAYS THEIR OWN CHARACTERS, on their own real combat screen drawing a mirror of the fight (coop/mirror.py):
the roster builds it and every snapshot keeps it in step. When one of theirs is up, the fight host sends their game the turn (what's
ready on that character's bar); the friend picks; the fight host asks back for a target where there's a choice,
using the very targeting rules the combat screen uses (CombatScreen._targeting_for), and does it. Everyone in the
fight gets a snapshot whenever anything changes. If a friend's game drops, the fight host plays their characters
for the rest of the fight.

AFTERWARDS EACH GAME PAYS ITSELF. The fight host sends every friend the result, how their characters came out of
it (health, who went down) and the enemies that died. The friend's own game then runs the ordinary victory payout
for its own party against those enemies: its own quest kills and quest drops, reputation, coin, materials and
full XP at its own party's level. Gear is the exception: it comes only from the fight host's drops, by Need/Greed
(coop/rolls.py).
"""
import itertools
import time

PULL_RANGE = 12          # tiles: how close a group mate has to be to be pulled into your fight
GATHER_FOR = 3.0         # seconds the fight host waits for called friends to answer
SLOTS = 5
SNAP_EVERY = 0.1         # at most ten snapshots a second
_ids = itertools.count(1)


def allot(players, avail, leader=None):
    """How many recruits each player brings. players: player ids, fight host first; avail: {pid: recruits they
    could bring}; leader: the group leader, who commands the odd one. Returns {pid: n}. Everyone gets the same
    share where they can; a player short of recruits leaves the spare to the others."""
    players = list(players)[:SLOTS]
    room = SLOTS - len(players)
    share = {p: 0 for p in players}
    order = ([leader] if leader in players else []) + [p for p in players if p != leader]
    while room > 0:
        moved = False
        for p in order:
            if room > 0 and share[p] < avail.get(p, 0):
                share[p] += 1
                room -= 1
                moved = True
        if not moved:
            break
    return share


def _res_of(c):
    try:
        from ui.unit_frame import _resource
        r = _resource(c)
    except Exception:                                        # noqa: BLE001
        r = None
    if not r:
        return None
    cur, mx, col = r
    return [int(cur or 0), int(mx or 0), list(col)]


def _fx_of(c):
    try:
        return [[str(n)[:30], str(label)[:12], str(kind)] for n, label, kind in (c.get_effects_summary() or [])][:8]
    except Exception:                                        # noqa: BLE001
        return []


def _state_of(c, side):
    """What the combat screen draws for one combatant beyond health: resources, effects, the turn meter, the row,
    a stance, and (for a character) what's on cooldown. A friend's game sets its mirror of the fight to this."""
    st = {"tm": round(float(getattr(c, "turn_meter", 0) or 0), 4), "row": getattr(c, "row", None)}
    eff = []
    for e in (c._effects() if hasattr(c, "_effects") else []):
        try:
            eff.append(e.to_dict())
        except Exception:                                    # noqa: BLE001
            continue
    st["eff"] = eff
    for k in ("current_mana", "current_rage", "current_energy", "max_health", "current_stance"):
        if hasattr(c, k):
            v = getattr(c, k)
            if isinstance(v, (int, float, str)) or v is None:
                st[k] = v
    sec = getattr(c, "secondary_resources", None)
    if isinstance(sec, dict):
        st["sec"] = {str(k): v for k, v in sec.items() if isinstance(v, (int, float))}
    book = getattr(c, "ability_book", None)
    if side == "ally" and book is not None:
        cd = {}
        for aid, ab in (getattr(book, "abilities", None) or {}).items():
            n = getattr(ab, "current_cooldown", 0) or 0
            if n:
                cd[aid] = n
        st["cd"] = cd
    return st


class HostFight:
    """The fight host's side of one group fight."""

    def __init__(self, fights, zone, foes):
        self.fights = fights
        self.co = fights.co
        self.fid = f"{self.co.id}:{next(_ids)}"
        self.zone = zone
        self.called = {}            # pid -> name
        self.joined = {}            # pid -> list of character dicts (main first)
        self.refused = set()
        self.started_at = time.monotonic()
        self.engine = None
        self.chars = {}             # pid -> [(slot, Character)] in the fight
        self._num = {}              # id(combatant) -> its number in snapshots
        self._snap_key = None
        self._snap_at = 0.0
        self.turn = 0
        self.turn_actor = None
        self.asked_turn = None
        self.over = False
        self.home = None            # the host party's own members, put back after
        self.foes = [e.name for e in foes]
        self.log_sent = 0
        self.used = {}              # pid -> {(their slot, "hotbar"/"extra", index): how many}, potions and the like
        self.sync_cap = None        # the group leader's level: everyone above it fights at it (coop/levelsync.py)
        self.saved = {}             # pid -> what they've already killed this week in the raid this is in (world/raid.py)
        self.loadouts = {}          # pid -> their Unmapped loadout, in a group run (coop/unmapped.py)

    # ------------------------------------------------------------------ gathering
    def call(self, mates):
        for p in mates:
            self.called[p.id] = p.name
            self.co.send_to(p.id, {"t": "f_call", "fid": self.fid, "zone": self.zone, "foes": self.foes[:8]})

    def ready(self):
        if not self.called:
            return True
        if set(self.called) <= set(self.joined) | self.refused:
            return True
        return time.monotonic() - self.started_at > GATHER_FOR

    def waiting_on(self):
        return [n for pid, n in self.called.items() if pid not in self.joined and pid not in self.refused]

    # ------------------------------------------------------------------ building the party
    def assemble(self, party, leader_pid):
        """Put the fighters in the host party for the fight. Returns the names of the friends who joined."""
        from entities.character import Character
        player = party.player
        # somebody who's in this fight and isn't anybody's (the man in the bed, combat/encounters/trials.py) stays in it, whoever else comes
        guests = [m for m in party.members if getattr(m, "_trial_guest", False)]
        mine = [m for m in party.members if m is not player and m not in guests]
        players = [self.co.id] + [pid for pid in self.joined if pid in self.co.peers][:SLOTS - 1]
        avail = {self.co.id: len(mine)}
        for pid in players[1:]:
            avail[pid] = max(0, len(self.joined[pid]) - 1)
        share = allot(players, avail, leader_pid)
        self.home = list(party.members)
        fighters = [player] + mine[:share[self.co.id]]
        for pid in players[1:]:
            datas = self.joined[pid][:1 + share[pid]]
            got = []
            for slot, d in enumerate(datas):
                try:
                    c = Character.from_dict(d)
                except Exception as exc:                     # noqa: BLE001
                    print(f"co-op fight: couldn't rebuild a character: {exc}")
                    continue
                c._coop_owner = pid
                c._coop_slot = slot
                c._coop_player = self.called.get(pid, "Friend")
                got.append((slot, c))
                fighters.append(c)
            self.chars[pid] = got
        party._coop_home = self.home
        party.members = fighters[:SLOTS] + guests
        party._coop_loadouts = dict(self.loadouts)       # each player's own blessings in the Unmapped
        from coop.levelsync import leader_level, sync
        self.sync_cap = leader_level(self.co, leader_pid, player, self.joined)
        sync(party.members, self.sync_cap)
        return [self.called[pid] for pid in players[1:] if self.chars.get(pid)]

    def restore(self, party):
        from coop.levelsync import unsync
        unsync(list(party.members) + list(self.home or []))
        if self.home is not None:
            party.members = self.home
            self.home = None
        if hasattr(party, "_coop_loadouts"):
            del party._coop_loadouts
        if hasattr(party, "_coop_home"):
            del party._coop_home

    def send_roster(self):
        """Once the fight's built: each friend gets who's in it, so their game can build its mirror of the fight
        (characters as save data, their own by slot; monsters and pets by what they are)."""
        eng = self.engine
        for pid in self.chars:
            if pid not in self.co.peers:
                continue
            out = []
            for c in eng.allies:
                owner = getattr(c, "_coop_owner", None)
                e = {"n": self.num(c), "side": "ally", "owner": owner or self.co.id,
                     "player": getattr(c, "_coop_player", None) or self.co._name}
                if owner == pid:
                    e["slot"] = c._coop_slot
                else:
                    try:
                        e["char"] = c.to_dict()
                    except Exception as exc:                 # noqa: BLE001
                        print(f"co-op roster: {exc}")
                        continue
                out.append(e)
            for e in eng.enemies:
                out.append({"n": self.num(e), "side": "enemy", "name": e.name, "lvl": int(e.level),
                            "zone": getattr(e, "spawn_zone", None), "tpl": getattr(e, "monster_type", None),
                            "boss": bool(getattr(e, "is_boss", False)), "mhp": int(e.max_health)})
            self.co.send_to(pid, {"t": "f_roster", "fid": self.fid, "who": out, "zone": eng.zone,
                                  "sync": self.sync_cap})

    # ------------------------------------------------------------------ during the fight
    def num(self, c):
        k = id(c)
        if k not in self._num:
            self._num[k] = len(self._num)
        return self._num[k]

    def by_num(self, n):
        if self.engine is None:
            return None
        for c in list(self.engine.allies) + list(self.engine.pets) + list(self.engine.enemies):
            if self._num.get(id(c)) == n:
                return c
        return None

    def owner_of(self, c):
        pid = getattr(c, "_coop_owner", None)
        return pid if pid in self.co.peers else None

    def snapshot(self, message_log):
        eng = self.engine
        out = []
        for side, group in (("ally", eng.allies), ("pet", eng.pets), ("enemy", eng.enemies)):
            for c in group:
                try:
                    from combat import rows as _rows
                    row = _rows.row_of(c)
                except Exception:                            # noqa: BLE001
                    row = None
                entry = {"n": self.num(c), "side": side, "name": c.name, "lvl": int(getattr(c, "level", 1) or 1),
                            "cls": getattr(c, "char_class", "") or "",
                            "rid": getattr(c, "recruit_id", None),
                            "hp": max(0, int(c.current_health)),
                            "mhp": int(getattr(c, "max_health", 0) or getattr(c, "health", 0) or 1),
                            "alive": bool(c.is_alive()), "row": row,
                            "owner": getattr(c, "_coop_owner", None) or (self.co.id if side != "enemy" else None),
                            "player": getattr(c, "_coop_player", None),
                            "tpl": getattr(c, "monster_type", None), "boss": bool(getattr(c, "is_boss", False)),
                            "res": _res_of(c) if side == "ally" else None, "fx": _fx_of(c)}
                entry["st"] = _state_of(c, side)
                if getattr(c, "_enc_place", None):
                    entry["place"] = c._enc_place
                if getattr(c, "_looks_like", None):
                    entry["looks"] = c._looks_like
                if getattr(c, "_called", None):
                    entry["called"] = c._called
                if getattr(c, "_drawn_big", False):
                    entry["big"] = 1
                if side == "pet":
                    owner = getattr(c, "owner", None)
                    entry["owner_n"] = self.num(owner) if owner is not None else None
                    entry["tid"] = getattr(c, "template_id", None)
                out.append(entry)
        cur = eng.current_actor
        threat = {str(self.num(e)): {str(self.num(a)): round(float(v), 1) for a, v in tab.items()}
                  for e, tab in (getattr(eng, "threat_tables", None) or {}).items()}
        aggro = {str(self.num(e)): self.num(a) for e, a in (getattr(eng, "_aggro", None) or {}).items()
                 if a is not None}
        # what's coming, so a friend sees the same warnings the host does (23 Dec 2026)
        warns = {k: {"text": w.get("text", ""), "turns": w.get("turns"), "quiet": bool(w.get("quiet")),
                     "target": self.num(w["target"]) if w.get("target") is not None else None}
                 for k, w in (getattr(eng, "encounter_warnings", None) or {}).items()}
        track = getattr(eng, "encounter_track", None)
        track = dict(track, bad=sorted(track["bad"])) if track else None
        return {"t": "f_snap", "fid": self.fid, "warns": warns, "track": track, "scene": getattr(eng, "backdrop", None), "who": out, "cur": self.num(cur) if cur is not None else None,
                "turn": self.turn, "log": [str(x)[:200] for x in message_log[-80:]], "threat": threat,
                "aggro": aggro, "active": bool(eng.is_active)}

    def tick(self, screen):
        """Once a frame on the fight host: snapshots out, a friend's turn asked for."""
        eng = self.engine
        if eng is None:
            return
        cur = eng.current_actor
        if cur is not self.turn_actor:
            self.turn_actor = cur
            self.turn += 1
        # a friend who dropped: their characters are ours to play now
        for pid, got in self.chars.items():
            if pid not in self.co.peers:
                for _s, c in got:
                    if getattr(c, "_coop_owner", None) == pid:
                        c._coop_owner = None
                        screen.message_log.append(f"{c._coop_player} lost touch. You're playing {c.name} for "
                                                  f"the rest of the fight.")
        now = time.monotonic()
        key = (len(screen.message_log), self.turn, tuple(int(c.current_health) for c in
                                                          list(eng.allies) + list(eng.enemies)))
        if key != self._snap_key and now - self._snap_at >= SNAP_EVERY:
            self._snap_key, self._snap_at = key, now
            snap = self.snapshot(screen.message_log)
            for pid in self.chars:
                if pid in self.co.peers:
                    self.co.send_to(pid, snap)
        owner = self.owner_of(cur) if cur is not None else None
        if owner and eng.is_active and self.asked_turn != self.turn:
            self.asked_turn = self.turn
            self.co.send_to(owner, {"t": "f_turn", "fid": self.fid, "turn": self.turn, "n": self.num(cur),
                                    "bar": self.bar_of(cur)})

    @staticmethod
    def bar_of(actor):
        """[[ability id, ready, cooldown]] for the actor's hotbar abilities, as the fight host sees them."""
        out = []
        for slot in getattr(actor, "hotbar", None) or []:
            if not isinstance(slot, str):
                continue
            ab = actor.ability_book.get_ability(slot)
            if ab is None:
                continue
            try:
                ok = bool(ab.is_usable_by(actor))
            except Exception:                                # noqa: BLE001
                ok = False
            out.append([slot, ok, int(getattr(ab, "current_cooldown", 0) or 0)])
        return out

    def act(self, screen, peer, msg):
        """A friend's choice for their character's turn. Does it, or asks back for a target."""
        eng = self.engine
        if eng is None or not eng.is_active or msg.get("turn") != self.turn:
            return
        actor = eng.current_actor
        if actor is None or getattr(actor, "_coop_owner", None) != peer.id:
            return
        what = str(msg.get("do") or "")
        before = len(screen.message_log)
        screen._coop_acting = True               # the screen's own action code takes this turn as ours to do
        try:
            self._act(screen, peer, msg, actor, what)
        finally:
            screen._coop_acting = False
        self._said(peer, screen, before)

    def _act(self, screen, peer, msg, actor, what):
        if what == "item":
            where = msg.get("where")
            try:
                slot = int(msg.get("slot"))
            except (TypeError, ValueError):
                return
            bar = getattr(actor, "extra_slots" if where == "extra" else "hotbar", None) or []
            if where not in ("hotbar", "extra") or not 0 <= slot < len(bar):
                return
            item = bar[slot]
            left = "charges" if getattr(item, "storied", None) else "quantity"          # a Storied one is never used up, it runs out of charges
            before = getattr(item, left, 0)
            if screen._picks_who(item):                      # a bandage: they've picked who it's for
                target = self.by_num(msg.get("target")) if msg.get("target") is not None else None
                if target is None:
                    return
                screen._use_bandage(actor, item, where, slot, target)
            elif where == "extra":
                screen._use_extra_slot(slot)
            else:
                screen._use_hotbar_slot(slot)
            spent = before - getattr(item, left, before)
            if spent > 0:
                key = (actor._coop_slot, where, slot)
                self.used.setdefault(peer.id, {})
                self.used[peer.id][key] = self.used[peer.id].get(key, 0) + spent
            if self.engine is not None and self.engine.current_actor is actor:
                # still their turn (a potion doesn't spend it): the bar again, with the potion's cooldown on it
                self.co.send_to(peer.id, {"t": "f_turn", "fid": self.fid, "turn": self.turn, "n": self.num(actor),
                                          "bar": self.bar_of(actor)})
            return
        if what in ("attack", "pass"):
            screen._do_action(what)
        else:
            ab = actor.ability_book.get_ability(what)
            if ab is None or what not in [s for s in (actor.hotbar or []) if isinstance(s, str)]:
                return
            kind, info = screen._targeting_for(actor, ab)
            if kind == "fail":
                screen.message_log.append(info)
                return
            if kind == "cast":
                screen._execute_ability(actor, what, info)
            elif kind == "hand":
                hand = msg.get("hand")
                if hand not in ("main", "off"):
                    self.co.send_to(peer.id, {"t": "f_pick", "fid": self.fid, "turn": self.turn, "do": what,
                                              "kind": "hand"})
                    return
                from ui.hand_picker import cast_on_hand
                cast_on_hand(ab, hand, lambda: screen._execute_ability(actor, what, actor))
            else:                                            # "pick": who, from the valid ones
                valid = info["valid"]
                n = msg.get("target")
                target = self.by_num(n) if n is not None else None
                if target is None or target not in valid:
                    self.co.send_to(peer.id, {"t": "f_pick", "fid": self.fid, "turn": self.turn, "do": what,
                                              "kind": "target", "valid": [self.num(c) for c in valid],
                                              "hint": info.get("hint", "")})
                    return
                screen._execute_ability(actor, what, target)
            screen.targeting_mode = None

    def _said(self, peer, screen, before):
        """When what they chose didn't happen (the same character is still up), tell them why."""
        lines = screen.message_log[before:]
        eng = self.engine
        if lines and eng is not None and eng.current_actor is not None and \
                getattr(eng.current_actor, "_coop_owner", None) == peer.id:
            self.co.send_to(peer.id, {"t": "f_note", "fid": self.fid, "text": str(lines[-1])[:160]})

    # ------------------------------------------------------------------ the end
    def _roll_gear(self, screen, eng):
        """Gear goes to Need/Greed among everyone who fought (coop/rolls.py)."""
        fighters = {self.co.id: self.co._name or "You"}
        fighters.update({pid: self.called.get(pid, "Friend") for pid, got in self.chars.items()
                         if got and pid in self.co.peers})
        spot = self.raid_spot(screen)
        for pid in list(fighters):
            if spot and spot["key"] in self.saved.get(pid, ()):
                screen.message_log.append(f"{fighters.pop(pid)} has already beaten this one this week, so isn't rolling.")
        if len(fighters) < 2:
            for enemy, it in getattr(eng, "coop_overflow", None) or []:      # nobody left to roll against
                eng.post_drop(enemy, it)
            eng.coop_overflow = []
            return
        player = screen.state_manager.player
        try:
            from world.market import goods as G
            held = _held_gear(player, eng)
            gone = {id(it) for it in held}
            eng.loot_gained = [it for it in eng.loot_gained if id(it) not in gone]   # the result panel's loot
            if held:
                from coop.group import LOOT_DEFAULT
                from coop.rolls import get_rolls
                rule = (self.fights.groups.mine() or {}).get("loot") or LOOT_DEFAULT
                floor = RARITY_ORDER.index(rule) if rule in RARITY_ORDER else 2
                goods = [G.pack(it) for it in held]
                rolled = [g for g in goods if RARITY_ORDER.index(_rarity(g)) >= floor]
                turned = [g for g in goods if g not in rolled]
                if rolled:
                    get_rolls().start(rolled, fighters)
                    screen.message_log.append(f"{len(rolled)} piece{'s' if len(rolled) != 1 else ''} of gear "
                                              f"{'go' if len(rolled) != 1 else 'goes'} to Need/Greed.")
                if turned:
                    get_rolls().round_robin(turned, fighters)
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op rolls: {exc}")

    def raid_spot(self, screen):
        """In a raid: {"zone", "key"}, what this fight is called in a week's save (world/raid.spawn_key). Else None."""
        try:
            from world.raid import raid_of_zone, spawn_key
            zm = screen.state_manager._live_zone_manager()
            sp = getattr(zm, "pending_spawn", None)
            zone = getattr(screen, "_coop_pulled_zone", None) or getattr(getattr(zm, "current_zone", None), "name", None)
            if sp is None or raid_of_zone(zone) is None:
                return None
            return {"zone": zone, "key": spawn_key(zone, sp)}
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op raid: {exc}")
            return None

    def finish(self, screen):
        """The fight's over: each friend gets how it went for their characters and what died."""
        if self.over:
            return
        self.over = True
        eng = self.engine
        result = "won" if eng.victory else ("fled" if getattr(eng, "fled", False) else "lost")
        foes = []
        for e in eng.enemies:
            if e.is_alive():
                continue
            foes.append({"name": e.name, "lvl": int(e.level), "zone": getattr(e, "spawn_zone", None),
                         "boss": bool(getattr(e, "is_boss", False)),
                         "where": getattr(e, "location_type", "open_zone"),
                         "summoned": bool(getattr(e, "is_summoned", False))})
            um = {k: getattr(e, k) for k in UNMAPPED_MARKS if getattr(e, k, None) not in (None, False)}
            if um:
                foes[-1]["um"] = {k: (v if isinstance(v, (bool, int, float, str)) else str(v)) for k, v in um.items()}
        snap = self.snapshot(screen.message_log)
        if eng.victory:
            self._roll_gear(screen, eng)
        # THE WHOLE SIDE, for the Atlas's challenges in each friend's own game: Flawless is nobody in the fight down,
        # and a group fight is never Alone (combat/combat_engine, the boss record)
        members = [m for m in (getattr(eng.party, "members", None) or []) if m is not None]
        side = {"n": len(members), "up": all(m.is_alive() for m in members if hasattr(m, "is_alive"))}
        wake = None
        if result == "lost":
            # A WIPE OUT IN THE WORLD wakes everyone in the fight at this game's spirit healer (Kyle's answer #14);
            # in a dungeon each game already wakes at the entrance, which is the same door for everyone
            try:
                zm = screen.state_manager._live_zone_manager()
                if zm is not None and not zm.is_in_cave():
                    wake = list(zm.respawn_point())
            except Exception:                                # noqa: BLE001
                wake = None
        for pid, got in self.chars.items():
            if pid not in self.co.peers:
                continue
            used = self.used.get(pid, {})
            # "f": the share of their whole health, so a synced character comes back at the same share of their real
            chars = [{"slot": s, "hp": max(0, int(c.current_health)), "alive": bool(c.is_alive()),
                      "f": round(max(0.0, min(1.0, c.current_health / c.health)), 4) if getattr(c, "health", 0) else 1.0,
                      "used": [[w, i, n] for (cs, w, i), n in used.items() if cs == s]} for s, c in got]
            self.co.send_to(pid, snap)
            end = {"t": "f_end", "fid": self.fid, "result": result, "chars": chars, "foes": foes, "zone": eng.zone,
                   "side": side}
            if wake:
                end["wake"] = wake
            if result == "won" and self.raid_spot(screen):
                end["raid"] = self.raid_spot(screen)
            self.co.send_to(pid, end)


RARITY_ORDER = ("poor", "common", "uncommon", "rare", "epic", "legendary")

#: what a depth of the Unmapped dressed an enemy with, which its kill payout reads (world/unmapped/run.loot): sent with
#: the dead so each group mate's own game pays the same kill the same way (coop/payout._monsters)
UNMAPPED_MARKS = ("_unmapped", "unmapped_elite", "_unmapped_mimic", "_unmapped_pays", "_unmapped_echo", "_warp",
                  "_nemesis", "_warp_copy", "_unmapped_event", "_mythic", "_raid_tier")


def _rarity(good):
    try:
        from world.market import catalog as C
        r = C.rarity_of(good)
    except Exception:                                        # noqa: BLE001
        r = "common"
    return r if r in RARITY_ORDER else "common"


def _held_gear(player, eng):
    """The gear this victory dropped into the fight host's bags (Need/Greed's to share), taken back out."""
    from coop.payout import _gear
    out = []
    for it in list(eng.loot_gained):
        if _gear(it) and it in player.inventory:
            player.inventory.remove(it)
            out.append(it)
    out += [it for _enemy, it in getattr(eng, "coop_overflow", None) or []]       # what didn't fit in their bags
    eng.coop_overflow = []
    return out


class GuestFight:
    """A friend's side: their characters are in someone else's fight."""

    def __init__(self, fid, host_pid, host_name, mine):
        self.fid = fid
        self.host = host_pid
        self.host_name = host_name
        self.mine = mine            # [Character] in the order they were sent (main first)
        self.snap = None
        self.turn = None            # {"turn", "n", "bar"} while it's one of ours
        self.pick = None            # {"do", "kind", "valid", "hint"} while the fight host wants a target
        self.notes = []
        self.end = None             # the f_end, once it's over
        self.payout = None          # what our own game paid us ([(text, colour)])
        self.started = time.monotonic()
        self.mirror = None          # our mirror of the fight (coop/mirror.py), drawn by the real combat screen
        self.snap_new = False       # a snapshot the mirror hasn't been set to yet
        self.sent = None            # the turn we've sent a choice for (waiting on the host)
        self.pick_shown = None      # the host's "pick a target" we've already put up


class Fights:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups       # the game's groups (default: this game's, coop/group.get_groups)
        self.runs = None            # the game's dungeon runs (default: this game's, coop/dungeon.get_runs)
        self.hosting = None
        self.guest = None
        self.sm = None
        self.screen = None          # the fight host's combat screen, while hosting
        for t in ("f_call", "f_join", "f_turn", "f_act", "f_pick", "f_snap", "f_end", "f_note", "f_roster"):
            session.handlers[t] = getattr(self, "_on_" + t[2:])

    def bind(self, sm):
        self.sm = sm

    def _runs(self):
        if self.runs is not None:
            return self.runs
        from coop.dungeon import get_runs
        return get_runs()

    #: the game's group runs of the Unmapped (default: this game's, coop/unmapped.get_group_runs)
    group_runs = None

    def _group_runs(self):
        if self.group_runs is not None:
            return self.group_runs
        from coop.unmapped import get_group_runs
        return get_group_runs()

    @property
    def groups(self):
        if self._groups is None:
            from coop.group import get_groups
            return get_groups()
        return self._groups

    # ------------------------------------------------------------------ the fight host
    def mates_nearby(self, zone, x, y):
        if not self.co.connected:
            return []
        try:
            in_run = self._runs().mates_in_run(zone)
            if in_run is None:
                in_run = self._group_runs().mates_in_run()   # a group run of the Unmapped: everyone in it
        except Exception:                                    # noqa: BLE001
            in_run = None
        if in_run is not None:
            return in_run[:SLOTS - 1]                        # the leader's run: everyone in it, wherever they stand
        out = []
        for p in self.groups.mates():
            if p.zone == zone and p.busy is None and p.x is not None and \
                    max(abs(p.x - x), abs(p.y - y)) <= PULL_RANGE:
                out.append(p)
        return out[:SLOTS - 1]

    def start(self, zone, x, y, foes):
        """A fight is starting in this game. Calls nearby group mates; None when there's nobody to call."""
        mates = self.mates_nearby(zone, x, y)
        if not mates:
            self.hosting = None
            return None
        self.hosting = HostFight(self, zone, foes)
        self.hosting.call(mates)
        return self.hosting

    def _on_join(self, peer, msg):
        h = self.hosting
        if h is None or msg.get("fid") != h.fid or peer.id not in h.called or h.engine is not None:
            return
        if msg.get("no"):
            h.refused.add(peer.id)
            return
        datas = [d for d in (msg.get("chars") or []) if isinstance(d, dict) and d.get("name")][:SLOTS]
        if datas:
            h.joined[peer.id] = datas
            h.saved[peer.id] = {str(k) for k in (msg.get("saved") or [])[:400]}
            lo = msg.get("um_lo")
            if isinstance(lo, dict):
                h.loadouts[peer.id] = {str(k): int(v) for k, v in lo.items() if isinstance(v, (int, float))}
        else:
            h.refused.add(peer.id)

    def _on_act(self, peer, msg):
        h = self.hosting
        if h is not None and msg.get("fid") == h.fid and self.screen is not None:
            h.act(self.screen, peer, msg)

    # ------------------------------------------------------------------ a friend in someone's fight
    def _guest_ok(self, peer, msg):
        from core.game_states import GameState
        sm = self.sm
        if sm is None or self.guest is not None or self.hosting is not None:
            return False
        g = self.groups.mine()
        if not g or peer.id not in g["members"]:
            return False
        if getattr(sm, "current_state", None) != GameState.OVERWORLD:
            return False
        zm = getattr(sm.states.get(GameState.OVERWORLD), "zone_manager", None)
        zone = getattr(getattr(zm, "current_zone", None), "name", None)
        if zone != msg.get("zone"):
            try:
                from coop.dungeon import run_of
                runs = self._runs()
                return runs.following(zone) and run_of(msg.get("zone")) == runs.theirs["run"]
            except Exception:                                # noqa: BLE001
                return False
        return True

    def _on_call(self, peer, msg):
        fid = str(msg.get("fid") or "")
        if not self._guest_ok(peer, msg):
            self.co.send_to(peer.id, {"t": "f_join", "fid": fid, "no": True})
            return
        party = self.sm.get_party()
        player = self.sm.player
        mine = [player] + [m for m in party.members if m is not player]
        try:
            datas = [c.to_dict() for c in mine]
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op fight: couldn't pack the party: {exc}")
            self.co.send_to(peer.id, {"t": "f_join", "fid": fid, "no": True})
            return
        self.guest = GuestFight(fid, peer.id, peer.name, mine)
        self.co._system(f"You're fighting alongside {peer.name}.")
        join = {"t": "f_join", "fid": fid, "chars": datas}
        try:
            from world.raid import killed_this_week, raid_of_zone
            rid = raid_of_zone(msg.get("zone"))
            if rid is not None:
                join["saved"] = sorted(killed_this_week(rid))    # beaten already this week: help, but no second share
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op raid save: {exc}")
        try:
            from world.unmapped.run import current as _um_run
            _run = _um_run()
            if _run is not None and getattr(_run, "following", False):
                join["um_lo"] = dict(_run.loadout or {})     # our own loadout covers our own characters
        except Exception:                                    # noqa: BLE001
            pass
        self.co.send_to(peer.id, join)
        try:
            from core.game_states import GameState
            self.sm.transition_to(GameState.COMBAT)       # the combat screen shows "joining" till the roster's here
        except Exception as exc:                          # noqa: BLE001
            print(f"co-op fight: couldn't open the fight: {exc}")

    def _mine(self, peer, msg):
        g = self.guest
        return g if g is not None and msg.get("fid") == g.fid and peer.id == g.host else None

    def _on_roster(self, peer, msg):
        g = self._mine(peer, msg)
        if g is None or g.mirror is not None:
            return
        from coop.mirror import build
        try:
            g.mirror = build(self.sm, g, msg)
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op mirror: {exc}")
            g.mirror = None
        if g.mirror is None:
            g.end = {"result": "lost touch", "chars": [], "foes": []}
            g.payout = [(f"{g.host_name}'s fight couldn't be shown here, so your characters stayed out of it.",
                         (235, 200, 140))]

    def _on_snap(self, peer, msg):
        g = self._mine(peer, msg)
        if g is not None:
            g.snap = msg
            g.snap_new = True
            if g.turn and msg.get("turn") != g.turn.get("turn"):
                g.turn = None
                g.pick = None

    def _on_turn(self, peer, msg):
        g = self._mine(peer, msg)
        if g is not None:
            g.turn = {"turn": msg.get("turn"), "n": msg.get("n"), "bar": msg.get("bar") or []}
            g.pick = None

    def _on_pick(self, peer, msg):
        g = self._mine(peer, msg)
        if g is not None and g.turn and msg.get("turn") == g.turn.get("turn"):
            g.sent = None                    # the host wants more from us: the turn is ours again
            g.pick = {"do": msg.get("do"), "kind": msg.get("kind"), "valid": msg.get("valid") or [],
                      "hint": str(msg.get("hint") or "")[:120]}

    def _on_note(self, peer, msg):
        g = self._mine(peer, msg)
        if g is not None:
            g.notes = (g.notes + [str(msg.get("text") or "")[:160]])[-3:]
            g.sent = None                    # what we chose didn't happen: choose again

    def act(self, do, target=None, hand=None, item=None):
        """Our choice for our character's turn. item: ("hotbar" or "extra", slot) for a potion, food or bomb."""
        g = self.guest
        if g is None or g.turn is None or g.sent == g.turn["turn"]:
            return
        if do != "item":
            g.sent = g.turn["turn"]          # a potion doesn't spend the turn, so we can still choose after one
        g.pick = None
        msg = {"t": "f_act", "fid": g.fid, "turn": g.turn["turn"], "do": do}
        if target is not None:
            msg["target"] = target
        if hand is not None:
            msg["hand"] = hand
        if item is not None:
            msg["where"], msg["slot"] = item
        self.co.send_to(g.host, msg)

    def _on_end(self, peer, msg):
        g = self._mine(peer, msg)
        if g is None or g.end is not None:
            return
        g.end = msg
        g.turn = g.pick = None
        from coop.levelsync import unsync
        unsync(g.mine)                       # paid at our real level (coop/levelsync.py)
        from coop.payout import settle
        try:
            g.payout = settle(self.sm, g, msg)
        except Exception as exc:                             # noqa: BLE001
            print(f"co-op fight payout: {exc}")
            g.payout = [(f"Something went wrong paying out this fight ({type(exc).__name__}).", (235, 150, 120))]

    def guest_done(self):
        """The friend closed the result: our party is our own again."""
        if self.guest is not None:
            from coop.levelsync import unsync
            unsync(self.guest.mine)
        self.guest = None
        party = self.sm.get_party() if self.sm is not None and hasattr(self.sm, "get_party") else None
        home = getattr(party, "_coop_home", None)
        if home is not None:
            party.members = home
            del party._coop_home

    JOIN_FOR = 12.0        # seconds a called friend waits for the fight to arrive

    def tick(self):
        """Once a frame: a fight whose host has gone ends without them."""
        g = self.guest
        if g is not None and g.mirror is None and g.end is None and time.monotonic() - g.started > self.JOIN_FOR:
            g.end = {"result": "lost touch", "chars": [], "foes": []}
            g.payout = [(f"{g.host_name}'s fight didn't start in time, so your characters stayed out of it.",
                         (235, 200, 140))]
        if g is not None and g.end is None and g.host not in self.co.peers:
            from coop.levelsync import unsync
            unsync(g.mine)
            g.end = {"result": "lost touch", "chars": [], "foes": []}
            g.turn = g.pick = None
            g.payout = [(f"You lost touch with {g.host_name} mid-fight. Your characters are back as they were "
                         f"before it.", (235, 200, 140))]
        if self.hosting is not None and not self.co.connected:
            self.hosting.called.clear()


_FIGHTS = None


def get_fights():
    global _FIGHTS
    from coop.session import get_session
    co = get_session()
    if _FIGHTS is None or _FIGHTS.co is not co:
        _FIGHTS = Fights(co)
    return _FIGHTS
