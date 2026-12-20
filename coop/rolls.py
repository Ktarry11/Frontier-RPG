"""Need/Greed for the gear a group fight drops (coop/fight.py runs the fight; ui/coop_rolls.py draws the rolls).

Kyle's answer (claude/coop_design.md, question 6): Need/Greed rolls. Decision 3: rolled in one game, and the
winner's item travels the same safe way everything else does.

LOOT RULES: the group leader sets the lowest quality that's rolled for (coop/group.LOOT_RULES, green and up unless
they change it). Gear under it goes round the fighters in turn instead, one piece each, the turn carrying on from
fight to fight; grey gear is never rolled for.

THE FIGHT HOST'S GAME ROLLS. The gear its victory dropped (the same drop a solo fight makes) comes out of its bags
into the roll, and everyone who fought gets a roll window: Need, Greed or Pass. Need beats Greed, and the higher
d100 wins inside each; a tie rolls again. The roll ends when everyone has answered or after ROLL_FOR seconds, and
anyone who hasn't answered by then has passed. Everyone sees who won and with what.

The winner gets the item: the fight host back into their own bags (or by post if they're full); a friend by co-op
mail, which the ledger holds until their game confirms it (coop/exchange.py), so a dropped line never loses it.
If everyone passes, it goes back to the fight host. Need is open to anyone ("I fully trust my friends").
"""
import itertools
import random
import time

ROLL_FOR = 60.0
_ids = itertools.count(1)


class Roll:
    def __init__(self, rid, good, name, rarity, who):
        self.rid = rid
        self.good = good
        self.name = name
        self.rarity = rarity
        self.who = dict(who)          # pid -> name, everyone who fought (the fight host included)
        self.picks = {}               # pid -> "need" / "greed" / "pass"
        self.opened = time.monotonic()
        self.done = None              # (winner pid or None, choice, number, [(name, choice, number)])


class Rolls:
    def __init__(self, session):
        self.co = session
        self.sm = None
        self.open = {}                # rid -> Roll   (the fight host's own, being rolled)
        self.mine = {}                # rid -> {"good", "name", "rarity", "until", "pick", "host", "result"}
        self.turns = {}               # the same fighters -> whose turn it is next, for gear under the loot rule
        session.handlers["r_open"] = self._on_open
        session.handlers["r_pick"] = self._on_pick
        session.handlers["r_done"] = self._on_done
        session.handlers["r_note"] = self._on_note

    def bind(self, sm):
        self.sm = sm

    # ------------------------------------------------------------------ the fight host
    def start(self, goods, fighters):
        """Roll these goods (packed) among fighters ({pid: name}, us included)."""
        from world.market import goods as G
        for good in goods:
            rid = f"{self.co.id}:{next(_ids)}"
            try:
                from world.market import catalog as C
                rarity = C.rarity_of(good)
            except Exception:                                # noqa: BLE001
                rarity = "common"
            r = Roll(rid, good, G.name(good), rarity, fighters)
            self.open[rid] = r
            msg = {"t": "r_open", "rid": rid, "good": good, "secs": ROLL_FOR}
            for pid in r.who:
                if pid == self.co.id:
                    self._on_open(None, msg)
                else:
                    self.co.send_to(pid, msg)

    def round_robin(self, goods, fighters):
        """Gear under the group's loot rule: each piece to the next fighter in turn, no roll. The turn carries on
        from fight to fight while the same people fight together. Returns [(name, item name)]."""
        from world.market import goods as G
        order = sorted(fighters, key=lambda pid: fighters[pid].lower())
        key = tuple(order)
        out = []
        for good in goods:
            i = self.turns.get(key, 0) % len(order)
            self.turns[key] = i + 1
            pid = order[i]
            r = Roll(f"{self.co.id}:{next(_ids)}", good, G.name(good), "common", fighters)
            r.done = (pid, "turn", 0, [])
            self._deliver(r, why=f"It was your turn for {G.name(good)} from the group fight.")
            out.append((fighters[pid], G.name(good)))
        for who, item in out:
            line = f"{item} goes to {who} (their turn)."
            for pid in fighters:
                if pid == self.co.id:
                    self.co._system(line)
                elif pid in self.co.peers:
                    self.co.send_to(pid, {"t": "r_note", "text": line})
        return out

    def _on_note(self, peer, msg):
        self.co._system(str(msg.get("text") or "")[:160])

    def _on_pick(self, peer, msg):
        r = self.open.get(str(msg.get("rid") or ""))
        pid = peer.id if peer is not None else self.co.id
        if r is None or r.done or pid not in r.who or pid in r.picks:
            return
        pick = msg.get("pick")
        r.picks[pid] = pick if pick in ("need", "greed", "pass") else "pass"
        self._settle(r)

    def tick(self):
        now = time.monotonic()
        for r in list(self.open.values()):
            if r.done is None:
                gone = [pid for pid in r.who if pid != self.co.id and pid not in self.co.peers]
                for pid in gone:
                    r.picks.setdefault(pid, "pass")
                if now - r.opened > ROLL_FOR:
                    for pid in r.who:
                        r.picks.setdefault(pid, "pass")
                self._settle(r)
        for rid in [rid for rid, m in self.mine.items() if m.get("result") and now - m["result_at"] > 8]:
            del self.mine[rid]

    def _settle(self, r):
        if r.done is not None or set(r.who) - set(r.picks):
            return
        rolled = []
        for choice in ("need", "greed"):
            pool = [pid for pid, c in r.picks.items() if c == choice]
            while pool:
                nums = {pid: random.randint(1, 100) for pid in pool}
                rolled += [(r.who[pid], choice, n) for pid, n in nums.items()]
                top = max(nums.values())
                best = [pid for pid, n in nums.items() if n == top]
                if len(best) == 1:
                    r.done = (best[0], choice, top, rolled)
                    break
                pool = best                              # a tie rolls again, just between them
            if r.done is not None:
                break
        if r.done is None:
            r.done = (None, "pass", 0, rolled)
        self._deliver(r)
        winner, choice, n, rolled = r.done
        msg = {"t": "r_done", "rid": r.rid, "winner": r.who.get(winner) if winner else None,
               "choice": choice, "n": n, "rolled": rolled[:20]}
        for pid in r.who:
            if pid == self.co.id:
                self._on_done(None, msg)
            elif pid in self.co.peers:
                self.co.send_to(pid, msg)
        del self.open[r.rid]

    def _deliver(self, r, why=None):
        winner = r.done[0]
        if winner is None or winner == self.co.id or winner not in self.co.peers:
            # ours: back in the bags, or by post when they're full
            try:
                from coop.exchange import get_exchange
                get_exchange()._return_goods([r.good], 0, "your Need/Greed roll")
            except Exception as exc:                         # noqa: BLE001
                print(f"co-op roll: {exc}")
            return
        from coop.exchange import get_exchange
        if why:
            get_exchange().send_mail(r.who[winner], f"Your turn: {r.name}", why, [r.good])
        else:
            get_exchange().send_mail(r.who[winner], f"Need/Greed: {r.name}",
                                     f"You won {r.name} from the group fight ({r.done[1].title()} {r.done[2]}).",
                                     [r.good])

    # ------------------------------------------------------------------ everyone who fought
    def _on_open(self, peer, msg):
        rid = str(msg.get("rid") or "")
        good = msg.get("good")
        if not rid or not isinstance(good, dict) or rid in self.mine:
            return
        from world.market import goods as G
        try:
            G.unpack(good)
            from world.market import catalog as C
            rarity = C.rarity_of(good)
        except Exception:                                    # noqa: BLE001
            return
        secs = min(ROLL_FOR, max(5.0, float(msg.get("secs") or ROLL_FOR)))
        self.mine[rid] = {"good": good, "name": G.name(good), "rarity": rarity, "until": time.monotonic() + secs,
                          "secs": secs, "pick": None, "host": peer.id if peer is not None else self.co.id,
                          "result": None, "result_at": 0.0}

    def pick(self, rid, choice):
        m = self.mine.get(rid)
        if m is None or m["pick"] is not None or m["result"]:
            return
        m["pick"] = choice
        msg = {"t": "r_pick", "rid": rid, "pick": choice}
        if m["host"] == self.co.id:
            self._on_pick(None, msg)
        else:
            self.co.send_to(m["host"], msg)

    def _on_done(self, peer, msg):
        rid = str(msg.get("rid") or "")
        m = self.mine.get(rid)
        if m is None:
            return
        if peer is not None and peer.id != m["host"]:
            return
        winner, choice, n = msg.get("winner"), msg.get("choice"), msg.get("n")
        if winner:
            me = self.co._name
            text = (f"You won {m['name']} ({str(choice).title()} {n})." if winner == me else
                    f"{winner} won {m['name']} ({str(choice).title()} {n}).")
        else:
            text = f"Everyone passed on {m['name']}."
        m["result"] = text
        m["result_at"] = time.monotonic()
        self.co._system(text)

    def showing(self):
        """The rolls to draw: [(rid, entry)], oldest first."""
        return sorted(self.mine.items(), key=lambda kv: kv[1]["until"])


_ROLLS = None


def get_rolls():
    global _ROLLS
    from coop.session import get_session
    co = get_session()
    if _ROLLS is None or _ROLLS.co is not co:
        _ROLLS = Rolls(co)
    return _ROLLS
