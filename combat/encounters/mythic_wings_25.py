"""
The mythic wings of Thunvald's old road and its capital (tools/handbuilt_mythic_wings_25.py, tools/mythic_wings_data_25.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only
ever met on a mythic run, four mechanics on the first and three phases on the last. In a wing no two bosses ask for the same pair of things.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE OUTSIDE OF THE DOOR
@boss("The One Who Knocks")
class TheOneWhoKnocks(WingBoss):
    MECHS = [_blow("Three and Then One", first=3), _slow("Cold Right Through His Coat", dispel="magic", school="frost", first=2), _fix("Is That Somebody?", "Hound That's Not Allowed In", first=4), _absorb("Pulls His Hood Up", school="frost", first=6)]


@boss("The Door That's Never Been Opened")
class TheDoorNeverOpened(LastOne):
    PHASE_LINES = ("There's a crack of light down the side of it. It's as thin as a hair. Everybody inside has stopped talking.",
                   "It's off its top hinge. You can see right in, and there's the table, and there's the lamp, and there isn't anybody there. There hasn't been for a very long time.")
    MECHS = [_reflect("Shut in Your Face", first=5), _doom("They Said It Was the Wind", dispel="curse", school="shadow", first=2), _remove("Left Out on the Step", school="frost", first=4), _summon("Somebody Looks Out", "Somebody at the Window", phase=2), _wild("Bangs in the Wind")]


# ================================================================ THE FIRST GRAVE
@boss("The Dog Who Dug It")
class TheDogWhoDugIt(WingBoss):
    MECHS = [_hold("In You Go", school="physical", first=3), _steal("Off With Your Good Glove", first=5), _row("Dirt Out Behind Him", school="nature", first=2), _vuln("Gets You by the Scruff", first=4)]


@boss("The First One They Ever Put In")
class TheFirstIn(LastOne):
    PHASE_LINES = ("He's standing. He's got a flower behind his ear, and he's looking round at the stones, and he's asked you what they're all for.",
                   "He's seen the barrow. He's understood it, all at once, all of the ones who came after. The ground's gone soft right up to the ring.")
    MECHS = [_stack("Grown Over", school="nature", dispel="magic", first=2), _soak("Ground Settles", school="nature", first=4), _again("Asks You Again What Year It Is", first=5), _summon("They'd Like to Be Near Him", "Bearer With No Handles", phase=2), _wild("Everybody Gets Up")]


# ================================================================ UNDER THE TABLE
@boss("The Hound Who's Had All of Them")
class TheBoneHound(WingBoss):
    MECHS = [_absorb("He's Got a Bone", school="physical", first=5), _vuln("Down to the Marrow", first=2), _spread("Dribbles on Everybody", school="nature", dispel="disease", first=3), _blow("Sits on You", first=4)]


@boss("What's Been Holding On to Their Ankles")
class HoldingTheirAnkles(LastOne):
    PHASE_LINES = ("It's let go of one of them. There's a crash, a long way overhead, and somebody's said, 'Oh.' It's got a hand free.",
                   "It's let go of all of them. There are chairs going back, all the way up the table, and it's holding on to you instead, with everything it's got.")
    MECHS = [_hold("Got You by the Ankle", school="shadow", first=2), _drain("Takes the Warmth Out of You", school="shadow", first=4), _row("Sweeps Under the Bench", first=3), _summon("Somebody's Dropped Something", "Dropped Drumstick", phase=2), _wild("Don't Go")]
