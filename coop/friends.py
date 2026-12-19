"""Co-op friends: the people you play with, kept on this computer for all your characters
(data/saves/coop_friends.json).

Kyle's answers (claude/coop_design.md, question 29): a friends list with one-click join, and an alert when a friend
comes online. With no server, "online" means "in the game you're connected to", so the alert comes the moment a
friend joins your game or you join theirs. The address of every game you've joined is kept against its host's name,
so a friend who hosts can be joined again with one click.
"""
import json
import time
from pathlib import Path

PATH = Path("data") / "saves" / "coop_friends.json"


class Friends:
    def __init__(self, path=None):
        self.path = Path(path) if path else PATH
        self.friends = {}            # lower name -> {"name", "address", "added", "seen"}
        self.hosts = {}              # lower name -> address of the last game of theirs you joined
        self._load()

    def _load(self):
        try:
            d = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            d = {}
        self.friends = {k.lower(): v for k, v in (d.get("friends") or {}).items()}
        self.hosts = {k.lower(): v for k, v in (d.get("hosts") or {}).items()}

    def save(self):
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps({"friends": self.friends, "hosts": self.hosts}, indent=1), encoding="utf-8")
            tmp.replace(self.path)
        except OSError as exc:
            print(f"co-op friends: {exc}")

    # ------------------------------------------------------------------
    def is_friend(self, name):
        return (name or "").lower() in self.friends

    def add(self, name, address=None):
        name = (name or "").strip()
        if not name:
            return False
        f = self.friends.setdefault(name.lower(), {"name": name, "address": "", "added": time.time(), "seen": 0})
        f["name"] = name
        if address:
            f["address"] = address.strip()
        elif not f.get("address") and name.lower() in self.hosts:
            f["address"] = self.hosts[name.lower()]
        self.save()
        return True

    def remove(self, name):
        if self.friends.pop((name or "").lower(), None) is not None:
            self.save()

    def note_host(self, name, address):
        """You joined `name`'s game at `address`: remembered, and a friend's join address kept up to date."""
        if not name or not address:
            return
        self.hosts[name.lower()] = address
        f = self.friends.get(name.lower())
        if f is not None:
            f["address"] = address
        self.save()

    def seen(self, name):
        f = self.friends.get((name or "").lower())
        if f is not None:
            f["seen"] = time.time()
            self.save()

    def listing(self):
        return sorted(self.friends.values(), key=lambda f: f["name"].lower())


def ago(t):
    """"just now", "5 minutes ago", "3 days ago"."""
    if not t:
        return "never"
    s = max(0, time.time() - t)
    for unit, n in (("day", 86400), ("hour", 3600), ("minute", 60)):
        if s >= n:
            k = int(s // n)
            return f"{k} {unit}{'' if k == 1 else 's'} ago"
    return "just now"


_FRIENDS = None


def get_friends():
    global _FRIENDS
    if _FRIENDS is None:
        _FRIENDS = Friends()
        from coop.session import get_session
        co = get_session()

        def online(p):
            if _FRIENDS.is_friend(p.name):
                _FRIENDS.seen(p.name)
                co._system(f"Your friend {p.name} is online.")
                co.toasts.append((f"{p.name} is online", (255, 222, 140)))
            if co.mode == "client" and getattr(co, "host_name", None) == p.name:
                _FRIENDS.note_host(p.name, co.address)

        co.on_peer.append(online)
    return _FRIENDS
