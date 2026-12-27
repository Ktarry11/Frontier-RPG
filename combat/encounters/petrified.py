"""
The Petrified Sea's fights (tools/petrified_data.py, docs/petrified_sea_brief.md): Full Fathom Five (53-54), the Air Pocket (53) and the Swim-Through (53).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Grouper in the Shaft       Opens Its Mouth, takes somebody out (break them free); Turns Round, a row. Heroic: Swallows the Lamp, slows the healer
  Ganger Holt Slade              Lights the Fuse, a cast (interrupt it); Get Back to Work, calls hands (kill them); Slab on a Hook, a warned blow. Heroic: Docks Your Pay, a doom (dispel the curse)
  Ninety-One Needles             Lets Them All Go, everybody braces; One in Each of You, stacks on the back (dispel the poison). Heroic: Curls Up, a wall (stop hitting it)
  The Anchor Nobody Weighed      Lets Out Chain, holds somebody; Drops, a warned blow; It Gets Heavier. Heroic: Drags, a row
  The Last Wet Fathom            Comes Up the Walls, everybody braces; Gets Into Everything, spreads (dispel the magic); below 65% it calls the soft ones; below 30% it's running out. Heroic: Undertow, a healing absorb
  The Light at the Bottom (heroic)  Come and See, takes somebody's turn; Goes Out, a cast; below 50% it's all teeth
  What's Been Breathing In Here  Breathes In, holds somebody; Breathes Out, a row. Heroic: Pops Your Ears, slows the healer
  The Moon That Swam In          Trails Over You, stacks (dispel the poison); Folds You Up, takes somebody out. Heroic: Full, everybody braces
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Grouper in the Shaft")
class TheGrouper(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Opens Its Mouth", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("row", "Turns Round in the Shaft", every=(5, 4), first=2, turns=2, power=(0.42, 1.1)),
             M("slow", "Swallows the Lamp", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="curse", school="shadow")]


@boss("Ganger Holt Slade")
class GangerSlade(Patterned):
    KIT = (0.64, 0.92)
    PHASES = (0.5,)
    PHASE_LINES = ("\"That's coming out of somebody's wages,\" says Holt Slade, and he takes his coat off and hangs it on a hook. \"You lot! Never mind the pump!\"",)
    MECHS = [M("cast", "Lights the Fuse", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="fire", punish=(3, 9)), M("blow", "Slab on a Hook", at="tank", every=(6, 5), first=4, turns=2, power=(0.85, 1.9), spill=(0.2, 0.4)),
             M("summon", "Get Back to Work", phase=2, every=(8, 7), first=1, creature="Shaft Hand", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("doom", "Docks Your Pay", heroic=True, every=(0, 8), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("Ninety-One Needles")
class NinetyOneNeedles(Patterned):
    KIT = (0.64, 0.92)
    MECHS = [M("soak", "Lets Them All Go", every=(6, 6), first=4, turns=2, power=(0.65, 1.65), school="nature"), M("stack", "One in Each of You", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.16), dispel="poison", school="nature"),
             M("wall", "Curls Up", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.28))]


@boss("The Anchor Nobody Weighed")
class TheAnchor(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("hold", "Lets Out Chain", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "Lets Go All at Once", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("ramp", "Heavier by the Minute", per=(3, 4), cap=(5, 6)),
             M("row", "Drags", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 1.1))]


@boss("The Last Wet Fathom")
class TheLastWetFathom(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It goes back up the walls, and it takes all the small soft things with it, and it holds them behind it. You can see them looking out. It thinks that you've come with the pump.",
                   "There isn't much of it left. It's about up to your knees. It comes at you anyway, all of it at once, and it's making a noise like a shell does when you put your ear to it.")
    MECHS = [M("soak", "Comes Down the Walls", every=(6, 6), first=4, turns=2, power=(0.62, 1.6), school="frost"), M("spread", "Gets Into Everything", every=(5, 4), first=2, power=(0.05, 0.12), dispel="magic", school="frost"),
             M("summon", "The Soft Ones Come Out", phase=2, every=(8, 7), first=1, creature="Trench Hag, Still Soft", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("ramp", "Every Drop", phase=3, per=(4, 5), cap=(4, 5)),
             M("absorb", "Undertow", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="frost")]


@boss("The Light at the Bottom")
class TheLightAtTheBottom(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("The light goes out. It comes on again a good deal closer, and you can see what it's been hanging in front of.",)
    MECHS = [M("steal", "Come and See", every=(7, 6), first=2, turns=2), M("cast", "Goes Out", every=(6, 5), first=3, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)), M("row", "Rows and Rows of Them", every=(6, 5), first=5, turns=2, power=(0.5, 1.1)),
             M("ramp", "It's All Teeth", phase=2, per=(4, 5), cap=(5, 5))]


@boss("What's Been Breathing In Here")
class WhatsBeenBreathing(Patterned):
    KIT = (0.88, 1.0)
    MECHS = [M("hold", "Breathes In", every=(7, 6), first=4, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="frost"), M("row", "Breathes Out", every=(5, 4), first=3, turns=2, power=(0.42, 1.1), school="frost"),
             M("slow", "Pops Your Ears", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="magic", school="arcane")]


@boss("The Moon That Swam In")
class TheMoonThatSwamIn(Patterned):
    KIT = (0.85, 0.96)
    MECHS = [M("stack", "Trails Over You", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.16), dispel="poison", school="nature"), M("remove", "Folds You Up", every=(7, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="nature"),
             M("soak", "Full", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="arcane")]
