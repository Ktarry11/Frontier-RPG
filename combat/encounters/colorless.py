"""
The Colorless Country's fights (tools/colorless_data.py, docs/colorless_country_brief.md): the Vat House (45-47), the Hare Warren (45) and the Ochre Pit (46).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  What Settled in the Red Vat   Scalding Madder, a warned row (brace); Doesn't Come Out, stacks on the tank (dispel the magic). Heroic: Fast Dye, a healing absorb
  The Mordant                   Bites In, a warned blow on the tank (brace); Fixes You Where You Are, holds somebody (dispel the magic); Heroic: Stings the Eyes, slows the healer
  Blue-Handed Orrin             Everybody Under, the whole party braces; Hold Your Breath, takes somebody out (break them free); Heroic: Another Dip, faster each time
  Isaure Vell, Master Dyer      Pulls the Thread, a cast (interrupt it); Pinned to the Pattern, a doom (dispel the curse); below 50% she calls the hands (kill them). Heroic: Measure Twice, sends spells back
  The Cloth of Every Color      Wrung Out, everybody braces; Runs, spreads from one to another (dispel the magic); below 65% it takes the color out of somebody (break them free); below 30% it's drinking. Heroic: a cast (interrupt it)
  The Moth (heroic)             Dust Off Its Wings, a row; Holes, stacks on the back row; Lays Its Eggs in Your Coat, a doom; below 50% it can't stop eating
  Old Jack                      Both Back Feet, a warned blow; Down Another Hole, takes somebody's turn. Heroic: Thumps, everybody braces
  What They Dug Past            Buries You, holds somebody (break them free); Falls In, a row. Heroic: Baked Hard, a wall (stop hitting it)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("What Settled in the Red Vat")
class RedVat(Patterned):
    KIT = (0.8, 0.95)
    MECHS = [M("row", "Scalding Madder", every=(5, 4), first=3, turns=2, power=(0.4, 1.1), school="fire"),
             M("stack", "Doesn't Come Out", at="tank", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.07, 0.15), dispel="magic", school="fire"),
             M("absorb", "Fast Dye", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="fire")]


@boss("The Mordant")
class TheMordant(Patterned):
    KIT = (0.82, 0.95)
    MECHS = [M("blow", "Bites In", at="tank", every=(5, 5), first=3, turns=2, power=(0.85, 1.9), spill=(0.2, 0.4), school="nature"),
             M("hold", "Fixes You Where You Are", every=(7, 6), first=4, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="nature"),
             M("slow", "Stings the Eyes", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]


@boss("Blue-Handed Orrin")
class BlueHandedOrrin(Patterned):
    KIT = (0.8, 0.92)
    MECHS = [M("soak", "Everybody Under", every=(6, 6), first=4, turns=2, power=(0.65, 1.65), school="frost"),
             M("remove", "Hold Your Breath", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="frost"),
             M("ramp", "Another Dip", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("Isaure Vell, Master Dyer")
class IsaureVell(Patterned):
    KIT = (0.8, 0.88)
    PHASES = (0.5,)
    PHASE_LINES = ("\"I'm nearly at the end of the row,\" says Isaure Vell, and she hasn't once looked round. \"Will somebody please see to them?\"",)
    MECHS = [M("cast", "Pulls the Thread", every=(6, 5), first=2, window=2, power=(0.32, 0.88), school="shadow", punish=(3, 9)),
             M("doom", "Pinned to the Pattern", every=(8, 7), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="shadow"),
             M("summon", "Will Somebody See to Them", phase=2, every=(8, 7), first=1, creature="Vat Hand, Bleached Through", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("reflect", "Measure Twice", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 0.3))]


@boss("The Cloth of Every Color")
class ClothOfEveryColor(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It comes down off the loom, all of it, yard after yard, and it stands up. It's the most beautiful thing that you've ever seen, and the room's gone grey behind it.",
                   "There's a corner of it that's still white, about the size of your hand. It looks at your face, and then it looks at your eyes. You can see what it's thinking.")
    MECHS = [M("soak", "Wrung Out", every=(6, 6), first=4, turns=2, power=(0.62, 1.6), school="arcane"),
             M("spread", "Runs", every=(5, 4), first=2, power=(0.05, 0.12), dispel="magic", school="arcane"),
             M("remove", "Takes the Color Out of You", phase=2, every=(7, 6), first=1, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="shadow"),
             M("ramp", "One White Corner Left", phase=3, per=(4, 5), cap=(4, 5)),
             M("cast", "Every Color at Once", heroic=True, every=(0, 6), first=3, window=2, power=(0, 0.9), school="arcane", punish=(0, 9))]


@boss("The Moth That Found It")
class TheMoth(Patterned):
    KIT = (0.78, 0.8)
    PHASES = (0.5,)
    PHASE_LINES = ("It's eaten the green, and it's eaten the violet. You can see them go down its throat, one after the other, and out along its wings.",)
    MECHS = [M("row", "Dust Off Its Wings", every=(5, 4), first=3, turns=2, power=(0.5, 1.1), school="nature"),
             M("stack", "Holes", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.1, 0.18), school="physical"),
             M("doom", "Lays Its Eggs in Your Coat", every=(8, 7), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="disease", school="nature"),
             M("ramp", "Can't Stop Eating", phase=2, per=(4, 5), cap=(5, 5))]


@boss("Old Jack, Who's Always Been White")
class OldJack(Patterned):
    KIT = (0.82, 0.95)
    MECHS = [M("blow", "Both Back Feet", at="tank", every=(5, 5), first=3, turns=2, power=(0.85, 1.9), spill=(0.2, 0.4)),
             M("steal", "Down Another Hole", every=(7, 6), first=4, turns=2),
             M("soak", "Thumps", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="nature")]


@boss("What They Dug Past")
class WhatTheyDugPast(Patterned):
    KIT = (0.88, 1.0)
    MECHS = [M("remove", "Buries You", every=(7, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="nature"),
             M("row", "The Face Comes Down", every=(5, 4), first=3, turns=2, power=(0.42, 1.1), school="nature"),
             M("wall", "Baked Hard", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]
