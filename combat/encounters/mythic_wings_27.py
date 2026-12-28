"""
The mythic wings of Thunvald's four far countries (tools/handbuilt_mythic_wings_27.py, tools/mythic_wings_data_27.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met
on a mythic run, four mechanics on the first and three phases on the last. In a wing no two bosses ask for the same pair of things.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE PATTERN FLOOR
@boss("The Pattern-Maker, Who Only Did Small Ones")
class ThePatternMaker(WingBoss):
    MECHS = [_vuln("Marks Where You'll Break", first=2), _remove("Wipes You Off the Floor", school="physical", first=4), _row("Rules a Line", first=3), _again("Draws It Again, a Bit Smaller", first=5)]


@boss("The Link That Cracked")
class TheLinkThatCracked(LastOne):
    PHASE_LINES = ("The crack's gone right through. It's opened like a mouth, and it's white in there, and there's a noise coming out of it that isn't iron.",
                   "It's straightened itself out. It isn't a link any more. It's a mile of hot iron with a grudge, and it's remembered what it was for.")
    MECHS = [_soak("Lets Go All at Once", school="fire", first=4), _hold("Closes Round You", school="fire", first=3), _stack("Too Hot to Touch", school="fire", dispel="magic", first=2), _summon("Bits Coming Off It", "Off-Cut", phase=2), _wild("Goes With a Bang")]


# ================================================================ WHAT IT'S DREAMING ABOUT
@boss("The Sheep It's Been Counting")
class TheCountedSheep(WingBoss):
    MECHS = [_slow("Getting Sleepy", dispel="magic", school="nature", first=2), _row("Over the Gate and Over You", first=3), _absorb("Eleven Million and Five", school="nature", first=5), _blow("Doesn't Bother With the Gate", first=4)]


@boss("The Summer It Dreams About")
class TheSummerItDreams(LastOne):
    PHASE_LINES = ("It's got hotter. The field's gone white, and the bees have stopped, and there's a crack right across the sky with snow coming in at it.",
                   "Something's turned over, behind the sky. It isn't quite awake. The sun's trying to be in every part of it at the same time, so that it won't be.")
    MECHS = [_spread("Caught the Sun", school="fire", dispel="magic", first=2), _cast("Hottest Day Anybody Remembers", school="fire", first=3), _drain("Drinks the Brook Dry", school="nature", first=5), _summon("Over the Hedge", "Bull From the Next Field", phase=2), _wild("Don't Wake It")]


# ================================================================ THE WARDENS' ROOM
@boss("The Warden Who Kept One")
class TheWardenWhoKeptOne(WingBoss):
    MECHS = [_steal("Has It Out of Your Pocket", first=3), _wall("Stands in Front of It", first=5), _doom("He'll Have to Report You", dispel="curse", school="shadow", first=2), _fix("Lads, a Hand Here", "Warden on His Break", first=4)]


@boss("The Drawing That Finished Itself")
class TheDrawing(LastOne):
    PHASE_LINES = ("It's put you in. You're down in the corner, and it's a fair likeness, and it's just got out the rubber.",
                   "The paper's run out, and it's gone on. There are hills where the wall was. There's a wind, and it smells of grass, and it's drawing the rest of the hut.")
    MECHS = [_remove("Paints You Out", school="arcane", first=4), _row("One Long Stroke", school="arcane", first=2), _spread("Runs in the Wet", school="shadow", dispel="magic", first=3), _summon("Comes Down Off the Hill", "Drawing of a Goat", phase=2), _wild("The Whole View")]


# ================================================================ THE WOOL BASKET
@boss("The Cat Who Got At It")
class TheWoolCat(WingBoss):
    MECHS = [_hold("Between Both Paws", school="physical", first=3), _vuln("Kneads You", first=2), _blow("Off the Top of the Basket", first=4), _reflect("Swears at You", first=6)]


@boss("The Ball of Wool, All of It")
class TheBallOfWool(LastOne):
    PHASE_LINES = ("It's half the size that it was, and the other half's all round you. You can't see the floor. Somewhere under there, something's knitting.",
                   "There's a sleeve. You can see what it was going to be, now, and who for, and they'd have been about as big as the sky.")
    MECHS = [_stack("Wound In", school="physical", dispel="magic", first=2), _soak("Rolls Down the Basket", first=4), _slow("Tangled", dispel="magic", school="nature", first=3), _summon("There's Another One Come Loose", "Loose End", phase=2), _wild("Casts On")]
