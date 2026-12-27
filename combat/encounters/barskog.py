"""
Barskog's fights (tools/barskog_data.py, docs/barskog_brief.md): the Night Hall (60), Inside the Grandmother and the Winter Den.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The First Hound                    By the Sleeve, holds somebody; Brings the Others, adds; Herds You Back, a row. Heroic: Won't Be Told, builds every turn
  The Man Who Blows the Horn         One Long Note, a cast (interrupt it); Bangs on the Floor, a warned blow; below 50% louder every turn. Heroic: Everybody Comes, adds
  Three Who Came In Together         I'll Tell It, a cast (interrupt it); Hand in Hand, spreads (dispel); No, It Was Like This, everybody braces; below 60% they're all talking. Heroic: Holds On to You, holds somebody
  The Stag They've Never Caught      Off Over the Tables, takes somebody out (break them free); Lights in Your Eyes, slows the healer (dispel); Down Come the Antlers, a warned blow. Heroic: Nearly Had Him, builds every turn
  The Green Huntsman                 Arrow With a Lamp on It, a row; Holly, stacks on the tank (dispel); below 65% he calls them in; below 30% he starts to count, everybody braces. Heroic: Is It You?, a doom
  What Puts the Lamps Out            No Sound, slows the healer; Pinched Out, a doom; Gone Dark, everybody braces; below 50% there's hardly a light left. Heroic all through
  The Worm Who's Read Every Ring     Skips a Page, a warned blow; Down the Middle, takes somebody out. Heroic: Reads It Aloud, a row
  The She-Bear Who Was Nearly Asleep One, Two, Three, a row; Tucks You In, holds somebody. Heroic: Up You Get, All of You, adds
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The First Hound")
class TheFirstHound(Patterned):
    KIT = (0.68, 0.94)
    MECHS = [M("hold", "By the Sleeve", every=(7, 6), first=2, count=(1, 2), turns=(2, 2), power=(0.12, 0.3), school="frost"), M("summon", "Brings the Others", every=(8, 7), first=4, creature="Hound of the Hunt", count=(1, 2), hp=(0.04, 0.05), damage=(0.25, 0.5)), M("row", "Herds You Back", every=(7, 5), first=3, turns=2, power=(0.32, 1.1), school="frost"),
             M("ramp", "Won't Be Told", heroic=True, per=(0, 3), cap=(0, 8))]


@boss("The Man Who Blows the Horn")
class TheManWhoBlowsTheHorn(Patterned):
    KIT = (0.85, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("He takes the horn down from his mouth, and he looks at it, and he looks at you. \"You can *hear* it?\" he says. He's got tears in his beard. He fills his chest right up, and he blows it as if the whole world was on the other side of the door.",)
    MECHS = [M("cast", "One Long Note", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="frost", punish=(3, 9)), M("blow", "Bangs on the Floor", at="tank", every=(5, 5), first=3, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("ramp", "Louder", phase=2, per=(3, 5), cap=(5, 5)),
             M("summon", "Everybody Comes", heroic=True, every=(0, 7), first=4, creature="Rider Come In From the Dark", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("Three Who Came In Together")
class ThreeWhoCameInTogether(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.6,)
    PHASE_LINES = ("\"It was *you* who said left,\" says the one in the middle. There's a dreadful silence. And then they're all three talking at once, and not one of them's let go of the others' hands.",)
    MECHS = [M("cast", "I'll Tell It", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)), M("spread", "Hand in Hand", every=(5, 4), first=3, power=(0.05, 0.12), dispel="magic", school="frost"), M("soak", "No, It Was Like This", every=(8, 7), first=5, turns=2, power=(0.6, 1.6), school="arcane"), M("ramp", "All at Once", phase=2, per=(4, 5), cap=(5, 5)),
             M("hold", "Holds On to You", heroic=True, every=(0, 6), first=4, count=(0, 2), turns=(0, 2), power=(0, 0.3), school="frost")]


@boss("The Stag They've Never Caught")
class TheStagTheyveNeverCaught(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Off Over the Tables", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="holy"), M("slow", "Lights in Your Eyes", at="healer", every=(6, 5), first=4, power=(25, 45), turns=(3, 4), dispel="magic", school="holy"), M("blow", "Down Come the Antlers", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)),
             M("ramp", "Nearly Had Him", heroic=True, per=(0, 3), cap=(0, 8))]


@boss("The Green Huntsman")
class TheGreenHuntsman(Patterned):
    KIT = (0.65, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("He whistles, two notes. All down the long hall there's a scraping of benches. \"Is this the one?\" he's asking them. \"Come and look. Is *this* the one?\"",
                   "He's put the bow down. He's pointing round the hall, at one face after another, and his lips are moving. \"Thirty-seven. Thirty-eight. Thirty-nine.\" He stops. He looks behind him. \"Thirty-*nine,*\" he says, and the whole floor shakes with it.")
    MECHS = [M("row", "Arrow With a Lamp on It", every=(5, 4), first=2, turns=2, power=(0.34, 1.1), school="nature"), M("stack", "Holly", at="tank", every=(3, 3), first=3, cap=(4, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="magic", school="nature"), M("summon", "Come and Look", phase=2, every=(8, 7), first=1, creature="Guest at the Long Table", count=(1, 2), hp=(0.05, 0.05), damage=(0.25, 0.5)),
             M("soak", "Counts Them Again", phase=3, every=(7, 5), first=1, turns=2, power=(0.42, 1.6), school="nature"), M("doom", "Is It You?", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]


@boss("What Puts the Lamps Out")
class WhatPutsTheLampsOut(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There was a lamp behind you. You'd not have said that you were relying on it. You hear yourself breathe in, and then you don't.",)
    MECHS = [M("doom", "Pinched Out", every=(7, 6), first=2, turns=(3, 3), power=(0.4, 1.0), spill=(0.2, 0.5), dispel="magic", school="shadow"), M("slow", "Not a Sound", at="healer", every=(6, 5), first=4, power=(25, 45), turns=(3, 4), dispel="magic", school="shadow"), M("soak", "Gone Dark", every=(8, 7), first=5, turns=2, power=(0.6, 1.6), school="shadow"),
             M("ramp", "Hardly a Light Left", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Worm Who's Read Every Ring")
class TheWormWhosReadEveryRing(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Skips a Page", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("remove", "Down the Middle", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="nature"), M("row", "Reads It Aloud", heroic=True, every=(0, 6), first=3, turns=2, power=(0, 1.1), school="nature")]


@boss("The She-Bear Who Was Nearly Asleep")
class TheSheBearWhoWasNearlyAsleep(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("row", "One, Two, Three", every=(6, 6), first=2, turns=2, power=(0.42, 1.1)), M("hold", "Tucks You In", every=(7, 6), first=4, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("summon", "Up You Get, All of You", heroic=True, every=(0, 7), first=5, creature="Dormouse With a Grudge", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]
