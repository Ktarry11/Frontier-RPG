"""Blessings you find during a run of the Unmapped (shrines and events, world/unmapped/events.py). They last the rest of
the run and end with it. Loadout blessings, the ones you buy and take in, are a different set and come in U4.

id -> (name, what it does, stat mods it puts on each party member in a fight or None). The fights side is in
combat/encounters/unmapped.py; Lucky Find and Keen Eye pay out in world/unmapped/run.py.
"""
import random

BLESSINGS = {
    "borrowed_edge": ("Borrowed Edge", "Your party deals 8% more damage.", {"damage_dealt_pct": 8}),
    "quiet_mending": ("Quiet Mending", "Your party receives 15% more healing.", {"healing_taken_pct": 15}),
    "iron_skin": ("Iron Skin", "Your party takes 8% less damage.", {"damage_taken_pct": -0.08}),
    "quick_step": ("Quick Step", "Your party takes its turns 10% faster.", {"haste": 10}),
    "deep_lungs": ("Deep Lungs", "Your party has 10% more maximum health.", {"max_health_pct": 0.10}),
    "lucky_find": ("Lucky Find", "You find 25% more Charted Fragments.", None),
    "keen_eye": ("Keen Eye", "Bosses, elites and chests have a 3% better chance of gear.", None),
    "second_breath": ("Second Breath", "The first party member to die in each depth comes back at 30% health.", None),
    "bloodwarm": ("Bloodwarm", "Every enemy death heals your party for 3% of their health.", None),
    "running_start": ("Running Start", "Every fight starts with your party a quarter of a turn ahead.", None),
}

LUCKY_FIND = 0.25
KEEN_EYE = 0.03
SECOND_BREATH = 0.30
BLOODWARM = 0.03
HEAD_START = 25.0          # turn meter points (a turn is 100)


def name(bid):
    return BLESSINGS[bid][0]


def text(bid):
    return BLESSINGS[bid][1]


def mods(bid):
    return BLESSINGS[bid][2]


def pick(have, rng=random):
    pool = [b for b in BLESSINGS if b not in have]
    return rng.choice(pool) if pool else None
