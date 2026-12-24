"""
The Quiet Kingdom's fights (tools/quiet_kingdom_data.py, docs/quiet_kingdom_brief.md): the King's Second Funeral (14-17) and the Landlord in the Paupers' Vault. Under 20 a boss
has one mechanic on normal and no phases; the last one gets a small late twist. Heroic keeps it, harder, and adds a new one.

  The Herald of Nobody in Particular  Sit Down: somebody has to (dispel the magic). Heroic: Pray Silence, a cast (interrupt it)
  Mother Suet, Who Does the Ham       It's Turned: the ham gets up (kill it). Heroic: Food Poisoning, stacks on the tank (cure the poison)
  Old Bell-Rope                       One for Every Year: a row (brace). Heroic: Deafened slows the healer (curse)
  The Weeping Committee               Set Each Other Off: jumps from one to the next (dispel the magic). Heroic: Good Cry, a healing absorb (heal them free)
  The Stand-In                      The Real Sword: a warned blow on the tank (brace). Below 35%, he forgets his lines. Heroic: Front Row (kill them), That's My Line sends spells back (hold them)
  The First Funeral (heroic)          Everybody Kneels (all brace); Nine People Came, a doom (curse); Under the Lid (burst them free)
  The Landlord of the Cheap Seats     Takes It Out of You: whoever's lowest pays (heal through it). Heroic: Double Rent, stacks on the back row (dispel the magic)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Herald of Nobody in Particular")
class HeraldOfNobody(Patterned):
    MECHS = [M("hold", "Sit Down", every=(6, 4), first=3, count=(1, 1), turns=(1, 1)),
             M("cast", "Pray Silence", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 1.0), school="arcane")]


@boss("Mother Suet, Who Does the Ham")
class MotherSuet(Patterned):
    MECHS = [M("summon", "It's Turned", every=(6, 5), first=2, creature="Cold Cut", count=(2, 3), hp=(0.06, 0.05), damage=(0.4, 0.5)),
             M("stack", "Food Poisoning", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5), lasts=(8, 8), power=(0.0, 0.22), dispel="poison", school="nature", answer="cure the poison")]


@boss("Old Bell-Rope")
class OldBellRope(Patterned):
    NORMAL = {"kit_damage": 0.9}
    HEROIC = {}
    MECHS = [M("row", "One for Every Year", every=(5, 4), first=2, turns=2, power=(0.24, 1.2), school="arcane"),
             M("slow", "Deafened", heroic=True, at="healer", every=(0, 4), first=3, power=(0, 50), turns=(0, 4), dispel="curse", school="shadow")]


@boss("The Weeping Committee")
class WeepingCommittee(Patterned):
    MECHS = [M("spread", "Set Each Other Off", every=(4, 3), first=2, power=(0.12, 0.45), dispel="magic", school="frost"),
             M("absorb", "Good Cry", heroic=True, every=(0, 6), first=4, fill=(0, 0.28), turns=(4, 4), burst=(0, 0.6), school="frost")]


@boss("The Stand-In")
class TheUnderstudy(Patterned):
    PHASES = (0.35,)
    PHASE_LINES = ("\"To be... no. Alas, poor... no. Line!\" Nobody gives him the line, and he puts the wooden sword down.",)
    MECHS = [M("blow", "The Real Sword", at="tank", every=(5, 4), first=3, turns=2, power=(0.7, 2.3), spill=(0, 0.4)),
             M("ramp", "Making It Up", phase=2, per=(4, 9), cap=(5, 6)),
             M("summon", "Front Row", heroic=True, every=(0, 6), first=2, creature="Gentleman in the Front Row", count=(0, 2), hp=(0.0, 0.05), damage=(0.0, 0.6)),
             M("reflect", "That's My Line", heroic=True, every=(0, 6), first=5, turns=(2, 2), power=(0.0, 0.8))]


@boss("The First Funeral")
class TheFirstFuneral(Patterned):
    MECHS = [M("soak", "Everybody Kneels", every=(7, 6), first=3, turns=2, power=(1.4, 2.5), school="shadow"),
             M("doom", "Nine People Came", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5), dispel="curse", school="shadow"),
             M("remove", "Under the Lid", every=(6, 6), first=5, turns=(3, 3), free=(0.08, 0.1), dot=(0.4, 0.6), school="physical")]


@boss("The Landlord of the Cheap Seats")
class TheLandlord(Patterned):
    MECHS = [M("drain", "Takes It Out of You", at="lowest", every=(4, 3), first=2, power=(0.22, 0.8), school="physical"),
             M("stack", "Double Rent", heroic=True, at="back", every=(0, 3), first=3, cap=(0, 4), lasts=(8, 8), power=(0.0, 0.2), dispel="magic", school="shadow", answer="dispel it (magic)")]
