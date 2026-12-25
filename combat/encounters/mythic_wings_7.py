"""
The seventh eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_7.py, tools/mythic_wings_data_7.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  The Kitten                  Lands on You (brace); Under the Rug takes a next turn (be braced); Up the Curtains, a row (brace); Little Teeth, stacks on the back row (disease)
  The Knot                    All Pulled at Once (all brace); Wound In: somebody's held (burst them free); from 65%, tangles (kill them); from 30%, it's down to the last loop. Too Tight, a healing absorb (heal them free)
  The Ladybird                Fly Away Home, a cast (interrupt it); One Too Many, a doom (curse); Shuts Her Case, a wall (stop hitting so hard); Lands on the Stalk (brace)
  Your Luck                   Luck Turns, spells come back (hold them); All of It at Once (all brace); from 65%, clovers (kill them); from 30%, it's running. Spent, a doom (magic)
  The Angler                  Reeled In: somebody's held (burst them free); Swings the Net, a row (brace); Goes On a Bit, a cast (interrupt him); Hook in the Shoulder, stacks on the tank (cover them)
  What the Fleet Was Running From       Comes Right Up (brace); Swamps the Boat (all brace); from 65%, small fry (kill them); from 30%, it's got the line. Slippery, slows the healer (magic)
  The Bookmaker               Odds Against, a doom (magic); Takes His Cut gives him his health back (interrupt him); Throws the Slate (brace); Small Change, jumping (disease)
  Every Fight He Ever Won     Ninety Rounds, stacks on the tank (cover them); The One They Talk About (brace); from 65%, fans (kill them); from 30%, it's the last round. Up Against the Ropes: somebody's held (burst them free)
  The Cabin Boy               Bucket and All, a row (brace); Slips on It takes a next turn (be braced); All Hands, a cast (interrupt him); Damp to the Bone, stacks on the back row (magic)
  The Wheel                   Comes Right Round (brace); Caught in the Spokes: somebody's held (burst them free); from 65%, deckhands (kill them); from 30%, it can see the light. Against the Tide, spells come back (hold them)
  The Thief                   In the Sack: somebody's held (burst them free); Candlestick (brace); Pockets Your Purse takes a next turn (be braced); Smoke Pellet slows the healer (poison)
  The King                    Kneel (all brace); Frozen Out, a healing absorb (heal them free); from 65%, courtiers (kill them); from 30%, he's got one hand on it. Off With It, a doom (curse)
  The Locksmith               Drops the Toolbox (brace); Jammed, a wall (stop hitting so hard); Sparks, a row (brace); Sucks His Teeth slows the healer (curse)
  What's Been Looking Back    Looks Right at You (brace); Can't Look Away: somebody's held (magic); from 65%, imps (kill them); from 30%, it's got its shoulder to the door. Saw It Coming, spells come back (hold them)
  The Sexton                  Six Foot Down: somebody's held (burst them free); Shovelful of Earth, a row (brace); Grave Damp, jumping (disease); Measures You takes a next turn (be braced)
  The One They Buried         Through the Lid (brace); Knock, Knock, a cast (interrupt him); from 65%, earth (kill it); from 30%, he's out. The Rope Goes Tight, stacks on the tank (cover them)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE BALL OF WOOL
@boss("The Wildcat in the Wall")
class TheKitten(WingBoss):
    MECHS = [_blow("Has You by the Throat"), _steal("Off Into the Wall", first=6), _row("Runs Along the Beam", first=5), _stack("Wildcat Bites", school="nature", dispel="disease", first=2)]


@boss("The Rat King, Tied by the Tails")
class TheKnot(LastOne):
    PHASE_LINES = ("They've screamed, and the wall's answered. There are feet coming from every side.", "They've stopped pulling against each other. All eleven of them want the same thing.")
    MECHS = [_soak("All Eleven Together"), _remove("Wound in Their Tails", school="physical", first=4), _absorb("Bunches Up", school="physical", first=6), _summon("Calls Them Out of the Wall", "Nest of Pinkies", phase=2), _wild("One Mind")]


# ================================================================ THE FOURTH LEAF
@boss("The Lamplighter Who Went Down")
class TheLadybird(WingBoss):
    MECHS = [_cast("Throws the Whole Can", school="fire", first=4), _doom("Marks You for the Dark", school="nature", dispel="curse", first=2), _wall("Closes the Shutter", first=6), _blow("Brings the Hook Round")]


@boss("The First Thing Anybody Wanted")
class YourLuck(LastOne):
    PHASE_LINES = ("There are hands coming up through the floor. They've all been wanting it, too.", "The lamp's gone out. It's got both arms round you, and it's shaking.")
    MECHS = [_reflect("Wants What You Want", first=5), _soak("Everybody It's Ever Held", school="holy"), _doom("Doesn't Want You to Go", school="holy", dispel="magic", first=2), _summon("More of Them Want It", "Hand Out of the Dark", phase=2), _wild("Before There Were Words")]


# ================================================================ THE HOOK
@boss("The Wrecker With the Lamp")
class TheAngler(WingBoss):
    MECHS = [_remove("Netted", school="physical", first=4), _row("Sweeps the Rocks", first=5), _cast("Calls You In to Shore", school="nature", first=2), _vuln("Boathook in the Shoulder")]


@boss("What the Fleet Was Running From")
class TheOneThatGotAway(LastOne):
    PHASE_LINES = ("There are lamps coming up through the hold. The wreck-pickers have been waiting for it to move.", "It's got its shoulders out of the ice. The whole fleet's started to turn.")
    MECHS = [_blow("Comes Right Up Under You"), _soak("Takes the Deck Down", school="frost", first=5), _slow("Cold Off the Bottom", dispel="magic", school="frost", first=2), _summon("Wreck-Pickers Come Running", "Wreck-Picker Murloc", phase=2), _wild("Loose at Last")]


# ================================================================ THE WINNER'S CUP
@boss("The Pit-Master, Who Buried Them")
class TheBookmaker(WingBoss):
    MECHS = [_doom("Marked for the Vault", school="shadow", dispel="magic", first=2), _again("Robs the Dead", first=5), _blow("The Burial Hook"), _spread("Gangrene", school="nature", dispel="disease", first=4)]


@boss("Every Fight He Ever Won")
class EveryFight(LastOne):
    PHASE_LINES = ("The roof's shaking. It isn't the crowd up there any more. It's the one that's down here.", "The lids are off, all the way down the hall. They've all sat up to watch.")
    MECHS = [_vuln("Ninety Rounds"), _blow("The One They Talk About"), _remove("Held Down in the Sand", school="physical", first=4), _summon("Here Come the Crowd", "Voice in the Crowd", phase=2), _wild("The Last Round")]


# ================================================================ THE WHEEL
@boss("The Boy Who Went Down With Her")
class TheCabinBoy(WingBoss):
    MECHS = [_row("Black Water Over the Side", school="frost", first=4), _steal("Has You by the Ankles", first=6), _cast("All Hands on Deck", school="frost", first=5), _stack("Damp to the Bone", school="frost", dispel="magic", first=2)]


@boss("Her First Captain, Still at the Helm")
class TheShipsWheel(LastOne):
    PHASE_LINES = ("She's leaning over, and there's water coming in, and they're coming in with it.", "There's a light, a very long way off, in a window. He's seen it too.")
    MECHS = [_blow("Puts the Helm Over"), _remove("Lashed to the Helm", school="physical", first=4), _reflect("Against the Tide", first=6), _summon("All the Watch Below", "Deckhand Below the Waterline", phase=2), _wild("Dead Ahead")]


# ================================================================ THE CROWN
@boss("The Thief Who Came Back for More")
class TheNearlyThief(WingBoss):
    MECHS = [_remove("In the Sack", school="physical", first=4), _blow("Swings a Candlestick"), _steal("Pockets Your Purse", first=6), _slow("Smoke Pellet", first=2)]


@boss("The King Under the Hoard")
class TheColdKing(LastOne):
    PHASE_LINES = ("The whole court's got up off the floor. There's ice coming off them in sheets.", "He stands up. The ice comes off him in one piece, and it's the shape of a chair.")
    MECHS = [_soak("Everybody Kneels", school="frost"), _absorb("Frozen Out", school="frost", first=5), _doom("Off With It", school="frost", dispel="curse", first=2), _summon("The Court Will Rise", "Frozen Courtier", phase=2), _wild("Stands Up")]


# ================================================================ THE KEYHOLE
@boss("The Sealwright, Who Left a Gap")
class TheLocksmith(WingBoss):
    MECHS = [_blow("Brings the Hammer Down"), _wall("Back to the Door", first=6), _row("Sparks Off the Seal", school="fire", first=5), _slow("Words Off the Seal", dispel="curse", school="shadow", first=2)]


@boss("What's Been Looking Back")
class LookingBack(LastOne):
    PHASE_LINES = ("There's a lot of small feet on the other side. They've been told that there's a way through.", "It's stopped looking. It's put its shoulder to it.")
    MECHS = [_blow("Looks Right at You", school="shadow"), _hold("Can't Look Away", school="shadow", first=4), _reflect("Saw It Coming", first=5), _summon("Through the Gap With You", "Imp of the Far Side", phase=2), _wild("Shoulder to the Door")]


# ================================================================ THE SPADE
@boss("The Sexton, Working Nights")
class TheSexton(WingBoss):
    MECHS = [_remove("Six Foot Down", school="physical", first=4), _row("A Good Big Shovelful", school="nature", first=5), _spread("Grave Damp", school="nature", dispel="disease", first=2), _steal("Lie Still While I Measure", first=6)]


@boss("The One They Buried Too Soon")
class TooSoon(LastOne):
    PHASE_LINES = ("The ground's moving. It isn't only him that's fed up.", "The lid's off. He sits up, and he looks at you, and he takes a very long breath.")
    MECHS = [_blow("Straight Through the Lid"), _cast("Knock, Knock, Knock", school="shadow", first=5), _vuln("The Rope Goes Tight"), _summon("Throws the Earth Off", "Earth That Won't Settle", phase=2), _wild("Wide Awake")]
