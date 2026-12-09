"""
Uldaman (40-45), the Badlands' dungeon (tools/handbuilt_uldaman.py): the Excavation and the Hall of Records under it.
Built the way batch 4 is (Kyle, 30 Nov 2026, from level 40 up: "No longer teaching", "Not every boss needs to be
identical"): two mechanics a boss on normal, a third on heroic, three phases for each floor's finale.

RULES
  Uldaman, both floors  Catalogued: every few boss turns the vault records someone. Each record stiffens them (slower,
                        stacking to three); at three they turn to stone for a turn. A magic dispel wipes the record
                        (heroic: the stone hurts on the way out).

  Revelosh              Chain Lightning, gathered (interrupt it); Up From the Galleries, every brute his kit calls
                        drives him harder (kill them).
  Galgann Firehammer    Hammer on the Anvil, a two-turn blow at the tank (defensive); Spill the Slag on one row
                        (brace). Heroic: Branded, a stacking burn on the tank (dispel it).
  Ironaya (floor last)  Three phases: Ironaya's Verdict at the tank (brace) and her custodians driving her; from 60%,
                        The Stair Wakes, two custodians climb out of the walls; from 25%, Turning to Granite, harder
                        every turn.
  The Obsidian Sentinel Reform, a shell that halves damage for two turns (hold your burst); Splinters jumping from
                        person to person (cleanse it). Heroic: Glassy Facets, spells come back.
  The Archivist         Pressed Between Pages, someone taken out until the party hurts it enough; Recite the Index,
                        gathered (interrupt it). Heroic: Written Down, the healer silenced.
  Archaedas (last)      Three phases: the Maker's Hand at the tank (brace) and his stewards driving him; from 60%, the
                        Vault Stands Up, two warders; from 25%, Read the Other Record, gathered on everyone, and the
                        Record Hardens, harder every turn.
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
    MECHS = [M("cast", "Chain Lightning", every=(5, 4), power=(0.2, 0.4), school="nature"),
             M("adds", "Up From the Galleries", creatures=("Stonevault Brute",), per=(10, 15)),
             M("hold", "The Rock Holds You", heroic=True, every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("Galgann Firehammer")
class GalgannFirehammer(UL):
    MECHS = [M("blow", "Hammer on the Anvil", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9),
               answer="defensive cooldown"),
             M("row", "Spill the Slag", every=(5, 5), turns=2, power=(0.3, 0.5), school="fire"),
             M("stack", "Branded", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               school="fire", dispel="magic", answer="dispel the magic")]


@boss("Ironaya")
class Ironaya(UL):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"The stair stays shut.\" The walls of the chamber crack, and custodians step out of them.",
                   "Her stone darkens to granite. She stops feeling the blows.")
    MECHS = [M("blow", "Ironaya's Verdict", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25)),
             M("adds", "Custodians, Wake", creatures=("Earthen Custodian",), per=(10, 15)),
             M("summon", "The Stair Wakes", phase=2, every=(1, 1), creature="Earthen Custodian", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Turning to Granite", phase=3, per=(6, 9), cap=(6, 6))]


# ====================================================================== THE HALL OF RECORDS
@boss("The Obsidian Sentinel")
class TheObsidianSentinel(UL):
    MECHS = [M("wall", "Reform", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("spread", "Splinters", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="magic"),
             M("reflect", "Glassy Facets", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Archivist")
class TheArchivist(UL):
    MECHS = [M("remove", "Pressed Between Pages", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06),
               dot=(0.03, 0.05), school="arcane"),
             M("cast", "Recite the Index", every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("cast", "Written Down", heroic=True, every=(6, 5), at="healer", effect="silence", turns=(2, 2))]


@boss("Archaedas")
class Archaedas(UL):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Wake.\" Every warder in the chamber turns its head at once.",
                   "Archaedas begins to read aloud from a tablet nobody else can see.")
    MECHS = [M("blow", "Maker's Hand", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25)),
             M("adds", "Rise, Stewards", creatures=("Stone Steward",), per=(10, 15)),
             M("summon", "The Vault Stands Up", phase=2, every=(1, 1), creature="Vault Warder", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("cast", "Read the Other Record", phase=3, every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("ramp", "The Record Hardens", phase=3, per=(6, 9), cap=(6, 6))]
