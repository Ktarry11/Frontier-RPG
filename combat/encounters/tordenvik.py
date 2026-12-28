"""
Tordenvik's fights (tools/tordenvik_data.py, docs/tordenvik_brief.md): the Jar House (60), Where It Went In and Where the Thunder Goes.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Bottler                          Gets the Lid On, holds somebody; Holds Out the Jar, a cast (interrupt it); Lets One Out, adds. Heroic: Shakes It to See, everybody braces
  Old Crackle                          Pulls the Chain Tight, a warned blow; Tells You About the Old Days, a doom (dispel); below 50% the chain breaks, builds. Heroic: Jumps Across, spreads (dispel)
  Flash, and After                     Flash, a row, and then After, everybody braces, right behind it; Static, stacks on the tank (dispel). Heroic: Wait for Me, adds a cast (interrupt it)
  The Mast That's Had Enough           Gives It Back, a shell that bursts (break it); Falls Down on Purpose, a warned blow; Bolts Coming Out, a row. Heroic: Every Day for Four Hundred Years, builds every turn
  The Storm Queen                      The Left Spear, a warned blow on the tank that leaves it open; Three Long and One Short, a cast (interrupt it); below 65% they answer her, adds; below 30% she asks you where they are, everybody braces. Heroic: The Right Spear, a row
  The Quiet Afterward                  Holds Its Breath, a shell that bursts (break it); The Bang, everybody braces; Takes Your Breath, slows the healer (dispel); below 50% builds every turn. Heroic all through
  The Oak That's All Glass             Comes Down in One Piece, a warned blow; Leaves, Point First, a row. Heroic: Splinters, stacks on the tank (stop the bleed)
  The One Who Comes After              You'd Thought It Had Gone, a doom (dispel); Catches Up, everybody braces. Heroic: And Again, a row
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Bottler")
class TheBottler(Patterned):
    KIT = (0.65, 0.94)
    MECHS = [M("hold", "Gets the Lid On", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="nature"), M("cast", "Holds Out the Jar", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="nature", punish=(3, 9)), M("summon", "Lets One Out", every=(8, 7), first=5, creature="Shelf-Spark", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("soak", "Shakes It to See", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 1.5), school="nature")]


@boss("Old Crackle, In Since the First Year")
class OldCrackle(Patterned):
    KIT = (0.62, 0.90)
    PHASES = (0.5,)
    PHASE_LINES = ("The chain's gone. It looks at its wrists. \"I told them that it wouldn't be for *long*,\" says Old Crackle, and it's gone from yellow to white.",)
    MECHS = [M("blow", "Pulls the Chain Tight", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4), school="fire"), M("doom", "Tells You About the Old Days", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="fire"), M("ramp", "Off the Chain", phase=2, per=(2, 4), cap=(5, 6)),
             M("spread", "Jumps Across", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="magic", school="nature")]


@boss("Flash, and After")
class FlashAndAfter(Patterned):
    KIT = (0.72, 0.94)
    MECHS = [M("row", "Flash", every=(7, 6), first=2, turns=1, power=(0.42, 1.05), school="nature"), M("soak", "After", every=(7, 6), first=3, turns=2, power=(0.58, 1.55), school="nature"), M("stack", "Static", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="magic", school="nature"),
             M("cast", "Wait for Me", heroic=True, every=(0, 5), first=4, window=2, power=(0, 0.9), school="nature", punish=(0, 9))]


@boss("The Mast That's Had Enough")
class TheMastThatsHadEnough(Patterned):
    KIT = (0.78, 0.94)
    MECHS = [M("absorb", "Gives It Back", every=(10, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"), M("blow", "Falls Down on Purpose", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Bolts Coming Out", every=(6, 5), first=3, turns=2, power=(0.42, 1.05)),
             M("ramp", "Every Day for Four Hundred Years", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The Storm Queen, Come for Her Children")
class TheStormQueen(Patterned):
    KIT = (0.69, 0.97)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("She lifts her head. Three long ones, and a short one. All along the shelves, up into the dark, there's one jar after another that's doing it back.",
                   "She's put the spears down. There's no roof any longer, there's only her. \"They're so *small*,\" says the Storm Queen. \"What did you want with them?\"")
    MECHS = [M("vuln", "The Left Spear", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.3, 0.5), school="nature"), M("cast", "Three Long and One Short", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="nature", punish=(3, 9)), M("summon", "They Answer Her", phase=2, every=(8, 7), first=1, creature="Shelf-Spark", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)),
             M("soak", "Asks You Where They Are", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="nature"), M("row", "The Right Spear", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.1), school="nature")]


@boss("The Quiet Afterward")
class TheQuietAfterward(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("You can't hear anything. You can see somebody's mouth moving. You can't hear your own feet.",)
    MECHS = [M("absorb", "Holds Its Breath", every=(9, 8), first=3, fill=(0.14, 0.24), turns=(4, 4), burst=(0.24, 0.40), school="shadow"), M("soak", "The Bang", every=(7, 6), first=5, turns=2, power=(0.60, 1.5), school="shadow"), M("slow", "Takes Your Breath", at="healer", every=(6, 6), first=2, power=(30, 45), turns=(3, 4), dispel="magic", school="shadow"), M("ramp", "Quieter", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Oak That's All Glass")
class TheOakThatsAllGlass(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Comes Down in One Piece", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Leaves, Point First", every=(6, 5), first=4, turns=2, power=(0.42, 1.0)), M("stack", "Splinters", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.14), dispel="bleed")]


@boss("The One Who Comes After")
class TheOneWhoComesAfter(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("doom", "You'd Thought It Had Gone", every=(7, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="nature"), M("soak", "Catches Up", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="nature"), M("row", "And Again", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0), school="nature")]
