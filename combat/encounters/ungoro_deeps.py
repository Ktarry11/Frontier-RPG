"""
Un'Goro's two dungeons and three caves (tools/handbuilt_ungoro_deeps.py, tools/build_ungoro_deeps_content.py;
docs/ungoro_brief.md). Two mechanics a boss on normal and a new one on heroic, and inside each dungeon no normal answer
repeats. The caves' bosses have two each and no heroic.

THE HALL OF SORTING (53-55): a machine that keeps asking you what you are
  The Intake Warden      Hold Still holds someone in a healing absorb (heal them free); State Your Kind on a row (brace).
                         Heroic: Next in Line takes someone's next turn (be braced).
  Curator Threnn         Pinned and Labelled, a stack on the back row (remove the curse); Under the Glass (interrupt it).
                         Heroic: Dropped Jar slows the healer (cure the poison).
  The Discard            Bits of Everything come loose (kill them); Something Else's Venom, jumping (cure the disease).
                         Heroic: The Whole Heap, shared by everyone (all brace).
  Specimen Forty-One     Never Been Out, a warned blow that carries (brace); Quills: every blow that lands is answered
                         (stop hitting it). Heroic: Forty Before Me, stacks on the tank (cover them).
  Vanguard Ix'zara       Swarmers go for the healer (pull them off); Dragged Below (burst them free). Heroic: Resin Shell
                         sends spells back (hold them).
  The Twin Weights       They're level, and they have to fall together; Tip the Beam, stacks on the tank (cover them).
                         Heroic: Overbalanced on a row (brace).
  The Arbiter of Kinds   Three phases. Does Not Belong, a doom (dispel the magic); from 65%, Weighed: spells come back
  (last)                 (hold them); from 30%, harder every turn. Heroic: Final Entry (interrupt it).
  The First Entry        Rough Draft: it winds itself back (interrupt it); First Mistake, stacks on the tank (cover them);
  (heroic)               and it runs out (a race).

THE PLUME'S THROAT (52-55): the inside of the volcano
  Cindershriek           Dive From the Vent, a warned blow that carries (brace); her fledglings go for the healer (pull
                         them off). Heroic: Carried Up takes someone away (burst them free).
  Blazerunner            Trail of Fire on a row (brace); Burning Feet, stacks on the back row (dispel the magic). Heroic:
                         Second Lap takes a turn (be braced).
  Magmaplate             Red-Hot Plates: every blow that lands is answered (stop hitting it); Slag Weight, stacks on the
                         tank (cover them). Heroic: Bellyflop, shared by everyone (all brace).
  Smotherpitch           Smothered, a healing absorb (heal them free); Pitch Fumes slow the healer (cure the poison).
                         Heroic: it all goes up (a race).
  Hivebreaker Kryzz      Diggers (kill them); Molten Venom, a doom (cure the poison). Heroic: Ember Carapace sends spells
                         back (hold them).
  The Plume (last)       Three phases. Deep Breath, shared by everyone (all brace); from 65%, Choking Ash (interrupt it);
                         from 30%, harder every turn. Heroic: Heartfire, stacks on the tank (cover them).
  The Last Eruption      Cold Rock: every blow that lands is answered; Older Than the Crater on whoever's lowest, and it
  (heroic)               cracks open at 40%.
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class UngoroBoss(Patterned):
    KIT = (0.85, 0.7)


# ============================================================================== THE HALL OF SORTING

@boss("The Intake Warden")
class TheIntakeWarden(UngoroBoss):
    KIT = (0.55, 0.36)
    MECHS = [M("absorb", "Hold Still", every=(7, 6), first=3, fill=(0.18, 0.28), turns=(4, 4), burst=(0.25, 0.6),
               school="arcane", punish=(3, 10)),
             M("row", "State Your Kind", every=(5, 4), first=2, turns=2, power=(0.5, 1.4), school="arcane"),
             M("steal", "Next in Line", heroic=True, every=(0, 5), first=4, turns=(2, 2), punish=(0, 8))]


@boss("Curator Threnn")
class CuratorThrenn(UngoroBoss):
    MECHS = [M("stack", "Pinned and Labelled", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8),
               power=(0.08, 0.18), dispel="curse", school="arcane", answer="remove the curse"),
             M("cast", "Under the Glass", every=(5, 4), first=4, window=2, power=(0.25, 0.8), school="arcane",
               punish=(3, 10)),
             M("slow", "Dropped Jar", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 55), turns=(0, 4),
               dispel="poison", school="nature")]


@boss("The Discard")
class TheDiscard(UngoroBoss):
    KIT = (0.78, 0.65)
    MECHS = [M("summon", "Bits of Everything", every=(7, 6), first=2, creature="Cast-Off Chimaera", count=(2, 2),
               hp=(0.05, 0.05), damage=(0.5, 0.6)),
             M("spread", "Something Else's Venom", every=(4, 3), first=2, power=(0.2, 0.42), dispel="disease",
               school="nature"),
             M("soak", "The Whole Heap", heroic=True, every=(0, 6), turns=2, power=(0.0, 2.6), school="physical")]


@boss("Specimen Forty-One")
class SpecimenFortyOne(UngoroBoss):
    MECHS = [M("blow", "Never Been Out", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4), spill=(0.3, 0.45),
               punish=(4, 10)),
             M("wall", "Quills", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Forty Before Me", heroic=True, every=(0, 2), first=2, per=(0.0, 0.15), cap=(0, 4),
               power=(0.0, 1.3), spill=(0.0, 0.5), punish=(0, 10))]


@boss("Vanguard Ix'zara")
class VanguardIxzara(UngoroBoss):
    KIT = (0.38, 0.19)
    MECHS = [M("fixate", "Send the Swarm", every=(5, 5), first=3, creatures=["Breach Swarmer"]),
             M("remove", "Dragged Below", every=(6, 6), first=2, turns=(3, 2), free=(0.08, 0.1), dot=(0.4, 0.5),
               school="nature"),
             M("reflect", "Resin Shell", heroic=True, every=(0, 6), first=4, turns=(0, 2), power=(0.0, 0.5))]


@boss("The Twin Weights")
class TheTwinWeights(UngoroBoss):
    KIT = (1.15, 0.9)
    MECHS = [M("company", "Level", creatures=["The Other Weight"], hp=(0.6, 0.6), damage=(0.6, 0.6), grace=(4, 3),
               per=(20, 35), mend=(0.2, 0.35), row="front", line="One side of the beam drops, and the whole hall tips.",
               anger="The weight that's left takes up everything the other one was carrying."),
             M("vuln", "Tip the Beam", every=(3, 3), first=2, per=(0.08, 0.13), cap=(5, 4), power=(0.7, 1.2),
               spill=(0.35, 0.5), punish=(5, 10)),
             M("row", "Overbalanced", heroic=True, every=(0, 5), first=4, turns=2, power=(0.0, 1.2), school="physical")]


@boss("The Arbiter of Kinds")
class TheArbiterOfKinds(UngoroBoss):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("The scales come up level, and the Arbiter looks at them for a long time.",
                   "\"This entry cannot be completed. This entry will be removed.\"")
    MECHS = [M("doom", "Does Not Belong", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5),
               dispel="magic", school="arcane", punish=(4, 10)),
             M("reflect", "Weighed", phase=2, every=(6, 5), first=2, turns=(2, 2), power=(0.3, 0.9)),
             M("ramp", "Struck From the List", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Final Entry", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 1.0), school="arcane",
               punish=(0, 10))]


@boss("The First Entry")
class TheFirstEntry(UngoroBoss):
    """Heroic only, in the Uncounted Room."""
    KIT = (1.3, 1.35)
    MECHS = [M("cast", "Rough Draft", every=(5, 5), first=4, window=2, effect="rewind", turns=(3, 3), power=(0.2, 0.4),
               school="arcane"),
             M("vuln", "First Mistake", every=(3, 2), first=2, per=(0.1, 0.13), cap=(5, 4), power=(0.7, 1.2),
               spill=(0.35, 0.5), punish=(5, 10)),
             M("timer", "Never Meant to Last", after=(14, 13), per=(8, 10), cap=(6, 6))]


# ============================================================================== THE PLUME'S THROAT

@boss("Cindershriek")
class Cindershriek(UngoroBoss):
    MECHS = [M("blow", "Dive From the Vent", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4), spill=(0.3, 0.45),
               punish=(4, 10)),
             M("fixate", "Feeding Time", every=(5, 4), first=2, creatures=["Vent Fledgling"]),
             M("remove", "Carried Up", heroic=True, every=(0, 6), first=4, turns=(0, 3), free=(0.0, 0.13), dot=(0.0, 0.9),
               school="physical")]


@boss("Blazerunner")
class Blazerunner(UngoroBoss):
    KIT = (0.55, 0.28)
    MECHS = [M("row", "Trail of Fire", every=(5, 4), first=2, turns=2, power=(0.5, 1.4), school="fire"),
             M("stack", "Burning Feet", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.18),
               dispel="magic", school="fire", answer="dispel it (magic)"),
             M("steal", "Second Lap", heroic=True, every=(0, 5), first=4, turns=(2, 2), punish=(0, 8))]


@boss("Magmaplate")
class Magmaplate(UngoroBoss):
    MECHS = [M("wall", "Red-Hot Plates", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Slag Weight", every=(3, 2), first=2, per=(0.08, 0.14), cap=(5, 4), power=(0.7, 1.3),
               spill=(0.35, 0.5), school="fire", punish=(5, 10)),
             M("soak", "Bellyflop", heroic=True, every=(0, 6), turns=2, power=(0.0, 2.6), school="physical")]


@boss("Smotherpitch")
class Smotherpitch(UngoroBoss):
    KIT = (0.8, 0.7)
    MECHS = [M("absorb", "Smothered", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4), burst=(0.25, 0.6),
               school="nature", punish=(4, 10)),
             M("slow", "Pitch Fumes", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5), dispel="poison",
               school="nature"),
             M("timer", "It All Goes Up", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Hivebreaker Kryzz")
class HivebreakerKryzz(UngoroBoss):
    MECHS = [M("summon", "Break Through the Wall", every=(7, 6), first=2, creature="Deep-Dug Worker", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.5, 0.6)),
             M("doom", "Molten Venom", every=(6, 5), first=3, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.45),
               dispel="poison", school="fire", punish=(4, 10)),
             M("reflect", "Ember Carapace", heroic=True, every=(0, 6), first=4, turns=(0, 2), power=(0.0, 0.5))]


@boss("The Plume")
class ThePlume(UngoroBoss):
    KIT = (0.68, 0.62)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("The lake goes flat and quiet, and the whole mountain breathes in.",
                   "The roof cracks, and there's daylight, and the Plume goes for it.")
    MECHS = [M("soak", "Deep Breath", every=(7, 6), first=3, turns=2, power=(1.4, 2.6), school="fire"),
             M("cast", "Choking Ash", phase=2, every=(5, 4), first=2, window=2, power=(0.3, 0.9), school="fire",
               punish=(3, 10)),
             M("ramp", "Up and Out", phase=3, per=(6, 9), cap=(6, 6)),
             M("vuln", "Heartfire", heroic=True, every=(0, 2), first=2, per=(0.0, 0.13), cap=(0, 4), power=(0.0, 1.2),
               spill=(0.0, 0.5), school="fire", punish=(0, 10))]


@boss("The Last Eruption")
class TheLastEruption(UngoroBoss):
    """Heroic only, in the Cold Chimney."""
    PHASES = (0.4,)
    PHASE_LINES = ("The black rock splits down the front, and it isn't cold in there at all.",)
    MECHS = [M("wall", "Cold Rock", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.2, 0.3)),
             M("drain", "Older Than the Crater", at="lowest", every=(4, 3), first=2, power=(0.5, 0.9), school="fire"),
             M("ramp", "Not Finished", phase=2, per=(7, 9), cap=(6, 6))]


# ============================================================================== THE CAVES

@boss("Old Stickfast")
class OldStickfast(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("remove", "Stuck Fast", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.13), dot=(0.4, 0.8), school="nature"),
             M("row", "Slap of Tar", every=(5, 4), first=3, turns=2, power=(0.45, 1.2), school="nature")]


@boss("The Swallowed")
class TheSwallowed(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("summon", "Everything It Ate", every=(7, 6), first=2, creature="Seep Crawler", count=(2, 2), hp=(0.05, 0.05),
               damage=(0.5, 0.6)),
             M("spread", "Black Lung", every=(4, 3), first=3, power=(0.2, 0.4), dispel="disease", school="nature")]


@boss("Grandmother Simmer")
class GrandmotherSimmer(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("wall", "In Her Shell", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.12, 0.25)),
             M("cast", "Boil the Bath", every=(5, 4), first=2, window=2, power=(0.3, 0.8), school="frost", punish=(3, 8))]


@boss("Whitescald")
class Whitescald(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("blow", "Out of the Steam", at="tank", every=(5, 4), first=2, turns=2, power=(1.2, 2.2), spill=(0.3, 0.4),
               punish=(4, 8)),
             M("fixate", "The Quiet Ones", every=(5, 4), first=3, creatures=["Hollow Stalker"])]


@boss("The Glasswing Matron")
class TheGlasswingMatron(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("doom", "Laid Under the Skin", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.3, 0.4),
               dispel="poison", school="nature", punish=(4, 8)),
             M("reflect", "Mirror Wings", every=(6, 5), first=4, turns=(2, 2), power=(0.3, 0.8))]


@boss("Kilnback")
class Kilnback(UngoroBoss):
    KIT = (1.7, 1.2)
    MECHS = [M("vuln", "Leaning On You", every=(3, 2), first=2, per=(0.08, 0.13), cap=(5, 4), power=(0.7, 1.2),
               spill=(0.35, 0.5), school="fire", punish=(4, 8)),
             M("row", "Sail Wide Open", every=(5, 4), first=3, turns=2, power=(0.45, 1.3), school="fire")]
