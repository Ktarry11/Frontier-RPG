"""
Hjarteslag's fights (tools/hjarteslag_data.py, docs/hjarteslag_brief.md): the Drumhold (60), Behind the Gills and the First Hook.
Step 4, so nobody gets to stand still. Several mechanics on normal; heroic keeps them, harder, and adds one.

  Voltgrim, Warden of the Coils        Coil Hammer, a warned blow; Forked Current, a row; Overcharge, a shell that bursts (break it). Heroic: Live Wire, spreads (dispel)
  The Twin Strokes                     Left Stroke, a warned blow that leaves the tank open; Right Stroke, everybody braces; Both Together, a cast (interrupt it); below 50% they've found the time, builds. Heroic: Anvil Rain, a row
  The Tempest in Irons                 Thunder Without a Cloud, everybody braces; Rattles the Cage, adds; Static Grip, holds somebody. Heroic: Rising Pressure, builds every turn
  Isgerd Red-Hand                      Long Red Cut, stacks on the tank (stop the bleed); Hook and Draw, holds somebody; Sure and Steady, a warned blow. Heroic: Marked for the Knife, a doom (dispel)
  Toralf, Master of the Drum           Hammer of the Drum, a warned blow; The Count, a cast (interrupt it); Heartbreaker, everybody braces; below 65% calls the Strikers, adds; below 30% the count's coming faster, builds. Heroic: Skin of Thunder, a shell that bursts (break it)
  The Silence Between Beats            Heroic all through. Hush of the World, slows the healer (dispel); Nothing At All, everybody braces; Swallowed Sound, a doom (dispel); below 50% builds every turn
  Gnawmother                           Ravenous Swarm, adds; Rasping Bite, stacks on the tank (dispel). Heroic: Breath of the Gills, everybody braces
  Thrymgar, the First Hook             Sinks Deeper, a warned blow; Eight Hundred Years of Rust, a row. Heroic: Drags Down the Chain, holds somebody
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Voltgrim, Warden of the Coils")
class Voltgrim(Patterned):
    KIT = (0.62, 0.94)
    MECHS = [M("blow", "Coil Hammer", at="tank", every=(6, 5), first=2, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4), school="nature"), M("row", "Forked Current", every=(6, 5), first=3, turns=2, power=(0.42, 1.05), school="nature"), M("absorb", "Overcharge", every=(11, 9), first=5, fill=(0.12, 0.22), turns=(4, 4), burst=(0.18, 0.38), school="nature"),
             M("spread", "Live Wire", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="nature")]


@boss("The Twin Strokes")
class TheTwinStrokes(Patterned):
    KIT = (0.58, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("They look at each other. They've been half a beat apart since you came in, and now they aren't. Both of the hammers go up.",)
    MECHS = [M("vuln", "Left Stroke", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("soak", "Right Stroke", every=(7, 6), first=4, turns=2, power=(0.60, 1.55), school="nature"), M("cast", "Both Together", every=(7, 6), first=3, window=2, power=(0.34, 0.95), school="nature", punish=(3, 9)),
             M("ramp", "In Time", phase=2, per=(3, 4), cap=(6, 6)), M("row", "Anvil Rain", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.05), school="fire")]


@boss("The Tempest in Irons")
class TheTempest(Patterned):
    KIT = (0.62, 0.94)
    MECHS = [M("soak", "Thunder Without a Cloud", every=(7, 6), first=2, turns=2, power=(0.60, 1.55), school="nature"), M("summon", "Rattles the Cage", every=(9, 7), first=4, creature="Arcling", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("hold", "Static Grip", every=(9, 8), first=5, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)),
             M("ramp", "Rising Pressure", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("Isgerd Red-Hand")
class Isgerd(Patterned):
    KIT = (0.60, 0.94)
    MECHS = [M("stack", "Long Red Cut", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.15), dispel="bleed"), M("hold", "Hook and Draw", every=(8, 7), first=3, count=(1, 1), turns=(2, 2), power=(0.2, 0.3)), M("blow", "Sure and Steady", at="tank", every=(7, 6), first=5, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4)),
             M("doom", "Marked for the Knife", heroic=True, every=(0, 7), first=4, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("Toralf, Master of the Drum")
class Toralf(Patterned):
    KIT = (0.60, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"You don't know what happens if we *stop*,\" says Toralf. He hits the floor with the anchor, and the whole hall jumps. All round the walls the Strikers get up off their knees.",
                   "He's lost the count. You see it go out of his face. Somewhere under the floor, a very long way down, there's nothing. \"Six hundred,\" says Toralf. \"Six hundred and... No. *No.* Wake up. Wake UP!\"")
    MECHS = [M("blow", "Hammer of the Drum", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.05), spill=(0.2, 0.4)), M("cast", "The Count", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="nature", punish=(3, 9)), M("soak", "Heartbreaker", every=(8, 7), first=5, turns=2, power=(0.62, 1.6), school="nature"),
             M("summon", "On Your Feet, Strikers", phase=2, every=(8, 7), first=1, creature="Drumhold Striker", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("ramp", "Faster Than the Count", phase=3, per=(3, 5), cap=(6, 6)), M("absorb", "Skin of Thunder", heroic=True, every=(0, 9), first=6, fill=(0, 0.22), turns=(0, 4), burst=(0, 0.38), school="nature")]


@boss("The Silence Between Beats")
class TheSilence(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("You shout something, and you don't hear it. You can't hear your own feet. You can't hear your heart, and you put your hand there to see.",)
    MECHS = [M("slow", "Hush of the World", at="healer", every=(8, 7), first=2, power=(30, 45), turns=(3, 4), dispel="magic", school="shadow"), M("soak", "Nothing At All", every=(7, 6), first=5, turns=2, power=(0.60, 1.5), school="shadow"), M("doom", "Swallowed Sound", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="shadow"), M("ramp", "Longer Than the Last One", phase=2, per=(3, 3), cap=(6, 6))]


@boss("Gnawmother")
class Gnawmother(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("summon", "Ravenous Swarm", every=(8, 7), first=2, creature="Gill Lamprey", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("stack", "Rasping Bite", at="tank", every=(3, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.05, 0.12), dispel="poison", school="nature"), M("soak", "Breath of the Gills", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 1.5), school="nature")]


@boss("Thrymgar, the First Hook")
class Thrymgar(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Sinks Deeper", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("row", "Eight Hundred Years of Rust", every=(6, 5), first=4, turns=2, power=(0.42, 1.0)), M("hold", "Drags Down the Chain", heroic=True, every=(0, 7), first=3, count=(0, 1), turns=(0, 2), power=(0, 0.3))]
