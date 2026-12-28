"""
Thunvald's mythic wings on the sea road and the farm road (tools/handbuilt_mythic_wings_24.py, tools/mythic_wings_data_24.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only
ever met on a mythic run, four mechanics on the first and three phases on the last. In a wing no two bosses ask for the same pair of things.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE CROW'S NEST
@boss("The Lookout, Who's Still Shouting")
class TheLookout(WingBoss):
    MECHS = [_cast("At the Top of His Voice", school="physical", first=3), _steal("You Did Look Round", first=5), _doom("It's Right Behind You", dispel="magic", school="frost", first=2), _fix("Man Overboard", "Topsail Hand", first=4)]


@boss("What He Was Shouting About")
class WhatHeWasShoutingAbout(LastOne):
    PHASE_LINES = ("It's gone under. You can hear the basket creak. The lookout was a good judge of a thing, and he's stopped shouting, and he's only pointing.",
                   "It's come up on both sides at once. It's bigger than the ship was. It's got its wings round the nest, very carefully, as if it'd like to help.")
    MECHS = [_row("Wing Goes Over", school="frost", first=3), _soak("Comes Up Under the Basket", school="frost", first=5), _slow("Cold Coming Off It", dispel="magic", school="frost", first=2), _summon("They've Come Down to See", "Gull the Right Way Up", phase=2), _wild("Tips the Whole Mast")]


# ================================================================ THE RIGHT-HAND POCKET
@boss("The Lint, Three Hundred Years of It")
class TheLint(WingBoss):
    MECHS = [_absorb("All Over You", school="arcane", first=5), _stack("Static", school="nature", dispel="magic", first=2), _hold("Rolled Up in It", school="arcane", first=3), _wall("There's a Pin in It", first=6)]


@boss("The Letter He Was Meant to Carry")
class TheLetter(LastOne):
    PHASE_LINES = ("The seal's gone. It's opened out, and it's opened out again, and there's writing right down both sides. It's got as far as 'Dear.'",
                   "It's got to the end. It's got to the part that mattered. It's reading it out as fast as it can go, and it isn't stopping for breath.")
    MECHS = [_vuln("Paper Cuts, Four at a Time", first=2), _again("Reads That Line Again", first=4), _spread("Wet Ink", school="shadow", dispel="magic", first=3), _summon("Out of the Folds", "Moth in the Lining", phase=2), _wild("Yours Faithfully")]


# ================================================================ THE TENTH PART
@boss("The Tithe-Man, One in Ten")
class TheTitheMan(WingBoss):
    MECHS = [_drain("Takes His Tenth", school="shadow", first=2), _doom("You're the Tenth", dispel="curse", school="shadow", first=3), _blow("Stamps It Paid", first=4), _reflect("Marks It Return to Sender", first=6)]


@boss("Everybody's Tenth")
class EverybodysTenth(LastOne):
    PHASE_LINES = ("It's found nine more bits of itself, up on the rafters. There's a door in there now, and half a boat, and somebody's still in the boat.",
                   "It's looked down the aisle, at the nine bays. You can see it doing the sum. It's put out something like a hand.")
    MECHS = [_soak("Tenth of an Avalanche", school="frost", first=4), _row("Tenth of a Stampede", first=3), _remove("Put In With the Rest", school="nature", first=5), _summon("Next in the Line", "Tenth Sheep", phase=2), _wild("Wants the Other Nine")]


# ================================================================ THE OLD PAIR
@boss("The Dresser, Who Can't Get It Flat")
class TheDresser(WingBoss):
    MECHS = [_vuln("Takes a Bit Off", first=2), _row("Straight Down the Furrow", first=4), _slow("Dust in Your Lungs", dispel="disease", school="nature", first=3), _wall("Won't Be Hurried", first=6)]


@boss("The Old Pair, Still Grinding")
class TheOldPair(LastOne):
    PHASE_LINES = ("The top one's come up off the bottom one. There's a gap you could walk into, and there's a wind blowing out of it, and it smells of the first bread that anybody ever made.",
                   "They've come together. You can't hear anything else. The floor's going one way, and the roof's going the other, and it's getting lower.")
    MECHS = [_blow("Runner Comes Down", first=3), _hold("Caught in the Groove", school="physical", first=4), _stack("Ground Fine", school="physical", dispel="magic", first=2), _summon("What's Left Over", "Grit That Got in the Bread", phase=2), _wild("Faster Than the River")]
