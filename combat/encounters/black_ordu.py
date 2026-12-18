"""
The Black Ordu (55-58), the Burning Steppes' home-brew dungeon (tools/handbuilt_black_ordu.py): the Tenth Banner's camp
and the dragons' kiln under it. Built the way batch 5 and Winterspring are: two mechanics a boss on normal, a third on
heroic, three phases for each floor's finale.

RULE
  Both floors          The Bargain's Brand: every few boss turns the Tenth Banner marks someone for the dragons. The
                       brand burns for three turns; a magic dispel puts it out (heroic: it burns hotter and slows them).

  (Audited 18 Dec 2026: the brand runs in Arslan's and Altani's fights only, and no normal answer repeats on a floor.)
  Ongar the Herd-Burner   Bring Me a Horse, the steeds he calls drive him (kill them); Stampede, one row (brace).
                          Heroic: Branded, stacks on the tank (someone else covers them).
  Mother Saran            Wrapped in Felt, a healing absorb (heal them free); Ash Cloud, gathered (interrupt it).
                          Heroic: Felt Over the Mouth, a slow on the healer (decurse).
  Arslan the Black Bow    The brand, and Through the Throat at someone marked (brace them). Heroic: Barbed, a poison
                          that jumps (cure it).
  Burnfeather             Too High to Reach (hold your burst); Stoop, one dive shared by everyone (all brace).
                          Heroic: Wings of Fire on a row.
  Tulga the Black Drum    The Drum Splits, spells come back (casters hold); Drummed Out, a doom (decurse). Heroic: The
                          Sky Answers, gathered (interrupt it).
  Khan Temir (floor last) Three phases: Khan's Verdict at the tank (brace) and his riders driving him; from 60%, the Tenth
                          Banner Rides, two riders; from 25%, Burn the Ordu Down, harder every turn.
  Pyrestoker Vaegrim      Hammer Blow, a two-turn stun at the tank; Open the Kiln on a row. Heroic: Branding, stacks
                          on the tank (someone else covers them).
  Ashmaw the Broodguard   Hatch, the whelps drive him; Breath Down the Cells, shared by everyone (all brace). Heroic:
                          Fire Down the Cells on a row.
  The Remade              Scale Rot, a disease that jumps (cure it); Dragon's Breath, Badly, gathered (interrupt it).
                          Heroic: he heals off the kiln.
  Altani                  The brand, and Silenced by Smoke, a slow on the healer (decurse). Heroic: she stops
                          translating, harder the longer it goes.
  Ghazrath (last)         Three phases: Ghazrath's Due at the tank (brace) and the Whole Steppe Burns on a row; from 60%,
                          Brood, Come, two drakes; from 25%, Terms of the Bargain, harder every turn. Heroic: a soak.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, warn, unwarn
from combat.encounters.patterns import M, Patterned


class BO(Patterned):
    """The 54-60 footing: the kits already carry the difficulty, so the kit gives a little back. A step under
    Winterspring's 0.7 on normal: the sim (9 Dec 2026) had rested parties wiping to attrition across eleven bosses."""
    KIT = (0.62, 0.9)


# ====================================================================== THE RULE
@rule("The Black Ordu", "The Black Ordu: The Kiln Below")
class TheBargainsBrand(BossRule):
    # one fight a floor: the bowman who marks for the dragons, and the voice who speaks for them (18 Dec 2026 audit)
    ONLY = ("Arslan the Black Bow", "Altani, the Dragon's Voice")
    NORMAL = {"every": 6, "turns": 3, "burn": 0.025, "slow": 0}
    HEROIC = {"every": 4, "turns": 3, "burn": 0.05, "slow": -15}
    ATLAS_NAME = "The Bargain's Brand"
    ATLAS = (
        ("The Bargain's Brand", "Every {v:every} boss turns one party member is branded for the dragons and burns for "
                                "{v:turns} turns. A magic dispel puts it out."),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                self.effect_on(t, "enc_bargain_brand", "The Bargain's Brand", self.v("turns"), kind="dot",
                               potency=self.set_damage(self.v("burn")), school="fire", dispel="magic",
                               stat_mods=({"haste": self.v("slow")} if self.v("slow") else None))
                warn(self.engine, "bargain_brand", f"The Bargain's Brand on {t.name}: dispel the magic", None, t)
                self.say(f"Someone in black felt points at {t.name}, and a brand flares on their skin.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_bargain_brand") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "bargain_brand")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_bargain_brand"):
                out["dispel"].append((a, "magic"))


# ====================================================================== THE BLACK ORDU
@boss("Ongar the Herd-Burner")
class OngarTheHerdBurner(BO):
    KIT = (0.55, 0.85)
    MECHS = [M("adds", "Bring Me a Horse", creatures=("Black-Branded Steed",), per=(10, 15)),
             M("row", "Stampede", every=(4, 4), turns=2, power=(0.25, 0.5)),
             M("vuln", "Branded", heroic=True, every=(0, 2), first=2, per=(0, 0.15), cap=(0, 4), power=(0, 1.5),
               spill=(0, 0.6), school="fire", punish=(0, 15))]


@boss("Mother Saran, the Felt-Presser")
class MotherSaran(BO):
    # the sim (9 Dec 2026, the standard five at her level): two fire area hits and the felt wrap in the opening turns
    # took 4 of 6 parties down inside three actions each; the kit gives more back
    KIT = (0.43, 0.8)
    MECHS = [M("absorb", "Wrapped in Felt", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="fire", punish=(8, 15)),
             M("cast", "Ash Cloud", every=(5, 4), power=(0.2, 0.4), school="fire", punish=(6, 12)),
             M("slow", "Felt Over the Mouth", heroic=True, every=(0, 5), first=3, at="healer", power=(0, 60),
               turns=(0, 4), dispel="curse")]


@boss("Arslan the Black Bow")
class ArslanTheBlackBow(BO):
    KIT = (1.47, 0.9)
    MECHS = [M("blow", "Through the Throat", every=(4, 4), at="other", turns=1, power=(0.4, 0.8), spill=(0.3, 0.5),
               punish=(6, 12)),
             M("spread", "Barbed", heroic=True, every=(0, 4), first=3, power=(0, 0.07), school="nature",
               dispel="poison")]


@boss("Burnfeather")
class Burnfeather(BO):
    # a fast beast acts 40% more often than the rest: same kit, smaller share (the sim had her at 2/6)
    KIT = (0.53, 0.75)
    MECHS = [M("wall", "Too High to Reach", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("soak", "Stoop", every=(6, 5), first=3, turns=(2, 2), power=(0.7, 1.6), school="fire"),
             M("row", "Wings of Fire", heroic=True, every=(5, 5), power=(0.3, 0.4), school="fire")]


@boss("Tulga the Black Drum")
class TulgaTheBlackDrum(BO):
    KIT = (0.55, 0.85)                 # fine alone, but the walls of three runs out of three in the dungeon sim
    MECHS = [M("reflect", "The Drum Splits", every=(6, 6), first=3, turns=(2, 2), power=(0.3, 0.45)),
             M("doom", "Drummed Out", every=(6, 5), first=2, turns=(3, 3), power=(0.6, 1.2), spill=(0.3, 0.5),
               dispel="curse", school="shadow", punish=(8, 15)),
             M("cast", "The Sky Answers", heroic=True, every=(0, 5), first=4, power=(0, 0.4), school="shadow",
               punish=(0, 12))]


@boss("Khan Temir of the Tenth Banner")
class KhanTemir(BO):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Tenth Banner, ride!\" Riders come in through every flap of the great ger.",
                   "He kicks a brazier over, and the felt walls start to burn round all of you.")
    KIT = (1.12, 0.9)
    MECHS = [M("blow", "Khan's Verdict", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25)),
             M("adds", "Riders, To Me", creatures=("Tenth Banner Rider",), per=(10, 15)),
             M("summon", "The Tenth Banner Rides", phase=2, every=(1, 1), creature="Tenth Banner Rider", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Burn the Ordu Down", phase=3, per=(6, 9), cap=(6, 6)),
             M("timer", "For the Herds", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


# ====================================================================== THE KILN BELOW
@boss("Pyrestoker Vaegrim")
class PyrestokerVaegrim(BO):
    KIT = (0.55, 0.85)                 # the first boss down the shaft: a party that never stops to eat meets him low
    KIT = (0.73, 0.9)
    MECHS = [M("blow", "Hammer Blow", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True),
             M("row", "Open the Kiln", every=(5, 5), turns=2, power=(0.3, 0.5), school="fire"),
             M("vuln", "Branding", heroic=True, every=(0, 2), first=2, per=(0, 0.15), cap=(0, 4), power=(0, 1.5),
               spill=(0, 0.6), school="fire", punish=(0, 15))]


@boss("Ashmaw the Broodguard")
class AshmawTheBroodguard(BO):
    # the whelps snowballed: a rested party lost two runs in three to him in the sim (9 Dec 2026); one hatchling at a
    # time from the kit, and a smaller share of it
    KIT = (0.54, 0.75)
    NORMAL = {"kit_health": 0.8}       # his fights ran 18-21 actions; Kyle: "about 15-20 times max"
    MECHS = [M("adds", "Hatch", creatures=("Kiln Whelp",), per=(10, 15)),
             M("soak", "Breath Down the Cells", every=(5, 5), first=3, turns=(2, 2), power=(1.1, 1.8), school="fire"),
             M("row", "Fire Down the Cells", heroic=True, every=(0, 5), first=2, turns=2, power=(0, 0.5),
               school="fire")]


@boss("The Remade")
class TheRemade(BO):
    KIT = (0.66, 0.85)
    MECHS = [M("spread", "Scale Rot", every=(4, 3), first=2, power=(0.05, 0.08), school="nature", dispel="disease"),
             M("cast", "Dragon's Breath, Badly", every=(5, 4), power=(0.2, 0.4), school="fire", punish=(6, 12)),
             M("drain", "The Kiln Closes the Wounds", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45))]


@boss("Altani, the Dragon's Voice")
class Altani(BO):
    KIT = (0.74, 0.85)
    MECHS = [M("slow", "Silenced by Smoke", every=(5, 5), first=2, at="healer", power=(45, 60), turns=(4, 4),
               dispel="curse"),
             M("timer", "She Stops Translating", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("Ghazrath the Patient")
class GhazrathThePatient(BO):
    KIT = (0.72, 0.9)
    NORMAL = {"kit_health": 0.78}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Brood, come.\" Drakes drop out of the dark over the Bargain Hall.",
                   "\"I've waited three years. I can wait through you.\" The lava rises round the hall.")
    MECHS = [M("blow", "Ghazrath's Due", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), school="fire"),
             M("row", "The Whole Steppe Burns", every=(4, 4), turns=2, power=(0.25, 0.5), school="fire"),
             M("adds", "Brood, Come", phase=2, creatures=("Clutch Drake",), per=(15, 25)),
             M("ramp", "Terms of the Bargain", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "I Can Wait Longer Than You", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="fire")]
