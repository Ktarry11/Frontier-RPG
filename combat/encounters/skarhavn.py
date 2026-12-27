"""
Skarhavn's fights (tools/skarhavn_data.py, docs/skarhavn_brief.md): the Upturned Keel (60), the Salting Cellar and the Bell Pool.
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Skarde Hook-Hand                   Hooks You In, takes somebody out (break them free); The Sorting Table, extra damage taken by the tank, stacking. Heroic: Whistles Up the Yard, adds
  The Hand on the Rope               Slams Down Flat, a warned blow; Rings the Bell, a cast (interrupt it); below 50% it's ringing faster. Heroic: Holds On, holds somebody
  The Bench That Kept Rowing         Catch, a row; Drive, everybody braces: they come one after the other, in time; below 60% another bench joins in, adds. Heroic: Can't Break the Stroke, slows the healer
  The Eel in the Mast-Step           Down the Whole Length, takes somebody out (break them free); Bilge in Your Eyes, spreads (dispel the disease). Heroic: Lights Out, a doom
  Hraudung, Who Wouldn't Turn Back   Steady as She Goes, a row; I Gave an Order, a cast (interrupt it); below 65% his crew get up; below 30% he can see the edge. Heroic: Down With Her, everybody braces
  The Ebb                            Everything Outward, everybody braces; Bare Rock, a warned blow; below 50% it's nearly all gone out. Takes Your Feet, holds somebody
  The Cook Who Went for a Barrel     Seasoned to Taste, stacks on the tank; Lid Comes Down, a warned blow. Heroic: Tell Me What It Needs, a doom
  Mother of the Holt                 Rolls You Under, holds somebody; Pups Off the Bank, adds. Heroic: Cold Right Through, spreads
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Skarde Hook-Hand")
class SkardeHookHand(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Hooks You In", every=(7, 6), first=2, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("vuln", "The Sorting Table", at="tank", every=(3, 2), first=3, per=(0.1, 0.12), cap=(4, 4), power=(1.0, 1.5), spill=(0.3, 0.5)),
             M("summon", "Whistles Up the Yard", heroic=True, every=(0, 7), first=4, creature="Gutter of Skarde's", count=(0, 2), hp=(0, 0.05), damage=(0, 0.5))]


@boss("The Hand on the Rope")
class TheHandOnTheRope(Patterned):
    KIT = (0.85, 0.95)
    PHASES = (0.5,)
    PHASE_LINES = ("The bell's going so fast that it's all one note. You look along the rope, and there isn't anybody on the other end. There never was.",)
    MECHS = [M("blow", "Slams Down Flat", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="frost"), M("cast", "Rings the Bell", every=(6, 5), first=3, window=2, power=(0.34, 0.9), school="frost", punish=(3, 9)), M("ramp", "Ringing Faster", phase=2, per=(3, 5), cap=(5, 5)),
             M("hold", "Holds On", heroic=True, every=(0, 6), first=5, count=(0, 2), turns=(0, 2), power=(0, 0.3), school="frost")]


@boss("The Bench That Kept Rowing")
class TheBenchThatKeptRowing(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.6,)
    PHASE_LINES = ("Somebody on the next bench has heard them, and he's picked up the time. There's a long creak, all down the ship, as they all lean forward.",)
    MECHS = [M("row", "Catch", every=(6, 6), first=2, turns=2, power=(0.42, 1.1), school="frost"), M("soak", "Drive", every=(6, 6), first=5, turns=2, power=(0.6, 1.6), school="frost"), M("summon", "Next Bench Along", phase=2, every=(8, 7), first=1, creature="Oarsman of the Keel", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("slow", "Can't Break the Stroke", heroic=True, at="healer", every=(0, 6), first=4, power=(0, 45), turns=(0, 4), dispel="magic", school="frost")]


@boss("The Eel in the Mast-Step")
class TheEelInTheMastStep(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("remove", "Down the Whole Length", every=(8, 6), first=3, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38), school="nature"), M("spread", "Bilge in Your Eyes", every=(5, 4), first=2, power=(0.05, 0.12), dispel="disease", school="nature"),
             M("doom", "Lights Out", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="shadow")]


@boss("Hraudung, Who Wouldn't Turn Back")
class Hraudung(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"*Hold your course!*\" he says, and they're getting up off the benches, all down the ship, with the water running out of their sleeves. Not one of them's looking at him.",
                   "He's stopped shouting. He's staring past you, at something that he can see coming. His mouth's open. There are two words in it, and he can't get them out.")
    MECHS = [M("row", "Steady as She Goes", every=(5, 4), first=2, turns=2, power=(0.42, 1.1), school="frost"), M("cast", "I Gave an Order", every=(7, 6), first=4, window=2, power=(0.34, 0.9), school="frost", punish=(3, 9)), M("summon", "All Hands", phase=2, every=(8, 7), first=1, creature="Oarsman of the Keel", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Over the Edge", phase=3, per=(5, 8), cap=(6, 6)), M("soak", "Down With Her", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="frost")]


@boss("The Ebb")
class TheEbb(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("There's hardly any of it left. You can see the bottom, and there are boats on it, hundreds of them, and they're all lying the same way.",)
    MECHS = [M("soak", "Everything Outward", every=(6, 5), first=3, turns=2, power=(0.6, 1.6), school="arcane"), M("blow", "Bare Rock", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("hold", "Takes Your Feet", every=(7, 6), first=4, count=(1, 2), turns=(2, 2), power=(0.12, 0.3), school="arcane"),
             M("ramp", "Nearly All Gone Out", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The Cook Who Went for a Barrel")
class TheCookWhoWentForABarrel(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("stack", "Seasoned to Taste", at="tank", every=(3, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="bleed"), M("blow", "Lid Comes Down", at="tank", every=(5, 5), first=3, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("doom", "Tell Me What It Needs", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="nature")]


@boss("Mother of the Holt")
class MotherOfTheHolt(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("hold", "Rolls You Under", every=(7, 6), first=2, count=(1, 1), turns=(2, 2), power=(0.12, 0.3)), M("summon", "Pups Off the Bank", every=(8, 7), first=4, creature="Pool Otter", count=(1, 2), hp=(0.04, 0.05), damage=(0.3, 0.5)), M("spread", "Cold Right Through", heroic=True, every=(0, 4), first=3, power=(0, 0.12), dispel="magic", school="frost")]
