"""Co-op step two: things that change hands between players. Mail first; the trade window and the shared auction
house build on the same ledger (claude/coop_design.md).

NOTHING IS LOST, NOTHING IS DOUBLED. Kyle trusts his friends ("I fully trust my friends. A 100%"), so there are no
cheat checks here, but an item must never vanish because a line dropped at the wrong moment, and never arrive twice
because a message was sent again. So:

  - What you send leaves your bags at once and goes into your LEDGER (data/saves/coop_ledger_<you>.json), which is
    written to disk straight away. It stays there until the other game says it has it.
  - The other game keeps the ids of everything it has taken in, so a message sent twice is taken once (and still
    answered, so the sender can let go of it).
  - A friend who's offline gets it the next time you're both on: the ledger tries again whenever they're connected.

MAIL arrives in the friend's own mailbox as a letter from you, with the items and any gold, at once (a recruit's
parcel takes an hour; a friend's letter goes by the co-op line).
"""
import json
import time
import uuid
from pathlib import Path

LEDGER_DIR = Path("data") / "saves"
RETRY_EVERY = 8.0
KEEP_SEEN = 2000


def _safe(name):
    return "".join(c if c.isalnum() else "_" for c in (name or "nobody"))[:40] or "nobody"


class Exchange:
    def __init__(self, session):
        self.co = session
        self.sm = None
        self.me = None                      # whose ledger is loaded (the character's name)
        self.ledger = {"out": [], "seen": []}
        self._tried = {}
        self._tick_at = 0.0
        session.handlers.update({"mail": self._on_mail, "mail_ack": self._on_mail_ack})
        session.on_peer.append(self._on_peer)

    # ------------------------------------------------------------------ the ledger
    def bind(self, state_manager):
        """Called once a frame from the game: whose game this is, so the right ledger is loaded."""
        self.sm = state_manager
        player = getattr(state_manager, "player", None)
        name = getattr(player, "name", None)
        if name and name != self.me:
            self.me = name
            self._load()

    def _path(self):
        return LEDGER_DIR / f"coop_ledger_{_safe(self.me)}.json"

    def _load(self):
        try:
            self.ledger = json.loads(self._path().read_text(encoding="utf-8"))
        except (OSError, ValueError):
            self.ledger = {}
        self.ledger.setdefault("out", [])
        self.ledger.setdefault("seen", [])

    def _save(self):
        if not self.me:
            return
        try:
            LEDGER_DIR.mkdir(parents=True, exist_ok=True)
            tmp = self._path().with_suffix(".tmp")
            tmp.write_text(json.dumps(self.ledger), encoding="utf-8")
            tmp.replace(self._path())              # whole or not at all, never half a file
        except OSError as exc:
            print(f"co-op ledger: {exc}")

    def _seen(self, mid):
        return mid in self.ledger["seen"]

    def _mark_seen(self, mid):
        self.ledger["seen"].append(mid)
        del self.ledger["seen"][:-KEEP_SEEN]

    def pending_for(self, name):
        n = (name or "").lower()
        return [o for o in self.ledger["out"] if o.get("to", "").lower() == n]

    # ------------------------------------------------------------------ the game's side
    def _party(self):
        return self.sm.get_party() if self.sm is not None else None

    def _mailbox(self):
        from world.market.market import market_of
        m = market_of(self._party())
        return m.mail, m.clock

    def tick(self):
        now = time.monotonic()
        if now - self._tick_at < 1.0 or not self.co.connected or not self.me:
            return
        self._tick_at = now
        for o in list(self.ledger["out"]):
            p = self.co.peer_named(o.get("to"))
            if p is None or now - self._tried.get(o["id"], -1e9) < RETRY_EVERY:
                continue
            self._tried[o["id"]] = now
            if o["kind"] == "mail":
                self.co.send_to(p.id, {"t": "mail", "id": o["id"], "sender": self.me, "subject": o["subject"],
                                       "body": o["body"], "goods": o["goods"], "copper": o["copper"]})

    def _on_peer(self, p):
        # somebody's name just arrived: anything waiting for them goes now
        for o in self.pending_for(p.name):
            self._tried.pop(o["id"], None)
        self._tick_at = 0.0

    # ------------------------------------------------------------------ mail
    def friends(self):
        """Names you can write to: everyone connected now, and anyone with a letter still waiting for them."""
        names = {p.name for p in self.co.peers.values() if p.name}
        names |= {o["to"] for o in self.ledger["out"] if o.get("kind") == "mail"}
        names.discard(self.me)
        return sorted(names, key=str.lower)

    def send_mail(self, to_name, subject, body, goods, copper=0):
        """Post a letter to a friend. The goods have already left the bags and the money the purse; from here the
        ledger holds them until the friend's game has them."""
        o = {"id": uuid.uuid4().hex, "kind": "mail", "to": to_name, "subject": subject or "A letter",
             "body": body or "", "goods": list(goods or []), "copper": int(copper or 0), "at": time.time()}
        self.ledger["out"].append(o)
        self._save()
        self._tick_at = 0.0
        return o["id"]

    def _on_mail(self, peer, msg):
        mid = str(msg.get("id") or "")
        if not mid:
            return
        if not self._seen(mid):
            from world.mail import Letter
            box, now = self._mailbox()
            box.deliver(Letter(str(msg.get("sender") or peer.name)[:40], str(msg.get("subject") or "A letter")[:60],
                               body=str(msg.get("body") or "")[:400], copper=int(msg.get("copper") or 0),
                               goods=list(msg.get("goods") or []), kind="letter", sent_at=now,
                               sender_kind="player", can_return=False))
            self._mark_seen(mid)
            self._save()
            self.co._system(f"A letter from {peer.name} is in your mailbox.")
        self.co.send_to(peer.id, {"t": "mail_ack", "id": mid})

    def _on_mail_ack(self, peer, msg):
        mid = msg.get("id")
        before = len(self.ledger["out"])
        self.ledger["out"] = [o for o in self.ledger["out"] if o["id"] != mid]
        if len(self.ledger["out"]) != before:
            self._save()
            self.co._system(f"{peer.name} has your letter.")


_EX = None


def get_exchange():
    global _EX
    if _EX is None:
        from coop.session import get_session
        _EX = Exchange(get_session())
    return _EX


def parse_money(text):
    """"2g 50s", "2.5", "75s", "120c" -> copper. A bare number is gold. None if it can't be read."""
    import re
    t = (text or "").strip().lower().replace(",", "")
    if not t:
        return 0
    if re.fullmatch(r"\d+(\.\d+)?", t):
        return int(round(float(t) * 10000))
    total, found = 0, False
    for amount, unit in re.findall(r"(\d+)\s*([gsc])", t):
        total += int(amount) * {"g": 10000, "s": 100, "c": 1}[unit]
        found = True
    rest = re.sub(r"(\d+)\s*([gsc])", "", t).strip()
    return total if found and not rest else None
