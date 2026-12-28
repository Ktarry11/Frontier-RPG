"""
Regndal's fights (tools/regndal_data.py, docs/regndal_brief.md): the Rain-Wives' Hall (60), Where It Turns Round and Inside Old Drip.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Croc Who Lies Across the Door    Whole Length of It, a warned blow; Rolls Over With All of You, holds somebody; below 40% she's awake, she hits harder every turn. Heroic: Shuts the Door, everybody braces
  The Orchid in the Font               Smells Like Home, a doom (dispel); Shuts on You, holds somebody; Opens Up, a shell that bursts (break it). Heroic: Pollen, spreads (dispel)
  The Frog Who Sings Bass              Hits the Low One, everybody braces; Takes a Breath, a cast (interrupt it); The Rest of the Choir, adds. Heroic: Ringing in Your Ears, stacks on the tank
  The Serpent on the Rain Stair        All the Way to the Top, a row; Up Two and Down One, a cast (interrupt it); below 50% it goes round faster, builds. Heroic: Wet Through, slows the healer (dispel)
  Ragnfrid, Who's Still Waiting        Is That You?, a warned blow on the tank that leaves it open; She Asks, a cast (interrupt it); below 65% the rain comes up, a row; below 30% she drops the bowl, everybody braces. Heroic: Her Sisters, adds
  Everything Anybody Threw Away        Hits You With a Wardrobe, a warned blow; And the Letters, a doom (dispel); All of It, at Once, everybody braces; below 50% it builds every turn. Heroic all through
  The Drop That Can't Decide           Up, a row; Makes Up Its Mind, everybody braces. Heroic: Takes You Along, holds somebody
  The Ape Who Throws It Back           Throws the Anvil, a warned blow; Everything Off the Shelf, a row. Heroic: Has Another One Ready, builds every turn
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Croc Who Lies Across the Door")
class TheCrocAcrossTheDoor(Patterned):
    KIT = (0.80, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("She's opened the other eye. You hadn't thought about there being another eye.",)
    MECHS = [M("blow", "Whole Length of It", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("hold", "Rolls Over With All of You", every=(8, 6), first=4, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("ramp", "Wide Awake", phase=2, per=(3, 5), cap=(5, 5)),
             M("soak", "Shuts the Door", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.5))]


@boss("The Orchid in the Font")
class TheOrchidInTheFont(Patterned):
    KIT = (0.80, 0.93)
    MECHS = [M("doom", "Smells Like Home", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="poison", school="nature"), M("hold", "Shuts on You", every=(8, 7), first=5, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="nature"), M("absorb", "Opens Up", every=(11, 8), first=6, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"),
             M("spread", "Pollen", heroic=True, every=(0, 4), first=3, power=(0, 0.11), dispel="disease", school="nature")]


@boss("The Frog Who Sings Bass")
class TheFrogWhoSingsBass(Patterned):
    KIT = (0.78, 0.94)
    MECHS = [M("soak", "Hits the Low One", every=(7, 6), first=3, turns=2, power=(0.60, 1.6), school="nature"), M("cast", "Takes a Breath", every=(6, 5), first=2, window=2, power=(0.32, 0.9), school="nature", punish=(3, 9)), M("summon", "The Rest of the Choir", every=(8, 7), first=5, creature="Choir Frog", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("stack", "Ringing in Your Ears", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="magic")]


@boss("The Serpent on the Rain Stair")
class TheSerpentOnTheRainStair(Patterned):
    KIT = (0.74, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("It goes up the right-hand side, and it comes down the left. You turn round, and it's already gone past you again. It's getting quicker, and there's less and less of it that isn't water.",)
    MECHS = [M("row", "All the Way to the Top", every=(5, 5), first=2, turns=2, power=(0.44, 1.1), school="frost"), M("cast", "Up Two and Down One", every=(6, 5), first=3, window=2, power=(0.32, 0.9), school="frost", punish=(3, 9)), M("ramp", "Round Again", phase=2, per=(3, 5), cap=(6, 6)),
             M("slow", "Wet Through", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="frost")]


@boss("Ragnfrid, Who's Still Waiting")
class Ragnfrid(Patterned):
    KIT = (0.62, 0.98)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("She isn't looking at you. She's looking over your shoulder, at the hole in the floor. \"Wait,\" says Ragnfrid. \"There's something coming.\" All of the water on the floor stands up.",
                   "The bowl's gone out of her hands, and it's broken, and she looks at it. \"I only wanted to say it,\" she says. \"I'd got it all ready.\" It starts to rain, and it isn't coming down, and it isn't going up.")
    MECHS = [M("vuln", "Is That You?", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.3, 0.5)), M("cast", "She Asks", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="frost", punish=(3, 9)), M("row", "The Rain Comes Up", phase=2, every=(5, 5), first=1, turns=2, power=(0.44, 1.1), school="frost"),
             M("soak", "Drops the Bowl", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="frost"), M("summon", "Her Sisters", heroic=True, every=(0, 7), first=4, creature="Hall-Sister", count=(0, 2), hp=(0, 0.06), damage=(0, 0.5))]


@boss("Everything Anybody Threw Away")
class EverythingAnybodyThrewAway(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There's a cradle going round in it. There's a sword that somebody's snapped over their knee, and there's a whole table, laid for six. It's going faster. You can hear people talking, and they've all got their voices down.",)
    MECHS = [M("blow", "Hits You With a Wardrobe", at="tank", every=(5, 5), first=2, turns=2, power=(1.0, 2.0), spill=(0.3, 0.4)), M("doom", "And the Letters", every=(7, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.3, 0.5), dispel="magic", school="shadow"), M("soak", "All of It, at Once", every=(7, 6), first=5, turns=2, power=(0.60, 1.5)), M("ramp", "Everybody's, Now", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Drop That Can't Decide")
class TheDropThatCantDecide(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("row", "Up", every=(5, 5), first=2, turns=2, power=(0.42, 1.0), school="frost"), M("soak", "Makes Up Its Mind", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="frost"), M("hold", "Takes You Along", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3), school="frost")]


@boss("The Ape Who Throws It Back")
class TheApeWhoThrowsItBack(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Throws the Anvil", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Everything Off the Shelf", every=(6, 5), first=4, turns=2, power=(0.42, 1.0)), M("ramp", "Has Another One Ready", heroic=True, per=(0, 3), cap=(0, 6))]
