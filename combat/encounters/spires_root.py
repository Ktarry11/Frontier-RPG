"""
The Spire's Root (60): Aurelion's third dungeon, the pure-60 one, three floors down from the Spire Palace to the anchor
that holds the city in the sky (tools/handbuilt_spires_root.py, tools/build_spires_root_content.py).

No dungeon-wide rule (Kyle, 11 Dec 2026). Two mechanics a boss on normal, and no answer repeats except in the last
boss's phases.

  Siege-Marshal Helmund Bramm      Second Wave: shock-troopers down the stair (kill them). Siege Volley: a row (brace).
                                   Heroic: the Marshal's Hammer, a warned blow on the tank.
  The Root Sentinel                Sealed in the Stone, a healing absorb (heal it away). Sound the Foundations
                                   (interrupt). Heroic: the Foundations Stir, a slow on the healer (remove the curse).
  The Stone Hand                   The Braces Wake: stone fists go for the healer (taunt). Held in the Hand: someone
                                   held until the Hand is hurt enough (burst to free). Heroic: the Brace Bears Down, a
                                   shared soak.
  Grand Artificer Isembard Tolle   Crystal Solvent, a stack on the tank (cure the poison). Lens Array: spells come back
                                   (hold them). Heroic: Lens Constructs.
  Cutter-General Odalys Vantren    Cutter's Mark, moving person to person (remove the curse). Crystal Lung, a stack on
                                   the back row (cure the disease). Heroic: the Cutting Line, a row.
  Hierarch Cassius Morvaine        The Hierarch's Binding on the healer (dispel the magic). From 50%, Anchor Shards
                                   (kill them). From 20%, Bound to the Anchor (a race). Heroic: the City's Weight, a
                                   shared soak.
  Halverd, the Last Spireguard     heroic only: the Spireguard's Glaive, stacks on the tank (shield them before the
                                   last), Call the Spireguard, a doom (dispel the magic), and the Last Stand (a race).
                                   18 Dec 2026 audit: the Sentinel's wall and race and Halverd's blow and interrupt
                                   repeated answers in the same run.
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class SpiresRootBoss(Patterned):
    KIT = (1.5, 1.0)


@boss("Siege-Marshal Helmund Bramm")
class SiegeMarshalBramm(SpiresRootBoss):
    """Second Wave: shock-troopers keep coming down the stair. Siege Volley: across a row."""
    MECHS = [M("summon", "Second Wave", every=(7, 6), first=2, creature="Ascendancy Shock-Trooper", count=(2, 3),
               hp=(0.04, 0.05), damage=(0.7, 0.6)),
             M("row", "Siege Volley", every=(5, 4), first=3, turns=2, power=(0.2, 1.1), school="fire"),
             M("blow", "The Marshal's Hammer", heroic=True, at="tank", every=(0, 5), first=4, turns=2,
               power=(0.0, 3.0))]


@boss("The Root Sentinel")
class TheRootSentinel(SpiresRootBoss):
    """Sealed in the Stone: someone's healing is swallowed until it's healed through. Sound the Foundations: the whole
    party feels it unless someone stops it."""
    # the Sound is a cast, which the boss audit counts as a fight-shaper, but left alone it lands on the whole party
    DANGERS = ("party blast",)
    KIT = (1.45, 1.0)
    MECHS = [M("absorb", "Sealed in the Stone", every=(6, 5), first=3, fill=(0.2, 0.3), turns=(4, 4),
               burst=(0.35, 0.9), school="arcane", punish=(4, 15)),
             M("cast", "Sound the Foundations", every=(6, 5), first=4, window=2, power=(0.38, 1.0), school="arcane"),
             M("slow", "The Foundations Stir", heroic=True, every=(0, 5), first=2, at="healer", power=(0, 60),
               turns=(0, 4), dispel="curse")]


@boss("The Stone Hand")
class TheStoneHand(SpiresRootBoss):
    """The Braces Wake: stone fists go for the healer until someone pulls them off. Held in the Hand: someone held
    until the party hurts the Hand enough."""
    KIT = (2.0, 1.0)
    MECHS = [M("fixate", "The Braces Wake", every=(5, 4), first=3, creatures=["Brace-Stone Fist"]),
             M("remove", "Held in the Hand", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.2), dot=(0.5, 1.4)),
             M("soak", "The Brace Bears Down", heroic=True, every=(0, 5), turns=2, power=(0.0, 9.0))]


@boss("Grand Artificer Isembard Tolle")
class GrandArtificerTolle(SpiresRootBoss):
    """Crystal Solvent: it builds in the tank until it's cured. Lens Array: spells cast at him come back."""
    KIT = (0.7, 0.85)          # a caster's hits land on anyone, past armour
    MECHS = [M("stack", "Crystal Solvent", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.09, 0.2), dispel="poison", school="nature", answer="cure the poison"),
             M("reflect", "Lens Array", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8)),
             M("summon", "Lens Constructs", heroic=True, every=(0, 7), first=3, creature="Lens Construct",
               count=(0, 3), hp=(0.0, 0.05), damage=(0.0, 0.6))]


@boss("Cutter-General Odalys Vantren")
class CutterGeneralVantren(SpiresRootBoss):
    """Cutter's Mark: a curse that moves to someone new every turn until it's removed. Crystal Lung: it builds in the
    back row until it's cured."""
    KIT = (1.0, 1.0)
    MECHS = [M("spread", "Cutter's Mark", every=(4, 3), first=2, power=(0.17, 0.45), dispel="curse",
               school="arcane"),
             M("stack", "Crystal Lung", at="back", every=(3, 2), first=3, cap=(4, 5), lasts=(8, 8),
               power=(0.05, 0.2), dispel="disease", school="nature", answer="cure the disease"),
             M("row", "The Cutting Line", heroic=True, every=(0, 5), turns=2, power=(0.0, 1.1))]


@boss("Hierarch Cassius Morvaine")
class HierarchMorvaine(SpiresRootBoss):
    """The Hierarch's Binding: it builds on the healer until it's dispelled. From 50%, shards of the anchor break off
    to defend him (kill them). From 20%, Bound to the Anchor: worse every turn."""
    PHASES = (0.5, 0.2)
    PHASE_LINES = ("The anchor groans, and pieces of it break away to stand with him.",
                   "Morvaine pulls the anchor's light into himself.")
    KIT = (0.9, 0.45)
    MECHS = [M("stack", "The Hierarch's Binding", at="healer", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8),
               power=(0.08, 0.25), dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("summon", "Anchor Shards", phase=2, every=(7, 6), first=1, creature="Anchor-Heart Shard", count=(3, 4),
               hp=(0.04, 0.05), damage=(0.75, 0.6)),
             M("ramp", "Bound to the Anchor", phase=3, cap=(6, 6), per=(10, 10)),
             M("soak", "The City's Weight", heroic=True, every=(0, 5), turns=2, power=(0.0, 3.5), school="arcane")]


@boss("Halverd, the Last Spireguard")
class HalverdLastSpireguard(SpiresRootBoss):
    """Heroic only, in the Treasury Vault. The Spireguard's Glaive: it builds on the tank. The Last Stand: harder
    every turn."""
    KIT = (1.5, 1.2)
    MECHS = [M("vuln", "The Spireguard's Glaive", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(1.2, 2.0),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("doom", "Call the Spireguard", every=(6, 5), first=3, turns=(3, 3), power=(0.6, 1.2), dispel="magic",
               school="holy", punish=(8, 15)),
             M("timer", "The Last Stand", after=(10, 6), per=(10, 20), cap=(8, 8))]
