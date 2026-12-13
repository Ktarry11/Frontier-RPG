"""THE UNMAPPED's curses (claude/unmapped_affixes_curses_blessings_DRAFT.md B, approved 11 Dec 2026).

Curses are offered between depths and are always optional. You take one for the rest of the run in exchange for more
Charted Fragments and, for most, a better chance at gear. They stack, and a wipe ends them with the run.

Three of the approved twenty leaned on things that aren't built yet, so they pay or work slightly differently for now:
the Stranger's Face draws its pulls from somewhere else in the world (the stranger pool is U5) and pays gear instead of
rare props; Fraying switches off one of the blessings you found on the run (loadout blessings are U4); Inheritance
pays a guaranteed piece of gear at the next checkpoint instead of a rare prop.

Every curse says plainly what it does and what it pays. What each one DOES is spread where it happens: fights in
combat/encounters/unmapped.py, the depth in world/unmapped/run.py, the screens in ui/unmapped_panel.py.
"""
import random

#: id -> (name, what it does, Fragments bonus, gear bonus, extra pay or None)
CURSES = {
    "long_walk": ("Curse of the Long Walk", "Your party doesn't regain health or mana on its own between fights.",
                  0.25, 0.0, None),
    "thin_air": ("Curse of Thin Air", "Your party has 10% less maximum health.", 0.15, 0.03, None),
    "unwelcome_guest": ("Curse of the Unwelcome Guest", "An extra elite joins the boss at the end of every depth.",
                        0.30, 0.05, None),
    "empty_pockets": ("Curse of Empty Pockets", "You can't use potions, food or drink for the rest of the run.",
                      0.35, 0.0, None),
    "strangers_face": ("Curse of the Stranger's Face", "The enemies in each depth come from somewhere else in the "
                                                       "world, not from where the depth was torn.",
                       0.15, 0.03, None),
    "slow_hands": ("Curse of Slow Hands", "Every cooldown your party uses lasts 2 turns longer.", 0.25, 0.03, None),
    "broken_compass": ("Curse of the Broken Compass", "The doors don't show where they go or who's waiting. You "
                                                      "pick blind.", 0.10, 0.05, None),
    "echoes": ("Curse of Echoes", "Each boss comes back on the next depth at half health, beside that depth's boss.",
               0.25, 0.0, "Bosses roll their loot twice."),
    "fraying": ("Curse of Fraying", "Each depth, one blessing you found on this run is switched off for that depth.",
                0.20, 0.0, None),
    "no_quarter": ("Curse of No Quarter", "Your party receives 15% less healing.", 0.30, 0.04, None),
    "unbanked": ("Curse of the Unbanked", "The next checkpoint doesn't bank. You have to reach the one after it.",
                 0.45, 0.06, None),
    "twin_affix": ("Curse of the Twin Affix", "Your next affix slot opens now, rolled from the tier after it.",
                   0.35, 0.05, None),
    "mute_steel": ("Curse of Mute Steel", "Weapons and trinkets never set off their chance effects.", 0.25, 0.04, None),
    "old_blood": ("Curse of Old Blood", "Every enemy is one level higher.", 0.25, 0.04, None),
    "broken_oath": ("Curse of the Broken Oath", "Your recruits can't use their own personal abilities.",
                    0.40, 0.05, None),
    "red_thread": ("Curse of the Red Thread", "Whoever in your party has dealt the most damage in a fight takes 20% "
                                              "more damage from enemies.", 0.25, 0.04, None),
    "empty_throne": ("Curse of the Empty Throne", "Every boss fight gets one more affix from the tiers you've "
                                                  "opened.", 0.40, 0.05, None),
    "hollow_party": ("Curse of the Hollow Party", "One random party member starts every fight with all their "
                                                  "abilities on cooldown.", 0.30, 0.0, None),
    "withering": ("Curse of Withering", "Your party loses 2% maximum health for every depth from now on, up to 20%.",
                  0.40, 0.05, None),
    "inheritance": ("Curse of Inheritance", "Each boss takes one ability from the boss before it.", 0.50, 0.0,
                    "A guaranteed piece of gear at the next checkpoint."),
}

#: a curse is offered after every OFFER_EVERY depths cleared (not on a checkpoint), CHOICES to pick from
OFFER_EVERY = 3
CHOICES = 2
WITHERING_STEP, WITHERING_CAP = 0.02, 0.20
THIN_AIR = 0.10


def name(cid):
    return CURSES[cid][0]


def text(cid):
    return CURSES[cid][1]


def pays(cid):
    """What it pays, in plain words."""
    _n, _t, frag, gear, extra = CURSES[cid]
    bits = [f"+{int(round(frag * 100))}% Charted Fragments"]
    if gear:
        bits.append(f"+{int(round(gear * 100))}% gear chance")
    out = " and ".join(bits) + "."
    if extra:
        out += " " + extra
    return out


def fragment_bonus(curses):
    return sum(CURSES[c][2] for c in curses if c in CURSES)


def gear_bonus(curses):
    return sum(CURSES[c][3] for c in curses if c in CURSES)


def offer_due(depth, checkpoint):
    return depth % OFFER_EVERY == 0 and depth % checkpoint != 0


def offer(have, rng=random, n=CHOICES):
    pool = [c for c in CURSES if c not in have]
    rng.shuffle(pool)
    return pool[:n]
