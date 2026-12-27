"""
The Bone Country's fights (tools/bone_country_data.py, docs/bone_country_brief.md): the Long Bone (49-50), the Ear (47-48) and the Knuckle (48-49).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Splint Number Nine               Tightens, holds somebody; Three Straps and a Buckle, armor until it's worn down. Heroic: Pulls It Straight, a warned blow
  The Red, Coming Back             Gets Into the Cut, spreads (dispel the disease); Another Pint, two more of it; below 40% it's warmer and warmer. Heroic: Rush, a row
  What Knits at Night              Casts On, takes somebody out (break them free); Needles, stacks on the tank; Heroic: Purl, a cast (interrupt it)
  Doctor Achterberg, Who Set the Leg   This Will Sting, a blow; Something to Help You Sleep, takes somebody's turn; below 50% he calls the ward. Heroic: Second Opinion, a doom (dispel the magic)
  What's Making Him Better         It's Got to Hurt First, everybody braces; Grows a Bit More, louder each time; below 60% the floor comes up; below 25% it can nearly stand. Heroic: Itches, spreads
  The Ache (heroic)                It's Going to Rain, a row; Old Weather, a doom (dispel the curse); Stiffens Up, slows; below 50% it won't let go
  The Earwig, Fully Grown          Goes In One Side, a warned blow; Out the Other, stacks at the back. Heroic: Whispers, a doom (dispel the curse)
  What Cracks the Knuckles         Crack, everybody braces; Makes a Fist, holds somebody. Heroic: And the Other Hand, a warned blow
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Splint Number Nine")
class SplintNumberNine(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("hold", "Tightens", every=(6, 5), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("soak", "Comes Down on You Both", every=(7, 6), first=5, turns=2, power=(0.6, 1.6)),
             M("blow", "Pulls It Straight", heroic=True, at="tank", every=(0, 5), first=2, turns=2, power=(0, 2.0), spill=(0, 0.4))]


@boss("The Red, Coming Back")
class TheRed(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("It's got a good deal warmer in here. All of the small red arches have started to fill up, one after another, from the bottom.",)
    MECHS = [M("spread", "Gets Into the Cut", every=(5, 4), first=2, power=(0.05, 0.12), dispel="disease", school="nature"), M("summon", "Another Pint", every=(9, 8), first=4, creature="Red Coming Up Through the Floor", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Warmer", phase=2, per=(3, 5), cap=(5, 5)), M("row", "Rush", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.1), school="nature")]


@boss("What Knits at Night")
class WhatKnits(Patterned):
    KIT = (0.84, 0.94)
    MECHS = [M("remove", "Casts On", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("stack", "Needles", at="tank", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="poison"),
             M("cast", "Purl", heroic=True, every=(0, 5), first=4, window=2, power=(0, 0.9), school="nature", punish=(0, 9))]


@boss("Doctor Achterberg, Who Set the Leg")
class DoctorAchterberg(Patterned):
    KIT = (0.85, 0.98)
    PHASES = (0.5,)
    PHASE_LINES = ("The Doctor wipes his glasses, and he puts them back on. \"Nurse,\" he says, over his shoulder. \"I'm going to need some more hands in here.\"",)
    MECHS = [M("blow", "This Will Sting", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("steal", "Something to Help You Sleep", every=(8, 7), first=4, turns=2), M("summon", "Rings for the Ward", phase=2, every=(9, 8), first=1, creature="Orderly in a Red Apron", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "Second Opinion", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="holy")]


@boss("What's Making Him Better")
class WhatsMakingHimBetter(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The floor's gone up by about a foot. It's white, and it's wet, and it's still coming. A long way above you something as big as a hill moves by an inch.", "It's nearly got it. You can feel the whole leg take the weight, and hold it, and there's dust coming down, and there's a sort of a groan that goes on for miles.")
    MECHS = [M("soak", "It's Got to Hurt First", every=(6, 6), first=4, turns=2, power=(0.62, 1.6)), M("ramp", "Grows a Bit More", per=(2, 3), cap=(5, 6)), M("summon", "The Floor Comes Up", phase=2, every=(8, 7), first=1, creature="Red Coming Up Through the Floor", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("vuln", "Not Set Yet", phase=3, every=(4, 3), first=1, per=(0.06, 0.12), cap=(5, 4), power=(0.6, 1.2), spill=(0.3, 0.5), punish=(4, 9)), M("spread", "Itches", heroic=True, every=(0, 5), first=2, power=(0, 0.12), dispel="disease", school="nature")]


@boss("The Ache")
class TheAche(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It's got its hand flat against the wall, and it's leaning on it, the way that you would on a bad night. It isn't angry with you. It's only that it's been three thousand years.",)
    MECHS = [M("row", "It's Going to Rain", every=(5, 4), first=3, turns=2, power=(0.42, 1.1), school="frost"), M("doom", "Old Weather", every=(8, 6), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="shadow"), M("slow", "Stiffens Up", at="healer", every=(8, 6), first=2, power=(20, 45), turns=(3, 4), dispel="magic", school="frost"),
             M("ramp", "Won't Let Go", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Earwig, Fully Grown")
class TheEarwig(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Goes In One Side", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("stack", "Out the Other", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.16), dispel="poison"),
             M("doom", "Whispers", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("What Cracks the Knuckles")
class WhatCracks(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("soak", "Crack", every=(6, 6), first=3, turns=2, power=(0.6, 1.6)), M("hold", "Makes a Fist", every=(7, 6), first=5, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "And the Other Hand", heroic=True, at="tank", every=(0, 5), first=2, turns=2, power=(0, 2.0), spill=(0, 0.4))]
