"""Speed runs with friends (co-op #26, claude/coop_design.md).

The times are kept by world/speedruns.py, solo and group apart. Here: a new best is told to your group mates in chat
(sr {key, seconds, group}), and your bests ride on your profile stats (coop/profile.py "speed") so every friend, here
or not, shows on the Leaderboard's Speed runs view with their last known times.
"""
import re

#: a key as world/speedruns writes them
KEY = re.compile(r"^(dungeon\|[^|]{1,60}\|(normal|heroic|mythic|timewalking)|raid\|[a-z0-9_]{1,40}|"
                 r"unmapped\|(five|25|50|100)\|(levelling|60))$")
MAX_KEYS = 300
MAX_SECONDS = 7 * 24 * 3600


def clean(speed):
    """A friend's bests, checked: {key: {"solo": s, "group": s}}."""
    out = {}
    if not isinstance(speed, dict):
        return out
    for k, v in speed.items():
        if len(out) >= MAX_KEYS:
            break
        if not isinstance(k, str) or not KEY.match(k) or not isinstance(v, dict):
            continue
        rec = {}
        for slot in ("solo", "group"):
            try:
                t = float(v[slot])
            except (KeyError, TypeError, ValueError):
                continue
            if 0 < t < MAX_SECONDS:
                rec[slot] = round(t, 1)
        if rec:
            out[k] = rec
    return out


def tell(key, seconds, group):
    from coop.group import get_groups
    g = get_groups()
    if not g.co.connected:
        return
    for p in g.mates():
        g.co.send_to(p.id, {"t": "sr", "key": key, "seconds": round(float(seconds), 1), "group": bool(group)})


class SpeedChat:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups          # injectable for tests (two games in one process)
        session.handlers["sr"] = self._on_best

    def _g(self):
        if self._groups is not None:
            return self._groups
        from coop.group import get_groups
        return get_groups()

    def _on_best(self, peer, msg):
        if peer.id not in {p.id for p in self._g().mates()}:
            return
        key = str(msg.get("key") or "")
        if not KEY.match(key):
            return
        try:
            secs = float(msg.get("seconds"))
        except (TypeError, ValueError):
            return
        if not 0 < secs < MAX_SECONDS:
            return
        from world.speedruns import label, clock, bests
        slot = "group" if msg.get("group") else "solo"
        own = (bests().get(key) or {}).get(slot)
        how = " with a group" if slot == "group" else ""
        line = f"{peer.name} set a new best on {label(key)}{how}: {clock(secs)}."
        if own is not None and secs < own:
            line += f" That beats yours by {clock(own - secs)}."
        elif own is not None and secs == own:
            line += " That ties yours."
        elif own is not None:
            line += f" Yours is still faster at {clock(own)}."
        self.co._system(line)


_SC = None


def get_speed_chat():
    global _SC
    from coop.session import get_session
    co = get_session()
    if _SC is None or _SC.co is not co:
        _SC = SpeedChat(co)
    return _SC
