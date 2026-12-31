"""Everybody in your party can have trades of their own (Kyle, 30 Dec 2026: "Also recruits can't do professions yet.").

They learn from the same trainers, for your gold: pick their face at the top of the trainer's page. On the Professions screen you pick a face to see their trades and to have them make things. Everything comes out of your bags and goes
back into them, and it's their skill, their recipes and their three trades.

Out in the world nobody has to be picked. Whoever's the least skilled at it, and can still do it, does it (`gathering`). Kyle, 31 Dec 2026: "the game defaults to the lowest skilled recruit", because somebody at 200 was picking
the silverleaf that somebody at 20 needed. What needs somebody good (reading tracks) goes to whoever's best (`doing`). For crafting you pick a face.
"""


#: what belongs to whoever's carrying the bags, and not to whoever's doing the work
_BAGS = frozenset(("inventory", "inventory_capacity", "materials", "consumables", "equipment", "get_material_quantity", "has_materials", "consume_material", "add_material", "remove_material", "add_consumable", "remove_consumable",
                   "add_to_inventory", "remove_from_inventory", "copper", "_recalculate_derived_stats"))


class Hands:
    """Somebody's skill, and somebody else's bags. Everything that crafts or gathers takes one of these as if it were a character."""

    def __init__(self, worker, owner):
        object.__setattr__(self, "worker", worker)
        object.__setattr__(self, "owner", owner)

    def __getattr__(self, name):
        return getattr(self.owner if name in _BAGS else self.worker, name)

    def __setattr__(self, name, value):
        setattr(self.owner if name in _BAGS else self.worker, name, value)


def label(trade):
    """What a trade is called. Survival was First Aid until 31 Dec 2026, and it's still first_aid in every save."""
    return "Survival" if trade == "first_aid" else str(trade or "").replace("_", " ").title()


def of(worker, owner):
    return owner if worker is None or worker is owner else Hands(worker, owner)


def people(player, party, bench=True):
    """Who can have a trade: you, everybody with you, and the bench. Never Asher, or a stranger who's only here for the one run."""
    out = [player]
    for m in list(getattr(party, "members", ()) or ()) + (list(getattr(party, "bench", ()) or ()) if bench else []):
        if m is not player and m is not None and getattr(m, "recruit_id", None) not in (None, "asher") and not getattr(m, "finder_guest", None):
            out.append(m)
    return out


def doing(player, party, trade, need=0):
    """Who does this, out in the world: you if you can, or else whoever with you is best at it. If nobody can, it's you, and you're told why not."""
    best = None
    for m in people(player, party, bench=False):
        if m.knows_profession(trade) and m.profession_skills.get(trade, 0) >= need:
            if m is player:
                return player
            if best is None or m.profession_skills.get(trade, 0) > best.profession_skills.get(trade, 0):
                best = m
    return of(best, player)


def gathering(player, party, trade, need=0, learns=None):
    """Who picks it, mines it, fells it, skins it or fishes it: the least skilled of you who can. learns(who) says whether it'd still teach them anything, and anybody it would teach goes before anybody it wouldn't."""
    able = [m for m in people(player, party, bench=False) if m.knows_profession(trade) and m.profession_skills.get(trade, 0) >= need]
    if not able:
        return doing(player, party, trade, need)
    least = min(able, key=lambda m: (learns is not None and not learns(m), m.profession_skills.get(trade, 0), m is not player))
    return of(least, player)


def known(player, party):
    """Every trade that anybody with you knows."""
    return {t for m in people(player, party, bench=False) for t in (getattr(m, "known_professions", None) or ())}


def name(who, player):
    """"" for you, or "Ama" for somebody else, to go in front of what they did."""
    worker = getattr(who, "worker", who) if isinstance(who, Hands) else who
    return "" if worker is player else str(worker.name).split()[0]
