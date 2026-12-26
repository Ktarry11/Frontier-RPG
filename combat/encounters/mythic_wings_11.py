"""
The eleventh mythic wings' bosses (tools/handbuilt_mythic_wings_11.py, tools/mythic_wings_data_11.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE HALL OF BEATEN KINGS
@boss("Grub, Who Counts the Kings")
class Grub(WingBoss):
    MECHS = [_steal("Put in the Wrong Pile", first=6), _row("Turns the Table Over on You", first=4), _again("Loses Count", first=5), _stack("Bone Splinters", school="physical", dispel="bleed", first=2)]


@boss("Gordok, the First One")
class Gordok(LastOne):
    PHASE_LINES = ("They've got up off the spikes to see it. They're cheering, and it isn't for you.", "He's stopped laughing. He's thrown the chair away, so that he's got both hands.")
    MECHS = [_soak("Stamps the Marble Flat"), _vuln("King Hit, Backhand"), _remove("Sat On", school="physical", first=4), _summon("Come and Watch This", "King for a Week", phase=2), _wild("Bored Again")]


# ================================================================ THE LOCKED GARDEN
@boss("Under-Gardener Pellas, Ten Thousand Springs")
class UnderGardenerPellas(WingBoss):
    MECHS = [_vuln("Shears Through the Strap"), _hold("Tied Up to Grow Straight", school="physical", first=4), _spread("Greenfly Powder", school="nature", dispel="poison", first=2), _wall("Behind the Hedge", first=6)]


@boss("The Rose She Named After Herself")
class TheRoseSheNamedAfterHerself(LastOne):
    PHASE_LINES = ("There are roses coming over the wall, hundreds of them, all as red as paint. They want to see who it's talking to.", "It's started to drop its petals. It's never done that before, and it's looking at you as if you'd said something.")
    MECHS = [_soak("All of It Opens at Once", school="nature"), _doom("Pressed Between Two Petals", school="nature", dispel="poison", first=2), _reflect("Thorns All the Way Down", first=5), _summon("The Whole Wall's Awake", "Climbing Rose", phase=2), _wild("Tell It That It's Lovely")]


# ================================================================ UNDERNEATH
@boss("Aelthir, Who Lay Down First")
class Aelthir(WingBoss):
    MECHS = [_slow("Dead Asleep", dispel="magic", school="arcane", first=2), _steal("Falls Out of Your Dream", first=5), _absorb("Under Ten Blankets", school="arcane", first=6), _cast("Says Your Line for You", school="arcane", first=4)]


@boss("Who They Were Talking To")
class WhoTheyWereTalkingTo(LastOne):
    PHASE_LINES = ("The beds have started to come down out of the dark, one after another, very quietly, like snow.", "It's stopped asking. It's telling you now, and it's in your voice, and it's getting to the part that you'd left out.")
    MECHS = [_soak("Turns the Whole Night Over", school="shadow"), _reflect("You Said That Already", first=5), _doom("What You Didn't Say", school="shadow", dispel="curse", first=2), _summon("They've All Come Down", "Sleeper Who Went All the Way Down", phase=2), _wild("Tell It the Beginning")]


# ================================================================ THE HOUSE WITH A LIGHT ON
@boss("Bramble, a Very Good Dog")
class Bramble(WingBoss):
    MECHS = [_blow("Knocks You Flat, Tail Going"), _row("Three Times Round the Orchard", first=5), _remove("Has You by the Ankle", school="physical", first=4), _spread("Fleas Off a Good Dog", school="nature", dispel="disease", first=2)]


@boss("The Girl Who Waved")
class TheGirlWhoWaved(LastOne):
    PHASE_LINES = ("The whole lane's lit up. The moon's come down to see who's visiting, and it's brought some of itself.", "'I only waved,' she says, very quietly, and the light goes white. 'I only ever waved.'")
    MECHS = [_hold("One More Cup of Tea", school="arcane", first=4), _cast("Every Light in the House", school="arcane", first=5), _stack("Moonstruck", school="arcane", dispel="magic", first=2), _summon("Look Who's Here", "Moonbeam Looking for Somebody", phase=2), _wild("Don't Go Home")]


# ================================================================ THE HANDMAIDENS' GALLERY
@boss("Chamber-Guard Veloran, Faithful")
class ChamberGuardVeloran(WingBoss):
    MECHS = [_wall("Bars the Door Again", first=6), _blow("Glaive, End Over End"), _reflect("Every Mirror in the Hall", first=5), _slow("Water Over Your Shoes", dispel="magic", school="frost", first=2)]


@boss("Azenda, First Lady of the Bath")
class Azenda(LastOne):
    PHASE_LINES = ("They've all put down what they were doing. There are forty of them, and they've each got one shoe off.", "There's a crack in the glass. It's as thin as a hair, and it's going all the way up.")
    MECHS = [_remove("Laced In and Left", school="physical", first=4), _soak("Glass Gives Way", school="frost"), _spread("Powder and Paint", school="arcane", dispel="magic", first=2), _summon("Ladies, to the Door", "Handmaiden, Still in Her Pearls", phase=2), _wild("Hammers Until Morning")]


# ================================================================ THE MORNING AFTER
@boss("Old Corvaren, Putting Out the Lamps")
class OldCorvaren(WingBoss):
    MECHS = [_slow("Smoke Off the Wick", dispel="magic", school="fire", first=2), _steal("Goes Out Like a Lamp", first=5), _blow("Drops the Whole Ladder"), _absorb("Behind the Last Lamp", school="holy", first=6)]


@boss("The Morning That Came")
class TheMorningThatCame(LastOne):
    PHASE_LINES = ("There are shutters opening, all down the street. They've come out in their slippers to see what a lovely day it is.", "The light's gone white. There's a sound, a long way off, and it's coming this way, and it's the sea.")
    MECHS = [_soak("Up Over the Wall", school="fire"), _spread("Light in Every Window", school="holy", dispel="magic", first=2), _cast("Burns Off the Dew", school="fire", first=5), _summon("What Was That Noise", "Neighbor in a Dressing Gown", phase=2), _wild("What's Behind It")]


# ================================================================ THE GENERAL'S ROOMS
@boss("Colonel-Adjutant Iven Marr")
class ColonelAdjutantIvenMarr(WingBoss):
    MECHS = [_steal("Transferred North", first=6), _cast("Reads the Standing Order", school="arcane", first=5), _vuln("Saber Under the Arm"), _row("Clears the Map Table", first=4)]


@boss("The Armor She Left Standing")
class TheArmorSheLeftStanding(LastOne):
    PHASE_LINES = ("The dust sheets have all come off. There was somebody sitting in every one of those chairs.", "The light behind the visor's gone white. It's got one hand up to the side of its helmet, as if it was listening to somebody a very long way off.")
    MECHS = [_blow("The Blade That Isn't There", school="arcane"), _wall("Closes the Visor", first=6), _doom("Told You Something in Confidence", school="arcane", dispel="magic", first=2), _summon("Officers of the Watch", "Lancer Who Didn't Go North", phase=2), _wild("Hold Until She's Back")]


# ================================================================ SURVEY CAMP NINE
@boss("Leota, Who Kept the Stove Lit")
class Leota(WingBoss):
    MECHS = [_spread("Boiling Broth", school="fire", dispel="magic", first=2), _absorb("Under the Big Table", school="physical", first=6), _row("Swings the Stockpot", first=4), _steal("Sends You Out for Water", first=5)]


@boss("The Voice on the Line")
class TheVoiceOnTheLine(LastOne):
    PHASE_LINES = ("There are lamps coming, down the slope, in a line. They're walking very slowly, and they've all got their helmets on.", "It's stopped doing the voices. It's got one of its own, and it's never used it before. It says, 'Stay.'")
    MECHS = [_cast("Rings Every Lamp in the Camp", school="fire", first=5), _reflect("In Your Own Voice", first=6), _stack("Talked Into It", school="shadow", dispel="magic", first=2), _summon("Somebody's Come to Help", "Surveyor, Still in His Boots", phase=2), _wild("Don't Hang Up")]
