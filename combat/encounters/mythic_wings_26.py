"""
The mythic wings of the five countries behind Stenhald's North Door (tools/handbuilt_mythic_wings_26.py, tools/mythic_wings_data_26.py; docs/mythic_design.md). As the others
(combat/encounters/mythic_wings.py): only ever met on a mythic run, four mechanics on the first and three phases on the last. In a wing no two bosses ask for the same pair of things.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE BOWLS
@boss("The Bowl That Was Never Emptied")
class TheFullBowl(WingBoss):
    MECHS = [_spread("Splashes", school="nature", dispel="magic", first=2), _cast("Tells You the Worst Part", school="shadow", first=3), _absorb("Fills Up Again", school="frost", first=5), _doom("You Weren't Meant to Hear That", dispel="curse", school="shadow", first=4)]


@boss("The Rain She Asked For")
class TheRainSheAskedFor(LastOne):
    PHASE_LINES = ("It's coming down on both sides of you, and it isn't touching you. There's a gap in it about the size of a woman in a good dress.",
                   "It's seen that you're not her. It's stopped falling. It's only hanging there, every drop of it, all the way up.")
    MECHS = [_row("In Sheets", school="frost", first=2), _soak("All of It at the One Time", school="frost", first=4), _slow("Soaked to the Bone", dispel="magic", school="frost", first=3), _summon("Drips Off the Roof", "Drop That's Got Something to Say", phase=2), _wild("The Whole Sky of It")]


# ================================================================ THE WINNERS' ROOM
@boss("The Man Who Does the Cups")
class TheManWhoDoesTheCups(WingBoss):
    MECHS = [_stack("Rubs You Down", school="physical", dispel="magic", first=2), _reflect("Shining Like a Mirror", first=4), _remove("Puts You Back on the Shelf", school="arcane", first=5), _blow("Knocks a Cup Off", first=3)]


@boss("Everybody Who Was Ever Right")
class EverybodyWhoWasRight(LastOne):
    PHASE_LINES = ("They've all stood up. They've each got a hand on your shoulder, and they're each telling you where you went wrong.",
                   "Somebody downstairs has started a song. You can see them hear it. They've all turned round to look at the door, and then they've looked at you.")
    MECHS = [_vuln("Shows You Where You Went Wrong", first=2), _cast("I Think You'll Find", school="holy", first=3), _wall("Can't Be Told", first=5), _summon("And in Second Place", "Second Place", phase=2), _wild("Best of Five Hundred")]


# ================================================================ THE BACK OF HIS MIND
@boss("The Name That He Nearly Had")
class TheNearlyName(WingBoss):
    MECHS = [_steal("Takes the Word Out of Your Mouth", first=4), _slow("Um", dispel="magic", school="arcane", first=2), _cast("It's Geoffrey, Isn't It", school="arcane", first=3), _vuln("You've Got One of Those Faces", first=5)]


@boss("What He Came In Here For")
class WhatHeCameInFor(LastOne):
    PHASE_LINES = ("It's gone back out to the passage. It's turned round, and it's come in again, a bit faster, to see if that'd help.",
                   "It's remembered. It's remembered the whole of it. It's stood up straight, and it's four hundred feet tall, and there's no room.")
    MECHS = [_blow("Puts It Down on Top of You", first=2), _again("Now, Where Was It", first=4), _soak("Clears a Shelf", school="physical", first=3), _summon("While It's in Here", "Thing With No Name to It", phase=2), _wild("Never Mind, It's Gone")]


# ================================================================ INSIDE THE BIG ONE
@boss("The Cork")
class TheCork(WingBoss):
    MECHS = [_wall("Swells Up", first=5), _hold("Stoppered", school="physical", first=3), _blow("Pops", first=2), _spread("Bits of Cork in Everything", school="nature", dispel="disease", first=4)]


@boss("The Bolt That Was Too Good to Use")
class TheBestBolt(LastOne):
    PHASE_LINES = ("There's a crack in the glass. It's only a small one. It's stopped pacing, and it's come over, and it's having a look at it.",
                   "It's stopped being careful. You can see your own bones through your glove. It's the most beautiful thing that you've ever been this close to.")
    MECHS = [_row("Corner to Corner", school="nature", first=2), _doom("It's Picked You", dispel="magic", school="nature", first=3), _stack("Hair Standing On End", school="nature", dispel="magic", first=4), _summon("Runs Down the Glass", "Tingle", phase=2), _wild("The Occasion")]


# ================================================================ THE KIT STORE
@boss("The Quartermaster, Who's Got Your Size")
class TheQuartermaster(WingBoss):
    MECHS = [_steal("You'll Have to Hand That In", first=3), _slow("Three Coats at Once", dispel="magic", school="physical", first=2), _reflect("Returned to Stores", first=5), _fix("Get Him Measured", "Uniform, One Size", first=4)]


@boss("The Army That Never Turned Up")
class TheArmyThatNeverCame(LastOne):
    PHASE_LINES = ("The front rank's gone down on one knee. There's nobody in it, and it's done it all together, and it's the best that it's ever been done.",
                   "The back rank's started to run. You can hear eight thousand buckles. They've waited a very long time for somebody to shout 'Charge.'")
    MECHS = [_row("Front Rank, Forward", first=2), _soak("Two Thousand at the Double", first=4), _absorb("Locks Its Shields", school="physical", first=5), _summon("Fall In", "Boots, Left and Right", phase=2), _wild("Never Heard the Order to Stop")]
