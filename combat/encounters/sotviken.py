"""
Sotviken's fights (tools/sotviken_data.py, docs/sotviken_brief.md): the Long Store (60), Down the Runs and the Lamp Cellar.
Step 4, the last three countries, so nobody gets to stand still. Several mechanics on normal; heroic keeps them, harder, and adds one.

  Thrumglass, the Jar That Still Beats   Heartquake, a row; Second Beat, everybody braces; Missed Beat, slows the healer (dispel); below 40% Racing, builds. Heroic: Boiling Red, stacks on the tank (dispel)
  Old Hoister, the Crane That Walks      Iron Claw, holds somebody; Thousand-Barrel Drop, a warned blow; Shakes the Racks, adds. Heroic: Wrecking Swing, a row
  Hakonar, Keeper of the Red Book        Written in Red, a doom (dispel); Final Reckoning, a cast (interrupt it); Vellum Ward, a shell that bursts (break it). Heroic: It Doesn't Add Up, builds every turn
  The Milewyrm                           The Mile Closes, holds two; Hempen Lash, a warned blow that leaves the tank open; Uncoil, everybody braces. Heroic: Friction Fire, spreads (dispel)
  Harborlord Edvard                      Staff of the Harbor, a warned blow; Kindle the Harbor, a cast (interrupt it); Lysby Ablaze, everybody braces; below 65% Rings for the Watch, adds; below 30% Burning the Reserve, builds. Heroic: Shell of Lamplight, bursts (break it)
  Himmelhval, As She Was Painted         Heroic all through. Moonbreach, a row; Song of the Upper Sky, slows the healer (dispel); Skyfall Fluke, everybody braces; below 50% builds every turn
  The Crimson Undertow                   Crimson Surge, everybody braces; Red Undertow, holds somebody. Heroic: Fever-Warm, a doom (dispel)
  Everbright                             White Flare, a cast (interrupt it); Runaway Flame, a row. Heroic: Ever Brighter, builds every turn
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Thrumglass, the Jar That Still Beats")
class TheJarThatStillBeats(Patterned):
    KIT = (0.60, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("There's a crack in the glass, and it's running up toward the lid. It isn't trying to get out. It's trying to keep up with something, a long way off.",)
    MECHS = [M("row", "Heartquake", every=(5, 5), first=2, turns=1, power=(0.42, 1.05), school="fire"), M("soak", "Second Beat", every=(5, 5), first=3, turns=2, power=(0.58, 1.55), school="fire"), M("slow", "Missed Beat", at="healer", every=(8, 7), first=4, power=(30, 45), turns=(3, 3), dispel="magic", school="fire"),
             M("ramp", "Racing", phase=2, per=(3, 4), cap=(6, 6)), M("stack", "Boiling Red", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.14), dispel="magic", school="fire")]


@boss("Old Hoister, the Crane That Walks")
class TheCrane(Patterned):
    KIT = (0.66, 0.94)
    MECHS = [M("hold", "Iron Claw", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("blow", "Thousand-Barrel Drop", at="tank", every=(6, 5), first=3, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4)), M("summon", "Shakes the Racks", every=(9, 8), first=4, creature="Racked Hook", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("row", "Wrecking Swing", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.05))]


@boss("Hakonar, Keeper of the Red Book")
class TheClerk(Patterned):
    KIT = (0.60, 0.94)
    MECHS = [M("doom", "Written in Red", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("cast", "Final Reckoning", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="shadow", punish=(3, 9)), M("absorb", "Vellum Ward", every=(11, 9), first=5, fill=(0.12, 0.22), turns=(4, 4), burst=(0.18, 0.38), school="shadow"),
             M("ramp", "It Doesn't Add Up", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The Milewyrm")
class AMileOfRope(Patterned):
    KIT = (0.60, 0.94)
    MECHS = [M("hold", "The Mile Closes", every=(9, 8), first=2, count=(1, 2), turns=(2, 2), power=(0.2, 0.3)), M("vuln", "Hempen Lash", at="tank", every=(4, 3), first=3, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("soak", "Uncoil", every=(8, 7), first=5, turns=2, power=(0.60, 1.55)),
             M("spread", "Friction Fire", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="fire")]


@boss("Harborlord Edvard")
class Edvard(Patterned):
    KIT = (0.60, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I'm so sorry about this,\" says Edvard, and he means it. He picks up the little bell off the desk, and he rings it. There are boots on the stairs before it's stopped.",
                   "All of the lamps go down. It's only for a moment, and they come up again, and they aren't quite as high. \"You didn't see that,\" says Edvard. \"*Please.* You didn't see that.\"")
    MECHS = [M("blow", "Staff of the Harbor", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4)), M("cast", "Kindle the Harbor", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="fire", punish=(3, 9)), M("soak", "Lysby Ablaze", every=(8, 7), first=5, turns=2, power=(0.60, 1.55), school="fire"),
             M("summon", "Rings for the Watch", phase=2, every=(8, 7), first=1, creature="Night Watchman", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("ramp", "Burning the Reserve", phase=3, per=(3, 5), cap=(6, 6)), M("absorb", "Shell of Lamplight", heroic=True, every=(0, 9), first=6, fill=(0, 0.22), turns=(0, 4), burst=(0, 0.38), school="fire")]


@boss("Himmelhval, As She Was Painted")
class ThePainting(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It's gone right out over the edge of the frame. The room's full of cloud, and it's morning, and there isn't a hook or a rope anywhere in it. Somebody's painted a very small man in the corner, looking up, and he's only just seen her.",)
    MECHS = [M("row", "Moonbreach", every=(6, 5), first=2, turns=2, power=(0.42, 1.0), school="arcane"), M("soak", "Skyfall Fluke", every=(7, 6), first=5, turns=2, power=(0.60, 1.5), school="arcane"), M("slow", "Song of the Upper Sky", at="healer", every=(8, 7), first=3, power=(30, 45), turns=(3, 4), dispel="magic", school="arcane"), M("ramp", "Before the Chain", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Crimson Undertow")
class TheDrop(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("soak", "Crimson Surge", every=(7, 6), first=3, turns=2, power=(0.58, 1.5), school="fire"), M("hold", "Red Undertow", every=(8, 7), first=2, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("doom", "Fever-Warm", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="fire")]


@boss("Everbright, the Wick That Won't Go Down")
class TheWick(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("cast", "White Flare", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="fire", punish=(3, 9)), M("row", "Runaway Flame", every=(6, 5), first=4, turns=2, power=(0.42, 1.0), school="fire"), M("ramp", "Ever Brighter", heroic=True, per=(0, 3), cap=(0, 7))]
