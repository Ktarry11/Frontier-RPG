"""
The fourth eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_4.py, tools/mythic_wings_data_4.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  The First Cut               Swings the Mallet (brace); Chips Everywhere, a row (brace); Hold It Steady: somebody's held (magic); Starts Again gives it its health back (interrupt it)
  The Flaw                    Splits the Floor (all brace); Cracks in You, stacks on the tank (cover them); from 65%, bits come off (kill them); from 30%, it's going right through. Refracted sends spells back (hold them)
  The Man Who Licks Stamps    Stuck Down (burst them free); Taste of Glue slows the healer (cure the poison); Postmarked, a doom (magic); Special Delivery takes a next turn (be braced)
  The Unsent Letter           Crossed Out (brace); Regret, jumping (curse); from 65%, everything that you did say (kill it); from 30%, it's going to say it. P.S., a doom (curse)
  The Squirrel                Pounces on Your Hat (brace); Bites the Hand, stacks on the tank (cover them); Buries You for Later (burst them free); Eats One He's Found gives him his health back (interrupt him)
  The Tree                    Drops a Bough (all brace); Sap, stacks on the back row (disease); from 65%, it's putting out shoots (kill them); from 30%, it's growing. Shade, a healing absorb (heal them free)
  The Keeper                  Boathook (brace); Blinded by It slows the healer (magic); Oil on the Stairs, a row (brace); Don't Look Down, a cast (interrupt him)
  What It Was a Signal For    Swallows You (burst them free); Comes Up Under, all brace; from 65%, things that follow it (kill them); from 30%, the light's going out. The Dark in Your Head, a doom (magic)
  The Censor                  Blacked Out, stacks on the back row (magic); Struck From the Page takes a next turn (be braced); Read It Again gives him his health back (interrupt him); For Your Own Good: every blow's answered (stop)
  The Book                    Shuts (brace); Skips to the End, a doom (curse); from 65%, pages (kill them); from 30%, it's on your last chapter. Lost in It: somebody's held (magic)
  Whose Name You've Lost      It's Me!, a cast (interrupt him); You Look Well, whoever's lowest (heal through it); You Don't Remember, stacks on the tank (cover them); We Must Do Lunch takes a next turn (be braced)
  What Kept the Names             Nearly, all brace; Gone Again slows the healer (curse); from 65%, it's all the other words (kill them); from 30%, it's coming to you. On the Tip of It, a healing absorb (heal them free)
  The Gardener                Off With It (brace); Stand Still (burst them free); Greenfly, jumping (disease); Snips a Row (brace)
  The Hedge                   Falls On You (all brace); Thorns: every blow's answered (stop); from 65%, cygnets (kill them); from 30%, it's let itself go. Rooted slows the healer (disease)
  The Lullaby                 Hush: somebody's held (magic); The Bit About the Wolf, a doom (curse); Hum, stacks on the back row (magic); From the Top gives it its health back (interrupt it)
  What They Sang To           Big Hands (brace); Too Hot, stacks on the back row (magic); from 65%, coals (kill them); from 30%, it's awake. Holds You Close, a healing absorb (heal them free)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE FLAWED STONE
@boss("The Apprentice's Work")
class TheFirstCut(WingBoss):
    MECHS = [_blow("Swings the Mallet"), _row("Chips Everywhere", first=2), _hold("Hold It Steady", school="arcane", first=4), _again("Starts Over", first=5)]


@boss("The Flaw in the Great Stone")
class TheFlaw(LastOne):
    PHASE_LINES = ("Bits are coming off it, and they're getting up.", "It's going right through. You can see out of the other side.")
    MECHS = [_soak("Splits the Floor"), _vuln("Cracks in You"), _reflect("Refracted", first=5), _summon("Bits Come Off", "Shard of the Great Stone", phase=2), _wild("Right Through")]


# ================================================================ RETURN TO SENDER
@boss("The Night Sorter")
class TheStampMan(WingBoss):
    MECHS = [_remove("Tied in a Bundle", school="nature"), _slow("Ink on the Tongue", dispel="poison", school="nature", first=4), _doom("Return Unopened", school="arcane", dispel="magic", first=5), _steal("Files You Out of Turn", first=6)]


@boss("The Letter You Didn't Send")
class TheUnsentLetter(LastOne):
    PHASE_LINES = ("Everything that you said instead comes crawling out of the margins.", "It's going to say it. It's going to say it out loud.")
    MECHS = [_blow("Crossed Out"), _spread("Regret", dispel="curse", first=2), _doom("And Another Thing You Never Said", first=5), _summon("Everything You Did Say", "Words in Ink", phase=2), _wild("Out Loud")]


# ================================================================ THE ACORN
@boss("The Hollow's Owl")
class TheSquirrel(WingBoss):
    MECHS = [_blow("Drops on You Without a Sound"), _vuln("Talons Through the Mail"), _remove("Carries You Into the Dark", school="nature", first=5), _again("Feeds on Something Small", first=4)]


@boss("The Tree It Would've Been")
class TheTree(LastOne):
    PHASE_LINES = ("It's putting out shoots, and they've all got teeth.", "It's growing. You can feel the roof start to go.")
    MECHS = [_soak("Drops a Bough"), _stack("Sap in Everything", school="nature", dispel="disease", answer="cure it (disease)"), _absorb("Standing in Its Shade", school="nature", first=5), _summon("Puts Out Shoots", "Blind Seedling", phase=2), _wild("Its Turn")]


# ================================================================ THE OTHER LIGHT
@boss("The Keeper of the Other Light")
class TheOtherKeeper(WingBoss):
    MECHS = [_blow("Boathook, Downwards"), _slow("Right in Your Eyes", dispel="magic", school="holy", first=4), _row("Oil on the Stairs", first=2), _cast("Don't Look Down", first=5)]


@boss("What It Was a Signal For")
class TheSignal(LastOne):
    PHASE_LINES = ("There are smaller lights behind it, and they're all coming this way.", "The lamp's going out.")
    MECHS = [_remove("Into Its Mouth", school="frost"), _soak("Comes Up Under the Floor", first=2), _doom("The Dark Gets In", school="shadow", dispel="magic", first=5), _summon("What Follows It About", "Lantern-Fish From Below", phase=2), _wild("The Lamp Goes Out")]


# ================================================================ THE BANNED SHELF
@boss("The Censor")
class TheCensor(WingBoss):
    MECHS = [_stack("Blacked Out", school="shadow"), _steal("Struck From the Page", first=4), _again("Has to Read It Again", first=5), _wall("For Your Own Good", first=6)]


@boss("The Book That Reads You")
class TheReader(LastOne):
    PHASE_LINES = ("It's shaking out its loose pages.", "It's on your last chapter.")
    MECHS = [_blow("Snaps Shut"), _doom("Skips Ahead", first=4), _hold("Lost in It", school="arcane", first=5), _summon("Loose Pages", "Torn-Out Pages", phase=2), _wild("Your Last Chapter")]


# ================================================================ THE TIP OF THE TONGUE
@boss("The One Whose Name They Took")
class TheOldFriend(WingBoss):
    MECHS = [_cast("Tries to Say It"), _drain("You Look Tired", first=2), _vuln("You Don't Remember", first=4), _steal("You Were Friends", first=5)]


@boss("What Kept the Names")
class TheWord(LastOne):
    PHASE_LINES = ("It's taken the whole shelf down, and they've all come out of it at once.", "It's stopped asking. It's looking at you, and it's got your face.")
    MECHS = [_soak("Nine Hundred Voices"), _slow("What Were You Called", dispel="curse", first=4), _absorb("Forgotten", school="arcane", first=5), _summon("Off the Shelf", "Struck-Out Name", phase=2), _wild("Answers to Yours")]


# ================================================================ THE TOPIARY
@boss("The Gardener, Who Kept Clipping")
class TheClipper(WingBoss):
    MECHS = [_blow("Off With That Bit"), _remove("Tied to a Cane", first=4), _spread("Greenfly in Your Collar", school="nature", dispel="disease"), _row("Along the Top", first=5)]


@boss("What the Garden Wanted to Be")
class TheHedge(LastOne):
    PHASE_LINES = ("The cygnets have turned their heads round.", "It's let itself go. It's all thorns, and it isn't a swan any more.")
    MECHS = [_soak("Falls On You, All of It"), _wall("Thorns It Wasn't Allowed to Have", first=4), _slow("Roots Round Your Wrists", dispel="disease", school="nature", first=5), _summon("Cygnets", "Unclipped Topiary", phase=2), _wild("Lets Itself Go Entirely")]


# ================================================================ THE CRADLE
@boss("The Last of the Singing")
class TheLullaby(WingBoss):
    MECHS = [_hold("Close Your Eyes", school="arcane"), _doom("The Verse That's Never Sung", first=4), _stack("Under Your Breath", school="arcane"), _again("Back to the First Verse", first=5)]


@boss("What They Were Singing To")
class TheSleeper(LastOne):
    PHASE_LINES = ("It rolls over, and the coals go everywhere.", "It's awake.")
    MECHS = [_blow("Very Big Hands"), _stack("Too Hot to Hold", school="fire"), _absorb("Holds You Close", school="fire", first=4), _summon("Coals All Over the Floor", "Restless Coal", phase=2), _wild("Wide Awake Now")]
