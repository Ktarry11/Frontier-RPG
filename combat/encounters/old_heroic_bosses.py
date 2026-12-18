"""
Heroic-only bosses in eighteen older dungeons (17 Dec 2026; tools/build_old_heroic_bosses.py places them and writes
their kits, loot and lore). docs/heroic_design.md's stage 3 always meant "now and then a heroic-only boss", and Kyle,
17 Dec 2026: "heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old bosses have
stronger + new mechanics".

On heroic every older boss already carries one trick from combat/boss_tricks.py (a wind-up to interrupt, a crush to
brace for, an affliction to dispel), so these lean on the other answers: taunting adds off the healer, killing adds,
bursting someone free, holding burst or spells, sharing a soak, racing. Two each, mixed across the set. They only
fight on heroic, so the normal halves of their numbers are placeholders no fight reads.

  Grokk the Pit-Drummer (Ragefire Chasm)         Drum Up the Deep (kill the troggs), The Vents Roar (shared soak)
  The Dreamed Serpent (Wailing Caverns)          Drowning Dream (interrupt), The Dream Deepens (a race)
  Ashenmaw, Mother of the Pack (Shadowfang)      Feed the Pups (taunt), Dragged to the Den (burst)
  The Deep Mandible (the Broodspiral)            Mandible Sweep (brace a row), Carapace Wall (kill the guards)
  Tidecaller Nessara (Blackfathom Deeps)         Drowning Curse (curse removal), Tidal Mirror (hold spells)
  The Ridge Thorn (Razorfen Kraul)               Thorn Thicket (hold burst), Barbed (a tank stack, poison)
  The First Trial (the Plague Depths)            Weeping Plague (disease), Feed the Vats (kill the zombies)
  Ambrose Vell, the Writ-Forger (Stromgarde)     Seal the Writ (interrupt), Written Out (burst)
  Pyre-Abbess Margarethe Strand (the Cathedral)  Light the Pyre (interrupt), Zealots, Seize Them (taunt)
  The Appendix (the Deep Bloom)                  Further Reading (kill the scribes), Marginal Note (hold spells)
  Custodian Tabulus (Uldaman)                    Catalogued in Stone (a stack, magic), The Weight of the Ledger (shared soak)
  Bilge-Mother Hettie Crane (the Lashings)       Bilge Rot (disease), Taking On Water (a race)
  The Mason Who Stayed (Khaz Varun)              Walled In (burst), The Hollow Closes (a race)
  Mor'vash the Gatekeeper (Jaedenar)             Pact Shield (hold burst), Feed the Summoning (kill the acolytes)
  The Firstborn Ember (the Emberdeep)            The Lake Rises (shared soak), Glass Skin (hold spells)
  Smokewing, Keeper of the Bargain (the Ordu)    Breath Over the Grass (brace a row), Branded (a tank stack, magic)
  Lecturer Morlaine Vosk (Scholomance)           Practical Demonstration (kill the corpses), Final Examination (interrupt)
  Bellringer Aldous (Stratholme)                 The Tolling (magic), Answer the Bell (kill the ghosts)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class HeroicOnly(Patterned):
    KIT = (1.0, 1.5)


@boss("Grokk the Pit-Drummer")
class GrokkThePitDrummer(HeroicOnly):
    """Drum Up the Deep: every trogg that answers the drum drives him harder (kill them). The Vents Roar: the whole
    chasm shakes, one hit shared, and everyone braced shrinks it."""
    MECHS = [M("adds", "Drum Up the Deep", creatures=("Ragefire Trogg",), per=(12, 25)),
             M("soak", "The Vents Roar", every=(5, 4), first=2, turns=2, power=(1.5, 3.2), school="fire")]


@boss("The Dreamed Serpent")
class TheDreamedSerpent(HeroicOnly):
    """Drowning Dream: a lullaby that drags the whole party into a dream of drowning unless someone cuts it short
    (interrupt). The Dream Deepens: harder every turn once the dream takes hold (a race)."""
    KIT = (1.0, 2.0)
    MECHS = [M("cast", "Drowning Dream", every=(6, 5), first=3, window=2, power=(0.1, 0.9), school="nature"),
             M("timer", "The Dream Deepens", after=(14, 11), per=(10, 13), cap=(8, 8))]


@boss("Ashenmaw, Mother of the Pack")
class AshenmawMotherOfThePack(HeroicOnly):
    """Feed the Pups: her pups go for the healer until someone taunts them off. Dragged to the Den: someone out of the
    fight until the party hurts her enough to make her drop them."""
    KIT = (1.0, 3.2)
    MECHS = [M("fixate", "Feed the Pups", every=(5, 4), first=3, creatures=["Keep Worg"]),
             M("remove", "Dragged to the Den", every=(6, 5), first=4, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 1.6))]


@boss("The Deep Mandible")
class TheDeepMandible(HeroicOnly):
    """Mandible Sweep: a whole row at once, warned (brace that row). Carapace Wall: its guardians shield it while they
    stand (kill them). The Hive Stirs: a soft enrage for a fight left to drag behind the wall."""
    KIT = (1.0, 1.8)
    MECHS = [M("row", "Mandible Sweep", every=(5, 4), first=2, turns=2, power=(0.2, 0.9)),
             M("adds", "Carapace Wall", creatures=("Silithid Guardian",), guard=(-0.3, -0.3)),
             # careless parties won by stalling behind the wall (the 17 Dec 2026 audit): the hive's patience runs out
             M("timer", "The Hive Stirs", after=(13, 13), per=(25, 25), cap=(8, 8))]


@boss("Tidecaller Nessara")
class TidecallerNessara(HeroicOnly):
    """Drowning Curse: a curse that jumps to someone new every turn it's left (remove it). Tidal Mirror: spells come back
    on their casters while the tide is up (hold them)."""
    KIT = (1.0, 1.1)
    MECHS = [M("spread", "Drowning Curse", every=(4, 4), first=2, power=(0.1, 0.35), dispel="curse", school="frost"),
             M("reflect", "Tidal Mirror", every=(5, 6), first=4, turns=(2, 2), power=(0.15, 0.8))]


@boss("The Ridge Thorn")
class TheRidgeThorn(HeroicOnly):
    """Thorn Thicket: most blows glance off for a while (hold your burst). Barbed: the barbs work deeper into whoever
    holds it until they're drawn out (cure the poison)."""
    MECHS = [M("wall", "Thorn Thicket", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("stack", "Barbed", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.2),
               dispel="poison", school="nature", answer="cure the poison")]


@boss("The First Trial")
class TheFirstTrial(HeroicOnly):
    """Weeping Plague: passes from one of the party to the next until cured (disease). Feed the Vats: every zombie that
    climbs out drives it harder (kill them)."""
    KIT = (1.0, 1.2)
    MECHS = [M("spread", "Weeping Plague", every=(4, 3), first=2, power=(0.1, 0.35), dispel="disease",
               school="nature"),
             M("adds", "Feed the Vats", creatures=("Plague Zombie",), per=(12, 35))]


@boss("Ambrose Vell, the Writ-Forger")
class AmbroseVell(HeroicOnly):
    """Seal the Writ: a writ against the whole party unless someone stops his hand (interrupt). Written Out: someone out
    of the keep until the party makes him regret it (burst)."""
    DANGERS = ("party blast", "killing DoT")
    KIT = (1.0, 0.5)
    MECHS = [M("cast", "Seal the Writ", every=(6, 5), first=3, window=2, power=(0.16, 0.75), school="arcane"),
             M("remove", "Written Out", every=(6, 5), first=5, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 1.2),
               school="arcane")]


@boss("Pyre-Abbess Margarethe Strand")
class PyreAbbessStrand(HeroicOnly):
    """Light the Pyre: a prayer that sets the party alight unless it's stopped (interrupt). Zealots, Seize Them: her
    zealots go for the healer until someone pulls them off (taunt)."""
    DANGERS = ("party blast", "adds")
    MECHS = [M("cast", "Light the Pyre", every=(6, 5), first=3, window=2, power=(0.16, 0.75), school="fire"),
             M("fixate", "Zealots, Seize Them", every=(5, 4), first=4, creatures=["Scarlet Monk"])]


@boss("The Appendix")
class TheAppendix(HeroicOnly):
    """Further Reading: every scribe it sends out makes it hit harder (kill them). Marginal Note: while it writes, spells
    cast at it are copied back at their casters (hold them)."""
    MECHS = [M("adds", "Further Reading", creatures=("Spore Scribe",), per=(12, 25)),
             M("reflect", "Marginal Note", every=(5, 4), first=3, turns=(2, 2), power=(0.15, 0.8))]


@boss("Custodian Tabulus")
class CustodianTabulus(HeroicOnly):
    """Catalogued in Stone: the stone creeps over someone a line at a time until a dispel scrapes it off (magic).
    The Weight of the Ledger: every tablet in the dig comes down at once, shared, and everyone braced shrinks it."""
    KIT = (1.0, 2.8)
    MECHS = [M("stack", "Catalogued in Stone", at="other", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.03, 0.45), dispel="magic", answer="dispel it (magic)"),
             M("soak", "The Weight of the Ledger", every=(5, 4), first=3, turns=2, power=(1.5, 4.2))]


@boss("Bilge-Mother Hettie Crane")
class BilgeMotherHettie(HeroicOnly):
    """Bilge Rot: passes round the party until cured (disease). Taking On Water: worse every turn once the hull starts
    to go (a race)."""
    KIT = (1.0, 0.32)
    MECHS = [M("spread", "Bilge Rot", every=(4, 3), first=2, power=(0.1, 0.45), dispel="disease", school="nature"),
             M("timer", "Taking On Water", after=(14, 14), per=(10, 12), cap=(8, 8))]


@boss("The Mason Who Stayed")
class TheMasonWhoStayed(HeroicOnly):
    """Walled In: someone bricked in where they stand until the party breaks him off it (burst). The Hollow Closes:
    harder every turn while he builds (a race)."""
    DANGERS = ("killing DoT", "ramp")
    KIT = (1.0, 0.8)
    MECHS = [M("remove", "Walled In", every=(6, 5), first=3, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 0.9),
               school="shadow"),
             M("timer", "The Hollow Closes", after=(14, 12), per=(10, 12), cap=(8, 8))]


@boss("Mor'vash the Gatekeeper")
class MorvashTheGatekeeper(HeroicOnly):
    """Pact Shield: blows glance off until the shield fails (hold your burst). Feed the Summoning: every acolyte feeding
    the summoning makes it stronger (kill them)."""
    MECHS = [M("wall", "Pact Shield", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("adds", "Feed the Summoning", creatures=("Shadow Council Acolyte",), per=(12, 25))]


@boss("The Firstborn Ember")
class TheFirstbornEmber(HeroicOnly):
    """The Lake Rises: the whole party takes the heat together, and everyone braced shrinks it. Glass Skin: spells come
    back on their casters while it's glass (hold them)."""
    KIT = (1.0, 0.9)
    MECHS = [M("soak", "The Lake Rises", every=(5, 4), first=2, turns=2, power=(1.5, 2.6), school="fire"),
             M("reflect", "Glass Skin", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8))]


@boss("Smokewing, Keeper of the Bargain")
class Smokewing(HeroicOnly):
    """Breath Over the Grass: ash across a row, warned (brace that row). Branded: the bargain's mark burns hotter on
    whoever's holding it until someone dispels it (magic)."""
    KIT = (1.0, 1.8)
    MECHS = [M("row", "Breath Over the Grass", every=(5, 4), first=2, turns=2, power=(0.2, 0.9), school="fire"),
             M("stack", "Branded", at="tank", every=(3, 2), first=3, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.2),
               dispel="magic", school="fire", answer="dispel it (magic)")]


@boss("Lecturer Morlaine Vosk")
class LecturerVosk(HeroicOnly):
    """Practical Demonstration: every corpse she raises makes her bolder (kill them). Final Examination: the whole
    party sits it unless someone interrupts her."""
    DANGERS = ("adds", "party blast")
    MECHS = [M("adds", "Practical Demonstration", creatures=("Reanimated Corpse",), per=(12, 25)),
             M("cast", "Final Examination", every=(6, 5), first=3, window=2, power=(0.16, 0.75), school="shadow")]


@boss("Bellringer Aldous")
class BellringerAldous(HeroicOnly):
    """The Tolling: passes from one of the party to the next until dispelled (magic). Answer the Bell: the city's ghosts
    stand round him and take his blows while they stand (kill them)."""
    KIT = (1.0, 0.75)
    MECHS = [M("spread", "The Tolling", every=(4, 3), first=2, power=(0.1, 0.25), dispel="magic", school="shadow"),
             M("adds", "Answer the Bell", creatures=("Ghostly Citizen",), guard=(-0.3, -0.2))]
