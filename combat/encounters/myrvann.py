"""
Myrvann's fights (tools/myrvann_data.py, docs/myrvann_brief.md): the Sunk Muster (60), Where It Grows Back and the Hollow Bank.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Signpost That Got In First       Left, a row; The Other Left, another row right behind it; You Can't Miss It, a warned blow. Heroic: Sends You Round the Long Way, slows the healer (dispel)
  The Butter                           Slides Over You, a warned blow; Gets on Everything, stacks on the tank (dispel); Gone Solid, a shell that bursts (break it). Heroic: Half a Ton of It, everybody braces
  Sergeant Hauk                        Calls Your Name, a doom (dispel); Two Hundred and Four, All Present, a cast that brings some of them (interrupt it); Attention, everybody braces. Heroic: Marks You Absent, holds somebody
  The Nail That Kept On Growing        Point First, a warned blow on the tank that leaves it open; Flakes, a row; Another Coat, builds every turn below 50%. Heroic: Rust Gets In, stacks on the tank (stop the bleed)
  The Recruiter                        It's an Honor, a cast (interrupt it); Takes You by the Shoulder, a warned blow; You've Got the Hands for It, a doom (dispel); below 65% the muster gets up, adds; below 30% he won't hear no, everybody braces. Heroic: It Runs in the Family, spreads (dispel)
  The Wrong Pool, From Underneath      Pulls the Floor Off, everybody braces; Shows You How Far, a doom (dispel); Leans In, a cast (interrupt it); below 50% builds every turn. Heroic all through
  What Comes Back by Morning           And the Arm's Back, a warned blow; Monday's, a shell that bursts (break it); builds all through. Heroic: Tuesday's, a row
  The Eel Who Knows Where Everybody Went   Goes Round You Twice, holds somebody; Turns Over in Her Sleep, everybody braces. Heroic: Somebody's Buttons, a row
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Signpost That Got In First")
class TheSignpostThatGotInFirst(Patterned):
    KIT = (0.68, 0.94)
    MECHS = [M("row", "Left", every=(7, 6), first=2, turns=1, power=(0.40, 1.0), school="nature"), M("row", "The Other Left", every=(7, 6), first=3, turns=1, power=(0.44, 1.05), school="nature"), M("blow", "You Can't Miss It", at="tank", every=(5, 5), first=4, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)),
             M("slow", "Sends You Round the Long Way", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]


@boss("The Butter That Nobody Came Back For")
class TheButterThatNobodyCameBackFor(Patterned):
    KIT = (0.57, 0.94)
    MECHS = [M("blow", "Slides Over You", at="tank", every=(5, 5), first=3, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("stack", "Gets on Everything", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="poison", school="nature"), M("absorb", "Gone Solid", every=(10, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"),
             M("soak", "Half a Ton of It", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.5), school="nature")]


@boss("Sergeant Hauk, Still Calling the Roll")
class SergeantHauk(Patterned):
    KIT = (0.68, 0.94)
    MECHS = [M("doom", "Calls Your Name", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("summon", "All Present", every=(9, 7), first=3, creature="Brown Soldier", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("soak", "Attention", every=(7, 6), first=5, turns=2, power=(0.58, 1.55)),
             M("hold", "Marks You Absent", heroic=True, every=(0, 7), first=4, count=(0, 1), turns=(0, 2), power=(0, 0.3), school="shadow")]


@boss("The Nail That Kept On Growing")
class TheNailThatKeptOnGrowing(Patterned):
    KIT = (0.66, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It gives a sort of a creak, all over, and there's another coat on it. It's got to duck, now, for the rafters.",)
    MECHS = [M("vuln", "Point First", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("row", "Flakes", every=(6, 5), first=3, turns=2, power=(0.42, 1.05), school="fire"), M("ramp", "Another Coat", phase=2, per=(3, 5), cap=(6, 6)),
             M("stack", "Rust Gets In", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.14), dispel="bleed")]


@boss("The Recruiter, Very Well Preserved")
class TheRecruiter(Patterned):
    KIT = (0.68, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"You've hurt his feelings,\" says the Recruiter, very kindly. All down the hall there's a scraping noise. It's two hundred benches going back.",
                   "He isn't smiling. You'd never noticed that he'd been smiling. \"I sat in her kitchen,\" says the Recruiter. \"I ate her *bread*. She can't say no.\"")
    MECHS = [M("cast", "It's an Honor", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="shadow", punish=(3, 9)), M("blow", "Takes You by the Shoulder", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("doom", "You've Got the Hands for It", every=(8, 7), first=4, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"),
             M("summon", "The Muster Gets Up", phase=2, every=(8, 7), first=1, creature="Brown Soldier", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("soak", "Won't Hear No", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="shadow"), M("spread", "It Runs in the Family", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="shadow")]


@boss("The Wrong Pool, From Underneath")
class TheWrongPool(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There isn't a floor any longer. There's only blue, and it's got the sun in it, and it's a very long way to the bottom.",)
    MECHS = [M("soak", "Pulls the Floor Off", every=(7, 6), first=4, turns=2, power=(0.60, 1.5), school="frost"), M("doom", "Shows You How Far", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="frost"), M("cast", "Leans In", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="frost", punish=(3, 9)), M("ramp", "Farther Down", phase=2, per=(3, 3), cap=(6, 6))]


@boss("What Comes Back by Morning")
class WhatComesBackByMorning(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "And the Arm's Back", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("absorb", "Monday's", every=(9, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="fire"), M("row", "Tuesday's", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0), school="fire")]


@boss("The Eel Who Knows Where Everybody Went")
class TheEelWhoKnows(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Goes Round You Twice", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("soak", "Turns Over in Her Sleep", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="nature"), M("row", "Somebody's Buttons", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.0))]
