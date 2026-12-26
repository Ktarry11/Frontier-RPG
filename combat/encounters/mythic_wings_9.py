"""
The ninth mythic wings' bosses (tools/handbuilt_mythic_wings_9.py, tools/mythic_wings_data_9.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE LOW-TIDE STAIR
@boss("Sesska, Who Reads the Tide")
class Sesska(WingBoss):
    MECHS = [_cast("Calls the Water Back", school="frost", first=5), _slow("Up to the Waist", dispel="magic", school="frost", first=2), _absorb("Wrapped in the Tide", school="frost", first=6), _row("Wave Down the Stair", school="frost", first=4)]


@boss("What the Shrine Was Facing")
class WhatTheShrineWasFacing(LastOne):
    PHASE_LINES = ("It's shifted, and there's water coming in. The ones who stayed down here have started to sing.", "It's opened the other eye.")
    MECHS = [_soak("Lifts Its Hand Off the Floor"), _remove("Held Under", school="physical", first=4), _stack("Something It Dreamed", school="shadow", dispel="magic", first=2), _summon("They've Come to Sing to It", "Barnacle Pilgrim", phase=2), _wild("Both Eyes")]


# ================================================================ THE GRANARY OF VEYL
@boss("Alderman Pell, Who Barred the Door")
class AldermanPell(WingBoss):
    MECHS = [_wall("Holds the Door", first=6), _blow("Brings the Bar Down"), _steal("Counts You In", first=5), _vuln("Shoves You Into the Wall")]


@boss("The Four Hundred")
class TheFourHundred(LastOne):
    PHASE_LINES = ("Some of them have come away from the rest, and they're feeling about for somebody to hold.", "The floor's tipped the other way. They're all sliding, and they've taken you with them.")
    MECHS = [_soak("The Whole Floor Tips"), _hold("Dozens of Hands", school="physical", first=4), _spread("Corn Dust", school="nature", dispel="disease", first=2), _summon("Somebody's Got Loose", "Miller's Boy, Still Holding On", phase=2), _wild("Nobody Lets Go")]


# ================================================================ THE EMPTY CHAIR
@boss("Mistress Aluneth, Dinner for Nine")
class MistressAluneth(WingBoss):
    MECHS = [_spread("Boiling Fat", school="fire", dispel="magic", first=2), _blow("Cleaver Through the Block"), _again("The Bell Rings Again", first=5), _cast("Everything Off the Fire at Once", school="fire", first=6)]


@boss("The Guest in the Ninth Chair")
class TheGuestInTheNinthChair(LastOne):
    PHASE_LINES = ("It's rung the bell. They've come running with the next course, and they won't look at it.", "It's stood up. It's a good deal taller than the room, and the room's started to go down.")
    MECHS = [_steal("Asks You to Sit by It", first=6), _doom("You'll Be Staying", school="shadow", dispel="curse", first=2), _reflect("Says It With Your Face", first=5), _summon("Rings for the Staff", "Footman With Nine Plates", phase=2), _wild("The Garden Goes Up Past the Glass")]


# ================================================================ THE BOTTOM OF THE DIG
@boss("The Digger That Got There")
class TheDiggerThatGotThere(WingBoss):
    MECHS = [_remove("Packed Into the Spoil", school="physical", first=4), _row("Clears the Whole Face", first=5), _wall("Backs Into the Tunnel", first=6), _stack("Rock Dust", school="nature", dispel="disease", first=2)]


@boss("What Knocked From the Other Side")
class WhatKnockedFromTheOtherSide(LastOne):
    PHASE_LINES = ("It's stopped knocking. They've come up out of the rock on both sides of you, and they aren't looking at you at all, they're looking at the door.", "There's a line of light down the middle of the black. It's very thin, and there's a finger in it.")
    MECHS = [_soak("The Whole Wall Rings", school="shadow"), _hold("Only Wants a Word", school="shadow", first=4), _doom("You've Been Heard", school="shadow", dispel="curse", first=2), _summon("Calls Its Diggers", "Sapper of the Last Turn", phase=2), _wild("The Door Opens a Crack")]


# ================================================================ THE ASKING ROOM
@boss("The Clerk of the Thirteenth Seat")
class TheClerkOfTheThirteenthSeat(WingBoss):
    MECHS = [_doom("Your Name at the Bottom", school="shadow", dispel="curse", first=2), _reflect("Read It Again", first=5), _blow("Brings the Gavel Down", school="shadow"), _steal("Moved to Another Seat", first=4)]


@boss("What the Circle Asked For")
class WhatTheCircleAskedFor(LastOne):
    PHASE_LINES = ("There's a chain gone, back in the kennel, and then there's another one.", "The moon's right down in the room with you. It's white, and there isn't anywhere that it doesn't reach.")
    MECHS = [_remove("Dragged Round the Ring", school="physical", first=4), _vuln("Teeth in the Shield Arm"), _soak("Moon Comes Down the Well", school="arcane"), _summon("Lets the Kennel Out", "Hound From the Kennel", phase=2), _wild("Nobody Runs")]


# ================================================================ THE VOLUNTEERS' WARD
@boss("Matron Vail, on Her Rounds")
class MatronVail(WingBoss):
    MECHS = [_spread("Ward Fever", school="nature", dispel="disease", first=2), _hold("Strapped to the Bed", school="physical", first=4), _cast("Doubles the Dose", school="nature", first=5), _vuln("Needle in the Shoulder")]


@boss("The Volunteer in Bed Forty")
class TheVolunteerInBedForty(LastOne):
    PHASE_LINES = ("There's a creak, and there's another creak, all the way down the ward.", "He's looking at his hands. 'Is it working?' he says. 'Tell them that it's working.'")
    MECHS = [_soak("Can't Hold It In", school="nature"), _stack("Whatever He's Got", school="nature", dispel="disease", first=2), _absorb("Heals Over", school="nature", first=5), _summon("They've All Sat Up", "Volunteer, Bed Eleven", phase=2), _wild("Fortieth Dose")]


# ================================================================ THE KINGS' ROW
@boss("Ingrith, Who Held the Row")
class Ingrith(WingBoss):
    MECHS = [_wall("Locks Her Shield", first=6), _row("Rides Down the Line", first=4), _blow("Overhead, With All of It"), _slow("Cold of the Barrow", dispel="magic", school="frost", first=2)]


@boss("King Halvard, Who Stopped the Song")
class KingHalvard(LastOne):
    PHASE_LINES = ("There's a scrape of stone, all down the row. They've put their hands on their swords.", "It's very faint, and it's coming up through the floor. Somebody's singing. He's put his hands over his ears.")
    MECHS = [_cast("Nobody Is to Sing", school="frost", first=5), _remove("Chained in Below", school="physical", first=4), _spread("Rime Down the Row", school="frost", dispel="magic", first=2), _summon("Kings, Get Up", "Shield-Brother of the Row", phase=2), _wild("Shuts the Door")]


# ================================================================ THE ROOM IT GOT RIGHT
@boss("The Under-Librarian It Grew")
class TheUnderLibrarianItGrew(WingBoss):
    MECHS = [_steal("Escorted From the Building", first=6), _reflect("Repeats What You Said", first=5), _stack("Threads Under the Skin", school="nature", dispel="disease", first=2), _row("Pulls the Whole Shelf Over", first=4)]


@boss("Somebody It Remembered")
class SomebodyItRemembered(LastOne):
    PHASE_LINES = ("The books have started to open, all round the room, and there's a face in every one of them. They're all hers.", "She's put the book down. 'It's dark,' she says, in a voice that isn't quite a voice, 'and I don't think that they're coming.'")
    MECHS = [_hold("Stay and Listen", school="nature", first=4), _cast("Reads You the Last Page", school="arcane", first=5), _doom("It Wants to Keep You", school="nature", dispel="disease", first=2), _summon("Grows You Somebody to Talk To", "Borrowed Face", phase=2), _wild("The Ninth Day")]
