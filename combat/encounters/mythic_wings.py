"""
The mythic wings' sixteen bosses (tools/handbuilt_mythic_wings.py, tools/build_mythic.py; docs/mythic_design.md). They're only ever met on a mythic run, so every
mechanic below always runs, with the day's three affixes on top. Four a boss on the first, and three phases on each last. In a wing no two
bosses ask for the same pair of things.

  Old Scald                   Tops the Lake Up gives him his health back (interrupt it); Scalding, stacks on the back row (dispel the magic); Off the Ladle, a row (brace);
                              Needs More Coal (kill them)
  What Was Asleep (last)      Rolls Onto You (all brace); Can't Get Comfortable, stacks on the tank (cover them); from 65%, the crust comes off it and walks (kill them); from 30%, it's
                              wide awake, harder every turn. Blanket of Fire, a healing absorb (heal them free)
  The Stag Naralex Dreamed        Counted: somebody nods off (dispel the magic); One More Over the Fence (brace); Ninety-Nine Behind It (kill them); Drowsy slows the healer (poison)
  The Dream (last)            You're Falling takes a next turn (be braced); Somebody You Miss (burst them free); from 65%, It's the Dream Again sends spells back (hold them); from 30%, it's nearly
                              morning, harder every turn. You've Forgotten Something, a doom (curse)
  The Cellarman               Breathe In (interrupt him); Corked: somebody's held (dispel the magic); The Year of the Plague, jumping (disease); Off the Top Shelf (brace)
  The Thirteenth Guest (last) Main Course on whoever's lowest (heal through it); Between Courses: every blow's answered (stop hitting her); from 65%, the other twelve get up and go for the
                              healer (pull them off); from 30%, she's stopped using the cutlery, harder every turn. Shows You Her Teeth, stacks on the tank (cover them)
  The Last of the Tide        Comes In All at Once (all brace); In Your Lungs, a healing absorb (heal them free); Riptide takes a next turn (be braced); Salt in It, stacks on the back row
  The One Holding (last)      A Little Bit Gets Out, a row (brace); Pressed to the Wall (burst them free); from 65%, what's left of the sea comes to help (kill them); from 30%, it can't hold it any longer
                              (a race). Cold Spot slows the healer (poison)
  Miss Ondine Fell            Your Card, Please (interrupt her); Final Notice, a doom (curse); No Talking sends spells back (hold them); Next! goes for the healer (pull them off)
  The Longest Overdue (last)  Throws the Book (brace); Knows How It Ends, stacks on the back row (dispel the magic); from 65%, Read That Bit Again gives him his health back (interrupt it); from 30%, two
                              pages left, harder every turn. Footnotes, jumping (disease)
  The Father                  Say That Again (interrupt him); Penance on whoever's lowest (heal through it); Thirty Years of It, stacks on the tank (cover them); Behind the Little Door (burst them free)
  Everything (last)           Everybody Hears (all brace); The One Thing, a doom (curse); from 65%, small lies get up (kill them); from 30%, it all comes out, harder every turn. Your Own Words
                              sends spells back (hold them)
  The Warden                  Into the Cell takes somebody away (burst them free); Roll Call, a row (brace); Eyes Front: every blow's answered (stop hitting it); Signed In, a doom (curse)
  The Escapee (last)          Where Is It? (brace); Squashed, a healing absorb (heal them free); from 65%, moths (kill them); from 30%, it's overtired, harder every turn. Fluff in the Throat, jumping (disease)
  The Hauler                  Swinging Load, a row (brace); Rivets in the Joints, stacks on the tank (cover them); Overbalanced takes a next turn (be braced); Winding the Chain (a race)
  Inspector Vauss (last)      Mind Out! (all brace); Noted, stacks on the back row (dispel the magic); from 65%, Hold On to Something (burst them free); from 30%, he can see the bottom, harder every
                              turn. Safety Violation (interrupt him)
"""
import json
from pathlib import Path

from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _fix, _hold, _race, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.patterns import Patterned

_SCALE = None


def scale(name):
    """How hard this one hits, fitted by tools/fit_mythic.py: {"kit": its ordinary attacks, "hits": its mechanics}."""
    global _SCALE
    if _SCALE is None:
        try:
            _SCALE = json.loads((Path(__file__).resolve().parents[2] / "data/balance/mythic_wings.json").read_text(encoding="utf-8"))["bosses"]
        except (OSError, ValueError):
            _SCALE = {}
    return _SCALE.get(name) or {"kit": 0.55, "hits": 0.95}


class WingBoss(Patterned):
    def v(self, key):
        return scale(self.boss.name)["kit"] if key == "kit_damage" else super().v(key)

    def set_damage(self, power):
        return int(super().set_damage(power) * scale(self.boss.name)["hits"])


class LastOne(WingBoss):
    PHASES = (0.65, 0.30)


# ================================================================ THE DRAINED LAKE
@boss("Old Scald, Who Kept It Warm")
class OldScald(WingBoss):
    MECHS = [_again("Tops the Lake Up"), _stack("Scalding", school="fire"), _row("Off the Ladle", first=2, school="fire"), _summon("Needs More Coal", "Bathwater Cinder", first=5)]


@boss("What Was Asleep on the Bottom")
class AsleepOnTheBottom(LastOne):
    PHASE_LINES = ("The crust splits, and bits of it get up and walk.", "It's wide awake now, and it isn't happy about it.")
    MECHS = [_soak("Rolls Onto You"), _vuln("Can't Get Comfortable"), _absorb("Blanket of Fire", school="fire", first=4), _summon("Bits of the Bed", "Crust-Walker", phase=2), _wild("Wide Awake")]


# ================================================================ THE WAKING SIDE
@boss("The Stag Naralex Dreamed")
class TheThousandthSheep(WingBoss):
    MECHS = [_hold("Rooted Where You Stand"), _blow("Puts His Head Down", first=2), _summon("Calls the Herd", "Ram That Isn't Real", first=4), _slow("Drowsy")]


@boss("The Dream With Nobody In It")
class TheDream(LastOne):
    PHASE_LINES = ("You've had this dream before. So has it.", "It's getting light. The dream doesn't want it to.")
    MECHS = [_steal("You're Falling", first=3), _remove("Somebody You Miss", school="arcane"), _doom("You've Forgotten Something", first=4, school="arcane"), _reflect("It's the Dream Again", phase=2), _wild("Nearly Morning")]


# ================================================================ THE HOWLING CELLAR
@boss("The Cellarman, Who Only Sniffs")
class TheCellarman(WingBoss):
    MECHS = [_cast("Breathe In"), _hold("Corked", first=5), _spread("The Year of the Plague"), _blow("Off the Top Shelf", first=4)]


@boss("The Thirteenth Guest")
class TheThirteenthGuest(LastOne):
    PHASE_LINES = ("Twelve chairs scrape back.", "She puts down the fish knife.")
    MECHS = [_drain("Main Course on You", school="physical"), _wall("Between Courses", first=4), _vuln("Shows You Her Teeth"), _summon("The Other Twelve", "Dinner Guest, Seated", phase=2),
             _fix("Straight Across the Table", "Dinner Guest, Seated", phase=2), _wild("Stopped Using the Cutlery")]


# ================================================================ THE DRY SIDE
@boss("The Last of the Tide")
class TheLastOfTheTide(WingBoss):
    MECHS = [_soak("Comes In All at Once", school="frost"), _absorb("In Your Lungs", school="frost"), _steal("Riptide"), _stack("Licked Raw", school="frost")]


@boss("The One Holding Its Breath")
class HoldingItsBreath(LastOne):
    PHASE_LINES = ("What's left of the sea comes round the corner to help.", "It can't hold it any longer.")
    MECHS = [_row("A Little Bit Gets Out", first=2, school="frost"), _remove("Pressed to the Wall", first=4), _slow("Cold Spot", school="frost"), _summon("Comes to Help", "Leftover Water", phase=2), _wild("Can't Hold It")]


# ================================================================ LATE RETURNS
@boss("Miss Ondine Fell, the Late Desk")
class MissFell(WingBoss):
    MECHS = [_cast("Your Card, Please", school="arcane"), _doom("Final Notice", school="arcane"), _reflect("No Talking"), _summon("Next!", "Reader at the Back of the Queue", first=4), _fix("Pushes to the Front", "Reader at the Back of the Queue", first=4)]


@boss("The Longest Overdue")
class TheLongestOverdue(LastOne):
    PHASE_LINES = ("He loses his place, and he goes back a page.", "He's got two pages left.")
    MECHS = [_blow("Throws the Book"), _stack("Knows How It Ends"), _spread("Footnotes", school="arcane"), _again("Read That Bit Again", phase=2, first=5), _wild("Two Pages Left")]


# ================================================================ THE CONFESSIONAL
@boss("The Father Who Heard It All")
class TheFather(WingBoss):
    MECHS = [_cast("Say That Again"), _drain("Penance"), _vuln("Thirty Years of It"), _remove("Behind the Little Door", first=4)]


@boss("Everything You Ever Said in There")
class EverythingSaid(LastOne):
    PHASE_LINES = ("The small ones get up first.", "It's all coming out now.")
    MECHS = [_soak("Everybody Hears", school="shadow"), _doom("The One Thing"), _reflect("Your Own Words", first=5), _summon("Little White Ones", "Small Lie", phase=2, count=(3, 3)), _wild("It All Comes Out")]


# ================================================================ THE EMPTY CELL
@boss("The Warden of an Empty Room")
class TheWarden(WingBoss):
    MECHS = [_remove("Into the Cell"), _row("Roll Call", first=3), _wall("Eyes Front", first=5), _doom("Signed In", school="holy", first=4)]


@boss("The Escapee, Back for Its Blanket")
class TheEscapee(LastOne):
    PHASE_LINES = ("It shakes itself, and the moths come out.", "It's overtired, and there's no talking to it.")
    MECHS = [_blow("Where Is It?"), _absorb("Squashed", school="physical"), _spread("Fluff in the Throat"), _summon("Out Come the Moths", "Drowse-Moth", phase=2, count=(3, 3)), _wild("Overtired")]


# ================================================================ THE UPSIDE FLOOR
@boss("The Hauler That Let Go")
class TheHauler(WingBoss):
    MECHS = [_row("Swinging Load", first=2), _vuln("Rivets in the Joints"), _steal("Overbalanced"), _race("Winding the Chain")]


@boss("Inspector Vauss, Still Falling")
class InspectorVauss(LastOne):
    PHASE_LINES = ("He's coming round again, and he's reaching for you.", "He can see the bottom.")
    MECHS = [_soak("Mind Out!"), _stack("Noted"), _cast("Safety Violation", school="arcane"), _remove("Hold On to Something", phase=2), _wild("He Can See the Bottom")]
