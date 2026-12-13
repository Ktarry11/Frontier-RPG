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

#: id -> (name, tier, what it does, the answer). The text is what the player reads, on the doors, the gate and in fights.
AFFIXES = {
    # ---- Mild
    "fortified": ("Fortified", MILD, "Trash has 30% more health and hits 15% harder.",
                  "Crowd control, area damage and interrupts."),
    "tyrannical": ("Tyrannical", MILD, "Bosses and elites have 30% more health and hit 15% harder.",
                   "Save your cooldowns for the end."),
    "overgrowth": ("Overgrowth", MILD, "Every 3 rounds, the healthiest enemy regrows 5% of its health.",
                   "Focus fire, and healing reduction cuts the regrowth."),
    "predators_instinct": ("Predator's Instinct", MILD,
                           "Enemies deal 20% more to whoever has the most health right now.",
                           "Rotate defensives, and let the tank carry it."),
    "desperate_measures": ("Desperate Measures", MILD,
                           "An enemy under 30% health deals 25% more and fills its turn meter 15% faster.",
                           "Finish them quickly, or stun them."),
    "hollow_chests": ("Hollow Chests", MILD,
                      "Some chests at the end of a depth are mimics: an elite fight that pays double.",
                      "Look a chest over before you open it."),
    # ---- Nasty
    "bursting": ("Bursting", NASTY,
                 "Every trash death bursts on the party: 3% of health a turn for 3 turns, stacking.",
                 "Spread the kills out, and keep heals over time rolling."),
    "sanguine_rot": ("Sanguine Rot", NASTY,
                     "Dying trash leaves a rot for 3 rounds: enemies heal 5% a round in it, and the party loses 2%.",
                     "Kill the last ones fast, and cleanse the rot off the party."),
    "sea_pressure": ("Sea-Pressure", NASTY, "Each of you pays 25% more for your most expensive ability.",
                     "Regeneration, cheaper rotations and drinks."),
    "mulgore_dark": ("Mulgore Dark", NASTY, "A killed enemy has a 20% chance to stand back up once, at 30% health.",
                     "Holy or shadow finishers keep them down, and area damage cleans up."),
    "mimicry": ("Mimicry", NASTY, "One marked enemy a pull turns the last ability used on it back, at half strength.",
                "Vary the opener, and kill or control the marked one first."),
    "last_laugh": ("The Last Laugh", NASTY, "The last enemy standing in a trash pull deals 50% more.",
                   "Save a stun or an interrupt for it."),
    "reprisal": ("Reprisal", NASTY, "Each enemy hits back once, for 20% of the first ability used on it.",
                 "Open with damage over time, pets or a defensive up."),
    "blood_price": ("Blood Price", NASTY, "Every ability that costs mana or energy also costs 2% of your health.",
                    "Efficient rotations, and healing to cover it."),
    # ---- Vicious
    "parasites": ("Parasites", VICIOUS,
                  "Someone starts each fight infected. Three turns later it bursts for 15% of their health and "
                  "jumps to someone else.",
                  "Cleanse the disease, or end the fight first."),
    "collector": ("The Collector", VICIOUS, "Every enemy death gives the survivors 5% more damage, up to 5 times.",
                  "Kill the dangerous ones first."),
    "gravebound": ("Gravebound", VICIOUS,
                   "The first enemy killed in a fight gives 15% of its health to the strongest one left.",
                   "Mind the kill order, and keep execute effects for the strong one."),
    "soulbound": ("Soulbound", VICIOUS, "The two strongest enemies share 25% of the damage either of them takes.",
                  "Hit them together."),
    "witness": ("The Witness", VICIOUS,
                "The first ability each of you uses in a fight is remembered, and an enemy throws it back later at "
                "half strength.",
                "Lead with something harmless."),
    "dread": ("Dread", VICIOUS, "When one of you dies, every enemy recovers 10% of its health.",
              "Keep everyone up, or bring them back fast."),
    # ---- Seam-touched (the 5th slot only)
    "phasing": ("Phasing", SEAM, "Each round, one enemy slips half out of the world and can't be hurt until its "
                                 "next turn.",
                "Damage over time keeps ticking through it, and area damage finds the rest."),
    "time_skip": ("Time Skip", SEAM, "Every 5th round, every cooldown on both sides jumps a turn forward.",
                  "Expect the enemy's big moves early."),
    "unending": ("The Unending", SEAM, "Every 5 rounds, the most wounded enemy restores 10% of its health.",
                 "Commit to kills instead of spreading damage."),
    "fractured_time": ("Fractured Time", SEAM, "Every 4th round, everyone's turn meter is shuffled.",
                       "Don't build a plan that needs a fixed order."),
    "unstable_magic": ("Unstable Magic", SEAM, "Every 3rd spell cast by either side sets off a surge: a burst of "
                                               "damage, healing or power.",
                       "Ride it. Some surges help."),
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


def answer(aid):
    return AFFIXES[aid][3]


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
    for aid, (_n, t, _w, _a) in AFFIXES.items():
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
