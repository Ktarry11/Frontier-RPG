"""
Erythra's fights (tools/erythra_data.py, docs/erythra_brief.md): the Warmworks (29-30), the Long Flue (27-28) and the Cold Cellar (28-29).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Foreman Nix Brisk, Paid by the Ton   Calls Up a Shift, adds; Docks Your Pay, a cast (interrupt it). Heroic: Over the Side With It, a row
  The Big Shovel                       Drops a Ton on You, a warned blow; Digs You Out, takes somebody out (break them free). Heroic: Blade Gets Stuck in You, stacks on the tank
  The White That Got In                Breathes Out, spreads (dispel the magic); Freezes the Floor, holds. Heroic: Can't Feel Your Hands, slows the healer
  Madam Merrick, Who Owns the Warm     Takes It Back, a healing absorb; Bill, Payable Now, a doom (dispel the magic); below 50% she's put her furs down and she's quicker. Heroic: Every Lamp Out, everybody braces
  What They Pressed                    Comes Down All at Once, everybody braces; Boils Up, a row; below 65% steam gets up off it; below 30% it's hotter and hotter. Heroic: Closes Round You, takes somebody out
  The Knock (heroic)                   The Crack, a warned blow; Rolls Round the Hills, a row; below 50% it's closer. Struck Iron, a cast (interrupt it)
  Soot That Won't Settle               Down the Back of Your Throat, spreads (dispel the disease); Chimney Fire, everybody braces. Heroic: In Your Eyes, slows the healer
  Old January                          Both Tusks, a warned blow; Snowed In, holds somebody. Heroic: Longest Night, a doom
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Foreman Nix Brisk, Paid by the Ton")
class ForemanNixBrisk(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("summon", "Calls Up a Shift", every=(8, 7), first=3, creature="Press-Hand", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("cast", "Docks Your Pay", every=(6, 5), first=2, window=2, power=(0.34, 0.9), school="arcane", punish=(3, 9)),
             M("row", "Over the Side With It", heroic=True, every=(0, 5), first=4, turns=2, power=(0, 1.1))]


@boss("The Big Shovel")
class TheBigShovel(Patterned):
    KIT = (0.85, 0.95)
    MECHS = [M("blow", "Drops a Ton on You", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("remove", "Digs You Out", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)),
             M("stack", "Blade Gets Stuck in You", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.16), dispel="bleed")]


@boss("The White That Got In")
class TheWhiteThatGotIn(Patterned):
    KIT = (0.84, 0.94)
    MECHS = [M("spread", "Breathes Out", every=(5, 4), first=2, power=(0.05, 0.12), dispel="magic", school="frost"), M("hold", "Freezes the Floor", every=(7, 6), first=4, count=(1, 2), turns=(2, 2), power=(0.12, 0.3), school="frost"),
             M("slow", "Can't Feel Your Hands", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="frost")]


@boss("Madam Merrick, Who Owns the Warm")
class MadamMerrick(Patterned):
    KIT = (0.84, 0.94)
    PHASES = (0.5,)
    PHASE_LINES = ("She's let her furs drop on the floor. She's shaking. \"I was nine,\" she says. \"Nobody came. Don't you stand there and talk to me about what's fair.\"",)
    MECHS = [M("absorb", "Takes It Back", every=(8, 7), first=3, fill=(0.14, 0.26), turns=(4, 4), burst=(0.2, 0.42), school="frost"), M("doom", "Bill, Payable Now", every=(8, 7), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane"), M("ramp", "Won't Be Cold Again", phase=2, per=(3, 5), cap=(5, 5)),
             M("soak", "Every Lamp Out", heroic=True, every=(0, 7), first=4, turns=2, power=(0, 1.6), school="frost")]


@boss("What They Pressed")
class WhatTheyPressed(Patterned):
    KIT = (0.88, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It's thrown the lid off. Everything that they've squeezed out of it since the spring is standing up along the walls, and it's hissing.", "It's stopped trying to get at you. It's looking up at the hole in the roof, and it's reaching, and it's so hot that the bricks have started to drip.")
    MECHS = [M("soak", "Comes Down All at Once", every=(7, 6), first=3, turns=2, power=(0.6, 1.6), school="fire"), M("row", "Boils Up", every=(5, 4), first=2, turns=2, power=(0.42, 1.1), school="fire"), M("summon", "Steam Gets Up", phase=2, every=(8, 7), first=1, creature="Steam Off the Press", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "A Winter's Worth", phase=3, per=(5, 8), cap=(6, 6)), M("remove", "Closes Round You", heroic=True, every=(0, 7), first=5, turns=(0, 3), free=(0, 0.09), dot=(0, 0.38), school="fire")]


@boss("The Knock")
class TheKnock(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("You'd counted to nine between the flash and the noise. You count again, and you only get to two.",)
    MECHS = [M("blow", "The Crack", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="nature"), M("row", "Rolls Round the Hills", every=(6, 5), first=3, turns=2, power=(0.42, 1.1), school="nature"), M("cast", "Struck Iron", every=(7, 6), first=4, window=2, power=(0.34, 0.9), school="nature", punish=(3, 9)),
             M("ramp", "Closer Than It Was", phase=2, per=(4, 5), cap=(5, 5))]


@boss("Soot That Won't Settle")
class SootThatWontSettle(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("spread", "Down the Back of Your Throat", every=(5, 4), first=2, power=(0.05, 0.12), dispel="disease", school="shadow"), M("soak", "Chimney Fire", every=(7, 6), first=4, turns=2, power=(0.6, 1.6), school="fire"), M("slow", "In Your Eyes", heroic=True, at="healer", every=(0, 6), first=3, power=(0, 45), turns=(0, 4), dispel="magic", school="shadow")]


@boss("Old January")
class OldJanuary(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Both Tusks", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("hold", "Snowed In", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.12, 0.3), school="frost"), M("doom", "Longest Night", heroic=True, every=(0, 7), first=5, turns=(0, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]
