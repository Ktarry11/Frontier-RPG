"""
The sixth eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_6.py, tools/mythic_wings_data_6.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  The Hob                     Full Flame (brace); Singed, stacks on the back row (magic); Pan Handle: somebody's held (burst them free); Boils Over, a row (brace)
  The Whistle                 The First Note (all brace); Steamed, slows the healer (magic); from 65%, scalds (kill them); from 30%, it's going off. Lid On, a wall (stop hitting so hard)
  The Doorman                 Point First (brace); Checks You In takes a next turn (be braced); Soaked Through to the Skin, jumping (disease); Have You Wiped Your Feet, a cast (interrupt it)
  The Storm                   Struck Twice (brace); Under the Wrong Tree, a doom (magic); from 65%, rain (kill it); from 30%, it's out. Inside Out sends spells back (hold them)
  The Short-Order Cook        Cracked on the Edge (brace); Salt in It, stacks on the tank (cover them); Order Up gives her her health back (interrupt her); All Six at Once, a row (brace)
  The Fifth                   Falls Over on Everybody (all brace); Runny, stacks on the back row (disease); from 65%, soldiers (kill them); from 30%, it's all over the pan. Hungry takes health from whoever's lowest
  The Apprentice              Reads It Out, a cast (interrupt it); Rubbed Out, a doom (curse); Holds Up the Book sends spells back (hold them); Candle Goes Over, a row (brace)
  The One Who Came Instead    Has a Look (brace); Sits on You: somebody's held (magic); from 65%, imps (kill them); from 30%, it's working out how to get home. Got Your Name Wrong slows the healer (curse)
  The Gnawer                  Won't Let Go: somebody's held (burst them free); Shakes Its Head (brace); Bitten to the Bone, stacks on the tank (cover them); Buries You takes a next turn (be braced)
  The Wish                    What You Asked For, a doom (curse); Be Careful, spells come back (hold them); from 65%, gnawers (kill them); from 30%, everybody's wishing. It Came True (all brace)
  The Lodger                  Falls on You (brace); Shhh slows the healer (curse); One for the Road gives him his health back (interrupt him); Cabbage and Beer, jumping (disease)
  The Landlady                Out You Go (brace); Rent's Due, a doom (magic); from 65%, tenants (kill them); from 30%, she's put the lamp out. Sent to Your Room: somebody's held (magic)
  The Pilgrim Who Stayed   Drops It on His Foot, a row (brace); Swings You Round: somebody's held (burst them free); Dust in the Eyes slows the healer (poison); Puts His Back Into It, a wall (stop hitting so hard)
  The Blow                    Still Falling (brace); Split, stacks on the tank (cover them); from 65%, shouts (kill them); from 30%, it's nearly down. The Other Side of It (all brace)
  The Toastmaster             To Absent Friends, a doom (magic); Do Sit Down takes a next turn (be braced); On and On, a cast (interrupt him); Bubbles Up Your Nose, stacks on the back row (magic)
  The Last Drop               Swings Over You (all brace); Drawn In, a healing absorb (heal them free); from 65%, ripples (kill them); from 30%, it's letting go. The Weight of It (brace)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE GOOD KETTLE
@boss("The Hob, On All Winter")
class TheHob(WingBoss):
    MECHS = [_blow("Full Flame"), _stack("Singed", school="fire", dispel="magic", first=2), _remove("Caught by the Handle", school="fire", first=4), _row("Boils Over the Side", school="fire", first=5)]


@boss("The Whistle, Building Up to It")
class TheWhistle(LastOne):
    PHASE_LINES = ("The lid's started to jump. There's something hot coming out from under it, and it's got legs.", "It's found the note. Everything in the kitchen's joined in.")
    MECHS = [_soak("The First Note", school="fire"), _slow("Steamed Up", dispel="magic", school="fire", first=2), _wall("Jams the Lid On", first=6), _summon("Spits Over the Side", "Scald That Got Out", phase=2), _wild("Going Off")]


# ================================================================ THE UMBRELLA STAND
@boss("The Doorman, Dripping")
class TheDoorman(WingBoss):
    MECHS = [_blow("Point First"), _steal("Checks You In", first=6), _spread("Wet Right Through", school="frost", dispel="disease", first=2), _cast("Have You Wiped Your Feet", school="frost", first=5)]


@boss("The Storm They Filed Away")
class TheFiledStorm(LastOne):
    PHASE_LINES = ("The strap's gone, and the rain's coming up through the floor.", "It's got its shoulders out. It's nine years behind, and it's going to catch up.")
    MECHS = [_blow("Struck Twice"), _doom("Under the Wrong Tree", school="nature", dispel="magic", first=2), _reflect("Blown Inside Out", first=5), _summon("Lets Some of It Out", "Rain Going the Wrong Way", phase=2), _wild("All Nine Years at Once")]


# ================================================================ SUNNY SIDE
@boss("The Short-Order Cook")
class TheCook(WingBoss):
    MECHS = [_blow("Cracked on the Edge"), _vuln("Salt in It"), _again("Order Up", first=5), _row("All Six at Once", school="fire", first=4)]


@boss("What Would Have Been the Fifth")
class TheFifth(LastOne):
    PHASE_LINES = ("There's a noise like a lot of small boots. It's toast.", "It's gone right across the pan, and it can't find the middle of itself.")
    MECHS = [_soak("Falls Over on Everybody", school="fire"), _stack("Runny", school="nature", dispel="disease", first=2), _drain("Ever So Hungry", first=5), _summon("Calls Up the Soldiers", "Soldier Made of Toast", phase=2), _wild("All Over the Pan")]


# ================================================================ THE ONE THEY GOT WRONG
@boss("The Apprentice Who Drew It")
class TheApprentice(WingBoss):
    MECHS = [_cast("Reads It Out", school="shadow", first=2), _doom("Rubbed Out", dispel="curse", first=4), _reflect("Holds Up the Book", first=6), _row("Candle Goes Over", school="fire", first=5)]


@boss("The One Who Came Instead")
class TheOneInstead(LastOne):
    PHASE_LINES = ("Some of what was meant to come is turning up now, and it's not all there.", "It's stood up. It's worked out how it got here. It thinks that it can do it again, if everybody helps.")
    MECHS = [_blow("Has a Closer Look"), _hold("Sits on You", school="shadow", first=4), _slow("Got Your Name Wrong", dispel="curse", school="shadow", first=5), _summon("The Ones They Wanted", "Half of an Imp", phase=2), _wild("Wants to Go Home")]


# ================================================================ THE WISHBONE
@boss("The Eldest of the Gnawers")
class TheHolder(WingBoss):
    MECHS = [_remove("Won't Let You Near It", school="physical", first=4), _blow("Shakes Its Head"), _vuln("Bitten to the Bone"), _steal("Carries You Into the Dark", first=6)]


@boss("The Light in the Marrow")
class TheWish(LastOne):
    PHASE_LINES = ("There's a scratching, all the way down the shaft. They've smelled it.", "The bones have started to move. It's trying to stand up.")
    MECHS = [_doom("Only a Taste", school="holy", dispel="curse", first=2), _reflect("Turns Your Own Hand", first=5), _soak("All of It at Once", school="holy"), _summon("They Smell It", "Marrow-Mad Gnawer", phase=2), _wild("Tries to Stand Up")]


# ================================================================ THE LATCHKEY
@boss("The Lodger on the Stair")
class TheLodger(WingBoss):
    MECHS = [_blow("His Whole Weight, From the Top Step"), _slow("Don't Tell Her", dispel="curse", school="shadow", first=2), _again("Tries the Stairs Again", first=5), _spread("What Was in the Bread", school="nature", dispel="disease", first=4)]


@boss("The Landlady of Stratholme")
class TheLandlady(LastOne):
    PHASE_LINES = ("There are doors opening, all the way along the landing. She doesn't look round.", "She licks her finger and thumb, and she puts out the lamp. \"Nobody's going out,\" she says.")
    MECHS = [_blow("Back Inside"), _doom("You Had the Bread", school="shadow", dispel="magic", first=2), _hold("Locked In", school="shadow", first=5), _summon("All Eleven Doors", "Lodger Who Never Left", phase=2), _wild("Lights Out")]


# ================================================================ WHERE IT LANDED
@boss("The Pilgrim Who Stayed")
class TheLifter(WingBoss):
    MECHS = [_row("Brings Down the Side of the Cut"), _remove("Throws You Against the Glass", school="physical", first=4), _slow("Dust in the Eyes", first=2), _wall("Stands His Ground at Last", first=6)]


@boss("The Blow That's Still Falling")
class TheBlow(LastOne):
    PHASE_LINES = ("Somebody shouted, a very long time ago, and it's got here.", "It's nearly down. You can feel the whole of the canyon get out of the way.")
    MECHS = [_blow("Still Falling"), _vuln("Split to the Haft"), _soak("The Other Side of It", first=5), _summon("The Whole Warband", "Echo of the Charge", phase=2), _wild("Nearly Down")]


# ================================================================ THE LAST DROP
@boss("The Toastmaster, Glass Raised")
class TheToastmaster(WingBoss):
    MECHS = [_doom("To Absent Friends", school="arcane", dispel="magic", first=2), _steal("Do Sit Down", first=6), _cast("On, and On, and On", school="arcane", first=4), _stack("Bubbles Up Your Nose", school="frost", dispel="magic", first=3)]


@boss("The Last Drop, Hanging On")
class TheLastDrop(LastOne):
    PHASE_LINES = ("The rings on the water have started to come up off it.", "It looks down. It's let go with one hand.")
    MECHS = [_soak("Swings Right Over You", school="frost"), _absorb("Drawn In", school="frost", first=5), _blow("The Weight of It", school="frost", first=2), _summon("Rings on the Water", "Ripple, Going In", phase=2), _wild("Letting Go")]
