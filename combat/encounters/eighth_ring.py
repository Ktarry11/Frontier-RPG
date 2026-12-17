"""
The Eighth Ring (49-52): Aurelion's first dungeon, the last arc of the fallen ring caught in the cloud under the city
(tools/handbuilt_eighth_ring.py, tools/build_eighth_ring_content.py). Kyle, 17 Dec 2026: "fun, memorable, not boring
tank and spanks"; heroics "continue mechanisms of regular dungeon but... old bosses have stronger + new mechanics".

No dungeon-wide rule: high-end dungeons get their complexity from the bosses (Kyle, 11 Dec 2026). From 40 up each boss
carries two mechanics on normal, and no answer repeats inside the dungeon except in the last boss's three phases.

  Salvage-Captain Ottilie Brand    Rig the Winches: her rigs shield her (kill them). Swing the Grapple across a row (brace).
                                   Heroic: Haul Away, someone dragged up a winch (burst to free them).
  The Old Bellwether               The Herd Turns: his rams go for the healer (taunt). Stampede: the herd through the
                                   whole party, shared (everyone braces). Heroic: Lead the Herd (a race).
  The Last Ringwarden              Lock the District: blows glance off (hold your burst). Ring the District Bell (interrupt).
                                   Heroic: Ward-Lamps, a stack on the tank (magic dispel).
  Magistrate Odile Ashlane         The Census of the Dead: a writ that moves to someone new each turn (magic dispel). Court
                                   Is in Session: spells come back (hold them). Heroic: Struck Off, a row (brace).
  The Eighth Anchor (last)         Crystal Weight on the tank (brace), then Splinters (kill them), then the Last Crack
                                   (a race). Heroic: The Ring Settles, a shared soak.
  Sorrowgill, the Cloud Eel        heroic only: Swallowed by the Cloud (burst to free), Cloudvenom (cure the poison).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class EighthRingBoss(Patterned):
    KIT = (1.5, 1.0)


@boss("Salvage-Captain Ottilie Brand")
class SalvageCaptainBrand(EighthRingBoss):
    """Rig the Winches: her rigs brace round her and shield her while they stand. Swing the Grapple: across a row."""
    MECHS = [M("adds", "Rig the Winches", creatures=("Salvage Rig",), guard=(-0.3, -0.3)),
             M("row", "Swing the Grapple", every=(5, 4), first=2, turns=2, power=(0.2, 0.85)),
             M("remove", "Haul Away", heroic=True, every=(0, 5), first=4, turns=(0, 3), free=(0.0, 0.25),
               dot=(0.0, 1.2))]


@boss("The Old Bellwether")
class TheOldBellwether(EighthRingBoss):
    """The Herd Turns: the rams go for the healer until someone pulls them off. Stampede: the whole herd through the
    party, shared; everyone braced shrinks it."""
    KIT = (1.5, 1.8)
    MECHS = [M("fixate", "The Herd Turns", every=(5, 4), first=3, creatures=["Wreck-Wild Ram"]),
             M("soak", "Stampede", every=(5, 4), first=2, turns=2, power=(1.6, 9.0)),
             M("timer", "Lead the Herd", heroic=True, after=(0, 9), per=(0, 9), cap=(0, 8))]


@boss("The Last Ringwarden")
class TheLastRingwarden(EighthRingBoss):
    """Lock the District: most blows glance off while the seal holds (hold your burst). Ring the District Bell: the whole
    party hears it unless someone stops it."""
    KIT = (1.9, 1.5)
    # the Bell is a cast, which the audit counts as a fight-shaper, but left alone it lands on the whole party: careless
    # parties lost two members a run to it in the sims (17 Dec 2026)
    DANGERS = ("party blast",)
    MECHS = [M("wall", "Lock the District", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("cast", "Ring the District Bell", every=(6, 5), first=4, window=2, power=(0.4, 0.9), school="arcane"),
             M("stack", "Ward-Lamps", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5), lasts=(0, 8),
               power=(0.0, 0.45), dispel="magic", school="arcane", answer="dispel it (magic)")]


@boss("Magistrate Odile Ashlane")
class MagistrateOdileAshlane(EighthRingBoss):
    """The Census of the Dead: a writ of the dead that moves to someone new every turn until dispelled. Court Is in
    Session: spells cast at her come straight back."""
    KIT = (0.8, 0.85)         # a caster's hits land on anyone, past armour: 1.5 wiped every party in 13 turns
    MECHS = [M("spread", "The Census of the Dead", every=(4, 3), first=2, power=(0.11, 0.35), dispel="magic",
               school="shadow"),
             M("reflect", "Court Is in Session", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8)),
             M("row", "Struck Off", heroic=True, every=(0, 5), turns=2, power=(0.0, 0.85), school="shadow")]


@boss("The Eighth Anchor")
class TheEighthAnchor(EighthRingBoss):
    """Crystal Weight on the tank (brace). From 60%, Splinters of the Eighth break off and fight on their own (kill
    them). From 25%, the Last Crack: worse every turn (a race). Heroic: the Ring Settles on the whole party, shared."""
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Anchor splits, and pieces of it break off and turn on you.",
                   "The crack runs right through the Anchor.")
    KIT = (1.5, 1.5)
    MECHS = [M("blow", "Crystal Weight", at="tank", every=(5, 4), first=2, turns=2, power=(0.6, 1.5)),
             M("summon", "Splinters of the Eighth", phase=2, every=(7, 6), first=1, creature="Splinter of the Eighth",
               count=(3, 4), hp=(0.04, 0.05), damage=(0.75, 0.6)),
             M("ramp", "The Last Crack", phase=3, cap=(6, 6), per=(10, 10)),
             M("soak", "The Ring Settles", heroic=True, every=(0, 5), turns=2, power=(0.0, 4.5), school="arcane")]


@boss("Sorrowgill, the Cloud Eel")
class SorrowgillTheCloudEel(EighthRingBoss):
    """Heroic only, in the Nest. Swallowed by the Cloud: someone dragged off until the party hurts it enough (burst).
    Cloudvenom: builds in whoever's holding it until cured (poison)."""
    DANGERS = ("killing DoT",)
    KIT = (1.0, 1.5)
    MECHS = [M("remove", "Swallowed by the Cloud", every=(6, 5), first=3, turns=(3, 3), free=(0.1, 0.25),
               dot=(0.17, 1.2)),
             M("stack", "Cloudvenom", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.2),
               dispel="poison", school="nature", answer="cure the poison")]
