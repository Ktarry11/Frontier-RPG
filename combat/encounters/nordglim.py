"""
Nordglim's fights (tools/nordglim_data.py, docs/nordglim_brief.md): the Unlit (60), Under the Drum and Old Hibbe's Sleep.
Step 3. Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Footprints                       One Comes Down on You, a warned blow; Goes Round You Twice, holds somebody; And the Other One, everybody braces. Heroic: They Were Here Before You, a row
  What Comes In Under the Door         Finds the Gap, a doom (dispel); In Your Bones, slows the healer (dispel); Has the Door Off, a cast (interrupt it). Heroic: Everybody's Ankles, spreads (dispel)
  The Moth That Ate the Lamps          Straight at the Light, a warned blow; Lamps Come Up, adds; Full to Bursting, a shell that bursts (break it). Heroic: Soot Off Its Wings, a row
  The Wolf at the Back of the Line     Looks Left, a warned blow that leaves the tank open; Looks Right, a row; below 45% it catches up, builds. Heroic: Never Took Its Eyes Off You, a doom (dispel)
  The Long Night                       Settles, everybody braces; Pulls It Up Round Its Ears, a shell that bursts (break it); Puts a Hand Over You, a doom (dispel); below 65% bits of it come loose, adds; below 30% it gets up, a warned blow every few turns. Heroic: Five More Minutes, a cast (interrupt it)
  What the Dark's Afraid Of            Morning, everybody braces; Right to the Corners, a row; Too Much of It at Once, a cast (interrupt it); below 50% builds every turn. Heroic all through
  The Beat That Lost Its Place         One, a warned blow; Two, Three, a row; and then it has a think. Heroic: Four, everybody braces
  Old Hibbe                            Rolls Over, everybody braces; Swats at It, a warned blow. Heroic: Snores, slows the healer (dispel)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Footprints With Nobody in Them")
class TheFootprints(Patterned):
    KIT = (0.57, 0.94)
    MECHS = [M("blow", "One Comes Down on You", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("hold", "Goes Round You Twice", every=(8, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="frost"), M("soak", "And the Other One", every=(7, 6), first=5, turns=2, power=(0.56, 1.5), school="frost"),
             M("row", "They Were Here Before You", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.0), school="frost")]


@boss("What Comes In Under the Door")
class WhatComesInUnderTheDoor(Patterned):
    KIT = (0.66, 0.94)
    MECHS = [M("doom", "Finds the Gap", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="frost"), M("slow", "In Your Bones", at="healer", every=(7, 6), first=3, power=(28, 45), turns=(3, 4), dispel="magic", school="frost"), M("cast", "Has the Door Off", every=(6, 5), first=4, window=2, power=(0.34, 0.95), school="frost", punish=(3, 9)),
             M("spread", "Everybody's Ankles", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="frost")]


@boss("The Moth That Ate the Lamps")
class TheMothThatAteTheLamps(Patterned):
    KIT = (0.52, 0.94)
    MECHS = [M("blow", "Straight at the Light", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4), school="shadow"), M("summon", "Lamps Come Up", every=(9, 7), first=3, creature="Lamp That's Out", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("absorb", "Full to Bursting", every=(10, 8), first=5, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="fire"),
             M("row", "Soot Off Its Wings", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.05), school="shadow")]


@boss("The Wolf at the Back of the Line")
class TheWolfAtTheBack(Patterned):
    KIT = (0.63, 0.94)
    PHASES = (0.45,)
    PHASE_LINES = ("All three heads have come round to the front. It's never been this close before. It doesn't seem to know what you do next.",)
    MECHS = [M("vuln", "Looks Left", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("row", "Looks Right", every=(6, 5), first=3, turns=2, power=(0.42, 1.05)), M("ramp", "Catching Up", phase=2, per=(3, 5), cap=(6, 6)),
             M("doom", "Never Took Its Eyes Off You", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("The Long Night, Who's Only Sat Down")
class TheLongNight(Patterned):
    KIT = (0.74, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It's moved. It was only to get more comfortable. There are bits of it that have come loose at the edges, and they're looking about for a lamp.",
                   "There's a line of green, down at the bottom, as thin as a thread. \"All *right*,\" says the Long Night. It puts its hands on its knees. \"All right. I'm up.\"")
    MECHS = [M("soak", "Settles", every=(7, 6), first=3, turns=2, power=(0.58, 1.55), school="shadow"), M("doom", "Puts a Hand Over You", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("absorb", "Pulls It Up Round Its Ears", every=(11, 9), first=6, fill=(0.12, 0.22), turns=(4, 4), burst=(0.18, 0.38), school="shadow"),
             M("summon", "Bits of It Come Loose", phase=2, every=(8, 7), first=1, creature="Lump of the Long Night", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("blow", "Gets Up", phase=3, at="tank", every=(4, 4), first=1, turns=2, power=(0.95, 2.0), spill=(0.3, 0.5), school="shadow"), M("cast", "Five More Minutes", heroic=True, every=(0, 5), first=4, window=2, power=(0, 0.95), school="shadow", punish=(0, 9))]


@boss("What the Dark's Afraid Of")
class WhatTheDarksAfraidOf(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It's come right up over the edge. There isn't a corner left. You can see every single thing in here, and it can see you.",)
    MECHS = [M("soak", "Morning", every=(7, 6), first=4, turns=2, power=(0.60, 1.5), school="arcane"), M("row", "Right to the Corners", every=(6, 5), first=2, turns=2, power=(0.42, 1.0), school="arcane"), M("cast", "Too Much of It at Once", every=(6, 5), first=5, window=2, power=(0.32, 0.9), school="arcane", punish=(3, 9)), M("ramp", "Brighter", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Beat That Lost Its Place")
class TheBeatThatLostItsPlace(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "One", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Two, Three", every=(5, 5), first=4, turns=1, power=(0.40, 0.95)), M("soak", "Four", heroic=True, every=(0, 5), first=5, turns=2, power=(0, 1.4))]


@boss("Old Hibbe, Who's Been Woken Up")
class OldHibbe(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("soak", "Rolls Over", every=(7, 6), first=3, turns=2, power=(0.58, 1.5)), M("blow", "Swats at It", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("slow", "Snores", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]
