"""Visiting a friend's town over the co-op line (claude/coop_design.md #17; the game side is world/town/visit.py).

A capital's waystone offers every friend in the co-op game. Picking one asks their game for its town (t_req); it
answers with the town as it stands (t_state: the packed TownState and its market clock, so it's the same hour there)
or that there's no town yet (t_none). The copy goes into world/town/state.start_visit and the overworld takes you
there (it picks `ready` up on its next frame, the way a shared quest's offer is shown).

While you're there the owner has to stay in the co-op game: if they leave, the waystone brings you back (`sent_home`).

Messages: t_req {}; t_state {town, clock, name}; t_none {why}.
"""
import time

ASK_FOR = 12.0             # seconds to wait for a friend's town before giving up


class Towns:
    def __init__(self, session):
        self.co = session
        self.sm = None
        self.asking = None          # (peer id, name, when) while waiting for a friend's town
        self.ready = None           # {"pid", "owner", "data", "clock"}: a town that arrived, for the overworld
        self.note = None            # a line for the overworld to show ("Marco hasn't claimed any land yet.")
        self.sent_home = None       # the owner who left the game while you were in their town
        session.handlers["t_req"] = self._on_req
        session.handlers["t_state"] = self._on_state
        session.handlers["t_none"] = self._on_none
        session.on_lost.append(self._on_lost)

    def bind(self, sm):
        self.sm = sm

    # ------------------------------------------------------------------ asking
    def friends(self):
        """Who you could visit: everyone in the co-op game with a name, alphabetically."""
        return sorted((p for p in self.co.peers.values() if p.name), key=lambda p: p.name.lower())

    def ask(self, pid):
        p = self.co.peers.get(pid)
        if p is None or not self.co.connected:
            self.note = "Your friend isn't in the game any more."
            return False
        self.asking = (pid, p.name, time.monotonic())
        self.ready = None
        self.co.send_to(pid, {"t": "t_req"})
        return True

    def tick(self):
        if self.asking and time.monotonic() - self.asking[2] > ASK_FOR:
            self.note = f"{self.asking[1]}'s waystone doesn't answer. Try again in a moment."
            self.asking = None

    # ------------------------------------------------------------------ the owner's side
    def _on_req(self, peer, msg):
        from world.town.state import own_town
        t = own_town()
        if not t.founded:
            self.co.send_to(peer.id, {"t": "t_none", "why": "none"})
            return
        from world.town.visit import pack
        from world.town.works import now
        from world.town.state import visiting
        v = visiting()
        clock = now() - (v["offset"] if v is not None else 0.0)      # your own town's hour, even mid-visit yourself
        self.co.send_to(peer.id, {"t": "t_state", "town": pack(t), "clock": clock, "name": t.name})

    # ------------------------------------------------------------------ the visitor's side
    def _on_state(self, peer, msg):
        if not self.asking or self.asking[0] != peer.id:
            return                              # not asked for (or given up on): ignored
        from world.town.visit import unpack
        try:
            data = unpack(str(msg.get("town") or ""))
            clock = float(msg.get("clock") or 0.0)
        except (ValueError, TypeError, OSError, Exception) as exc:      # noqa: BLE001
            print(f"co-op town: {exc}")
            self.note = f"{peer.name}'s town didn't come through. Try again in a moment."
            self.asking = None
            return
        self.asking = None
        self.ready = {"pid": peer.id, "owner": peer.name, "data": data, "clock": clock}

    def _on_none(self, peer, msg):
        if not self.asking or self.asking[0] != peer.id:
            return
        self.asking = None
        self.note = f"{peer.name} hasn't claimed any land yet, so there's nowhere to visit."

    def _on_lost(self, pid):
        if self.asking and self.asking[0] == pid:
            self.asking = None
        if self.ready and self.ready["pid"] == pid:
            self.ready = None
        from world.town.state import visiting
        v = visiting()
        if v is not None and v.get("pid") == pid:
            self.sent_home = v["owner"]

    def check_owner(self):
        """Called by the overworld while you're visiting: is the owner still in the game? (on_lost covers a clean
        leave; this covers the co-op game itself ending.)"""
        from world.town.state import visiting
        v = visiting()
        if v is not None and self.sent_home is None and (not self.co.connected or v.get("pid") not in self.co.peers):
            self.sent_home = v["owner"]
        return self.sent_home


_TOWNS = None


def get_towns():
    global _TOWNS
    from coop.session import get_session
    co = get_session()
    if _TOWNS is None or _TOWNS.co is not co:
        _TOWNS = Towns(co)
    return _TOWNS
