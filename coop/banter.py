"""Your companions and a friend's, talking (co-op #19: claude/coop_design.md).

Kyle, 19 Dec 2026: like solo party banter, "sometimes but not spam"; their existing lines; the same rhythm as solo;
and both players see the same exchange.

So nothing new is written and nothing new is rolled. When a beat fires in your game (a town, a cleared dungeon, a
boss, a close call: world/banter_manager.fire) and a group mate is in the same place, their active companions join
the pool the ANSWER can come from. Openers stay your own party's, so your game's rhythm is exactly solo's. Banter
lines never name anyone and never assume a shared past (world/banter_manager's rule), so strangers from two parties
answering each other is what they were written for. Relationship scenes and anything romantic stay in each player's
own game: only data/banter/lines.json lines are ever used here.

An exchange with a friend's companion in it goes to the group mates in that place (b_beat), and their game shows the
same two lines when its own banter panel is free and it hasn't just had a beat of its own (so nobody hears twice as
much as solo).
"""
import time

MIN_GAP = 30.0             # seconds since this game's own last beat before a friend's exchange is shown here
MAX_TEXT = 400


def _groups():
    from coop.group import get_groups
    return get_groups()


def crew_near(zone, party=None):
    """[(recruit_id, name, peer id)]: the active companions of group mates in this zone, and any friend's companion
    fighting beside you in a group fight (their characters stand in your party, marked with their owner)."""
    try:
        g = _groups()
        if not g.co.connected or not g.mine():
            return []
        mates = [p for p in g.mates() if p.zone == zone]
    except Exception:                    # noqa: BLE001
        return []
    out, seen = [], set()
    for p in mates:
        for rid, name in getattr(p, "crew", None) or []:
            if (p.id, rid) not in seen:
                seen.add((p.id, rid))
                out.append((rid, name, p.id))
    by_name = {p.name.lower(): p for p in mates}
    for m in (getattr(party, "members", None) or []):
        owner = getattr(m, "_coop_owner", None)
        rid = getattr(m, "recruit_id", None)
        p = by_name.get(str(owner or "").lower())
        if owner and rid and p is not None and (p.id, rid) not in seen:
            seen.add((p.id, rid))
            out.append((rid, getattr(m, "name", rid), p.id))
    return out


def share(lines, zone):
    """Send an exchange to the group mates in this zone."""
    try:
        g = _groups()
        for p in g.mates():
            if p.zone == zone:
                g.co.send_to(p.id, {"t": "b_beat", "lines": [[r, n, t] for r, n, t in lines]})
    except Exception as exc:             # noqa: BLE001
        print(f"co-op banter: {exc}")


class Banter:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups         # injectable for tests (two games in one process); default the game's own
        self.shown = 0
        session.handlers["b_beat"] = self._on_beat

    def _on_beat(self, peer, msg):
        try:
            if peer.id not in {p.id for p in (self._groups or _groups()).mates()}:
                return                    # only your own group's exchanges
        except Exception:                 # noqa: BLE001
            return
        lines = []
        for item in (msg.get("lines") or [])[:2]:
            if isinstance(item, (list, tuple)) and len(item) == 3:
                lines.append((str(item[0])[:60], str(item[1])[:40], str(item[2])[:MAX_TEXT]))
        if not lines:
            return
        from world.banter_manager import get_banter_manager, BanterBeat
        bm = get_banter_manager()
        if bm.current is not None or bm.since_last_beat < MIN_GAP:
            return                        # busy, or just had one: no doubling up
        bm.current = BanterBeat(lines)
        bm.since_last_beat = 0.0
        for rid, _n, txt in lines:
            bm.recent_speakers = (bm.recent_speakers + [rid])[-12:]
            bm.recent_lines = (bm.recent_lines + [txt])[-14:]
        self.shown += 1
        self.at = time.monotonic()


_BANTER = None


def get_banter():
    global _BANTER
    from coop.session import get_session
    co = get_session()
    if _BANTER is None or _BANTER.co is not co:
        _BANTER = Banter(co)
    return _BANTER
