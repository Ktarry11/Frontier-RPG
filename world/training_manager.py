"""
Class training (Oct 2026): abilities and their higher ranks are bought from class trainers for gold.

Rules (Kyle's call: "Classic: pay to learn"):
  * The starter kit (every rank with level_req <= Character.FREE_TRAINING_LEVEL) is free and automatic.
  * Everything else is learned from a trainer of YOUR class, one ability at a time. Training an ability teaches the highest
    rank your level allows right now, at that rank's price - so skipping lower ranks never costs extra.
  * Price of a rank = COPPER_PER_LEVEL_SQ * level_req^2 copper (L10 = 6s, L20 = 24s, L40 = 96s, L60 = 2g16s), unless the
    ability JSON carries an explicit "train_cost" on that rank.
  * Talent-granted abilities, Shoot/Wand and companions' abilities are not trained (they keep level-based learning).
  * Old saves are grandfathered with every rank they could already cast (Character.from_dict).

Pure rules - the screen (ui/screens/travel_service_screen.py) is presentation, the dialog wiring is services_for_npc.
"""
import json
from pathlib import Path

COPPER_PER_LEVEL_SQ = 6

_TRAINERS = None


def trainers():
    """data/training/trainers.json -> {"class_trainers": {npc_id: class_name}, ...}"""
    global _TRAINERS
    if _TRAINERS is None:
        path = Path(__file__).parent.parent / "data" / "training" / "trainers.json"
        _TRAINERS = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"class_trainers": {}}
        # your town's trainers live in code (world/town/trainers.py), the way its waystones do
        from world.town.trainers import REGISTRY
        for k, v in REGISTRY.items():
            _TRAINERS.setdefault(k, {}).update(v)
    return _TRAINERS


def reload_trainers():
    global _TRAINERS
    _TRAINERS = None


def class_for_trainer(npc_id):
    return trainers().get("class_trainers", {}).get(npc_id)


def _rep(copper):
    """The trainer's price after the town's reputation discount (world/faction_manager.rep_price)."""
    from world.faction_manager import rep_price
    return rep_price(copper)


def rank_cost(ability, rank_number):
    rank = ability.ranks[rank_number - 1]
    if rank.get("train_cost") is not None:
        return int(rank["train_cost"])
    if rank["level_req"] <= 3:
        return 0
    return COPPER_PER_LEVEL_SQ * rank["level_req"] ** 2


def _highest_available_rank(ability, level):
    best = 0
    for number, rank in enumerate(ability.ranks, start=1):
        if level >= rank["level_req"]:
            best = number
    return best


#: TRAINERS TEACH UP TO THEIR LAND (Kyle, 3 Dec 2026: "trainer should never train skills over the level of the zone,
#: capital cities are excluded in this (org/UC/Aurelion/Bootybay)"). A trainer's cap is the top level of the zone it
#: stands in (data/zones/zone_levels.json); the capitals teach everything.
CAPITALS = {"orgrimmar", "undercity", "aurelion", "booty_bay"}


def zone_cap(zone):
    """The highest level a trainer standing in this zone teaches, or None for no limit."""
    from world.zone_keys import zone_key
    key = zone_key(zone or "")
    if not key or key in CAPITALS:
        return None
    try:
        import json
        from pathlib import Path
        d = json.loads((Path(__file__).resolve().parent.parent / "data/zones/zone_levels.json").read_text(encoding="utf-8"))
        levels = d.get("zones", d)
    except (OSError, ValueError):
        return None
    for name, band in levels.items():
        if zone_key(name) == key and isinstance(band, (list, tuple)) and len(band) == 2:
            return int(band[1])
    return None


def _level(character, cap):
    return character.level if cap is None else min(character.level, cap)


def offers(character, cap=None):
    """What a trainer of this character's class can teach right now, cheapest-level first.

    -> list of dicts: ability, name, rank (the rank that would be learned), from_rank (currently trained, 0 = new),
       cost, level_req, new (bool).  Only abilities with something to learn at the character's level are listed."""
    out = []
    if not getattr(character, "training_enabled", False):
        return out
    from combat import spec_kits as _sk
    _sk.apply(character)
    for ability in character.ability_book.get_all_abilities():
        if not getattr(ability, "trainable", False) or not getattr(ability, "spec_ok", True):
            continue        # another spec's spell is not on this trainer's list (combat/spec_kits.py)
        have = character.trained_ranks.get(ability.ability_id, 0)
        top = _highest_available_rank(ability, _level(character, cap))
        if top > have:
            out.append({
                "ability": ability, "name": ability.name, "rank": top, "from_rank": have,
                "cost": _rep(rank_cost(ability, top)), "level_req": ability.ranks[top - 1]["level_req"],
                "new": have == 0, "max_rank": len(ability.ranks),
                # The level this ABILITY first became teachable, which never changes. Used for
                # ordering, and for telling the player how long a skipped one has been waiting.
                "first_level": ability.ranks[0]["level_req"],
                "behind": max(0, character.level - ability.ranks[0]["level_req"]) if have == 0 else 0,
            })
    # ORDER BY THE ABILITY, NOT BY THE RANK ON OFFER. Kyle, 2026-10-31: "if we don't buy a skill,
    # like at lvl 4, then we grow too high of level we cant buy it, it vanishes from the option."
    #
    # It never left this list - a sweep of all 30 classes from level 1 to 60 finds zero abilities
    # that stop being offered while untrained. What it did was MOVE. Sorting by the offered rank's
    # level meant a skipped ability sank as the player levelled: Rejuvenation is the first row at
    # level 9 and the eleventh at level 14, renamed "(Rank 2)", with only seven rows on screen. The
    # one skill you still owe yourself was the hardest one in the list to find, and it got harder
    # every level.
    #
    # Keyed on the ability's FIRST rank now, so a skill holds the same place in the list for the
    # whole game, and anything never bought sorts above the rank-ups it shares a level with.
    out.sort(key=lambda o: (o["first_level"], 0 if o["new"] else 1, o["name"]))
    return out


def upcoming(character, limit=6, cap=None):
    """The next few things this character could train at a higher level (for the 'coming soon' rows)."""
    out = []
    if not getattr(character, "training_enabled", False):
        return out
    for ability in character.ability_book.get_all_abilities():
        if not getattr(ability, "trainable", False) or not getattr(ability, "spec_ok", True):
            continue
        have = max(character.trained_ranks.get(ability.ability_id, 0),
                   _highest_available_rank(ability, _level(character, cap)))
        if have < len(ability.ranks):
            nxt = ability.ranks[have]
            # The ability object rides along so the trainer screen can show its tooltip on
            # hover - "what am I working toward" is the most useful place to be able to read
            # one, and a name and a level is not an answer to that.
            out.append({"name": ability.name, "rank": have + 1, "level_req": nxt["level_req"],
                        "new": have == 0, "ability": ability})
    out.sort(key=lambda o: (o["level_req"], o["name"]))
    return out[:limit]


def train(character, party, ability_id, cap=None):
    """Buy the best currently-available rank of one ability. -> (ok, message)."""
    for offer in offers(character, cap):
        if offer["ability"].ability_id == ability_id:
            break
    else:
        return False, "There is nothing more I can teach you of that."
    cost = offer["cost"]
    if party is None or party.copper < cost:
        return False, "You can't afford that."
    if cost and not party.remove_currency(cost):
        return False, "You can't afford that."
    character.train_ability(ability_id, offer["rank"])
    ab = offer["ability"]
    label = ab.name if offer["new"] and offer["rank"] == 1 else f"{ab.name} (Rank {offer['rank']})"
    return True, f"You have learned {label}."
