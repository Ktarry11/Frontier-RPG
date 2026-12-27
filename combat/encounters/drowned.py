"""
The Drowned Cathedral's fights (tools/drowned_data.py, docs/drowned_cathedral_brief.md): Evensong (58-59), the Attic (57) and the Font (58).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Ringer Who Can't Let Go      Swings the Great Bell, everybody braces; Up With the Rope, takes somebody out (break them free). Heroic: Still in Your Teeth, slows the healer
  The Choir, All Breathing In      The Long Note, a cast (interrupt it); Descant, spreads (dispel the magic); below 50% more of them stand up. Heroic: Amen, a row
  The Organ With the River in It   All the Stops Out, a row; Low Pipe, stacks on the tank; Heroic: Fills Up, a healing absorb
  The Sexton Who Dug Up            Spade, Flat, a warned blow; Measures You, a doom (dispel the curse); Heroic: Fills It In, holds somebody
  The Bishop Who's Building a Stair  Drops a Course, everybody braces; Higher, louder each time; below 65% he calls the masons; below 30% he can see the light. Heroic: Reads You the Lesson, a cast
  Whoever's Been Answering (heroic) Yours Sincerely, a doom (dispel the magic); Come to the Window, takes somebody's turn; Pulls the Bucket Down, takes somebody out; below 50% it's stopped pretending
  Somebody's Best Hat              Pins, stacks (dispel the poison); Tries You On, takes somebody's turn. Heroic: Wants to Go Out, faster each time
  The Pike Who's Had Every Wish    Takes the Coin Back, a warned blow; Be Careful What You Ask For, a doom (dispel the curse). Heroic: All of Them at Once, everybody braces
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Ringer Who Can't Let Go")
class TheRinger(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("soak", "Swings the Great Bell", every=(6, 6), first=4, turns=2, power=(0.65, 1.65)), M("remove", "Up With the Rope", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)),
             M("slow", "Still in Your Teeth", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]


@boss("The Choir, All Breathing In")
class TheChoir(Patterned):
    KIT = (0.82, 0.92)
    PHASES = (0.5,)
    PHASE_LINES = ("They've all turned the page. You can hear it, it's forty pages at once. The back row gets to its feet.",)
    MECHS = [M("cast", "The Long Note", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="holy", punish=(3, 9)), M("spread", "Descant", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="holy"),
             M("summon", "The Back Row Stands Up", phase=2, every=(8, 7), first=1, creature="Chorister, Holding the Note", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("row", "Amen", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.1), school="holy")]


@boss("The Organ With the River in It")
class TheOrgan(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("row", "All the Stops Out", every=(5, 4), first=3, turns=2, power=(0.42, 1.1), school="frost"), M("stack", "Low Pipe", at="tank", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="frost"),
             M("absorb", "Fills Up", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="frost")]


@boss("The Sexton Who Dug Up")
class TheSexton(Patterned):
    KIT = (0.84, 0.95)
    MECHS = [M("blow", "Spade, Flat", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("doom", "Measures You", every=(8, 7), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="shadow"),
             M("hold", "Fills It In", heroic=True, every=(0, 7), first=5, count=(1, 1), turns=(0, 2), power=(0, 0.3))]


@boss("The Bishop Who's Building a Stair")
class TheBishop(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"One more course,\" says the Bishop. He says it very gently, the way that you would to a horse. Behind him they've all put their hymn books down, and they've picked up their trowels.",
                   "He's got one foot on the top step. The light's on his face. It's only the evening, coming down through sixty feet of water, but he's looking up at it, and he's crying, and he isn't going to let you spoil it.")
    MECHS = [M("soak", "Drops a Course", every=(6, 6), first=4, turns=2, power=(0.62, 1.6)), M("ramp", "Higher", per=(2, 3), cap=(5, 6)), M("summon", "The Masons Leave Their Places", phase=2, every=(8, 7), first=1, creature="Mason on the Bishop's Stair", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("vuln", "He Can See the Light", phase=3, every=(4, 3), first=1, per=(0.06, 0.12), cap=(5, 4), power=(0.6, 1.2), spill=(0.3, 0.5), punish=(4, 9)), M("cast", "Reads You the Lesson", heroic=True, every=(0, 6), first=3, window=2, power=(0, 0.9), school="holy", punish=(0, 9))]


@boss("Whoever's Been Answering")
class WhoeversBeenAnswering(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It had been doing somebody's voice. It stops. There's only a sort of a wet breathing now, and all of the letters that anybody ever sent down here come out from underneath it, in a heap.",)
    MECHS = [M("doom", "Yours Sincerely", every=(7, 6), first=2, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane"), M("steal", "Come to the Window", every=(8, 7), first=4, turns=2), M("remove", "Pulls the Bucket Down", every=(8, 6), first=5, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="frost"),
             M("ramp", "Stopped Pretending", phase=2, per=(4, 5), cap=(5, 5))]


@boss("Somebody's Best Hat")
class SomebodysBestHat(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("stack", "Pins", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.16), dispel="poison"), M("steal", "Tries You On", every=(7, 6), first=4, turns=2), M("ramp", "Wants to Go Out", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("The Pike Who's Had Every Wish")
class ThePike(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Takes the Coin Back", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("doom", "Be Careful What You Ask For", every=(8, 7), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="arcane"),
             M("soak", "All of Them at Once", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="arcane")]
