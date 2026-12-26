"""
The fights on Asher's road (tools/build_asher_road.py): one at the end of each meeting. He's in the party for all of them, and he hits hard, so they
stand up to a good deal. One thing to deal with at fifteen, and two or three after that.

  Gorrakh          Takes What It Was Promised, a warned blow on the tank (brace)
  Velkoris         Makes You an Offer, a cast (interrupt it); Your Name at the Bottom, a doom (dispel the magic)
  Questioner Tull  Asks You Nicely, a cast (interrupt it)
  Captain Frey     Clears the Road, a row (brace)
  Zanjali          Carried Up, holds somebody (burst them free); Bled for the Bowl, a doom (dispel the curse); the Long Pour, a cast (interrupt it)
  Azgoroth         The Edge Goes, all brace; Notices You, a warned blow on the tank (brace); below 40% he sends for the ones who are still down there (kill them)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Gorrakh, Who Was Promised")
class Gorrakh(Patterned):
    KIT = (0.9, 0.9)
    MECHS = [M("blow", "Takes What It Was Promised", at="tank", every=(4, 4), first=2, turns=2, power=(0.7, 1.2))]


@boss("Velkoris the Buyer")
class Velkoris(Patterned):
    KIT = (0.55, 0.55)
    MECHS = [M("cast", "Makes You an Offer", every=(5, 4), first=2, window=2, power=(0.2, 0.5), school="shadow"),
             M("doom", "Your Name at the Bottom", every=(7, 6), first=4, turns=(3, 3), power=(0.32, 0.7), spill=(0.1, 0.3), dispel="magic", school="shadow")]


@boss("Questioner Tull")
class QuestionerTull(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("cast", "Asks You Nicely", every=(5, 5), first=2, window=2, power=(0.35, 0.7), school="holy")]


@boss("Captain Aldous Frey")
class CaptainFrey(Patterned):
    KIT = (0.85, 0.85)
    MECHS = [M("row", "Clears the Road", every=(6, 5), first=4, turns=2, power=(0.7, 1.2), school="physical")]


@boss("Zanjali, Who Holds the Bowl")
class Zanjali(Patterned):
    KIT = (0.78, 0.78)
    MECHS = [M("remove", "Carried Up", every=(9, 7), first=3, turns=(3, 3), free=(0.05, 0.08), dot=(0.1, 0.25), school="physical"),
             M("doom", "Bled for the Bowl", every=(8, 6), first=5, turns=(3, 3), power=(0.35, 0.7), spill=(0.1, 0.3), dispel="curse", school="shadow"),
             M("cast", "The Long Pour", every=(6, 5), first=2, window=2, power=(0.24, 0.6), school="shadow")]


@boss("Azgoroth of the Crater")
class Azgoroth(Patterned):
    KIT = (0.8, 0.8)
    PHASES = (0.4,)
    PHASE_LINES = ("He looks back over his shoulder, down the hole, and he shouts something. There's an answer.",)
    MECHS = [M("soak", "The Edge Goes", every=(6, 5), first=2, turns=2, power=(0.9, 1.7), school="fire"),
             M("blow", "Notices You", at="tank", every=(5, 4), first=4, turns=2, power=(0.95, 1.8), spill=(0.2, 0.4)),
             M("summon", "Sends for the Rest", phase=2, every=(8, 6), first=1, creature="Felbrand Felguard", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.55))]
