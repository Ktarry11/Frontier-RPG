"""WHO DID WHAT IN A FIGHT, for the end-of-fight window (ui/victory_window.py): health taken off the enemies, health put back, and health lost, per party member.

Only a fight with a player watching has one (`start`), so a sim runs exactly as it did. It counts health that really moved: no overkill and no overhealing.
A pet's work is its owner's. A tick belongs to whoever cast it (`source`), and anything else with no name on it to whoever's turn it is.
"""
LIVE = None


class Meter:
    def __init__(self, engine):
        self.engine, self.rows, self.source = engine, {}, None

    def _ours(self, who):
        if who is None:
            return None
        eng = self.engine
        if who in eng.pets:
            who = getattr(who, "owner", None) or getattr(who, "master", None) or who
        return who if who in eng.allies or who in eng.pets else None

    def _add(self, who, k, amount):
        if who is not None and amount > 0:
            self.rows.setdefault(id(who), [who.name, 0, 0, 0])[k] += amount

    def dealt(self, attacker, amount):
        self._add(self._ours(attacker) or self._ours(self.source) or self._ours(self.engine.current_actor), 1, amount)

    def healed(self, whom, amount):
        if self._ours(whom) is not None:
            self._add(self._ours(self.source) or self._ours(self.engine.current_actor) or self._ours(whom), 2, amount)

    def taken(self, who, amount):
        if who in self.engine.allies:
            self._add(who, 3, amount)

    def table(self):
        """[(name, damage, healing, taken)], whoever did the most first."""
        return sorted(((n, int(d), int(h), int(t)) for n, d, h, t in self.rows.values()), key=lambda r: -(r[1] + r[2]))


def start(engine):
    global LIVE
    LIVE = engine.fight_meter = Meter(engine)


def stop():
    global LIVE
    LIVE = None
