"""Map pings in co-op: right-click a spot on the zone map or the world map and every friend sees a gold ring there
for a few seconds, on their maps and on the ground if they're in that zone (ui/coop_maps.py draws them).

Kyle's answers (claude/coop_design.md): "map pings and friends on the map". A ping is a zone and a tile. The host
lets each player send at most session.PING_BURST every few seconds, and this side keeps at most one ping a second
from you, so nobody can paint everyone's map.
"""
import time

LASTS = 8.0                # seconds a ping shows
KEEP = 12                  # pings kept at once
MINE_EVERY = 1.0           # your own: at most one a second


class Pings:
    def __init__(self, session):
        self.co = session
        self.live = []                  # [(when, name, zone, x, y, mine)]
        self._last = 0.0
        session.handlers["mping"] = self._on_ping

    def ping(self, zone, x, y):
        """Ping (zone, tile). A line to show when it can't go, else None."""
        co = self.co
        if not co.connected:
            return "Pings only work in co-op. Host or join a game first."
        now = time.monotonic()
        if now - self._last < MINE_EVERY:
            return None
        self._last = now
        try:
            x, y = int(x), int(y)
        except (TypeError, ValueError):
            return None
        self._add(now, co._name or "You", str(zone), x, y, True)
        co.send_all({"t": "mping", "zone": str(zone)[:80], "x": x, "y": y})
        return None

    def _on_ping(self, peer, msg):
        try:
            zone, x, y = str(msg.get("zone") or "")[:80], int(msg.get("x")), int(msg.get("y"))
        except (TypeError, ValueError):
            return
        if not zone or not (0 <= x < 4096 and 0 <= y < 4096):
            return
        self._add(time.monotonic(), peer.name, zone, x, y, False)
        self.co._system(f"{peer.name} pinged {zone}.")

    def _add(self, when, name, zone, x, y, mine):
        self.live.append((when, name, zone, x, y, mine))
        del self.live[:-KEEP]

    def current(self, zone=None):
        """The pings still showing: [(age 0..1, name, zone, x, y, mine)], for one zone or all."""
        now = time.monotonic()
        self.live = [p for p in self.live if now - p[0] < LASTS]
        return [((now - w) / LASTS, n, z, x, y, m) for w, n, z, x, y, m in self.live if zone is None or z == zone]


_PINGS = None


def get_pings():
    global _PINGS
    from coop.session import get_session
    co = get_session()
    if _PINGS is None or _PINGS.co is not co:
        _PINGS = Pings(co)
    return _PINGS
