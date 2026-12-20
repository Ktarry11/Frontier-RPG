"""Crafting for a friend (co-op #22, claude/coop_design.md: "Craft for a friend (they send mats, it comes back);
browse a friend's recipe list").

ASKING. On a friend's linked profession (the game's own Professions screen, look only: ui/coop_view.py), a recipe
you have every material for says "Ask Marco". Clicking it takes the materials out of your bags and puts the request
on your co-op ledger (coop/exchange.py), so they're never lost: it goes to Marco's game the moment he's in the game,
and is taken once however often it's sent.

MAKING. Marco's game keeps the request (in his ledger, so it survives a restart) and puts up a banner: "Kyle asks
you to make Spiced Stew." Make it, and his game crafts it the ordinary way, at his skill, with his perks and his
skill-up, from the materials you sent (they go into his bags and straight into the recipe, so his own stock is never
touched). What comes out, an extra from a specialist's perk included, goes back to you by co-op mail. Send it back,
or a craft his game can't do (a recipe he no longer knows, a station he isn't at), and nothing is spent: a craft that
needs a station just waits until he's at one; Send back posts your materials home.

PULLING BACK (Kyle, 20 Dec 2026: "make a pullback button"). The Co-op window's Friends tab lists the requests you've
sent that haven't come back yet, each with Pull back. It puts your materials straight back in your bags (or your
mailbox when they're full), whether or not the friend is in the game, and tells their game when you next meet, which
drops the request if it's still waiting. If they'd already made it or sent it back before hearing, that answer is
turned away when it reaches you, since you have your materials: nothing is lost or doubled.

Messages: cr_req {id, sender, prof, recipe, name, goods}; cr_ack {id}; cr_pull {id, craft, sender}; cr_pull_ack {id}.
Goods travel as world/market/goods packs.
"""
import time

RECIPE_NAME_MAX = 60


def _ex():
    from coop.exchange import get_exchange
    return get_exchange()


def _crafting():
    from world.crafting_manager import CraftingManager
    return CraftingManager()


def take_materials(character, inputs):
    """Take a recipe's materials out of the bags as goods, or None (and nothing moved) if they aren't all there."""
    from world.market import goods as G
    if not character.has_materials(inputs):
        return None
    out = []
    for mid, qty in inputs.items():
        need = int(qty)
        for m in list(character.materials):
            if need <= 0:
                break
            if getattr(m, "material_id", None) != mid:
                continue
            n = min(need, int(getattr(m, "quantity", 1) or 1))
            g = G.take(character, m, n)
            if g is None:
                continue
            out.append(g)
            need -= n
        if need > 0:                       # something wouldn't come out (a bound material): put it all back
            for g in out:
                G.give(character, g)
            return None
    return out


class Crafts:
    def _x(self):
        return self.ex or _ex()

    def __init__(self, session, exchange=None):
        self.co = session
        self.ex = exchange           # injectable for tests (two games in one process); default the game's own
        self.note = None             # the last line for the banner or the professions screen
        session.handlers["cr_req"] = self._on_req
        session.handlers["cr_ack"] = self._on_ack
        session.handlers["cr_pull"] = self._on_pull
        session.handlers["cr_pull_ack"] = self._on_pull_ack

    # ------------------------------------------------------------------ asking
    def can_ask(self, who):
        return self.co.connected and self.co.peer_named(who) is not None

    def ask(self, me, who, prof, recipe_id):
        """Send a request to `who` to make this recipe from your materials. -> (ok, line to show)."""
        if not self.can_ask(who):
            return False, f"{who} isn't in the game right now."
        r = _crafting().all_recipes(prof).get(recipe_id)
        if r is None:
            return False, "That recipe doesn't exist in your game."
        goods = take_materials(me, r.get("inputs") or {})
        if goods is None:
            return False, "You don't have all the materials for that."
        ex = self._x()
        import uuid
        o = {"id": uuid.uuid4().hex, "kind": "craft", "to": who, "prof": prof, "recipe": recipe_id,
             "name": str(r.get("name") or recipe_id)[:RECIPE_NAME_MAX], "goods": goods, "at": time.time()}
        ex.ledger["out"].append(o)
        ex._save()
        ex._tick_at = 0.0
        return True, f"You sent {who} the materials for {o['name']}. It comes back by mail once it's made."

    def _on_ack(self, peer, msg):
        ex = self._x()
        mid = msg.get("id")
        gone = [o for o in ex.ledger["out"] if o["id"] == mid]
        if gone:
            ex.ledger["out"] = [o for o in ex.ledger["out"] if o["id"] != mid]
            o = gone[0]
            if o.get("kind") == "craft":         # their game has it now: kept here until it's answered or pulled
                ex.ledger.setdefault("craft_sent", []).append(
                    {"id": o["id"], "to": o["to"], "name": o["name"], "goods": o["goods"], "at": o.get("at")})
            ex._save()

    # ------------------------------------------------------------------ pulling back
    def sent(self):
        """Your requests not answered yet, oldest first: [{id, to, name, at, delivered}]."""
        ex = self._x()
        out = [dict(o, delivered=False) for o in ex.ledger["out"] if o.get("kind") == "craft"]
        out += [dict(c, delivered=True) for c in ex.ledger.get("craft_sent") or []]
        return sorted(out, key=lambda c: c.get("at") or 0)

    def pull_back(self, rid):
        """Take a request back: your materials come straight home, and the friend's game hears when you next meet.
        -> the line to show, or None."""
        ex = self._x()
        req = next((c for c in self.sent() if c["id"] == rid), None)
        if req is None:
            return None
        ex.ledger["out"] = [o for o in ex.ledger["out"] if o["id"] != rid]
        ex.ledger["craft_sent"] = [c for c in ex.ledger.get("craft_sent") or [] if c["id"] != rid]
        pulled = ex.ledger.setdefault("craft_pulled", [])
        if rid not in pulled:
            pulled.append(rid)
            del pulled[:-200]
        import uuid
        # told even when it never left, in case their game had it and the answer to us was lost on the way
        ex.ledger["out"].append({"id": uuid.uuid4().hex, "kind": "pull", "to": req["to"], "craft": rid,
                                 "at": time.time()})
        ex._save()
        ex._return_goods(req["goods"], 0, f"your request to {req['to']}")
        ex._tick_at = 0.0
        self.note = f"You took back your request for {req['name']}. The materials are back with you."
        return self.note

    def _on_pull(self, peer, msg):
        """The asker took a request back: drop it if it's still waiting (they have their materials)."""
        ex = self._x()
        rid = str(msg.get("craft") or "")
        req = next((r for r in self.waiting() if r["id"] == rid), None)
        if req is not None:
            self._drop(rid)
            self.co._system(f"{req['from']} took back the request for {req['name']}.")
        elif rid and not ex._seen(rid):
            ex._mark_seen(rid)                   # never reached us: a late copy of it is never taken
            ex._save()
        self.co.send_to(peer.id, {"t": "cr_pull_ack", "id": msg.get("id")})

    def _on_pull_ack(self, peer, msg):
        ex = self._x()
        mid = msg.get("id")
        before = len(ex.ledger["out"])
        ex.ledger["out"] = [o for o in ex.ledger["out"] if o["id"] != mid]
        if len(ex.ledger["out"]) != before:
            ex._save()

    # ------------------------------------------------------------------ the crafter's side
    def _on_req(self, peer, msg):
        ex = self._x()
        mid = str(msg.get("id") or "")
        if not mid:
            return
        if not ex._seen(mid):
            goods = [g for g in (msg.get("goods") or []) if isinstance(g, dict) and "kind" in g and "data" in g][:24]
            req = {"id": mid, "from": str(msg.get("sender") or peer.name)[:40], "prof": str(msg.get("prof") or "")[:40],
                   "recipe": str(msg.get("recipe") or "")[:80], "name": str(msg.get("name") or "")[:RECIPE_NAME_MAX],
                   "goods": goods, "at": time.time()}
            ex.ledger.setdefault("craft_in", []).append(req)
            ex._mark_seen(mid)
            ex._save()
            self.co._system(f"{req['from']} asks you to make {req['name']} and sent the materials.")
        self.co.send_to(peer.id, {"t": "cr_ack", "id": mid})

    def waiting(self):
        """Requests to you, oldest first."""
        return list(self._x().ledger.get("craft_in") or [])

    def _drop(self, rid):
        ex = self._x()
        ex.ledger["craft_in"] = [r for r in ex.ledger.get("craft_in") or [] if r["id"] != rid]
        ex._save()

    def send_back(self, rid, why=None):
        """Post the materials home untouched."""
        req = next((r for r in self.waiting() if r["id"] == rid), None)
        if req is None:
            return None
        me = self._x().me or "your friend"
        self._x().send_mail(req["from"], f"Not made: {req['name']}"[:60],
                        why or f"{me} sent your materials for {req['name']} back.", req["goods"], craft=rid)
        self._drop(rid)
        self.note = f"You sent {req['from']}'s materials back."
        return self.note

    def make(self, rid, crafter, at_station=True):
        """Craft it from their materials and post the result to them. -> the line to show."""
        req = next((r for r in self.waiting() if r["id"] == rid), None)
        if req is None:
            return None
        from world.market import goods as G
        cm = _crafting()
        r = cm.all_recipes(req["prof"]).get(req["recipe"])
        if r is None:
            self.note = f"Your game doesn't have that recipe. Send it back so {req['from']} gets the materials."
            return self.note
        # their materials go in, and are taken straight back out if the craft can't happen: yours are never used
        for g in req["goods"]:
            G.give(crafter, g)
        out = r.get("output") or {}
        before = self._count(crafter, out)
        ok, why, product = cm.craft(crafter, req["prof"], req["recipe"], at_station=at_station)
        if not ok:
            if take_materials(crafter, r.get("inputs") or {}) is None:
                print("co-op craft: couldn't take a friend's materials back out")
            self.note = f"{why} {req['from']}'s request waits."
            return self.note
        made = self._take_made(crafter, out, product, before)
        me = self._x().me or "Your friend"
        self._x().send_mail(req["from"], f"Made for you: {req['name']}"[:60],
                        f"{me} made this from your materials.", made, craft=rid)
        self._drop(rid)
        self.note = f"You made {req['name']} for {req['from']}. It's on its way by mail."
        return self.note

    @staticmethod
    def _count(character, out):
        kind = out.get("kind")
        if kind == "material":
            return character.get_material_quantity(out.get("material_id"))
        if kind == "consumable":
            cid = out.get("consumable_id")
            return sum(int(getattr(c, "quantity", 1) or 1) for c in character.consumables
                       if getattr(c, "consumable_id", None) == cid)
        return 0

    def _take_made(self, crafter, out, product, before):
        """Everything the craft made (a perk's extra included), out of the crafter's bags as goods."""
        from world.market import goods as G
        kind = out.get("kind")
        if kind == "material":
            made = self._count(crafter, out) - before
            return take_materials(crafter, {out.get("material_id"): made}) or []
        if kind == "consumable":
            made = self._count(crafter, out) - before
            cid, goods = out.get("consumable_id"), []
            for c in list(crafter.consumables):
                if made <= 0:
                    break
                if getattr(c, "consumable_id", None) == cid:
                    n = min(made, int(getattr(c, "quantity", 1) or 1))
                    g = G.take(crafter, c, n)
                    if g is not None:
                        goods.append(g)
                        made -= n
            return goods
        if kind == "prospect":
            goods = []
            for m in product or []:
                goods += take_materials(crafter, {m.material_id: int(getattr(m, "quantity", 1) or 1)}) or []
            return goods
        g = G.take(crafter, product) if product is not None else None
        return [g] if g is not None else []


_CRAFTS = None


def get_crafts():
    global _CRAFTS
    from coop.session import get_session
    co = get_session()
    if _CRAFTS is None or _CRAFTS.co is not co:
        _CRAFTS = Crafts(co)
    return _CRAFTS
