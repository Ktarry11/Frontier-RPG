"""
The Standing Sea's bosses: the Big One (37-39), the Big Drum (36) and the Squeezebox (38) (docs/standing_sea_brief.md, 25 Dec 2026). Several mechanics each on normal, and heroic keeps them, harder, and
adds one.

(ordinary, heroic) pairs. What each asks of a group:
  The Shark             Straight Down the Beach, a row (brace); Rows of Teeth, stacks on the tank (cover them). Heroic: Goes for the Smallest, somebody's held (burst them free)
  Captain Tull          Hold Fast, a cast (interrupt it); Man the Pumps, a sailor (kill him); Brings It Down, a blow for the tank (defend). Heroic: Nobody Leaves, a doom (curse)
  The Undertow          Pulls You Under, somebody's held (burst them free); Cold Shock, slows the healer (dispel the magic); Drags the Floor Out, all brace. Heroic: Out of Breath, a healing absorb
  The Big One           Leans Right In, all brace; Somebody Was Talking, a cast (interrupt it); Soaked to the Skin, stacks on the back row (dispel the magic); below 45% a siren comes to sing the next bit
                        (kill her) and it leans in further. Heroic: Holds Its Breath, spells come back (hold them)
  The Seventh Wave      (heroic only) Doesn't Stop for Anybody, a soak (share it); Sixth, Fifth, Fourth, a vulnerability on the tank; Swept Off, a doom (dispel the magic)
  Old Thump             The Loud Bit Again, a blow for the tank; Everybody Clap, a row (brace); he gets quicker. Heroic: Boom in Your Ears, a slow on the healer (dispel the magic)
  The Eel               One Long Chord, a cast (interrupt it); Squeezes, somebody's held (burst them free). Heroic: Wrong Notes, stacks on the back row (dispel the magic)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Shark at the Very Front")
class SharkAtTheFront(Patterned):
    KIT = (0.8, 0.9)
    MECHS = [M("row", "Straight Down the Beach", every=(5, 4), first=3, turns=2, power=(0.5, 1.15), school="physical"),
             M("vuln", "Rows of Teeth", every=(4, 3), first=2, per=(0.05, 0.1), cap=(3, 4), power=(0.5, 1.1), spill=(0.1, 0.35), punish=(4, 9)),
             M("remove", "Goes for the Smallest", heroic=True, every=(0, 7), first=5, turns=(3, 3), free=(0.0, 0.09), dot=(0.0, 0.4), school="physical")]


@boss("Captain Tull, One Arm Up")
class CaptainTull(Patterned):
    KIT = (0.68, 0.8)
    MECHS = [M("cast", "Hold Fast", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="shadow", punish=(3, 9)),
             M("summon", "Man the Pumps", every=(9, 8), first=4, creature="Sailor, Still Bailing", count=(1, 1), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("blow", "Brings It Down", at="tank", every=(6, 5), first=5, turns=2, power=(0.95, 2.1), spill=(0.15, 0.4)),
             M("doom", "Nobody Leaves", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("The Undertow")
class Undertow(Patterned):
    KIT = (0.7, 0.72)
    MECHS = [M("remove", "Pulls You Under", every=(7, 6), first=3, turns=(3, 3), free=(0.07, 0.09), dot=(0.18, 0.42), school="frost"),
             M("slow", "Cold Shock", at="healer", every=(6, 5), first=2, power=(35, 50), turns=(3, 4), dispel="magic", school="frost"),
             M("soak", "Drags the Floor Out", every=(7, 6), first=5, turns=2, power=(0.8, 1.7), school="frost"),
             M("absorb", "Out of Breath", heroic=True, every=(0, 6), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.45), school="frost")]


@boss("The Big One, Listening")
class BigOne(Patterned):
    KIT = (0.66, 0.7)
    PHASES = (0.45,)
    PHASE_LINES = ("Everything in here goes quiet. It's got to the place where the tune turns back. It leans in, and all forty of the ships lean with it.",)
    MECHS = [M("soak", "Leans Right In", every=(6, 5), first=3, turns=2, power=(0.8, 1.7), school="frost"),
             M("cast", "Somebody Was Talking", every=(7, 5), first=2, window=2, power=(0.32, 0.85), school="frost", punish=(3, 9)),
             M("stack", "Soaked to the Skin", at="back", every=(5, 4), first=4, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.15), dispel="magic", school="frost", answer="dispel it (magic)"),
             M("summon", "Sing the Next Bit", phase=2, every=(8, 7), first=1, creature="Siren Who's Forgotten Hers", count=(1, 1), hp=(0.06, 0.06), damage=(0.35, 0.5)),
             M("ramp", "Leans In Further", phase=2, per=(3, 5), cap=(4, 5)),
             M("reflect", "Holds Its Breath", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 0.4))]


@boss("The Seventh Wave")
class SeventhWave(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("soak", "Doesn't Stop for Anybody", every=(6, 5), first=2, turns=2, power=(1.1, 1.7), school="frost"),
             M("vuln", "Sixth, Fifth, Fourth", every=(3, 2), first=3, per=(0.05, 0.1), cap=(4, 4), power=(0.6, 1.2), spill=(0.2, 0.45), punish=(5, 10)),
             M("doom", "Swept Off", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="frost")]


@boss("Old Thump, Who Keeps Time")
class OldThump(Patterned):
    KIT = (0.82, 0.88)
    MECHS = [M("blow", "The Loud Bit Again", at="tank", every=(6, 5), first=3, turns=2, power=(0.9, 2.1), spill=(0.1, 0.4)),
             M("row", "Everybody Clap", every=(6, 5), first=5, turns=2, power=(0.4, 1.1), school="physical"),
             M("ramp", "A Bit Quicker Again", per=(1, 2), cap=(6, 6)),
             M("slow", "Boom in Your Ears", heroic=True, at="healer", every=(0, 5), first=2, power=(0, 50), turns=(0, 4), dispel="magic", school="nature")]


@boss("The Eel With a Tune in Him")
class EelWithATune(Patterned):
    KIT = (0.8, 0.85)
    MECHS = [M("cast", "One Long Chord", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="nature", punish=(3, 9)),
             M("remove", "Squeezes the Air Out", every=(7, 6), first=4, turns=(3, 3), free=(0.07, 0.09), dot=(0.18, 0.42), school="physical"),
             M("stack", "Wrong Notes", heroic=True, at="back", every=(0, 4), first=3, cap=(0, 3), lasts=(8, 8), power=(0, 0.15), dispel="magic", school="nature", answer="dispel it (magic)")]
