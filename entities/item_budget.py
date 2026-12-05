"""The one formula that says how strong an item of a given level is allowed to be.

Kyle, 2026-10-31: "We need to audit all the items to follow a curve... as long as ours has SOME
formula, It can be home-brew but it MUST MUST be consistent!"

THE FORMULA WAS ALREADY HERE. Most of the game's 1300 items already sit on one curve - it was
simply never written down, so nothing could tell an item that had fallen off it. Shelf-King's
Roadbreaker (ilvl 39) and Favourite's Gurbashi Pike (ilvl 41) both land within half a level of
what this predicts, and they were authored months apart. What was missing was not a formula but
somewhere to keep it.

The shape is WoW Classic's, because that is the shape the existing items turned out to have:

    value      = ( SUM over stats of (amount * mod) ** 1.5 ) ** (2/3)
    slot_value = value * SLOT_MOD[slot]
    item_level = (slot_value + c) / m          # c, m depend on rarity

The 1.5 / 2/3 pair is what makes one huge stat cost more than the same total spread over two -
a 45-agility weapon is worth less than 30 agility and 15 stamina - which is why the curve holds
across items with very different stat lines.

SLOT_MOD is "how much weaker this slot's stats are for the same item level". A one-hander is
2.44 because it is worth a lot on its own through damage; a chest piece is 1.0 because its
stats are all it has.

WHAT IS HOME-BREW HERE. The slot modifiers and the rarity constants are Classic's. The stat
modifiers for everything except the five primaries were never documented anywhere we can read,
so they are FITTED to Frontier's own on-curve items by tools/audit_item_curve.py --fit and
pasted below. That makes the formula descriptive of what this game already does rather than an
import from another one - and it is still exactly one formula, which is the part Kyle cares
about.
"""

#: Primary stats are the unit. Everything else is expressed relative to one point of Strength.
PRIMARY = ("strength", "agility", "stamina", "intellect", "spirit")

#: stat -> cost per point, relative to a primary stat.
#: The five primaries are 1.0 by definition. The rest are fitted - see the module docstring and
#: tools/audit_item_curve.py --fit, which prints this table.
#: Fitted 2026-10-31 by audit_item_curve.py --fit over the items already on the curve.
#: A check on the method: attack_power came out at 0.490 and Classic's own table puts it at
#: 115/230 = 0.500. Nothing told the fit that. It recovered a documented constant from
#: Frontier's item data alone, which is the reason to believe the rest of the column.
STAT_MOD = {
    "strength": 1.0, "agility": 1.0, "stamina": 1.0, "intellect": 1.0, "spirit": 1.0,
    "armor": 0.345,
    "attack_power": 0.735,
    "block_rating": 1.9910,     # 19.91 a percent before ratings (15 Nov), / 10
    "block_value": 1.615,
    "crit_chance_physical": 1.5340,     # 15.34 a percent before ratings (15 Nov), / 10
    "crit_chance_spell": 1.3440,     # 13.44 a percent before ratings (15 Nov), / 10
    "defense_rating": 0.8420,     # 8.42 a percent before ratings (15 Nov), / 10
    "dodge_rating": 1.1285,     # 11.285 a percent before ratings (15 Nov), / 10
    "haste": 0.2230,     # 2.23 a percent before ratings (15 Nov), / 10
    "healing_power": 0.690,     # 1.725 before the 15 Nov power rescale (entities/power_scale.py), / 2.5
    "hit_rating": 1.3950,     # 13.95 a percent before ratings (15 Nov), / 10
    "spell_hit_rating": 1.3950,   # the same price: spell hit split from hit (15 Nov 2026)
    "mp5": 4.170,
    "parry_rating": 0.2140,     # 2.14 a percent before ratings (15 Nov), / 10
    "spell_power": 0.717,       # 1.345 before the 15 Nov power rescale, / 1.875
    # One school's power, priced 16 Nov 2026 from Kyle's own rule rather than fitted (Kyle, 14 Nov: "1 int =
    # 1.5 sp", and a single school about 1.8 since it only helps one school; entities/power_scale.py SCHOOL).
    # The game's cost table charges a school point 0.55 of an Intellect against generic power's 2/3, so on
    # this curve it costs spell_power x 0.55 / (2/3). Unpriced, every school-power wand and staff read as an
    # item worth nothing: Felwood's and the Plaguelands' casters sat at 1% to 15% of their budget.
    **{f"{_s}_spell_power": round(0.717 * 0.55 / (2 / 3), 3)
       for _s in ("fire", "frost", "arcane", "shadow", "nature", "holy")},
    # spell_penetration fitted to 0.0 - the items carrying it are explained entirely by their
    # other stats, so this game does not currently charge for it. Left out rather than written
    # as 0.0, so it shows up as "not priced" instead of as "free", which are different claims.
    #   not priced: spell_penetration, the resistances
}

#: slot -> stat budget per item level, at RARE. Fitted from Frontier's own 4,298 statted items
#: by tools/audit_item_curve.py --fit, not imported from anywhere.
#:
#: I started by importing WoW Classic's slot modifiers and rarity constants, and they reported
#: 81% of this game's items as broken. A formula that says four fifths of the content is wrong
#: is a wrong formula, not four fifths of wrong content. Classic's numbers describe Classic's
#: budget; Frontier's armour spends about a third of that, and Frontier's two-handers spend far
#: MORE than Classic's (Classic pays a 2H in weapon damage instead of stats, this game does
#: not). The curve was already in the data and already consistent - rare two-handers sit at
#: 1.232 with an interquartile spread of 0.11 - it simply had nowhere to live, so nothing could
#: tell an item that had fallen off it.
SLOT_K = {
    # Kyle, 2026-10-31: "I think we should bump this up roughly. It's too much of a
    # difference." The gap between the best and worst slot was 6.2x (2H 1.232 against a ring
    # 0.198) and is now 3.1x. He set chest/legs, head/shoulder/one-handers, the accessories and
    # ranged; the seven minor slots are mine, placed between his accessory 0.40 and medium 0.55
    # so the ordering he already had is preserved - without them a ring would have been worth
    # more than a pair of gloves.
    #
    # The numbers these replaced, which were FITTED from the game's own items and are what
    # tools/rescale_item_stats.py multiplied every authored item away from:
    #   2H 1.232 | chest .476 legs .473 | shoulder .372 head .370 | main_hand .324
    #   off_hand .290 | wrist .254 feet .251 shield .240 waist .237 hands .233
    #   neck .198 ring .198 trinket .193 back .192 | ranged .172
    "2H": 1.232,
    "chest": 0.650, "legs": 0.650,
    "head": 0.550, "shoulder": 0.550,
    "main_hand_weapon": 0.550, "off_hand_weapon": 0.500,
    "wrist": 0.450, "feet": 0.450, "shield": 0.450, "waist": 0.450, "hands": 0.450,
    "neck": 0.400, "ring": 0.400, "trinket": 0.400, "back": 0.400,
    "ranged_weapon": 0.400,
}

#: Rarity scales the whole budget. 0.787 is the median across all 17 slots and the slots agree
#: closely (0.75 to 0.90), which is itself evidence the game has been built to one rule.
#: The epic figure rests on two slots and 36 items, so it is the least trustworthy number here.
RARITY_MULT = {"uncommon": 0.787, "rare": 1.0, "epic": 1.242}

TWO_HANDED = {"axe_2h", "mace_2h", "sword_2h", "polearm", "staff"}


def slot_key(item):
    """Which budget line this item belongs to."""
    wt = item.get("weapon_type")
    if wt == "shield":
        return "shield"
    if wt in TWO_HANDED:
        return "2H"
    if wt:
        slot = item.get("slot")
        if slot in ("ranged", "off_hand"):
            return f"{slot}_weapon"
        return "main_hand_weapon"
    return item.get("slot")


def stat_value(item, mods=None):
    """The budget an item's stat line actually spends.

    The 1.5 / 2-3 pair is what makes one huge stat cost more than the same total split in two,
    so a 45-agility weapon is worth less than 30 agility plus 15 stamina. That shape is why one
    curve holds across items with very different stat lines.
    """
    mods = mods or STAT_MOD
    total = 0.0
    for group in ("primary_stats", "secondary_stats"):
        for stat, amount in (item.get(group) or {}).items():
            m = mods.get(stat)
            if m is None or amount is None or amount <= 0:
                continue
            total += (amount * m) ** 1.5
    return total ** (2.0 / 3.0) if total > 0 else 0.0


# ---------------------------------------------------------------------------------------------------------
# PRELIMINARY (Kyle, 15 Nov 2026: "Save these numbers as 'preliminary' and we can expand later"). The rate,
# the steepness by rarity and the raid-tier table below are a first pass, to be expanded with the raid tiers.
#
# PAST LEVEL 60 THE LINE BENDS. Kyle, 15 Nov 2026: "Things over lvl 60 and higher ilvl will need a better way
# to measure stats", and "I want past 60, especially with rares, epics and stuff to work towards that the
# linear line changes."
#
# Up to item level 60 a piece's budget is a straight line in its level, as it always was. Past 60 a rare or better
# spends as if its level were 60 x BEND_RATE^(levels past 60 x STEEPNESS[rarity]).
#
# STEEPER, 5 Dec 2026. Kyle: "if theres no real stat difference between ilvl 60 or ilvl 66 or ilvl 72", then "Lets
# steepen it. I want a sense of progression", "lets do 6%. Because numbers can get large, thats fine". It was 3.5% a
# level with blues at three quarters of it: an ilvl 66 party was about 11% stronger than a fresh 60 in blues, inside
# the sim's noise, so nothing past 60 felt like progress and gear couldn't keep fresh 60s out of Mulgore. Now it's 6%
# a level and blues climb at the full rate (an epic stays ahead through its rarity multiplier and its sockets):
#
#   item level            61     66     72     76     80     86     92
#   rare/epic budget lv   63.6   85.1  120.7  152.4  192.4  272.9  387.2   (the line: 61 66 72 76 80 86 92)
#   against an ilvl 60    x1.06  x1.42  x2.01  x2.54  x3.21  x4.55  x6.45
#
# Measured on real party members (5 Dec 2026): ilvl 66 blues +26-31% on each role's core stats over fresh 60 blues,
# ilvl 72 blues +67-78%. ARMOUR, BLOCK AND WEAPON DAMAGE BEND THE SAME WAY (gear_level below), so a physical class's
# weapon grows with its stats instead of staying on the old straight line.
#
# Every budget in the game asks this one function: LootGenerator (drops, shops), tools/build_crafted_gear.py
# (crafted, reputation), world/heroic.py (heroic rebuilds), and expected_budget below (the audits). Authored items past
# 60 were rescaled to the new curve in place by tools/rescale_past_60.py (keeping each item's place on its line).
# ---------------------------------------------------------------------------------------------------------
BEND_FROM = 60
BEND_RATE = 1.06
STEEPNESS = {"rare": 1.0, "epic": 1.0, "legendary": 1.15}


def budget_level(item_level, rarity):
    """The level an item's stat budget is computed at: its own up to 60, then bending upward for a rare or
    better (see above)."""
    lv = float(item_level or 0)
    k = STEEPNESS.get(rarity)
    if not k or lv <= BEND_FROM:
        return lv
    return max(lv, BEND_FROM * BEND_RATE ** ((lv - BEND_FROM) * k))


def gear_level(item_level, rarity):
    """The level an item's ARMOUR, BLOCK VALUE AND WEAPON DAMAGE are computed at: the same bend as its stats, so a
    weapon past 60 grows with the rest of the item (Kyle, 5 Dec 2026). Up to 60, and for commons and greens, its own
    level."""
    return budget_level(item_level, rarity)


def expected_budget(item):
    """What this item's level and rarity entitle it to spend, or None if it is off the table."""
    k = SLOT_K.get(slot_key(item))
    r = RARITY_MULT.get(item.get("rarity"))
    if k is None or r is None or not item.get("item_level"):
        return None
    return k * r * budget_level(item["item_level"], item.get("rarity"))


def budget_ratio(item, mods=None):
    """actual / allowed. 1.0 is exactly on curve; 0.5 is half the item it claims to be."""
    exp = expected_budget(item)
    if not exp:
        return None
    return stat_value(item, mods) / exp


# ---------------------------------------------------------------------------------------------------------
# PUTTING AN ITEM ON THE CURVE (16 Nov 2026). Kyle, on the generated rares scoring weak: "So if the item score
# is too weak we can improve it bro. We can look at the Felwood, Tempest Isle and the plaguelands all at once."
#
# LootGenerator spends a rare's budget as a plain sum split by its suffix, and this curve reads it through the
# 1.5 / 2-3 norm, so a generated rare lands anywhere from a tenth of its budget to on it depending on which
# suffix it rolled. Budget is linear in a uniform multiply (tools/rescale_item_stats.py), so multiplying every
# budget stat by target / ratio puts the item exactly on the line and keeps its stat mix. Weapon damage, speed
# and armour are not budget stats and don't move.
# ---------------------------------------------------------------------------------------------------------
#: the smallest rating an item carries, 0.5% (Kyle, 14 Nov: "No rating under 5 points"; tools/rating_pass.py MIN_RATING)
MIN_RATING = 5


def fit_to_curve(item, target=1.0):
    """Scale an item's budget stats in place so budget_ratio(item) is about `target`. Returns (before, after),
    or None when the item is off the table or has no priced stat to scale."""
    from entities.power_scale import RATING_KEYS
    before = budget_ratio(item)
    if not before:
        return None
    f = target / before
    for group in ("primary_stats", "secondary_stats"):
        stats = item.get(group) or {}
        for stat, amount in list(stats.items()):
            if amount is None or amount <= 0:
                continue
            v = amount * f
            if stat in RATING_KEYS:
                # A rating is whole points and never under 5 (0.5%), Kyle's floor (14 Nov), however the scale lands:
                # a scaled 5.9 Parry Rating or 4 Defense Rating reads as a leftover percent (tools/qa_rating_stats.py).
                stats[stat] = max(MIN_RATING, int(round(v)))
            elif isinstance(amount, int) or float(amount).is_integer():
                stats[stat] = max(1, int(round(v)))
            else:
                stats[stat] = round(v, 1)
    return before, budget_ratio(item)
