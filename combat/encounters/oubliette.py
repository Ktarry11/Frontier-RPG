"""
The Oubliette (52-56): Aurelion's second dungeon, the High Houses' hidden gaol under the Council Ring, two floors
(tools/handbuilt_oubliette.py, tools/build_oubliette_content.py). Kyle, 17 Dec 2026: "make bigger dungeons multi-floor".

No dungeon-wide rule (Kyle, 11 Dec 2026). Two mechanics a boss on normal, and across both floors no answer repeats:
twelve mechanics, twelve answers.

  Head Turnkey Jory Crask          Lock Them In: someone shut in a cell (a healing absorb). Swing the Keys: a row (brace).
                                   Heroic: Turn the Big Key, a warned blow on the tank.
  Breaker-Captain Isolf Marrak     Every Cell Open: cutthroats come to cover him (kill them). Signal the Ships (interrupt).
                                   Heroic: Breaching Charge, a row.
  Proctor Aldine Sere              Sedative Draught, a stack on the healer (cure the poison). The Study Is Warded:
                                   spells come back (hold them). Heroic: Loose the Specimens.
  The Hollow Warden                Seal of Silence: blows glance off (hold your burst). Writ of Forgetting, moving
                                   person to person (remove the curse). Heroic: the Forgetting deepens (a race).
  The Bone-Sow                     The Brood Wakes: the healer marked and run down (brace or shield them). Gnawer Rot, a
                                   stack on the tank (cure the disease). Heroic: Gnawing, stacks on the tank (someone
                                   else covers them).

Audited 18 Dec 2026: Lock Them In and Dragged into the Brood were removals broken by damage, and the Bone-Sow's brood
was a taunt (the rotation's answer).
  Lord-Keeper Aubrec Thrane        Struck From Memory, a stack on the back row (dispel the magic). From 30%, the Last
                                   Silence (a race). Heroic: the Council's Verdict, a shared soak.
  Lieutenant Kessa Marrak          heroic only: Breaker's Maul on the tank (brace), and Hold the Block (a race).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class OublietteBoss(Patterned):
    KIT = (1.5, 1.0)


@boss("Head Turnkey Jory Crask")
class HeadTurnkeyCrask(OublietteBoss):
    """Lock Them In: someone shut in a cell until healing brings them back (a healing absorb). Swing the Keys: across a
    row."""
    KIT = (1.6, 1.4)
    MECHS = [M("absorb", "Lock Them In", every=(6, 5), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="physical", punish=(8, 15)),
             M("row", "Swing the Keys", every=(5, 4), first=2, turns=2, power=(0.2, 1.1)),
             M("blow", "Turn the Big Key", heroic=True, at="tank", every=(0, 5), first=4, turns=2, power=(0.0, 3.2))]


@boss("Breaker-Captain Isolf Marrak")
class BreakerCaptainMarrak(OublietteBoss):
    """Every Cell Open: Ascendancy cutthroats come to cover him. Signal the Ships: the whole party pays if he gets it
    off."""
    MECHS = [M("summon", "Every Cell Open", every=(7, 6), first=2, creature="Ascendancy Cutthroat", count=(2, 3),
               hp=(0.04, 0.05), damage=(0.7, 0.6)),
             M("cast", "Signal the Ships", every=(6, 5), first=4, window=2, power=(0.25, 1.2), school="arcane"),
             M("row", "Breaching Charge", heroic=True, every=(0, 5), turns=2, power=(0.0, 1.3), school="fire")]


@boss("Proctor Aldine Sere")
class ProctorAldineSere(OublietteBoss):
    """Sedative Draught: it builds in the healer until it's cured. The Study Is Warded: spells cast at her come back."""
    KIT = (0.85, 0.85)         # a caster's hits land on anyone, past armour (the Eighth Ring's Odile, 17 Dec 2026)
    MECHS = [M("stack", "Sedative Draught", at="healer", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.05, 0.12), dispel="poison", school="nature", answer="cure the poison"),
             M("reflect", "The Study Is Warded", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8)),
             M("summon", "Loose the Specimens", heroic=True, every=(0, 7), first=3, creature="Loosed Specimen",
               count=(0, 3), hp=(0.0, 0.05), damage=(0.0, 0.6))]


@boss("The Hollow Warden")
class TheHollowWarden(OublietteBoss):
    """Seal of Silence: most blows glance off while it holds. Writ of Forgetting: a curse that moves to someone new
    every turn until it's removed."""
    KIT = (2.0, 1.6)
    MECHS = [M("wall", "Seal of Silence", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("spread", "Writ of Forgetting", every=(4, 3), first=2, power=(0.2, 0.5), dispel="curse",
               school="shadow"),
             M("timer", "The Forgetting Deepens", heroic=True, after=(0, 9), per=(0, 12), cap=(0, 8))]


@boss("The Bone-Sow")
class TheBoneSow(OublietteBoss):
    """The Brood Wakes: the sow marks the healer and the brood runs them down a turn later (brace or shield them).
    Gnawer Rot: it builds in the tank until it's cured. Heroic: Gnawing, stacks on the tank (someone else covers
    them)."""
    KIT = (1.6, 1.0)
    MECHS = [M("blow", "The Brood Wakes", at="healer", turns=1, every=(5, 4), first=3, power=(0.45, 0.9),
               spill=(0.4, 0.6), punish=(14, 20)),
             M("stack", "Gnawer Rot", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.08, 0.2),
               dispel="disease", school="nature", answer="cure the disease"),
             M("vuln", "Gnawing", heroic=True, every=(0, 2), first=2, per=(0, 0.15), cap=(0, 4), power=(0, 1.6),
               spill=(0, 0.6), punish=(0, 15))]


@boss("Lord-Keeper Aubrec Thrane")
class LordKeeperThrane(OublietteBoss):
    """Struck From Memory: it builds on the back row until it's dispelled. From 30%, the Last Silence: worse every
    turn. Heroic: the Council's Verdict on the whole party, shared."""
    PHASES = (0.3,)
    PHASE_LINES = ("Thrane stops speaking. The silence is worse.",)
    KIT = (0.8, 0.5)
    MECHS = [M("stack", "Struck From Memory", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8),
               power=(0.05, 0.25), dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("ramp", "The Last Silence", phase=2, cap=(6, 6), per=(10, 10)),
             M("soak", "The Council's Verdict", heroic=True, every=(0, 5), turns=2, power=(0.0, 3.0), school="shadow")]


@boss("Lieutenant Kessa Marrak")
class LieutenantKessaMarrak(OublietteBoss):
    """Heroic only, in the Quiet Cell. Breaker's Maul: a warned blow on the tank. Hold the Block: harder every turn."""
    KIT = (1.5, 1.8)
    MECHS = [M("blow", "Breaker's Maul", at="tank", every=(4, 3), first=2, turns=2, power=(1.2, 4.2)),
             M("timer", "Hold the Block", after=(10, 6), per=(10, 20), cap=(8, 8))]
