"""
The Snow Globe's bosses: the Cat, Asleep (9-11), the Walnut (8) and the Cracker (10) (docs/snow_globe_brief.md, Christmas Day 2026). Under level 20, so each has one thing to deal with on normal, and the
last of them has a small twist near the end.

(ordinary, heroic) pairs. What each asks of a group:
  The Flea              Comes Down Hard, a blow for the tank (defend). Heroic: Itchy, stacks on the back row (dispel the disease)
  The Bell              Rings and Rings, a row (brace). Heroic: Wakes Her Up, all brace
  The Burr              Hooked, somebody's held (burst them free); below 35% it digs in. Heroic: Grows Over You, a healing absorb
  The Mouse             (heroic only) Gets Away With You, a soak (share it); Isn't Where You Hit It, spells come back (hold them); Turns Round, a blow
  The Nutcracker        Clack, Clack, a blow for the tank. Heroic: Salutes, a wall (stop hitting so hard)
  The Joke              Tells It Again, a row (brace). Heroic: You Had to Be There, a doom (curse)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Flea Who Runs the Place")
class FleaLandlord(Patterned):
    KIT = (1.0, 1.2)
    MECHS = [M("blow", "Comes Down Hard", at="tank", every=(6, 4), first=3, turns=2, power=(0.6, 2.3), spill=(0, 0.4)),
             M("stack", "Itchy All Over", heroic=True, at="back", every=(0, 4), first=2, cap=(0, 3), lasts=(8, 8), power=(0, 0.15), dispel="disease", school="nature", answer="dispel it (disease)")]


@boss("The Bell She Lost")
class LostBell(Patterned):
    KIT = (1.0, 1.2)
    MECHS = [M("row", "Rings and Rings", every=(6, 4), first=3, turns=2, power=(0.35, 1.2), school="physical"),
             M("soak", "Wakes Her Up", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.7), school="physical")]


@boss("The Burr She Can't Reach")
class Burr(Patterned):
    KIT = (1.0, 1.25)
    PHASES = (0.35,)
    PHASE_LINES = ("Everything goes quiet. She's stopped purring. It's dug in, and she's felt it, and one ear's gone round.",)
    MECHS = [M("remove", "Hooked", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.1), dot=(0.1, 0.45), school="nature"),
             M("ramp", "Digs In", phase=2, per=(3, 7), cap=(4, 6)),
             M("absorb", "Grows Right Over You", heroic=True, every=(0, 6), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.5), school="nature")]


@boss("The Mouse She Dreams About")
class DreamMouse(Patterned):
    KIT = (0.9, 1.15)
    MECHS = [M("soak", "Gets Away With You", every=(6, 5), first=2, turns=2, power=(1.0, 1.7), school="shadow"),
             M("reflect", "Isn't Where You Hit It", every=(7, 6), first=4, turns=2, power=(0.2, 0.4)),
             M("blow", "Turns Round", at="tank", every=(7, 6), first=5, turns=2, power=(1.4, 2.2), spill=(0.3, 0.45))]


@boss("The Nutcracker, Off Duty")
class Nutcracker(Patterned):
    KIT = (1.0, 1.2)
    MECHS = [M("blow", "Clack, Clack", at="tank", every=(6, 4), first=3, turns=2, power=(0.6, 2.3), spill=(0, 0.4)),
             M("wall", "Stands to Attention", heroic=True, every=(0, 6), first=4, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The Joke That Nobody Got")
class NobodyGotIt(Patterned):
    KIT = (1.0, 1.2)
    MECHS = [M("row", "Tells It to the Whole Room", every=(6, 4), first=3, turns=2, power=(0.35, 1.2), school="physical"),
             M("doom", "You Had to Be There", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]
