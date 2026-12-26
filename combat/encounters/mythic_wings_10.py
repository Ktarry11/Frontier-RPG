"""
The tenth mythic wings' bosses (tools/handbuilt_mythic_wings_10.py, tools/mythic_wings_data_10.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE SIGNAL LOFT
@boss("Signalman Peder Lunt")
class SignalmanPederLunt(WingBoss):
    MECHS = [_slow("Lamp in the Eyes", dispel="magic", school="holy", first=2), _cast("Every Shutter Open", school="fire", first=5), _steal("Sent Down the Ladder", first=6), _blow("Brings the Lever Round")]


@boss("Every Answer They Never Got")
class EveryAnswerTheyNeverGot(LastOne):
    PHASE_LINES = ("The door's gone in. There are three of the garrison in it, and one of them's picked up a sheet, and he's reading it.", "It isn't angry. It's only got louder. It's a whole season of somebody saying that they're coming.")
    MECHS = [_hold("Made to Read Them", school="arcane", first=4), _spread("A Thousand Small Cuts", school="physical", dispel="bleed", first=2), _absorb("Folds Itself Up", school="arcane", first=6), _summon("Message for the Castellan", "Runner With Nowhere to Run", phase=2), _wild("All of Them at Once")]


# ================================================================ THE NINTH PIER
@boss("Foreman Idris Cole, Nine Short")
class ForemanIdrisCole(WingBoss):
    MECHS = [_wall("Puts His Back Against It", first=6), _vuln("Maul on the Collarbone"), _spread("Lamp Black", school="nature", dispel="disease", first=2), _row("Kicks the Trestle Over", first=4)]


@boss("The Weight of the Wall")
class TheWeightOfTheWall(LastOne):
    PHASE_LINES = ("There's a crack like a gun. The crutch has gone.", "It's stopped creaking. You'd liked it a good deal better when it was creaking.")
    MECHS = [_soak("Comes Down an Inch"), _remove("Pinned Under a Beam", school="physical", first=4), _stack("Bearing Down", school="physical", dispel="magic", first=2), _summon("Something's Given Way", "Creak in the Roof", phase=2), _wild("Another Inch")]


# ================================================================ THE TENTH HULL
@boss("The Diver They Didn't Pull Up")
class TheDiverTheyDidnTPullUp(WingBoss):
    MECHS = [_hold("Line Round Your Throat", school="physical", first=4), _blow("Both Lead Boots"), _slow("Black Water", dispel="magic", school="frost", first=2), _again("Tugs Twice", first=5)]


@boss("Tomas Rake, Cut Loose")
class TomasRake(LastOne):
    PHASE_LINES = ("There are feet on the deck over your head. They've been waiting for somebody to call them.", "The whole ship's groaned, and she's settled. It's up to your chest now. He laughs.")
    MECHS = [_steal("Asks You for This One", first=6), _row("Swings Across the Cabin", first=5), _stack("Drowning by Inches", school="frost", dispel="magic", first=2), _summon("All Hands, Hull Ten", "Tenth Hull Deckhand", phase=2), _wild("She's Going Down")]


# ================================================================ THE KEEL BAY
@boss("Master Shipwright Tobias Anvil")
class MasterShipwrightTobiasAnvil(WingBoss):
    MECHS = [_remove("Bolted to the Bench", school="physical", first=4), _row("Swings the Whole Beam", first=5), _stack("Hot Pitch on the Skin", school="fire", dispel="magic", first=2), _wall("Behind the Steam Chest", first=6)]


@boss("The Limb They Laid Her On")
class TheLimbTheyLaidHerOn(LastOne):
    PHASE_LINES = ("There's green coming up between the plates. It's going up the walls, and it's found the portholes.", "The floor's moved. The whole of the Rootcutter's come round, a few degrees, in her cradle.")
    MECHS = [_soak("All of the Bands Go", school="nature"), _absorb("Bark Closes Up", school="nature", first=6), _doom("Taken Root in You", school="nature", dispel="poison", first=2), _summon("Up Through the Deck", "Green Shoot Through the Plates", phase=2), _wild("Turns the Ship")]


# ================================================================ THE BITTER SPRING
@boss("Khur, Who Carried the Water")
class Khur(WingBoss):
    MECHS = [_blow("Yoke Across the Back"), _row("Tips the Whole Trough", school="nature", first=5), _steal("Drives You Off the Path", first=6), _slow("Dry-Mouthed", dispel="disease", school="nature", first=2)]


@boss("What Fell In the Spring")
class WhatFellInTheSpring(LastOne):
    PHASE_LINES = ("There are hooves on the gravel. They can smell it. They've been told not to come up here, and they've come.", "The water's boiling, and it's still as clear as glass. You can see all of it now.")
    MECHS = [_soak("Turns Over in the Water", school="shadow"), _spread("One Sip", school="nature", dispel="poison", first=2), _hold("Arm Out of the Spring", school="physical", first=4), _summon("They've Come to Drink", "Thirst-Mad Centaur", phase=2), _wild("It Remembers Burning")]


# ================================================================ THE PRISONERS' DECK
@boss("Doctor Emmeline Voight, Below")
class DoctorEmmelineVoight(WingBoss):
    MECHS = [_absorb("Table Between You", school="physical", first=6), _doom("Down for the Morning List", school="nature", dispel="poison", first=2), _vuln("Knows Where the Tendon Is"), _cast("Hot Iron", school="fire", first=5)]


@boss("Captain Matthias Oram, Nineteen Years")
class CaptainMatthiasOram(LastOne):
    PHASE_LINES = ("There's a rattle, all down the deck. They've stood up. They don't know who you are, either.", "He's got his hand flat on the timber. The whole ship's heeled over, and she's done it because he asked.")
    MECHS = [_blow("Nineteen Years of It"), _wall("Back to the Bulkhead", first=6), _row("Chain Across the Deck", first=5), _summon("On Your Feet, Lads", "Pressed Hand, Chained", phase=2), _wild("Takes Her Back")]


# ================================================================ THE FAR LANDING
@boss("The Ferryman of the Lake")
class TheFerrymanOfTheLake(WingBoss):
    MECHS = [_remove("Sat Down in the Boat", school="physical", first=4), _blow("Pole in the Chest"), _again("Rings for the Next One", first=5), _row("Turns the Boat Over", school="fire", first=6)]


@boss("Who the Boat Was For")
class WhoTheBoatWasFor(LastOne):
    PHASE_LINES = ("The line's moved up. They've been waiting for so long, and they're holding out their coppers, and they don't mind who's in front.", "It's put one foot on this side of the lake. It's never had to come and fetch them before.")
    MECHS = [_soak("Kneels on the Landing", school="fire"), _stack("Turning to Stone", school="fire", dispel="magic", first=2), _reflect("Smooth as Black Glass", first=5), _summon("Next in the Line", "Passenger, All Ash", phase=2), _wild("Nine Thousand in an Afternoon")]


# ================================================================ THE CLEAN DEN
@boss("Den-Mother Ursha, Sweeping Up")
class DenMotherUrsha(WingBoss):
    MECHS = [_hold("Won't Put You Down", school="physical", first=4), _row("Sweeps the Lot of You Out", first=5), _absorb("Fur Three Winters Thick", school="physical", first=6), _spread("Warm Milk", school="nature", dispel="poison", first=2)]


@boss("The Root That Was Kind to Her")
class TheRootThatWasKindToHer(LastOne):
    PHASE_LINES = ("They're getting up out of the straw. They're smiling. There's a small green shoot behind every one of their ears.", "It's stopped singing. You hadn't noticed how loud it was. It says, in a great many voices, that it'd only wanted everybody to stay.")
    MECHS = [_steal("Tucked In", first=6), _doom("Sleepy", school="nature", dispel="poison", first=2), _cast("The Whole Song", school="nature", first=5), _summon("Calls Them In for Supper", "Furbolg Who Doesn't Want to Leave", phase=2), _wild("Everybody Home")]
