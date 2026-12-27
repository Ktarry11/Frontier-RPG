"""
The World Below the World's fights (tools/under_data.py, docs/world_below_brief.md): the Well of Embers (39-40), the Deepest Well (37-38) and the Kodo Road (38-39).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Hand Over the Fire            Closes Over You, takes somebody out (break them free); Palm Down, everybody braces. Heroic: Cold Fingers, slows the healer
  Sergeant Ruk, Still at His Post   Full Broadside, a row; Sponge and Reload, armor until it's worn down; Heroic: Marked Target, a doom (dispel the magic)
  The Two Who Fell Together         Webbed Back to Back, holds; Both Sets of Fangs, stacks on the tank (dispel the poison); Heroic: Drops You as Well, a warned blow
  What Eats the Lamps               Swallows a Light, a cast (interrupt it); Afterglow, spreads (dispel the magic); below 50% it's brighter and brighter. Heroic: Lure, takes somebody's turn
  The Khan Underfoot                Trample, a row; Put Out, a doom (dispel the curse); below 65% he calls his riders; below 30% he's burning. Heroic: Matches You Step for Step, a warned blow
  The First Dark (heroic)           Nothing at All, everybody braces; Where You Were Standing, takes somebody out; below 50% it comes closer
  Old Slow Water                    Death Roll, holds somebody; Under, a warned blow. Heroic: Long Breath, a healing absorb
  The One at the Back               Lowers Its Head, a warned blow; The Whole Herd Turns, everybody braces. Heroic: Dust, slows the healer
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Hand Over the Fire")
class TheHandOverTheFire(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Closes Over You", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="shadow"), M("soak", "Palm Down", every=(6, 6), first=5, turns=2, power=(0.6, 1.6), school="shadow"),
             M("slow", "Cold Fingers", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="magic", school="frost")]


@boss("Sergeant Ruk, Still at His Post")
class SergeantRuk(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("row", "Full Broadside", every=(5, 4), first=3, turns=2, power=(0.42, 1.1), school="fire"), M("blow", "Sponge and Reload", at="tank", every=(6, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)),
             M("doom", "Marked Target", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="arcane")]


@boss("The Two Who Fell Together")
class TheTwoWhoFell(Patterned):
    KIT = (0.84, 0.94)
    MECHS = [M("hold", "Webbed Back to Back", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("stack", "Both Sets of Fangs", at="tank", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="poison"),
             M("blow", "Drops You as Well", heroic=True, at="tank", every=(0, 6), first=5, turns=2, power=(0, 2.0), spill=(0, 0.4))]


@boss("What Eats the Lamps")
class WhatEatsTheLamps(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It's swallowed the last of them. You can see every bone that it's got, and you can see all of the camps, one behind the other, still burning.",)
    MECHS = [M("cast", "Swallows a Light", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="fire", punish=(3, 9)), M("spread", "Afterglow", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="fire"), M("ramp", "Brighter", phase=2, per=(3, 5), cap=(5, 5)),
             M("steal", "Lure", heroic=True, every=(0, 7), first=5, turns=2)]


@boss("The Khan Underfoot")
class TheKhanUnderfoot(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("He stamps, once, and it's answered. There are riders getting up all round the edge of the light, and none of them have got their eyes open.", "He's put both of his hands down flat, and the whole ring goes out. It's all in him now. You can see it moving under his skin, and he's smiling, and he's warm.")
    MECHS = [M("row", "Trample", every=(5, 4), first=3, turns=2, power=(0.42, 1.1)), M("doom", "Put Out", every=(8, 7), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="shadow"), M("summon", "His Riders Get Up", phase=2, every=(8, 7), first=1, creature="Kolkar, Let Go", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Every Fire in the Barrens", phase=3, per=(5, 8), cap=(6, 6)), M("blow", "Matches You Step for Step", heroic=True, at="tank", every=(0, 5), first=2, turns=2, power=(0, 2.0), spill=(0, 0.4))]


@boss("The First Dark")
class TheFirstDark(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("You'd thought that it was over there. You hadn't seen it move. It's a good deal nearer than it was, and it's looking at your lantern.",)
    MECHS = [M("soak", "Nothing at All", every=(6, 6), first=3, turns=2, power=(0.62, 1.6), school="shadow"), M("remove", "Where You Were Standing", every=(8, 6), first=5, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="shadow"), M("doom", "It's Seen You", every=(8, 7), first=2, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="shadow"),
             M("ramp", "Closer", phase=2, per=(4, 5), cap=(5, 5))]


@boss("Old Slow Water")
class OldSlowWater(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Death Roll", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "Up From Under", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("absorb", "Long Breath", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="frost")]


@boss("The One at the Back")
class TheOneAtTheBack(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Lowers Its Head", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("soak", "The Whole Herd Turns", every=(7, 6), first=4, turns=2, power=(0.6, 1.6)), M("slow", "Dust", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]
