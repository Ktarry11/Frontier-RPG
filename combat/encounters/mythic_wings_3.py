"""
The third eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_3.py, tools/mythic_wings_data_3.py; docs/mythic_design.md). As the first sixteen
(combat/encounters/mythic_wings.py): only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  The Garrison of One         Who Goes There (interrupt him); Barricade, a row (brace); Password, a doom (curse); Changing of the Guard (kill them)
  The Stone King of Arathor          Comes Down Flat (all brace); Closes on You (burst them free); from 65%, it won't budge: every blow's answered (stop hitting it); from 30%, it's bringing the roof down.
                              Pins and Needles slows the healer (disease)
  The Best Man                One More Toast gives him his health back (interrupt him); Something in the Punch, stacks on the back row (cure the poison); Wrong Bride sends spells back (hold them);
                              Trips Over the Train takes a next turn (be braced)
  The First Husband           Kiss (brace); Tangled in the Veil (burst them free); from 65%, the guests are dancing (kill them); from 30%, he's running for the door. Bitten, jumping (poison)
  Old Reliable                Overdue by an Hour (all brace); Steamed Up, stacks on the back row (magic); Pressure, a healing absorb (heal them free); About to Go (a race)
  The Next Eruption           Hic!, a row (brace); Swallowed It Down, a doom (magic); from 65%, the little ones pop (kill them); from 30%, it's going to. Heartburn, stacks on the tank (cover them)
  The Grey Mare               Kicks Out (brace); Went Back In: somebody's held (magic); Smoke in the Lungs slows the healer (disease); Is It You, whoever's lowest (heal through it)
  The One They Followed       Stampede (all brace); Runs You Down takes a next turn (be braced); from 65%, the rest catch up (kill them); from 30%, they can see the river. On Fire Still, jumping (magic)
  The Doll                    Tea Party: somebody's held (magic); Pins In, stacks on the tank (cover them); Play Nicely (interrupt her); Pulls a Thread, a doom (curse)
  Jack                        Pop! (brace); In the Box With Him (burst them free); from 65%, he's bouncing: every blow's answered (stop hitting him); from 30%, the spring's gone. The Tune, slows the healer (curse)
  The Rabbit                  Thump, a row (brace); Gone (takes a next turn, be braced); Presto sends spells back (hold them); Mind the Teeth, stacks on the tank (cover them)
  What's at the Bottom        Pulls You Through (burst them free); Vanishing Act, a doom (magic); from 65%, it passes things up (kill them); from 30%, it wants everything. The Prestige, a healing absorb (heal them free)
  The Snowman                 Rolls Downhill (all brace); Frostnip, jumping (magic); Rebuilds Himself (interrupt him); Lends You His Scarf, a healing absorb (heal them free)
  The First Winter            Whiteout, a row (brace); Can't Feel Your Hands slows the healer (magic); from 65%, the draught gets in (kill it); from 30%, it's the longest night. Icicle (brace)
  The Flower                  Hay Fever, stacks on the back row (disease); Rooted Under You (burst them free); Turns to the Light gives it its health back (interrupt it); Thorns: every blow's answered (stop hitting it)
  Grief                       It Comes in Waves (all brace); Heavy Heart, a healing absorb (heal them free); from 65%, everything that loved him (kill it); from 30%, she won't let go. Should've Been Me, a doom (curse)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _race, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE RAISED HAND
@boss("The Garrison of One")
class TheGarrison(WingBoss):
    MECHS = [_cast("Who Goes There", school="physical"), _row("Tips the Barricade", first=2), _doom("What's the Password", first=5), _summon("Changing of the Guard", "Soldier Who Never Heard", first=4)]


@boss("The Stone King of Arathor")
class TheHand(LastOne):
    PHASE_LINES = ("He gets up off one knee. He's between you and the way out.", "The ceiling's coming down, and it's letting it.")
    MECHS = [_soak("Comes Down Flat"), _remove("Closes on You", first=4), _slow("Cold as the Undercroft", dispel="disease", first=5), _wall("Won't Budge", phase=2, first=2), _wild("Bringing the Roof Down")]


# ================================================================ THE WEDDING
@boss("The Twelfth Suitor")
class TheBestMan(WingBoss):
    MECHS = [_again("Swears to Her Again", first=5), _stack("Drop of Her Venom", school="nature", dispel="poison", answer="cure it (poison)"), _reflect("Take Him Instead", first=4), _steal("Pushes You Into the Silk")]


@boss("The First Husband")
class TheFirstHusband(LastOne):
    PHASE_LINES = ("There's a rustling, all the way along the gallery. They're coming down the walls.", "He's looking past you, at the way out. He's very nearly brave enough.")
    MECHS = [_blow("Both Fangs"), _remove("Wound in Silk", school="nature", first=4), _spread("Bitten", dispel="poison", first=5), _summon("Down the Walls", "Veil-Spinner", phase=2), _wild("This Time He'll Go")]


# ================================================================ THE HICCUP
@boss("The Geyser Under the Ridge")
class OldReliable(WingBoss):
    MECHS = [_soak("All Sixty Thousand Years", school="frost"), _stack("Cold From Underneath", school="frost"), _absorb("Under Pressure", school="frost", first=5), _race("About to Go")]


@boss("The Next Eruption")
class TheNextEruption(LastOne):
    PHASE_LINES = ("The walls split, all the way round, and there's fire in every crack.", "The floor lifts. It doesn't go down again.")
    MECHS = [_row("The Floor Splits", first=2, school="fire"), _doom("Swallowed a Spark", school="fire", dispel="magic"), _vuln("Heartburn", first=4), _summon("Out of the Walls", "Burst of Flame", phase=2), _wild("The Floor Doesn't Go Down")]


# ================================================================ THE BURNED HERD
@boss("The Grey Mare, Still Smoking")
class TheGreyMare(WingBoss):
    MECHS = [_blow("Kicks Out"), _hold("Went Back In for You", school="fire", first=4), _slow("Smoke in the Lungs", dispel="disease", school="fire"), _drain("Is It You", school="physical", first=5)]


@boss("The One They Were All Following")
class TheLeader(LastOne):
    PHASE_LINES = ("You can hear the rest of them catching up.", "She can smell the river.")
    MECHS = [_soak("Stampede"), _steal("Runs You Down"), _spread("On Fire Still", school="fire", dispel="magic", first=5), _summon("The Rest Catch Up", "Horse Made of Smoke", phase=2), _wild("Smells the River")]


# ================================================================ THE TOY SHOP
@boss("The Doll Nobody Collected")
class TheDoll(WingBoss):
    MECHS = [_hold("Sit Still for Me"), _vuln("Puts the Pins In"), _cast("Mama", first=4), _doom("Pulls a Loose Thread", first=5)]


@boss("The Toymaker's Masterpiece")
class Jack(LastOne):
    PHASE_LINES = ("He's stopped trying to move like a boy. He goes up the wall.", "The spring's gone. There's nothing holding him down.")
    MECHS = [_blow("Straight Through the Bench"), _remove("Don't Leave", first=4), _slow("The Tune He Used to Hum", dispel="curse", first=5), _wall("Too Fast to Hit", phase=2, first=2), _wild("The Spring's Gone")]


# ================================================================ THE HAT
@boss("The Archmage's Familiar")
class TheRabbit(WingBoss):
    MECHS = [_row("Both Back Feet", first=2), _steal("What Were You Called", first=5), _reflect("Slips Between", first=4), _vuln("Mind the Teeth")]


@boss("What Was Reaching Back")
class TheBottomOfIt(LastOne):
    PHASE_LINES = ("It's started passing things through. They were ours, once.", "The circle's getting wider. It's got its shoulder through.")
    MECHS = [_remove("Pulls You Through", school="arcane"), _doom("Half of You's Gone Already", school="arcane", dispel="magic", first=4), _absorb("Out of Reach", school="arcane", first=5), _summon("Gives One Back", "White Dove, Hollow-Eyed", phase=2), _wild("Up to the Shoulder")]


# ================================================================ THE FIRST SNOWFLAKE
@boss("The Watcher in the Snow")
class TheSnowman(WingBoss):
    MECHS = [_soak("Brings the Drift Down", school="frost"), _spread("Frostnip", school="frost", dispel="magic"), _again("Packs Himself Back Together", first=5), _absorb("Snow in Your Lungs", school="frost", first=4)]


@boss("The First Winter")
class TheFirstWinter(LastOne):
    PHASE_LINES = ("There's a wind getting up, and there are people in it.", "It's getting dark, and it's going to be a long one.")
    MECHS = [_row("Whiteout", first=2, school="frost"), _slow("Can't Feel Your Hands", dispel="magic", school="frost"), _blow("One Clean Spike of Ice", first=5), _summon("The Wind Gets Up", "Breath of the First Winter", phase=2), _wild("The Longest Night")]


# ================================================================ THE BROKEN HEART
@boss("The Flower That Grew Anyway")
class TheFlower(WingBoss):
    MECHS = [_stack("Hay Fever", school="nature", dispel="disease", answer="cure it (disease)"), _remove("Roots Come Up Under You", school="nature", first=4), _again("Turns to the Light", first=5), _wall("All Thorns", first=6)]


@boss("Grief, Wearing Her Face")
class Grief(LastOne):
    PHASE_LINES = ("Everything that loved him gets up.", "She won't let go of you.")
    MECHS = [_soak("It Comes in Waves"), _absorb("Heavy Heart", school="physical", first=4), _doom("Should've Been You", first=5), _summon("Everything That Loved Him", "Little Light With No Keeper", phase=2), _wild("Won't Let Go of It")]
