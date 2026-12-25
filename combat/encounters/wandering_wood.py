"""
The Wandering Wood's bosses: the House That Stayed (14-16), the Hollow Log and the Nest (docs/wandering_wood_brief.md, 25 Dec 2026). Under level 20, so each has one thing to deal with on normal, and
the last of them has a small twist near the end.

(ordinary, heroic) pairs. What each asks of a group:
  The Draft             Round and Round, a row (brace). Heroic: Out Goes the Lamp, a curse that goes off (dispel it)
  Ivy                   Has Hold of You, somebody's held (burst them free). Heroic: More of It, ivy (kill it)
  The Front Tree        Leans His Whole Weight, a blow for the tank (defend); below 35% he holds on tighter. Heroic: Behind the Bark, a healing absorb
  The First Frost       (heroic only) Hard Overnight Freeze, a soak (share it); Chilblains, stacks on the back row (dispel the magic); Snaps, a blow
  Old Weevil            Nearly There, a blow for the tank. Heroic: Sawdust, a slow on the healer (dispel the magic)
  The Heron             Off My Eggs, a row (brace). Heroic: Beak First, a vulnerability on the tank
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Draft Under the Door")
class DraftUnderTheDoor(Patterned):
    KIT = (1.0, 1.1)
    MECHS = [M("row", "Round and Round", every=(5, 4), first=3, turns=2, power=(0.4, 1.2), school="frost"),
             M("doom", "Out Goes the Lamp", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0.0, 1.0), spill=(0.0, 0.5), dispel="curse", school="shadow")]


@boss("Ivy, Making Itself at Home")
class IvyAtHome(Patterned):
    KIT = (1.0, 1.25)
    MECHS = [M("remove", "Has Hold of You", every=(7, 6), first=3, turns=(3, 3), free=(0.07, 0.1), dot=(0.12, 0.45), school="nature"),
             M("summon", "More of It", heroic=True, every=(0, 7), first=4, creature="Ivy Indoors", count=(0, 2), hp=(0.0, 0.05), damage=(0.0, 0.5))]


@boss("The Front Tree, Holding On")
class FrontTree(Patterned):
    KIT = (1.0, 1.3)
    PHASES = (0.35,)
    PHASE_LINES = ("All of the windows go dark. He's put his other arm round. \"It's all right, love,\" somebody says from inside, and she isn't talking to you.",)
    MECHS = [M("blow", "Leans His Whole Weight", at="tank", every=(5, 4), first=3, turns=2, power=(0.7, 2.3), spill=(0, 0.4)),
             M("ramp", "Holds On Tighter", phase=2, per=(3, 7), cap=(5, 6)),
             M("absorb", "Behind the Bark", heroic=True, every=(0, 6), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.55), school="nature")]


@boss("The First Frost")
class FirstFrost(Patterned):
    KIT = (0.9, 1.15)
    MECHS = [M("soak", "Hard Overnight Freeze", every=(6, 5), first=2, turns=2, power=(1.1, 1.8), school="frost"),
             M("stack", "Chilblains", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="frost", answer="dispel it (magic)"),
             M("blow", "Snaps", at="tank", every=(7, 6), first=5, turns=2, power=(1.5, 2.2), spill=(0.3, 0.45))]


@boss("Old Weevil, Who's Nearly Through")
class OldWeevil(Patterned):
    KIT = (1.0, 1.25)
    MECHS = [M("blow", "Nearly There", at="tank", every=(5, 4), first=3, turns=2, power=(0.7, 2.3), spill=(0, 0.4)),
             M("slow", "Sawdust", heroic=True, at="healer", every=(0, 5), first=2, power=(0, 50), turns=(0, 4), dispel="magic", school="nature")]


@boss("The Heron Who Lost Them")
class HeronWhoLostThem(Patterned):
    KIT = (1.0, 1.25)
    MECHS = [M("row", "Off My Eggs", every=(5, 4), first=3, turns=2, power=(0.4, 1.2), school="physical"),
             M("vuln", "Beak First", heroic=True, every=(0, 3), first=2, per=(0, 0.1), cap=(0, 4), power=(0, 1.1), spill=(0, 0.4), punish=(0, 9))]
