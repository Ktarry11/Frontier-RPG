"""
Haugland's fights (tools/haugland_data.py, docs/haugland_brief.md): the Long Barrow (60), the Hanging Graves and the Crowned Sett.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Doorkeeper, Who Wants Your Name  Shuts It on You, a warned blow; You're on the List, a doom; Fills the Door, a shell that bursts (break it). Heroic: Writes You Down Twice, slows the healer
  Two Kings in the One Bed             Over the Line, a row; It Was Dug for Me, a cast (interrupt it); below 50% they're both awake, he hits harder every turn. Heroic: Has All the Blankets, spreads (dispel)
  The Show of Hands                    Shakes Yours, holds somebody; All Those in Favor, everybody braces; Every One of Them, adds. Heroic: Won't Let Go, stacks on the tank
  The Worm on the Grave Goods          Breathes on You, a row; Coin Under Every Scale, a shell that bursts (break it); Grave Rot, spreads (dispel); below 40% something's missing, everybody braces. Heroic: Counts It Again, builds every turn
  King Skuli, Who's Got the Votes      And How's the Knee?, a warned blow on the tank that leaves it open; Calls In a Favor, adds; below 60% he shakes everybody's hand, holds somebody; below 30% he gets up, everybody braces. Heroic: A Promise, a doom
  The Teller, Who's Still Counting     Four Hundred and Seven, builds every turn; Loses His Place, a cast (interrupt it); below 50% strikes you off, a doom. Heroic all through
  What's Been at the Ropes             Swings Across, a row; Lets Go of the Rope, a warned blow. Heroic: Drops What It's Holding, everybody braces
  The Badger With the Crown On         Whole Weight of the Crown, a warned blow; The Court, adds. Heroic: Sits On What's His, holds somebody
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Doorkeeper, Who Wants Your Name")
class TheDoorkeeper(Patterned):
    KIT = (0.80, 0.93)
    MECHS = [M("blow", "Shuts It on You", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("doom", "You're on the List", every=(8, 7), first=4, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="nature"), M("absorb", "Fills the Door", every=(11, 8), first=6, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"),
             M("slow", "Writes You Down Twice", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]


@boss("Two Kings in the One Bed")
class TwoKings(Patterned):
    KIT = (0.84, 0.97)
    PHASES = (0.5,)
    PHASE_LINES = ("\"You've woken him up!\" says the one on the left. \"You've woken *me* up,\" says the one on the right. They've both sat up. They look at each other, and then, for the first time in a thousand years, they look at somebody else.",)
    MECHS = [M("row", "Over the Line", every=(5, 5), first=2, turns=2, power=(0.42, 1.1), school="arcane"), M("cast", "It Was Dug for Me", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="arcane", punish=(3, 9)), M("ramp", "Both of Them, for Once", phase=2, per=(3, 5), cap=(5, 5)),
             M("spread", "Has All the Blankets", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="magic", school="frost")]


@boss("The Show of Hands")
class TheShowOfHands(Patterned):
    KIT = (0.76, 0.94)
    MECHS = [M("hold", "Shakes Yours", every=(8, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="shadow"), M("soak", "All Those in Favor", every=(7, 6), first=5, turns=2, power=(0.60, 1.6), school="shadow"), M("summon", "Every One of Them", every=(8, 7), first=4, creature="Loose Hand", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("stack", "Won't Let Go", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="bleed")]


@boss("The Worm on the Grave Goods")
class TheWormOnTheGraveGoods(Patterned):
    KIT = (0.64, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("It's stopped. It's looking at the place where you were just standing. There's a cup there, on its side, and it's rolled about a foot. It looks at the cup, and it looks at you.",)
    MECHS = [M("row", "Breathes on You", every=(5, 5), first=2, turns=2, power=(0.44, 1.1), school="fire"), M("absorb", "Coin Under Every Scale", every=(10, 7), first=5, fill=(0.12, 0.26), turns=(4, 4), burst=(0.18, 0.42), school="fire"), M("spread", "Grave Rot", every=(6, 4), first=3, power=(0.03, 0.12), dispel="disease", school="nature"),
             M("soak", "Something's Missing", phase=2, every=(6, 5), first=1, turns=2, power=(0.60, 1.6), school="fire"), M("ramp", "Counts It Again", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("King Skuli, Who's Got the Votes")
class KingSkuli(Patterned):
    KIT = (0.60, 0.98)
    PHASES = (0.6, 0.3)
    PHASE_LINES = ("\"We've got off on the wrong foot,\" says King Skuli. \"Come here. Let me shake your hand.\" He's holding it out. It's as big as a door, and he's smiling, and there's such a lot of him.",
                   "He puts both his hands down flat, and he gets up. The roof goes up with him. He's not got up in nine hundred years. \"Don't go down there,\" he says. \"Oh, my dear. You'll only have to *know*.\"")
    MECHS = [M("vuln", "And How's the Knee?", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.3, 0.5)), M("summon", "Calls In a Favor", every=(8, 7), first=3, creature="Hired Vote", count=(1, 2), hp=(0.06, 0.06), damage=(0.4, 0.5)), M("hold", "Shakes Everybody's Hand", phase=2, every=(7, 6), first=1, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)),
             M("soak", "Gets Up", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="frost"), M("doom", "A Promise", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]


@boss("The Teller, Who's Still Counting")
class TheTeller(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("\"Two hundred and ninety-nine,\" he says. \"Three hundred.\" He looks at the table. He looks under it. He looks at you, and he takes the lid off his pen.",)
    MECHS = [M("ramp", "Four Hundred and Seven", per=(2, 2), cap=(6, 6)), M("cast", "Loses His Place", every=(5, 5), first=2, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)), M("row", "All Down the Page", every=(6, 5), first=4, turns=2, power=(0.42, 1.0), school="shadow"), M("doom", "Strikes You Off", phase=2, every=(7, 7), first=1, turns=(3, 3), power=(0.5, 1.0), spill=(0.3, 0.5), dispel="magic", school="shadow")]


@boss("What's Been at the Ropes")
class WhatsBeenAtTheRopes(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("row", "Swings Across", every=(5, 5), first=2, turns=2, power=(0.42, 1.0)), M("blow", "Lets Go of the Rope", at="tank", every=(6, 5), first=4, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("soak", "Drops What It's Holding", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.5))]


@boss("The Badger With the Crown On")
class TheBadgerWithTheCrownOn(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Whole Weight of the Crown", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("summon", "The Court", every=(8, 7), first=4, creature="Barrow Badger", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("hold", "Sits On What's His", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]
