"""The Tallows' boss fights (docs/tallows_brief.md, 25 Dec 2026). Every one has two things to answer on normal, one or two more on heroic, and the last boss changes once.

  Sir Sconce             Shows You Out, a warned blow (brace); Stands Aside, spells come back (hold them). Heroic: Your Coat, Sir, takes a next turn
  The Batch              Sets on You, holds somebody (burst them free); All Forty Drip, all brace. Heroic: One Climbs Down, a batch-wax (kill it)
  Her Dusty Majesty      Wing-Dust, stacks on the back row (dispel the magic); Comes for the Light, a row (brace). Heroic: Her Moths Come Down (kill them)
  Mother Dip             Dips Another, a cast (interrupt it); Hot Wax, a healing absorb (heal them free). Heroic: Twists the Wick, a doom (dispel the magic)
  King Guttering         Lights It Off Yours, a cast (interrupt it); Pinches You Out, a warned blow (brace); below 40% the guards come and he burns quicker. Heroic: Somebody Else's Candle, a doom (dispel the magic)
  The Last Inch          (heroic) Asks for One More, holds somebody (burst them free); Won't Go Out, all brace; What's Left, a healing absorb
  The Smoke That Stayed  Breathes You In, stacks on the back row (dispel the magic); Settles, all brace. Heroic: A Stub Gets Up (kill it)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Sir Sconce, Who Has the Door")
class SirSconce(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("blow", "Shows You Out", at="tank", every=(5, 4), first=3, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("reflect", "Stands Aside", every=(8, 7), first=5, turns=2, power=(0.25, 0.4)),
             M("steal", "Your Coat, Sir", heroic=True, every=(0, 6), first=2, turns=(0, 2), punish=(0, 8))]


@boss("The Batch That Went Wrong")
class BadBatch(Patterned):
    KIT = (0.76, 0.78)
    MECHS = [M("remove", "Sets on You", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.38), school="fire"),
             M("soak", "All Forty Drip", every=(6, 5), first=5, turns=2, power=(0.8, 1.7), school="fire"),
             M("summon", "One Climbs Down", heroic=True, every=(0, 7), first=4, creature="Batch-Wax", count=(0, 1), hp=(0, 0.06), damage=(0, 0.5))]


@boss("Her Dusty Majesty")
class HerDustyMajesty(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("stack", "Wing-Dust", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="nature", answer="dispel it (magic)"),
             M("row", "Comes for the Light", every=(6, 5), first=4, turns=2, power=(0.5, 1.15), school="physical"),
             M("summon", "Her Moths Come Down", heroic=True, every=(0, 7), first=5, creature="Singed Moth", count=(0, 2), hp=(0, 0.04), damage=(0, 0.4))]


@boss("Mother Dip, Who Makes Them All")
class MotherDip(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("cast", "Dips Another", every=(5, 4), first=2, window=2, power=(0.35, 0.9), school="fire", punish=(3, 9)),
             M("absorb", "Hot Wax", every=(8, 6), first=4, fill=(0.16, 0.26), turns=(4, 4), burst=(0.2, 0.42), school="fire"),
             M("doom", "Twists the Wick", heroic=True, every=(0, 7), first=3, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="fire")]


@boss("King Guttering the Twentieth")
class KingGuttering(Patterned):
    KIT = (0.76, 0.8)
    PHASES = (0.4,)
    PHASE_LINES = ("He puts up a paw, and he feels along his crown. There are eleven left. He counts them again. \"Bring me yours,\" he says, to nobody in particular, and all of the guards look around.",)
    MECHS = [M("cast", "Lights It Off Yours", every=(5, 4), first=2, window=2, power=(0.35, 0.9), school="fire", punish=(3, 9)),
             M("blow", "Pinches You Out", at="tank", every=(6, 5), first=4, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("summon", "Bring Me Yours", phase=2, every=(8, 6), first=1, creature="Poured Guard", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("ramp", "Burning It Quicker", phase=2, per=(3, 5), cap=(4, 5)),
             M("doom", "Somebody Else's Candle", heroic=True, every=(0, 7), first=3, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="fire")]


@boss("The Last Inch")
class TheLastInch(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("remove", "Asks for One More", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.38), school="shadow"),
             M("soak", "Won't Go Out", every=(6, 5), first=2, turns=2, power=(0.85, 1.75), school="fire"),
             M("absorb", "What's Left", every=(8, 6), first=5, fill=(0.16, 0.26), turns=(4, 4), burst=(0.2, 0.42), school="shadow")]


@boss("The Smoke That Stayed")
class SmokeThatStayed(Patterned):
    KIT = (0.76, 0.78)
    MECHS = [M("stack", "Breathes You In", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="shadow", answer="dispel it (magic)"),
             M("soak", "Settles", every=(7, 6), first=4, turns=2, power=(0.8, 1.7), school="shadow"),
             M("summon", "A Stub Gets Up", heroic=True, every=(0, 7), first=5, creature="Cold Stub", count=(0, 1), hp=(0, 0.06), damage=(0, 0.5))]
