"""
Stenmel's fights (tools/stenmel_data.py, docs/stenmel_brief.md): Behind the Face (60), Under the Dune and the Reject Pile.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Hand on the Doorstep             Makes a Fist, a warned blow; Picks You Up, holds somebody; Drums Its Fingers, a cast (interrupt it). Heroic: Flicks You Off, a row
  The Wheel That Nobody's Stopped      Takes an Edge Off You, stacks on the tank (stop the bleed); Sparks, a row; below 50% it's going faster, builds. Heroic: Grit in Everything, spreads (dispel)
  The Foreman, Set in Plaster          Drops the Bag on You, everybody braces; Sets Hard, a shell that bursts (break it); He Wants You to Hold the End, a doom (dispel). Heroic: The Night Shift, adds
  The King's Own Opinion               And Another Thing I Did, a cast (interrupt it); Thinks Very Highly of Himself, builds every turn; below 50% he looks at you, a warned blow on the tank that leaves it open. Heroic: Thinks Poorly of You, slows the healer (dispel)
  The First of Her                     Holds Your Chin, holds somebody; Is It This One?, a doom (dispel); Takes It Down Off the Shelf, a shell that bursts (break it); below 60% the others come to look, adds; below 25% she takes her hands away, everybody braces. Heroic: Tries Yours On, a warned blow on the tank that leaves it open
  The Chain-Master                     Throws the Anchor, a warned blow; Round Your Ankles, holds somebody; below 50% the other face shows through, everybody braces. Builds every turn. Heroic all through
  What the Wind Was Making             All of It Lets Go, everybody braces; Starts Again on the Face, a cast (interrupt it). Heroic: Bits of Everybody, spreads (dispel)
  The Block That Didn't Want to Be Anybody  Falls On You, a warned blow; Sits There, a shell that bursts (break it). Heroic: Twelfth Chisel, builds every turn
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Hand on the Doorstep")
class TheHandOnTheDoorstep(Patterned):
    KIT = (0.80, 0.94)
    MECHS = [M("blow", "Makes a Fist", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("hold", "Picks You Up", every=(8, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("cast", "Drums Its Fingers", every=(6, 5), first=4, window=2, power=(0.32, 0.9), school="nature", punish=(3, 9)),
             M("row", "Flicks You Off", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.0))]


@boss("The Wheel That Nobody's Stopped")
class TheWheelThatNobodysStopped(Patterned):
    KIT = (0.78, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It's found something to sharpen. You can hear the note going up, and up, and it's gone past where you can hear it.",)
    MECHS = [M("stack", "Takes an Edge Off You", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.16), dispel="bleed"), M("row", "Sparks", every=(5, 5), first=3, turns=2, power=(0.44, 1.1), school="fire"), M("ramp", "Going Faster", phase=2, per=(3, 5), cap=(6, 6)),
             M("spread", "Grit in Everything", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="disease", school="nature")]


@boss("The Foreman, Set in Plaster")
class TheForemanSetInPlaster(Patterned):
    KIT = (0.80, 0.94)
    MECHS = [M("soak", "Drops the Bag on You", every=(7, 6), first=3, turns=2, power=(0.60, 1.6), school="nature"), M("absorb", "Sets Hard", every=(10, 8), first=5, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"), M("doom", "Hold the End of This", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="nature"),
             M("summon", "The Night Shift", heroic=True, every=(0, 8), first=4, creature="Mason Who Never Came Out", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("The King's Own Opinion")
class TheKingsOwnOpinion(Patterned):
    KIT = (0.76, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It's stopped talking. It's looked at you, properly, out of its own eye, and you can see it make up its mind.",)
    MECHS = [M("cast", "And Another Thing I Did", every=(5, 5), first=2, window=2, power=(0.34, 0.95), school="arcane", punish=(3, 9)), M("ramp", "Thinks Very Highly of Himself", per=(2, 3), cap=(5, 6)), M("vuln", "Looks Down on You", phase=2, at="tank", every=(4, 3), first=1, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.3), spill=(0.3, 0.5), school="arcane"),
             M("slow", "Thinks Poorly of You", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="arcane")]


@boss("The First of Her")
class TheFirstOfHer(Patterned):
    KIT = (0.62, 0.97)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"No,\" she says. She's got a very small voice, and it sounds like a chisel. \"That wasn't it either.\" There are more of them in the doorway. They've all got their hands up over their eyes, and they're all leaning in to look.",
                   "She's stopped. She takes her hands away. There's nothing there. It's as smooth as an egg, and it's wet. \"Was I *nice*?\" she says.")
    MECHS = [M("hold", "Holds Your Chin", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="frost"), M("doom", "Is It This One?", every=(7, 6), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="frost"), M("absorb", "Takes It Down Off the Shelf", every=(11, 8), first=5, fill=(0.10, 0.22), turns=(4, 4), burst=(0.18, 0.40), school="frost"),
             M("summon", "The Others Come to Look", phase=2, every=(8, 7), first=1, creature="One of the Four Hundred", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("soak", "Takes Her Hands Away", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="frost"),
             M("vuln", "Tries Yours On", heroic=True, at="tank", every=(0, 3), first=3, per=(0, 0.12), cap=(0, 4), power=(0, 1.35), spill=(0, 0.5), school="frost")]


@boss("The Chain-Master, As He'd Like to Be Remembered")
class TheChainMasterAsHedLike(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a crack across his fine big jaw, and a piece of it comes off. There's another face behind it. It's older, and it's a good deal shorter, and it can't look at you.",)
    MECHS = [M("blow", "Throws the Anchor", at="tank", every=(5, 5), first=2, turns=2, power=(1.0, 2.0), spill=(0.3, 0.4)), M("hold", "Round Your Ankles", every=(8, 7), first=4, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("ramp", "Taller", per=(2, 2), cap=(6, 6)), M("soak", "The Other Face", phase=2, every=(6, 6), first=1, turns=2, power=(0.60, 1.5), school="shadow")]


@boss("What the Wind Was Making")
class WhatTheWindWasMaking(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("soak", "All of It Lets Go", every=(7, 6), first=3, turns=2, power=(0.58, 1.5), school="nature"), M("cast", "Starts Again on the Face", every=(6, 5), first=2, window=2, power=(0.32, 0.9), school="nature", punish=(3, 9)), M("spread", "Bits of Everybody", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="disease", school="nature")]


@boss("The Block That Didn't Want to Be Anybody")
class TheBlockThatDidntWantTo(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Falls On You, on Purpose", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("absorb", "Just Sits There", every=(9, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40)), M("ramp", "Twelfth Chisel", heroic=True, per=(0, 3), cap=(0, 6))]
