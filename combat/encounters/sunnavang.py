"""
Sunnavang's fights (tools/sunnavang_data.py, docs/sunnavang_brief.md): the Tithe Barn (60), the Mole Run and the Turnip Cellar.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Long-Tail and Company              They Take a Vote, adds; Everybody Bite, a row; below 50% it's unanimous, and it hits harder every turn. Heroic: Knotted Up in It, holds somebody
  The Weevil in the Good Sack        Through the Seam, a warned blow; Flour in the Air, spreads (dispel the disease); Backs Into the Sack, a shell that bursts (break it). Heroic: Eaten Hollow, a doom
  The Hay Devil in the Loft          Picks You Up, takes somebody out (break them free); Round It Comes, a row; below 50% faster and faster. Heroic: Straw Like Needles, spreads
  The Flail That Nobody's Holding    Up Goes the Swipple, a blow that you can see coming for three turns; Threshed, extra damage taken by the tank, stacking; Everybody Off the Floor, everybody braces. Heroic: He Never Left Off, builds every turn
  The Old Woman of the Last Sheaf    Is That All?, a cast (interrupt it); Tie the Ribbon On, stacks (dispel); below 65% the red ones come to her; below 30% the beat's in the floor, everybody braces. Heroic: Leans to the North, holds somebody
  Mistress Soot, Who Sleeps on the Sacks   Plays With You, takes somebody out; Pounce, a warned blow; Fetches You a Present, adds. Heroic all through
  The Gentleman in the Velvet Coat   After You, holds somebody; The Ceiling, Sir, everybody braces. Heroic: Lights Out in the Library, slows the healer
  The Turnip That Got Up             What's This Do?, a warned blow; Drip, spreads (dispel). Heroic: Falls Asleep on You, holds somebody
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Long-Tail and Company")
class LongTailAndCompany(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a good deal of squeaking, and some of it's quite bitter. Then it stops. Eleven heads turn round. They're all looking at you, and every one of them's got the same idea.",)
    MECHS = [M("summon", "They Take a Vote", every=(8, 7), first=3, creature="Barn Rat", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("row", "Everybody Bite", every=(5, 5), first=2, turns=2, power=(0.42, 1.1)), M("ramp", "Unanimous", phase=2, per=(3, 5), cap=(5, 5)),
             M("hold", "Knotted Up in It", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]


@boss("The Weevil in the Good Sack")
class TheWeevilInTheGoodSack(Patterned):
    KIT = (0.74, 0.95)
    MECHS = [M("blow", "Through the Seam", at="tank", every=(5, 5), first=2, turns=2, power=(0.82, 2.0), spill=(0.2, 0.4)), M("spread", "Flour in the Air", every=(6, 4), first=3, power=(0.04, 0.12), dispel="disease", school="nature"), M("absorb", "Backs Into the Sack", every=(10, 7), first=5, fill=(0.12, 0.26), turns=(4, 4), burst=(0.18, 0.42), school="nature"),
             M("doom", "Eaten Hollow", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="disease", school="nature")]


@boss("The Hay Devil in the Loft")
class TheHayDevilInTheLoft(Patterned):
    KIT = (0.85, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("It's got hold of the thatch. There's a square of blue sky up there, and then there's a bigger one, and everything that's loose in the loft gets up off the floor and joins in.",)
    MECHS = [M("remove", "Picks You Up", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="nature"), M("row", "Round It Comes", every=(5, 5), first=2, turns=2, power=(0.42, 1.1), school="nature"), M("ramp", "Faster and Faster", phase=2, per=(3, 5), cap=(5, 5)),
             M("spread", "Straw Like Needles", heroic=True, every=(0, 4), first=4, power=(0, 0.12), dispel="bleed")]


@boss("The Flail That Nobody's Holding")
class TheFlailThatNobodysHolding(Patterned):
    KIT = (0.84, 0.94)
    MECHS = [M("blow", "Up Goes the Swipple", at="tank", every=(7, 6), first=3, turns=3, power=(1.25, 2.3), spill=(0.25, 0.45)), M("vuln", "Threshed", at="tank", every=(3, 2), first=2, per=(0.1, 0.12), cap=(4, 4), power=(0.8, 1.3), spill=(0.3, 0.5)), M("soak", "Everybody Off the Floor", every=(8, 7), first=5, turns=2, power=(0.6, 1.6)),
             M("ramp", "He Never Left Off", heroic=True, per=(0, 3), cap=(0, 8))]


@boss("The Old Woman of the Last Sheaf")
class TheOldWomanOfTheLastSheaf(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("She puts her hand down flat on the boards, and she pats them twice, the way that you'd call a dog. All over the barn there's a rustling, and it's coming this way.",
                   "Her head's gone over to the north. It's in the floor now, and it's slow, and it's as loud as a drum. The ribbon's jumping with it. \"There's *more,*\" she says. She sounds quite lost. \"I can hear that there's more.\"")
    MECHS = [M("cast", "Is That All?", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)), M("stack", "Tie the Ribbon On", at="tank", every=(3, 3), first=3, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="shadow"), M("summon", "Come In to Supper", phase=2, every=(8, 7), first=1, creature="Red Handful", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("soak", "The Beat in the Boards", phase=3, every=(6, 5), first=1, turns=2, power=(0.6, 1.6), school="shadow"), M("hold", "Leans to the North", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3), school="shadow")]


@boss("Mistress Soot, Who Sleeps on the Sacks")
class MistressSoot(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("She sits down, in the middle of everything, and she washes one paw. She's not looking at you. She isn't looking at you so hard that you can feel it.",)
    MECHS = [M("remove", "Plays With You", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("blow", "The Pounce", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("summon", "Fetches You a Present", every=(8, 7), first=5, creature="Barn Rat", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Tail's Started Going", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Gentleman in the Velvet Coat")
class TheGentlemanInTheVelvetCoat(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "After You", every=(7, 6), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("soak", "The Ceiling, Sir", every=(7, 6), first=4, turns=2, power=(0.6, 1.6)), M("slow", "Lights Out in the Library", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="shadow")]


@boss("The Turnip That Got Up")
class TheTurnipThatGotUp(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "What's This Do?", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("spread", "One Drop at a Time", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="shadow"), M("hold", "Falls Asleep on You", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]
