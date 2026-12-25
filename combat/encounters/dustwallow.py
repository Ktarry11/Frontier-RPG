"""
Dustwallow's fights (tools/dustwallow_data.py, docs/dustwallow_brief.md): the Foundations' three floors (41-45), Grandmother Sedge (40) and the Broody One (44). From 40 up a boss has
several mechanics on normal; heroic keeps them, harder, and adds one.

  Cooper Hask             Mind Your Toes, a barrel down the row (brace); Tapped, wine all over the back row (dispel the magic). Heroic: One for the Road, he drinks and heals (interrupt)
  Madam Speaker           Point of Order, a cast (interrupt it); Struck Off, slows the healer (curse); Division, the room turns on you and she calls her seconders. Heroic: The Ayes Have It, a doom (curse)
  Good Dog                Fetch, pins somebody (burst them free); Worry, bleeds the tank in stacks (heal through, cover them); below 40% Let Off the Lead, faster every turn. Heroic: Howl brings hounds
  Prisoner Eleven         Off Its Hinges, a warned blow on the tank (brace); Riot, all brace; Gets the Keys, takes a next turn. Heroic: Nothing to Lose (a race)
  What Came Up the Chain  Dragged Under, holds somebody (burst them free); Ink, stacks on the back row (cure the poison); Tide, a row (brace). Heroic: More Arms (kill them)
  The Harbormaster        Overdue, a warned blow (brace); Cold Harbor, slows the healer (dispel the magic); Papers, a cast (interrupt); below 45% the stevedores come up (kill them) and the lamp's going out (a race). Heroic: Lost at Sea, a healing absorb
  The Bell (heroic)       Toll, all brace; Ringing, jumps from one to the next (dispel the magic); Six Bells, a doom (dispel the magic)
  Grandmother Sedge       Marinade, stacks on the back row (cure the poison); Into the Pot, holds somebody (burst them free). Heroic: Recipe, a cast (interrupt it)
  The Broody One          Hot Floor, a row (brace); Singed, jumps (dispel the magic); below 40% the hatchlings wake (kill them). Heroic: Smoke, slows the healer
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Cooper Hask, Who Drinks With His Work")
class CooperHask(Patterned):
    MECHS = [M("row", "Mind Your Toes", every=(5, 4), first=2, turns=2, power=(0.6, 1.5), school="physical"),
             M("stack", "Tapped", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.09, 0.2), dispel="magic", school="nature", answer="dispel it (magic)"),
             M("cast", "One for the Road", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 0.8), school="nature", punish=(0, 10))]


@boss("Madam Speaker, Who Has the Floor")
class MadamSpeaker(Patterned):
    KIT = (0.84, 1.0)                    # magic goes through a tank's armour
    MECHS = [M("cast", "Point of Order", every=(5, 4), first=3, window=2, power=(0.45, 0.95), school="shadow", punish=(4, 10)),
             M("slow", "Struck Off", at="healer", every=(6, 4), first=4, power=(35, 50), turns=(3, 4), dispel="curse", school="shadow"),
             M("summon", "Division", every=(9, 8), first=6, creature="Seconder of Motions", count=(1, 2), hp=(0.05, 0.05), damage=(0.4, 0.55)),
             M("doom", "The Ayes Have It", heroic=True, every=(0, 6), first=5, turns=(3, 3), power=(0.0, 1.0), spill=(0.0, 0.5), dispel="curse", school="shadow", punish=(3, 10))]


@boss("Good Dog")
class GoodDog(Patterned):
    PHASES = (0.4,)
    PHASE_LINES = ("He stops, and he looks at the stool in the middle of the ring. There's nobody on it. He puts his ears back.",)
    MECHS = [M("remove", "Fetch", every=(7, 6), first=3, turns=(3, 3), free=(0.08, 0.1), dot=(0.3, 0.55), school="physical"),
             M("vuln", "Worry", every=(4, 3), first=2, per=(0.05, 0.12), cap=(4, 5), power=(0.6, 1.5), spill=(0.0, 0.4), punish=(5, 10)),
             M("ramp", "Let Off the Lead", phase=2, per=(6, 11), cap=(5, 6)),
             M("summon", "Howl", heroic=True, every=(0, 5), first=5, creature="Lock-Up Hound", count=(0, 2), hp=(0.05, 0.05), damage=(0.0, 0.55))]


@boss("Prisoner Eleven")
class PrisonerEleven(Patterned):
    MECHS = [M("blow", "Off Its Hinges", at="tank", every=(5, 4), first=3, turns=2, power=(1.0, 2.3), spill=(0.25, 0.45)),
             M("soak", "Riot", every=(7, 5), first=5, turns=2, power=(0.8, 2.0), school="physical"),
             M("steal", "Gets the Keys", every=(8, 6), first=4, turns=(1, 2), punish=(4, 8)),
             M("timer", "Nothing to Lose", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("What Came Up the Chain")
class UpTheChain(Patterned):
    KIT = (0.72, 0.58)                    # nature goes through a tank's armour
    MECHS = [M("remove", "Dragged Under", every=(7, 6), first=3, turns=(3, 3), free=(0.08, 0.1), dot=(0.2, 0.34), school="physical"),
             M("stack", "Ink", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.12), dispel="poison", school="nature", answer="cure it (poison)"),
             M("row", "Tide", every=(6, 5), first=5, turns=2, power=(0.5, 1.15), school="frost"),
             M("summon", "More Arms", heroic=True, every=(0, 7), first=6, creature="Bilge Lurker", count=(0, 2), hp=(0.05, 0.05), damage=(0.0, 0.55))]


@boss("The Harbormaster, Still Signing Them In")
class Harbormaster(Patterned):
    PHASES = (0.45,)
    PHASE_LINES = ("He looks at the clock. He dips his pen, and he writes, 'Nothing in.' The lamp on the desk goes down a little way by itself.",)
    MECHS = [M("blow", "Overdue", at="tank", every=(5, 4), first=3, turns=2, power=(1.0, 2.3), spill=(0.25, 0.45)),
             M("slow", "Cold Harbor", at="healer", every=(6, 4), first=2, power=(35, 50), turns=(3, 4), dispel="magic", school="frost"),
             M("cast", "Papers", every=(6, 5), first=4, window=2, power=(0.45, 0.95), school="frost", punish=(4, 10)),
             M("summon", "The Late Shift", phase=2, every=(8, 6), first=1, creature="Drowned Stevedore", count=(2, 2), hp=(0.05, 0.05), damage=(0.4, 0.6)),
             M("ramp", "The Lamp's Going Out", phase=2, per=(5, 8), cap=(5, 6)),
             M("absorb", "Lost at Sea", heroic=True, every=(0, 6), first=5, fill=(0, 0.28), turns=(4, 4), burst=(0, 0.6), school="frost")]


@boss("The Bell Under the Harbor")
class BellUnderTheHarbor(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("soak", "Toll", every=(6, 5), first=2, turns=2, power=(1.2, 1.75), school="arcane"),
             M("spread", "Ringing", every=(4, 3), first=3, power=(0.22, 0.36), dispel="magic", school="arcane"),
             M("doom", "Six Bells", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane")]


@boss("Grandmother Sedge")
class GrandmotherSedge(Patterned):
    MECHS = [M("stack", "Marinade", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.09, 0.2), dispel="poison", school="nature", answer="cure it (poison)"),
             M("remove", "Into the Pot", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.3, 0.5), school="nature"),
             M("cast", "Recipe", heroic=True, every=(0, 5), first=3, window=2, power=(0.0, 0.9), school="nature", punish=(0, 10))]


@boss("The Broody One")
class BroodyOne(Patterned):
    KIT = (0.95, 0.7)
    PHASES = (0.4,)
    PHASE_LINES = ("She sits down very hard on the middle of the nest. All around you, things have started to crack.",)
    MECHS = [M("row", "Hot Floor", every=(5, 4), first=2, turns=2, power=(0.55, 1.2), school="fire"),
             M("spread", "Singed", every=(5, 4), first=4, power=(0.2, 0.34), dispel="magic", school="fire"),
             M("summon", "They're Waking Up", phase=2, every=(7, 6), first=1, creature="Emberden Hatchling", count=(2, 3), hp=(0.04, 0.04), damage=(0.35, 0.5)),
             M("slow", "Smoke", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 50), turns=(0, 4), dispel="magic", school="fire")]
