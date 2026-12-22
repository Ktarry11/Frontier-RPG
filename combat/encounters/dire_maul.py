"""
Dire Maul (58-60): the High Wilderness's dungeon, three wings and the evening under the city, each its own run
(tools/handbuilt_dire_maul.py, tools/build_dire_maul_content.py; docs/dire_maul_brief.md).

No dungeon-wide rule. Two mechanics a boss on normal, a new one on heroic, and inside each wing no normal answer
repeats. Every boss also has a full kit of its own. The evening brings three things the game hasn't done before: a boss
that takes your next turn (steal), one that winds its own health back (a cast with effect="rewind"), and three who have
to fall together (company). They're in patterns.py for anyone to use.

THE WARPWOOD QUARTER
  Pusillin               Cousins Everywhere (kill them), Pocket Fire on a row (brace). Heroic: Light Fingers takes a turn.
  Lethtendris            Web of Hate, a stack on the back row (remove the curse); Pimgib goes for the healer (pull him
                         off). Heroic: Wound in Silk holds someone (heal them free).
  Hydrospawn             Rising Water (interrupt it); Undertow drags someone under (burst them free). Heroic: Massive
                         Geyser, shared by everyone (all brace).
  Glasskeeper Naevrin    Mirrored Glass: spells come back (hold them); Pollen Sleep slows the healer (cure the poison).
                         Heroic: Every Pane at Once (a race).
  Zevrim Thornhoof       Sacrifice, a doom (dispel the magic); Hoof and Thorn, a warned blow that carries (brace).
                         Heroic: Spoiled Blood, jumping (cure the disease).
  Alzzin (last)          Three shapes. Bark: every blow that lands is answered (stop hitting him). From 65%, the wolf:
                         stacks on the tank (someone else covers them). From 30%, himself, harder every turn. Heroic:
                         Fragment of the Garden, a doom.
  Isalien (heroic)       Moonfire Rain on a row, and her Starsworn stand with her: they have to fall together.

THE CAPITAL GARDENS
  Tendris Warpwood       Uprooted Grove (kill them); Grove's Weight, stacks on the tank (cover them). Heroic: Choked in
                         Ivy slows the healer (dispel the magic).
  Illyanna Ravenoak      She and Ferra fall together; Volley on a row (brace). Heroic: Marked Quarry on whoever's lowest.
  Magister Kalendris     Mind Flay (interrupt it); Whispering Shadow, jumping (dispel the magic). Heroic: Lost in the Dark
                         takes someone away (burst them free).
  Chamberlain Ilveran    Seating Plan holds someone (heal them free); Table Manners: every blow that lands is answered
                         (stop hitting him). Heroic: The Last Course, shared by everyone (all brace).
  Immol'thar             His eyes go for the healer (pull them off); Trample the Pylons, a warned blow that carries
                         (brace). Heroic: Portal of the Prison stacks on the tank (dispel the magic).
  Prince Tortheldrin     Three phases. Arcane Mirror: spells come back (hold them); A Thousand Years Owed, a doom (remove
  (last)                 the curse); from 30%, harder every turn. Heroic: Pylon Failure (interrupt it).
  Revanchion (heroic)    Wears What You Throw: spells come back; Shade of the Fire, stacks on the tank (cover them).

THE GORDOK COMMONS
  Guard Mol'dar          Straight Through You, a warned blow that carries (brace); Shout for the Barracks (kill them).
                         Heroic: Splintered Shield, stacks on the tank (cover them).
  Stomper Kreeg          Booze Spit slows the healer (cure the poison); Bar Fight on a row (brace). Heroic: Last Orders
                         (a race).
  Guard Fengus           The dogs go for the healer (pull them off); Fengus's Bellow (interrupt it). Heroic: Everybody
                         Shouts, shared by everyone (all brace).
  Guard Slip'kik         Frozen to the Floor (burst them free); Ice Lock, a stack on the back row (dispel the magic).
                         Heroic: He Falls on You, a warned blow.
  Captain Kromcrush      Retaliation: every blow that lands is answered (stop hitting him); Sundered Twice, stacks on the
                         tank (cover them). Heroic: his reavers stand with him, and they fall together.
  King Gordok (last)     War Stomp, shared by everyone (all brace); he and Cho'Rush fall together; from 35%, harder every
                         turn. Heroic: Mortal Wound stacks on the tank (cure the disease).
  Majordomo Saelhir      Dinner Is Served brings the staff (kill them); Your Coat, Sir takes someone's next turn (be
  (heroic)               braced).

THE EVENING BEFORE
  Captain Thalendir      Halt! takes someone's next turn (be braced); Locked Gate on a row (brace). Heroic: the same guard
                         back again (kill him).
  Starwright Ilthalas    Wind It Back (interrupt it, or he's where he was three turns ago); Slow Hour on the healer
                         (dispel the magic). Heroic: Falling Sky, shared by everyone (all brace).
  The Host at Supper     Three at one table, and they fall together; Poisoned Chalice, a doom (cure the poison). Heroic:
                         Second Helping on whoever's lowest.
  Prince Tortheldrin,    Three phases. How Does It End, someone held in a healing absorb (heal them free); Parry the
  the Evening Before     Years: spells come back (hold them); from 60%, stacks on the tank (cover them); from 25%, harder
  (last)                 every turn. Heroic: he winds it back too (interrupt it).
  The Unspent Hour       It takes two people's turns (be braced), winds itself back (interrupt it), and runs out (a race).
  (heroic)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class DireMaulBoss(Patterned):
    KIT = (1.0, 0.8)


# ============================================================================== THE WARPWOOD QUARTER

@boss("Pusillin")
class Pusillin(DireMaulBoss):
    KIT = (0.75, 0.38)
    MECHS = [M("summon", "Cousins Everywhere", every=(7, 6), first=2, creature="Pusillin's Cousin", count=(2, 2), hp=(0.05, 0.05),
               damage=(0.6, 0.6)),
             M("row", "Pocket Fire", every=(5, 4), first=3, turns=2, power=(0.5, 1.6), school="fire"),
             M("steal", "Light Fingers", heroic=True, every=(0, 5), first=3, turns=(2, 2), punish=(0, 8))]


@boss("Lethtendris")
class Lethtendris(DireMaulBoss):
    KIT = (0.98, 0.7)
    MECHS = [M("stack", "Web of Hate", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.2),
               dispel="curse", school="shadow", answer="remove the curse"),
             M("fixate", "Pimgib, Get Them", every=(5, 4), first=3, creatures=["Pimgib"]),
             M("absorb", "Wound in Silk", heroic=True, every=(0, 6), first=4, fill=(0.0, 0.3), turns=(0, 4),
               burst=(0.0, 0.7), school="shadow", punish=(0, 12))]


@boss("Hydrospawn")
class Hydrospawn(DireMaulBoss):
    KIT = (0.8, 0.34)
    MECHS = [M("cast", "Rising Water", every=(5, 4), first=4, window=2, power=(0.25, 0.65), school="frost",
               punish=(3, 10)),
             M("remove", "Undertow", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.13), dot=(0.4, 0.9),
               school="frost"),
             M("soak", "Massive Geyser", heroic=True, every=(0, 6), turns=2, power=(0.0, 2.2), school="frost")]


@boss("Glasskeeper Naevrin")
class GlasskeeperNaevrin(DireMaulBoss):
    KIT = (1.1, 0.9)
    MECHS = [M("reflect", "Mirrored Glass", every=(5, 4), first=3, turns=(2, 2), power=(0.3, 1.0)),
             M("slow", "Pollen Sleep", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5),
               dispel="poison", school="nature"),
             M("timer", "Every Pane at Once", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Zevrim Thornhoof")
class ZevrimThornhoof(DireMaulBoss):
    KIT = (0.92, 0.7)
    MECHS = [M("doom", "Sacrifice", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.2), spill=(0.3, 0.5),
               dispel="magic", school="shadow", punish=(5, 12)),
             M("blow", "Hoof and Thorn", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.6),
               spill=(0.3, 0.45), punish=(4, 10)),
             M("spread", "Spoiled Blood", heroic=True, every=(0, 3), first=2, power=(0.0, 0.6), dispel="disease",
               school="nature")]


@boss("Alzzin the Wildshaper")
class AlzzinTheWildshaper(DireMaulBoss):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("The bark splits off Alzzin in sheets, and there's a wolf underneath.",
                   "Alzzin stops changing. You're not sure he picked this one.")
    KIT = (0.88, 0.9)
    MECHS = [M("wall", "Bark of the Warpwood", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Wolf's Weight", phase=2, every=(2, 2), first=2, per=(0.08, 0.15), cap=(4, 4),
               power=(0.7, 1.4), spill=(0.35, 0.6), punish=(5, 12)),
             M("ramp", "No Shape at All", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "Fragment of the Garden", heroic=True, every=(0, 6), first=4, turns=(0, 3), power=(0.0, 1.2),
               spill=(0.0, 0.5), dispel="magic", school="nature", punish=(0, 12))]


@boss("Isalien")
class Isalien(DireMaulBoss):
    """Heroic only, on the Moonlit Walk."""
    KIT = (0.82, 0.38)
    MECHS = [M("row", "Moonfire Rain", every=(5, 4), first=2, turns=2, power=(0.6, 1.1), school="arcane"),
             M("company", "The Starsworn", creatures=["Eventide Guard", "Eventide Guard"], hp=(0.2, 0.2),
               damage=(0.6, 0.45), grace=(4, 4), per=(15, 20), mend=(0.2, 0.25), row="front",
               line="One of the Starsworn is down, and Isalien stops singing.",
               anger="Isalien's light pours into whoever's left standing.")]


# ============================================================================== THE CAPITAL GARDENS

@boss("Tendris Warpwood")
class TendrisWarpwood(DireMaulBoss):
    KIT = (1.9, 1.25)
    MECHS = [M("summon", "Uprooted Grove", every=(7, 6), first=2, creature="Warpwood Tangler", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.6, 0.8)),
             M("vuln", "Grove's Weight", every=(3, 2), first=2, per=(0.08, 0.15), cap=(5, 4), power=(0.7, 1.4),
               spill=(0.35, 0.6), punish=(5, 12)),
             M("slow", "Choked in Ivy", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 55), turns=(0, 4),
               dispel="magic", school="nature")]


@boss("Illyanna Ravenoak")
class IllyannaRavenoak(DireMaulBoss):
    KIT = (0.95, 0.65)
    MECHS = [M("company", "Huntress and Bear", creatures=["Ferra"], hp=(0.45, 0.45), damage=(0.7, 0.7), grace=(4, 3),
               per=(20, 35), mend=(0.2, 0.35), row="front", line="One of them is down, and the other one screams.",
               anger="Grief makes the one that's left faster, stronger and very hard to put down."),
             M("row", "Volley", every=(5, 4), first=3, turns=2, power=(0.5, 1.5)),
             M("drain", "Marked Quarry", heroic=True, at="lowest", every=(0, 3), first=2, power=(0.0, 1.0),
               school="physical")]


@boss("Magister Kalendris")
class MagisterKalendris(DireMaulBoss):
    KIT = (0.85, 0.28)
    MECHS = [M("cast", "Mind Flay", at="healer", effect="hit", every=(5, 4), first=3, window=2, power=(0.7, 1.25),
               school="shadow", punish=(3, 10)),
             M("spread", "Whispering Shadow", every=(4, 4), first=2, power=(0.2, 0.42), dispel="magic",
               school="shadow"),
             M("remove", "Lost in the Dark", heroic=True, every=(0, 5), first=4, turns=(0, 3), free=(0.0, 0.15),
               dot=(0.0, 1.0), school="shadow")]


@boss("Chamberlain Ilveran")
class ChamberlainIlveran(DireMaulBoss):
    KIT = (0.88, 0.68)
    MECHS = [M("absorb", "Seating Plan", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4), burst=(0.25, 0.7),
               school="arcane", punish=(4, 12)),
             M("wall", "Table Manners", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("soak", "The Last Course", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.0), school="arcane")]


@boss("Immol'thar")
class Immolthar(DireMaulBoss):
    KIT = (0.76, 0.48)
    MECHS = [M("fixate", "Eyes of Immol'thar", every=(5, 4), first=3, creatures=["Eye of Immol'thar"]),
             M("blow", "Trample the Pylons", at="tank", every=(5, 4), first=2, turns=2, power=(1.4, 2.7),
               spill=(0.35, 0.45), punish=(5, 10)),
             M("stack", "Portal of the Prison", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5),
               lasts=(8, 8), power=(0.0, 0.18), dispel="magic", school="shadow", answer="dispel it (magic)")]


@boss("Prince Tortheldrin")
class PrinceTortheldrin(DireMaulBoss):
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I kept them alive. Everyone who's left is alive because of me.\"",
                   "The last pylon stutters, and Tortheldrin reaches for whatever his people have left.")
    KIT = (0.66, 0.85)
    MECHS = [M("reflect", "Arcane Mirror", every=(6, 5), first=3, turns=(2, 2), power=(0.3, 1.0)),
             M("doom", "A Thousand Years Owed", every=(6, 5), first=2, turns=(3, 3), power=(0.55, 1.2),
               spill=(0.3, 0.5), dispel="curse", school="arcane", punish=(5, 12)),
             M("ramp", "Whoever's Left", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Pylon Failure", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 1.1),
               school="arcane", punish=(0, 10))]


@boss("Revanchion")
class Revanchion(DireMaulBoss):
    """Heroic only, in the Burned Gallery."""
    KIT = (1.0, 0.88)
    MECHS = [M("reflect", "Wears What You Throw", every=(5, 4), first=3, turns=(2, 2), power=(0.3, 0.9)),
             M("vuln", "Shade of the Fire", every=(3, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.8, 1.3),
               spill=(0.4, 0.5), school="fire", punish=(5, 10))]


# ============================================================================== THE GORDOK COMMONS

@boss("Guard Mol'dar")
class GuardMoldar(DireMaulBoss):
    KIT = (1.0, 0.85)
    MECHS = [M("blow", "Straight Through You", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.6),
               spill=(0.35, 0.45), punish=(4, 10)),
             M("summon", "Shout for the Barracks", every=(7, 6), first=2, creature="Gordok Brute", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.5, 0.6)),
             M("vuln", "Splintered Shield", heroic=True, every=(0, 2), first=2, per=(0.0, 0.15), cap=(0, 4),
               power=(0.0, 1.4), spill=(0.0, 0.6), punish=(0, 12))]


@boss("Stomper Kreeg")
class StomperKreeg(DireMaulBoss):
    KIT = (0.95, 0.75)
    MECHS = [M("slow", "Booze Spit", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5),
               dispel="poison", school="nature"),
             M("row", "Bar Fight", every=(5, 4), first=3, turns=2, power=(0.5, 1.6)),
             M("timer", "Last Orders", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Guard Fengus")
class GuardFengus(DireMaulBoss):
    KIT = (1.3, 0.72)
    MECHS = [M("fixate", "Loose the Dogs", every=(5, 4), first=3, creatures=["Gordok Mastiff"]),
             M("cast", "Fengus's Bellow", every=(5, 4), first=4, window=2, power=(0.25, 1.1), school="physical",
               punish=(3, 10)),
             M("soak", "Everybody Shouts", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.0))]


@boss("Guard Slip'kik")
class GuardSlipkik(DireMaulBoss):
    KIT = (0.52, 0.26)
    MECHS = [M("remove", "Frozen to the Floor", every=(6, 5), first=3, turns=(3, 2), free=(0.08, 0.12),
               dot=(0.35, 0.8), school="frost"),
             M("stack", "Ice Lock", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.06, 0.1),
               dispel="magic", school="frost", answer="dispel it (magic)"),
             M("blow", "He Falls on You", heroic=True, at="tank", every=(0, 6), first=5, turns=2, power=(0.0, 1.9),
               spill=(0.0, 0.35), punish=(0, 10))]


@boss("Captain Kromcrush")
class CaptainKromcrush(DireMaulBoss):
    KIT = (1.2, 1.12)
    MECHS = [M("wall", "Retaliation", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Sundered Twice", every=(3, 2), first=2, per=(0.08, 0.15), cap=(5, 4), power=(0.8, 1.4),
               spill=(0.35, 0.6), punish=(5, 12)),
             M("company", "The Captain's Reavers", heroic=True, creatures=["Gordok Reaver", "Gordok Reaver"],
               hp=(0.0, 0.18), damage=(0.0, 0.55), grace=(0, 4), per=(0, 20), mend=(0.0, 0.2), row="front",
               line="One of the captain's own is down, and the rest close up.",
               anger="Kromcrush's squad fights for the ones who fell.")]


@boss("King Gordok")
class KingGordok(DireMaulBoss):
    PHASES = (0.35,)
    PHASE_LINES = ("\"NOBODY else gets to be Gordok!\" The king throws his mantle down.",)
    KIT = (0.95, 1.05)
    MECHS = [M("soak", "War Stomp", every=(6, 5), first=2, turns=2, power=(1.2, 3.2)),
             M("company", "King and Advisor", creatures=["Cho'Rush the Observer"], hp=(0.35, 0.4), damage=(0.7, 0.7),
               grace=(4, 3), per=(20, 35), mend=(0.2, 0.3), row="back",
               line="One of them is down, and the other one works out what that means.",
               anger="There's only one of them left, and he's got the whole clan to answer to."),
             M("ramp", "Gordok Means King", phase=2, per=(6, 9), cap=(6, 6)),
             M("stack", "Mortal Wound", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5), lasts=(8, 8),
               power=(0.0, 0.18), dispel="disease", school="physical", answer="cure the disease")]


@boss("Majordomo Saelhir")
class MajordomoSaelhir(DireMaulBoss):
    """Heroic only, in the Hall of Guests."""
    KIT = (1.5, 1.12)
    MECHS = [M("summon", "Dinner Is Served", every=(7, 6), first=3, creature="Lamplighter", count=(2, 2),
               hp=(0.05, 0.05), damage=(0.6, 0.6)),
             M("steal", "Your Coat, Sir", every=(5, 4), first=2, turns=(2, 2), punish=(5, 8))]


# ============================================================================== THE EVENING BEFORE

@boss("Captain Thalendir")
class CaptainThalendir(DireMaulBoss):
    KIT = (0.88, 0.82)
    MECHS = [M("steal", "Halt!", every=(5, 4), first=2, turns=(2, 2), punish=(4, 8)),
             M("row", "Locked Gate", every=(5, 4), first=4, turns=2, power=(0.6, 1.6)),
             M("summon", "The Same Guard Again", heroic=True, every=(0, 4), first=3, creature="Eventide Guard",
               count=(0, 1), hp=(0.0, 0.08), damage=(0.0, 0.8))]


@boss("Starwright Ilthalas")
class StarwrightIlthalas(DireMaulBoss):
    KIT = (1.9, 0.7)
    MECHS = [M("cast", "Wind It Back", effect="rewind", every=(6, 5), first=5, window=2, turns=(3, 5), power=0,
               punish=(3, 8)),
             M("slow", "Slow Hour", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5), dispel="magic",
               school="arcane"),
             M("soak", "Falling Sky", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.0), school="arcane")]


@boss("The Host at Supper")
class TheHostAtSupper(DireMaulBoss):
    KIT = (0.7, 0.6)
    MECHS = [M("company", "Three at Supper", creatures=["The Lady at Supper", "The General at Supper"],
               hp=(0.36, 0.38), damage=(0.6, 0.6), grace=(4, 3), per=(20, 30), mend=(0.2, 0.3),
               line="A chair goes over. The others put down their forks.",
               anger="They've sat together for three hundred years, and there's an empty chair."),
             M("doom", "Poisoned Chalice", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.45),
               dispel="poison", school="nature", punish=(5, 10)),
             M("drain", "Second Helping", heroic=True, at="lowest", every=(0, 3), first=3, power=(0.0, 1.0),
               school="physical")]


@boss("Prince Tortheldrin, the Evening Before")
class YoungTortheldrin(DireMaulBoss):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"You knew my name before I said it. Tell me what I do to them.\"",
                   "\"Then it's better if I don't walk out of here.\" He raises the sword anyway.")
    KIT = (0.88, 0.74)
    MECHS = [M("absorb", "How Does It End", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4), burst=(0.3, 0.7),
               school="arcane", punish=(4, 12)),
             M("reflect", "Parry the Years", every=(6, 5), first=2, turns=(2, 2), power=(0.3, 1.0)),
             M("vuln", "A Prince's Duty", phase=2, every=(2, 2), first=2, per=(0.08, 0.15), cap=(4, 4),
               power=(0.8, 1.4), spill=(0.35, 0.6), punish=(5, 12)),
             M("ramp", "The Last Good Evening", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Not Yet", heroic=True, effect="rewind", every=(0, 7), first=6, window=2, turns=(0, 3), power=0,
               punish=(0, 8))]


@boss("The Unspent Hour")
class TheUnspentHour(DireMaulBoss):
    """Heroic only, in the Stopped Room."""
    KIT = (1.7, 1.15)
    MECHS = [M("steal", "Time You Owe", every=(5, 4), first=2, turns=(2, 2), punish=(4, 7)),
             M("steal", "And You", at="healer", every=(7, 6), first=4, turns=(2, 2), punish=(4, 7)),
             M("cast", "Turn Back the Hour", effect="rewind", every=(7, 6), first=5, window=2, turns=(3, 3), power=0,
               punish=(3, 6)),
             M("timer", "Out of Time", after=(16, 14), per=(8, 10), cap=(6, 6))]
