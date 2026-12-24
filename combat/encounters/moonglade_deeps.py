"""
Moonglade's three dungeons (tools/handbuilt_moonglade_deeps.py, tools/build_moonglade_deeps_content.py; docs/moonglade_deeps.md).
Two mechanics a boss on normal and a new one on heroic, and inside each dungeon no normal answer repeats before the last boss.

THE BARROW DENS (58-60): the sleepers have built a door out of their beds
  Warden Thornwake       Swings the Bed (brace); Dead Weight, stacks on the back row (dispel the magic). Heroic: Turns Over (a row, brace).
  Mother Bristle         Rolls Over in Her Sleep, stacks on the tank (cover them); Don't Wake the Bear: every blow that lands is answered
                         (stop hitting her). Heroic: her cubs go for the healer (pull them off).
  The Nineteen           Everybody Turns Over at Once (all brace); Another One Gets Up (kill them). Heroic: Same Dream (interrupt it).
  Old Hollin             Measure Twice (interrupt it); Nailed Into the Frame (burst them free). Heroic: he works faster (a race).
  The Night Nurse        Something to Help You Sleep slows the healer (cure the poison); Hold Still, Dear, a healing absorb (heal them free).
                         Heroic: Lights Out takes someone's next turn (be braced).
  Selwyn Duskmantle      Answers for Both of You sends spells back (hold them); Your Turn to Dream takes someone's next turn (be braced).
                         Heroic: What It Said to Him, a doom (remove the curse).
  The Door (last)        Three phases. It Opens From Underneath, a doom (remove the curse); from 65%, somebody comes through (kill them);
                         from 30%, it opens wider every turn. Heroic: Out of Bed, Everyone (all brace).

THE EMPTY GLADE (58-60): Moonglade with nobody in it
  The Long Way Round     Back Where You Started takes someone's next turn (be braced); Runs Straight Through You (a row, brace). Heroic: Lost
                         holds someone (burst them free).
  Ysolde, Warden of      Somebody's Here, her hounds go for the healer (pull them off); The Changing of Nobody, stacks on the tank (cover
  Nobody                 them). Heroic: Halt in the Name of Nobody (interrupt it).
  Nobody's Garden        In Bloom, stacks on the back row (dispel the magic); Don't Pick the Flowers: every blow's answered (stop hitting it).
                         Heroic: Hay Fever, jumping (cure the disease).
  The Lake, Overhead     The Whole Lake Comes Down (all brace); Lungful of Lake, jumping (cure the disease). Heroic: Under It (heal them free).
  The Man Who Went Back  Stay for Breakfast, a healing absorb (heal them free); You're the Dream sends spells back (hold them). Heroic: the
  to Sleep               morning gets closer (a race).
  Keeper Remulos,        Walks On in His Sleep (interrupt it); Four Hooves, a warned blow that carries (brace). Heroic: Grove Mist slows the
  Asleep                 healer (cure the poison). He's woken, he isn't killed.
  The Moon's Dream       Three phases. What It Remembers, a doom (remove the curse); from 65%, Everybody Who's Dreaming (kill them); from 30%,
  of Itself (last)       brighter every turn. Heroic: Dreams It Again puts its health back (interrupt it).

THE DROWNED MOON (60, two floors): what the elves locked up
  The Stair-Keeper       One Step Down, a warned blow that carries (brace); Ten Thousand Years of Water, stacks on the tank (cover them). Heroic:
                         Low Ceiling (a row, brace).
  High Priestess         The Old Words (interrupt it); Locked In, a healing absorb (heal them free). Heroic: Turn the Key, a doom (remove the curse).
  Ilsaveth
  The Mirror-Wright      Every Word Reversed sends spells back (hold them); Your Reflection steps out (kill it). Heroic: Seven Years of It, stacks
                         on the back row (dispel the magic).
  The Fish That          Heard You Coming takes someone's next turn (be braced); Ringing in the Water slows the healer (cure the poison). Heroic: the
  Listened               eels go for the healer (pull them off).
  The Tide Engine        High Tide on a row (brace); Low Tide: the plates close and every blow's answered (stop hitting it). Heroic: it's winding up
                         (a race).
  The Moon's Guest       Keeps You Company, on whoever's lowest (heal through it); Comes Up From Behind takes someone away (burst them free).
  (the lower floor)      Heroic: Something It Caught Down Here, jumping (cure the disease).
  The Other Moon (last)  Three phases. The Pull of It, stacks on the back row (dispel the magic); from 70%, Everyone Who Drowned (kill them) and
                         Moonfall, shared by everyone (all brace); from 35%, it's full, and it's brighter every turn. Heroic: Your Place in the
                         Sky, a doom (remove the curse).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class MoongladeBoss(Patterned):
    KIT = (0.85, 0.7)


def _blow(name, **kw):
    return M("blow", name, **{**dict(at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4), spill=(0.3, 0.45), punish=(4, 10)), **kw})


def _stack(name, **kw):
    return M("stack", name, **{**dict(at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.18), dispel="magic",
                                      school="arcane", answer="dispel it (magic)"), **kw})


def _vuln(name, **kw):
    return M("vuln", name, **{**dict(every=(3, 2), first=2, per=(0.08, 0.14), cap=(5, 4), power=(0.7, 1.3), spill=(0.35, 0.5), punish=(5, 10)), **kw})


def _wall(name, **kw):
    return M("wall", name, **{**dict(every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)), **kw})


def _cast(name, **kw):
    return M("cast", name, **{**dict(every=(5, 4), first=3, window=2, power=(0.3, 0.9), school="shadow", punish=(3, 10)), **kw})


def _absorb(name, **kw):
    return M("absorb", name, **{**dict(every=(7, 6), first=3, fill=(0.18, 0.28), turns=(4, 4), burst=(0.25, 0.6), school="shadow", punish=(3, 10)), **kw})


def _doom(name, **kw):
    return M("doom", name, **{**dict(every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5), dispel="curse", school="shadow",
                                     punish=(4, 10)), **kw})


def _slow(name, **kw):
    return M("slow", name, **{**dict(at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5), dispel="poison", school="nature"), **kw})


def _spread(name, **kw):
    return M("spread", name, **{**dict(every=(4, 3), first=2, power=(0.2, 0.42), dispel="disease", school="nature"), **kw})


def _remove(name, **kw):
    return M("remove", name, **{**dict(every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.1), dot=(0.4, 0.6), school="physical"), **kw})


def _steal(name, **kw):
    return M("steal", name, **{**dict(every=(6, 5), first=4, turns=(2, 2), punish=(3, 8)), **kw})


def _soak(name, **kw):
    return M("soak", name, **{**dict(every=(7, 6), first=3, turns=2, power=(1.4, 2.5), school="physical"), **kw})


def _summon(name, creature, **kw):
    return M("summon", name, **{**dict(every=(7, 6), first=2, creature=creature, count=(2, 2), hp=(0.05, 0.05), damage=(0.5, 0.6)), **kw})


def _reflect(name, **kw):
    return M("reflect", name, **{**dict(every=(6, 5), first=3, turns=(2, 2), power=(0.3, 0.8)), **kw})


def _race(name):
    return M("timer", name, heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))


H = dict(heroic=True)


# ============================================================================== THE BARROW DENS

@boss("Warden Thornwake")
class WardenThornwake(MoongladeBoss):
    KIT = (0.64, 0.66)
    MECHS = [_blow("Swings the Bed"), _stack("Dead Weight"),
             M("row", "Turns Over", every=(0, 5), first=4, turns=2, power=(0.0, 1.3), school="physical", **H)]


@boss("Mother Bristle")
class MotherBristle(MoongladeBoss):
    KIT = (0.9, 0.8)
    MECHS = [_vuln("Rolls Over in Her Sleep"), _wall("Don't Wake the Bear"),
             M("fixate", "Cubs in the Leaves", every=(0, 5), first=4, creatures=["Low Bear"], **H)]


@boss("The Nineteen")
class TheNineteen(MoongladeBoss):
    MECHS = [_soak("Everybody Turns Over at Once"), _summon("Another One Gets Up", "Sleepwalking Wakened", first=4), _cast("The Same Dream", first=2, **H)]


@boss("Old Hollin")
class OldHollin(MoongladeBoss):
    MECHS = [_cast("Measure Twice", school="nature"), _remove("Nailed Into the Frame", first=4), _race("One More Before Morning")]


@boss("The Night Nurse")
class TheNightNurse(MoongladeBoss):
    KIT = (0.72, 0.5)
    MECHS = [_slow("Something to Help You Sleep"), _absorb("Hold Still, Dear", school="holy"), _steal("Lights Out", every=(0, 5), first=5, **H)]


@boss("Selwyn Duskmantle")
class SelwynDuskmantle(MoongladeBoss):
    MECHS = [_reflect("Answers for Both of You"), _steal("Your Turn to Dream"), _doom("What It Said to Him", every=(0, 5), first=3, **H)]


@boss("The Door")
class TheDoor(MoongladeBoss):
    KIT = (0.8, 0.6)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("Something knocks on the Door from the other side, and every sleeper in the room says \"Come in.\"",
                   "The beds pull apart down the middle. There's moonlight in the gap, and there are fingers holding on to the edge.")
    MECHS = [_doom("It Opens From Underneath"), _summon("Somebody Comes Through", "Bedside Shade", phase=2),
             M("ramp", "Wider", phase=3, per=(6, 9), cap=(6, 6)), _soak("Out of Bed, Everyone", every=(0, 6), first=4, power=(0.0, 2.6), school="shadow", **H)]


# ============================================================================== THE EMPTY GLADE

@boss("The Long Way Round")
class TheLongWayRound(MoongladeBoss):
    KIT = (0.62, 0.34)
    MECHS = [_steal("Back Where You Started", first=3), M("row", "Runs Straight Through You", every=(5, 4), first=2, turns=2, power=(0.5, 1.4), school="nature"),
             _remove("Lost", every=(0, 6), first=5, school="nature", **H)]


@boss("Ysolde, Warden of Nobody")
class Ysolde(MoongladeBoss):
    KIT = (0.72, 0.9)
    MECHS = [M("fixate", "Somebody's Here", every=(5, 4), first=2, creatures=["Green Dream Hound"]), _vuln("The Changing of Nobody", first=3),
             _cast("Halt, in the Name of Nobody", every=(0, 5), first=4, school="nature", **H)]


@boss("Nobody's Garden")
class NobodysGarden(MoongladeBoss):
    MECHS = [_stack("In Bloom", school="nature"), _wall("Don't Pick the Flowers"), _spread("Hay Fever", every=(0, 4), first=4, **H)]


@boss("The Lake, Overhead")
class TheLakeOverhead(MoongladeBoss):
    KIT = (0.54, 0.42)
    MECHS = [_soak("The Whole Lake Comes Down", school="frost"), _spread("Lungful of Lake", school="frost"), _absorb("Under It", every=(0, 6), first=4, school="frost", **H)]


@boss("The Man Who Went Back to Sleep")
class TheManWhoWentBackToSleep(MoongladeBoss):
    KIT = (0.52, 0.18)
    MECHS = [_absorb("Stay for Breakfast", school="nature"), _reflect("You're the Dream", first=4), _race("Nearly Morning")]


@boss("Keeper Remulos, Asleep")
class KeeperRemulosAsleep(MoongladeBoss):
    KIT = (0.6, 0.58)
    MECHS = [_cast("Walks On in His Sleep", school="nature"), _blow("Four Hooves", first=4), _slow("Grove Mist", every=(0, 4), first=3, **H)]


@boss("The Moon's Dream of Itself")
class TheMoonsDream(MoongladeBoss):
    KIT = (0.52, 0.54)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I was the one in the water,\" it says. \"I was the one they looked at. Everybody's asleep now. Everybody can look.\"",
                   "The light gets up off the floor, and there's a great deal of it. Somewhere a long way under you, a chain breaks.")
    MECHS = [_doom("What It Remembers", school="arcane"), _summon("Everybody Who's Dreaming", "Empty Robe", phase=2),
             M("ramp", "Brighter", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Dreams It Again", every=(0, 6), first=4, window=2, power=(0.0, 0.4), effect="rewind", turns=(0, 3), school="arcane", punish=(0, 6), **H)]


# ============================================================================== THE DROWNED MOON

@boss("The Stair-Keeper")
class TheStairKeeper(MoongladeBoss):
    KIT = (1.0, 1.15)
    MECHS = [_blow("One Step Down"), _vuln("Ten Thousand Years of Water"), M("row", "Low Ceiling", every=(0, 5), first=4, turns=2, power=(0.0, 1.3), school="physical", **H)]


@boss("High Priestess Ilsaveth")
class HighPriestessIlsaveth(MoongladeBoss):
    KIT = (0.72, 0.5)
    MECHS = [_cast("The Old Words", school="arcane"), _absorb("Locked In", first=4, school="arcane"), _doom("Turn the Key", every=(0, 5), first=3, **H)]


@boss("The Mirror-Wright")
class TheMirrorWright(MoongladeBoss):
    MECHS = [_reflect("Every Word Reversed", first=2), _summon("Your Reflection", "Drowned Novice", count=(1, 2), hp=(0.08, 0.06), first=4),
             _stack("Seven Years of It", every=(0, 3), first=3, **H)]


@boss("The Fish That Listened")
class TheFishThatListened(MoongladeBoss):
    MECHS = [_steal("Heard You Coming", first=3), _slow("Ringing in the Water", school="frost"),
             M("fixate", "Here They Come", every=(0, 5), first=4, creatures=["Blind Cave Eel"], **H)]


@boss("The Tide Engine")
class TheTideEngine(MoongladeBoss):
    KIT = (0.85, 0.55)
    MECHS = [M("row", "High Tide", every=(5, 4), first=2, turns=2, power=(0.5, 1.4), school="frost"), _wall("Low Tide", first=4), _race("Winding Up")]


@boss("The Moon's Guest")
class TheMoonsGuest(MoongladeBoss):
    KIT = (0.36, 0.22)
    MECHS = [M("drain", "Keeps You Company", at="lowest", every=(4, 3), first=2, power=(0.5, 0.9), school="shadow"), _remove("Comes Up From Behind", first=3, school="shadow"),
             _spread("Something It Caught Down Here", every=(0, 4), first=4, **H)]


@boss("The Other Moon")
class TheOtherMoon(MoongladeBoss):
    KIT = (0.48, 0.48)
    PHASES = (0.7, 0.35)
    PHASE_LINES = ("Another chain goes. \"There were two of us,\" says the Other Moon. \"You only ever looked up at the one.\"",
                   "The Other Moon's full. There isn't a shadow left anywhere in the room, including yours.")
    MECHS = [_stack("The Pull of It"), _summon("Everyone Who Drowned", "Drowned Sentinel", phase=2), _soak("Moonfall", phase=2, first=4, power=(1.2, 2.4), school="arcane"),
             M("ramp", "Full", phase=3, per=(6, 9), cap=(6, 6)), _doom("Your Place in the Sky", every=(0, 5), first=3, **H)]
