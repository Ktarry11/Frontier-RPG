"""THE UNMAPPED's loadout blessings (Kyle, 13 Dec 2026). Bought at the Unmapped Outpost in town with Charted
Fragments, kept for good, and upgraded from rank 1 to 10. You load them into slots before a run, and they're on for
the whole party from the moment you go through the gate. They can't be swapped once you're inside.

    slots        4 to start, one more at depths 20, 40, 70 and 100 (your deepest on either track), up to 8
    buying       40, 80 or 150 Fragments by how strong it is (TIER)
    upgrading    to rank N costs 8 x N squared, so about 3,000 to take one from rank 1 to 10
    both tracks  the same blessings on the levelling track and the level 60 track

Each blessing is (name, group, price tier, rank 1 value, rank 10 value, text). The text has {v} where the value goes.
Values between ranks are a straight line from rank 1 to rank 10. What a blessing DOES is in three places: stat
blessings become a buff on every party member in a fight (STATS, read by combat/encounters/unmapped.py), the
fight-trick ones live in that same rule, and the run ones (Fragments, gear, doors, chests) in world/unmapped/run.py.
"""
MAX_RANK = 10
BASE_SLOTS = 4
SLOT_DEPTHS = (20, 40, 70, 100)
BUY = {1: 40, 2: 80, 3: 150}
UPGRADE_K = 8

GROUPS = ["Damage", "Healing", "Tanking", "Resistances", "Resources and speed", "Second chances", "Against affixes",
          "Run rewards", "Recruits"]

BLESSINGS = {
    # ---- Damage
    "whetstone_oil": ("Whetstone Oil", "Damage", 2, 2, 12, "+{v}% attack power."),
    "inkwell_draught": ("Inkwell Draught", "Damage", 2, 2, 12, "+{v}% spell power."),
    "steady_lantern": ("Steady Lantern", "Damage", 2, 1, 6, "+{v}% critical strike chance with attacks and spells."),
    "keen_edge": ("Keen Edge", "Damage", 2, 5, 30, "Critical strikes deal {v}% more damage."),
    "cartographers_patience": ("Cartographer's Patience", "Damage", 1, 1, 5, "+{v}% hit chance with attacks and "
                                                                             "spells."),
    "splitting_wedge": ("Splitting Wedge", "Damage", 1, 3, 15, "Your attacks ignore {v}% of enemy armour."),
    "seamfire_ink": ("Seamfire Ink", "Damage", 1, 5, 50, "Your spells ignore {v} of enemy resistances."),
    "opening_volley": ("Opening Volley", "Damage", 1, 10, 60, "Each party member's first damaging ability in a fight "
                                                               "deals {v}% more."),
    "executioners_mark": ("Executioner's Mark", "Damage", 2, 4, 25, "+{v}% damage to enemies below 25% health."),
    "giants_bane": ("Giant's Bane", "Damage", 2, 3, 15, "+{v}% damage to bosses and elites."),
    "chaff_cutter": ("Chaff Cutter", "Damage", 1, 4, 20, "+{v}% damage to normal enemies."),
    "wildfire_oil": ("Wildfire Oil", "Damage", 1, 3, 20, "Area attacks deal {v}% more damage."),
    "festering_ink": ("Festering Ink", "Damage", 1, 3, 20, "Damage over time effects you apply are {v}% stronger."),
    # ---- Healing
    "menders_thread": ("Mender's Thread", "Healing", 2, 2, 12, "+{v}% healing done."),
    "spring_water": ("Spring Water", "Healing", 2, 2, 12, "Your party receives {v}% more healing."),
    "slow_bloom": ("Slow Bloom", "Healing", 1, 3, 20, "Heals over time you apply are {v}% stronger."),
    "last_light": ("Last Light", "Healing", 2, 10, 50, "Heals on someone below 30% health are {v}% bigger."),
    "arcane_reservoir": ("Arcane Reservoir", "Healing", 2, 10, 50, "{v}% of overhealing becomes a shield."),
    "bloodless_clearing": ("Bloodless Clearing", "Healing", 1, 2, 12, "Winning a fight restores {v}% of everyone's "
                                                                      "health and mana."),
    "field_dressing": ("Field Dressing", "Healing", 1, 3, 20, "After every fight, everyone recovers {v}% of their "
                                                               "health."),
    # ---- Tanking
    "waymakers_bread": ("Waymaker's Bread", "Tanking", 2, 3, 15, "+{v}% Stamina."),
    "iron_rations": ("Iron Rations", "Tanking", 1, 4, 25, "+{v}% armour."),
    "stubborn_hide": ("Stubborn Hide", "Tanking", 2, 1, 6, "Your party takes {v}% less damage from everything."),
    "thick_hide_salve": ("Thick Hide Salve", "Tanking", 1, 2, 10, "Your party takes {v}% less physical damage."),
    "warding_chalk": ("Warding Chalk", "Tanking", 1, 2, 10, "Your party takes {v}% less magic damage."),
    "sure_footing": ("Sure Footing", "Tanking", 2, 0.5, 5, "+{v}% dodge and parry chance."),
    "quick_feet": ("Quick Feet", "Tanking", 2, 1, 10, "+{v}% dodge chance."),
    "riposte_oil": ("Riposte Oil", "Tanking", 2, 1, 8, "+{v}% parry chance."),
    "guardians_stance": ("Guardian's Stance", "Tanking", 2, 0.5, 5, "+{v}% parry and block chance."),
    "bulwark_rivets": ("Bulwark Rivets", "Tanking", 2, 1, 10, "+{v}% block chance, and blocks stop {w}% more "
                                                              "damage."),
    "shield_polish": ("Shield Polish", "Tanking", 1, 5, 40, "Shields give {v}% more armour."),
    "last_stand": ("Last Stand", "Tanking", 2, 5, 30, "Below 20% health, party members take {v}% less damage."),
    "rallying_cry": ("Rallying Cry", "Tanking", 2, 5, 20, "The first time your party drops below half its health in "
                                                          "a fight, everyone takes {v}% less damage for 2 turns."),
    "shared_burden": ("Shared Burden", "Tanking", 2, 3, 15, "{v}% of the damage taken by whoever has the least health "
                                                            "is spread across the rest of the party."),
    "loud_banner": ("Loud Banner", "Tanking", 1, 5, 30, "Your party generates {v}% more threat."),
    # ---- Resistances
    "emberward": ("Emberward", "Resistances", 1, 5, 50, "+{v} fire resistance."),
    "frostward": ("Frostward", "Resistances", 1, 5, 50, "+{v} frost resistance."),
    "natureward": ("Natureward", "Resistances", 1, 5, 50, "+{v} nature resistance."),
    "shadowward": ("Shadowward", "Resistances", 1, 5, 50, "+{v} shadow resistance."),
    "arcaneward": ("Arcaneward", "Resistances", 1, 5, 50, "+{v} arcane resistance."),
    "holyward": ("Holyward", "Resistances", 1, 5, 50, "+{v} holy resistance."),
    "prism_cloak": ("Prism Cloak", "Resistances", 3, 2, 20, "+{v} to every resistance."),
    # ---- Resources, cooldowns and speed
    "spring_of_the_clearing": ("Spring of the Clearing", "Resources and speed", 1, 5, 30, "+{v}% mana "
                                                                                         "regeneration."),
    "deep_well": ("Deep Well", "Resources and speed", 1, 2, 15, "+{v}% maximum mana."),
    "runners_breath": ("Runner's Breath", "Resources and speed", 1, 5, 30, "+{v}% energy and rage gained."),
    "thrifty_hands": ("Thrifty Hands", "Resources and speed", 2, 1, 8, "Every ability costs {v}% less."),
    "deep_reserves": ("Deep Reserves", "Resources and speed", 2, 10, 40, "Once per fight, anyone who falls below 20% "
                                                                         "mana or energy gets {v}% of it back."),
    "swift_wind": ("Swift Wind", "Resources and speed", 3, 1, 8, "+{v}% haste."),
    "quickstep_tincture": ("Quickstep Tincture", "Resources and speed", 2, 10, 50, "Every fight starts with your "
                                                                                   "party {v}% of a turn ahead."),
    "head_start": ("Head Start", "Resources and speed", 2, 1, 3, "At the start of each fight, your {v} longest "
                                                                 "cooldowns that are still running are 1 turn "
                                                                 "shorter."),
    "short_fuse": ("Short Fuse", "Resources and speed", 2, 5, 30, "{v}% chance that a cooldown you use comes back a "
                                                                  "turn early."),
    "echo_strike": ("Echo Strike", "Resources and speed", 2, 2, 12, "{v}% chance that an ability with no cooldown "
                                                                    "hits again at half strength."),
    "cleansing_bell": ("Cleansing Bell", "Resources and speed", 2, 6, 3, "Every {v} rounds, one harmful effect that "
                                                                         "can be cleansed comes off each of you."),
    "interrupting_shout": ("Interrupting Shout", "Resources and speed", 2, 10, 100, "{v}% chance that the first enemy "
                                                                                    "wind-up in each fight is "
                                                                                    "interrupted."),
    "steady_footing": ("Steady Footing", "Resources and speed", 2, 10, 100, "{v}% chance that each of you shrugs off "
                                                                            "the first stun in a fight."),
    # ---- Second chances
    "second_wind": ("Second Wind", "Second chances", 3, 10, 50, "The first party member to die is revived at {v}% "
                                                                "health, once every 5 depths."),
    "called_back": ("Called Back", "Second chances", 2, 10, 40, "A recruit who dies is revived when the fight is won, "
                                                                "at {v}% health."),
    "guardian_spirit": ("Guardian Spirit", "Second chances", 3, 5, 30, "{v}% chance that a killing blow leaves its "
                                                                       "target at 1 health instead, once per fight."),
    "grave_keepers_seal": ("Grave Keeper's Seal", "Second chances", 1, 10, 60, "Enemies that stand back up (Mulgore "
                                                                               "Dark) come back with {v}% less "
                                                                               "health."),
    # ---- Against affixes
    "affix_ward": ("Affix Ward", "Against affixes", 3, 5, 45, "One affix, picked at random when the run starts, is "
                                                              "{v}% weaker."),
    "burst_ward": ("Burst Ward", "Against affixes", 1, 10, 60, "Bursting deals {v}% less damage to your party."),
    "thornless_grip": ("Thornless Grip", "Against affixes", 1, 10, 60, "Reprisal and Mimicry hit you back for {v}% "
                                                                       "less."),
    "clean_blood": ("Clean Blood", "Against affixes", 1, 10, 60, "Parasites and Sanguine Rot deal {v}% less damage "
                                                                 "to your party."),
    # ---- Run rewards
    "surveyors_satchel": ("Surveyor's Satchel", "Run rewards", 3, 5, 40, "+{v}% Charted Fragments."),
    "lucky_pin": ("Lucky Pin", "Run rewards", 3, 0.5, 5, "+{v}% chance of gear from bosses, elites and chests."),
    "scavengers_eye": ("Scavenger's Eye", "Run rewards", 1, 5, 40, "+{v}% town goods."),
    "fat_purse": ("Fat Purse", "Run rewards", 1, 5, 40, "+{v}% gold from enemies."),
    "treasure_nose": ("Treasure Nose", "Run rewards", 2, 10, 60, "Chests hold {v}% more."),
    "curse_eater": ("Curse-Eater", "Run rewards", 2, 5, 40, "Curses pay {v}% more."),
    "hidden_passage": ("Hidden Passage", "Run rewards", 3, 3, 25, "{v}% chance of a gilded door among the doors. "
                                                                  "Every pull behind it is elite, and it pays double "
                                                                  "Charted Fragments with a much better chest."),
    "pathfinders_knot": ("Pathfinder's Knot", "Run rewards", 1, 1, 3, "Doors show more of what's behind them: "
                                                                      "{knot}"),
    "shrine_sense": ("Shrine Sense", "Run rewards", 1, 5, 30, "+{v}% chance that a depth has a shrine or event."),
    "merchants_whistle": ("Merchant's Whistle", "Run rewards", 2, 1, 3, "A travelling merchant waits at your first "
                                                                        "{v} checkpoints each run."),
    "generous_shrines": ("Generous Shrines", "Run rewards", 1, 10, 60, "Shrines and events that give Charted "
                                                                       "Fragments give {v}% more."),
    # ---- Recruits
    "campfire_stories": ("Campfire Stories", "Recruits", 1, 10, 60, "Recruits grow {v}% closer to you for each "
                                                                    "depth cleared."),
    "old_friends_rhythm": ("Old Friends' Rhythm", "Recruits", 2, 1, 3, "Recruits' personal abilities come back {v} "
                                                                       "turns sooner."),
    "shoulder_to_shoulder": ("Shoulder to Shoulder", "Recruits", 2, 0.5, 3, "Each recruit in the party gives everyone "
                                                                            "+{v}% damage and healing."),
    "settlers_charm": ("Settler's Charm", "Recruits", 1, 5, 30, "Settlers who come on a run are {v} points happier "
                                                                "for 3 market days afterwards."),
    "steady_company": ("Steady Company", "Recruits", 1, 1, 8, "Recruits take {v}% less damage."),
}

#: blessings that are plain stats on every party member: id -> [(stat key, scale)], the value times scale. Units
#: follow the game's own keys: most are percent points; max_health/max_mana/block_value/shield_armor are fractions;
#: damage_taken_pct is a fraction and negative is less.
STATS = {
    "whetstone_oil": [("attack_power_pct", 1)],
    "inkwell_draught": [("spell_power_pct", 1)],
    "steady_lantern": [("crit_chance_physical", 1), ("crit_chance_spell", 1)],
    "keen_edge": [("um_crit_damage", 0.01)],
    "cartographers_patience": [("hit_rating", 1), ("spell_hit_rating", 1)],
    "splitting_wedge": [("armor_penetration_pct", 1)],
    "seamfire_ink": [("spell_penetration", 1)],
    "menders_thread": [("healing_power_pct", 1)],
    "spring_water": [("healing_taken_pct", 1)],
    "arcane_reservoir": [("overheal_to_shield", 0.01)],
    "waymakers_bread": [("stamina_pct", 1)],
    "iron_rations": [("armor_pct", 1)],
    "stubborn_hide": [("damage_taken_pct", -0.01)],
    "thick_hide_salve": [("physical_damage_taken_pct", -1)],
    "warding_chalk": [("magic_damage_taken_pct", -1)],
    "sure_footing": [("dodge", 1), ("parry", 1)],
    "quick_feet": [("dodge", 1)],
    "riposte_oil": [("parry", 1)],
    "guardians_stance": [("parry", 1), ("block", 1)],
    "bulwark_rivets": [("block", 1), ("block_value_pct", 0.03)],
    "shield_polish": [("shield_armor_pct", 0.01)],
    "loud_banner": [("threat_generation_pct", 1)],
    "emberward": [("fire_resistance", 1)],
    "frostward": [("frost_resistance", 1)],
    "natureward": [("nature_resistance", 1)],
    "shadowward": [("shadow_resistance", 1)],
    "arcaneward": [("arcane_resistance", 1)],
    "holyward": [("holy_resistance", 1)],
    "prism_cloak": [(k, 1) for k in ("fire_resistance", "frost_resistance", "nature_resistance", "shadow_resistance",
                                     "arcane_resistance", "holy_resistance")],
    "spring_of_the_clearing": [("spirit_regen_pct", 0.01)],
    "deep_well": [("max_mana_pct", 0.01)],
    "thrifty_hands": [("all_ability_cost_pct", 0.01)],
    "swift_wind": [("haste", 1)],
}


def name(bid):
    return BLESSINGS[bid][0]


def group(bid):
    return BLESSINGS[bid][1]


def tier(bid):
    return BLESSINGS[bid][2]


def value(bid, rank):
    """The blessing's number at this rank (rank 1 to 10)."""
    _n, _g, _t, lo, hi, _txt = BLESSINGS[bid]
    r = max(1, min(MAX_RANK, int(rank)))
    return lo + (hi - lo) * (r - 1) / (MAX_RANK - 1)


def show(v):
    """A value for reading: whole when it's whole, one decimal when it isn't."""
    v = round(v, 1)
    return str(int(v)) if abs(v - int(v)) < 1e-9 else f"{v:.1f}"


KNOT = {1: "whether there's a shrine or event on the way.", 2: "whether there's a shrine or event on the way, and "
                                                               "which one.",
        3: "which shrine or event is on the way, and how many of its pulls are elite."}


def knot_level(rank):
    return 1 if rank < 5 else 2 if rank < 10 else 3


def text(bid, rank):
    """What it does at this rank, in plain words."""
    v = value(bid, rank)
    t = BLESSINGS[bid][5]
    if bid in ("head_start", "merchants_whistle", "old_friends_rhythm", "cleansing_bell"):
        v = round(v)
    w = show(v * 3) if bid == "bulwark_rivets" else ""
    return t.format(v=show(v), w=w, knot=KNOT[knot_level(rank)])


def buy_cost(bid):
    return BUY[tier(bid)]


def upgrade_cost(rank):
    """Fragments to go from rank-1 to this rank."""
    return UPGRADE_K * int(rank) * int(rank)


def slots(state=None):
    """How many blessings you can load: 4, and one more at each of SLOT_DEPTHS reached on either track."""
    from world.unmapped.run import records
    best = max(records(state)["best"].values() or [0])
    return BASE_SLOTS + sum(1 for d in SLOT_DEPTHS if best >= d)


def next_slot_at(state=None):
    from world.unmapped.run import records
    best = max(records(state)["best"].values() or [0])
    return next((d for d in SLOT_DEPTHS if best < d), None)


def book(state=None):
    """{"owned": {id: rank}, "loaded": [ids]}, kept with the town's Unmapped records."""
    from world.unmapped.run import records
    r = records(state)
    lo = r.setdefault("loadout", {})
    lo.setdefault("owned", {})
    lo.setdefault("loaded", [])
    return lo


def owned(state=None):
    return book(state)["owned"]


def loaded(state=None):
    """The loaded blessings that are owned, cut to the slots you have."""
    b = book(state)
    out = [x for x in b["loaded"] if x in b["owned"] and x in BLESSINGS]
    return out[:slots(state)]


def ranks_for_run(state=None):
    """{id: rank} for what's loaded, frozen into a run when it starts."""
    o = owned(state)
    return {x: o[x] for x in loaded(state)}


def buy(bid, wallet, state=None):
    """Buy at rank 1. Returns a line to show."""
    o = owned(state)
    if bid in o:
        return f"You already have {name(bid)}."
    w = wallet
    cost = buy_cost(bid)
    if not w.pay(fragments=cost):
        return f"{name(bid)} costs {cost} Charted Fragments. You have {w.count('charted_fragment')}."
    o[bid] = 1
    return f"You bought {name(bid)} for {cost} Charted Fragments."


def upgrade(bid, wallet, state=None):
    o = owned(state)
    if bid not in o:
        return f"You don't have {name(bid)} yet."
    if o[bid] >= MAX_RANK:
        return f"{name(bid)} is already at rank {MAX_RANK}."
    w = wallet
    cost = upgrade_cost(o[bid] + 1)
    if not w.pay(fragments=cost):
        return f"Rank {o[bid] + 1} costs {cost} Charted Fragments. You have {w.count('charted_fragment')}."
    o[bid] += 1
    return f"{name(bid)} is now rank {o[bid]}."


def load(bid, state=None):
    b = book(state)
    if bid not in b["owned"]:
        return f"You don't have {name(bid)} yet."
    if bid in b["loaded"]:
        return f"{name(bid)} is already loaded."
    if len(loaded(state)) >= slots(state):
        return "Every slot is full. Take one out first."
    b["loaded"] = loaded(state) + [bid]
    return f"{name(bid)} is loaded."


def unload(bid, state=None):
    b = book(state)
    b["loaded"] = [x for x in b["loaded"] if x != bid]
    return f"{name(bid)} is taken out."
