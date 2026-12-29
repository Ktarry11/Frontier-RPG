"""
Kongsfall's fights (tools/kongsfall_data.py, docs/kongsfall_brief.md): the Long Audience (60), Under the Gold and the Cave With No Rock in It.
Step 4, so nobody gets to stand still. Several mechanics on normal; heroic keeps them, harder, and adds one.

  Ostiar of the Hundred Keys           Wrong Side of the Door, holds somebody; The Hundredth Key, a warned blow; The Court Is Closed, a cast (interrupt it). Heroic: Turns Every Lock, everybody braces
  Every Petition Ever Sent             Paper Blizzard, a row; Read Me, a doom (dispel); More in the Slot, adds. Heroic: Bound in Red Ribbon, a shell that bursts (break it)
  The Regent on Her Strings            Razor Sleeves, stacks on the tank (stop the bleed); Pull the Long String, a warned blow; below 50% she isn't being held up by anybody, builds. Heroic: Dance With Me, holds somebody
  Nimbara, Keeper of the Coats         five coats, so it's never the same storm: Shakes Out the Thunderhead, everybody braces; Hailstones, a row; Folded Fog, slows the healer (dispel). Heroic: Loose Weather, adds
  Prince Audric, Next in Line          By Royal Command, a cast (interrupt it); Scepter Blow, a warned blow; My Turn, everybody braces; below 65% rings for the staff, adds; below 30% he can hear his father behind the door, builds. Heroic: Heir's Displeasure, a doom (dispel)
  Astravane, Who Came to the Light     Heroic all through. Falling Star, a warned blow; Constellation, everybody braces; Comet Shower, a row; below 50% builds every turn
  Hollowshell, Who Wears a Crown       Pulls Into the Crown, a shell that bursts (break it); Crushing Audience, a warned blow. Heroic: Wakes the Grubs, adds
  Noctiluca, the Night That Swims      Curtain of Threads, holds somebody; Starless, everybody braces. Heroic: Long Sting, spreads (dispel)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Ostiar of the Hundred Keys")
class Ostiar(Patterned):
    KIT = (0.62, 0.94)
    MECHS = [M("hold", "Wrong Side of the Door", every=(8, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("blow", "The Hundredth Key", at="tank", every=(6, 5), first=2, turns=2, power=(0.95, 1.85), spill=(0.2, 0.4)), M("cast", "The Court Is Closed", every=(7, 6), first=4, window=2, power=(0.34, 0.9), school="shadow", punish=(3, 9)),
             M("soak", "Turns Every Lock", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.45), school="shadow")]


@boss("Every Petition Ever Sent")
class EveryPetition(Patterned):
    KIT = (0.60, 0.94)
    MECHS = [M("row", "Paper Blizzard", every=(6, 5), first=2, turns=2, power=(0.42, 0.95), school="arcane"), M("doom", "Read Me", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 0.95), spill=(0.25, 0.5), dispel="magic", school="arcane"), M("summon", "More in the Slot", every=(9, 7), first=5, creature="Loose Petition", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("absorb", "Bound in Red Ribbon", heroic=True, every=(0, 9), first=6, fill=(0, 0.18), turns=(0, 4), burst=(0, 0.32), school="arcane")]


@boss("The Regent on Her Strings")
class TheRegent(Patterned):
    KIT = (0.60, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a snap, and another, and all of the gold strings come down round her in a heap. She ought to have fallen over. She turns her painted face toward you, and she takes a step by herself.",)
    MECHS = [M("stack", "Razor Sleeves", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.14), dispel="bleed"), M("blow", "Pull the Long String", at="tank", every=(7, 6), first=4, turns=2, power=(0.95, 1.95), spill=(0.2, 0.4)), M("ramp", "Nobody Holding Her Up", phase=2, per=(3, 4), cap=(6, 6)),
             M("hold", "Takes Your Hand", heroic=True, every=(0, 7), first=3, count=(0, 1), turns=(0, 2), power=(0, 0.3))]


@boss("Nimbara, Keeper of the Coats")
class Nimbara(Patterned):
    KIT = (0.60, 0.94)
    MECHS = [M("soak", "Shakes Out the Thunderhead", every=(8, 7), first=2, turns=2, power=(0.60, 1.5), school="nature"), M("row", "Hailstones", every=(7, 6), first=4, turns=2, power=(0.42, 0.95), school="frost"), M("slow", "Folded Fog", at="healer", every=(9, 8), first=6, power=(25, 40), turns=(3, 3), dispel="magic", school="frost"),
             M("summon", "Loose Weather", heroic=True, every=(0, 8), first=5, creature="Hung-Up Hailstorm", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("Prince Audric, Next in Line")
class PrinceAudric(Patterned):
    KIT = (0.60, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I was *here first*,\" says the prince. There's a bell on the arm of his chair, a small gold one, and he picks it up and he rings it as if he's done it every day of his life.",
                   "Something moves, a long way off, on the other side of a very thick door. The prince has gone still. He's looking right past you. \"Father?\" he says. \"Father, I waited. I'm still...\" Nobody answers. He turns round, and there isn't any boy left in his face at all.")
    MECHS = [M("cast", "By Royal Command", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="arcane", punish=(3, 9)), M("blow", "Scepter Blow", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4)), M("soak", "My Turn", every=(8, 7), first=5, turns=2, power=(0.62, 1.55), school="holy"),
             M("summon", "Rings the Gold Bell", phase=2, every=(8, 7), first=1, creature="Under-Usher", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("ramp", "He Can Hear Him", phase=3, per=(3, 5), cap=(6, 6)), M("doom", "Heir's Displeasure", heroic=True, every=(0, 8), first=6, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("Astravane, Who Came to the Light")
class Astravane(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("She's seen you. She winds herself round the lamp, three times, four times, until there's only a thread of it getting out between the scales. The stars on her sides have started to move.",)
    MECHS = [M("blow", "Drops a Star", at="tank", every=(6, 5), first=2, turns=2, power=(0.95, 1.9), spill=(0.2, 0.4), school="arcane"), M("soak", "Constellation", every=(8, 7), first=4, turns=2, power=(0.60, 1.5), school="arcane"), M("row", "Comet Shower", every=(7, 6), first=6, turns=2, power=(0.42, 1.0), school="fire"), M("ramp", "Tighter Round the Lamp", phase=2, per=(3, 3), cap=(6, 6))]


@boss("Hollowshell, Who Wears a Crown")
class Hollowshell(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("absorb", "Pulls Into the Crown", every=(10, 9), first=4, fill=(0.12, 0.18), turns=(4, 4), burst=(0.18, 0.32)), M("blow", "Crushing Audience", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("summon", "Wakes the Grubs", heroic=True, every=(0, 7), first=3, creature="Gold Grub", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("Noctiluca, the Night That Swims")
class Noctiluca(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Curtain of Threads", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("soak", "Starless", every=(7, 6), first=4, turns=2, power=(0.60, 1.5), school="shadow"), M("spread", "Long Sting", heroic=True, every=(0, 5), first=3, power=(0, 0.11), dispel="poison", school="nature")]
