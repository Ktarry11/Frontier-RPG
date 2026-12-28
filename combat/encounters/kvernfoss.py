"""
Kvernfoss's fights (tools/kvernfoss_data.py, docs/kvernfoss_brief.md): the Ninth Mill (60), Behind the Last Fall and the Old Race.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Eel in the Wheel-Pit             Round the Wheel, holds somebody; Up Through the Grating, a warned blow; Warm as a Bath, spreads (dispel). Heroic: It Keeps Time, builds every turn
  The Great Spur Wheel, Off Its Shaft  Rolls Down the Floor, a row; Goes Round Again, a shell that bursts (break it); Teeth in Teeth, stacks on the tank. Heroic: Caught by the Sleeve, holds somebody
  The Damsel, Who Never Stops Talking  And Another Thing, a cast (interrupt it); Shakes You, extra damage taken by the tank; below 50% she's found somebody to talk to, adds. Heroic: Won't Let You Get a Word In, slows the healer
  The Dust, Waiting for a Candle       In Your Lungs, spreads (dispel); Whoomp, everybody braces; below 50% it's thicker, and it hits harder every turn. Heroic: A Spark, a doom
  The Runner                           Nine Harps of Teeth, a warned blow; Nothing Under Him, a shell that bursts; below 60% the red's running, a row; below 30% he keeps its time, everybody braces. Heroic: Drawn In, holds somebody
  Nobody Said When                     A Bit More, builds every turn; Up to Your Knees, a row; Salt in It, spreads (dispel). Heroic all through
  Everything That Nobody Heard         All Talking at Once, a cast (interrupt it); Words Get Away, adds. Heroic: Listen to Me, holds somebody
  The Old Dog Otter                    Cracks You on a Stone, a warned blow; Whistles, adds. Heroic: Sits on You, holds somebody
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Eel in the Wheel-Pit")
class TheEelInTheWheelPit(Patterned):
    KIT = (0.76, 0.92)
    MECHS = [M("hold", "Round the Wheel and Back", every=(8, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("blow", "Up Through the Grating", at="tank", every=(5, 5), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("spread", "Warm as a Bath", every=(6, 4), first=4, power=(0.04, 0.12), dispel="magic", school="shadow"),
             M("ramp", "It Keeps Time", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("The Great Spur Wheel, Off Its Shaft")
class TheGreatSpurWheel(Patterned):
    KIT = (0.82, 0.94)
    MECHS = [M("row", "Rolls Down the Floor", every=(5, 5), first=2, turns=2, power=(0.42, 1.1)), M("absorb", "Goes Round Again", every=(10, 7), first=5, fill=(0.12, 0.26), turns=(4, 4), burst=(0.18, 0.42)), M("stack", "Teeth in Teeth", at="tank", every=(3, 3), first=3, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="bleed"),
             M("hold", "Caught by the Sleeve", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]


@boss("The Damsel, Who Never Stops Talking")
class TheDamsel(Patterned):
    KIT = (0.88, 1.0)
    PHASES = (0.5,)
    PHASE_LINES = ("\"*There* you all are!\" she says. The sacks along the wall have started to sit up. \"I was just saying. I was saying to myself, I said, there's never anybody here when you want them.\"",)
    MECHS = [M("cast", "And Another Thing", every=(5, 5), first=2, window=2, power=(0.32, 0.9), school="nature", punish=(3, 9)), M("vuln", "Shakes You by the Shoulders", at="tank", every=(3, 2), first=2, per=(0.1, 0.12), cap=(4, 4), power=(0.8, 1.3), spill=(0.3, 0.5)), M("summon", "Somebody to Talk To", phase=2, every=(8, 7), first=1, creature="Heap of Flour", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("slow", "Won't Let You Get a Word In", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]


@boss("The Dust, Waiting for a Candle")
class TheDust(Patterned):
    KIT = (0.84, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("You can't see the ladder any more. You can't see your own hand. It's quite warm, and it's quite quiet, and somewhere in the middle of it there's one very small orange dot, going round and round, looking for the right place.",)
    MECHS = [M("spread", "In Your Lungs", every=(5, 4), first=2, power=(0.04, 0.12), dispel="disease", school="nature"), M("soak", "Whoomp", every=(7, 6), first=4, turns=2, power=(0.62, 1.6), school="fire"), M("ramp", "Thicker and Thicker", phase=2, per=(3, 5), cap=(5, 5)),
             M("doom", "A Spark on Your Sleeve", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="fire")]


@boss("The Runner")
class TheRunner(Patterned):
    KIT = (0.88, 1.03)
    PHASES = (0.6, 0.3)
    PHASE_LINES = ("He lifts. It's only about the width of a finger, and there's a red light under him, all the way round. It's running out of the grooves, and it's running toward the north.",
                   "He's slowed down. He's going round, and he stops, and he's going round, and he stops. You know what that is, and so does the floor.")
    MECHS = [M("blow", "Nine Harps of Teeth", at="tank", every=(6, 5), first=2, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)), M("absorb", "Nothing Under Him", every=(10, 8), first=5, fill=(0.12, 0.26), turns=(4, 4), burst=(0.18, 0.42), school="shadow"), M("row", "The Red's Running", phase=2, every=(5, 5), first=1, turns=2, power=(0.42, 1.1), school="shadow"),
             M("soak", "Keeps Its Time", phase=3, every=(6, 5), first=1, turns=2, power=(0.6, 1.6), school="shadow"), M("hold", "Drawn In by the Eye", heroic=True, every=(0, 6), first=4, count=(0, 2), turns=(0, 2), power=(0, 0.3))]


@boss("Nobody Said When")
class NobodySaidWhen(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It's up over the windowsill. There's a very small creaking noise in the middle of it all, going round and round, and it sounds so willing.",)
    MECHS = [M("ramp", "A Bit More", per=(2, 2), cap=(6, 6)), M("row", "Up to Your Knees", every=(5, 5), first=2, turns=2, power=(0.42, 1.0), school="frost"), M("spread", "Salt in It", every=(6, 4), first=3, power=(0.04, 0.11), dispel="magic", school="frost"),
             M("soak", "Up to the Rafters", phase=2, every=(7, 6), first=1, turns=2, power=(0.6, 1.5), school="frost")]


@boss("Everything That Nobody Heard")
class EverythingThatNobodyHeard(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("cast", "All Talking at Once", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)), M("summon", "One of Them Gets Away", every=(8, 7), first=4, creature="Word That Got Away", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("hold", "Listen to Me", heroic=True, every=(0, 6), first=3, count=(0, 2), turns=(0, 2), power=(0, 0.3), school="arcane")]


@boss("The Old Dog Otter")
class TheOldDogOtter(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Cracks You on a Stone", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("summon", "Whistles for the Rest", every=(8, 7), first=4, creature="Race Otter", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("hold", "Sits on You", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3))]
