"""
The eighth eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_8.py, tools/mythic_wings_data_8.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE KITE
@boss("Tazul, Who Kept On Climbing")
class Tazul(WingBoss):
    MECHS = [_steal("Kicks Out Your Foothold", first=4), _blow("Swings In From the Drop"), _spread("Thin-Air Fever", school="nature", dispel="disease", first=2), _cast("Calls Down the Storm", school="nature", first=6)]


@boss("The Wind at the Top of It")
class TheKitesWind(LastOne):
    PHASE_LINES = ("It's found some more of itself, on the other side of the mountain.", "It drops, all at once, and everything's still. It's only drawing breath.")
    MECHS = [_soak("Takes the Snow Off the Summit"), _remove("Has You Off the Edge", school="physical", first=4), _slow("Takes Your Breath", dispel="magic", school="nature", first=2), _summon("Out of the Cold Side", "Breath of the Mountain", phase=2), _wild("Nothing Left to Hold")]


# ================================================================ THE FEATHER
@boss("The Bird That Came Back for It")
class TheBird(WingBoss):
    MECHS = [_remove("Carries You Out Over the Drop", school="physical", first=4), _row("One Beat of Both Wings", first=5), _reflect("Turns on the Wind", first=6), _vuln("Talons in the Shield Arm")]


@boss("The Long Way Down")
class TheLongWay(LastOne):
    PHASE_LINES = ("The nest's moving. There's a good deal living in it, and it's woken up.", "You can hear the wind go up a note. It's nearly over, one way or the other.")
    MECHS = [_blow("The Bottom, All at Once"), _doom("You'll Land Eventually", school="shadow", dispel="curse", first=2), _steal("Upside Down", first=6), _summon("Out of the Straw", "Roost Mite", phase=2), _wild("Falling Faster")]


# ================================================================ THE CHAPEL OF STUBS
@boss("Sister Wane, Who Reads the Names")
class SisterWane(WingBoss):
    MECHS = [_cast("Reads Your Name Out", school="shadow", first=5), _row("Swings the Long Taper", school="fire", first=4), _absorb("Sealed in Wax", school="fire", first=6), _vuln("Hot Wax on the Shield Arm")]


@boss("The Dark Between the Candles")
class TheDarkBetween(LastOne):
    PHASE_LINES = ("There's a hundred little threads of smoke going up. They're all leaning the same way.", "There's one candle lit in the whole chapel. It isn't one that you'd have noticed.")
    MECHS = [_soak("All of Them Go Out", school="shadow"), _hold("Somebody You Miss", school="shadow", first=4), _reflect("Nothing to Hit", first=5), _summon("What's Left of the Light", "Smoke That's Lost Its Candle", phase=2), _wild("The Last Candle")]


# ================================================================ THE SPECTACLES
@boss("Orrin's Apprentice, Still Looking")
class TheApprentice(WingBoss):
    MECHS = [_blow("Throws the Lantern", school="fire"), _slow("Soot in Your Throat", dispel="disease", school="nature", first=2), _again("Looks There Again", first=5), _spread("Lamp Oil", school="fire", dispel="magic", first=4)]


@boss("The Watch-Book of the Last Night")
class ThePageHeWasOn(LastOne):
    PHASE_LINES = ("The page turns, and there's a cloud of moths out of the binding.", "It's got to the last line, and there isn't any more, and it's turning over anyway.")
    MECHS = [_remove("Shut Inside It", school="physical", first=4), _doom("Your Name Under Theirs", school="arcane", dispel="magic", first=2), _row("Every Page at Once", first=5), _summon("Out of the Binding", "Store-Room Moth", phase=2), _wild("The Last Page")]


# ================================================================ THE BLOT
@boss("Everything That Was Crossed Out")
class CrossedOut(WingBoss):
    MECHS = [_reflect("Says It Back to You", first=5), _steal("Draws a Line Through You", first=4), _stack("Ink in the Works", school="shadow", dispel="magic", first=2), _row("Runs On to the Next Line", first=6)]


@boss("The Word That Was Never Put Down")
class TheUnwritten(LastOne):
    PHASE_LINES = ("It's running down off the page in long black threads, and every one of them's got a bit of somebody's name in it.", "There's a letter, and there's another letter. It's started to write itself.")
    MECHS = [_cast("Kept, or Not", school="arcane", first=5), _blow("The Whole Weight of It"), _hold("The Pen on the Paper", school="arcane", first=4), _summon("Runs Down the Page", "Drip Off the Nib", phase=2), _wild("The Last Letter")]


# ================================================================ THE NEXT ONE
@boss("The Governess")
class TheGoverness(WingBoss):
    MECHS = [_wall("Stands Up Very Straight", first=6), _row("Six Arms, One Row", first=4), _doom("Written in the Little Book", school="nature", dispel="poison", first=2), _cast("Calls the Next One", school="nature", first=5)]


@boss("The Princess, Ever So Pleased to Meet You")
class ThePrincess(LastOne):
    PHASE_LINES = ("She's called for them. She's never had to before, and they've come very fast.", "You're going. Nobody'd told her that people go.")
    MECHS = [_remove("Never Going to Let You Go", school="physical", first=4), _soak("Can't Keep Still"), _absorb("Royal Jelly", school="nature", first=6), _summon("Calls the Guard", "Nursery Footguard", phase=2), _wild("Don't Go")]


# ================================================================ THE WAX SEAL
@boss("The Notary, Witnessing")
class TheNotary(WingBoss):
    MECHS = [_doom("Sign Here, and Here", school="shadow", dispel="curse", first=2), _blow("The Big Stamp", school="shadow"), _hold("Tied Up in Red Tape", school="shadow", first=4), _steal("Turned Away at the Door", first=6)]


@boss("The Eighth Founder")
class TheEighthFounder(LastOne):
    PHASE_LINES = ("They're coming in through the brickwork, with their pens and their lists. They'd been paid to see that he stayed put.", "There's a chair, with an eight on the back. He's picked it up.")
    MECHS = [_vuln("Hammers on the Table"), _row("Turns the Table Over", first=5), _spread("Hot Wax, Everywhere", school="fire", dispel="magic", first=2), _summon("Point of Order", "Clerk to the Dead", phase=2), _wild("He Will Be Heard")]


# ================================================================ THE CARAVANSERAI
@boss("The Caravan Master, Waiting for Morning")
class TheCaravanMaster(WingBoss):
    MECHS = [_blow("The Curved Knife"), _wall("Bars the Gate", first=6), _slow("Sand in the Water", dispel="disease", school="nature", first=2), _again("It Isn't Light Yet", first=5)]


@boss("The Dune That Came Down")
class TheDune(LastOne):
    PHASE_LINES = ("There are hands coming up through the sand. They'd been asleep.", "The roof's going. The lamps go under, one after another, all the way down the wall.")
    MECHS = [_soak("Comes Down"), _remove("Up to Your Neck", school="physical", first=4), _stack("Sand in Your Lungs", school="nature", dispel="disease", first=2), _summon("They Wake Up", "Drover Under the Sand", phase=2), _wild("The Roof Goes")]
