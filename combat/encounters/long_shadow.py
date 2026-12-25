"""
The Long Shadow's bosses: the Drover's Boot (29-31), the Dropped Crook and the Cowbell (docs/long_shadow_brief.md, 25 Dec 2026).

(ordinary, heroic) pairs. What each asks of a group:
  Cobb                  Nails You Down, a blow for the tank (defend); Blacking, a slow on the healer (dispel the magic). Heroic: One More Pair of Hands, kobolds
  The Stone From His Boot Rolls Underfoot, a row (brace); Rubbed Raw, stacks on the back row (dispel the poison). Heroic: Won't Budge, a wall
  The Tongue            And Another Thing Entirely, a cast (interrupt it); Talked to a Standstill, somebody's held (burst them free). Heroic: Puts Words in Your Mouth, steals a buff
  The Long Shadow       One Hand Comes Down, a soak (share it); Stands on Yours, somebody's held by their own shadow (burst them free); below 45% scraps of shadow (kill them) and it's
                        nearly on its feet. Heroic: Out Like a Light, a curse that goes off (dispel it)
  The Road              (heroic only) Nine Hundred Miles, a blow; Footsore, stacks on the back row (dispel the disease); Round the Next Bend, a row
  The Wolf              Off Over the Hill, a blow for the tank; Nips at Your Heels, stacks on the back row (dispel the poison)
  The Bellwether        Everybody Follow Me, a row (brace); Strays, sheep (kill them). Heroic: Keep Going, it hits harder the longer it goes on
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Cobb, Who's Mending the Harness")
class Cobb(Patterned):
    KIT = (1.0, 1.2)
    MECHS = [M("blow", "Nails You Down", at="tank", every=(5, 4), first=3, turns=2, power=(0.8, 2.2), spill=(0.2, 0.45)),
             M("slow", "Blacking", at="healer", every=(6, 5), first=2, power=(30, 50), turns=(3, 4), dispel="magic", school="shadow"),
             M("summon", "One More Pair of Hands", heroic=True, every=(0, 7), first=4, creature="Kobold With a Tack", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("The Stone From His Boot")
class StoneInTheShoe(Patterned):
    KIT = (0.9, 0.95)
    MECHS = [M("row", "Rolls Underfoot", every=(5, 4), first=2, turns=2, power=(0.36, 1.1), school="physical"),
             M("stack", "Rubbed Raw", at="back", every=(5, 4), first=3, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.15), dispel="poison", school="nature", answer="dispel it (poison)"),
             M("wall", "Won't Budge", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The Echo, Which Won't Stop")
class Tongue(Patterned):
    KIT = (0.9, 0.95)
    MECHS = [M("cast", "And Another Thing Entirely", every=(6, 4), first=2, window=2, power=(0.24, 0.85), school="shadow", punish=(2, 9)),
             M("remove", "Talked to a Standstill", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.16, 0.42), school="shadow"),
             M("steal", "Puts Words in Your Mouth", heroic=True, every=(0, 6), first=5, turns=(0, 2), punish=(0, 8))]


@boss("The Long Shadow, Getting Up")
class LongShadow(Patterned):
    KIT = (1.0, 1.05)
    PHASES = (0.45,)
    PHASE_LINES = ("It's got one knee under it. It looks over your heads and down the road, and it puts up a hand to keep the sun out of its eyes. It hasn't got any eyes.",)
    MECHS = [M("soak", "One Hand Comes Down", every=(6, 5), first=3, turns=2, power=(0.65, 1.9), school="shadow"),
             M("remove", "Stands on Yours", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.16, 0.42), school="shadow"),
             M("summon", "Comes Away in Pieces", phase=2, every=(8, 7), first=1, creature="Scrap of Shadow", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Nearly on Its Feet", phase=2, per=(2, 6), cap=(4, 6)),
             M("doom", "Out Like a Light", heroic=True, every=(0, 6), first=5, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("The Road, Which Goes On")
class Road(Patterned):
    KIT = (0.9, 0.9)
    MECHS = [M("blow", "Nine Hundred Miles", at="tank", every=(5, 4), first=3, turns=2, power=(1.5, 2.2), spill=(0.3, 0.45)),
             M("stack", "Footsore", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="disease", school="nature", answer="dispel it (disease)"),
             M("row", "Round the Next Bend", every=(7, 6), first=5, turns=2, power=(0.7, 1.1), school="nature")]


@boss("The Wolf He Never Caught")
class WolfNeverCaught(Patterned):
    KIT = (1.15, 1.25)
    MECHS = [M("blow", "Off Over the Hill", at="tank", every=(5, 4), first=3, turns=2, power=(0.75, 2.2), spill=(0.15, 0.4)),
             M("stack", "Nips at Your Heels", at="back", every=(5, 4), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.15), dispel="poison", school="nature", answer="dispel it (poison)")]


@boss("The Bellwether")
class Bellwether(Patterned):
    KIT = (1.0, 1.25)
    MECHS = [M("row", "Everybody Follow Me", every=(5, 4), first=2, turns=2, power=(0.36, 1.1), school="physical"),
             M("summon", "Strays", every=(8, 7), first=4, creature="Straggler", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("timer", "Keep Going", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]
