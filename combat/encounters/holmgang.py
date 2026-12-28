"""
Holmgang's fights (tools/holmgang_data.py, docs/holmgang_brief.md): the Losers' Hall (60), What Was Sworn and the Shield Cellar.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Brynja, Who Was Winning              That One Counts, a warned blow; Third Shield, a shell that bursts (break it); below 40% she's winning again, she hits harder every turn. Heroic: The Wet Patch, holds somebody
  Every Sword That Was Ever Dropped    Point Down, a row; Rings on the Glass, a cast (interrupt it); Another One Gets Up, adds. Heroic: Old Cuts, stacks on the tank (stop the bleed)
  Ivar and Ingvar                      It Was About a Horse, a warned blow; You Started It, a doom (dispel); below 50% they remember it was you, everybody braces. Heroic: And Another Thing, builds every turn
  The First Duelist                    The First Stroke, a warned blow on the tank that leaves it open; Shows You How It's Done, a row; below 45% she stops, and it's a cast (interrupt it). Heroic: If I Beat You, a doom
  Hrolf, Who's Never Lost              Forty Years at It, a warned blow on the tank that leaves it open; Hazel Rods, holds somebody; Waits for You to Get Up, a shell that bursts (break it); below 60% he stops being kind about it, a row; below 25% come on then, everybody braces. Heroic: Ottar's Shield, adds
  The Lake, Coming Back In             Up to Your Knees, builds every turn; Over Your Head, everybody braces; Cold Right Through, spreads (dispel); below 50% it finds the door, a row. Heroic all through
  The Oath That Nobody Kept            Comes Due, a doom (dispel); On My Mother's Life, a cast (interrupt it). Heroic: Says It Again, builds every turn
  The Shield That Got Up and Left      Edge On, a warned blow; Shuts Up Tight, a shell that bursts (break it). Heroic: The Rest of the Shelf, adds
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Brynja, Who Was Winning")
class BrynjaWhoWasWinning(Patterned):
    KIT = (0.80, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("\"There!\" says Brynja. \"That's where I had him! That's exactly where I had him, and *you're* standing on it.\"",)
    MECHS = [M("blow", "That One Counts", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("absorb", "Third Shield", every=(10, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40)), M("ramp", "Winning Again", phase=2, per=(3, 5), cap=(5, 5)),
             M("hold", "The Wet Patch", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]


@boss("Every Sword That Was Ever Dropped")
class EverySwordThatWasEverDropped(Patterned):
    KIT = (0.80, 0.94)
    MECHS = [M("row", "Point Down", every=(5, 5), first=2, turns=2, power=(0.44, 1.1)), M("cast", "Rings on the Glass", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="arcane", punish=(3, 9)), M("summon", "Another One Gets Up", every=(8, 7), first=5, creature="Sword Without Anybody", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("stack", "Old Cuts", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="bleed")]


@boss("Ivar and Ingvar, Who've Forgotten What It Was")
class IvarAndIngvar(Patterned):
    KIT = (0.80, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("\"It was *him*!\" says Ivar. \"It was!\" says Ingvar. They're both pointing at you. They look so happy that it's almost a shame.",)
    MECHS = [M("blow", "It Was About a Horse", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("doom", "You Started It", every=(8, 7), first=4, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic"), M("soak", "Both of Them, at You", phase=2, every=(6, 5), first=1, turns=2, power=(0.60, 1.6)),
             M("ramp", "And Another Thing", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The First Duelist")
class TheFirstDuelist(Patterned):
    KIT = (0.52, 0.94)
    PHASES = (0.45,)
    PHASE_LINES = ("She's lowered her sword, and she's looking at you with her head on one side. \"What's it about?\" she says. \"You never said what it was about.\"",)
    MECHS = [M("vuln", "The First Stroke", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.3), spill=(0.3, 0.5)), M("row", "Shows You How It's Done", every=(5, 5), first=3, turns=2, power=(0.44, 1.1), school="frost"), M("cast", "Slower, This Time", phase=2, every=(5, 5), first=1, window=2, power=(0.34, 0.95), school="frost", punish=(3, 9)),
             M("doom", "If I Beat You, Will You Stop?", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]


@boss("Hrolf, Who's Never Lost")
class HrolfWhosNeverLost(Patterned):
    KIT = (0.86, 0.99)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Hrolf's stopped smiling. He rolls his shoulders, one and then the other. \"I've been letting people get up,\" he says. \"I think that's been the trouble. I'm not going to help you. You've got to *do* it.\"",
                   "He's down on one knee. He looks at his knee, as if he'd never seen it from there. \"Come on, then,\" says Hrolf, and there's water running down his face. \"Come *on*. You're nearly there.\"")
    MECHS = [M("vuln", "Forty Years at It", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.75, 1.35), spill=(0.3, 0.5)), M("hold", "Hazel Rods", every=(8, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("absorb", "Waits for You to Get Up", every=(11, 8), first=5, fill=(0.10, 0.22), turns=(4, 4), burst=(0.18, 0.40)),
             M("row", "Stops Being Kind About It", phase=2, every=(5, 5), first=1, turns=2, power=(0.46, 1.1)), M("soak", "Come On, Then", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6)), M("summon", "Ottar's Shield", heroic=True, every=(0, 8), first=4, creature="Second Who Stayed", count=(0, 1), hp=(0, 0.07), damage=(0, 0.5))]


@boss("The Lake, Coming Back In")
class TheLakeComingBackIn(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It's found the way round to the ladder. There's a fish going past, at about the height of your head, and it's looking very surprised.",)
    MECHS = [M("ramp", "Up to Your Knees", per=(2, 2), cap=(6, 6)), M("soak", "Over Your Head", every=(6, 6), first=3, turns=2, power=(0.60, 1.5), school="frost"), M("spread", "Cold Right Through", every=(5, 4), first=2, power=(0.05, 0.11), dispel="magic", school="frost"), M("row", "Finds the Door", phase=2, every=(5, 5), first=1, turns=2, power=(0.44, 1.05), school="frost")]


@boss("The Oath That Nobody Kept")
class TheOathThatNobodyKept(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("doom", "Comes Due", every=(7, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="curse", school="shadow"), M("cast", "On My Mother's Life", every=(6, 5), first=4, window=2, power=(0.32, 0.9), school="shadow", punish=(3, 9)), M("ramp", "Says It Again", heroic=True, per=(0, 3), cap=(0, 6))]


@boss("The Shield That Got Up and Left")
class TheShieldThatGotUpAndLeft(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Edge On", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("absorb", "Shuts Up Tight", every=(9, 8), first=4, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40)), M("summon", "The Rest of the Shelf", heroic=True, every=(0, 7), first=4, creature="Loose Buckler", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]
