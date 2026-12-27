"""
The Round Road's fights (tools/round_road_data.py, docs/round_road_brief.md): the Eighty-Eighth (24-26), the Whirl (24) and the Kitchen on the Pass (25).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The One Who Says Ah      Breathes Out, a warned row (brace); Shouts You Down, slows the healer (dispel the magic). Heroic: The First Sound There Was, a cast (interrupt it)
  The One Who Says Um      Breathes In, everybody braces; Shuts It in His Hand, holds somebody (break them free). Heroic: Not One Word, a wall (stop hitting it)
  Everything They Carried  Gives You Something to Hold, stacks on the back row (dispel the curse); Sits Down on You, a warned blow on the tank (brace); below 45% it comes undone (kill what falls out). Heroic: heavier every time
  The Bell Nobody's Rung   Swings, everybody braces; Hum, a cast (interrupt it); Hands Underneath, holds somebody (break them free). Heroic: Nobody Heard, a healing absorb
  Everybody's Staff        Eighty-Eight Knocks, a row (brace); One Step Closer, a cast (interrupt it); below 60% it calls walkers (kill them); below 30% it won't let you leave. Heroic: Your Name's on One of Them, a doom (dispel the curse)
  The Landlady (heroic)    Another Cup, a doom (dispel the poison); All the Way Round You, holds somebody; There's No Hurry, slows the healer; below 50% she's stopped being polite
  The Carp                 Up the Falls, a warned blow on the tank; Round and Round, everybody braces. Heroic: Halfway to a Dragon, faster until the end
  The Old Woman            Sharpens It, a cast (interrupt it); Off the Bone, a bleed that stacks on the tank. Heroic: Stay for Supper, holds somebody
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The One Who Says Ah")
class SaysAh(Patterned):
    KIT = (0.64, 0.8)
    MECHS = [M("row", "Breathes Out", every=(5, 4), first=3, turns=2, power=(0.38, 1.1), school="fire"),
             M("slow", "Shouts You Down", at="healer", every=(7, 6), first=2, power=(28, 45), turns=(3, 4), dispel="magic", school="holy"),
             M("cast", "The First Sound That There Was", heroic=True, every=(0, 6), first=4, window=2, power=(0, 0.9), school="holy", punish=(0, 9))]


@boss("The One Who Says Um")
class SaysUm(Patterned):
    KIT = (0.72, 0.86)
    MECHS = [M("soak", "Breathes In", every=(6, 5), first=3, turns=2, power=(0.6, 1.6), school="frost"),
             M("remove", "Shuts You Up in His Hand", every=(7, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="physical"),
             M("wall", "Not One Word", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("Everything They Were Carrying")
class EverythingTheyCarried(Patterned):
    KIT = (1.1, 1.35)
    PHASES = (0.45,)
    PHASE_LINES = ("A knot goes, somewhere at the back. It tries to hold itself together with both arms.",)
    MECHS = [M("stack", "Gives You Something to Hold", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.1, 0.22), dispel="curse", school="shadow", answer="dispel it (curse)"),
             M("blow", "Sits Down on You", at="tank", every=(6, 5), first=4, turns=2, power=(0.85, 2.0), spill=(0.2, 0.4)),
             M("summon", "It All Comes Undone", phase=2, every=(8, 7), first=1, creature="Bundle That Nobody Wanted", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Heavier Every Time", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("The Bell Nobody's Rung")
class BellNobodysRung(Patterned):
    KIT = (0.76, 0.78)
    MECHS = [M("soak", "Swings the Once", every=(7, 6), first=4, turns=2, power=(0.62, 1.7), school="nature"),
             M("cast", "Starts to Hum", every=(6, 5), first=2, window=2, power=(0.24, 0.8), school="nature", punish=(3, 9)),
             M("remove", "The Hands Underneath", every=(8, 7), first=6, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="shadow"),
             M("absorb", "Nobody Heard It", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="nature")]


@boss("Everybody's Staff")
class EverybodysStaff(Patterned):
    KIT = (0.84, 1.1)
    PHASES = (0.6, 0.3)
    PHASE_LINES = ("Every staff in the hall knocks on the floor, once. There's somebody standing next to each of them.", "\"NOT YET,\" says all of it. It's put itself between you and the door. \"IF YOU GO, THEN IT'S FINISHED.\"")
    MECHS = [M("row", "Eighty-Eight Knocks", every=(5, 4), first=3, turns=2, power=(0.4, 1.2), school="holy"),
             M("cast", "One Step Closer", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("summon", "They're Still Walking", phase=2, every=(8, 7), first=1, creature="Walker Who Nearly Got There", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "It Won't Let You Leave", phase=3, per=(3, 5), cap=(4, 5)),
             M("doom", "Your Name's on One of Them", heroic=True, every=(0, 7), first=4, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("The Landlady, Who'd Rather You Stayed")
class TheLandlady(Patterned):
    KIT = (0.74, 0.74)
    PHASES = (0.5,)
    PHASE_LINES = ("\"You've not even unpacked,\" says the Landlady. Her face comes right down the length of the corridor to say it, and the rest of her's still sitting by the kettle.",)
    MECHS = [M("doom", "Another Cup", every=(7, 6), first=3, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="poison", school="nature"),
             M("remove", "All the Way Round You", every=(8, 6), first=5, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.4), school="physical"),
             M("slow", "There's No Hurry", at="healer", every=(7, 5), first=2, power=(35, 50), turns=(3, 4), dispel="magic", school="shadow"),
             M("ramp", "She's Stopped Being Polite", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Carp That Got Up the Falls")
class TheCarp(Patterned):
    KIT = (0.7, 0.82)
    MECHS = [M("blow", "All the Way Up", at="tank", every=(6, 5), first=4, turns=2, power=(0.8, 1.9), spill=(0.2, 0.4), school="frost"),
             M("soak", "Round and Round and Down", every=(7, 6), first=3, turns=2, power=(0.6, 1.6), school="frost"),
             M("ramp", "Halfway to a Dragon", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("The Old Woman With the Good Knife")
class TheOldWoman(Patterned):
    KIT = (0.88, 1.0)
    MECHS = [M("cast", "Puts an Edge on It", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="physical", punish=(3, 9)),
             M("stack", "Off the Bone", at="tank", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.09, 0.16), school="physical"),
             M("remove", "Stay for Supper", heroic=True, every=(0, 6), first=4, turns=(0, 3), free=(0, 0.09), dot=(0, 0.38), school="physical")]
