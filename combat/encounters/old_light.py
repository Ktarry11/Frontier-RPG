"""
The Old Light's fights (tools/old_light_data.py, docs/old_light_brief.md): the Cut (35-36), Under the Salt (36-37), the Reef in the Old Shore (35) and the One That Goes at Dawn (37).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Cutter-Boss Rusk       Drops the Block, a warned blow on the tank (brace); Salt in the Cut, a bleed that stacks on the back row. Heroic: Half as Long Again, he swings faster until he's braced
  The Salt That Healed   Closes Up, all brace; Crusted Over, somebody's held in it (break them out); Grows Back, a heal to interrupt. Heroic: Harder Than It Was, a wall (stop hitting it)
  First Officer Whitlock Checklist, a cast (interrupt it); I Have Control, takes somebody's next turn (be braced); Cabin Crew, Please, calls two (kill them). Heroic: Logged, a doom (dispel the magic)
  What Looks Up          Palm to Palm, holds somebody (break them free); Does What You Do, spells come back (hold them); below 45% there are more of them. Heroic: Knows Your Name, a doom (curse)
  The Moon You Had       High Tide, a row (brace); Pulls at You, stacks on the back row (dispel the magic); Pale, slows the healer (dispel the magic). Heroic: No Air, a healing absorb
  Captain Pruitt         Brace, Brace, all brace; Oxygen Mask, holds somebody (break them free); Remain Seated, a cast (interrupt it); below 40% Falling Passengers, and he's not stopping. Heroic: Final Call, a doom
  The Last Night (heroic) Lights Out, all brace; One Goes Out, a doom (dispel the magic); Thin, a healing absorb; below 50% the Blackout (kill it)
  The Reef, Remembering  High Water, a row (brace); Stinging Fronds, stacks on the back row (dispel the poison). Heroic: Shuts Like a Clam, a wall (stop hitting it)
  The One at Dawn        Draws Its Breath In, then the whole of it: a cast nobody can stop, so brace; Scalded, stacks on the tank (cover them); below 40% it's early. Heroic: Steam, slows the healer
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Cutter-Boss Rusk")
class CutterBossRusk(Patterned):
    MECHS = [M("blow", "Drops the Block on You", at="tank", every=(5, 4), first=3, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("stack", "Salt in the Wound", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.15), school="physical"),
             M("ramp", "Cuts Faster Every Time", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("The Salt That Healed")
class SaltThatHealed(Patterned):
    MECHS = [M("soak", "Closes Over the Trench", every=(6, 5), first=3, turns=2, power=(0.68, 1.7), school="frost"),
             M("remove", "Crusted Over", every=(7, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.14, 0.4), school="frost"),
             M("slow", "Dry as a Bone", at="healer", every=(7, 6), first=2, power=(30, 45), turns=(3, 4), dispel="magic", school="frost"),
             M("wall", "Harder Than It Was", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("First Officer Whitlock")
class FirstOfficerWhitlock(Patterned):
    KIT = (0.7, 0.72)
    MECHS = [M("cast", "Reads You the Checklist", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("steal", "\"I Have Control\"", every=(8, 6), first=5, turns=(1, 2), punish=(3, 8)),
             M("summon", "Cabin Crew, to Your Stations", every=(9, 8), first=4, creature="Cabin Crew", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "It's in the Log", heroic=True, every=(0, 6), first=3, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="holy")]


@boss("What Looks Up")
class WhatLooksUp(Patterned):
    KIT = (0.68, 0.7)
    PHASES = (0.45,)
    PHASE_LINES = ("It stops doing what you're doing. It looks down between its own feet, and there's somebody there as well.",)
    MECHS = [M("remove", "Palm to Palm", every=(7, 6), first=3, turns=(3, 3), free=(0.07, 0.09), dot=(0.18, 0.4), school="frost"),
             M("reflect", "Does What You Do", every=(8, 6), first=5, turns=2, power=(0.2, 0.4)),
             M("summon", "There's One of Each of You", phase=2, every=(8, 7), first=1, creature="Reflection With Nobody Over It", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "Knows You by Name", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("The Moon You Had")
class TheMoonYouHad(Patterned):
    KIT = (0.56, 0.66)
    MECHS = [M("row", "High Tide", every=(5, 4), first=3, turns=2, power=(0.45, 1.1), school="arcane"),
             M("stack", "Pulls at You", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.15), dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("slow", "White in the Face", at="healer", every=(7, 6), first=5, power=(35, 50), turns=(3, 4), dispel="magic", school="arcane"),
             M("absorb", "There's No Air on It", heroic=True, every=(0, 7), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="arcane")]


@boss("Captain Lowell Pruitt")
class CaptainPruitt(Patterned):
    PHASES = (0.4,)
    PHASE_LINES = ("\"I told them,\" he says. He's got his hand out behind him, as if there's somebody holding it. \"I told every one of them.\"",)
    MECHS = [M("soak", "\"Brace, Brace\"", every=(7, 6), first=4, turns=2, power=(0.85, 1.8), school="physical"),
             M("cast", "\"Remain Seated, Please\"", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("remove", "Does Up Your Belt", every=(8, 6), first=6, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.36), school="physical"),
             M("summon", "Passengers, Falling", phase=2, every=(8, 6), first=1, creature="Falling Passenger", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("ramp", "He Isn't Stopping", phase=2, per=(3, 5), cap=(4, 5)),
             M("doom", "Final Call", heroic=True, every=(0, 7), first=5, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="holy")]


@boss("The Last Night of It")
class TheLastNight(Patterned):
    KIT = (0.76, 0.76)
    PHASES = (0.5,)
    PHASE_LINES = ("It goes along the coast, and it puts them out one at a time. It does it as gently as it can.",)
    MECHS = [M("soak", "Lights Out", every=(6, 5), first=2, turns=2, power=(1.1, 1.7), school="shadow"),
             M("doom", "One Goes Out", every=(7, 6), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="shadow"),
             M("absorb", "Getting Thin", every=(8, 7), first=5, fill=(0.2, 0.26), turns=(4, 4), burst=(0.3, 0.42), school="shadow"),
             M("summon", "Whole Streets of It", phase=2, every=(8, 7), first=1, creature="Blackout", count=(1, 1), hp=(0.06, 0.06), damage=(0.4, 0.55))]


@boss("The Reef, Remembering")
class TheReef(Patterned):
    KIT = (0.82, 0.85)
    MECHS = [M("row", "High Water", every=(5, 4), first=3, turns=2, power=(0.45, 1.2), school="nature"),
             M("stack", "Stings Where It Touches", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.14), dispel="poison", school="nature", answer="dispel it (poison)"),
             M("wall", "Shuts Like a Clam", heroic=True, every=(0, 6), first=4, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The One That Goes at Dawn")
class GoesAtDawn(Patterned):
    KIT = (0.76, 0.78)
    PHASES = (0.4,)
    PHASE_LINES = ("It's gone quiet. Your ears pop. It isn't dawn, and it's stopped caring.",)
    MECHS = [M("soak", "Three Years' Worth of Steam", every=(6, 5), first=3, turns=2, power=(0.9, 1.9), school="fire"),
             M("vuln", "Scalded", every=(4, 3), first=2, per=(0.05, 0.1), cap=(3, 4), power=(0.5, 1.1), spill=(0.2, 0.4), punish=(4, 9)),
             M("ramp", "Any Minute Now", phase=2, per=(3, 5), cap=(4, 5)),
             M("slow", "Lost in the Steam", heroic=True, at="healer", every=(0, 5), first=4, power=(0, 50), turns=(0, 4), dispel="magic", school="fire")]
