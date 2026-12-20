"""Co-op step two: things that change hands between players: mail, the trade window and the shared auction house,
all on the same ledger (claude/coop_design.md).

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

THE TRADE WINDOW, face to face like WoW's: up to six things each and some gold, both accept, done.
  - What you put up leaves your bags into the trade (and the ledger), so it can't be sold or drunk half way; Cancel
    puts it back. A game that closes with a trade open puts it all back when it next starts.
  - Any change to either side clears both accepts. An accept names the two offers it agreed to (their revisions),
    so an accept for an older offer never completes a newer one.
  - Whoever accepts SECOND completes the trade at once (it has both accepts); the first completes when that accept
    reaches it. If the line drops in that moment, the first one's half is kept in the ledger as "waiting", and when
    the two games next meet they compare notes (trade_sync): finished on the other side, so finish here; never
    finished there, so everything goes back.

THE SHARED AUCTION HOUSE: your buyout listings go out to your friends now and then (ah_book), and theirs show in
your auction house among everyone else's, marked "(friend)". Buying one holds your gold and asks the seller's game
(ah_buy). Their game checks it's still up, takes it down and pays them as any sale does (by post, less the house's
cut), and answers with the item, which comes to you by post as an auction won. Gone already: your gold comes back.
The buy has its own id, kept in both ledgers, so a resend after a lost answer is answered the same way and never
sells the thing twice. Friends' listings are buyout only (a bid would have to wait days for a game that may be off).
"""
MAX_TRADE = 6
BOOK_EVERY = 15.0         # seconds between sending your listings to friends
TRADE_RANGE = 12          # tiles: you trade with someone standing near you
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
        session.handlers.update({"ah_book": self._on_ah_book, "ah_buy": self._on_ah_buy, "ah_sold": self._on_ah_sold,
                                 "ah_fail": self._on_ah_fail})
        #: friends' listings: name -> {market: [listing dict]}, and Auction objects built from them
        self.friend_books = {}
        self._friend_auctions = {}
        self._book_at = 0.0
        self._book_sig = None
        session.handlers.update({"mail": self._on_mail, "mail_ack": self._on_mail_ack,
                                 "trade_req": self._on_trade_req, "trade_reply": self._on_trade_reply,
                                 "trade_offer": self._on_trade_offer, "trade_accept": self._on_trade_accept,
                                 "trade_cancel": self._on_trade_cancel, "trade_sync": self._on_trade_sync,
                                 "trade_sync_reply": self._on_trade_sync_reply,
                                 "town_cut": self._on_cut, "town_cut_ack": self._on_cut_ack})
        #: the trade in progress, or None: see the TRADE section
        self.trade = None
        #: a friend's request waiting for an answer: (peer id, name, tid)
        self.asked = None
        #: lines for the trade window ("Marco accepted the trade.")
        self.trade_note = ""
        session.on_peer.append(self._on_peer)
        session.on_lost.append(self.lost)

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
        self.ledger.setdefault("done", [])        # trades this game completed: [tid, peer name, when]
        self.ledger.setdefault("waiting", [])     # trades accepted here, not yet known to be done there
        self.ledger.setdefault("ah_buys", {})     # buy id -> what you're buying from a friend, gold held
        self.ledger.setdefault("ah_done", {})     # buy id -> the answer this game gave (so a resend gets the same)
        self.ledger.setdefault("craft_sent", [])  # craft requests a friend's game has, not made yet (coop/crafting)
        self.ledger.setdefault("craft_pulled", [])   # craft requests you pulled back: anything for them is turned away
        self.trade = None
        # a trade still open when the game last closed: everything put up goes back
        held = self.ledger.pop("open_trade", None)
        if held:
            self._return_goods(held.get("goods") or [], held.get("copper", 0), "a trade that never finished")
            self._save()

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
                                       "body": o["body"], "goods": o["goods"], "copper": o["copper"],
                                       "craft": o.get("craft")})
            elif o["kind"] == "craft":           # crafting for a friend (coop/crafting.py)
                self.co.send_to(p.id, {"t": "cr_req", "id": o["id"], "sender": self.me, "prof": o["prof"],
                                       "recipe": o["recipe"], "name": o["name"], "goods": o["goods"]})
            elif o["kind"] == "pull":            # a craft request pulled back (coop/crafting.py)
                self.co.send_to(p.id, {"t": "cr_pull", "id": o["id"], "craft": o["craft"], "sender": self.me})
            elif o["kind"] == "cut":
                self.co.send_to(p.id, {"t": "town_cut", "id": o["id"], "sender": self.me, "copper": o["copper"],
                                       "shop": o.get("shop", ""), "what": o.get("what", "")})
        for bid_id, b in list(self.ledger["ah_buys"].items()):
            p = self.co.peer_named(b["seller"])
            if p is None or now - self._tried.get(bid_id, -1e9) < RETRY_EVERY:
                continue
            self._tried[bid_id] = now
            self.co.send_to(p.id, {"t": "ah_buy", "bid": bid_id, "aid": b["aid"], "market": b["market"],
                                   "price": b["price"], "buyer": self.me})
        self._send_book(now)

    def _on_peer(self, p):
        # somebody's name just arrived: anything waiting for them goes now
        for o in self.pending_for(p.name):
            self._tried.pop(o["id"], None)
        self._tick_at = 0.0
        self._book_sig = None                                # and our listings go to them soon
        # and any trade left waiting with them gets settled
        for w in self.ledger.get("waiting", []):
            if w["peer"].lower() == p.name.lower():
                self.co.send_to(p.id, {"t": "trade_sync", "tid": w["tid"]})

    # ------------------------------------------------------------------ mail
    def friends(self):
        """Names you can write to: everyone connected now, and anyone with a letter still waiting for them."""
        names = {p.name for p in self.co.peers.values() if p.name}
        names |= {o["to"] for o in self.ledger["out"] if o.get("kind") == "mail"}
        names.discard(self.me)
        return sorted(names, key=str.lower)

    def send_mail(self, to_name, subject, body, goods, copper=0, craft=None):
        """Post a letter to a friend. The goods have already left the bags and the money the purse; from here the
        ledger holds them until the friend's game has them. `craft` is the craft request it answers, if any."""
        o = {"id": uuid.uuid4().hex, "kind": "mail", "to": to_name, "subject": subject or "A letter",
             "body": body or "", "goods": list(goods or []), "copper": int(copper or 0), "at": time.time()}
        if craft:
            o["craft"] = str(craft)
        self.ledger["out"].append(o)
        self._save()
        self._tick_at = 0.0
        return o["id"]

    def _on_mail(self, peer, msg):
        mid = str(msg.get("id") or "")
        if not mid:
            return
        craft = str(msg.get("craft") or "")
        if not self._seen(mid) and craft and craft in self.ledger.get("craft_pulled", []):
            # the answer to a craft request you pulled back (the friend's game made it, or sent it back, before the
            # pull-back reached it): your materials are already back with you, so what came from them is turned
            # away rather than doubled
            self._mark_seen(mid)
            self._save()
            what = str(msg.get("subject") or "").split(": ", 1)[-1][:60] or "it"
            self.co._system(f"{peer.name} had already answered your request for {what} before your pull-back "
                            f"reached them. You got your materials back, so nothing more comes with it.")
        elif not self._seen(mid):
            if craft:
                self.ledger["craft_sent"] = [c for c in self.ledger.get("craft_sent", []) if c["id"] != craft]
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


    # ------------------------------------------------------------------ a friend's town's share (world/town/visit.py)
    def send_cut(self, to_name, copper, shop="", what=""):
        """The owner's share of what you just spent at their town's shops. On the ledger like a letter: kept until
        their game says it has it, and taken once however often it's sent."""
        o = {"id": uuid.uuid4().hex, "kind": "cut", "to": to_name, "copper": int(copper), "shop": shop[:40],
             "what": what[:60], "at": time.time()}
        self.ledger["out"].append(o)
        self._save()
        self._tick_at = 0.0
        return o["id"]

    def _on_cut(self, peer, msg):
        mid = str(msg.get("id") or "")
        if not mid:
            return
        if not self._seen(mid):
            copper = max(0, int(msg.get("copper") or 0))
            party = self._party()
            if party is None:
                return                       # no game loaded to pay: not acked, so it's sent again
            party.add_currency(copper)
            who = str(msg.get("sender") or peer.name)[:40]
            shop, what = str(msg.get("shop") or "")[:40], str(msg.get("what") or "")[:60]
            from world.town.rent import money
            from world.town.state import own_town
            line = (f"{who} bought {what} from {shop} while visiting, and the town's share of {money(copper)} is "
                    f"in your purse." if what and shop else
                    f"{who} shopped here while visiting, and the town's share of {money(copper)} is in your purse.")
            own_town().news.append(line)
            del own_town().news[:-30]
            self._mark_seen(mid)
            self._save()
            self.co._system(f"{who} spent money in your town. Your share is {money(copper)}.")
        self.co.send_to(peer.id, {"t": "town_cut_ack", "id": mid})

    def _on_cut_ack(self, peer, msg):
        mid = msg.get("id")
        before = len(self.ledger["out"])
        self.ledger["out"] = [o for o in self.ledger["out"] if o["id"] != mid]
        if len(self.ledger["out"]) != before:
            self._save()

    # ------------------------------------------------------------------ the trade window
    def _player(self):
        return getattr(self.sm, "player", None)

    def _hold(self):
        """Mirror what's put up into the ledger, so a crash gives it back."""
        if self.trade is None:
            self.ledger.pop("open_trade", None)
        else:
            self.ledger["open_trade"] = {"tid": self.trade["tid"], "peer": self.trade["name"],
                                         "goods": self.trade["mine"], "copper": 0}
        self._save()

    def _return_goods(self, goods, copper, why):
        """Back into the bags, or by letter to yourself where the bags are full."""
        from world.market import goods as G
        player = self._player()
        left = [g for g in goods if player is None or not G.give(player, g)]
        if copper and self.sm is not None:
            self._party().add_currency(copper)
        if left and self.sm is not None:
            from world.mail import Letter
            box, now = self._mailbox()
            box.deliver(Letter("Trade", "Returned to you", body=f"These came back from {why}; your bags were full.",
                               goods=left, kind="returned", sent_at=now, sender_kind="system"))

    def near(self, peer):
        """Can you trade with them: same zone, a few steps away, not busy."""
        try:
            from core.game_states import GameState
            zm = getattr(self.sm.states.get(GameState.OVERWORLD), "zone_manager", None)
            zone = zm.current_zone.name
            x, y = zm.get_player_pos()
        except Exception:                                    # noqa: BLE001
            return True                                      # no world to measure in (a test): allow
        return peer.zone == zone and max(abs(peer.x - x), abs(peer.y - y)) <= TRADE_RANGE

    def ask_trade(self, peer):
        """Ask a friend to trade. A line explaining why not, or None."""
        if self.trade is not None:
            return "You're already trading."
        if peer.busy:
            return f"{peer.name} is {peer.busy}."
        if not self.near(peer):
            return f"{peer.name} is too far away to trade with."
        tid = uuid.uuid4().hex
        self.trade = {"tid": tid, "pid": peer.id, "name": peer.name, "open": False, "mine": [], "copper": 0,
                      "theirs": [], "their_copper": 0, "rev": 0, "their_rev": 0, "i_ok": None, "they_ok": None}
        self.trade_note = f"Waiting for {peer.name} to answer..."
        self.co.send_to(peer.id, {"t": "trade_req", "tid": tid, "name": self.me})
        return None

    def answer(self, yes):
        """Answer a friend's request."""
        if not self.asked:
            return
        pid, name, tid = self.asked
        self.asked = None
        if yes and self.trade is None:
            self.trade = {"tid": tid, "pid": pid, "name": name, "open": True, "mine": [], "copper": 0,
                          "theirs": [], "their_copper": 0, "rev": 0, "their_rev": 0, "i_ok": None, "they_ok": None}
            self.trade_note = ""
            self._hold()
            self.co.send_to(pid, {"t": "trade_reply", "tid": tid, "ok": True})
        else:
            self.co.send_to(pid, {"t": "trade_reply", "tid": tid, "ok": False})

    def put_up(self, obj):
        """Put a thing from your bags into the trade."""
        from world.market import goods as G
        t = self.trade
        if t is None or not t["open"]:
            return "There's no trade open."
        ok, why = G.can_trade(obj)
        if not ok:
            return why
        if len(t["mine"]) >= MAX_TRADE:
            return f"A trade holds up to {MAX_TRADE} items on each side."
        g = G.take(self._player(), obj)
        if g is None:
            return "That can't be traded."
        t["mine"].append(g)
        self._offer_changed()
        return None

    def take_back(self, index):
        from world.market import goods as G
        t = self.trade
        if t is None or not (0 <= index < len(t["mine"])):
            return
        g = t["mine"].pop(index)
        if not G.give(self._player(), g):
            t["mine"].insert(index, g)
            return
        self._offer_changed()

    def set_copper(self, copper):
        t = self.trade
        if t is None:
            return
        party = self._party()
        copper = max(0, min(int(copper or 0), int(getattr(party, "copper", 0) or 0)))
        if copper != t["copper"]:
            t["copper"] = copper
            self._offer_changed()

    def _offer_changed(self):
        t = self.trade
        t["rev"] += 1
        t["i_ok"] = t["they_ok"] = None
        self._hold()
        self.co.send_to(t["pid"], {"t": "trade_offer", "tid": t["tid"], "rev": t["rev"], "goods": t["mine"],
                                   "copper": t["copper"]})

    def accept(self):
        t = self.trade
        if t is None or not t["open"]:
            return
        if int(getattr(self._party(), "copper", 0) or 0) < t["copper"]:
            self.trade_note = "You don't have the gold you offered any more."
            return
        t["i_ok"] = (t["rev"], t["their_rev"])
        self.co.send_to(t["pid"], {"t": "trade_accept", "tid": t["tid"], "mine": t["rev"], "theirs": t["their_rev"]})
        self._maybe_finish()

    def cancel(self, why=None, tell=True):
        t = self.trade
        if t is None:
            return
        self.trade = None
        self._return_goods(t["mine"], 0, "the trade")
        self._hold()
        if tell:
            self.co.send_to(t["pid"], {"t": "trade_cancel", "tid": t["tid"]})
        self.trade_note = why or "The trade was cancelled."
        self.co._system(self.trade_note)

    def _agreed(self):
        t = self.trade
        return t and t["i_ok"] and t["they_ok"] and t["i_ok"] == (t["rev"], t["their_rev"]) and \
            t["they_ok"] == (t["their_rev"], t["rev"])

    def _maybe_finish(self):
        """Both accepted the same two offers: finish. The second to accept gets here first, on its own accept."""
        t = self.trade
        if not self._agreed():
            return
        self._finish(t)

    def _finish(self, t):
        from world.market import goods as G
        party = self._party()
        if t["copper"]:
            party.remove_currency(t["copper"])
        if t["their_copper"]:
            party.add_currency(t["their_copper"])
        player = self._player()
        left = [g for g in t["theirs"] if not G.give(player, g)]
        if left:
            from world.mail import Letter
            box, now = self._mailbox()
            box.deliver(Letter(t["name"], "From your trade", body="Your bags were full, so the rest came by post.",
                               goods=left, kind="letter", sent_at=now, sender_kind="player"))
        self.ledger["done"].append([t["tid"], t["name"], time.time()])
        del self.ledger["done"][:-200]
        self.ledger["waiting"] = [w for w in self.ledger["waiting"] if w["tid"] != t["tid"]]
        self.trade = None
        self.ledger.pop("open_trade", None)
        self._save()
        self.trade_note = f"Your trade with {t['name']} is done."
        self.co._system(self.trade_note)
        # a finished trade is saved at once, so a crash a minute later can't undo one side of it
        if hasattr(self.sm, "save_game") and getattr(self.sm, "current_save_file", None):
            try:
                self.sm.save_game()
            except Exception as exc:                         # noqa: BLE001
                print(f"co-op: saving after a trade: {exc}")

    # the other side
    def _on_trade_req(self, peer, msg):
        if self.trade is not None or self.asked is not None:
            self.co.send_to(peer.id, {"t": "trade_reply", "tid": msg.get("tid"), "ok": False, "busy": True})
            return
        self.asked = (peer.id, peer.name, str(msg.get("tid")))

    def _on_trade_reply(self, peer, msg):
        t = self.trade
        if t is None or t["tid"] != msg.get("tid"):
            return
        if msg.get("ok"):
            t["open"] = True
            self.trade_note = ""
            self._hold()
        else:
            self.trade = None
            self.trade_note = f"{peer.name} is busy." if msg.get("busy") else f"{peer.name} said no."
            self.co._system(self.trade_note)

    def _on_trade_offer(self, peer, msg):
        t = self.trade
        if t is None or t["tid"] != msg.get("tid"):
            return
        t["theirs"] = list(msg.get("goods") or [])[:MAX_TRADE]
        t["their_copper"] = max(0, int(msg.get("copper") or 0))
        t["their_rev"] = int(msg.get("rev") or 0)
        t["i_ok"] = t["they_ok"] = None

    def _on_trade_accept(self, peer, msg):
        t = self.trade
        if t is None or t["tid"] != msg.get("tid"):
            return
        t["they_ok"] = (int(msg.get("mine") or 0), int(msg.get("theirs") or 0))
        self.trade_note = f"{peer.name} accepted the trade."
        if t["i_ok"] and self._agreed():
            self._finish(t)
        # otherwise they're waiting on our accept; if the line drops after we accepted, lost() keeps us "waiting"

    def _on_trade_cancel(self, peer, msg):
        t = self.trade
        if t is not None and t["tid"] == msg.get("tid"):
            self.cancel(f"{peer.name} cancelled the trade.", tell=False)
        if self.asked and self.asked[2] == msg.get("tid"):
            self.asked = None

    # ------------------------------------------------------------------ the shared auction house
    def _market(self):
        from world.market.market import market_of
        return market_of(self._party())

    def _send_book(self, now):
        """Your buyout listings, to everyone, when they've changed or every BOOK_EVERY seconds."""
        try:
            m = self._market()
        except Exception:                                    # noqa: BLE001
            return
        book = {}
        for mk in getattr(m, "books", {}):
            rows = []
            for a in m.my_auctions(mk):
                if not a.buyout:
                    continue
                good = m.good_of(a)
                if good is None:
                    continue
                rows.append({"aid": a.id, "name": a.name, "qty": a.qty, "buyout": a.buyout, "level": a.level,
                             "rarity": a.rarity, "cat": a.cat, "sub": a.sub, "mkey": a.mkey, "ikey": a.ikey,
                             "kind": a.kind, "icon": a.icon, "left": max(0.0, a.ends_at - m.clock), "good": good})
            if rows:
                book[mk] = rows
        sig = json.dumps(book, sort_keys=True, default=str)
        if sig == self._book_sig and now - self._book_at < BOOK_EVERY:
            return
        self._book_sig, self._book_at = sig, now
        self.co.send_all({"t": "ah_book", "name": self.me, "book": book})

    def _on_ah_book(self, peer, msg):
        self.friend_books[peer.name] = dict(msg.get("book") or {})
        self._friend_auctions.pop(peer.name, None)

    def friend_auctions(self, market):
        """Friends' listings in this market, as Auction objects the auction screen can show."""
        from world.market.market import Auction
        try:
            clock = self._market().clock
        except Exception:                                    # noqa: BLE001
            clock = 0.0
        online = {p.name for p in self.co.peers.values()}
        out = []
        for name, book in list(self.friend_books.items()):
            if name not in online:
                continue
            cache = self._friend_auctions.setdefault(name, {})
            for row in book.get(market, []):
                key = f"coop:{name}:{row['aid']}"
                a = cache.get(key)
                if a is None:
                    a = cache[key] = Auction(
                        id=key, market=market, seller=f"{name} (friend)", seller_id="coop:" + name,
                        src={"good": row["good"], "aid": row["aid"]}, qty=row.get("qty", 1), min_bid=row["buyout"],
                        buyout=row["buyout"],
                        bid=0, posted_at=clock, ends_at=clock + float(row.get("left", 24)), name=row["name"],
                        level=row.get("level"), rarity=row.get("rarity"), cat=row.get("cat"), sub=row.get("sub"),
                        mkey=row.get("mkey"), ikey=row.get("ikey"), kind=row.get("kind"), icon=row.get("icon"))
                if self._bought(key):
                    continue
                out.append(a)
        return out

    def _bought(self, key):
        return any(f"coop:{b['seller']}:{b['aid']}" == str(key) for b in self.ledger["ah_buys"].values())

    def friend_auction(self, key):
        for name, cache in self._friend_auctions.items():
            if key in cache:
                return cache[key]
        return None

    def buy_friend(self, a):
        """Buy a friend's listing: hold the gold, ask their game. (ok, message)."""
        name = a.seller_id[5:]
        p = self.co.peer_named(name)
        if p is None:
            return False, f"{name} isn't on any more."
        party = self._party()
        if party.copper < a.buyout:
            return False, "You don't have that much."
        if self._bought(a.id):
            return False, "You've already asked for that one."
        party.remove_currency(a.buyout)
        bid_id = uuid.uuid4().hex
        self.ledger["ah_buys"][bid_id] = {"seller": name, "aid": a.src["aid"], "market": a.market,
                                          "price": a.buyout, "name": a.name, "qty": a.qty}
        self._save()
        self._tried.pop(bid_id, None)
        self._tick_at = 0.0
        return True, f"Buying {a.name} from {name}. It'll be in your mail in a moment."

    def _on_ah_buy(self, peer, msg):
        bid_id = str(msg.get("bid") or "")
        if not bid_id:
            return
        done = self.ledger["ah_done"].get(bid_id)
        if done is None:
            m = self._market()
            mk = msg.get("market")
            a = m.books.get(mk, {}).get(msg.get("aid")) if mk in getattr(m, "books", {}) else None
            if a is None or not a.mine or a.buyout != int(msg.get("price") or -1):
                done = {"ok": False, "why": "It had already sold or been taken down."}
            else:
                good = m.good_of(a)
                m._remove(a)
                m._pay_seller(a, a.buyout, f"{peer.name} (friend)")
                done = {"ok": True, "good": good, "name": a.name, "qty": a.qty, "price": a.buyout,
                        "house": mk}
                self.co._system(f"{peer.name} bought your {a.name}. The gold's in your mail.")
            self.ledger["ah_done"][bid_id] = done
            while len(self.ledger["ah_done"]) > 300:
                self.ledger["ah_done"].pop(next(iter(self.ledger["ah_done"])))
            self._save()
            self._book_sig = None                            # the listing's gone: tell everyone soon
        if done["ok"]:
            self.co.send_to(peer.id, {"t": "ah_sold", "bid": bid_id, "good": done["good"]})
        else:
            self.co.send_to(peer.id, {"t": "ah_fail", "bid": bid_id, "why": done["why"]})

    def _on_ah_sold(self, peer, msg):
        b = self.ledger["ah_buys"].pop(str(msg.get("bid") or ""), None)
        if b is None:
            return                                           # already settled: a resend's answer
        from world.market.market import MARKETS
        from world.mail import Letter
        box, now = self._mailbox()
        nm = b["name"] + (f" ({b['qty']})" if b.get("qty", 1) > 1 else "")
        box.deliver(Letter(MARKETS.get(b["market"], {}).get("name", "Auction House"), f"Auction won: {nm}",
                           body=f"You bought {nm} from {b['seller']}.", goods=[msg.get("good")] if msg.get("good") else [],
                           kind="auction_won", sent_at=now, sender_kind="auction"))
        self._save()
        self.co._system(f"You bought {b['name']} from {b['seller']}. It's in your mail.")

    def _on_ah_fail(self, peer, msg):
        b = self.ledger["ah_buys"].pop(str(msg.get("bid") or ""), None)
        if b is None:
            return
        self._party().add_currency(b["price"])
        self._save()
        self.co._system(f"You couldn't buy {b['name']} from {b['seller']}. {msg.get('why') or 'It was already gone.'} "
                         f"Your gold is back.")

    def lost(self, peer_id):
        """The friend's game dropped. A trade we'd accepted waits in the ledger to be settled when they're back; one
        we hadn't is simply cancelled."""
        p = self.co.peers.get(peer_id)
        if p is not None:
            self.friend_books.pop(p.name, None)
            self._friend_auctions.pop(p.name, None)
        t = self.trade
        if self.asked and self.asked[0] == peer_id:
            self.asked = None
        if t is None or t["pid"] != peer_id:
            return
        if t["i_ok"] and t["i_ok"] == (t["rev"], t["their_rev"]):
            self.ledger["waiting"].append({"tid": t["tid"], "peer": t["name"], "mine": t["mine"],
                                           "copper": t["copper"], "theirs": t["theirs"],
                                           "their_copper": t["their_copper"]})
            self.trade = None
            self.ledger.pop("open_trade", None)
            self._save()
            self.co._system(f"You lost touch with {t['name']} in the middle of the trade. It'll be settled as soon as you're "
                            f"both on again.")
        else:
            self.cancel(f"You lost touch with {t['name']}, so the trade was cancelled.", tell=False)

    def _on_trade_sync(self, peer, msg):
        tid = msg.get("tid")
        done = any(d[0] == tid for d in self.ledger["done"])
        self.co.send_to(peer.id, {"t": "trade_sync_reply", "tid": tid, "done": done})

    def _on_trade_sync_reply(self, peer, msg):
        tid = msg.get("tid")
        w = next((w for w in self.ledger["waiting"] if w["tid"] == tid), None)
        if w is None:
            return
        if msg.get("done"):
            self._finish({"tid": tid, "name": w["peer"], "copper": w["copper"], "theirs": w["theirs"],
                          "their_copper": w["their_copper"], "mine": w["mine"]})
            self.co._system(f"The trade with {w['peer']} that the line cut off went through after all.")
        else:
            self.ledger["waiting"] = [x for x in self.ledger["waiting"] if x["tid"] != tid]
            self._return_goods(w["mine"], 0, f"the trade with {w['peer']} that the line cut off")
            self._save()
            self.co._system(f"The trade with {w['peer']} that the line cut off never finished, so your things are back.")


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
