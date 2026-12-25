"""
The second eight mythic wings' sixteen bosses (tools/handbuilt_mythic_wings_2.py, tools/mythic_wings_data_2.py; docs/mythic_design.md). As the first sixteen
(combat/encounters/mythic_wings.py): only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.

  Old Wax                     Stuck In It (burst them free); Drips, stacks on the back row (dispel the magic); Can't Hear You slows the healer (disease); Gives Way, a row (brace)
  What the Boar God Heard     Everything You Asked For (all brace); Careful What You Wish, a doom (curse); from 65%, the ones still praying (kill them); from 30%, he's answering all of them at once.
                              Hears You Coming takes a next turn (be braced)
  The Bookmaker               All Bets Are Off (interrupt him); Owes Him Money: whoever's lowest pays (heal through it); Fixed: spells come back (hold them); Heavies (pull them off)
  The Undefeated              Finishing Move (brace); Reads You, stacks on the tank (cover them); from 65%, he plays for the crowd: every blow's answered (stop hitting him); from 30%, he might actually lose.
                              Crowd Pleaser, a healing absorb (heal them free)
  Matron Volta                Bedtime: somebody has to (dispel the magic); Hush, Now (interrupt her); Growing Pains, jumping (magic); They're Awake (kill them)
  The Storm That Wouldn't Break       Wants Picking Up (burst them free); Big Feet, a row (brace); from 65%, the others come to see (kill them); from 30%, it's having a tantrum. Static, stacks on the tank (cover them)
  The Grindstone              Down the Haft (all brace); Worn Thin, a healing absorb (heal them free); Grit slows the healer (disease); Put to the Wheel (a race)
  The Axe                     What It Was Made For (brace); Split Down the Middle, a doom (curse); from 65%, the sharp side: every blow's answered (stop hitting it); from 30%, it swings itself.
                              Off the Handle takes a next turn (be braced)
  The Invigilator          Register (interrupt him); Detention: somebody's held (dispel the magic); Pop Quiz sends spells back (hold them); Lines, stacks on the back row (dispel the magic)
  The Last Examiner    Must Try Harder, a doom (curse); Unannounced Visit takes a next turn (be braced); from 65%, the marking comes in (kill it); from 30%, he's closing the school. Red Ink: whoever's lowest (heal)
  The First Mistake           Doesn't Add Up (brace); Crossed Lines, jumping (magic); Rubbed Out (burst them free); Try That Again gives it its health back (interrupt it)
  The Ring Nobody Built       Falls Into Place, a row (brace); Load Test (all brace); from 65%, it takes the stone from you: a healing absorb (heal them free); from 30%, it's going up. Small Print slows the healer (curse)
  The Undertaker              Sized Up, stacks on the tank (cover them); In You Go (burst them free); Six Foot Down, a doom (curse); Shovels It In, a row (brace)
  The One in Your Place          What You'd Have Done sends spells back (hold them); Takes Your Turn (be braced); from 65%, everybody's come (kill them); from 30%, it isn't ready to go. Better at It, a healing absorb (heal them free)
  The Last Man Sent to Look   Bangs on the Hatch (interrupt him); Won't Let Go (burst them free); Tank Lung, jumping (disease); Drops the Lamp (brace)
  Number Nine                 To the Brim (all brace); Black Water, stacks on the back row (dispel the magic); from 65%, the ones it's got (kill them); from 30%, it's coming over the top. Face in the Water, a doom (curse)
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _race, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE LISTENING EAR
@boss("The Stone They Prayed To")
class OldWax(WingBoss):
    MECHS = [_remove("Takes Hold of Your Hand", school="nature"), _stack("A Thousand Years of Asking", school="nature"), _slow("Heavy as Stone", dispel="disease", first=4), _row("Leans Over", first=5, school="nature")]


@boss("What the Boar God Heard")
class WhatTheBoarGodHeard(LastOne):
    PHASE_LINES = ("The ones who are still praying look up.", "He's answering all of them at once.")
    MECHS = [_soak("Everything You Asked For", school="shadow"), _doom("Careful What You Wish"), _steal("Hears You Coming", first=5), _summon("Still Praying", "Quilboar at Prayer", phase=2), _wild("Yes, and Yes, and Yes")]


# ================================================================ THE BETTING FLOOR
@boss("The Keeper of the Pit")
class TheBookmaker(WingBoss):
    MECHS = [_cast("Opens the Cells"), _drain("Bleeds You for the Crowd", school="physical"), _reflect("Turns You on Each Other", first=5), _summon("Send In the Heavies", "Pit Enforcer", first=4), _fix("Binds Up a Cut", "Pit Enforcer", first=4)]


@boss("The Undefeated")
class TheUndefeated(LastOne):
    PHASE_LINES = ("He turns his back on you, and he bows to the crowd.", "The crowd's gone quiet. He might actually lose.")
    MECHS = [_blow("Finishing Move", power=(1.3, 1.9)), _vuln("Reads You", per=(0.08, 0.1), power=(0.7, 1.0)), _absorb("Crowd Pleaser", school="holy", first=5, fill=(0.18, 0.22)), _wall("Plays for the Crowd", phase=2, first=2, thorns=(0.15, 0.2)), _wild("Doesn't Know How to Lose")]


# ================================================================ THE STORM NURSERY
@boss("Stormwright Volta")
class MatronVolta(WingBoss):
    MECHS = [_hold("On the Chain"), _cast("Turns Up the Coil", school="nature", first=4), _spread("Static Burn", dispel="magic"), _summon("Pulls the Lever", "Caged Squall", first=5)]


@boss("The Storm That Wouldn't Break")
class TheRunt(LastOne):
    PHASE_LINES = ("It's hit the bars so hard that the other cages have come open.", "The chain's gone. It fills the cage, and then it fills the room.")
    MECHS = [_remove("Drags You Up With It", school="nature"), _row("Down the Whole Gantry", first=2, school="nature"), _vuln("Static Shock", first=4, per=(0.08, 0.11), power=(0.7, 1.1)), _summon("The Others Get Out", "Half-Grown Thunderhead", phase=2), _wild("Off the Chain")]


# ================================================================ THE AXE
@boss("Keeper of the Edge")
class TheGrindstone(WingBoss):
    MECHS = [_soak("Down the Haft"), _absorb("Worn Thin", school="physical", first=4), _slow("Grit", dispel="disease"), _race("Put to the Wheel")]


@boss("The Axe That Was Here First")
class TheAxe(LastOne):
    PHASE_LINES = ("It turns over, and it's got another side.", "There isn't any hand on it now.")
    MECHS = [_blow("What It Was Made For"), _doom("Split Down the Middle", school="physical"), _steal("Off the Handle", first=5), _wall("The Sharp Side", phase=2, first=2), _wild("Swinging Free")]


# ================================================================ THE STAFF ROOM
@boss("The Invigilator")
class TheSupplyTeacher(WingBoss):
    MECHS = [_cast("Time's Up", school="arcane"), _hold("Stay in Your Seat", first=4), _reflect("Turn Over Your Papers", first=5), _stack("Ink in the Cut")]


@boss("The Last Examiner")
class TheInspector(LastOne):
    PHASE_LINES = ("He opens the door at the back, and everybody who didn't pass comes out of it.", "He's put down the pen. He's picked up the saw.")
    MECHS = [_doom("Insufficient"), _steal("Straps You Down"), _drain("Bleeds You"), _summon("The Unsuccessful", "Failed Candidate", phase=2, count=(3, 3)), _wild("The Practical")]


# ================================================================ THE NINTH RING
@boss("The Draughtsman's First Mistake")
class TheFirstMistake(WingBoss):
    MECHS = [_blow("Doesn't Add Up", school="arcane"), _spread("Crossed Lines", dispel="magic", school="arcane"), _remove("Rubbed Out", school="arcane", first=4), _again("Try That Again", first=5)]


@boss("The Ring Nobody Built")
class TheRingNobodyBuilt(LastOne):
    PHASE_LINES = ("It needs the stone, and it's looking at you.", "It's going up. There's going to be a park.")
    MECHS = [_row("Falls Into Place, Badly", first=2, school="arcane"), _soak("Load Test", school="arcane", first=5), _slow("Small Print", dispel="curse", school="arcane"), _absorb("Needs the Stone", school="arcane", phase=2, first=2), _wild("Going Up")]


# ================================================================ THE THIRD FUNERAL
@boss("The Undertaker Below")
class TheUndertaker(WingBoss):
    MECHS = [_vuln("Sized Up"), _remove("In You Go", school="shadow", first=4), _doom("Six Foot Down", first=5), _row("Shovels It In", first=3, school="shadow")]


@boss("The One in Your Place")
class YourOwnGoodSelf(LastOne):
    PHASE_LINES = ("The mourners have put their hats back on. They've started to close in.", "It looks at the hole in the floor, and it looks at you.")
    MECHS = [_reflect("Whatever You'd Have Done", power=(0.3, 0.55)), _steal("Takes Your Turn", first=5), _absorb("Better at It", school="holy", first=4, fill=(0.18, 0.22), burst=(0.25, 0.4)), _summon("Everybody's Come", "Black-Veiled Mourner", phase=2), _wild("Not Ready to Go")]


# ================================================================ TANK NINE
@boss("The Last Man Sent to Look")
class TheLastMan(WingBoss):
    MECHS = [_cast("Bangs on the Hatch, Again", school="physical"), _remove("Won't Let Go", first=4), _spread("Tank Lung"), _blow("Drops the Lamp", school="fire", first=5)]


@boss("Nine, Up to the Brim")
class NumberNine(LastOne):
    PHASE_LINES = ("There are faces in it, and some of them climb out.", "It's coming over the top.")
    MECHS = [_soak("To the Brim", school="frost"), _stack("Black Water", school="frost"), _doom("Face in the Water", first=4, school="frost"), _summon("The Ones It's Got", "Search Party", phase=2), _wild("Over the Top")]
