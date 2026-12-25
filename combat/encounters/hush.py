"""The Hush's boss fights (docs/hush_brief.md, 25 Dec 2026). Every one has two things to answer on normal, one or two more on heroic, and the last boss changes once.

  Door-Warden Baird      Rings Before He Swings, a warned blow (brace); Door to Door, a row (brace). Heroic: By the Regulations, spells come back (hold them)
  The Unlit Watch        Up the Corridor, all brace; Walks Over You, stacks on the tank (cover them). Heroic: Looking for the Lamp, holds somebody (burst them free)
  What Learned Its Name  Calls You Away, takes a next turn; Says It Better, a cast (interrupt it). Heroic: Everybody's Voice, spells come back (hold them)
  Lampwright Orrin       Hot Oil, stacks on the back row (dispel the magic); Don't Bring It Here, a cast (interrupt it). Heroic: One More Barrel, a doom (dispel the magic)
  The Mouth              Breathes In, holds somebody (burst them free); Its Light Goes Out, a warned blow (brace); below 40% it comes right up and bites quicker, and the hounds run past. Heroic: Shuts, all brace
  The Last Lamp          (heroic) Too Bright, all brace; Burns Straight Up, a cast (interrupt it); Wants to Be Looked At, holds somebody (burst them free)
  The Milk That Got Up   Sets Around You, holds somebody (burst them free); Whole Bucket, all brace. Heroic: Sour, stacks on the back row (dispel the disease)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Door-Warden Baird")
class DoorWardenBaird(Patterned):
    KIT = (0.8, 0.82)
    MECHS = [M("blow", "Rings Before He Swings", at="tank", every=(5, 4), first=3, turns=2, power=(0.95, 1.95), spill=(0.2, 0.34)),
             M("row", "Door to Door", every=(7, 6), first=5, turns=2, power=(0.5, 1.15), school="physical"),
             M("reflect", "By the Regulations", heroic=True, every=(0, 8), first=4, turns=2, power=(0, 0.4))]


@boss("The Unlit Watch")
class UnlitWatch(Patterned):
    KIT = (0.8, 0.82)
    MECHS = [M("soak", "Up the Corridor", every=(6, 5), first=3, turns=2, power=(0.85, 1.75), school="physical"),
             M("vuln", "Walks Over You", every=(3, 2), first=2, per=(0.05, 0.1), cap=(4, 4), power=(0.55, 1.1), spill=(0.15, 0.4), punish=(5, 10)),
             M("remove", "Looking for the Lamp", heroic=True, every=(0, 7), first=5, turns=(0, 3), free=(0, 0.09), dot=(0, 0.38), school="physical")]


@boss("What Learned Its Name")
class LearnedItsName(Patterned):
    KIT = (0.76, 0.78)
    MECHS = [M("steal", "Calls You Away", every=(8, 6), first=4, turns=(1, 2), punish=(3, 8)),
             M("cast", "Says It Better", every=(5, 5), first=2, window=2, power=(0.35, 0.85), school="shadow", punish=(3, 9)),
             M("reflect", "Everybody's Voice", heroic=True, every=(0, 8), first=5, turns=2, power=(0, 0.4))]


@boss("Lampwright Orrin, Who Kept It")
class LampwrightOrrin(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("stack", "Hot Oil", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="fire", answer="dispel it (magic)"),
             M("cast", "Don't Bring It Here", every=(6, 5), first=4, window=2, power=(0.35, 0.85), school="fire", punish=(3, 9)),
             M("doom", "One More Barrel", heroic=True, every=(0, 7), first=3, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="fire")]


@boss("The Mouth")
class TheMouth(Patterned):
    KIT = (0.76, 0.74)
    PHASES = (0.4,)
    PHASE_LINES = ("Its light goes out. It's quite dark for a moment, and there's a sound like a very big door. Then you find that it's come right up out of the Black, and it's between you and the stairs.",)
    MECHS = [M("remove", "Breathes In", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.07), dot=(0.16, 0.32), school="frost"),
             M("blow", "Its Light Goes Out", at="tank", every=(5, 4), first=5, turns=2, power=(0.95, 1.95), spill=(0.2, 0.34)),
             M("summon", "The Hounds Run Past", phase=2, every=(8, 7), first=1, creature="Door Hound", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Right Up Out of the Black", phase=2, per=(3, 4), cap=(4, 5)),
             M("soak", "Shuts", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 1.6), school="frost")]


@boss("The Last Lamp, Still Lit")
class TheLastLamp(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("soak", "Too Bright", every=(6, 5), first=2, turns=2, power=(0.85, 1.75), school="holy"),
             M("cast", "Burns Straight Up", every=(5, 5), first=4, window=2, power=(0.35, 0.85), school="fire", punish=(3, 9)),
             M("remove", "Wants to Be Looked At", every=(8, 7), first=5, turns=(3, 3), free=(0.06, 0.07), dot=(0.16, 0.32), school="holy")]


@boss("The Milk That Got Up")
class MilkThatGotUp(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("remove", "Sets Around You", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.07), dot=(0.16, 0.32), school="nature"),
             M("soak", "Whole Bucket", every=(6, 5), first=5, turns=2, power=(0.85, 1.75), school="nature"),
             M("stack", "Sour", heroic=True, at="back", every=(0, 4), first=2, cap=(0, 3), lasts=(8, 8), power=(0, 0.16), dispel="disease", school="nature", answer="dispel it (disease)")]
