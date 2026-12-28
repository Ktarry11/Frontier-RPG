"""
Dypnatt's fights (tools/dypnatt_data.py, docs/dypnatt_brief.md): Under the Dropped Stitch (60), the King's Side of the Loft and Inside the Hollow Root.
Step 3. Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Anchor                           Drags You Along, holds somebody; Swings Round on Its Chain, a row; Looking for the Bottom, a warned blow. Heroic: Its One Job, builds every turn
  The Cow                              Takes a Run at It, a warned blow; Comes Down on Everybody, everybody braces; Kicks the Bucket Over, stacks on the tank (dispel). Heroic: Moos on the Way Past, a cast (interrupt it)
  The Bell                             Still Ringing, slows the healer (dispel); Any Minute Now, a shell (break it before it lands); Swings Wide, a row. Heroic: Bong, everybody braces
  The Cloud                            Rains on You Out of Spite, a doom (dispel); Goes Off, a cast (interrupt it); Bits of It Get Out, adds. Heroic: Down the Lightning Side, a row
  The Unpicker                         Winds You Up, holds somebody; Knit One, a warned blow that leaves the tank open; Drop One, a row; below 65% she calls them in to hold the wool, adds; below 30% she pulls the whole row out, everybody braces. Heroic: Finds an End, stacks on the tank (stop the bleed)
  How Far Down It Goes                 Don't Look, a doom (dispel); You Did Look, everybody braces; Goes On, and On, a cast (interrupt it); below 50% builds every turn. Heroic all through
  The King                             Feels About for the Edge, a warned blow; Has the Blankets Off You, everybody braces. Heroic: Treads on Something, a row
  The Bat                              Makes a Very Good Point, a cast (interrupt it); Turns You Over, everybody braces. Heroic: Draws You a Diagram, a doom (dispel)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Anchor That Let Go")
class TheAnchor(Patterned):
    KIT = (0.73, 0.94)
    MECHS = [M("hold", "Drags You Along", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("row", "Swings Round on Its Chain", every=(6, 5), first=3, turns=2, power=(0.42, 1.05)), M("blow", "Looking for the Bottom", at="tank", every=(5, 5), first=4, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)),
             M("ramp", "Its One Job", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The Cow Who Rather Liked It")
class TheCow(Patterned):
    KIT = (0.56, 0.94)
    MECHS = [M("blow", "Takes a Run at It", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("soak", "Comes Down on Everybody", every=(7, 6), first=4, turns=2, power=(0.58, 1.55)), M("stack", "Kicks the Bucket Over", at="tank", every=(3, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="poison", school="nature"),
             M("cast", "Bellows on the Way By", heroic=True, every=(0, 5), first=4, window=2, power=(0, 0.95), school="nature", punish=(0, 9))]


@boss("The Bell That Hasn't Landed Yet")
class TheBell(Patterned):
    KIT = (0.73, 0.94)
    MECHS = [M("slow", "Ringing in Your Ears", at="healer", every=(7, 6), first=2, power=(28, 45), turns=(3, 4), dispel="magic", school="arcane"), M("absorb", "Any Second", every=(10, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40)), M("row", "Swings Wide", every=(6, 5), first=3, turns=2, power=(0.42, 1.05)),
             M("soak", "Bong", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.5), school="arcane")]


@boss("The Cloud They Caught by Mistake")
class TheCloud(Patterned):
    KIT = (0.66, 0.94)
    MECHS = [M("doom", "Rains on You in Particular", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="nature"), M("cast", "Goes Off", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="nature", punish=(3, 9)), M("summon", "Bits of It Get Out", every=(9, 7), first=4, creature="Draft From Below", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("row", "Down the Lightning Side", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.05), school="nature")]


@boss("The Unpicker")
class TheUnpicker(Patterned):
    KIT = (0.56, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("She taps on a thread with one foot. A long way off, in the dark, there's a pattering. They've come to hold the wool.",
                   "She's stopped. She's got a loop in one of her feet, and she's looking at it. She's made a *mistake*. It was eleven rows back.")
    MECHS = [M("hold", "Winds You Up", every=(9, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="nature"), M("vuln", "Counts Your Stitches", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("row", "Casts Off", every=(6, 5), first=4, turns=2, power=(0.42, 1.05), school="nature"),
             M("summon", "Hold This for Me", phase=2, every=(8, 7), first=1, creature="One of the Unpicker's", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("soak", "Eleven Rows Back", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="nature"), M("stack", "Finds an End", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.14), dispel="bleed")]


@boss("How Far Down It Goes")
class HowFarDownItGoes(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There's more of it. You'd thought that you'd seen the bottom, and it was only where it had got dark.",)
    MECHS = [M("doom", "It's Looking at You", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("soak", "Takes the Thread Away", every=(7, 6), first=4, turns=2, power=(0.60, 1.5), school="shadow"), M("cast", "And On", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="shadow", punish=(3, 9)), M("ramp", "Farther Than That", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The King Who Fell Out of Bed")
class TheKingWhoFellOutOfBed(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Feels About for the Edge", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("soak", "Pulls the Whole Bed Over", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="shadow"), M("row", "Treads on Something", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0))]


@boss("The Bat Who Says That You're Upside Down")
class TheBat(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("cast", "Starts to Explain It", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)), M("soak", "Everything Falls Up", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="shadow"), M("doom", "Draws You a Diagram", heroic=True, every=(0, 7), first=3, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]
