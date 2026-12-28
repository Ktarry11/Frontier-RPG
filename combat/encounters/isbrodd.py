"""
Isbrodd's fights (tools/isbrodd_data.py, docs/isbrodd_brief.md): the Last Hut (60), the Ice Chimney and the Nest Under the Ledge.
Step 3. Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Rope                             Tug, holds somebody; Takes Up the Slack, a warned blow; Gives Two Tugs, everybody braces. Heroic: Comes Undone, a row
  The Stove                            Clanks the Door at You, a warned blow; Won't Catch, a cast (interrupt it); below 50% it goes up all at once, a row every few turns. Heroic: Wet Wood, slows the healer (dispel)
  The Guest                            Swings It Round the Bunks, a row; Has the Last of the Jam, a shell (break it before he's finished); This Is His Bunk, a warned blow. Heroic: Four Thousand and Eleven Nights, builds every turn
  The Avalanche                        Comes Through a Bit More, everybody braces; Down Your Neck, stacks on the tank (dispel); Bits of It Come Early, adds. Heroic: Somebody Shouted, a doom (dispel)
  Warden Ulfar                         Draws the Curtain, a warned blow that leaves the tank open; It's Only Cloud, a doom (dispel); Tears That Page Out, a cast (interrupt it); below 65% he calls the wardens, adds; below 30% the shutters come open behind him, everybody braces. Heroic: Nothing to See, spreads (dispel)
  The View                             All of It at Once, a cast (interrupt it); You're Very Small, a doom (dispel); Straight Down, everybody braces; below 50% builds every turn. Heroic all through
  The Echo                             Before You'd Opened Your Mouth, a cast (interrupt it); Says It Louder, everybody braces. Heroic: Louder Than That, a row
  The Hen                              Gets You Under a Wing, holds somebody; Settles Down on You, a warned blow. Heroic: Ruffles Up, a row
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Rope With Something on the Other End")
class TheRope(Patterned):
    KIT = (0.73, 0.94)
    MECHS = [M("hold", "Tug", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "Takes Up the Slack", at="tank", every=(5, 5), first=3, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("soak", "Gives Two Tugs", every=(7, 6), first=5, turns=2, power=(0.56, 1.5)),
             M("row", "Comes Undone", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.0))]


@boss("The Stove That Won't Be Lit")
class TheStove(Patterned):
    KIT = (0.75, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a very small blue flame, right at the back. It has a look at you. Then it goes up all at once.",)
    MECHS = [M("blow", "Clanks the Door at You", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("cast", "Won't Catch", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="fire", punish=(3, 9)), M("row", "Goes Up All at Once", phase=2, every=(5, 5), first=1, turns=2, power=(0.44, 1.05), school="fire"),
             M("slow", "Wet Wood", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="fire")]


@boss("The Guest Who Never Checked Out")
class TheGuest(Patterned):
    KIT = (0.71, 0.94)
    MECHS = [M("row", "Swings It Round the Bunks", every=(6, 5), first=2, turns=2, power=(0.42, 1.05)), M("absorb", "Has the Last of the Jam", every=(10, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40)), M("blow", "This Is His Bunk", at="tank", every=(5, 5), first=3, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)),
             M("ramp", "Four Thousand and Eleven Nights", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The Avalanche, Held Up for Now")
class TheAvalanche(Patterned):
    KIT = (0.62, 0.94)
    MECHS = [M("soak", "Comes Through a Bit More", every=(7, 6), first=3, turns=2, power=(0.58, 1.55), school="frost"), M("stack", "Down Your Neck", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="magic", school="frost"), M("summon", "Bits of It Come Early", every=(9, 7), first=4, creature="Small Avalanche", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "Somebody Shouted", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]


@boss("Warden Ulfar, Who Says There's Nothing to See")
class WardenUlfar(Patterned):
    KIT = (0.6, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"We're *shut*!\" says Ulfar. He bangs on the wall with the flat of his hand. There's a noise of a great many slippers.",
                   "One of the shutters has come off its catch behind him. There's a stripe of blue across the floor, and it goes right over his boots. He won't turn round. \"It's only cloud,\" says Ulfar.")
    MECHS = [M("vuln", "Draws the Curtain", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4), school="shadow"), M("doom", "It's Only Cloud", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("cast", "Tears That Page Out", every=(6, 5), first=4, window=2, power=(0.34, 0.95), school="shadow", punish=(3, 9)),
             M("summon", "Calls the Wardens", phase=2, every=(8, 7), first=1, creature="View-Keeper in Slippers", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("soak", "The Shutters Bang", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="shadow"), M("spread", "Nothing to See", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="shadow")]


@boss("The View")
class TheView(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("You'd thought that you were looking at it. That was only the bit in front. It turns round.",)
    MECHS = [M("cast", "All of It at Once", every=(6, 5), first=2, window=2, power=(0.32, 0.9), school="arcane", punish=(3, 9)), M("doom", "You're Very Small", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="arcane"), M("soak", "Straight Down", every=(7, 6), first=5, turns=2, power=(0.60, 1.5), school="arcane"), M("ramp", "And There's More of It", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Echo That Said It First")
class TheEcho(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("cast", "Before You'd Opened Your Mouth", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="frost", punish=(3, 9)), M("soak", "Says It Louder", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="frost"), M("row", "Louder Than That", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0), school="frost")]


@boss("The Hen Who Sat on a Hill")
class TheHen(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Gets You Under a Wing", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "Settles Down on You", at="tank", every=(5, 5), first=3, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Ruffles Up", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0))]
