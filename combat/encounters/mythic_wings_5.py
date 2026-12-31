"""
The fifth eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_5.py, tools/mythic_wings_data_5.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  The Needle                  Stitch in Your Side (brace); Threaded, somebody's held (burst them free); Pinpricks, stacks on the back row (poison); Runs Along the Seam, a row (brace)
  The Smell                   Fills the Room (all brace); Gets Into Everything, jumping (disease); from 65%, lint (kill it); from 30%, it's opened its mouth. Can't Taste Your Dinner slows the healer (disease)
  The Squire                  Elbow Grease (brace); Takes the Shine Off, stacks on the tank (cover them); Puts You Back on the Shelf takes a next turn (be braced); Breathes on It gives him his health back (interrupt him)
  The Armor                   Every Buckle at Once (brace); Try It On: somebody's held (magic); from 65%, spare helmets (kill them); from 30%, it's found its next one. Mirror Finish sends spells back (hold them)
  The Deckhand                Grabs You as He Goes By (burst them free); Dead Weight (brace); Look Down slows the healer (curse); Pulls the Chain, a row (brace)
  The Ship                    Broadside (all brace); Splinters, stacks on the back row (magic); from 65%, rivets (kill them); from 30%, she's going. Ballast, a wall (stop hitting so hard)
  The Treader                 Both Feet (brace); Squelch, a row (brace); Purple, stacks on the back row (disease); One More Go Round gives him his health back (interrupt him)
  What the Wine Remembers     What You Said, a cast (interrupt it); The Morning After, a doom (poison); from 65%, satyrs (kill them); from 30%, it's all coming up. Drinks You In takes health from whoever's lowest (heal through it)
  The Understudy              Falls Off Her Hook (all brace); Stage Fright: somebody's held (magic); Wrong Tide slows the healer (magic); Forgets Her Line, a cast (interrupt her)
  The Side Nobody Sees        Turns Her Back (brace); Told in Confidence, a doom (curse); from 65%, the dark (kill it); from 30%, she's all the way round. Cold Side, a healing absorb (heal them free)
  The Canary                  High C, a cast (interrupt it); Flies at Your Lamp (brace); Bad Air, jumping (disease); Goes Quiet: every blow's answered (stop)
  The Other Miner             Through the Wall (brace); Roof Fall, a row (brace); from 65%, knockers (kill them); from 30%, he's through. Undermined, stacks on the tank (cover them)
  The Night Shift             Hits the Big Button, all brace; Over the Limit, a doom (magic); Lead-Lined, a wall (stop hitting so hard); Signs You In takes a next turn (be braced)
  Half a Life                 Decays (brace); Dose, stacks on the back row (magic); from 65%, puddles (kill them); from 30%, it's going critical. Halved, a healing absorb (heal them free)
  The Verger                  Pinched Out: somebody's held (burst them free); Brass Pole (brace); Smoke in Your Eyes slows the healer (disease); One After Another, a row (brace)
  The Light                   Burns Up (all brace); Dripped On, stacks on the tank (cover them); from 65%, moths (kill them); from 30%, it's burning at both ends. Are You Him?, a doom (curse)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE OTHER SOCK
@boss("The Last Dog He Had")
class TheNeedle(WingBoss):
    MECHS = [_blow("Goes for the Throat"), _remove("Has Hold of Your Arm", school="physical", first=4), _stack("Old Teeth", school="nature", dispel="poison", first=2), _row("Drives You Back", first=5)]


@boss("What Was Calling Like a Calf")
class TheSmell(LastOne):
    PHASE_LINES = ("It's calling out in five voices now, and something's answered it.", "It's stopped crying. It stands up, and it's a great deal taller than the canyon.")
    MECHS = [_soak("Comes Down Off the Wall", school="nature"), _spread("What It's Been Eating", school="nature", dispel="disease", first=2), _slow("You Stop to Listen", school="nature", dispel="disease", first=5), _summon("Calls In the Hungry Ones", "Pack Runt, Starving", phase=2), _wild("In All of Their Voices")]


# ================================================================ THE EMPTY HELM
@boss("The Squire of the Vault")
class TheSquire(WingBoss):
    MECHS = [_blow("Swings the Greatshield"), _vuln("Finds the Gap in the Plate"), _steal("Stands You With the Others", first=6), _again("Prays Over It", first=5)]


@boss("The Armor That Wears Them")
class TheArmor(LastOne):
    PHASE_LINES = ("All the way down the hall, the visors close.", "It undoes one buckle, and it holds itself open, and it's looking straight at you.")
    MECHS = [_blow("Every Buckle at Once"), _hold("Try It On", school="shadow", first=4), _reflect("Mirror Finish", first=5), _summon("Spares", "Hollow Crusader", phase=2), _wild("Found Its Next One")]


# ================================================================ THE ANCHOR THAT WENT UP
@boss("The Shipwright Who Struck Her Off")
class TheDeckhand(WingBoss):
    MECHS = [_remove("Pins You to the Keel", school="physical"), _blow("Dead Weight", first=2), _slow("Pitch in Your Eyes", dispel="curse", first=4), _row("Lets Go the Drag Chains", first=5)]


@boss("The Ship They Never Launched")
class TheShip(LastOne):
    PHASE_LINES = ("Her plates are going. She's tearing herself off the slip.", "She moves. It's only an inch, and every timber in her screams.")
    MECHS = [_soak("Broadside"), _stack("Splinters", school="arcane", dispel="magic", first=2), _wall("Shifts Her Ballast", first=6), _summon("Throws a Strake", "Loose Hull Plate", phase=2), _wild("Under Way")]


# ================================================================ THE LAST VINTAGE
@boss("The Keeper of the Cellar")
class TheTreader(WingBoss):
    MECHS = [_blow("Drops a Cask on You"), _row("Bursts a Row of Casks", school="nature", first=2), _stack("Sour Wine in the Wound", school="nature", dispel="disease", first=4), _again("Tops Up the Cask", first=5)]


@boss("What the Wine Remembers")
class TheWine(LastOne):
    PHASE_LINES = ("The casks have started to talk, all of them, all the way down the vault.", "It's all coming up, all of it, every word that anybody ever told it.")
    MECHS = [_cast("Says It in Front of Everybody", school="shadow", first=2), _doom("What You've Never Told Anyone", school="nature", dispel="poison", first=4), _drain("Drinks You In", school="shadow", first=5), _summon("Out of the Casks", "Wine-Mad Satyr", phase=2), _wild("All of It, Out Loud")]


# ================================================================ THE NIGHT OFF
@boss("The Star That Went Wrong")
class TheUnderstudy(WingBoss):
    MECHS = [_soak("Falls In on Itself", school="arcane"), _hold("Can't Look Away From It", school="arcane", first=4), _slow("Drags at Your Feet", dispel="magic", school="frost", first=2), _cast("Swallows the Light", school="arcane", first=5)]


@boss("The Side That Nobody Sees")
class TheFarSide(LastOne):
    PHASE_LINES = ("Something steps out from behind it, and there's more behind that.", "It's turned all of the way round. It looks at you, and it knows your name.")
    MECHS = [_blow("Turns Her Back on You"), _doom("Told in Confidence", dispel="curse", first=2), _absorb("The Cold Side", school="frost", first=5), _summon("Lets the Dark Out", "Bit of the Dark", phase=2), _wild("All the Way Round")]


# ================================================================ THE OTHER MINER
@boss("The Canary, Still Singing")
class TheCanary(WingBoss):
    MECHS = [_cast("High C", school="arcane", first=2), _blow("Flies at Your Lamp"), _spread("Bad Air", school="nature", dispel="disease", first=4), _wall("Goes Very Quiet", first=6)]


@boss("The One Digging the Other Way")
class TheOtherMiner(LastOne):
    PHASE_LINES = ("There's knocking all along the wall, and it isn't him.", "He's through. He holds up his lamp, and he's got your face, a bit older, and he's crying.")
    MECHS = [_blow("Comes Through the Wall"), _row("Roof Fall", first=2), _vuln("Undermined"), _summon("Everybody Knocks at Once", "Knocker in the Wall", phase=2), _wild("Breaks Through")]


# ================================================================ THE FOURTH REACTOR
@boss("The Night Shift, Clocking On")
class TheNightShift(WingBoss):
    MECHS = [_soak("Hits the Big Button", school="arcane"), _doom("Over the Limit", school="arcane", dispel="magic", first=2), _wall("Lead-Lined", first=6), _steal("Signs You In", first=5)]


@boss("Half a Life")
class HalfALife(LastOne):
    PHASE_LINES = ("It's come in two, and the bit that's fallen off is getting up.", "It's ticking so fast that it's only the one long note.")
    MECHS = [_blow("Halves You"), _stack("Dose", school="nature", dispel="magic", first=2), _absorb("Not All of You's Here", school="nature", first=5), _summon("Leaves Some Behind", "Glowing Runoff", phase=2), _wild("Critical")]


# ================================================================ THE VIGIL
@boss("The Verger, Who Snuffs Them")
class TheVerger(WingBoss):
    MECHS = [_remove("Pinched Out", school="shadow"), _blow("Brings the Pole Down", first=2), _slow("Smoke in Your Eyes", dispel="disease", school="fire", first=4), _row("All Along the Pew", first=5)]


@boss("The Light They Left On")
class TheLightLeftOn(LastOne):
    PHASE_LINES = ("There's a tapping at all of the windows, and it's only the moths. It's hundreds of moths.", "It's burning at both ends. It can see somebody on the road. It's sure that it can.")
    MECHS = [_soak("Burns Up", school="fire"), _vuln("Dripped On"), _doom("Are You Him?", school="fire", dispel="curse", first=5), _summon("Moths at the Glass", "Candle Moth", phase=2), _wild("Both Ends")]
