"""A LOWER RANK OF A SPELL, ON ITS OWN SLOT (Kyle, 24 Dec 2026: "pull downranked skills onto their action bar... just like wow
to help account for mana issues etc").

A bar slot holds an ability's id. "holy_light@3" is rank 3 of holy_light, and AbilityBook.get_ability answers it with a
LowerRank: the same ability in every way (its cooldown, its talents, its name, what it leaves on people) with its rank held
at 3. So it costs rank 3's mana and does rank 3's work, and how much of your gear's power it takes is already worked out
from its rank (combat/ability_scaling.downrank_penalty). A training or a level never moves it. The rank you'd cast anyway is
stored as the plain id, so that slot keeps up with you.
"""
from combat.abilities import Ability

MARK = "@"


def split(slot):
    """"holy_light@3" -> ("holy_light", 3); a plain id -> (id, None); a potion or an empty slot -> (it, None)."""
    if isinstance(slot, str) and MARK in slot:
        aid, _, n = slot.rpartition(MARK)
        if n.isdigit() and int(n) > 0:
            return aid, int(n)
    return slot, None


def base_id(slot):
    return split(slot)[0]


def slot_id(ability, rank_index=None):
    """What goes in a slot for this ability at ranks[rank_index]. The rank it's on now, or a later one, is the plain id."""
    if rank_index is None or not 0 <= rank_index < ability.current_rank_index:
        return ability.ability_id
    return f"{ability.ability_id}{MARK}{rank_index + 1}"


class LowerRank(Ability):
    """`ability` with its rank held down. It keeps nothing of its own: everything else is read from, and written to, the ability."""

    def __init__(self, ability, rank):          # noqa: super isn't called on purpose, there's nothing here to set up
        object.__setattr__(self, "_whole", ability)
        object.__setattr__(self, "_rank", rank)

    def __getattr__(self, name):                # only what isn't on the class: the ability's own fields
        if name.startswith("__") or name in ("_whole", "_rank"):
            raise AttributeError(name)
        return getattr(self._whole, name)

    def __setattr__(self, name, value):
        if name != "current_rank_index":
            setattr(self._whole, name, value)

    def __delattr__(self, name):
        delattr(self._whole, name)

    def __eq__(self, other):
        return getattr(other, "_whole", other) is self._whole

    def __hash__(self):
        return hash(self._whole)

    @property
    def current_rank_index(self):
        return min(self._rank - 1, self._whole.current_rank_index)

    @property
    def bar_id(self):
        return f"{self._whole.ability_id}{MARK}{self._rank}"

    @property
    def lower_rank(self):
        """The rank it's held at, or None once that's the rank its owner would cast anyway."""
        return self._rank if self._rank - 1 < self._whole.current_rank_index else None

    @property
    def cost(self):
        """What it asks for. A rank's own price is set for somebody of that rank's level, and mana prices don't climb evenly
        (a middle rank can be dearer than the one after it), so held on the bar a lower rank is priced off the one you'd cast
        now: the same share of its mana as of its work, and up to a tenth cheaper than that the further down you go. (At its own
        price, a level 43 heal cast at 60 healed three quarters more for its mana than the one you're meant to be using.)
        Only mana works this way, and a spell that does the same thing at every rank keeps its own price."""
        top, mine = self._whole.current_rank, self.current_rank
        own = min(mine["cost"], top["cost"])
        if own <= 0:
            return own
        if mine is top or getattr(self._whole.resource_type, "value", None) != "mana":
            return own if mine is not top else top["cost"]
        for key in ("effect_value", "heal_value", "absorb"):
            a, b = mine.get(key) or 0, top.get(key) or 0
            if isinstance(a, (int, float)) and isinstance(b, (int, float)) and 0 < a < b:
                r = a / b
                return max(1, round(top["cost"] * r * (0.9 + 0.1 * r)))
        return own

    def refresh_rank_for_level(self, *a, **k):
        return self._whole.refresh_rank_for_level(*a, **k)


# a default the class carries is only a default: what the ability itself says comes first
for _n, _v in list(vars(Ability).items()):
    if not _n.startswith("__") and not callable(_v) and not isinstance(_v, (property, staticmethod, classmethod)):
        setattr(LowerRank, _n, property(lambda self, _n=_n: getattr(self._whole, _n)))
