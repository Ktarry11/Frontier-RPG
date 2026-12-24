"""
The Underbed's fights (tools/underbed_data.py, docs/underbed_brief.md): the Pumphouse (11-14) and the fish at the bottom of the Long Drop. Under 20 a boss has one mechanic
on normal and no phases; the last one gets a small late twist (Kyle, 29 Nov 2026). Heroic keeps it, harder, and adds a new one. No two bosses ask for the same thing.

  Shift-Boss Nettie Clamp       All Hands: calls in the crew (kill them). Heroic: Overtime, stacks on the back row (dispel the magic)
  Number Four                   Lets Off Steam: a cast (interrupt it). Heroic: Four Strokes, a row (brace)
  The Blockage                  Stuck Fast: somebody's in it up to the neck (hit it to free them). Heroic: Stinks to Heaven, jumping (disease)
  Fizwick Drams, Who Tastes It  Try This One: stacks on the tank (cure the poison). Heroic: On the House, a healing absorb (heal them free)
  Chief Engineer Grix Fullbore  Mind Your Fingers: a warned blow on the tank (brace). Below 35%, he takes the brakes off. Heroic: Loose Bolts (kill them), Pressure Test (all brace)
  What's in the Tank (heroic)   Down the Pipe: takes somebody away (burst them free); Lights Out, a doom (curse); it goes for the healer's next turn (be braced)
  Grandfather Whisker           One Big Gulp: everybody braces and shares it. Heroic: Mud in Your Eyes slows the healer (poison)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Shift-Boss Nettie Clamp")
class NettieClamp(Patterned):
    MECHS = [M("summon", "All Hands", every=(7, 5), first=2, creature="Pump Hand", count=(1, 2), hp=(0.10, 0.06), damage=(0.45, 0.55)),
             M("stack", "Overtime", heroic=True, at="back", every=(0, 3), first=3, cap=(0, 4), lasts=(8, 8), power=(0.0, 0.2), dispel="magic", school="arcane", answer="dispel it (magic)")]


@boss("Number Four")
class NumberFour(Patterned):
    MECHS = [M("cast", "Lets Off Steam", every=(5, 4), first=3, window=2, power=(0.28, 1.0), school="fire"),
             M("row", "Four Strokes", heroic=True, every=(0, 5), first=4, turns=2, power=(0.0, 1.2))]


@boss("The Blockage")
class TheBlockage(Patterned):
    MECHS = [M("remove", "Stuck Fast", every=(7, 6), first=3, turns=(2, 3), free=(0.06, 0.10), dot=(0.12, 0.6), school="nature"),
             M("spread", "Stinks to Heaven", heroic=True, every=(0, 3), first=2, power=(0.0, 0.45), dispel="disease", school="nature")]


@boss("Fizwick Drams, Who Tastes It")
class FizwickDrams(Patterned):
    MECHS = [M("stack", "Try This One", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.05, 0.24), dispel="poison", school="nature", answer="cure the poison"),
             M("absorb", "On the House", heroic=True, every=(0, 6), first=3, fill=(0, 0.28), turns=(4, 4), burst=(0, 0.6), school="fire")]


@boss("Chief Engineer Grix Fullbore")
class GrixFullbore(Patterned):
    PHASES = (0.35,)
    PHASE_LINES = ("Grix kicks a lever and something important falls off. \"Who needs brakes!\"",)
    MECHS = [M("blow", "Mind Your Fingers", at="tank", every=(5, 4), first=3, turns=2, power=(0.9, 2.3), spill=(0, 0.4)),
             M("ramp", "No Brakes", phase=2, per=(4, 9), cap=(5, 6)),
             M("summon", "Loose Bolts", heroic=True, every=(0, 6), first=2, creature="Loose Bolt", count=(0, 2), hp=(0.0, 0.05), damage=(0.0, 0.6)),
             M("soak", "Pressure Test", heroic=True, every=(0, 7), first=5, turns=2, power=(0.0, 2.6), school="fire")]


@boss("What's in the Tank")
class WhatsInTheTank(Patterned):
    MECHS = [M("remove", "Down the Pipe", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.1), dot=(0.4, 0.6), school="shadow"),
             M("doom", "Lights Out", every=(6, 5), first=4, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5), dispel="curse", school="shadow"),
             M("steal", "Got Your Ankle", every=(6, 5), first=5, turns=(2, 2))]


@boss("Grandfather Whisker")
class GrandfatherWhisker(Patterned):
    MECHS = [M("soak", "One Big Gulp", every=(6, 5), first=3, turns=2, power=(1.0, 2.5), school="nature"),
             M("slow", "Mud in Your Eyes", heroic=True, at="healer", every=(0, 4), first=2, power=(0, 50), turns=(0, 4), dispel="poison", school="nature")]
