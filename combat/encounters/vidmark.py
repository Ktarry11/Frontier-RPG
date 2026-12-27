"""
Vidmark's fights (tools/vidmark_data.py, docs/vidmark_brief.md): the Hollow Reeve (60), Under Her Apron and the Short One's Quarry.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Grimulf, Who Minds the Boot        Shuts You In the Heel, takes somebody out (break them free); Hobnails, a warned blow. Heroic: Rings for the Night Shift, adds
  The Draft in His Knee              Every Door in the Shin, a row; Got Into Your Collar, slows somebody (dispel); below 50% it's found the crack, and it blows harder. Heroic: Off the Ladder, everybody braces
  Keeper Aldis of the Polish         We Don't Speak of It, a cast (interrupt it); Second Coat, she goes hard and bright (break it); below 50% Up the Ladders, adds. Heroic: Rubs You Out, a doom
  The Heart They Gave Him            Beats, a row, twice as often below 50%; Skips One, everybody braces; Blood of the Stone, spreads (dispel). Heroic: Can't Get Your Breath, holds somebody
  What He'd Rather You Didn't Know   Don't Read That, a cast (interrupt it); Turns His Back, the healer's slowed; below 65% the deeds come down off the wall; below 30% he tells you, and it's worse every turn. Heroic: Look at Me Instead, a doom
  What's Nesting in His Eye          Branch of Lightning, a warned blow; Down the Bridge of His Nose, takes somebody out; Flash Off the Lid, spreads. Heroic all through
  The Bear That She Let In           Hugs, holds somebody; Where Are They All?, a row. Heroic: Calls the Little Ones, adds
  The Stroke He Didn't Strike        It's Still Up There, a very big blow that you can see coming for three turns; Finds the Grain, extra damage taken by the tank, stacking. Heroic: Chips Everywhere, spreads
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Grimulf, Who Minds the Boot")
class GrimulfWhoMindsTheBoot(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Shuts You In the Heel", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("blow", "Hobnails", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)),
             M("summon", "Rings for the Night Shift", heroic=True, every=(0, 7), first=4, creature="Boot-Warden", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("The Draft in His Knee")
class TheDraftInHisKnee(Patterned):
    KIT = (0.85, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a wad of old fleece goes past your ear, and then there's a good deal more of it. It's got the crack open. You can see grass through it, and it's a very long way down.",)
    MECHS = [M("row", "Every Door in the Shin", every=(5, 5), first=2, turns=2, power=(0.42, 1.1), school="nature"), M("slow", "Got Into Your Collar", at="healer", every=(6, 5), first=4, power=(25, 45), turns=(3, 4), dispel="magic", school="frost"), M("ramp", "Blowing Harder", phase=2, per=(3, 5), cap=(5, 5)),
             M("soak", "Off the Ladder", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="nature")]


@boss("Keeper Aldis of the Polish")
class KeeperAldisOfThePolish(Patterned):
    KIT = (0.85, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("\"I was *nineteen,*\" says Aldis. She isn't really saying it to you. She bangs her bucket on the wall, three times, and up above you all of the brushes stop.",)
    MECHS = [M("cast", "We Don't Speak of It", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="holy", punish=(3, 9)), M("absorb", "Second Coat", every=(8, 7), first=4, fill=(0.2, 0.26), turns=(4, 4), burst=(0.3, 0.42), school="holy"), M("summon", "Up the Ladders", phase=2, every=(8, 7), first=1, creature="Polisher on the Ladders", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "Rubs You Out", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="holy")]


@boss("The Heart They Gave Him")
class TheHeartTheyGaveHim(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It's got a tune in it. You didn't notice until it went faster. It's a dance, and it's in the floor, and it's in your teeth.",)
    MECHS = [M("row", "Beats", every=(5, 5), first=2, turns=1, power=(0.36, 0.95), school="fire"), M("soak", "Skips One", every=(8, 7), first=4, turns=2, power=(0.6, 1.6), school="physical"), M("spread", "Blood of the Stone", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="fire"), M("ramp", "Dancing", phase=2, per=(4, 6), cap=(5, 5)),
             M("hold", "Can't Get Your Breath", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]


@boss("What He'd Rather You Didn't Know")
class WhatHedRatherYouDidntKnow(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"Look at *that,*\" it says. \"Look what I did there!\" It's pointing at the walls. There's a bear, and there's a bridge, and there's a man lifting up a horse, and they've all started to climb down.",
                   "It's stopped trying to get in between you and the writing. It puts its hands down. It says it out loud, and it's only a small voice. \"It was noon,\" it says. \"I could hear him behind me.\"")
    MECHS = [M("cast", "Don't Read That", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)), M("slow", "Turns His Back", at="healer", every=(7, 6), first=4, power=(25, 45), turns=(3, 4), dispel="magic", school="shadow"), M("summon", "Everything Else He Did", phase=2, every=(8, 7), first=1, creature="Carved Deed", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Says It Out Loud", phase=3, per=(5, 8), cap=(6, 6)), M("doom", "Look at Me Instead", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("What's Nesting in His Eye")
class WhatsNestingInHisEye(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a *peep* from behind the lashes. She looks round at it, and she looks at you, and every feather that she's got stands up with a spark on the end of it.",)
    MECHS = [M("blow", "Branch of Lightning", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="nature"), M("remove", "Down the Bridge of His Nose", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("spread", "Flash Off the Lid", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="nature"),
             M("ramp", "Not Near the Chicks", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Bear That She Let In")
class TheBearThatSheLetIn(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Hugs", every=(7, 6), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("row", "Where Are They All?", every=(6, 6), first=4, turns=2, power=(0.42, 1.1)), M("summon", "Calls the Little Ones", heroic=True, every=(0, 7), first=5, creature="Cub That Isn't a Cub", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("The Stroke He Didn't Strike")
class TheStrokeHeDidntStrike(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "It's Still Up There", at="tank", every=(8, 7), first=4, turns=3, power=(1.3, 2.4), spill=(0.3, 0.5)), M("vuln", "Finds the Grain", at="tank", every=(3, 2), first=2, per=(0.1, 0.12), cap=(4, 4), power=(0.8, 1.3), spill=(0.3, 0.5)), M("spread", "Chips Everywhere", heroic=True, every=(0, 4), first=3, power=(0, 0.12), dispel="bleed")]
