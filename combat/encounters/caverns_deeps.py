"""
The Caverns of Time's five dungeons (tools/handbuilt_caverns_deeps.py, tools/build_caverns_deeps.py; docs/caverns_of_time_brief.md).
Heroic only, so every mechanic below always runs. Three a boss, and inside a dungeon no two bosses ask for the same pair of things. Each
dungeon's last boss has three phases.

THE MAKERS' YARD: whoever made the animals has gone home
  The Offcut             Swings Whatever's Loose (brace); More Bits (kill them); Badly Stuck On, stacks on the back row (dispel the magic)
  Legs, Assorted         Trodden On, a row (brace); All of Them at Once, stacks on the tank (cover them); Tangled Up In It (burst them free)
  The Horse That Was     Wants the Water, on whoever's lowest (heal through it); Thrashing: every blow's answered (stop hitting it); Pond Fever, jumping (disease)
  Meant to Be a Fish
  The Colour That Got    Still Wet slows the healer (poison); Every Colour There Is sends spells back (hold them); A Colour You Haven't Got a Name For, a doom (curse)
  Out
  The Kiln, Still Hot    The Door's Open (all brace); Hotter (a race); Baked In, a healing absorb (heal them free)
  The Wheel              Round Again (interrupt it); Thrown Off the Wheel takes someone's next turn (be braced); Wet Clay, stacks on the tank (cover them)
  The First Attempt        Three phases. Like This? (brace); from 65%, Copies of a Copy (kill them); from 30%, it's nearly right (harder every turn). Start Over puts
  (last)                 its health back (interrupt it).
THE HOUR THAT STUCK: the same room, three times
  The Kettle, Just       Whistling (interrupt it); Scalded, stacks on the tank (dispel the magic); Boiling Over (all brace)
  Boiling
  Wren Adley, Who's      Mind the Step takes someone's next turn (be braced); Lamp Oil Everywhere, jumping (disease); Shutters in the Wind, a row (brace)
  Only Just Started
  The Boat Coming In     Straight Through the Wall (brace); Held Under, a healing absorb (heal them free); The Crew Come Up for the healer (pull them off)
  Wren Adley, Half an    Said It Before sends spells back (hold them); She's Been Up All Night slows the healer (poison); Every Stair in the House, stacks on the
  Hour Later             tank (cover them)
  The Gull, the Window,  Through the Glass, on whoever's lowest (heal through it); Glass Everywhere, stacks on the back row (dispel the magic); Wings Up: every blow's
  the Glass              answered (stop hitting it)
  The Last Stroke        Bong (all brace); Caught in the Rope (burst them free); It's About to Strike (a race)
  The Keeper of the      Three phases. The Lamp Comes Round on a row (brace); from 65%, the hour starts again and gives him his health back (interrupt it); from 30%, it's
  Stuck Hour (last)      one minute to, and every turn's worse. You've Been Here Before, a doom (curse).
THE FESTIVAL HOUSE: every guest thinks that one of the others is ill
  The Doorman            Open Wide (interrupt him); Not Tonight, a warned blow (brace); Coat Check: somebody's held (dispel the magic)
  The Cook               Something in the Soup, jumping (disease); Seconds, on whoever's lowest (heal through it); The Whole Tray (all brace)
  The Lady With All the  Red Queen, a doom (curse); Up Her Sleeve sends spells back (hold them); The Other Players (kill them)
  Red Cards
  Doctor Maerel          Take Two of These slows the healer (poison); Bleeding the Patient, a healing absorb (heal them free); This Won't Hurt takes a next turn (be braced)
  The Rose That Was Fed  Reaching for You (burst them free); Thorns Up: every blow's answered (stop hitting it); Pollen on the Tongue, stacks on the back row (dispel the magic)
  The Ninth Dance        Change Partners goes for the healer (pull them off); Trodden Toes, stacks on the tank (cover them); Faster (a race)
  The Guest Who Brought  Three phases. The First Cough, jumping (disease); from 65%, Everyone Feels Marvellous (kill them); from 30%, the fever breaks, harder every turn.
  It (last)              A Kiss on Both Cheeks (all brace).
THE NINTH GENERATION: the exams are this week
  Sergeant Ruk           Name! (interrupt him); Late Again: somebody's held (dispel the magic); Six of the Best (brace)
  Mistress Vhal          Eat It All slows the healer (poison); Finish What's on Your Plate, a healing absorb (heal them free); The Whole Pot (all brace)
  The Skeleton           Loose in the Cupboard (burst them free); Bone Dust, stacks on the back row (dispel the magic); Ribs Shut: every blow's answered (stop hitting it)
  Mister Gort            Fetch! sets the hounds on the healer (pull them off); One More Lap, a row (brace); Extra Time (a race)
  Professor Nix          Repeat After Me sends spells back (hold them); An Irregular Curse, a doom (curse); Open Your Books: books get up (kill them)
  The Headmistress       My Study takes a next turn (be braced); Very Disappointed, stacks on the tank (cover them); Lines, on whoever's lowest (heal through it)
  The Valedictorian   Three phases. Full Marks (brace); from 65%, The Whole Year Stands Up (kill them); from 30%, one last question, harder every turn. A Correct Answer
  (last)                 (interrupt her).
THE OLD DRAG, two floors: down through what was here before
  The Street-Sweeper     Dust in the Eyes slows the healer (poison); The Long Broom, a row (brace); Swept Up (burst them free)
  The Auctioneer         Going Once (interrupt him); Sold! a doom (curse); Any More Bids?: every blow's answered (stop hitting him)
  Whatever's in Box      Opens a Crack takes a next turn (be braced); A Hand Comes Out, on whoever's lowest (heal through it); Mothballs, jumping (disease)
  Eleven
  The Champion Nobody    Crowd-Pleaser (brace); Nobody's Clapping, stacks on the tank (cover them); One Last Bout (a race)
  Told
  The First Smith        Still Glowing, stacks on the back row (dispel the magic); Hammer and Anvil (all brace); Tempered: spells come back (hold them)
  The First One They     Whose Turn Is It, a healing absorb (heal them free); Come and Sit by Me (kill them); Cold Ground: somebody's held (dispel the magic)
  Buried
  What the City Sat On   Three phases. It Rolls Over (all brace); from 65%, what lives on it comes for the healer (pull them off); from 30%, it's waking up, harder every
  (last)                 turn. Two Hundred Years of Rent, a doom (curse).
"""
import json
from pathlib import Path

from combat.encounters import boss
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.patterns import M, Patterned


_SCALE = None


def scale(name):
    """How hard this one hits: {"kit": its ordinary attacks, "hits": its mechanics}, fitted by tools/fit_caverns_deeps.py."""
    global _SCALE
    if _SCALE is None:
        try:
            _SCALE = json.loads((Path(__file__).resolve().parents[2] / "data/balance/caverns_deeps.json").read_text(encoding="utf-8"))["bosses"]
        except (OSError, ValueError):
            _SCALE = {}
    return _SCALE.get(name) or {"kit": 0.62, "hits": 1.0}


class AgeDeep(Patterned):
    """Level 60, elite, heroic."""

    def v(self, key):
        return scale(self.boss.name)["kit"] if key == "kit_damage" else super().v(key)

    def set_damage(self, power):
        return int(super().set_damage(power) * scale(self.boss.name)["hits"])


def _row(name, **kw):
    return M("row", name, **{**dict(every=(5, 4), first=3, turns=2, power=(0.5, 1.2), school="physical"), **kw})


def _race(name):
    return M("timer", name, after=(12, 12), per=(10, 10), cap=(6, 6))


def _drain(name, **kw):
    return M("drain", name, **{**dict(at="lowest", every=(4, 3), first=2, power=(0.5, 0.8), school="shadow"), **kw})


def _hold(name, **kw):
    return M("hold", name, **{**dict(every=(6, 5), first=3, count=(1, 1), turns=(1, 1)), **kw})


def _fix(name, *creatures, **kw):
    return M("fixate", name, **{**dict(every=(5, 4), first=3, creatures=list(creatures)), **kw})


def _again(name, **kw):
    return _cast(name, **{**dict(every=(6, 6), first=4, power=(0.3, 0.4), effect="rewind", turns=(2, 3), school="arcane", punish=(4, 6)), **kw})


def _wild(name):
    return M("ramp", name, phase=3, per=(6, 9), cap=(6, 6))


# ============================================================================== THE MAKERS' YARD
@boss("The Offcut")
class TheOffcut(AgeDeep):
    MECHS = [_blow("Swings Whatever's Loose"), _summon("More Bits", "Wet Clay Hand", first=4), _stack("Badly Stuck On", school="nature")]


@boss("Legs, Assorted")
class LegsAssorted(AgeDeep):
    MECHS = [_row("Trodden On", first=2), _vuln("All of Them at Once", first=3), _remove("Tangled Up In It", first=5)]


@boss("The Horse That Was Meant to Be a Fish")
class TheHorseFish(AgeDeep):
    MECHS = [_drain("Wants the Water", school="frost"), _wall("Thrashing", first=4), _spread("Pond Fever")]


@boss("The Colour That Got Out")
class TheColour(AgeDeep):
    MECHS = [_slow("Still Wet"), _reflect("Every Colour There Is"), _doom("A Colour You Haven't Got a Name For", first=4, school="arcane")]


@boss("The Kiln, Still Hot")
class TheKiln(AgeDeep):
    MECHS = [_soak("The Door's Open", school="fire"), _race("Hotter"), _absorb("Baked In", first=5, school="fire")]


@boss("The Wheel")
class TheWheel(AgeDeep):
    MECHS = [_cast("Round Again", school="nature"), _steal("Thrown Off the Wheel"), _vuln("Wet Clay")]


@boss("The First Attempt")
class TheFirstDraft(AgeDeep):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("The First Attempt holds up its own hand and counts the fingers. It gets a different answer. It pulls two smaller ones out of its side to see if they know.",
                   "\"Like this,\" says the First Draft. It's got your voice nearly right. \"Is it like this? Is it like this?\"")
    MECHS = [_blow("Like This?"), _summon("Copies of a Copy", "Eyeless Try", phase=2), _wild("Nearly Right"), _again("Start Over", school="nature")]


# ============================================================================== THE HOUR THAT STUCK
@boss("The Kettle, Just Boiling")
class TheKettle(AgeDeep):
    MECHS = [_cast("Whistling", school="fire", first=2), _stack("Scalded", at="tank", school="fire"), _soak("Boiling Over", school="fire", first=4)]


@boss("Wren Adley, Who's Only Just Started")
class WrenAdley(AgeDeep):
    MECHS = [_steal("Mind the Step", first=3), _spread("Lamp Oil Everywhere"), _row("Shutters in the Wind")]


@boss("The Boat Coming In")
class TheBoat(AgeDeep):
    MECHS = [_blow("Straight Through the Wall"), _absorb("Held Under", school="frost", first=4), _fix("The Crew Come Up", "Water on the Stairs")]


@boss("Wren Adley, Half an Hour Later")
class WrenAdleyLater(AgeDeep):
    MECHS = [_reflect("Said It Before"), _slow("She's Been Up All Night", school="shadow"), _vuln("Every Stair in the House")]


@boss("The Gull, the Window, the Glass")
class TheGull(AgeDeep):
    MECHS = [_drain("Through the Glass", school="physical"), _stack("Glass Everywhere"), _wall("Wings Up", first=4)]


@boss("The Last Stroke")
class TheLastStroke(AgeDeep):
    MECHS = [_soak("Bong", school="arcane", first=2), _remove("Caught in the Rope", first=4), _race("It's About to Strike")]


@boss("The Keeper of the Stuck Hour")
class TheKeeper(AgeDeep):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"Is that you?\" says the Keeper. The lamp in his head swings all the way round, and you're standing where you were standing a minute ago.",
                   "The clocks in his chest all move at once. It's one minute to. It's never been one minute to before, and he puts his hands over them.")
    MECHS = [_row("The Lamp Comes Round", first=3, school="holy", power=(0.4, 0.7)), _again("Is That You?", phase=2, first=2), _wild("One Minute To"), _doom("You've Been Here Before", first=4)]


# ============================================================================== THE FESTIVAL HOUSE
@boss("The Doorman, Who Looked at Your Tongue")
class TheDoorman(AgeDeep):
    MECHS = [_cast("Open Wide", first=2), _blow("Not Tonight", first=4), _hold("Coat Check")]


@boss("The Cook Who Tasted Everything")
class TheCook(AgeDeep):
    MECHS = [_spread("Something in the Soup"), _drain("Seconds"), _soak("The Whole Tray")]


@boss("The Lady With All the Red Cards")
class TheLadyRed(AgeDeep):
    MECHS = [_doom("Red Queen"), _reflect("Up Her Sleeve", first=4), _summon("The Other Players", "Masked Guest", first=3)]


@boss("Doctor Maerel, Quite Well, Thank You")
class DoctorMaerel(AgeDeep):
    MECHS = [_slow("Take Two of These"), _absorb("Bleeding the Patient", first=4), _steal("This Won't Hurt", first=5)]


@boss("The Rose That Was Fed")
class TheRose(AgeDeep):
    MECHS = [_remove("Reaching for You", school="nature"), _wall("Thorns Up", first=4), _stack("Pollen on the Tongue", school="nature")]


@boss("The Ninth Dance")
class TheNinthDance(AgeDeep):
    MECHS = [_fix("Change Partners", "Waltzing Pair", first=2), _vuln("Trodden Toes"), _race("Faster")]


@boss("The Guest Who Brought It")
class TheGuestWhoBroughtIt(AgeDeep):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I do feel wonderful,\" says the guest, and every one of the others says it too, in the same breath. The doors open, and they come in, smiling.",
                   "She takes the mask off. She's got the loveliest colour in her cheeks, and she's burning up. \"I only shook her hand,\" she says.")
    MECHS = [_spread("The First Cough"), _summon("Everyone Feels Marvellous", "Masked Guest", phase=2), _wild("The Fever Breaks"), _soak("A Kiss on Both Cheeks", school="shadow", first=4)]


# ============================================================================== THE NINTH GENERATION
@boss("Sergeant Ruk, Who Takes the Register")
class SergeantRuk(AgeDeep):
    MECHS = [_cast("Name!", first=2, school="fire"), _hold("Late Again"), _blow("Six of the Best", first=4)]


@boss("Mistress Vhal, School Dinners")
class MistressVhal(AgeDeep):
    MECHS = [_slow("Eat It All"), _absorb("Finish What's on Your Plate"), _soak("The Whole Pot", first=4, school="nature")]


@boss("The Skeleton From the Biology Cupboard")
class TheSkeleton(AgeDeep):
    MECHS = [_remove("Loose in the Cupboard", first=3), _stack("Bone Dust", school="shadow"), _wall("Ribs Shut", first=5)]


@boss("Mister Gort, Games")
class MisterGort(AgeDeep):
    MECHS = [_fix("Fetch!", "Kennel Retriever", first=2), _row("One More Lap"), _race("Extra Time")]


@boss("Professor Nix, Dead Languages")
class ProfessorNix(AgeDeep):
    MECHS = [_reflect("Repeat After Me", first=2), _doom("An Irregular Curse"), _summon("Open Your Books", "Chalk Imp", first=4)]


@boss("The Headmistress")
class TheHeadmistress(AgeDeep):
    MECHS = [_steal("My Study", first=3), _vuln("Very Disappointed"), _drain("Lines")]


@boss("The Valedictorian")
class TheValedictorian(AgeDeep):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"Please, Miss,\" says the Top of the Class. She hasn't taken her eyes off you. \"They're cheating.\" And the whole year gets up.",
                   "\"I've read about you,\" she says. \"You're in the book. It says that you all died.\" She turns over the last page. \"It'll be right in a minute.\"")
    MECHS = [_blow("Full Marks"), _summon("The Whole Year Stands Up", "Final-Year Cadet", phase=2), _wild("One Last Question"), _cast("A Correct Answer", first=4, school="fire")]


# ============================================================================== THE OLD DRAG
@boss("The Street-Sweeper")
class TheStreetSweeper(AgeDeep):
    MECHS = [_slow("Dust in the Eyes"), _row("The Long Broom"), _remove("Swept Up", first=5)]


@boss("The Auctioneer, Going Twice")
class TheAuctioneer(AgeDeep):
    MECHS = [_cast("Going Once", first=2), _doom("Sold!", first=3), _wall("Any More Bids?", first=4)]


@boss("Whatever's in Box Eleven")
class BoxEleven(AgeDeep):
    MECHS = [_steal("Opens a Crack", first=3), _drain("A Hand Comes Out"), _spread("Mothballs", school="shadow")]


@boss("The Champion Nobody Told")
class TheChampionNobodyTold(AgeDeep):
    MECHS = [_blow("Crowd-Pleaser"), _vuln("Nobody's Clapping"), _race("One Last Bout")]


@boss("The First Smith")
class TheFirstSmith(AgeDeep):
    MECHS = [_stack("Still Glowing", school="fire"), _soak("Hammer and Anvil", school="fire"), _reflect("Tempered", first=5)]


@boss("The First One They Buried")
class TheFirstBuried(AgeDeep):
    MECHS = [_absorb("Whose Turn Is It"), _summon("Come and Sit by Me", "First-Camp Shade", first=4), _hold("Cold Ground", first=5)]


@boss("What the City Sat On")
class WhatTheCitySatOn(AgeDeep):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It opens an eye. The eye's as wide as a cart, and there's a street reflected in it. Things that have been living on it start to climb down.",
                   "It's getting up. Dust comes down from the ceiling, and a long way above you somebody's shop sign falls off the wall.")
    MECHS = [_soak("It Rolls Over", first=2), _fix("What Lives on It", "Cave-Blind Wyvern", phase=2), _wild("Waking Up"), _doom("Two Hundred Years of Rent", first=4, school="nature")]
