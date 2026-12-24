"""
The Open Cage's fights (tools/open_cage_data.py, docs/open_cage_brief.md): the Clutch (15-19) and the Clapper inside the Bell. Under 20 a boss has one mechanic on normal and no
phases; the last one gets a small late twist. Heroic keeps it, harder, and adds a new one.

  The Weaver, Who Never Finishes  Pulled Thread: a row (brace). Heroic: Sewn In (burst them free)
  Auntie Magpie                   I'll Have That: takes somebody's next turn (be braced). Heroic: Shiny, jumps from one to the next (dispel the magic)
  Somebody Else's Egg             Downhill: a warned blow on the tank (brace). Heroic: Says the Word, a doom (curse)
  What Was Going to Be a Bird     Won't Come Off: stacks on the back row (dispel the magic). Heroic: Setting, a healing absorb (heal them free)
  The Cuckoo, Who's Been Fed      Over the Side: a warned blow on whoever it likes the look of (brace). Below 35%, it wants its dinner. Heroic: More Mouths (kill them), Feed Me, a cast (interrupt it)
  The One That Jumped (heroic)    Six Ways Down, a row (brace); Slipstream, stacks on the tank (cover them); Nobody Came (interrupt it, or it gets its health back)
  The Clapper                     Bong: all of you (brace). Heroic: Aftersound slows the healer (curse)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Weaver, Who Never Finishes")
class TheWeaver(Patterned):
    MECHS = [M("row", "Pulled Thread", every=(5, 4), first=2, turns=2, power=(0.24, 1.2), school="physical"),
             M("remove", "Sewn In", heroic=True, every=(0, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.0, 0.5), school="physical")]


@boss("Auntie Magpie")
class AuntieMagpie(Patterned):
    MECHS = [M("steal", "I'll Have That", every=(6, 5), first=3, turns=(1, 2), punish=(2, 8)),
             M("spread", "Shiny", heroic=True, every=(0, 4), first=3, power=(0.0, 0.45), dispel="magic", school="arcane")]


@boss("Somebody Else's Egg")
class SomebodyElsesEgg(Patterned):
    MECHS = [M("blow", "Downhill", at="tank", every=(5, 4), first=2, turns=2, power=(0.7, 2.3), spill=(0, 0.4)),
             M("doom", "Says the Word", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0.0, 1.0), spill=(0.0, 0.5), dispel="curse", school="shadow", punish=(3, 10))]


@boss("What Was Going to Be a Bird")
class NearlyABird(Patterned):
    MECHS = [M("stack", "Won't Come Off", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.2), dispel="magic", school="nature", answer="dispel it (magic)"),
             M("absorb", "Setting", heroic=True, every=(0, 6), first=4, fill=(0, 0.28), turns=(4, 4), burst=(0, 0.6), school="nature")]


@boss("The Cuckoo, Who's Been Fed")
class TheCuckoo(Patterned):
    PHASES = (0.35,)
    PHASE_LINES = ("It shuts its beak. You've never seen it do that before. Then it opens it a great deal wider.",)
    MECHS = [M("blow", "Over the Side", at="tank", every=(5, 4), first=3, turns=2, power=(0.7, 2.3), spill=(0, 0.4)),
             M("ramp", "Wants Its Dinner Now", phase=2, per=(4, 9), cap=(5, 6)),
             M("summon", "More Mouths", heroic=True, every=(0, 6), first=2, creature="Fledgling With a Big Mouth", count=(0, 2), hp=(0.0, 0.05), damage=(0.0, 0.6)),
             M("cast", "Feed Me", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 0.9), school="nature", punish=(3, 10))]


@boss("The One That Jumped")
class TheOneThatJumped(Patterned):
    MECHS = [M("row", "Six Ways Down", every=(5, 4), first=2, turns=2, power=(0.8, 1.2), school="nature"),
             M("vuln", "Slipstream", every=(3, 2), first=3, per=(0.08, 0.12), cap=(5, 4), power=(0.7, 1.1), spill=(0.35, 0.5), punish=(5, 10)),
             M("cast", "Nobody Came", every=(6, 6), first=5, window=2, power=(0.3, 0.4), effect="rewind", turns=(2, 3), school="nature", punish=(4, 6))]


@boss("The Clapper")
class TheClapper(Patterned):
    MECHS = [M("soak", "Bong", every=(6, 5), first=2, turns=2, power=(0.45, 2.2), school="physical"),
             M("slow", "Aftersound", heroic=True, at="healer", every=(0, 4), first=3, power=(0, 50), turns=(0, 4), dispel="curse", school="shadow")]
