"""Stenhald's fights (docs/stenhald_brief.md, 27 Dec 2026): the Long Feast, the Chimney Stair and Under the Boards. power=(normal, heroic) and so on, as combat/encounters/patterns.py has it.

  Thora, Who Turns the Spit            The Handle Comes Round, a row down the front; Out of My Kitchen, a warned blow on the tank; Hot Fat, a burn to dispel. Heroic: slows the healer
  The Boar, Third Helping              Hasn't Finished, he heals up behind a shield unless it's broken; Off the Dish, everybody braces; below 40% it kicks, faster and faster. Heroic: a bleed on the tank
  Ketil and Kol, Who Haven't Let Go    With the Other Hand, somebody's held; The Table Goes, a row; below 50% they both look up, and there's a ramp. Heroic: spread
  The Skald With One More Verse        One More Verse, a long cast (interrupt it); Everybody Now, a soak; Where Was I, he builds. Heroic: a doom
  King Eystein, Who Said He'd Carve    Carves, a warned blow that leaves the tank open; Everybody Bangs the Table, a row; More Guests, adds; below 60% Sit Down, somebody's held; below 30% he carves, everybody braces. Heroic: The Question, a doom
  The Boar, the Next Morning           Every Night, and Every Morning, builds every turn; Remembers, a row; below 50% Gets Up Again, a shield. Heroic all through
  What Lives on the Smoke              Breathes In, holds somebody; Says Hello Back, a cast. Heroic: spread
  What Takes the Spoons                The Whole Drawer, a warned blow; Its Helpers, adds. Heroic: a slow
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Thora, Who Turns the Spit")
class Thora(Patterned):
    KIT = (0.78, 0.93)
    MECHS = [M("row", "The Handle Comes Round", every=(5, 5), first=2, turns=2, power=(0.42, 1.1), school="fire"), M("blow", "Out of My Kitchen", at="tank", every=(6, 5), first=3, turns=2, power=(0.90, 2.0), spill=(0.2, 0.4)), M("spread", "Hot Fat", every=(6, 4), first=4, power=(0.03, 0.11), dispel="magic", school="fire"),
             M("slow", "Hold This a Minute", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="fire")]


@boss("The Boar, Third Helping")
class TheBoarThirdHelping(Patterned):
    KIT = (0.74, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("It gets a foot under it. There's an apple in its mouth, and it bites it in half. All the way down the table there are people holding out their plates, and they're cheering.",)
    MECHS = [M("absorb", "Hasn't Finished", every=(10, 7), first=4, fill=(0.12, 0.25), turns=(4, 4), burst=(0.18, 0.42), school="fire"), M("soak", "Off the Dish", every=(7, 6), first=3, turns=2, power=(0.58, 1.6), school="fire"), M("ramp", "Kicks", phase=2, per=(3, 5), cap=(5, 5)),
             M("stack", "Tusks", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="bleed")]


@boss("Ketil and Kol, Who Haven't Let Go")
class KetilAndKol(Patterned):
    KIT = (0.84, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("\"Is that somebody?\" says Ketil. \"Don't look,\" says Kol, \"that's what he *wants*.\" They've neither of them moved their heads. Then they both look, at the same time, and there's a crack, and it's the table.",)
    MECHS = [M("hold", "With the Other Hand", every=(8, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("row", "The Table Goes", every=(5, 5), first=2, turns=2, power=(0.42, 1.1)), M("ramp", "Best of Three", phase=2, per=(3, 5), cap=(5, 5)),
             M("spread", "Splinters", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="bleed")]


@boss("The Skald With One More Verse")
class TheSkald(Patterned):
    KIT = (0.74, 0.94)
    MECHS = [M("cast", "One More Verse", every=(5, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)), M("soak", "Everybody Now", every=(8, 6), first=5, turns=2, power=(0.58, 1.5), school="arcane"), M("ramp", "Where Was I", per=(1, 2), cap=(6, 7)),
             M("doom", "And Then the King Said", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="arcane")]


@boss("King Eystein, Who Said He'd Carve")
class KingEystein(Patterned):
    KIT = (0.80, 0.99)
    PHASES = (0.6, 0.3)
    PHASE_LINES = ("\"There's a chair for you,\" says King Eystein. He doesn't look up from the dish. \"There was always a chair for you. Whoever it was that asked. Do sit down, and we'll say no more about it.\"",
                   "It's gone quiet. It's the first time that it's been quiet in there in eight hundred and twelve years. He's looking at the knife. \"Yes,\" he says. \"Yes, it does. I was *standing* there.\" And he picks it up, and he starts to carve.")
    MECHS = [M("vuln", "The Good Knife", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(1.0, 1.35), spill=(0.4, 0.5)), M("summon", "More Guests", every=(9, 7), first=3, creature="Guest Who's Had Enough", count=(1, 2), hp=(0.05, 0.06), damage=(0.55, 0.5)), M("row", "Everybody Bangs the Table", every=(6, 8), first=4, turns=2, power=(0.80, 0.7)), M("hold", "Sit Down", phase=2, every=(7, 6), first=1, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)),
             M("soak", "Carves", phase=3, every=(6, 5), first=1, turns=2, power=(0.85, 1.6)), M("doom", "The Question", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("The Boar, the Next Morning")
class TheBoarTheNextMorning(Patterned):
    KIT = (0.72, 0.84)
    PHASES = (0.5,)
    PHASE_LINES = ("It goes down. You hear all of the forks go down as well, one after another. Nobody breathes. There's a green light coming up through the bones, and it's getting up, and it isn't looking at the plates. It's looking at the *people*.",)
    MECHS = [M("ramp", "Every Night, and Every Morning", per=(2, 2), cap=(6, 6)), M("row", "Remembers", every=(5, 5), first=2, turns=2, power=(0.42, 1.0), school="nature"), M("absorb", "Gets Up Again", phase=2, every=(9, 7), first=1, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"), M("spread", "Eight Hundred and Twelve Years", every=(6, 5), first=4, power=(0.04, 0.10), dispel="disease", school="nature")]


@boss("What Lives on the Smoke")
class WhatLivesOnTheSmoke(Patterned):
    KIT = (0.98, 0.98)
    MECHS = [M("hold", "Breathes In", every=(8, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="shadow"), M("cast", "Says Hello Back", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)),
             M("spread", "In Your Chest", heroic=True, every=(0, 4), first=4, power=(0, 0.11), dispel="disease", school="shadow")]


@boss("What Takes the Spoons")
class WhatTakesTheSpoons(Patterned):
    KIT = (0.98, 0.98)
    MECHS = [M("blow", "The Whole Drawer", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("summon", "Its Helpers", every=(8, 7), first=4, creature="Under-Board Rat", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("slow", "Has Your Buttons", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic")]
