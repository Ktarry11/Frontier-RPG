"""Reworking found gear with your trade: research a piece from its duplicates, then improve it, your way.

The idea is Kyle's crafting friend's (16-17 Nov 2026, docs/crafting_raid_upgrades_BACKLOG.md): "If we get say a raid
leather chest piece and we like it, is there a way to improve upon it with leather working", then "put the upgrades in
a research type thing we can take duplicates and research them, destroying the piece to learn about upgrades", and
"Doesn't have to just be raid gear can be any gear that we don't initially craft". Kyle: "when we improve the item we
can pick WHAT to improve or add ... either boost the current stats, or add a new one".

Kyle's calls, 2 Dec 2026:
  * "2 upgrades per item, 2ilvl then 2ilvl": two reworks, each worth two item levels of stats;
  * "Anything can be added within cost": any priced stat, boosted or new, as long as the budget covers it (the item
    curve's own prices, entities/item_budget.py, so hit costs more points than agility);
  * "rerolls are fine": pay again to take the reworks off and spend them differently;
  * "1 item per research, not whole family": researching teaches that one piece (by name), nothing like it.

HOW IT WORKS
  1. Any gear you didn't craft can be reworked by the trade that matches it (TRADE_FOR): cloth by tailoring, leather
     and mail by leatherworking, plate, shields and metal weapons by blacksmithing, staves, bows, wands and polearms by
     woodworking, rings and necklaces by jewelcrafting, guns and trinkets by engineering.
  2. Research: destroy RESEARCH_COPIES duplicates of the piece (same name) to learn it. The plan stays with the
     character (Character.rework_known) and covers any later copy too.
  3. Rework: with the trade at the piece's skill (item level x 5, at most 300), spend kits and gold to add two item
     levels of stats to one stat you pick. Twice at most.
  4. Reroll: pay the same again to take every rework off, back to the piece as it dropped.
It never changes rarity or the name (the card shows "Reworked" and what was added), and it never touches crafted gear,
which has its own kits (world/upgrade_manager.py).

COST: the trade's own upgrade kits ("We 100% need kits"), from the band of the piece: one kit below item level 60,
two from 60 up (heroic and raid gear are meant to be expensive), plus gold that grows with the square of the level.
"""
import math

from entities.item_budget import STAT_MOD, budget_level, stat_value

#: the trades that rework found gear
TRADES = ("tailoring", "leatherworking", "blacksmithing", "woodworking", "jewelcrafting", "engineering")
RESEARCH_COPIES = 2
MAX_REWORKS = 2
ILVL_PER_REWORK = 2
#: stats that can't be bought: armour is the armour type's, not the budget's
NOT_FOR_SALE = {"armor"}
#: a rating is whole points and never under 5 (Kyle's floor)
MIN_RATING = 5

#: woodworking's weapons (the carvers make tomes, idols, totems and librams too); every other weapon is the smith's
WOOD_WEAPONS = {"staff", "bow", "crossbow", "wand", "polearm", "tome", "idol", "totem", "libram"}


def trade_for(item):
    """The trade that reworks this piece, or None."""
    if item is None or getattr(item, "is_crafted", False) or getattr(item, "storied", None):   # a Storied thing grows by its chapters
        return None
    return trade_of(item)


def trade_of(item):
    """The trade that a piece like this belongs to, crafted or found."""
    wt = getattr(item, "weapon_type", None)
    if wt:
        if wt == "gun":
            return "engineering"
        if wt in WOOD_WEAPONS:
            return "woodworking"
        return "blacksmithing"
    slot = getattr(item, "slot", None)
    if slot in ("neck", "ring", "ring1", "ring2", "finger"):
        return "jewelcrafting"
    if slot in ("trinket", "trinket1", "trinket2"):
        return "engineering"
    if slot == "relic":
        return "woodworking"
    at = getattr(item, "armor_type", None)
    if at == "cloth" or slot == "back":
        return "tailoring"
    if at in ("leather", "mail"):
        return "leatherworking"
    if at == "plate":
        return "blacksmithing"
    return None


def base_level(item):
    """The piece's item level as it dropped: reworks add levels, but the skill and the price stay the piece's own."""
    return int(getattr(item, "item_level", 1) or 1) - ILVL_PER_REWORK * int(getattr(item, "rework_count", 0) or 0)


def skill_for(item):
    return min(300, max(1, base_level(item) * 5))


def key_for(item):
    return getattr(item, "name", None)


def eligible(item):
    """A piece that can be reworked at all: found gear, of a slot a trade covers, with a stat line."""
    if trade_for(item) is None:
        return False
    if getattr(item, "rarity", "common") in ("poor", "common"):
        return False                     # white and grey gear carries no stats to rework (Kyle's rule)
    return bool(getattr(item, "primary_stats", None) or getattr(item, "secondary_stats", None))


# ------------------------------------------------------------------------------------------------------- research
def progress(character, item):
    return int((getattr(character, "rework_research", None) or {}).get(key_for(item), 0))


def known(character, item):
    return key_for(item) in (getattr(character, "rework_known", None) or set())


def duplicates(character, item):
    """Other copies of the same piece in the bag (never the one being kept, never one that's been reworked)."""
    return [i for i in getattr(character, "inventory", [])
            if i is not item and getattr(i, "name", None) == key_for(item) and not getattr(i, "rework_count", 0)
            and not getattr(i, "is_crafted", False)]


def research(character, item):
    """Destroy one duplicate toward learning the piece. Returns (ok, message)."""
    if not eligible(item):
        return False, "That can't be reworked."
    trade = trade_for(item)
    if trade not in (getattr(character, "known_professions", None) or []):
        return False, f"Researching this takes {trade.replace('_', ' ').title()}."
    if (getattr(character, "profession_skills", {}) or {}).get(trade, 0) < skill_for(item):
        return False, f"Researching this takes {trade.replace('_', ' ').title()} {skill_for(item)}."
    if known(character, item):
        return False, "You already know how to rework this."
    dupes = duplicates(character, item)
    if not dupes:
        return False, "You need another copy of it to take apart."
    character.inventory.remove(dupes[0])
    if not hasattr(character, "rework_research") or character.rework_research is None:
        character.rework_research = {}
    if not hasattr(character, "rework_known") or character.rework_known is None:
        character.rework_known = set()
    n = character.rework_research.get(key_for(item), 0) + 1
    if n >= RESEARCH_COPIES:
        character.rework_research.pop(key_for(item), None)
        character.rework_known.add(key_for(item))
        return True, f"You've worked out how {item.name} is made, and how to make it better."
    character.rework_research[key_for(item)] = n
    return True, f"You took a copy apart: {n} of {RESEARCH_COPIES}."


# --------------------------------------------------------------------------------------------------------- budget
def _stats(item):
    return {"primary_stats": dict(getattr(item, "primary_stats", None) or {}),
            "secondary_stats": dict(getattr(item, "secondary_stats", None) or {})}


def _group(stat):
    from entities.item_budget import PRIMARY
    return "primary_stats" if stat in PRIMARY else "secondary_stats"


def _value_with(item, stat, amount):
    d = _stats(item)
    g = _group(stat)
    d[g][stat] = d[g].get(stat, 0) + amount
    return stat_value(d)


def target_value(item):
    """What the stat line is worth after one more rework: two item levels further up the item's own curve."""
    lv = getattr(item, "item_level", 1) or 1
    r = getattr(item, "rarity", "rare")
    now = stat_value(_stats(item))
    a, b = budget_level(lv, r), budget_level(lv + ILVL_PER_REWORK, r)
    return now * (b / a) if a > 0 else now


def amount_for(item, stat):
    """How much of `stat` one rework buys on this piece, or 0 when the budget can't cover a whole point (or a rating's
    minimum)."""
    from entities.power_scale import RATING_KEYS
    if stat in NOT_FOR_SALE or stat not in STAT_MOD:
        return 0
    goal = target_value(item)
    lo, hi = 0.0, 1.0
    while _value_with(item, stat, hi) < goal and hi < 10000:
        hi *= 2
    for _ in range(40):
        mid = (lo + hi) / 2
        if _value_with(item, stat, mid) < goal:
            lo = mid
        else:
            hi = mid
    amt = int(math.floor(lo + 1e-6))
    if stat in RATING_KEYS:
        return amt if amt >= MIN_RATING else 0
    return amt if amt >= 1 else 0


#: ONLY ITS KIND'S STATS (Kyle, 12 Dec 2026, replacing 2 Dec's "Anything can be added within cost"): "An agility
#: leather chest can take hit or crit, never intellect". A piece's kind is read off the stats it already carries;
#: whatever it is, stamina is always welcome, and nothing its armour type can't carry is ever offered.
SCHOOLS = {"fire_spell_power", "frost_spell_power", "arcane_spell_power", "shadow_spell_power", "nature_spell_power",
           "holy_spell_power"}
KINDS = {
    "physical": {"strength", "agility", "attack_power", "crit_chance_physical", "hit_rating", "haste"},
    "caster": {"intellect", "spell_power", "crit_chance_spell", "spell_hit_rating", "haste", "mp5"} | SCHOOLS,
    "healer": {"intellect", "spirit", "healing_power", "crit_chance_spell", "mp5", "haste"},
    "tank": {"strength", "defense_rating", "dodge_rating", "parry_rating", "block_rating", "block_value", "hit_rating"},
}
#: the stats that say a piece is of a kind (a shared one like haste or intellect says nothing on its own)
MARKS = {
    "physical": {"strength", "agility", "attack_power", "crit_chance_physical"},
    "caster": {"spell_power", "spell_hit_rating"} | SCHOOLS,
    "healer": {"healing_power", "spirit"},
    "tank": {"defense_rating", "dodge_rating", "parry_rating", "block_rating", "block_value"},
}
#: what each armour type may carry at all (the same sets crafted gear is held to, tools/build_crafted_gear.ALLOWED)
_CASTER_ALL = {"spell_power", "healing_power", "mp5", "crit_chance_spell", "spell_hit_rating"} | SCHOOLS
ARMOUR_ALLOWS = {
    "cloth": {"intellect", "spirit", "stamina", "hit_rating", "haste"} | _CASTER_ALL,
    "leather": {"strength", "agility", "intellect", "spirit", "stamina", "attack_power", "crit_chance_physical",
                "hit_rating", "haste", "dodge_rating"} | _CASTER_ALL,
    "mail": {"strength", "agility", "intellect", "spirit", "stamina", "attack_power", "crit_chance_physical",
             "hit_rating", "haste", "dodge_rating", "defense_rating"} | _CASTER_ALL,
}


def kinds_of(item):
    """The kinds a piece is (one or two), read off its own stats; a piece with none of the marks (a plain stamina
    ring) takes the kind its stats lean nearest, else physical."""
    have = set(_stats(item)["primary_stats"]) | set(_stats(item)["secondary_stats"])
    got = [k for k, marks in MARKS.items() if have & marks]
    if not got:
        if have & {"intellect"}:
            got = ["caster"]
        else:
            got = ["physical"]
    return got


def allowed_stats(item):
    """Every stat a rework may add to this piece: its own stats, and its kind's."""
    have = set(_stats(item)["primary_stats"]) | set(_stats(item)["secondary_stats"])
    ok = {"stamina"} | have
    for k in kinds_of(item):
        ok |= KINDS[k]
    armour = (getattr(item, "armor_type", None) or "").lower()
    if armour in ARMOUR_ALLOWS and getattr(item, "slot", None) != "back":
        ok = {s for s in ok if s in ARMOUR_ALLOWS[armour] or s in have}
    return ok - NOT_FOR_SALE


def choices(item):
    """[(stat, amount, already_has)] every stat one rework could buy, the piece's own stats first."""
    have = set(_stats(item)["primary_stats"]) | set(_stats(item)["secondary_stats"])
    allowed = allowed_stats(item)
    out = []
    for stat in STAT_MOD:
        if stat not in allowed:
            continue
        amt = amount_for(item, stat)
        if amt:
            out.append((stat, amt, stat in have))
    out.sort(key=lambda t: (not t[2], t[0]))
    return out


# ----------------------------------------------------------------------------------------------------------- cost
def kit_for(item):
    """The trade's upgrade kit for this piece's band: the highest one whose recipe the piece's skill reaches."""
    from world.upgrade_manager import MATERIAL_KITS
    from world.recipe_manager import _load_all_recipes
    trade = trade_for(item)
    # jewellers and engineers work metal, so they spend the smiths' metal kits
    makers = {"jewelcrafting": ("jewelcrafting", "blacksmithing"), "engineering": ("engineering", "blacksmithing")}.get(
        trade, (trade,))
    want = skill_for(item)
    kit_name("")                                # loads the materials' names and prices
    # at the top several kits share a skill (the Master tier's blue and epic materials): a piece below item level 68
    # takes the cheapest of them, an epic-level piece the dearest
    dear = base_level(item) >= 68
    best = None
    for rid, (p, r) in _load_all_recipes().items():
        mid = (r.get("output") or {}).get("material_id")
        if p not in makers or mid not in MATERIAL_KITS:
            continue
        sk = r.get("skill_required", 0)
        if sk > want:
            continue
        price = _PRICES.get(mid, 0)
        cand = (sk, price if dear else -price, mid)
        if best is None or cand > best:
            best = cand
    return best[2] if best else None


_NAMES = {}
_PRICES = {}


def kit_name(kit_id):
    if not _NAMES:
        import json
        from pathlib import Path
        mats = json.loads((Path(__file__).resolve().parent.parent / "data" / "gathering" / "materials.json").read_text(
            encoding="utf-8"))["materials"]
        _NAMES.update({k: v.get("name", k) for k, v in mats.items()})
        _PRICES.update({k: v.get("sell_price", 0) for k, v in mats.items()})
    return _NAMES.get(kit_id, kit_id)


def cost(item):
    """(kit material id, how many, copper) for one rework or one reroll."""
    lv = base_level(item)
    return kit_for(item), (2 if lv >= 60 else 1), lv * lv * 3


def _can_pay(character, party, item):
    kit, n, cu = cost(item)
    if kit is None:
        return False, "No kit fits this piece."
    if character.get_material_quantity(kit) < n:
        return False, f"It takes {n} x {kit_name(kit)}."
    if party is not None and getattr(party, "copper", 0) < cu:
        return False, "You can't afford it."
    return True, ""


def _pay(character, party, item):
    kit, n, cu = cost(item)
    character.consume_material(kit, n)
    if party is not None:
        party.remove_currency(cu)


def at_hall(trade):
    """Are you in your town, with that trade's hall finished? Kyle, 12 Dec 2026: reworking is done at your town's
    hall, which gives the halls their job. Returns (ok, why not)."""
    try:
        from world.town.halls import has_hall
        return has_hall(trade)
    except Exception:          # noqa: BLE001
        return False, "Reworking is done at a crafting hall in your own town."


def can_rework(character, item):
    if not eligible(item):
        return False, "That can't be reworked."
    if not known(character, item):
        return False, f"Research it first: take apart {RESEARCH_COPIES} copies."
    trade = trade_for(item)
    if (getattr(character, "profession_skills", {}) or {}).get(trade, 0) < skill_for(item):
        return False, f"Reworking this takes {trade.replace('_', ' ').title()} {skill_for(item)}."
    if getattr(item, "rework_count", 0) >= MAX_REWORKS:
        return False, "It's been reworked as far as it goes."
    ok, why = at_hall(trade)
    if not ok:
        return False, why
    return True, ""


def rework(character, item, stat, party=None):
    """Spend one rework on `stat`. Returns (ok, message)."""
    ok, why = can_rework(character, item)
    if not ok:
        return False, why
    amt = amount_for(item, stat)
    if not amt:
        return False, "That stat costs more than one rework can buy here."
    ok, why = _can_pay(character, party, item)
    if not ok:
        return False, why
    _pay(character, party, item)
    g = _group(stat)
    stats = getattr(item, g)
    if stats is None:
        stats = {}
        setattr(item, g, stats)
    stats[stat] = stats.get(stat, 0) + amt
    item.rework_log = list(getattr(item, "rework_log", None) or []) + [{"stat": stat, "amount": amt}]
    item.rework_count = getattr(item, "rework_count", 0) + 1
    item.item_level = (item.item_level or 0) + ILVL_PER_REWORK
    item.hold_stamina()
    return True, f"{item.name}: +{amt} {stat.replace('_', ' ').title()}."


def reroll(character, item, party=None):
    """Take every rework off (paying one rework's price). Returns (ok, message)."""
    if not getattr(item, "rework_count", 0):
        return False, "There's nothing to take off."
    ok, why = _can_pay(character, party, item)
    if not ok:
        return False, why
    _pay(character, party, item)
    for entry in getattr(item, "rework_log", None) or []:
        g = _group(entry["stat"])
        stats = getattr(item, g) or {}
        left = stats.get(entry["stat"], 0) - entry["amount"]
        if left > 0:
            stats[entry["stat"]] = left
        else:
            stats.pop(entry["stat"], None)
    item.item_level = (item.item_level or 0) - ILVL_PER_REWORK * item.rework_count
    item.rework_log = []
    item.rework_count = 0
    return True, f"{item.name} is back as it was. You can rework it again."


def rework_tag(item):
    n = getattr(item, "rework_count", 0)
    return f"Reworked {n}/{MAX_REWORKS}" if n else None
