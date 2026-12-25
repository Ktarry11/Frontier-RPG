"""
The Hinterlands' fights (tools/hinterlands_data.py, docs/hinterlands_brief.md): Jintha'Alor (50-52), the Last of Shadra's Daughters (50) in the Weaver's Cut and the Slow Green (51) in Skulk Rock.
Two or three things to deal with on normal; heroic keeps them, harder, and adds one.

  Toll-Keeper Mazj'in    Pay Up, a warned blow on the tank (brace); Empties Your Pockets, takes a next turn (be braced). Heroic: Everything You've Got, a doom (dispel the curse)
  Old Gnasher            Goes for the Hand, stacks on the tank (cover them); Howls for the Others, a kennel dog (kill it). Heroic: Pulls the Whole Chain, a row (brace)
  Vile Priestess Hexx    It's Only a Bit Higher, a cast (interrupt it); Marked for the Stair, a doom (dispel the curse); The Slow Drum, slows the healer (dispel the magic). Heroic: spells come back (hold them)
  The Wind Under         Slams Shut, all brace; Has You Off Your Feet, holds somebody (burst them free). Heroic: Never Settles, stacks on the back row (dispel the magic)
  Step Nine Thousand     Sets Itself Down, a row (brace); Still Wet, a healing absorb (heal them free); below 40% the dead come to finish it (kill them). Heroic: One Each, a warned blow on the tank (brace)
  What They Thought      (heroic) Looks Right at You, a cast (interrupt it); All That Light, all brace; Wants You to Stay, holds somebody (burst them free)
  The Stair Under the Stair: the First One Over holds somebody (burst them free) and warns a blow (brace); Ix'wani takes a next turn and casts (interrupt it); Everybody Who Landed stacks on the tank (cover them), shouts (all brace)
  and lets one loose (kill it); Mal'kiri dooms (curse), walks a row to the edge (brace) and casts something kind (interrupt it); Somebody Who's Still Falling comes around (all brace) and takes somebody with him, and below 40% they come to look
  The Last Daughter      Strings You Up, holds somebody (burst them free); Old Venom, stacks on the back row (dispel the poison). Heroic: Every Thread at Once, all brace
  The Slow Green         Leans on Everybody, all brace; Gets in the Joints, stacks on the tank (cover them). Heroic: Comes Off in Bits, a green that got in (kill it)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Toll-Keeper Mazj'in")
class Mazjin(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("blow", "Pay Up", at="tank", every=(5, 4), first=3, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("steal", "Empties Your Pockets", every=(8, 6), first=5, turns=(1, 2), punish=(3, 8)),
             M("doom", "Everything You've Got", heroic=True, every=(0, 7), first=2, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]


@boss("Old Gnasher")
class OldGnasher(Patterned):
    KIT = (0.9, 0.92)
    MECHS = [M("vuln", "Goes for the Hand", every=(3, 2), first=2, per=(0.05, 0.1), cap=(4, 4), power=(0.55, 1.1), spill=(0.15, 0.4), punish=(5, 10)),
             M("summon", "Howls for the Others", every=(9, 7), first=4, creature="Vilebranch Kennel Dog", count=(1, 1), hp=(0.06, 0.06), damage=(0.4, 0.55)),
             M("row", "Pulls the Whole Chain", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.1), school="physical")]


@boss("Vile Priestess Hexx")
class Hexx(Patterned):
    KIT = (0.72, 0.78)
    MECHS = [M("cast", "It's Only a Bit Higher", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="shadow", punish=(3, 9)),
             M("doom", "Marked for the Stair", every=(7, 6), first=4, turns=(3, 3), power=(0.5, 1.0), spill=(0.2, 0.5), dispel="curse", school="shadow"),
             M("slow", "The Slow Drum", at="healer", every=(8, 6), first=6, power=(35, 50), turns=(3, 4), dispel="magic", school="shadow"),
             M("reflect", "Says It Back to You", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 0.4))]


@boss("The Wind Under the Stair")
class WindUnderTheStair(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("soak", "Slams Shut", every=(6, 5), first=2, turns=2, power=(0.85, 1.75), school="nature"),
             M("remove", "Has You Off Your Feet", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.36), school="nature"),
             M("stack", "Never Settles", heroic=True, at="back", every=(0, 4), first=3, cap=(0, 3), lasts=(8, 8), power=(0, 0.16), dispel="magic", school="nature", answer="dispel it (magic)")]


@boss("Step Nine Thousand and One")
class StepNineThousandAndOne(Patterned):
    KIT = (0.8, 0.86)
    PHASES = (0.4,)
    PHASE_LINES = ("It cracks, right across the middle. All the way down the stair, the dead put their stones on their shoulders and start to climb.",)
    MECHS = [M("row", "Sets Itself Down", every=(5, 5), first=2, turns=2, power=(0.75, 1.45), school="physical"),
             M("absorb", "Still Wet", every=(8, 6), first=4, fill=(0.16, 0.26), turns=(4, 4), burst=(0.2, 0.42), school="nature"),
             M("summon", "Come to Finish It", phase=2, every=(8, 6), first=1, creature="Step-Layer, Long Dead", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("blow", "One Each", heroic=True, at="tank", every=(0, 5), first=3, turns=2, power=(0, 2.1), spill=(0, 0.4))]


@boss("What They Thought Was Up There")
class WhatTheyThought(Patterned):
    KIT = (0.74, 0.76)
    MECHS = [M("cast", "Looks Right at You", every=(6, 5), first=2, window=2, power=(0.35, 0.9), school="holy", punish=(3, 9)),
             M("soak", "All That Light", every=(7, 6), first=4, turns=2, power=(1.0, 1.75), school="holy"),
             M("remove", "Wants You to Stay", every=(8, 7), first=6, turns=(3, 3), free=(0.06, 0.09), dot=(0.2, 0.4), school="holy")]


# ---- the Stair Under the Stair (Kyle, 25 Dec 2026: "Let's do an undead troll dungeon under JA too lol")
@boss("The First One Over")
class FirstOneOver(Patterned):
    KIT = (0.76, 0.78)
    MECHS = [M("remove", "Has You by the Wrist", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.38), school="physical"),
             M("blow", "Over You Go", at="tank", every=(5, 4), first=5, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("absorb", "Climbs Back Up", heroic=True, every=(0, 7), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="shadow")]


@boss("Ix'wani, Who Pairs the Sandals")
class Ixwani(Patterned):
    KIT = (0.72, 0.78)
    MECHS = [M("steal", "Takes Your Boots", every=(8, 6), first=4, turns=(1, 2), punish=(3, 8)),
             M("cast", "Tries It On You", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="shadow", punish=(3, 9)),
             M("stack", "Dust off the Shelf", heroic=True, at="back", every=(0, 4), first=3, cap=(0, 3), lasts=(8, 8), power=(0, 0.16), dispel="disease", school="shadow", answer="dispel it (disease)")]


@boss("Everybody Who Landed")
class EverybodyWhoLanded(Patterned):
    KIT = (0.74, 0.76)
    MECHS = [M("vuln", "A Lot of Hands on You", every=(3, 2), first=2, per=(0.05, 0.1), cap=(4, 4), power=(0.55, 1.15), spill=(0.15, 0.42), punish=(5, 10)),
             M("soak", "All of Them Shout", every=(7, 6), first=4, turns=2, power=(0.85, 1.75), school="shadow"),
             M("summon", "Somebody Gets Loose", every=(10, 8), first=6, creature="Fallen Axe-Bearer", count=(1, 1), hp=(0.05, 0.06), damage=(0.35, 0.5)),
             M("slow", "They All Want to Tell You", heroic=True, at="healer", every=(0, 6), first=5, power=(0, 50), turns=(0, 4), dispel="curse", school="shadow")]


@boss("High Priest Mal'kiri, Who Did the Pushing")
class Malkiri(Patterned):
    KIT = (0.7, 0.76)
    MECHS = [M("doom", "You've Been Chosen", every=(7, 6), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.2, 0.5), dispel="curse", school="shadow"),
             M("row", "Walks You to the Edge", every=(6, 5), first=2, turns=2, power=(0.5, 1.15), school="shadow"),
             M("cast", "Something Kind", every=(9, 7), first=6, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("reflect", "Turn Your Face Up", heroic=True, every=(0, 8), first=5, turns=2, power=(0, 0.4))]


@boss("Somebody Who's Still Falling")
class StillFalling(Patterned):
    KIT = (0.68, 0.72)
    PHASES = (0.4,)
    PHASE_LINES = ("He puts out a hand, and it catches on the edge of the step. He looks at it. He's stopped. All around the ledge, the others get up to see.",)
    MECHS = [M("soak", "Comes Around Again", every=(5, 4), first=2, turns=2, power=(0.8, 1.7), school="frost"),
             M("remove", "Takes You Down With Him", every=(8, 7), first=5, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.38), school="frost"),
             M("summon", "They Come to Look", phase=2, every=(8, 7), first=1, creature="Landing Ghost", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "The Floor's Coming Up", phase=2, per=(3, 5), cap=(4, 5)),
             M("stack", "Nine Hundred Years of Cold", heroic=True, at="back", every=(0, 4), first=3, cap=(0, 3), lasts=(8, 8), power=(0, 0.16), dispel="magic", school="frost", answer="dispel it (magic)")]


@boss("The Hand in Your Back")
class HandInYourBack(Patterned):
    KIT = (0.74, 0.76)
    MECHS = [M("blow", "One Flat Palm", at="tank", every=(5, 4), first=2, turns=2, power=(1.2, 2.2), spill=(0.25, 0.42)),
             M("steal", "Turns You Around", every=(8, 6), first=4, turns=(1, 2), punish=(3, 8)),
             M("doom", "You're Next", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="curse", school="shadow")]


@boss("The Last of Shadra's Daughters")
class LastDaughter(Patterned):
    KIT = (0.78, 0.8)
    MECHS = [M("remove", "Strings You Up", every=(7, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.38), school="nature"),
             M("stack", "Old, Old Venom", at="back", every=(5, 4), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.15), dispel="poison", school="nature", answer="dispel it (poison)"),
             M("soak", "Every Thread at Once", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.75), school="nature")]


@boss("The Slow Green")
class SlowGreen(Patterned):
    KIT = (0.8, 0.8)
    MECHS = [M("soak", "Leans on Everybody", every=(6, 5), first=3, turns=2, power=(0.85, 1.75), school="nature"),
             M("vuln", "Gets in the Joints", every=(3, 2), first=2, per=(0.05, 0.1), cap=(4, 4), power=(0.5, 1.1), spill=(0.15, 0.4), punish=(5, 10)),
             M("summon", "Comes Off in Bits", heroic=True, every=(0, 7), first=4, creature="Green That Got In", count=(0, 1), hp=(0, 0.06), damage=(0, 0.5))]
