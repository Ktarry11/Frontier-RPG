"""
Arrebol's fights (tools/arrebol_data.py, docs/arrebol_brief.md): the Long Evening (23-24), the Wedding Cut (22-23) and the Dark Shift (23-24).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Gangmaster Ulick Sorrell    Bottom Gang, Up Here, adds; Knocks the Prop Out, a row. Heroic: Marked in Chalk, extra damage taken
  The Afternoon, Let Out      Won't Go Down, spreads (dispel the magic); High Sun, everybody braces. Heroic: Too Hot to Move, slows the healer
  The Riddling Engine         Tips the Hopper, a warned blow; Through the Sieve, takes somebody out (break them free). Heroic: Shakes Loose, stacks on the tank
  Lady Honoria Ashlar         Going, Going, a doom (dispel the magic); Lifts the Lid, a cast (interrupt it); below 50% she's broken one open and she's quicker. Heroic: Reserve Price, a healing absorb
  The Night Underneath        Fills the Hole Up, everybody braces; Feels About for You, a row; below 65% dark comes up off the seam; below 30% it's nearly at the top. Heroic: No Hand in Front of Your Face, takes somebody out
  The Very First Evening      From This Side to That Side, a row; Comes Down Right Here, a warned blow; below 50% it's got the hang of it. Hasn't Been Done Before, a cast (interrupt it)
  The Guest Who Stayed On     One More With Me, holds somebody; Strikes Up the Band, a cast (interrupt it). Heroic: Dizzy, slows the healer
  Old Wednesday               Bites the Lamp Out, a warned blow; Ankle Deep, spreads (dispel the curse). Heroic: End of the Shift, a doom
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Gangmaster Ulick Sorrell")
class GangmasterUlickSorrell(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("summon", "Bottom Gang, Up Here", every=(8, 7), first=3, creature="Ashlar Cutter", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("row", "Knocks the Prop Out", every=(6, 5), first=2, turns=2, power=(0.42, 1.1)),
             M("vuln", "Marked in Chalk", heroic=True, at="tank", every=(0, 2), first=3, per=(0, 0.12), cap=(4, 4), power=(0, 1.4), spill=(0, 0.4))]


@boss("The Afternoon, Let Out")
class TheAfternoonLetOut(Patterned):
    KIT = (0.84, 0.94)
    MECHS = [M("spread", "Won't Go Down", every=(5, 4), first=2, power=(0.05, 0.12), dispel="magic", school="fire"), M("soak", "High Sun", every=(7, 6), first=4, turns=2, power=(0.6, 1.6), school="fire"),
             M("slow", "Too Hot to Move", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="fire")]


@boss("The Riddling Engine")
class TheRiddlingEngine(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("blow", "Tips the Hopper", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("remove", "Through the Sieve", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)),
             M("stack", "Shakes Loose", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="bleed")]


@boss("Lady Honoria Ashlar")
class LadyHonoriaAshlar(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("She's knocked the lid off one with her little hammer, and the whole room's gone gold. She's holding it right up against her face. \"Tell me what it looks like,\" she says. \"One of you. You're all of you staring at it. *Tell* me.\"",)
    MECHS = [M("doom", "Going, Going", every=(8, 7), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane"), M("cast", "Lifts the Lid", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)), M("ramp", "Every Jar on the Shelf", phase=2, per=(3, 5), cap=(5, 5)),
             M("absorb", "Reserve Price", heroic=True, every=(0, 7), first=3, fill=(0, 0.26), turns=(0, 4), burst=(0, 0.42), school="arcane")]


@boss("The Night Underneath")
class TheNightUnderneath(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("Your lamp's still burning, and you can see it, and it isn't lighting anything up. There's something getting out of the seam behind you.", "It's up to your chest. It isn't in any hurry. High over your head there's a ring of red sky, and it's about as big as a plate.")
    MECHS = [M("soak", "Fills the Hole Up", every=(7, 6), first=3, turns=2, power=(0.6, 1.6), school="shadow"), M("row", "Feels About for You", every=(5, 4), first=2, turns=2, power=(0.42, 1.1), school="shadow"), M("summon", "Off the Seam", phase=2, every=(8, 7), first=1, creature="Dark Off the Seam", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Nearly at the Top", phase=3, per=(5, 8), cap=(6, 6)), M("remove", "No Hand in Front of Your Face", heroic=True, every=(0, 7), first=5, turns=(0, 3), free=(0, 0.09), dot=(0, 0.38), school="shadow")]


@boss("The Very First Evening")
class TheVeryFirstEvening(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It had been green, and it had been white, and for a moment it was plaid. Now it's gone red along the bottom, and it's stopped, and it's having a good look at itself.",)
    MECHS = [M("row", "From This Side to That Side", every=(6, 5), first=3, turns=2, power=(0.42, 1.1), school="fire"), M("blow", "Comes Down Right Here", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="fire"),
             M("cast", "Hasn't Been Done Before", every=(7, 6), first=4, window=2, power=(0.34, 0.9), school="fire", punish=(3, 9)), M("ramp", "Getting the Hang of It", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Guest Who Stayed On")
class TheGuestWhoStayedOn(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "One More With Me", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="arcane"), M("cast", "Strikes Up the Band", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)), M("slow", "Dizzy", heroic=True, at="healer", every=(0, 6), first=4, power=(0, 45), turns=(0, 4), dispel="magic", school="arcane")]


@boss("Old Wednesday")
class OldWednesday(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Bites the Lamp Out", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="shadow"), M("spread", "Ankle Deep", every=(5, 4), first=3, power=(0.05, 0.12), dispel="curse", school="shadow"), M("doom", "End of the Shift", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]
