"""
Heroic-only bosses in nineteen older dungeons (17 Dec 2026, the Grotto's 31 Dec; tools/build_old_heroic_bosses.py places them and writes
their kits, loot and lore). docs/heroic_design.md's stage 3 always meant "now and then a heroic-only boss", and Kyle,
17 Dec 2026: "heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old bosses have
stronger + new mechanics".

On heroic every older boss already carries one trick from combat/boss_tricks.py (a wind-up to interrupt, a crush to
brace for, an affliction to dispel), so these lean on the other answers: taunting adds off the healer, killing adds,
bursting someone free, holding burst or spells, sharing a soak, racing. Two each, mixed across the set.
18 Dec 2026 audit: nine of them repeated an answer their own dungeon already asks for (counting its heroic twists), so
those took one the dungeon doesn't use: dooms, healing absorbs, tank stacks and thorned walls. They only
fight on heroic, so the normal halves of their numbers are placeholders no fight reads.

  Grokk the Pit-Drummer (Ragefire Chasm)         Drum Up the Deep (kill the troggs), The Vents Roar (a doom)
  The Dreamed Serpent (Wailing Caverns)          Drowning Dream (heal the absorb), Coils of the Dream (shield the tank)
  Ashenmaw, Mother of the Pack (Shadowfang)      Feed the Pups (taunt), Dragged to the Den (burst)
  The Deep Mandible (the Broodspiral)            Mandible Sweep (brace a row), Buried in the Spoil (absorb)
  Tidecaller Nessara (Blackfathom Deeps)         Drowning Curse (curse removal), Tidal Mirror (hold spells)
  The Ridge Thorn (Razorfen Kraul)               Thorn Thicket (hold burst), Barbed (a tank stack, poison)
  The First Trial (the Plague Depths)            Held for Observation (absorb), Feed the Vats (kill zombies)
  Ambrose Vell, the Writ-Forger (Stromgarde)     Seal the Writ (a doom), Written Out (burst)
  Pyre-Abbess Margarethe Strand (the Cathedral)  Light the Pyre (interrupt), Zealots, Seize Them (taunt)
  The Appendix (the Deep Bloom)                  Further Reading (kill the scribes), Marginal Note (hold spells)
  Custodian Tabulus (Uldaman)                    Catalogued in Stone (a stack, magic), The Weight of the Ledger (shared soak)
  Bilge-Mother Hettie Crane (the Lashings)       Bilge Muck (thorns: stop hitting), Pulled Into the Bilge (burst)
  The Mason Who Stayed (Khaz Varun)              Walled In (burst), The Hollow Closes (a race)
  Mor'vash the Gatekeeper (Jaedenar)             Pact Shield (thorns: stop hitting), The Summoning's Mark (doom)
  The Firstborn Ember (the Emberdeep)            The Lake Rises (shared soak), Glass Skin (hold spells)
  Smokewing, Keeper of the Bargain (the Ordu)    Carried Into the Smoke (burst), Branded (tank stack, magic)
  Lecturer Morlaine Vosk (Scholomance)           Practical Demonstration (taunt), Final Examination (doom)
  Bellringer Aldous (Stratholme)                 The Tolling (magic), Answer the Bell (kill the ghosts)
  Inkmaw (the Sunken Grotto)                     Dragged Under (burst), Ink Poison (tank stack, poison)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class HeroicOnly(Patterned):
    KIT = (1.0, 1.5)


@boss("Grokk the Pit-Drummer")
class GrokkThePitDrummer(HeroicOnly):
    """Drum Up the Deep: every trogg that answers the drum drives him harder (kill them). The Vents Roar: a mark
    on one of the party that bursts round them (dispel it, or be braced when it goes)."""
    MECHS = [M("adds", "Drum Up the Deep", creatures=("Ragefire Trogg",), per=(12, 25)),
             M("doom", "The Vents Roar", every=(5, 5), first=3, turns=(3, 3), power=(1.1, 1.1), school="fire", punish=(6, 10))]


@boss("The Dreamed Serpent")
class TheDreamedSerpent(HeroicOnly):
    """Drowning Dream: someone sung under, held until healing fills the dream (heal them out). Coils of the
    Dream: the coils tighten on the tank each time, and a shield from someone else takes them all off."""
    KIT = (1.0, 2.0)
    MECHS = [M("absorb", "Drowning Dream", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               punish=(6, 10)),
             M("vuln", "Coils of the Dream", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3), punish=(6, 10))]


@boss("Ashenmaw, Mother of the Pack")
class AshenmawMotherOfThePack(HeroicOnly):
    """Feed the Pups: her pups go for the healer until someone taunts them off. Dragged to the Den: someone out of the
    fight until the party hurts her enough to make her drop them."""
    KIT = (1.0, 3.2)
    MECHS = [M("fixate", "Feed the Pups", every=(5, 4), first=3, creatures=["Keep Worg"]),
             M("remove", "Dragged to the Den", every=(6, 5), first=4, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 1.6))]


@boss("The Deep Mandible")
class TheDeepMandible(HeroicOnly):
    """Mandible Sweep: a whole row at once, warned (brace that row). Buried in the Spoil: someone held until
    healing digs them out. The Hive Stirs: a soft enrage for a fight left to drag."""
    KIT = (1.0, 1.8)
    MECHS = [M("row", "Mandible Sweep", every=(5, 4), first=2, turns=2, power=(0.2, 0.9)),
             M("absorb", "Buried in the Spoil", every=(6, 6), first=4, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8)),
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
    """Held for Observation: someone held until healing frees them, or it bursts on the rest. Feed the Vats: every
    zombie that climbs out drives it harder (kill them)."""
    KIT = (1.0, 1.2)
    MECHS = [M("absorb", "Held for Observation", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8)),
             M("adds", "Feed the Vats", creatures=("Plague Zombie",), per=(12, 35))]


@boss("Ambrose Vell, the Writ-Forger")
class AmbroseVell(HeroicOnly):
    """Seal the Writ: a doom on one of the party (dispel it, or be braced). Written Out: someone out of the
    fight until the party hurts him enough."""
    DANGERS = ("party blast", "killing DoT")
    KIT = (1.0, 0.5)
    MECHS = [M("doom", "Seal the Writ", every=(5, 5), first=3, turns=(3, 3), power=(1.1, 1.1), school="arcane", punish=(6, 10)),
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
    """Bilge Muck: while it's on her, blows that land on her splash back (stop hitting her). Pulled Into
    the Bilge: someone held until the party hurts her enough."""
    KIT = (1.0, 0.32)
    MECHS = [M("wall", "Bilge Muck", every=(6, 5), power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("remove", "Pulled Into the Bilge", every=(6, 5), first=4, turns=(3, 3), free=(0.1, 0.25),
               dot=(0.17, 1.2), school="nature")]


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
    """Pact Shield: blows glance off and the shield bites back (stop hitting). The Summoning's Mark: a doom on
    one of the party (dispel it, or be braced)."""
    MECHS = [M("wall", "Pact Shield", every=(6, 5), power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("doom", "The Summoning's Mark", every=(6, 6), first=3, turns=(3, 3), power=(0.6, 0.6), school="shadow")]


@boss("The Firstborn Ember")
class TheFirstbornEmber(HeroicOnly):
    """The Lake Rises: the whole party takes the heat together, and everyone braced shrinks it. Glass Skin: spells come
    back on their casters while it's glass (hold them)."""
    KIT = (1.0, 0.9)
    MECHS = [M("soak", "The Lake Rises", every=(5, 4), first=2, turns=2, power=(1.5, 2.6), school="fire"),
             M("reflect", "Glass Skin", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8))]


@boss("Smokewing, Keeper of the Bargain")
class Smokewing(HeroicOnly):
    """Carried Into the Smoke: someone held until the party hurts it enough. Branded: a magic stack on the tank
    (dispel it)."""
    KIT = (1.0, 1.8)
    MECHS = [M("remove", "Carried Into the Smoke", every=(6, 6), first=3, turns=(3, 3), free=(0.1, 0.2), dot=(0.17, 1.2),
               school="fire"),
             M("stack", "Branded", at="tank", every=(3, 2), first=3, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.2),
               dispel="magic", school="fire", answer="dispel it (magic)")]


@boss("Lecturer Morlaine Vosk")
class LecturerVosk(HeroicOnly):
    """Practical Demonstration: her corpses go for the healer until taunted off. Final Examination: a doom on
    one of the party (dispel it, or be braced)."""
    DANGERS = ("adds", "party blast")
    MECHS = [M("fixate", "Practical Demonstration", every=(5, 4), first=3, creatures=["Reanimated Corpse"]),
             M("doom", "Final Examination", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6), school="shadow")]


@boss("Bellringer Aldous")
class BellringerAldous(HeroicOnly):
    """The Tolling: passes from one of the party to the next until dispelled (magic). Answer the Bell: the city's ghosts
    stand round him and take his blows while they stand (kill them)."""
    KIT = (1.0, 0.75)
    MECHS = [M("spread", "The Tolling", every=(4, 3), first=2, power=(0.1, 0.25), dispel="magic", school="shadow"),
             M("adds", "Answer the Bell", creatures=("Ghostly Citizen",), guard=(-0.3, -0.2))]


@boss("Inkmaw")
class Inkmaw(HeroicOnly):
    """Dragged Into the Kelp: someone held under until the party hurts it enough to let go (burst). Ink Poison: it
    builds on whoever holds it until it's cured (cure the poison)."""
    KIT = (1.0, 1.7)
    MECHS = [M("remove", "Dragged Into the Kelp", every=(6, 5), first=4, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 1.9)),
             M("stack", "Ink Poison", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.4),
               dispel="poison", school="nature", answer="cure the poison")]
