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


def _reserved():
    """Tiles that must stay clear: the waystone home and the ground round where you arrive."""
    hx, hy = to_map(*WAYSTONE_AT)
    return {(hx + dx, hy + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1, 2, 3)}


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
    tiles = base_tiles(rec)
    if not tiles:           # walk-through decor (flowers, ferns): only its foot needs to be on open land
        from world.town.town_map import box
        ax, ay, w, h = box(rec)
        tiles = [(ax + w // 2, ay + h - 1)]
    taken = occupied(state, ignore) if base_tiles(rec) else {}
    reserved = _reserved()
    for (mx, my) in tiles:
        wx, wy = to_world(mx, my)
        if (wx // CHUNK, wy // CHUNK) not in state.chunks:
            return "not on your land"
        if (mx, my) in taken:
            return "something's already there"
        if (mx, my) in reserved and base_tiles(rec):
            return "keep the waystone clear"
    return None


class Builder:
    """Changes to the town, with undo and redo. on_change() is called after every change (rebuild the map)."""

    def __init__(self, state, on_change=lambda: None):
        self.state = state
        self.on_change = on_change
        self.undo_stack = []
        self.redo_stack = []

    # every action is ("place", rec) | ("remove", rec) | ("move", uid, (x, y), (x2, y2)) | ("mirror", uid)
    def _do(self, action, record=True):
        kind = action[0]
        if kind == "place":
            self.state.placed.append(dict(action[1]))
            self.state._next_uid = max(self.state._next_uid, action[1]["uid"] + 1)
        elif kind == "remove":
            self.state.remove(action[1]["uid"])
        elif kind == "move":
            rec = self._rec(action[1])
            rec["x"], rec["y"] = action[3]
        elif kind == "mirror":
            rec = self._rec(action[1])
            rec["mirror"] = not rec.get("mirror", False)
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
        return action                     # mirror undoes itself

    def _rec(self, uid):
        return next(r for r in self.state.placed if r["uid"] == uid)

    def find(self, uid):
        return next((r for r in self.state.placed if r["uid"] == uid), None)

    # ------------------------------------------------------------------ the verbs
    def place(self, item_id, wx, wy, mirror=False):
        """Put a new thing down. Returns (record, None) or (None, reason)."""
        rec = {"uid": self.state._next_uid, "item": item_id, "x": int(wx), "y": int(wy), "rot": 0,
               "mirror": bool(mirror and (item(item_id) or {}).get("mirror", True))}
        why = why_not(self.state, rec)
        if why:
            return None, why
        self.state._next_uid += 1
        self._do(("place", rec))
        return rec, None

    def remove(self, uid):
        rec = self.find(uid)
        if rec is None:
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
            self._do(("place", n))
        return len(new)

    def undo(self):
        if not self.undo_stack:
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
