"""Co-op, step one: see each other, talk, and the connection itself.

Kyle, 19 Dec 2026: "is there any chance I'd be ever able to play this with a friend on different computers", then
"Kind of like wow where we can do our own shit but group up etc. Then combat is still 5 people.. 2 real players and
3 recruits etc. But he could have his own team of 5 or join mine. Or I join his", then "Make it allow for more
people. Up to 10? Or what works". Design notes: claude/coop_design.md.

HOW IT HANGS TOGETHER. Everyone plays their own game with their own save, quests, shops and bank; nothing in the
world is shared. What the games tell each other is only who you are, where you're standing and what you look like
(a few times a second), and what you say in chat. When you're in the same zone you see each other walking about.

ONE GAME HOSTS, the rest join it (a hub): the host's game accepts up to nine others and passes each player's news on
to everyone else. Nobody needs a server. Over the internet the easy way is Tailscale (free): it puts the computers
on one private network, so a friend joins the host's Tailscale address. On the same Wi-Fi the local address works.

THE WIRE is one JSON object per line over TCP. Every message carries "t" (its kind) and the host stamps "from" (the
sender's player id) on anything it passes on. Kinds:
  hello  {v, id, name}            first thing each side sends; a different protocol version is turned away
  welcome {id, players}           host -> a new joiner: their id is accepted, and who's already here
  look   {name, level, cls, race, gender, variant, worn}
  pos    {zone, x, y, f, busy}    where they stand; busy = in a battle, a shop, a menu
  chat   {text}
  leave  {}                       a player left (host -> everyone), or a joiner saying goodbye
  ping   {}                       every two seconds; ten seconds of silence and the link is called lost
  full   {}                       host -> a joiner when ten are already playing

THREADS. Sockets live on background threads and only ever touch queues; everything the game sees happens on the
main thread in tick(), so no game code is ever called from a socket thread.
"""
import json
import queue
import socket
import threading
import time
import uuid

PROTOCOL = 1
PORT = 47231
MAX_PLAYERS = 10                 # the host and nine friends (Kyle: "Up to 10?")
PING_EVERY = 2.0
LOST_AFTER = 10.0
POS_EVERY = 0.125                # eight times a second while you're moving
POS_IDLE = 1.0                   # once a second standing still
CHAT_KEEP = 60
CHAT_MAX_LEN = 200
#: SMOOTH FIRST (Kyle: "stable and not a lag fest"). A frame handles at most this many messages; a burst waits for
#: the next frame instead of stalling this one. Normal play is a few dozen a second for ten players.
DRAIN_PER_FRAME = 250
#: chat lines a player may send in CHAT_WINDOW seconds; the hub drops the rest, so nobody can flood everyone's game
CHAT_BURST = 6
CHAT_WINDOW = 5.0
#: map pings a player may send in CHAT_WINDOW seconds (coop/pings.py)
PING_BURST = 4


_FLUSH_THEN_CLOSE = object()


class Line(tuple):
    """A chat line: (when, name, text, kind), plus .links (coop/links.py) for the gear, recipes and professions in
    it. Still a 4-tuple, so everything that reads chat unpacks it as before."""
    links = ()


def _line(when, name, text, kind, links=None):
    line = Line((when, name, text, kind))
    if links:
        line.links = links
    return line


class _Conn:
    """One TCP connection: a reader thread that turns lines into dicts on `inbox`, and a writer thread that sends
    whatever is put on `outbox`."""

    def __init__(self, sock, inbox, tag):
        self.sock = sock
        self.inbox = inbox
        self.tag = tag                     # who this connection is, as the owner knows it
        self.outbox = queue.Queue()
        self.alive = True
        self.heard = time.monotonic()
        self.player_id = None
        sock.settimeout(1.0)
        threading.Thread(target=self._read, daemon=True).start()
        threading.Thread(target=self._write, daemon=True).start()

    def send(self, msg):
        if self.alive:
            self.outbox.put(msg)

    def finish(self):
        """Close once everything already queued has gone out (a "full" or "refused" has to arrive before the line
        drops)."""
        if self.alive:
            self.outbox.put(_FLUSH_THEN_CLOSE)

    def close(self):
        if not self.alive:
            return
        self.alive = False
        self.outbox.put(None)
        try:
            self.sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass

    def _read(self):
        buf = b""
        while self.alive:
            try:
                data = self.sock.recv(65536)
            except socket.timeout:
                continue
            except OSError:
                break
            if not data:
                break
            buf += data
            if len(buf) > 1 << 20:          # a megabyte without a newline is not a friend's game
                break
            while b"\n" in buf:
                line, buf = buf.split(b"\n", 1)
                if not line.strip():
                    continue
                try:
                    msg = json.loads(line.decode("utf-8"))
                except (ValueError, UnicodeDecodeError):
                    continue
                if isinstance(msg, dict) and isinstance(msg.get("t"), str):
                    self.heard = time.monotonic()
                    self.inbox.put((self.tag, msg))
        self.alive = False
        self.inbox.put((self.tag, {"t": "_closed"}))

    def _write(self):
        while True:
            msg = self.outbox.get()
            if msg is _FLUSH_THEN_CLOSE:
                self.close()
                return
            if msg is None or not self.alive:
                return
            try:
                self.sock.sendall((json.dumps(msg, separators=(",", ":")) + "\n").encode("utf-8"))
            except OSError:
                self.alive = False
                self.inbox.put((self.tag, {"t": "_closed"}))
                return


#: whose town this game's "Frontier Claim" is right now: yours, or the friend's you're visiting (core/game_state.py
#: sets it once a frame). Every game calls its town by that one name, so a friend's town zone arrives tagged with its
#: owner (world/town/visit.presence_zone) and is only the same place as yours when it's the same town.
_TOWN_OWNER = {"name": None}


def set_town_owner(name):
    _TOWN_OWNER["name"] = name


class Peer:
    """Another player as this game sees them."""

    @property
    def zone(self):
        from world.town.visit import place_of
        return place_of(self._zone, _TOWN_OWNER["name"])

    @zone.setter
    def zone(self, value):
        self._zone = value

    @property
    def where(self):
        """Where they are, in words (a friend's town reads "Marco's town")."""
        from world.town.visit import where_label
        return where_label(self._zone, _TOWN_OWNER["name"])

    def __init__(self, pid):
        self.id = pid
        self.name = "Friend"
        self.level = 1
        self.cls = ""
        self.race = "human"
        self.gender = "male"
        self.variant = 0
        self.worn = {}                   # their mount, class form and creature skin (world/collection.worn_now)
        self.zone = None
        self.x = self.y = 0
        self.draw_x = self.draw_y = None     # eased towards x, y so a step glides rather than jumps
        self.facing = "down"
        self.busy = None
        self.hp = self.mhp = 0           # their own character's health (the group frames)
        self.crew = []                   # [(recruit_id, name)] in their active party (coop/banter.py)
        self.seen = time.monotonic()

    def ease(self, dt):
        if self.draw_x is None or abs(self.draw_x - self.x) > 4 or abs(self.draw_y - self.y) > 4:
            self.draw_x, self.draw_y = float(self.x), float(self.y)
            return
        k = min(1.0, dt * 12.0)
        self.draw_x += (self.x - self.draw_x) * k
        self.draw_y += (self.y - self.draw_y) * k

    @property
    def moving(self):
        return self.draw_x is not None and (abs(self.draw_x - self.x) > 0.05 or abs(self.draw_y - self.y) > 0.05)


class Session:
    """The co-op session of this game: off, hosting, joining or joined."""

    def __init__(self):
        self.id = uuid.uuid4().hex[:12]
        self.mode = "off"                 # off | host | joining | client
        self.status = "You're not in a co-op game."
        self.peers = {}                   # id -> Peer
        self.chat = []                    # [(when, name, text, kind)]  kind: say | system
        self.inbox = queue.Queue()
        self.conns = {}                   # host: tag -> _Conn;  client: "host" -> _Conn
        self.listener = None
        self.address = None
        self._sent_pos = None
        self._sent_at = 0.0
        self._ping_at = 0.0
        self._look = None
        self._name = "Adventurer"
        self._said = {}                   # host: player id -> when they last spoke (the chat limit)
        #: message kinds other co-op parts handle (coop/exchange.py: mail, trades, the auction house): t -> fn(peer,
        #: msg). Called on the main thread. A message with "to" goes to that one player; one without goes to all.
        self.handlers = {}
        #: called with a Peer whenever someone's name becomes known (joined, or their look arrived)
        self.on_peer = []
        #: called with a player id when they leave or drop (a trade with them settles, coop/exchange.py)
        self.on_lost = []
        #: little notices for the map ("Marco is online"): [(text, colour)], taken by the overworld
        self.toasts = []
        #: the host's name and id, once joined (coop/friends.py keeps their address for one-click join; coop/group.py
        #: sends its requests to the host, which keeps the groups)
        self.host_name = None
        self.host_id = None

    # ------------------------------------------------------------------ starting and stopping
    @property
    def connected(self):
        return self.mode == "host" or (self.mode == "client" and "host" in self.conns)

    @property
    def count(self):
        return 1 + len(self.peers)

    def host(self, port=PORT, bind="0.0.0.0"):
        """Open this game for friends to join. Returns an error line, or None."""
        self.stop(quiet=True)
        try:
            lst = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            lst.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            lst.bind((bind, int(port)))
            lst.listen(MAX_PLAYERS)
            lst.settimeout(0.5)
        except OSError as exc:
            return f"Couldn't open port {port}: {exc.strerror or exc}"
        self.listener = lst
        self.mode = "host"
        self.address = f"port {port}"
        self.status = f"You're hosting on port {port}. Friends can join at your address."
        self._system(f"You're hosting. Up to {MAX_PLAYERS - 1} friends can join.")
        threading.Thread(target=self._accept, args=(lst,), daemon=True).start()
        return None

    def join(self, address, timeout=6.0):
        """Join a friend's game: "100.101.2.3", "100.101.2.3:47231" or a Tailscale name. Connects on a thread; the
        result shows in `status` and the chat."""
        self.stop(quiet=True)
        address = (address or "").strip()
        if not address:
            return "Type your friend's address first."
        host, _, port = address.rpartition(":") if address.count(":") == 1 else (address, "", "")
        host = host or address
        try:
            port = int(port) if port else PORT
        except ValueError:
            return f"\"{port}\" isn't a port number."
        self.mode = "joining"
        self.address = f"{host}:{port}"
        self.status = f"Joining {host}..."

        def go():
            try:
                s = socket.create_connection((host, port), timeout=timeout)
            except OSError as exc:
                self.inbox.put(("host", {"t": "_failed", "why": str(exc.strerror or exc)}))
                return
            self.inbox.put(("host", {"t": "_socket", "sock": s}))
        threading.Thread(target=go, daemon=True).start()
        return None

    def stop(self, quiet=False):
        for c in list(self.conns.values()):
            c.send({"t": "leave"})
        time.sleep(0.05 if self.conns else 0)
        for c in list(self.conns.values()):
            c.close()
        self.conns.clear()
        if self.listener is not None:
            try:
                self.listener.close()
            except OSError:
                pass
            self.listener = None
        was = self.mode
        self.mode = "off"
        for pid in list(self.peers):
            self._gone(pid)
        self.peers.clear()
        self.status = "You're not in a co-op game."
        if was != "off" and not quiet:
            self._system("You've left co-op.")

    # ------------------------------------------------------------------ the main thread
    def tick(self, dt, me=None):
        """Once a frame: handle what came in, ease everyone's walk, send our own news. `me` is a dict
        (name, level, cls, race, gender, variant, zone, x, y, f, busy) or None outside the world."""
        now = time.monotonic()
        for _ in range(DRAIN_PER_FRAME):
            try:
                tag, msg = self.inbox.get_nowait()
            except queue.Empty:
                break
            self._handle(tag, msg)
        for p in self.peers.values():
            p.ease(dt)
        if not self.connected:
            return
        for tag, c in list(self.conns.items()):
            if now - c.heard > LOST_AFTER:
                self._drop(tag, "lost touch")
        if now - self._ping_at > PING_EVERY:
            self._ping_at = now
            self._broadcast({"t": "ping"})
        if me:
            self._name = me.get("name") or self._name
            look = {k: me.get(k) for k in ("name", "level", "cls", "race", "gender", "variant", "hp", "mhp", "crew", "worn")}
            if look != self._look:
                self._look = look
                self._broadcast(dict(look, t="look"))
            pos = (me.get("zone"), me.get("x"), me.get("y"), me.get("f"), me.get("busy"))
            gap = POS_EVERY if pos != self._sent_pos else POS_IDLE
            if now - self._sent_at >= gap:
                self._sent_at, self._sent_pos = now, pos
                self._broadcast({"t": "pos", "zone": pos[0], "x": pos[1], "y": pos[2], "f": pos[3], "busy": pos[4]})

    def say(self, text, links=None):
        """Send a line. links: coop/links.py links whose "[label]" is in the text (any that aren't are left off)."""
        text = " ".join(str(text or "").split())[:CHAT_MAX_LEN]
        if not text or not self.connected:
            return False
        from coop.links import MAX_LINKS
        links = [ln for ln in (links or []) if f"[{ln['label']}]" in text][:MAX_LINKS]
        self.chat.append(_line(time.monotonic(), self._name, text, "say", links))
        del self.chat[:-CHAT_KEEP]
        msg = {"t": "chat", "text": text}
        if links:
            msg["links"] = links
        self._broadcast(msg)
        return True

    def peers_in(self, zone):
        return [p for p in self.peers.values() if p.zone == zone]

    def peer_named(self, name):
        name = (name or "").strip().lower()
        return next((p for p in self.peers.values() if p.name.lower() == name), None)

    def send_to(self, pid, msg):
        """One message to one player (the host passes it on). False when they aren't connected."""
        if not self.connected or pid not in self.peers:
            return False
        msg = dict(msg, to=pid)
        if self.mode == "host":
            c = next((c for c in self.conns.values() if c.player_id == pid), None)
            if c is None:
                return False
            c.send(dict(msg, **{"from": self.id}))
        else:
            c = self.conns.get("host")
            if c is None:
                return False
            c.send(msg)
        return True

    def send_all(self, msg):
        """One message to everyone (for a registered kind, say the auction listings)."""
        if self.connected:
            self._broadcast(dict(msg))

    def _dispatch(self, pid, msg):
        fn = self.handlers.get(msg.get("t"))
        p = self.peers.get(pid)
        if fn is None or p is None:
            return
        try:
            fn(p, msg)
        except Exception as exc:                              # noqa: BLE001 - a bad message never takes the game down
            print(f"co-op {msg.get('t')}: {exc}")

    def _gone(self, pid):
        for fn in list(self.on_lost):
            try:
                fn(pid)
            except Exception as exc:                          # noqa: BLE001
                print(f"co-op on_lost: {exc}")

    def _named(self, p):
        for fn in list(self.on_peer):
            try:
                fn(p)
            except Exception as exc:                          # noqa: BLE001
                print(f"co-op on_peer: {exc}")

    # ------------------------------------------------------------------ plumbing
    def _accept(self, lst):
        while self.listener is lst:
            try:
                s, addr = lst.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            self.inbox.put((f"c{uuid.uuid4().hex[:8]}", {"t": "_socket", "sock": s, "addr": addr[0]}))

    def _broadcast(self, msg, skip=None):
        """Send to everyone: a host to each joiner, a joiner to the host (who passes it on)."""
        if self.mode == "host" and "from" not in msg:
            msg = dict(msg, **{"from": self.id})       # the host's own news, so joiners know whose it is
        for tag, c in list(self.conns.items()):
            if tag != skip and (self.mode != "host" or c.player_id):
                c.send(msg)

    def _system(self, text):
        self.chat.append((time.monotonic(), "", text, "system"))
        del self.chat[:-CHAT_KEEP]

    def _drop(self, tag, why):
        c = self.conns.pop(tag, None)
        if c is None:
            return
        c.close()
        if self.mode == "host":
            pid = c.player_id
            p = self.peers.pop(pid, None) if pid else None
            if p is not None:
                self._system(f"{p.name} left." if why == "left" else f"{p.name} lost touch ({why}).")
                self._broadcast({"t": "leave", "from": pid})
                self._gone(pid)
        else:
            for pid in list(self.peers):
                self._gone(pid)
            self.peers.clear()
            self.mode = "off"
            self.status = f"You lost touch with the host ({why})."
            self._system(f"You've lost touch with the host ({why}).")

    def _hello(self):
        return {"t": "hello", "v": PROTOCOL, "id": self.id, "name": self._name, "build": self._build()}

    @staticmethod
    def _build():
        from world.build_info import local_build
        return list(local_build())

    def _warn_build(self, name, theirs):
        """A friend on another update can still play; both sides are told, once, when they join."""
        from world.build_info import different
        why = different(theirs) if theirs else None
        if why:
            self._system(f"{name}'s game is a different version from yours. {why}")

    def _handle(self, tag, msg):
        t = msg.get("t")
        if t == "_socket":
            if self.mode == "host":
                if len(self.conns) >= MAX_PLAYERS - 1:
                    c = _Conn(msg["sock"], self.inbox, f"x{tag}")      # never in conns, so nothing it says counts
                    c.send({"t": "full"})
                    c.finish()
                    return
                self.conns[tag] = _Conn(msg["sock"], self.inbox, tag)
            elif self.mode == "joining":
                self.conns["host"] = _Conn(msg["sock"], self.inbox, "host")
                self.conns["host"].send(self._hello())
            else:
                try:
                    msg["sock"].close()
                except OSError:
                    pass
            return
        if t == "_failed":
            if self.mode == "joining":
                self.mode = "off"
                self.status = f"Couldn't reach {self.address}: {msg.get('why')}."
                self._system(self.status)
            return
        if t == "_closed":
            self._drop(tag, "the connection closed")
            return
        c = self.conns.get(tag)
        if c is None:
            return
        if self.mode == "host":
            self._host_handle(tag, c, msg)
        else:
            self._client_handle(msg)

    def _host_handle(self, tag, c, msg):
        t = msg.get("t")
        if t == "hello":
            if msg.get("v") != PROTOCOL:
                c.send({"t": "refused", "why": "Your game is a different version from the host's. Update and try again."})
                self.conns.pop(tag, None)
                c.finish()
                return
            pid = str(msg.get("id") or uuid.uuid4().hex[:12])[:24]
            if pid in self.peers or pid == self.id:
                pid = uuid.uuid4().hex[:12]
            c.player_id = pid
            p = self.peers[pid] = Peer(pid)
            p.name = str(msg.get("name") or "Friend")[:40]
            # who's already here: the host and every other joiner, their look and where they stand
            players = [self._card(self.id, self._look or {"name": self._name}, self._sent_pos)]
            for q in self.peers.values():
                if q.id != pid:
                    players.append(self._card(q.id, {"name": q.name, "level": q.level, "cls": q.cls, "race": q.race,
                                                     "gender": q.gender, "variant": q.variant, "hp": q.hp,
                                                     "mhp": q.mhp, "worn": q.worn},
                                              (q.zone, q.x, q.y, q.facing, q.busy)))
            c.send({"t": "welcome", "id": pid, "players": players, "build": self._build()})
            self._system(f"{p.name} joined.")
            self._warn_build(p.name, msg.get("build"))
            self._broadcast({"t": "joined", "from": pid, "name": p.name}, skip=tag)
            return
        pid = c.player_id
        if not pid:
            return
        if t == "leave":
            self._drop(tag, "left")
            return
        if t in ("chat", "mping"):
            said = self._said.setdefault((pid, t), [])
            said[:] = [w for w in said if time.monotonic() - w < CHAT_WINDOW]
            if len(said) >= (CHAT_BURST if t == "chat" else PING_BURST):
                return                       # flooding: dropped here, so nobody else's game ever sees it
            said.append(time.monotonic())
        if t in ("look", "pos", "chat"):
            self._apply(pid, msg)
            self._broadcast(dict(msg, **{"from": pid}), skip=tag)
            return
        if t in self.handlers:
            to = msg.get("to")
            if to is None:                                    # for everyone: the host's game too
                self._dispatch(pid, msg)
                self._broadcast(dict(msg, **{"from": pid}), skip=tag)
            elif to == self.id:
                self._dispatch(pid, msg)
            else:
                target = next((c2 for c2 in self.conns.values() if c2.player_id == to), None)
                if target is not None:
                    target.send(dict(msg, **{"from": pid}))

    def _client_handle(self, msg):
        t = msg.get("t")
        if t == "welcome":
            self.id = msg.get("id") or self.id
            self.mode = "client"
            players = msg.get("players") or []
            self.host_name = (players[0].get("look") or {}).get("name") if players else None
            self.host_id = players[0].get("id") if players else None
            self.status = f"You joined {self.host_name}'s game." if self.host_name else f"You joined {self.address}."
            for card in players:
                p = self.peers.setdefault(card["id"], Peer(card["id"]))
                self._apply(card["id"], dict(card.get("look") or {}, t="look"))
                if card.get("pos"):
                    self._apply(card["id"], dict(card["pos"], t="pos"))
            names = ", ".join(p.name for p in self.peers.values())
            self._system(f"You've joined the game. Here now: {names}." if names else "You've joined the game.")
            self._warn_build(self.host_name or "The host", msg.get("build"))
            return
        if t == "full":
            self.stop(quiet=True)
            self.status = f"That game is full ({MAX_PLAYERS} players)."
            self._system(self.status)
            return
        if t == "refused":
            why = msg.get("why") or "The host turned the connection away."
            self.stop(quiet=True)
            self.status = why
            self._system(why)
            return
        pid = msg.get("from")
        if not pid or pid == self.id:
            return
        if t == "joined":
            p = self.peers.setdefault(pid, Peer(pid))
            p.name = str(msg.get("name") or p.name)[:40]
            self._system(f"{p.name} joined.")
        elif t == "leave":
            p = self.peers.pop(pid, None)
            if p is not None:
                self._system(f"{p.name} left.")
                self._gone(pid)
        elif t in ("look", "pos", "chat"):
            self._apply(pid, msg)
        elif t in self.handlers:
            self.peers.setdefault(pid, Peer(pid))
            self._dispatch(pid, msg)

    @staticmethod
    def _card(pid, look, pos):
        card = {"id": pid, "look": look}
        if pos and pos[0]:
            card["pos"] = {"zone": pos[0], "x": pos[1], "y": pos[2], "f": pos[3], "busy": pos[4]}
        return card

    def _apply(self, pid, msg):
        p = self.peers.setdefault(pid, Peer(pid))
        p.seen = time.monotonic()
        t = msg.get("t")
        if t == "look":
            p.name = str(msg.get("name") or p.name)[:40]
            if getattr(p, "_announced", None) != p.name:
                p._announced = p.name
                self._named(p)
            try:
                p.level = int(msg.get("level") or p.level)
                p.variant = int(msg.get("variant") or 0)
                p.hp = max(0, int(msg.get("hp") or 0))
                p.mhp = max(0, int(msg.get("mhp") or 0))
            except (TypeError, ValueError):
                pass
            from world.collection import clean_worn
            if msg.get("worn") != getattr(p, "_worn_raw", None):
                p._worn_raw = msg.get("worn")
                p.worn = clean_worn(p._worn_raw)
            p.cls = str(msg.get("cls") or p.cls)[:30]
            p.race = str(msg.get("race") or p.race)[:30]
            p.gender = str(msg.get("gender") or p.gender)[:10]
            crew = msg.get("crew")
            if isinstance(crew, list):
                p.crew = [(str(c[0])[:60], str(c[1])[:40]) for c in crew[:6]
                          if isinstance(c, (list, tuple)) and len(c) == 2]
        elif t == "pos":
            try:
                p.zone = msg.get("zone")
                p.x, p.y = int(msg.get("x")), int(msg.get("y"))
            except (TypeError, ValueError):
                return
            p.facing = msg.get("f") if msg.get("f") in ("up", "down", "left", "right") else p.facing
            p.busy = msg.get("busy")
        elif t == "chat":
            text = " ".join(str(msg.get("text") or "").split())[:CHAT_MAX_LEN]
            if text:
                links = None
                if msg.get("links"):
                    from coop.links import clean
                    links = clean(msg.get("links"))
                self.chat.append(_line(time.monotonic(), p.name, text, "say", links))
                del self.chat[:-CHAT_KEEP]


_SESSION = None


def get_session():
    global _SESSION
    if _SESSION is None:
        _SESSION = Session()
    return _SESSION


def local_addresses():
    """This computer's addresses a friend could join, Tailscale's (100.x) first."""
    out = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            out.add(info[4][0])
    except OSError:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        out.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    out.discard("127.0.0.1")
    return sorted(out, key=lambda a: (not a.startswith("100."), a))
