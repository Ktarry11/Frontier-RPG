"""
The mythic wings of Thunvald's far north (tools/handbuilt_mythic_wings_28.py, tools/mythic_wings_data_28.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met
on a mythic run, four mechanics on the first and three phases on the last. In a wing no two bosses ask for the same pair of things.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _cast, _doom, _reflect, _slow, _soak, _spread, _stack, _summon, _vuln
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE TIN ROOM
@boss("The Label-Painter, Who'd Never Seen Her")
class TheLabelPainter(WingBoss):
    MECHS = [_vuln("Puts an Outline Round You", first=2), _spread("Wet Paint", school="arcane", dispel="magic", first=3), _reflect("Paints You Smiling", first=5), _again("Nine Hundred a Day", first=4)]


@boss("The Whale on the Label")
class TheWhaleOnTheLabel(LastOne):
    PHASE_LINES = ("One corner's come unstuck. It's curling up off the floor, and there's only paste behind it, and it's still smiling.",
                   "It's jumped, and it hasn't come down. There are nine hundred of them up there now, all going over the same moon, and every one of them's looking at you.")
    MECHS = [_soak("Jumps Over the Moon, and Misses", school="arcane", first=4), _row("All Along the Shelf", first=2), _stack("Pasted Down", school="nature", dispel="magic", first=3), _summon("Off the End of the Line", "Tin With Its Lid Up", phase=2), _wild("Best Quality")]


# ================================================================ THE PIPE LOFT
@boss("The Organist, Who Played Her to Sleep")
class TheOrganist(WingBoss):
    MECHS = [_slow("Ever So Drowsy", dispel="magic", school="arcane", first=2), _doom("Holds the Note", dispel="magic", school="arcane", first=3), _fix("More Wind, Please", "Keeper of the Bellows", first=4), _absorb("Pulls Out Every Stop", school="arcane", first=5)]


@boss("The Lullaby, Which Nobody Finished")
class TheLullaby(LastOne):
    PHASE_LINES = ("It's got to the place where it stops. It's stopped. You can hear all three of them breathing in, and it's gone right back to the beginning, a good deal louder.",
                   "The pipes have joined in by themselves, all seven, and the floor's rocking. You've got to be awake. It's very important that you're awake.")
    MECHS = [_hold("Rocks You in Its Arms", school="arcane", first=3), _cast("Hush, Now", school="arcane", first=2), _drain("The Verse About the Sea", school="arcane", first=5), _summon("Somebody Takes the Top Line", "Very High Note", phase=2), _wild("Round Again From the Beginning")]


# ================================================================ NUMBER THREE
@boss("Number Two, Who Hasn't Finished")
class NumberTwo(WingBoss):
    MECHS = [_cast("And That Brings Me to My Second Point", school="arcane", first=2), _slow("Your Eyes Are Closing", dispel="magic", school="arcane", first=3), _row("Hands Out the Notes", first=4), _stack("Heading by Heading", school="arcane", dispel="magic", first=5)]


@boss("Number Three, Who Asked for More Time")
class NumberThree(LastOne):
    PHASE_LINES = ("\"No, no, I *had* it!\" All of the clocks have started. They're all going, and they're all going at a different speed, and the chairs have begun to shuffle in.",
                   "He's stood up. It's the first time, and his knees go off like two shots. \"I remember,\" he says. \"I was going to ask if I could *go*.\"")
    MECHS = [_soak("Time's Nearly Up", school="arcane", first=4), _doom("The Longest Moment of Your Life", dispel="magic", school="arcane", first=2), _vuln("Loses His Thread, and Yours", first=3), _summon("Somebody Fetch a Chair", "Chair You Weren't Offered", phase=2), _wild("It All Comes Back to Him")]
