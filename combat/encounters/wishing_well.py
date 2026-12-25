"""
The Wishing Well's bosses: the Dandelion (23-25), the Bucket (22) and the Birthday (24) (docs/wishing_well_brief.md, 25 Dec 2026). Two things to deal with each on normal, and heroic keeps them,
harder, and adds one.

(ordinary, heroic) pairs. What each asks of a group:
  Instead of a Pony     Wants to Be Picked Up, a blow for the tank (defend); Sees a Butterfly, a row (brace). Heroic: Sits on Somebody, somebody's held (burst them free)
  The Small Print       Read It Out in Full, a cast (interrupt it); Signed and Dated, a doom (curse). Heroic: Null and Void, spells come back (hold them)
  Left Alone            Go Away, all brace; Shuts You In With It, somebody's held (burst them free). Heroic: Under the Covers, a wall (stop hitting so hard)
  The Wish With No Penny  Asks Whose It Is, a cast (interrupt it); Everybody at Once, all brace; below 45% it lets its breath go: half a wish (kill it) and it gets heavier. Heroic: Nobody Would Say, a healing absorb
  The Breath            (heroic only) One Big Puff, a soak (share it); What's the Time, a doom (dispel the magic); Fluff in Your Eyes slows the healer (poison)
  The Frog              Leaps, a blow for the tank; Declares His Love, somebody's held (burst them free). Heroic: Frog in Your Throat, slows the healer (disease)
  The Candle            Lights the Others, a candle (kill it); Drips All Over, stacks on the back row (dispel the magic). Heroic: Flares Up, a row (brace)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Pony That Got Too Big")
class InsteadOfAPony(Patterned):
    KIT = (0.9, 1.1)
    MECHS = [M("blow", "Wants to Be Picked Up", at="tank", every=(6, 4), first=3, turns=2, power=(0.8, 2.2), spill=(0.1, 0.4)),
             M("row", "Sees a Butterfly", every=(6, 5), first=5, turns=2, power=(0.4, 1.15), school="physical"),
             M("remove", "Sits on Somebody", heroic=True, every=(0, 7), first=4, turns=(3, 3), free=(0.0, 0.09), dot=(0.0, 0.42), school="physical")]


@boss("The Small Print")
class SmallPrint(Patterned):
    KIT = (0.85, 1.05)
    MECHS = [M("cast", "Read It Out in Full", every=(6, 5), first=2, window=2, power=(0.3, 0.85), school="shadow", punish=(2, 9)),
             M("doom", "Signed and Dated", every=(8, 6), first=4, turns=(3, 3), power=(0.4, 1.0), spill=(0.15, 0.5), dispel="curse", school="shadow"),
             M("reflect", "Null and Void", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 0.4))]


@boss("The Wish to Be Left Alone")
class LeftAlone(Patterned):
    KIT = (0.88, 1.08)
    MECHS = [M("soak", "Go Away", every=(7, 5), first=3, turns=2, power=(0.6, 1.7), school="physical"),
             M("remove", "Shuts You In With It", every=(8, 6), first=5, turns=(3, 3), free=(0.07, 0.09), dot=(0.14, 0.42), school="shadow"),
             M("wall", "Under the Covers", heroic=True, every=(0, 6), first=4, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The Wish With No Penny")
class NoPenny(Patterned):
    KIT = (0.78, 0.95)
    PHASES = (0.45,)
    PHASE_LINES = ("It lets its breath go. It's four hundred people's, and they'd all been holding it. \"I wish,\" it says, and it can't get any further.",)
    MECHS = [M("cast", "Asks Whose It Is", every=(6, 5), first=2, window=2, power=(0.3, 0.85), school="arcane", punish=(2, 9)),
             M("soak", "Everybody at Once", every=(7, 5), first=4, turns=2, power=(0.6, 1.7), school="arcane"),
             M("summon", "Gets Halfway Through", phase=2, every=(9, 7), first=1, creature="Half a Wish", count=(1, 1), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Heavier and Heavier", phase=2, per=(2, 5), cap=(4, 5)),
             M("absorb", "Nobody Would Say", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="arcane")]


@boss("The Last Breath Somebody Wished On")
class TheBreath(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("soak", "One Big Puff", every=(6, 5), first=2, turns=2, power=(1.1, 1.7), school="nature"),
             M("doom", "What's the Time", every=(7, 6), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="nature"),
             M("slow", "Fluff in Your Eyes", at="healer", every=(5, 5), first=3, power=(35, 50), turns=(3, 4), dispel="poison", school="nature")]


@boss("The Frog, Not a Prince")
class NotAPrince(Patterned):
    KIT = (0.9, 1.1)
    MECHS = [M("blow", "Leaps at the Chance", at="tank", every=(6, 4), first=3, turns=2, power=(0.8, 2.2), spill=(0.1, 0.4)),
             M("remove", "Declares His Love", every=(8, 6), first=5, turns=(3, 3), free=(0.07, 0.09), dot=(0.14, 0.42), school="physical"),
             M("slow", "Frog in Your Throat", heroic=True, at="healer", every=(0, 5), first=2, power=(0, 50), turns=(0, 4), dispel="disease", school="nature")]


@boss("The Candle That Won't Go Out")
class WontGoOut(Patterned):
    KIT = (0.88, 0.95)
    MECHS = [M("summon", "Lights Another One", every=(9, 7), first=4, creature="Candle, Sulking", count=(1, 1), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("stack", "Drips All Over You", at="back", every=(5, 4), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.15), dispel="magic", school="fire", answer="dispel it (magic)"),
             M("row", "Flares Right Up", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.15), school="fire")]
