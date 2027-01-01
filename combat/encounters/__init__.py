"""
Encounter scripts: what makes each dungeon, and each boss, its own fight (29 Nov 2026).

Kyle, 29 Nov 2026: "I want each dungeon memorable!", "If we need systems. We build them. Anything", and "This will be
important for when raids are a thing". The design is docs/memorable_dungeons_pilot.md.

Two kinds of script, both plain classes that subclass encounters.base.Encounter:

    a BOSS script      runs a named boss's signature and phases (BOSSES[name])
    a DUNGEON RULE     runs for every fight inside a dungeon, trash included (RULES[dungeon name], and its floors)

The engine calls in at six points (combat/combat_engine.py): attach() when a fight starts, monster_turn() before a
monster acts (True means the script used its turn), on_ability() after any ally's ability resolves, after_turn() at
the end of every turn, and end() when the fight is won or lost. A boss with a script runs it INSTEAD of the generic
heroic tricks (combat/boss_tricks.py); a script reads monster._heroic for its heroic numbers.

Raids will register here the same way: a raid boss is a boss script with more phases.
"""
from combat.encounters import base  # noqa: F401  (Encounter, helpers)

BOSSES = {}
RULES = {}


def boss(*names):
    """Class decorator: this script runs the named boss(es)."""
    def wrap(cls):
        for n in names:
            BOSSES[n] = cls
        return cls
    return wrap


def rule(*dungeons):
    """Class decorator: this rule runs every fight inside the named dungeon(s) and their floors."""
    def wrap(cls):
        for d in dungeons:
            RULES[d] = cls
        return cls
    return wrap


def _load():
    # importing the dungeon modules registers their scripts
    from combat.encounters import broodspiral, athenaeum, gravity_foundry  # noqa: F401  (the pilot)
    from combat.encounters import (sunken_grotto, hanging_deep, ragefire, widows_lair, wailing_caverns,  # noqa: F401
                                   shadowpine_altar, shadowfang_keep, ambermill_tower)  # (batch 1)
    from combat.encounters import (blackfathom_deeps, razorfen_kraul, durnholde_keep, groms_rest,  # noqa: F401
                                   plague_depths, eldest_sequoia, stromgarde_keep)  # (batch 2)
    from combat.encounters import scarlet_monastery, batch3_south, batch3_north  # noqa: F401  (batch 3)
    from combat.encounters import batch4  # noqa: F401  (batch 4: built from patterns.py)
    from combat.encounters import batch5  # noqa: F401  (batch 5: level 57-60, several mechanics a boss)
    from combat.encounters import winterspring  # noqa: F401  (Mazthoril and Darkwhisper Gorge, 58-60)
    from combat.encounters import uldaman  # noqa: F401  (Uldaman, the Badlands' dungeon, 40-45)
    from combat.encounters import black_ordu  # noqa: F401  (the Black Ordu, the Steppes' home brew, 55-58)
    from combat.encounters import sea_dungeons  # noqa: F401  (the sea's five, heroic only, item level 69)
    from combat.encounters import caverns_bosses  # noqa: F401  (the Unwound Hours' seven, item level 75)
    from combat.encounters import caverns_deeps  # noqa: F401  (the Caverns' five heroic-only dungeons)
    from combat.encounters import leviathans  # noqa: F401  (the sea's four leviathans, raid level, item level 75)
    from combat.encounters import unmapped_originals  # noqa: F401  (the Unmapped's twenty originals)
    from combat.encounters import gallery_zero  # noqa: F401  (Gallery Zero, the Underdark raid)
    from combat.encounters import sunless_call  # noqa: F401  (the Sunless Call, the Tempest raid)
    from combat.encounters import fallen_bluff  # noqa: F401  (the Fallen Bluff, the largest T1 raid)
    from combat.encounters import underforge  # noqa: F401  (the Underforge of the First House, the Celestial raid)
    from combat.encounters import eighteen_thrones  # noqa: F401  (the Eighteen Thrones, T2's large raid)
    from combat.encounters import t2_hunts  # noqa: F401  (the nine of Thunvald, out in the open, tier 2)
    from combat.encounters import longfall  # noqa: F401  (Longfall, the third T2 raid)
    from combat.encounters import three_nights  # noqa: F401  (the Three Nights, the second T2 raid)
    from combat.encounters import himmelhval  # noqa: F401  (Himmelhval, the first T2 raid)
    from combat.encounters import lapidary  # noqa: F401  (the Lapidary, the Shardcut's dungeon, 13-16)
    from combat.encounters import founders_deep  # noqa: F401  (the Founders' Deep, the Crownlands' dungeon, 21-25)
    from combat.encounters import caelora_route  # noqa: F401  (the route's six wings, 26-47, scripted 17 Dec 2026)
    from combat.encounters import old_heroic_bosses  # noqa: F401  (nineteen older dungeons' heroic-only bosses)
    from combat.encounters import heroic_only_2  # noqa: F401  (the other thirty-nine's)
    from combat.encounters import eighth_ring  # noqa: F401  (Aurelion's first dungeon, 49-52)
    from combat.encounters import oubliette  # noqa: F401  (Aurelion's second dungeon, 52-56, two floors)
    from combat.encounters import spires_root  # noqa: F401  (Aurelion's third dungeon, 60, three floors)
    from combat.encounters import sundered_bastion  # noqa: F401  (the Veyrward March's dungeon, 39-43, two wings)
    from combat.encounters import thunder_axe_fortress  # noqa: F401  (Desolace North's dungeon, 34-38)
    from combat.encounters import maraudon  # noqa: F401  (Desolace South's dungeon, 44-52, three wings)
    from combat.encounters import dire_maul  # noqa: F401  (Dire Maul, 58-60, three wings and the evening)
    from combat.encounters import moonglade_deeps  # noqa: F401  (Moonglade: the Barrow Dens, the Empty Glade, the Drowned Moon)
    from combat.encounters import silithus_deeps  # noqa: F401  (Silithus: Tin Tamat and the Hive's Throat)
    from combat.encounters import ungoro_deeps  # noqa: F401  (Un'Goro: the Hall of Sorting, the Plume's Throat, three caves)
    from combat.encounters import old_caves  # noqa: F401  (the rebuilt caves, 22 Dec 2026 on)
    from combat.encounters import hollow_below  # noqa: F401  (under the Bone Fields, 60, heroic only, three layers)
    from combat.encounters import open_cage  # noqa: F401  (the Clutch and the Clapper)
    from combat.encounters import quiet_kingdom  # noqa: F401  (the King's Second Funeral and the Paupers' Vault)
    from combat.encounters import undelivered  # noqa: F401  (the Dead Letter Office and the Inkwell)
    from combat.encounters import dustwallow  # noqa: F401  (the Foundations, the Hag's Larder and the Emberden)
    from combat.encounters import low_sky  # noqa: F401  (the Cabinet of Stars, the Flue and the Spinning Room)
    from combat.encounters import backwater  # noqa: F401  (the First Cup, the Millward Waterworks and the Old Mouth)
    from combat.encounters import slack_tide  # noqa: F401  (the Office of Tomorrow's Weather, the Puddle and the Still Middle)
    from combat.encounters import round_road  # noqa: F401  (the Eighty-Eighth, the Whirl and the Kitchen on the Pass)
    from combat.encounters import colorless  # noqa: F401  (the Vat House, the Hare Warren and the Ochre Pit)
    from combat.encounters import petrified  # noqa: F401  (Full Fathom Five, the Air Pocket and the Swim-Through)
    from combat.encounters import upside  # noqa: F401  (the Crown, the Larder and Under the Pond)
    from combat.encounters import drowned  # noqa: F401  (Evensong, the Attic and the Font)
    from combat.encounters import long_shadow  # noqa: F401  (the Drover's Boot, the Dropped Crook and the Cowbell)
    from combat.encounters import wandering_wood  # noqa: F401  (the House That Stayed, the Hollow Log and the Nest)
    from combat.encounters import standing_sea  # noqa: F401  (the Big One, the Big Drum and the Squeezebox)
    from combat.encounters import wishing_well  # noqa: F401  (the Dandelion, the Bucket and the Birthday)
    from combat.encounters import snow_globe  # noqa: F401  (the Cat, the Walnut and the Cracker)
    from combat.encounters import darkshore  # noqa: F401  (the Lamplit House, Cliffspring Falls and Blackwood Den)
    from combat.encounters import hinterlands  # noqa: F401  (Jintha'Alor, the Stair Under the Stair, the Weaver's Cut and Skulk Rock)
    from combat.encounters import asher_road  # noqa: F401  (the five fights on Asher's road)
    from combat.encounters import tallows  # noqa: F401  (the Dipping House and the Cold Stubs)
    from combat.encounters import hush  # noqa: F401  (the Last Lamp, both floors, and the Moonmilk)
    from combat.encounters import old_light  # noqa: F401  (the Cut, both floors, the Old Shore and the Morning Sun)
    from combat.encounters import underbed  # noqa: F401  (the Pumphouse and the Long Drop)
    from combat.encounters import mythic_wings  # noqa: F401  (the eight wings that only open on a mythic run)
    from combat.encounters import mythic_wings_2  # noqa: F401  (and the second eight)
    from combat.encounters import mythic_wings_3  # noqa: F401  (and the third)
    from combat.encounters import mythic_wings_4  # noqa: F401  (and the fourth)
    from combat.encounters import mythic_wings_5  # noqa: F401  (and the fifth)
    from combat.encounters import mythic_wings_6  # noqa: F401  (and the sixth)
    from combat.encounters import mythic_wings_7  # noqa: F401  (and the seventh)
    from combat.encounters import mythic_wings_8  # noqa: F401  (and the eighth)
    from combat.encounters import mythic_wings_9  # noqa: F401  (and the ninth)
    from combat.encounters import mythic_wings_10  # noqa: F401  (and the tenth)
    from combat.encounters import mythic_wings_11  # noqa: F401  (and the eleventh)
    from combat.encounters import mythic_wings_12  # noqa: F401  (and the twelfth)
    from combat.encounters import mythic_wings_13  # noqa: F401  (and the thirteenth)
    from combat.encounters import mythic_wings_14  # noqa: F401  (and the Old Light's)
    from combat.encounters import mythic_wings_15  # noqa: F401  (and Wendway's)
    from combat.encounters import mythic_wings_16  # noqa: F401  (and the Vat House's)
    from combat.encounters import mythic_wings_17  # noqa: F401  (and Full Fathom Five's)
    from combat.encounters import mythic_wings_18  # noqa: F401  (and the Crown's)
    from combat.encounters import world_below  # noqa: F401  (the Well of Embers, the Deepest Well and the Kodo Road)
    from combat.encounters import erythra  # noqa: F401  (the Warmworks, the Long Flue and the Cold Cellar)
    from combat.encounters import skarhavn  # noqa: F401  (Thunvald: the Upturned Keel, the Salting Cellar and the Bell Pool)
    from combat.encounters import sunnavang  # noqa: F401  (Thunvald: the Tithe Barn, the Mole Run and the Turnip Cellar)
    from combat.encounters import kvernfoss  # noqa: F401  (Thunvald: the Ninth Mill, Behind the Last Fall and the Old Race)
    from combat.encounters import haugland  # noqa: F401  (Thunvald: the Long Barrow, the Hanging Graves and the Crowned Sett)
    from combat.encounters import stenhald  # noqa: F401  (Thunvald: the Long Feast, the Chimney Stair and Under the Boards)
    from combat.encounters import regndal  # noqa: F401  (Thunvald, step 2: the Rain-Wives' Hall, Where It Turns Round and Inside Old Drip)
    from combat.encounters import holmgang  # noqa: F401  (Thunvald, step 2: the Losers' Hall, Broken Oath and the Shield Cellar)
    from combat.encounters import stenmel  # noqa: F401  (Thunvald, step 2: Behind the Face, Under the Dune and the Reject Pile)
    from combat.encounters import tordenvik  # noqa: F401  (Thunvald, step 2: the Jar House, Where It Went In and Where the Thunder Goes)
    from combat.encounters import myrvann  # noqa: F401  (Thunvald, step 2: the Sunk Muster, Where It Grows Back and the Hollow Bank)
    from combat.encounters import glodmark  # noqa: F401  (Thunvald, step 3: The Linkworks, Inside the Chimney and The Cider Vault)
    from combat.encounters import nordglim  # noqa: F401  (Thunvald, step 3: The Unlit, Under the Drum and Old Hibbe's Sleep)
    from combat.encounters import isbrodd  # noqa: F401  (Thunvald, step 3: The Last Hut, The Ice Chimney and The Nest Under the Ledge)
    from combat.encounters import dypnatt  # noqa: F401  (Thunvald, step 3: Under the Dropped Stitch, The King's Side of the Loft and Inside the Hollow Root)
    from combat.encounters import sotviken  # noqa: F401  (Thunvald, step 4: The Long Store, Down the Runs and The Lamp Cellar)
    from combat.encounters import kongsfall  # noqa: F401  (Thunvald, step 4: The Long Audience, Under the Gold and the Cave With No Rock in It)
    from combat.encounters import hjarteslag  # noqa: F401  (Thunvald, step 4: The Drumhold, Behind the Gills and The First Hook)
    from combat.encounters import barskog  # noqa: F401  (Thunvald: the Night Hall, Inside the Grandmother and the Winter Den)
    from combat.encounters import vidmark  # noqa: F401  (Thunvald: the Hollow Reeve, Under Her Apron and the Short One's Quarry)
    from combat.encounters import arrebol  # noqa: F401  (the Long Evening, the Wedding Cut and the Dark Shift)
    from combat.encounters import mythic_wings_23  # noqa: F401  (and the Long Evening's)
    from combat.encounters import mythic_wings_24  # noqa: F401  (and Thunvald's, the sea road and the farm road)
    from combat.encounters import mythic_wings_25, mythic_wings_26, mythic_wings_27, mythic_wings_28  # noqa: F401  (and the rest of Thunvald's)
    from combat.encounters import mythic_wings_22  # noqa: F401  (and the Warmworks')
    from combat.encounters import mythic_wings_21  # noqa: F401  (and the Well of Embers')
    from combat.encounters import bone_country  # noqa: F401  (the Long Bone, the Ear and the Knuckle)
    from combat.encounters import mythic_wings_20  # noqa: F401  (and the Long Bone's)
    from combat.encounters import mythic_wings_19  # noqa: F401  (and Evensong's)


def scripted(name):
    _load()
    return name in BOSSES


def _dungeon_of(monster):
    zone = getattr(monster, "spawn_zone", None) or ""
    for d in RULES:
        if zone == d or zone.startswith(d + ":"):
            return d
    if getattr(monster, "is_boss", False):
        from world.difficulty import dungeon_bosses
        if getattr(monster, "name", None) in dungeon_bosses():
            # a boss spawned without its zone (a sim, a test): find its dungeon by name
            from combat.encounters.base import boss_dungeon
            d = boss_dungeon(monster.name)
            for r in RULES:
                if d and (d == r or d.startswith(r + ":")):
                    return r
    return None


def attach(engine):
    """Set up this fight's scripts. Safe to call on any fight: most have none. FRONTIER_ENCOUNTERS=off disables them
    (a measuring switch for tools/sim_endgame.py)."""
    import os
    if os.environ.get("FRONTIER_ENCOUNTERS", "").lower() == "off":
        engine._encounters = []
        return
    for a in list(getattr(engine, "allies", None) or []):
        a._enc_place = None                 # nobody's still in the last fight's cage
    _load()
    from combat.encounters.athenaeum import clear_lessons_outside
    clear_lessons_outside(engine)
    scripts = []
    seen_rule = set()
    for e in list(getattr(engine, "enemies", [])):
        cls = BOSSES.get(getattr(e, "name", None))
        if cls is not None:
            scripts.append(cls(engine, e))
        d = _dungeon_of(e)
        if d and d not in seen_rule:
            seen_rule.add(d)
            scripts.append(RULES[d](engine, e))
    # THE UNMAPPED's affixes (combat/encounters/unmapped.py): first, so it sees every monster turn before a boss
    # script takes one
    from combat.encounters.unmapped import UnmappedRule, in_unmapped
    if (in_unmapped(engine) or getattr(engine, "mythic", False)) and engine.enemies:
        scripts.insert(0, UnmappedRule(engine, engine.enemies[0]))
    # A MYTHIC BOSS's new ability (combat/encounters/mythic_twists.py), after its own script
    if getattr(engine, "mythic", False):
        from combat.encounters.mythic_twists import twist_for
        scripts += [t for t in (twist_for(engine, e) for e in list(engine.enemies) if getattr(e, "is_boss", False)) if t is not None]
    # A RAID BOSS on Untamed or Unbound has learned something (combat/encounters/raid_tiers.py)
    if any(getattr(e, "_raid_tier", "normal") != "normal" for e in engine.enemies):
        from combat.encounters.raid_tiers import learned_for
        for s in list(scripts):
            more = learned_for(engine, s.boss) if getattr(s, "RAID_BOSS", False) else None
            if more is not None:
                s.learned = more
                scripts.append(more)
    # A CLASS WEAPON'S TRIAL (combat/encounters/trials.py): the fight's own rule, and it's the only one
    from world.quest_fights import runner
    trial = runner().trial()
    if trial:
        from combat.encounters.trials import TRIALS
        scripts = [TRIALS[trial](engine, engine.enemies[0])]
    engine._encounters = scripts
    for s in scripts:
        s.claim_kit()
        s.scale_kit()
        s.start()


def _scripts(engine):
    return getattr(engine, "_encounters", None) or []


def monster_turn(engine, monster):
    for s in _scripts(engine):
        if s.monster_turn(monster):
            return True
    return False


def not_over(engine):
    """Everything on the other side is down. True if a script has it get up again."""
    return any([s.not_over() for s in _scripts(engine)])


def on_ability(engine, actor, ability, target, ok):
    for s in _scripts(engine):
        s.on_ability(actor, ability, target, ok)


def after_turn(engine, actor):
    eye, engine._eye = getattr(engine, "_eye", None), None        # a script sees the whole fight, wherever the actor is
    try:
        for s in _scripts(engine):
            s.after_turn(actor)
    finally:
        engine._eye = eye


def end(engine, victory):
    for s in _scripts(engine):
        s.end(victory)


def hints(engine):
    """What the scripts want a careful party to do right now (for the sim and, later, the UI): a dict of
    {"focus": [enemies to kill first], "hold": "attack"|"spells"|None, "defend": [allies who should defend],
     "dispel": [(ally, school)], "interrupt": [enemies], "hold_for": [allies who must not attack the boss now],
     "dot": an enemy that needs a damage-over-time kept on it, "taunt": an enemy the tank must taunt now,
     "save": [allies someone ELSE should shield or guard now], "mend": [captives the healer must heal free]}."""
    out = {"focus": [], "hold": None, "defend": [], "dispel": [], "interrupt": [], "hold_for": [], "dot": None,
           "taunt": None, "save": [], "mend": []}
    for s in _scripts(engine):
        s.hint(out)
    return out
