"""THE UNMAPPED's affixes (claude/unmapped_affixes_curses_blessings_DRAFT.md v3, approved by Kyle 11 Dec 2026).

A run rolls its own affixes and keeps them to the end. Slots open with depth, up to five, and each slot draws from its
own tiers: the 5th only from the Seam-touched pool. When a slot opens at a checkpoint, each door on the way there offers
a different affix for it, so the door you take is the affix you add. A run started at a checkpoint rolls every slot
already open there.

What each affix DOES in a fight is combat/encounters/unmapped.py; how strong a monster is at the start (Fortified,
Tyrannical) is run.dress. This file is the list, the slots and the rolling.
"""
import random

MILD, NASTY, VICIOUS, SEAM = "mild", "nasty", "vicious", "seam"
TIER_NAMES = {MILD: "Mild", NASTY: "Nasty", VICIOUS: "Vicious", SEAM: "Seam-touched"}

#: id -> (name, tier, what it does). Plain words: what happens, never how to beat it (Kyle, 13 Dec 2026: "stop being
#: clever with affix messages... Use plain language").
AFFIXES = {
    # ---- Mild
    "fortified": ("Fortified", MILD, "Normal enemies have 30% more health and deal 15% more damage."),
    "tyrannical": ("Tyrannical", MILD, "Bosses and elites have 30% more health and deal 15% more damage."),
    "overgrowth": ("Overgrowth", MILD, "Every 3 rounds, the enemy with the most health heals 5% of its health."),
    "predators_instinct": ("Predator's Instinct", MILD,
                           "Enemies deal 20% more damage to whoever in your party has the most health."),
    "desperate_measures": ("Desperate Measures", MILD,
                           "Enemies below 30% health deal 25% more damage and take their turns 15% faster."),
    "hollow_chests": ("Hollow Chests", MILD,
                      "Some chests at the end of a depth are mimics. A mimic is an elite fight that drops double "
                      "loot."),
    # ---- Nasty
    "bursting": ("Bursting", NASTY, "When a normal enemy dies, everyone in your party loses 3% of their health each "
                                    "turn for 3 turns. Each death adds another stack."),
    "sanguine_rot": ("Sanguine Rot", NASTY, "When a normal enemy dies, it leaves a rot for 3 rounds. Enemies heal 5% "
                                            "each round, and your party loses 2% each turn from a magic effect."),
    "sea_pressure": ("Sea-Pressure", NASTY, "Each party member's most expensive ability costs 25% more."),
    "mulgore_dark": ("Mulgore Dark", NASTY,
                     "Each enemy that dies has a 20% chance to come back once with 30% health."),
    "mimicry": ("Mimicry", NASTY, "One enemy in each fight is marked. On its turn, it uses the last ability you "
                                  "used on it back at you, at half strength."),
    "last_laugh": ("The Last Laugh", NASTY, "In fights without a boss, the last enemy alive deals 50% more damage."),
    "reprisal": ("Reprisal", NASTY, "The first time you damage each enemy, it deals 20% of that damage back to you."),
    "blood_price": ("Blood Price", NASTY, "Abilities that cost mana or energy also cost 2% of your health."),
    # ---- Vicious
    "parasites": ("Parasites", VICIOUS, "One party member starts each fight with a parasite, a disease effect. "
                                        "After 3 of their turns, it deals 15% of their health and moves to "
                                        "someone else."),
    "collector": ("The Collector", VICIOUS,
                  "Each time an enemy dies, the others deal 5% more damage, up to 25% more."),
    "gravebound": ("Gravebound", VICIOUS, "The first enemy to die in each fight gives 15% of its maximum health to "
                                          "the enemy with the most health."),
    "soulbound": ("Soulbound", VICIOUS, "The two enemies with the most health share 25% of the damage either of "
                                        "them takes."),
    "witness": ("The Witness", VICIOUS, "The first ability each party member uses in a fight is copied. Later, an "
                                        "enemy uses it on that party member at half strength."),
    "dread": ("Dread", VICIOUS, "When a party member dies, every enemy heals 10% of its health."),
    # ---- Seam-touched (the 5th slot only)
    "phasing": ("Phasing", SEAM, "Each round, one enemy is phased out until its next turn. Single-target attacks "
                                 "can't hit it, but damage over time and area attacks still do."),
    "time_skip": ("Time Skip", SEAM, "Every 5 rounds, every cooldown on both sides goes down by 1 turn."),
    "unending": ("The Unending", SEAM, "Every 5 rounds, the enemy with the lowest health heals 10% of its health."),
    "fractured_time": ("Fractured Time", SEAM, "Every 4 rounds, the turn order is shuffled."),
    "unstable_magic": ("Unstable Magic", SEAM, "Every 3rd spell cast by anyone causes a random surge: damage to one "
                                               "of the caster's enemies, healing for one of the caster's allies, or "
                                               "mana or energy for the caster."),
}

#: pairs that undo or repeat each other never roll together
CLASHES = {frozenset(("overgrowth", "unending")), frozenset(("mimicry", "witness"))}

#: (depth the slot opens at, tiers it draws from), per track
SLOTS = {
    "60": [(5, (MILD,)), (40, (MILD, NASTY)), (90, (NASTY, VICIOUS)), (140, (VICIOUS,)), (200, (SEAM,))],
    "levelling": [(5, (MILD,)), (20, (MILD, NASTY)), (45, (NASTY, VICIOUS)), (70, (VICIOUS,))],
}


def name(aid):
    return AFFIXES[aid][0]


def tier(aid):
    return AFFIXES[aid][1]


def text(aid):
    return AFFIXES[aid][2]


def slots_open(track, depth):
    """How many slots are open at this depth."""
    return sum(1 for d, _ in SLOTS.get(track, SLOTS["60"]) if depth >= d)


def slot_opening_at(track, depth):
    """The slot index (0-based) that opens exactly at this depth, or None."""
    for i, (d, _) in enumerate(SLOTS.get(track, SLOTS["60"])):
        if d == depth:
            return i
    return None


def candidates(track, slot, have):
    """Affixes that could fill `slot` alongside the ones a run already has."""
    tiers = SLOTS.get(track, SLOTS["60"])[slot][1]
    out = []
    for aid, (_n, t, _w) in AFFIXES.items():
        if t not in tiers or aid in have:
            continue
        if any(frozenset((aid, h)) in CLASHES for h in have):
            continue
        out.append(aid)
    return out


def roll(track, slot, have, rng=random, n=1):
    """n different affixes for `slot` (fewer if there aren't that many)."""
    pool = candidates(track, slot, have)
    rng.shuffle(pool)
    return pool[:n]


def roll_open(track, depth, rng=random):
    """A run started at `depth`: one affix for every slot already open there."""
    have = []
    for slot in range(slots_open(track, depth)):
        got = roll(track, slot, have, rng)
        if got:
            have.append(got[0])
    return have
