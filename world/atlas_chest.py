"""Atlas's Chest: the gear that a prestige takes off somebody, on a tab of the bank (ui/screens/bank_screen.py).

Kyle, 26 Dec 2026: "I say we find a way to deal with recruit gear so nothing is lost. This is 100% important. Imagine clearing fallen bluffs,
recruit gets an incredible weapon and its lost."

Each person's own things stay with that person (Character.prestige_chest, saved wherever they are), so nothing's ever in two places. This looks at
all of them together: you, everybody with you, and everybody at home (their saved copies, world/recruit_manager.py).

  comes back by itself   what a prestige packed away goes back on as soon as it can be worn (world/prestige.from_chest)
  stays until it's asked for   (`_chest_keep`) what somebody at home had outgrown when they caught up with you, and anything there was no room for
"""


def _keep(row):
    return bool(row.get("_chest_keep")) if isinstance(row, dict) else bool(getattr(row, "_chest_keep", False))


def _rows(party):
    """[(who it belongs to, their recruit id or None, the list it's in, place in the list)], you first, then who's with you, then who's at home."""
    out = []
    people = [party.player] + [m for m in list(party.members) + list(party.bench) if m is not party.player and not getattr(m, "_coop_owner", None)]
    for m in people:
        box = getattr(m, "prestige_chest", None) or []
        out += [(m.name, getattr(m, "recruit_id", None), box, i) for i in range(len(box))]
    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    here = {getattr(m, "recruit_id", None) for m in people}
    for rid, snap in sorted(rm.dismissed_characters.items(), key=lambda kv: str(kv[1].get("name"))):
        if rid in here or rid in rm.recruited_ids:
            continue
        box = snap.get("prestige_chest") or []
        out += [(snap.get("name") or rid, rid, box, i) for i in range(len(box))]
    return out


def load(row):
    """A saved item as an item."""
    if not isinstance(row, dict):
        return row
    from entities.item import Item
    it = Item.from_dict(row)
    it._chest_slot, it._chest_keep = row.get("_chest_slot"), bool(row.get("_chest_keep"))
    return it


def save(item):
    return dict(item.to_dict(), _chest_slot=getattr(item, "_chest_slot", None), _chest_keep=bool(getattr(item, "_chest_keep", False)))


class Chest:
    """All of it, wearing the Bank's (tab, index) shape for the bank screen."""
    PAGE = 48

    def __init__(self, party):
        self.party, self.page, self.tabs_owned = party, 0, 1
        self.look()

    def look(self):
        self.rows = [(who, rid, box, i, load(box[i])) for who, rid, box, i in _rows(self.party)]
        self.pages = max(1, -(-len(self.rows) // self.PAGE))
        self.page = max(0, min(self.page, self.pages - 1))
        return self

    def _row(self, i):
        k = self.page * self.PAGE + i
        return self.rows[k] if 0 <= k < len(self.rows) else None

    def get(self, _tab, i):
        r = self._row(i)
        return r[4] if r else None

    def owner(self, i):
        r = self._row(i)
        return r[0] if r else None

    def waits(self, i):
        """What it's waiting for, in a line."""
        r = self._row(i)
        if r is None:
            return ""
        need = int(getattr(r[4], "required_level", 0) or 0)
        return f"{r[0]}'s, from before" if _keep(r[2][r[3]]) else f"{r[0]}'s, and it goes back on at level {need}"

    def deposit(self, item, _tab=None):
        return None

    def withdraw(self, _tab, i):
        r = self._row(i)
        if r is None:
            return None
        r[2].pop(r[3])
        self.look()
        return r[4]


def count(party):
    return len(_rows(party))
