"""
Silithus's two dungeons (tools/handbuilt_silithus_deeps.py, tools/build_silithus_deeps_content.py; docs/silithus_brief.md).
Two mechanics a boss on normal and a new one on heroic, and inside each dungeon no normal answer repeats.

TIN TAMAT (58-60): the hive, doing its best impression of a town
  The Night Watch        You Are Arrested, stacks on the back row (dispel the magic); Sound the Alarm (interrupt it).
                         Heroic: Spears Down the Alley on a row (brace).
  Fair Price             Count It Again holds someone in a healing absorb (heal them free); Thumb on the Scale slows the
                         healer (cure the poison). Heroic: Final Offer (a race).
  The Teacher            Stand in the Corner (burst them free); Repeat After Me sends spells back (hold them). Heroic:
                         Write It Again (interrupt it).
  The Thing in the Well  Up and Over, a warned blow that carries (brace); Old Water, jumping (cure the disease). Heroic:
                         Pulled Down the Well takes someone away (burst them free).
  Eight O'Clock          The Bell, shared by everyone (all brace); its pupils go for the healer (pull them off). Heroic:
                         Good Morning, Teacher takes someone's next turn (be braced).
  The Mayor of Tin       Three phases. The Weight of Office, stacks on the tank (cover them); from 65%, Town Meeting (kill
  Tamat (last)           them); from 30%, harder every turn. Heroic: Notice to Leave, a doom (remove the curse).
  The Understudy         Your Face, Nearly, on whoever's lowest; Missed a Button: every blow that lands is answered (stop
  (heroic)               hitting it); and at 40% it stops pretending.

THE HIVE'S THROAT (60, two floors): where the talking comes from
  Doorkeeper Ikkat       The Door Is Shut: every blow that lands is answered (stop hitting it); Leaned On, stacks on the
                         tank (cover them). Heroic: Everybody Push, shared by everyone (all brace).
  Amberheart             Seen Through sends spells back (hold them); Splinters, stacks on the back row (dispel the magic).
                         Heroic: Ripe Ones come loose (kill them).
  Aunt Many-Knees        Tucked In (burst them free); All Her Weight, a warned blow that carries (brace). Heroic: her
                         nieces go for the healer (pull them off).
  Clerk Ossik            Take This Down (interrupt it); Crossed Out, a doom (remove the curse). Heroic: Kept on File, a
                         healing absorb (heal them free).
  The Low Note                Every Wing at Once on a row (brace); Ringing Ears slow the healer (cure the poison). Heroic: it
                         gets louder (a race).
  Swallower Uzzit        What It Swallowed, jumping (cure the disease); its young go for the healer (pull them off). Heroic:
  (the lower floor)      Lost for Words takes someone's next turn (be braced).
  The Throat (last)      Three phases. Everybody Say It, shared by everyone (all brace); from 65%, Word-Carriers (kill
                         them); from 30%, harder every turn. Heroic: Your Name, Exactly (interrupt it).
  Ninth-of-Many          One of the Unjoined, taken back. Sung Through, stacks on the tank (cover them); We, on whoever's
  (heroic)               lowest; and at 40% it nearly gets a word out.
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class SilithusBoss(Patterned):
    KIT = (0.85, 0.7)


# ============================================================================== TIN TAMAT

@boss("The Night Watch")
class TheNightWatch(SilithusBoss):
    MECHS = [M("stack", "You Are Arrested", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.18),
               dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("cast", "Sound the Alarm", every=(5, 4), first=4, window=2, power=(0.25, 0.8), school="physical", punish=(3, 10)),
             M("row", "Spears Down the Alley", heroic=True, every=(0, 5), first=3, turns=2, power=(0.0, 1.3), school="physical")]


@boss("Fair Price")
class FairPrice(SilithusBoss):
    KIT = (0.72, 0.42)
    MECHS = [M("absorb", "Count It Again", every=(7, 6), first=3, fill=(0.18, 0.28), turns=(4, 4), burst=(0.25, 0.6),
               school="nature", punish=(3, 10)),
             M("slow", "Thumb on the Scale", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5), dispel="poison",
               school="nature"),
             M("timer", "Final Offer", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("The Teacher")
class TheTeacher(SilithusBoss):
    MECHS = [M("remove", "Stand in the Corner", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.12), dot=(0.4, 0.7),
               school="physical"),
             M("reflect", "Repeat After Me", every=(6, 5), first=4, turns=(2, 2), power=(0.3, 0.8)),
             M("cast", "Write It Again", heroic=True, every=(0, 5), first=3, window=2, power=(0.0, 0.9), school="shadow",
               punish=(0, 10))]


@boss("The Thing in the Well")
class TheThingInTheWell(SilithusBoss):
    KIT = (0.6, 0.34)
    MECHS = [M("blow", "Up and Over", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4), spill=(0.3, 0.45),
               punish=(4, 10)),
             M("spread", "Old Water", every=(4, 3), first=2, power=(0.2, 0.42), dispel="disease", school="nature"),
             M("remove", "Pulled Down the Well", heroic=True, every=(0, 6), first=4, turns=(0, 3), free=(0.0, 0.08),
               dot=(0.0, 0.5), school="nature")]


@boss("Eight O'Clock")
class EightOClock(SilithusBoss):
    KIT = (1.35, 1.6)
    MECHS = [M("soak", "The Bell", every=(7, 6), first=3, turns=2, power=(1.4, 2.5), school="physical"),
             M("fixate", "Children, Quietly", every=(5, 4), first=2, creatures=["Prize Pupil"]),
             M("steal", "Good Morning, Teacher", heroic=True, every=(0, 5), first=4, turns=(2, 2), punish=(0, 8))]


@boss("The Mayor of Tin Tamat")
class TheMayorOfTinTamat(SilithusBoss):
    KIT = (0.85, 0.6)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("The Mayor claps two claws together. \"Friends! Neighbours! Come and be a crowd!\"",
                   "The good robe splits down the back, and there's a great deal more of the Mayor than there was.")
    MECHS = [M("vuln", "The Weight of Office", every=(3, 2), first=2, per=(0.08, 0.13), cap=(5, 4), power=(0.7, 1.2),
               spill=(0.35, 0.5), punish=(5, 10)),
             M("summon", "Town Meeting", phase=2, every=(7, 6), first=2, creature="Tamat Neighbour", count=(2, 2),
               hp=(0.05, 0.05), damage=(0.5, 0.6)),
             M("ramp", "Not Very Mayoral", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "Notice to Leave", heroic=True, every=(0, 5), first=3, turns=(0, 3), power=(0.0, 1.1), spill=(0.0, 0.5),
               dispel="curse", school="shadow", punish=(0, 10))]


@boss("The Understudy")
class TheUnderstudy(SilithusBoss):
    """Heroic only, in the Guest Room."""
    KIT = (0.7, 0.52)
    PHASES = (0.4,)
    PHASE_LINES = ("It's got your voice right at last, and then it forgets to do the face.",)
    MECHS = [M("drain", "Your Face, Nearly", at="lowest", every=(4, 3), first=2, power=(0.5, 0.9), school="shadow"),
             M("wall", "Missed a Button", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.2, 0.3)),
             M("ramp", "Dropped the Act", phase=2, per=(7, 9), cap=(6, 6))]


# ============================================================================== THE HIVE'S THROAT

@boss("Doorkeeper Ikkat")
class DoorkeeperIkkat(SilithusBoss):
    KIT = (0.95, 0.9)
    MECHS = [M("wall", "The Door Is Shut", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Leaned On", every=(3, 2), first=2, per=(0.08, 0.14), cap=(5, 4), power=(0.7, 1.3), spill=(0.35, 0.5),
               punish=(5, 10)),
             M("soak", "Everybody Push", heroic=True, every=(0, 6), turns=2, power=(0.0, 2.6), school="physical")]


@boss("Amberheart")
class Amberheart(SilithusBoss):
    KIT = (0.6, 0.5)
    MECHS = [M("reflect", "Seen Through", every=(6, 5), first=3, turns=(2, 2), power=(0.3, 0.8)),
             M("stack", "Splinters", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.18),
               dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("summon", "Ripe Ones", heroic=True, every=(0, 6), first=4, creature="Throat Spitter", count=(0, 2),
               hp=(0.05, 0.05), damage=(0.5, 0.6))]


@boss("Aunt Many-Knees")
class AuntManyKnees(SilithusBoss):
    KIT = (0.62, 0.66)
    MECHS = [M("remove", "Tucked In", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.1), dot=(0.4, 0.5), school="nature"),
             M("blow", "All Her Weight", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4), spill=(0.3, 0.45),
               punish=(4, 10)),
             M("fixate", "Come and Meet the Nieces", heroic=True, every=(0, 5), first=4, creatures=["Throat Longleg"])]


@boss("Clerk Ossik")
class ClerkOssik(SilithusBoss):
    MECHS = [M("cast", "Take This Down", every=(5, 4), first=3, window=2, power=(0.3, 0.9), school="shadow", punish=(3, 10)),
             M("doom", "Crossed Out", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5), dispel="curse",
               school="shadow", punish=(4, 10)),
             M("absorb", "Kept on File", heroic=True, every=(0, 6), first=4, fill=(0.0, 0.28), turns=(0, 4), burst=(0.0, 0.6),
               school="shadow", punish=(0, 10))]


@boss("The Low Note")
class TheLowNote(SilithusBoss):
    KIT = (0.36, 0.24)
    MECHS = [M("row", "Every Wing at Once", every=(5, 4), first=2, turns=2, power=(0.5, 1.4), school="nature"),
             M("slow", "Ringing Ears", at="healer", every=(5, 4), first=3, power=(45, 55), turns=(4, 5), dispel="poison",
               school="nature"),
             M("timer", "Louder", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Swallower Uzzit")
class SwallowerUzzit(SilithusBoss):
    MECHS = [M("spread", "What It Swallowed", every=(4, 3), first=2, power=(0.2, 0.42), dispel="disease", school="nature"),
             M("fixate", "Say Hello to the Young Ones", every=(5, 4), first=3, creatures=["Word-Carrier"]),
             M("steal", "Lost for Words", heroic=True, every=(0, 5), first=4, turns=(2, 2), punish=(0, 8))]


@boss("The Throat")
class TheThroat(SilithusBoss):
    KIT = (0.6, 0.46)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("Every small mouth shuts at once. Then they all open. \"You are loud,\" it says. \"We like it. Stay.\"",
                   "\"Sorry,\" says the Throat, in your own voice. \"Sorry. Sorry. What is it for?\"")
    MECHS = [M("soak", "Everybody Say It", every=(7, 6), first=3, turns=2, power=(1.4, 2.6), school="shadow"),
             M("summon", "Spare Words", phase=2, every=(7, 6), first=2, creature="Word-Carrier", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.5, 0.6)),
             M("ramp", "All of Us, Louder", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Your Name, Exactly", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 1.0), school="shadow",
               punish=(0, 10))]


@boss("Ninth-of-Many")
class NinthOfMany(SilithusBoss):
    """Heroic only, in the Quiet Cell."""
    KIT = (0.6, 0.4)
    PHASES = (0.4,)
    PHASE_LINES = ("Ninth-of-Many stops singing. \"I,\" it says, very quietly. \"I. I. I.\" Then the hive takes hold of it again.",)
    MECHS = [M("vuln", "Sung Through", every=(3, 2), first=2, per=(0.1, 0.18), cap=(5, 4), power=(0.7, 1.5), spill=(0.35, 0.6),
               school="nature", punish=(5, 10)),
             M("drain", "We Are One", at="lowest", every=(4, 3), first=3, power=(0.5, 0.9), school="shadow"),
             M("ramp", "Back in the Voice", phase=2, per=(7, 9), cap=(6, 6))]
