"""
Uldaman (40-45), the Badlands' dungeon (tools/handbuilt_uldaman.py): the Excavation and the Hall of Records under it.
Built the way batch 4 is (Kyle, 30 Nov 2026, from level 40 up: "No longer teaching", "Not every boss needs to be
identical"): two mechanics a boss on normal, a third on heroic, three phases for each floor's finale.

RULES
  Uldaman, both floors  Catalogued, in Ironaya's fight only since the 18 Dec 2026 audit: every few boss turns the
                        vault records someone. Each record stiffens them (slower, stacking to three); at three they
                        turn to stone for a turn. A magic dispel wipes the record (heroic: the stone hurts on the way
                        out).

THE EXCAVATION (audited 18 Dec 2026; no answer repeats on the floor)
  Revelosh              Chain Lightning, gathered (interrupt it); Up From the Galleries, brutes drive him (kill
                        them). Heroic: Lightning Rod, spells come back (casters hold).
  Galgann Firehammer    Branded, stacks on the tank: at one short of the cap someone else covers them; Spill the
                        Slag on one row (brace). Heroic: Forged Plate (hold your burst).
  Ironaya (floor last)  Three phases: Ironaya's Verdict at the tank (brace) and Catalogued; from 60%, Sealed in
                        Stone, a healing absorb (heal them free); from 25%, Turning to Granite, harder every turn.
                        Heroic: The Stair's Judgement, a doom (decurse or brace).

THE HALL OF RECORDS
  The Obsidian Sentinel Reform, a shell that halves damage for two turns (hold your burst); Splinters jumping from
                        person to person (cleanse it). Heroic: Glassy Facets, spells come back.
  The Archivist         Pressed Between Pages, a healing absorb (heal them free); Recite the Index, gathered
                        (interrupt it). Heroic: Written Down, a slow on the healer (decurse).
  Archaedas (last)      Three phases: the Maker's Hand at the tank (brace); from 60%, the Vault Stands Up, two
                        warders (kill them); from 25%, Read the Other Record, one weight shared by everyone (all
                        brace), and the Record Hardens, harder every turn. Heroic: The Maker's Weight, tank stacks.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, warn, unwarn
from combat.encounters.patterns import M, Patterned


class UL(Patterned):
    """At 40-45 the kits carry most of the difficulty; the script takes some back, as batch 4 does."""
    KIT = (0.8, 1.0)


# ====================================================================== THE RULE
@rule("Uldaman", "Uldaman: The Hall of Records")
class Catalogued(BossRule):
    ONLY = ("Ironaya",)                           # the vault's keeper (18 Dec 2026 audit: one fight in seven)
    NORMAL = {"every": 5, "slow": -10, "cap": 3, "crack": 0.0}
    HEROIC = {"every": 4, "slow": -15, "cap": 3, "crack": 0.12}
    ATLAS_NAME = 'Catalogued'
    ATLAS = (
        ('Catalogued', 'Every {v:every} boss turns the vault records one party member: {pct:slow} haste a record, up to {v:cap}. At {v:cap} records they turn to stone for 1 turn. A magic dispel clears it.'),
    )

    def boss_turn(self):
        for a in self.allies():
            e = self.effect(a, "enc_catalogued")
            if e is not None and getattr(e, "_stacks", 0) >= self.v("cap"):
                self._strip(a, "enc_catalogued")
                self.effect_on(a, "enc_petrified", "Turned to Stone", 1, is_stun=True)
                if self.v("crack"):
                    self.hit(a, self.set_damage(self.v("crack")))
                self.say(f"The record on {a.name} is complete. They turn to stone where they stand.")
        if self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                n = self.stack_on(t, "enc_catalogued", "Catalogued", self.v("cap"), 10, dispel="magic",
                                  stat="haste", per_stat=self.v("slow"))
                warn(self.engine, "catalogued", f"Catalogued x{n} on {t.name}: dispel the magic before it's complete",
                     None, t)
                self.say(f"A cold light runs over {t.name}, and somewhere in the vault a tablet fills.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_catalogued") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "catalogued")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_catalogued"):
                out["dispel"].append((a, "magic"))


# ====================================================================== THE EXCAVATION
@boss("Revelosh")
class Revelosh(UL):
    KIT = (0.47, 1.0)
    MECHS = [M("cast", "Chain Lightning", every=(5, 4), power=(0.2, 0.4), school="nature"),
             M("adds", "Up From the Galleries", creatures=("Stonevault Brute",), per=(10, 15)),
             M("reflect", "Lightning Rod", heroic=True, every=(0, 6), first=4, turns=(0, 2), power=(0, 0.2))]


@boss("Galgann Firehammer")
class GalgannFirehammer(UL):
    KIT = (0.5, 1.0)
    MECHS = [M("vuln", "Branded", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.6),
               spill=(0.4, 0.6), school="fire", punish=(8, 15)),
             M("row", "Spill the Slag", every=(5, 5), turns=2, power=(0.3, 0.5), school="fire"),
             M("wall", "Forged Plate", heroic=True, every=(0, 6), first=5, power=(0, -0.7), turns=(0, 2),
               answer="hold your burst")]


@boss("Ironaya")
class Ironaya(UL):
    KIT = (1.15, 1.0)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"The stair stays shut.\" The stone of the floor runs up over the nearest of you.",
                   "Her stone darkens to granite. She stops feeling the blows.")
    MECHS = [M("blow", "Ironaya's Verdict", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), spill=(0.3, 0.6),
               punish=(6, 22)),
             M("absorb", "Sealed in Stone", phase=2, every=(6, 5), first=1, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 1.0), school="physical", punish=(8, 22)),
             M("ramp", "Turning to Granite", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "The Stair's Judgement", heroic=True, every=(0, 5), first=3, turns=(0, 3), power=(0, 1.8),
               spill=(0, 0.5), dispel="curse", school="arcane", punish=(0, 22))]


# ====================================================================== THE HALL OF RECORDS
@boss("The Obsidian Sentinel")
class TheObsidianSentinel(UL):
    KIT = (0.7, 1.0)
    MECHS = [M("wall", "Reform", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("spread", "Splinters", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="magic"),
             M("reflect", "Glassy Facets", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Archivist")
class TheArchivist(UL):
    KIT = (0.47, 1.0)
    MECHS = [M("absorb", "Pressed Between Pages", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="arcane", punish=(8, 15)),
             M("cast", "Recite the Index", every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("slow", "Written Down", heroic=True, every=(0, 6), first=3, at="healer", power=(0, 55), turns=(0, 4),
               dispel="curse")]


@boss("Archaedas")
class Archaedas(UL):
    KIT = (0.7, 1.0)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Wake.\" Every warder in the chamber turns its head at once.",
                   "Archaedas begins to read aloud from a tablet nobody else can see.")
    MECHS = [M("blow", "Maker's Hand", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), spill=(0.3, 0.5)),
             M("summon", "The Vault Stands Up", phase=2, every=(1, 1), creature="Vault Warder", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("soak", "Read the Other Record", phase=3, every=(5, 4), first=1, turns=(2, 2), power=(1.6, 2.6),
               school="arcane"),
             M("ramp", "The Record Hardens", phase=3, per=(6, 9), cap=(6, 6)),
             M("vuln", "The Maker's Weight", heroic=True, every=(0, 2), first=2, per=(0, 0.15), cap=(0, 4),
               power=(0, 1.6), spill=(0, 0.6), punish=(0, 15))]
