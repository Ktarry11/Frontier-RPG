"""Placing things in your town: the rules and the undo history (claude/unmapped_town_design.md, 3.2 and 3.2b).

Kyle chose free placement on a grid, purely for looks (no adjacency rules), with move, mirror, pick up,
multi-select and copy, and undo and redo. The rules here are only the physical ones:

  * a thing's solid base must stand on open land (not the wild) and on nobody else's base;
  * nothing may stand on the waystone home or the tile you arrive on, or block the way off it;
  * the picture may overhang anything: a tree's crown over a roof is fine, that's how the art works.

Every change goes through Builder, which keeps the town state, the undo and redo history, and asks for the map to be
rebuilt (world/town.install, about a tenth of a second).
"""
from world.town.catalog import get as item
from world.town.state import CHUNK, WAYSTONE_AT
from world.town.town_map import base_tiles, to_map, to_world

UNDO_DEPTH = 100


def _reserved(state=None):
    """Tiles that must stay clear: the ground in front of your waystone, where you arrive and where you use it."""
    from world.town.state import get_town
    hx, hy = to_map(*(state or get_town()).waystone_at())
    return {(hx + dx, hy + dy) for dx in (-1, 0, 1) for dy in (1, 2, 3)}


def occupied(state, ignore=()):
    """{map tile: uid} for every solid base in the town."""
    out = {}
    for rec in state.placed:
        if rec["uid"] in ignore:
            continue
        for t in base_tiles(rec):
            out[t] = rec["uid"]
    return out


def why_not(state, rec, ignore=()):
    """None if the thing can stand there, else a short reason."""
    it = item(rec["item"])
    if not it:
        return "unknown item"
    # docks need water (design 2: "docks only on island and coast")
    if it.get("kind") == "dock" and state.biome not in ("island", "coast"):
        return "docks only go on a coast or an island"
    if it.get("kind") == "lighthouse" and state.biome not in ("island", "coast"):
        return "a lighthouse only goes on a coast or an island"
    tiles = base_tiles(rec)
    if not tiles:           # walk-through decor (flowers, ferns): only its foot needs to be on open land
        from world.town.town_map import box
        ax, ay, w, h = box(rec)
        tiles = [(ax + w // 2, ay + h - 1)]
    taken = occupied(state, ignore) if base_tiles(rec) else {}
    reserved = _reserved(state)
    from world.town.roads import is_water
    if rec.get("item") == "waystone":
        reserved = set()                 # the waystone may stand anywhere the ground in front of it is clear
        busy = occupied(state, ignore)
        hx, hy = to_map(rec["x"], rec["y"])
        for dx in (-1, 0, 1):
            for dy in (1, 2, 3):
                wx, wy = to_world(hx + dx, hy + dy)
                if not state.is_open(wx, wy) or is_water(state, wx, wy):
                    return "keep the ground in front of the waystone on dry land"
                if (hx + dx, hy + dy) in busy:
                    return "keep the ground in front of the waystone clear"
    # settlers' doorsteps stay clear, and a lived-in home moved somewhere keeps its own doorstep open
    from world.town import settlers as S
    steps = {to_map(*d) for d in S.doors(state, ignore=(rec.get("uid"),))} if base_tiles(rec) else set()
    if rec.get("uid") is not None and S.lived_in(rec["uid"], state):
        own = to_map(*S.door(rec))
        if own in occupied(state, ignore=(rec["uid"],)):
            return "their doorstep would be blocked"
    for (mx, my) in tiles:
        wx, wy = to_world(mx, my)
        if (wx // CHUNK, wy // CHUNK) not in state.chunks:
            return "not on your land"
        if is_water(state, wx, wy):
            return "that's water"
        if (mx, my) in taken:
            return "something's already there"
        if (mx, my) in reserved and base_tiles(rec):
            return "keep the waystone clear"
        if (mx, my) in steps:
            return "that's somebody's doorstep"
    if base_tiles(rec) and is_water(state, rec["x"], rec["y"] + 1):
        return "its door would open onto water"
    return None


def _residents(state, uid):
    """Who lives in a home, as a short phrase ("Beau Thibodeaux", "Beau and two others")."""
    from world.town.settlers import _name
    who = [_name(rid) for rid, s in state.settlers.items() if s["home"] == uid]
    from world.town.townsfolk import full_name
    who += [full_name(f) if f.get("adult") else "a townsperson" for f in state.folk if f["home"] == uid]
    if not who:
        return "Somebody"
    return who[0] if len(who) == 1 else f"{who[0]} and {len(who) - 1} more"


def _rehouse(state, uid):
    """Everybody living in home `uid` moves to another free home. True if they all could (or nobody lived there)."""
    from world.town.settlers import homes, lived_in
    spare = [r for r in homes(state) if r["uid"] != uid and not lived_in(r["uid"], state)]
    movers = [s for s in state.settlers.values() if s["home"] == uid] + [f for f in state.folk if f["home"] == uid]
    if len(spare) < len(movers):
        return False
    for m, home in zip(movers, spare):
        m["home"] = home["uid"]
    return True


class Builder:
    """Changes to the town, with undo and redo. on_change() is called after every change (rebuild the map).

    With a wallet (world/town/economy.Wallet) building costs: a building you can pay for starts going up; one you
    can't is laid out as a PLAN and waits in the queue (world/town/works.py). A prop is unlocked once with Charted
    Fragments, then free. Taking a paid building down refunds it. Without a wallet (tools, tests) nothing costs."""

    def __init__(self, state, on_change=lambda: None, wallet=None, clock=None):
        self.state = state
        self.on_change = on_change
        self.wallet = wallet
        self.clock = clock or (lambda: 0.0)
        self.undo_stack = []
        self.redo_stack = []
        self.last_note = ""

    def _pay_for(self, rec):
        """Settle a newly placed record: start it, or make it a plan. Sets last_note."""
        from world.town import economy as E, works as W
        self.last_note = ""
        if self.wallet is None or not E.is_building(rec["item"]):
            rec.pop("plan", None)
            return
        cost = E.build_cost(rec["item"])
        if W.start(rec, self.wallet, self.clock()):
            days = cost.get("days", 0)
            self.last_note = f"building, {days:g} market day{'s' if days != 1 else ''}" if days else ""
        else:
            rec["plan"] = True
            rec.pop("done_at", None)
            short = self.wallet.short(cost.get("gold", 0), cost.get("goods"), cost.get("fragments", 0))
            self.last_note = f"planned; waiting on {short}"

    def unlock_cost(self, item_id):
        """Charted Fragments still owed to place this prop (0 once unlocked, or for buildings)."""
        from world.town import economy as E
        it = item(item_id)
        if not it or E.is_building(item_id) or item_id in self.state.unlocked or self.wallet is None:
            return 0
        if it.get("envoy") or it.get("legendary") or it.get("prize") or it.get("curio") or it.get("strange_plot"):
            return 0                # a faction's banner is the envoy's gift, a set piece the achievement's, a curio
            #                         already bought at the Outpost, a strange plot's pieces the claim's
        return E.prop_fragments(it)

    # every action is ("place", rec) | ("remove", rec) | ("move", uid, (x, y), (x2, y2)) | ("mirror", uid)
    def _do(self, action, record=True):
        kind = action[0]
        if kind == "place":
            rec = dict(action[1])
            if not record:                      # redo, or undoing a removal: it has to be paid for again
                self._pay_for(rec)
            self.state.placed.append(rec)
            self.state._next_uid = max(self.state._next_uid, rec["uid"] + 1)
        elif kind == "remove":
            from world.town import works as W
            rec = self.find(action[1]["uid"])
            if rec is not None:
                W.refund(rec, self.wallet)
            self.state.remove(action[1]["uid"])
        elif kind == "move":
            rec = self._rec(action[1])
            rec["x"], rec["y"] = action[3]
        elif kind == "mirror":
            rec = self._rec(action[1])
            rec["mirror"] = not rec.get("mirror", False)
        elif kind == "roads":                  # ("roads", {key: new}, {key: old}) (world/town/roads.py)
            from world.town.roads import apply
            if apply(self.state, action[1], self.wallet) is not None:
                apply(self.state, action[1], None)      # an undo always goes through, even if goods ran out
        if record:
            self.undo_stack.append(action)
            del self.undo_stack[:-UNDO_DEPTH]
            self.redo_stack.clear()
        self.on_change()

    @staticmethod
    def _inverse(action):
        kind = action[0]
        if kind == "place":
            return ("remove", action[1])
        if kind == "remove":
            return ("place", action[1])
        if kind == "move":
            return ("move", action[1], action[3], action[2])
        if kind == "roads":
            return ("roads", action[2], action[1])
        return action                     # mirror undoes itself

    def _rec(self, uid):
        return next(r for r in self.state.placed if r["uid"] == uid)

    def find(self, uid):
        return next((r for r in self.state.placed if r["uid"] == uid), None)

    # ------------------------------------------------------------------ the verbs
    def place(self, item_id, wx, wy, mirror=False):
        """Put a new thing down. Returns (record, None) or (None, reason). A building you can't afford is laid out
        as a plan (see last_note); a locked prop is unlocked here with Charted Fragments, or refused."""
        rec = {"uid": self.state._next_uid, "item": item_id, "x": int(wx), "y": int(wy), "rot": 0,
               "mirror": bool(mirror and (item(item_id) or {}).get("mirror", True))}
        why = why_not(self.state, rec)
        if why:
            return None, why
        if (item(item_id) or {}).get("unique") and any(r["item"] == item_id for r in self.state.placed):
            return None, "you only get one of those"
        owed = self.unlock_cost(item_id)
        if owed:
            if not self.wallet.pay(fragments=owed):
                return None, f"unlocking it takes {owed} Charted Fragments"
            self.state.unlocked.append(item_id)
        self._pay_for(rec)
        self.state._next_uid += 1
        self.state.placed.append(rec)
        self.undo_stack.append(("place", dict(rec)))
        del self.undo_stack[:-UNDO_DEPTH]
        self.redo_stack.clear()
        self.on_change()
        return rec, None

    def remove(self, uid):
        rec = self.find(uid)
        if rec is None:
            return False
        if (item(rec["item"]) or {}).get("fixed"):
            self.last_note = "your waystone stays, though you can move it"
            return False
        from world.town.settlers import lived_in
        if lived_in(uid, self.state):
            # move them into another empty home if there is one; otherwise say who it is and what to do
            if not _rehouse(self.state, uid):
                self.last_note = f"{_residents(self.state, uid)} lives there. Build them another home and they'll move"
                return False
        self._do(("remove", dict(rec)))
        return True

    def move(self, uid, wx, wy):
        rec = self.find(uid)
        if rec is None:
            return "gone"
        trial = dict(rec, x=int(wx), y=int(wy))
        why = why_not(self.state, trial, ignore=(uid,))
        if why:
            return why
        self._do(("move", uid, (rec["x"], rec["y"]), (int(wx), int(wy))))
        return None

    def mirror(self, uid):
        rec = self.find(uid)
        if rec is None or not (item(rec["item"]) or {}).get("mirror", True):
            return False
        self._do(("mirror", uid))
        return True

    def copy_group(self, uids, dx, dy):
        """Copy several things, offset by (dx, dy). All or nothing; returns the count placed or a reason."""
        recs = [self.find(u) for u in uids if self.find(u)]
        new = []
        for r in recs:
            n = {"uid": self.state._next_uid + len(new), "item": r["item"], "x": r["x"] + dx, "y": r["y"] + dy,
                 "rot": 0, "mirror": r.get("mirror", False)}
            why = why_not(self.state, n)
            if why:
                return why
            new.append(n)
        for n in new:                       # later copies can't land on earlier ones
            if any(t in {tt for o in new if o is not n for tt in base_tiles(o)} for t in base_tiles(n)):
                return "the copies overlap"
        for n in new:
            self.state._next_uid = n["uid"] + 1
            self._pay_for(n)
            self.state.placed.append(n)
            self.undo_stack.append(("place", dict(n)))
        self.redo_stack.clear()
        self.on_change()
        return len(new)

    def paint_roads(self, tiles, surface):
        """Lay a road surface (None takes road up) over these world tiles, as one undoable stroke. Returns None, or
        why it can't."""
        from world.town.roads import apply, changes, earned, FANTASY
        if surface and not earned(surface, self.state):
            return f"{FANTASY[surface][0]} isn't yours yet. {FANTASY[surface][2]}"
        change = changes(self.state, tiles, surface)
        before = {k: self.state.roads.get(k) for k in change}
        why = apply(self.state, change, self.wallet)
        if why:
            return why
        self.undo_stack.append(("roads", change, before))
        del self.undo_stack[:-UNDO_DEPTH]
        self.redo_stack.clear()
        self.on_change()
        return None

    def undo(self):
        if not self.undo_stack:
            return False
        a = self.undo_stack[-1]
        from world.town.settlers import lived_in
        if a[0] == "place" and lived_in(a[1]["uid"], self.state):
            self.last_note = "somebody lives there now"
            return False
        a = self.undo_stack.pop()
        self._do(self._inverse(a), record=False)
        self.redo_stack.append(a)
        return True

    def redo(self):
        if not self.redo_stack:
            return False
        a = self.redo_stack.pop()
        self._do(a, record=False)
        self.undo_stack.append(a)
        return True
