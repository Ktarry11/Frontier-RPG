"""
Batch 4 (docs/encounter_rollout.md): Khaz Varun (52-54), Jaedenar (53-55), the Royal Hive (54-56), the Emberdeep
(55-58), the Rotroot Deeps (55-58), Scholomance with the Lower Halls as its floor (57-60).

Bosses are built from combat/encounters/patterns.py: each M(...) line is one mechanic with its (normal, heroic)
numbers. Kyle, 30 Nov 2026 (from level 40 up): "No longer teaching", "Not every boss needs to be identical", so what
was each boss's heroic twist now runs on normal too, at its normal number: two mechanics a boss. The rules are written out in full below.

RULES
  Khaz Varun          Forge-Quench: the boss is quenched in a ward every few turns; break it in two turns or it
                      bursts as fire across the party (burst on time). Since the 18 Dec 2026 audit it runs at the
                      smelter, the forge and the fire-rites only (Vaud, Darrok, Maud); with twelve bosses no answer
                      comes up more than twice, and never in neighbouring fights.
  Jaedenar            Doom: a curse on someone; if it's still on them after three turns it lands as a heavy hit
                      (heroic: and an imp comes through). Remove the curse. Since the 18 Dec 2026 audit it runs in
                      the Doomlord's fight and the sisters' only; no answer comes up more than twice.
  The Royal Hive      The Swarm Rises: silithid swarmers pour in every few turns, each one nibbling the whole party
                      every boss turn it lives. Area damage clears them. In the Brood Nurse's fight only since the
                      18 Dec 2026 audit; no normal answer repeats in the hive.
  The Emberdeep       Living Flame: a magma elemental rises and drives the boss while it lives; it bursts on the
                      front row when it dies. Kill it, and brace the front row as it goes. In the Serpent's and the
                      Mountain's Heart's fights only since the 18 Dec 2026 audit; no normal answer repeats.
  The Rotroot Deeps   The Rot Spreads: a stacking disease that cuts the healing its carrier takes. Cure disease.
                      In Mother Sporeheart's fight only since the 18 Dec 2026 audit; no normal answer repeats.
  Scholomance         Taking Notes: a student turns up and takes notes; if he's still writing two boss turns later,
                      the boss has learned the lesson and hits harder for the rest of the fight. Kill or interrupt
                      him. In Vectus's and Malicia's fights only since the 18 Dec 2026 audit; no normal answer
                      repeats on a floor.

FINALES (three phases above level 25): Thane Morrun, Zar'gothrax, Hive-Mother Ahn'thera, the Caldera, Xavras and
Darkmaster Gandling. Each boss's mechanics, answers and twists are its M lines.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, braced, is_interrupt, warn, unwarn
from combat.encounters.patterns import M, Patterned, _row


class B4(Patterned):
    """At 52-60 the kits already carry the difficulty: with no script a careless party won 63% on normal and a smart
    one 74% on heroic. So each script takes its share back out of the kit (Kyle, 29 Nov 2026: normal "punishing but
    not fatal", heroic about 75% for a smart party)."""
    KIT = (0.75, 1.0)


# ====================================================================== RULES
@rule("Khaz Varun, the Black Hollow")
class ForgeQuench(BossRule):
    # the city's fire, at the smelter, the forge and the fire-rites (18 Dec 2026 audit: three fights of twelve)
    ONLY = ("Smelter-Master Vaud", "Forge-Lord Darrok", "Flamespeaker Maud")
    NORMAL = {"every": 6, "ward": 0.05, "burst": 0.18}
    HEROIC = {"every": 5, "ward": 0.07, "burst": 0.38}

    def start(self):
        self.left = 0

    def boss_turn(self):
        if self.left:
            self.left -= 1
            if not self.left:
                if self.effect(self.boss, "enc_quench"):
                    self._strip(self.boss, "enc_quench")
                    self.hit_all(self.v("burst"), "fire")
                    self.say(f"The quench-ward bursts off {self.boss.name} in a sheet of fire!")
                unwarn(self.engine, "quench")
        elif self.every(self.v("every"), 3):
            self.left = 2
            self.effect_on(self.boss, "enc_quench", "Forge-Quench", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("ward")))
            warn(self.engine, "quench", "Forge-Quench: break the ward in 2 turns or it bursts", 2)
            self.say(f"{self.boss.name} plunges into the quench and comes up warded.")
        return False

    def tick(self, actor):
        if self.left and not self.effect(self.boss, "enc_quench"):
            self.left = 0
            unwarn(self.engine, "quench")


@rule("Jaedenar")
class Doom(BossRule):
    # the Doomlord's, and the sisters' (18 Dec 2026 audit: two fights of nine)
    ONLY = ("Doomlord Kazrak", "The Duskwhisper Sisters")
    NORMAL = {"every": 6, "doom": 0.4, "imp": False}
    HEROIC = {"every": 5, "doom": 0.8, "imp": True}

    def start(self):
        self.doomed, self.left = None, 0

    def boss_turn(self):
        if self.doomed is not None:
            self.left -= 1
            if self.left <= 0:
                t, self.doomed = self.doomed, None
                unwarn(self.engine, "doom")
                if t.is_alive() and self.effect(t, "enc_doom"):
                    self._strip(t, "enc_doom")
                    dealt = self.hit(t, self.set_damage(self.v("doom")), "shadow")
                    self.say(f"Doom falls on {t.name} ({dealt})!")
                    if self.v("imp"):
                        self.summon("Jaedenar Imp", 1, role="imp", hp=0.03, damage=0.4, row="front")
        elif self.every(self.v("every"), 3):
            t = self.pick()
            if t:
                self.doomed, self.left = t, 3
                self.effect_on(t, "enc_doom", "Doom", 4, dispel="curse")
                warn(self.engine, "doom", f"Doom on {t.name}: remove the curse within 3 turns", 3, t)
        return False

    def tick(self, actor):
        if self.doomed is not None and not self.effect(self.doomed, "enc_doom"):
            self.doomed = None
            unwarn(self.engine, "doom")

    def hint(self, out):
        if self.doomed is not None:
            out["dispel"].append((self.doomed, "curse"))
        out["focus"] += self.adds("imp")


@rule("The Royal Hive")
class TheSwarmRises(BossRule):
    ONLY = ("The Brood Nurse",)                   # her nursery (18 Dec 2026 audit: one fight in six)
    NORMAL = {"every": 5, "count": 3, "nibble": 0.025, "cap": 4}
    HEROIC = {"every": 4, "count": 3, "nibble": 0.06, "cap": 4}

    def boss_turn(self):
        swarm = self.adds("swarm")
        if swarm:
            self.hit_all(self.v("nibble") * len(swarm))
        room = self.v("cap") - len(swarm)          # never more than four alive: a party with no area damage
        if room > 0 and self.every(self.v("every"), 2):  # is punished, not buried
            self.summon("Silithid Swarmer", min(room, self.v("count")), role="swarm", hp=0.012, damage=0.2, row="front")
            warn(self.engine, "swarm", "The swarm rises: area damage clears them")
            self.say("The walls crawl, and a swarm of silithid pours in.")
        if not self.adds("swarm"):
            unwarn(self.engine, "swarm")
        return False

    def hint(self, out):
        out["focus"] = self.adds("swarm") + out["focus"]


@rule("The Emberdeep")
class LivingFlame(BossRule):
    ONLY = ("The Molten Serpent", "The Mountain's Heart")   # 18 Dec 2026 audit: two fights of seven
    NORMAL = {"every": 6, "hp": 0.05, "drive": 15, "burst": 0.15}
    HEROIC = {"every": 6, "hp": 0.05, "drive": 25, "burst": 0.3}

    def start(self):
        self.flame = None

    def boss_turn(self):
        if self.flame is None and self.every(self.v("every"), 3):
            got = self.summon("Magma Elemental", 1, role="flame", hp=self.v("hp"), damage=0.4, row="front")
            if got:
                self.flame = got[0]
                warn(self.engine, "flame", "Living Flame drives the boss: kill it, front row brace as it bursts")
                self.say("A magma elemental heaves itself up out of the floor.")
        return False

    def tick(self, actor):
        if self.flame is not None:
            if self.flame.is_alive():
                self.effect_on(self.boss, "enc_living_flame", "Living Flame", 99,
                               stat_mods={"damage_dealt_pct": self.v("drive")}, kind="buff")
            else:
                self.flame = None
                self._strip(self.boss, "enc_living_flame")
                unwarn(self.engine, "flame")
                self.hit_all(self.v("burst"), "fire", braced_halves=True,
                             pool=[a for a in self.allies() if _row(a) == "front"])
                self.say("The magma elemental bursts across the front row!")

    def hint(self, out):
        if self.flame is not None and self.flame.is_alive():
            out["focus"].insert(0, self.flame)
            if self.flame.current_health < self.flame.max_health * 0.3:
                out["defend"] += [a for a in self.allies() if _row(a) == "front"]


@rule("The Rotroot Deeps")
class TheRotSpreads(BossRule):
    ONLY = ("Mother Sporeheart",)                 # 18 Dec 2026 audit: one fight in five
    NORMAL = {"every": 4, "rot": 0.025, "heal_cut": -15, "cap": 3}
    HEROIC = {"every": 3, "rot": 0.045, "heal_cut": -20, "cap": 3}

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                n = self.stack_on(t, "enc_rot", "The Rot", self.v("cap"), 8, power=self.v("rot"), school="nature",
                                  dispel="disease", stat="healing_taken_pct", per_stat=self.v("heal_cut"))
                warn(self.engine, "rot", f"The Rot x{n} on {t.name}: cure the disease", None, t)
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_rot") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "rot")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_rot"):
                out["dispel"].append((a, "disease"))


@rule("Scholomance")
class TakingNotes(BossRule):
    ONLY = ("Vectus", "Instructor Malicia")       # one fight a floor (18 Dec 2026 audit)
    NORMAL = {"every": 6, "hp": 0.035, "lesson": 15, "cap": 4}
    HEROIC = {"every": 5, "hp": 0.04, "lesson": 25, "cap": 4}

    def start(self):
        self.student, self.left, self.lessons = None, 0, 0

    def boss_turn(self):
        if self.student is not None:
            if not self.student.is_alive():
                self.student = None
                unwarn(self.engine, "notes")
            else:
                self.left -= 1
                if self.left <= 0:
                    self.lessons = min(self.v("cap"), self.lessons + 1)
                    self.effect_on(self.boss, "enc_lesson", f"Lesson Learned x{self.lessons}", 99,
                                   stat_mods={"damage_dealt_pct": self.lessons * self.v("lesson")}, kind="buff")
                    self.student.current_health = 0
                    self.student = None
                    unwarn(self.engine, "notes")
                    self.say(f"The student closes his notebook. {self.boss.name} has learned the lesson.")
        elif self.every(self.v("every"), 3):
            got = self.summon("Scholomance Student", 1, role="student", hp=self.v("hp"), damage=0.3, row="back")
            if got:
                self.student, self.left = got[0], 2
                warn(self.engine, "notes", "A student is taking notes: kill or interrupt him in 2 turns", 2)
                self.say("A student slips in at the back and starts taking notes.")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and self.student is not None and target is self.student and is_interrupt(ability):
            self.student.current_health = 0
            self.student = None
            unwarn(self.engine, "notes")
            self.say(f"{actor.name} snatches the notebook away. The student flees.")

    def hint(self, out):
        if self.student is not None and self.student.is_alive():
            out["focus"].insert(0, self.student)
            out["interrupt"].append(self.student)


# ====================================================================== KHAZ VARUN, THE BLACK HOLLOW
@boss("Gatewarden Hrun")
class GatewardenHrun(B4):
    """Bar the Gate (hold the burst) and Shield Crack, blow after blow on the tank until someone else covers them."""
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.69}
    KIT = (1.71, 1.4)
    MECHS = [M("wall", "Bar the Gate", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("vuln", "Shield Crack", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15))]


@boss("The Crusher")
class TheCrusher(B4):
    """Piston Fall at the tank two turns out (brace, or they're stunned) and Shrapnel on one row (brace)."""
    KIT = (2.48, 1.4)
    MECHS = [M("blow", "Piston Fall", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True, spill=(0.5, 0.6),
               punish=(15, 15), answer="defensive cooldown"),
             M("row", "Shrapnel", every=(5, 5), power=(0.3, 0.35))]


@boss("Smelter-Master Vaud")
class SmelterMasterVaud(B4):
    """Forge-Quench (the city's rule) runs in his fight, and the slag he calls drives him (kill it)."""
    KIT = (1.2, 0.75)
    MECHS = [M("adds", "Call the Slag", creatures=("Slag Ooze",), per=(10, 15))]


@boss("Powderkeg Nix")
class PowderkegNix(B4):
    """Detonation, gathered on everyone (interrupt it), and Thrown Charge at someone marked (brace them; unbraced, it
    carries through their row)."""
    KIT = (0.88, 1.0)
    MECHS = [M("cast", "Detonation", every=(5, 4), power=(0.2, 0.45), school="fire", punish=(0, 12)),
             M("blow", "Thrown Charge", every=(4, 4), at="other", turns=1, power=(0.3, 0.6), spill=(0.3, 0.5),
               school="fire", punish=(0, 12))]


@boss("Overseer Grall")
class OverseerGrall(B4):
    """Docked Pay, a stacking weakness (a magic dispel), and Chained to the Line: someone shackled until healing
    frees them (a healing absorb)."""
    KIT = (1.93, 1.0)
    MECHS = [M("stack", "Docked Pay", every=(4, 4), at="other", cap=(3, 3), stat="damage_dealt_pct",
               per=(-25, -25), dispel="magic", answer="dispel the magic"),
             M("absorb", "Chained to the Line", every=(6, 6), first=4, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="physical", punish=(8, 15))]


@boss("Forge-Lord Darrok")
class ForgeLordDarrok(B4):
    """Forge-Quench (the city's rule) runs at his anvil, and Forge Breath rolls over everyone, shared (all brace)."""
    KIT = (1.02, 1.0)
    MECHS = [M("soak", "Forge Breath", every=(5, 5), first=2, turns=(2, 2), power=(1.2, 2.2), school="fire")]


@boss("The Iron Mask")
class TheIronMask(B4):
    """Sermon of Rivets, gathered (interrupt it or every caster is silenced), and the Polished Visor: spells cast at
    it come back (casters hold)."""
    KIT = (2.51, 1.4)
    MECHS = [M("cast", "Sermon of Rivets", every=(5, 4), effect="silence", turns=(3, 3), punish=(15, 15)),
             M("reflect", "Polished Visor", every=(6, 6), first=4, turns=(2, 2), power=(0.35, 0.45))]


@boss("The Ashwretch Brood")
class TheAshwretchBrood(B4):
    """More of Them: each ash-wretch alive drives the Brood (kill them), and Ash Lung, a sickness that jumps from one of
    the party to the next (cure the disease)."""
    KIT = (1.46, 0.75)
    MECHS = [M("adds", "More of Them", creatures=("Ash-Wretch",), per=(12, 20)),
             M("spread", "Ash Lung", every=(4, 3), first=2, power=(0.08, 0.1), dispel="disease", school="nature")]


@boss("The Rock-Borer Queen")
class TheRockBorerQueen(B4):
    """Cave-In: someone buried until healing digs them out (a healing absorb), and Tunnel Charge through one row
    (brace)."""
    KIT = (1.62, 1.0)
    MECHS = [M("absorb", "Cave-In", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="physical", punish=(8, 15)),
             M("row", "Tunnel Charge", every=(5, 5), power=(0.3, 0.4), punish=(0, 12))]


@boss("Flamespeaker Maud")
class FlamespeakerMaud(B4):
    """Forge-Quench (the city's rule) runs in her fight, and The Fire Answers: a countdown of fire on someone (a magic
    dispel takes it; brace when it falls)."""
    KIT = (1.03, 0.75)
    MECHS = [M("doom", "The Fire Answers", every=(5, 5), first=2, turns=(3, 3), power=(0.45, 1.2), spill=(0.25, 0.5),
               dispel="magic", school="fire", punish=(5, 15))]


@boss("The Shadow of the Forge")
class TheShadowOfTheForge(B4):
    """Soot in the Eyes slows someone (remove the curse), and Smothering, the smoke closing on the tank turn after turn
    until someone else covers them."""
    KIT = (0.94, 0.5)
    MECHS = [M("slow", "Soot in the Eyes", every=(5, 5), first=2, at="healer", power=(45, 60), turns=(4, 4),
               dispel="curse"),
             M("vuln", "Smothering", every=(2, 2), first=3, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), school="shadow", punish=(8, 15))]


@boss("Thane Morrun the Unmade")
class ThaneMorrun(B4):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"To me, the garrison!\" Molten shapes climb out of the walls.",
                   "The stone takes more of him. He stops feeling the blows.")
    KIT = (2.36, 1.0)
    MECHS = [M("blow", "Oath-Breaker", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25),
               spill=(0.3, 0.5), punish=(8, 12)),
             M("summon", "Call the Garrison", phase=2, every=(1, 1), creature="Molten Thane", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Half-Fused with Stone", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "The Thane's Due", every=(5, 5), power=(0.2, 0.4), school="fire")]


# ====================================================================== JAEDENAR
@boss("Hold-Warden Gorvash")
class HoldWardenGorvash(B4):
    """Rally to the Banner: felguard brace round him (kill them), and Sentence at the Gate, blow after blow on the tank
    until someone else covers them."""
    KIT = (0.94, 1.0)
    MECHS = [M("adds", "Rally to the Banner", creatures=("Jaedenar Felguard",), guard=(-0.15, -0.2)),
             M("vuln", "Sentence at the Gate", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), school="shadow", punish=(8, 15))]


@boss("Inquisitor Xel'thas")
class InquisitorXelthas(B4):
    """Confession, gathered at someone (interrupt it), and Question the Weak, someone held (a magic dispel)."""
    KIT = (1.89, 1.0)
    MECHS = [M("cast", "Confession", every=(5, 4), at="other", effect="hit", power=(0.4, 0.8), school="shadow",
               punish=(8, 12)),
             M("hold", "Question the Weak", every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("The Duskwhisper Sisters")
class TheDuskwhisperSisters(B4):
    """Doom (Jaedenar's rule) runs in their fight, and Rain of Shadow falls on everyone, shared (all brace)."""
    KIT = (0.86, 1.0)
    MECHS = [M("soak", "Rain of Shadow", every=(5, 5), first=2, turns=(2, 2), power=(1.2, 2.2), school="shadow")]


@boss("Zeth'rak the Pactbound")
class ZethrakThePactbound(B4):
    """Seize: someone held in the pact until healing pulls them out (a healing absorb), and Fel Nova on one row
    (brace)."""
    KIT = (0.7, 0.7)
    MECHS = [M("absorb", "Seize", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="fire", punish=(8, 15)),
             M("row", "Fel Nova", every=(5, 5), first=2, turns=2, power=(0.3, 0.45), school="fire")]


@boss("Master Summoner Kaz'reth")
class MasterSummonerKazreth(B4):
    """Open a Portal: imps and voidwalkers that drive him, and The Gate Stands Open: spells cast at him come back
    through it (casters hold)."""
    KIT = (0.96, 0.6)
    MECHS = [M("adds", "Open a Portal", creatures=("Jaedenar Imp", "Bound Voidwalker"), per=(8, 12), focus=False),
             M("reflect", "The Gate Stands Open", every=(6, 5), first=3, turns=(2, 2), power=(0.3, 0.45))]


@boss("The Entropic Horror")
class TheEntropicHorror(B4):
    """Unravel, a stacking weakness on the tank (a magic dispel), and Unmaking Gaze at someone marked (brace them)."""
    KIT = (1.61, 1.0)
    MECHS = [M("stack", "Unravel", every=(3, 3), at="tank", cap=(4, 4), stat="damage_taken_pct", per=(0.06, 0.08),
               dispel="magic", answer="dispel the magic"),
             M("blow", "Unmaking Gaze", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               school="shadow", punish=(6, 12))]


@boss("Doomlord Kazrak")
class DoomlordKazrak(B4):
    """Doom (Jaedenar's rule) is his, and Fel Firestorm on one row (brace)."""
    KIT = (0.84, 0.9)
    MECHS = [M("row", "Fel Firestorm", every=(5, 5), first=2, turns=2, power=(0.3, 0.45), school="fire")]


@boss("Grimbark the Chained")
class GrimbarkTheChained(B4):
    """Fel Spores, a stacking poison (cure it), and Drink the Fel, gathered (interrupt it or it heals him)."""
    KIT = (1.75, 1.0)
    MECHS = [M("stack", "Fel Spores", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045), school="nature",
               dispel="poison", answer="cure the poison"),
             M("cast", "Drink the Fel", every=(6, 5), effect="heal", power=(0.06, 0.1), punish=(10, 12))]


@boss("Vor'alith the Turncloak")
class VoralithTheTurncloak(B4):
    MECHS = [M("blow", "Hilt to the Jaw", every=(4, 4), at="tank", turns=1, power=(0.4, 0.8), stun=True),
             M("row", "Sweep the Watch", every=(5, 5), power=(0.3, 0.4))]


@boss("Zar'gothrax the Unbound")
class ZargothraxTheUnbound(B4):
    KIT = (0.95, 0.65)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"The Legion answers!\" Doomguard step through the burning air.",
                   "The last chain snaps. Zar'gothrax is unbound.")
    MECHS = [M("cast", "Grip of the Nether", every=(5, 4), at="healer", effect="hit", power=(0.35, 0.7),
               school="shadow"),
             M("adds", "Call the Legion", phase=2, creatures=("Jaedenar Doomguard",), per=(15, 25)),
             M("ramp", "Unbound", phase=3, per=(6, 9), cap=(6, 6)),
             M("row", "Fel Immolation", every=(5, 5), power=(0.3, 0.4), school="fire")]


# ====================================================================== THE ROYAL HIVE
@boss("Hive-Warden Kasz'ar")
class HiveWardenKaszar(B4):
    """Carapace Locks (hold the burst) and Sentence of the Hive, blow after blow on the tank until someone else covers
    them."""
    KIT = (1.42, 1.4)
    MECHS = [M("wall", "Carapace Locks", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("vuln", "Sentence of the Hive", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15))]


@boss("The Brood Nurse")
class TheBroodNurse(B4):
    """The swarm (the Royal Hive's rule) rises in her nursery, and Feed on the Clutch, gathered (interrupt it or it
    heals her)."""
    KIT = (0.92, 0.6)
    MECHS = [M("cast", "Feed on the Clutch", every=(6, 5), effect="heal", power=(0.06, 0.1), punish=(8, 12))]


@boss("Resin-Mother Vex'ith")
class ResinMotherVexith(B4):
    """Seal in Amber: someone sealed in resin until healing softens it (a healing absorb), and Acid Rain on one row
    (brace)."""
    KIT = (0.7, 0.9)
    MECHS = [M("absorb", "Seal in Amber", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="nature", punish=(8, 15)),
             M("row", "Acid Rain", every=(5, 5), first=2, turns=2, power=(0.3, 0.4), school="nature")]


@boss("Tunnel-King Ruzzak")
class TunnelKingRuzzak(B4):
    """Burst From Below at someone marked (brace them; unbraced, it carries through their row) and The Floor Gives Way
    under everyone, shared (all brace)."""
    KIT = (3.22, 1.4)
    MECHS = [M("blow", "Burst From Below", every=(5, 5), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               punish=(6, 12)),
             M("soak", "The Floor Gives Way", every=(5, 5), first=3, turns=(2, 2), power=(1.2, 2.2))]


@boss("Royal Consort Zhir'ak")
class RoyalConsortZhirak(B4):
    """Consort's Verdict at the tank two turns out (brace) and Consort's Venom, a stacking poison (cure it)."""
    # kit_health on normal: fought together, the pair ran 36-42 actions each (Kyle's cap is 15-20, 5 Dec 2026)
    NORMAL = {"kit_health": 0.42}
    KIT = (4.8, 1.4)
    MECHS = [M("blow", "Consort's Verdict", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), spill=(0.3, 0.5),
               punish=(8, 12), answer="defensive cooldown"),
             M("stack", "Consort's Venom", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045), school="nature",
               dispel="poison", answer="cure the poison")]


@boss("Hive-Mother Ahn'thera")
class HiveMotherAhnthera(B4):
    # kit_health on normal: fought together, the pair ran 36-42 actions each (Kyle's cap is 15-20, 5 Dec 2026)
    NORMAL = {"kit_health": 0.42}
    KIT = (1.7, 0.85)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Guard your queen!\" The royal guard pours out of the brood cells.",
                   "The hive's song rises to a scream. It will not end.")
    MECHS = [M("cast", "Deafening Screech", every=(5, 4), effect="silence", turns=(1, 2)),
             M("adds", "Call the Royal Guard", phase=2, creatures=("Royal Hive Guard",), per=(15, 25), focus=False),
             M("ramp", "The Hive Will Not End", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "The Queen's Judgement", every=(6, 5), first=3, turns=(3, 3), power=(0.6, 1.2),
               spill=(0.3, 0.5), dispel="magic", school="nature", punish=(8, 15))]


# ====================================================================== THE EMBERDEEP
@boss("Pack-Alpha Cinderhound")
class PackAlphaCinderhound(B4):
    """Tear Out, again and again on the tank until someone else covers them, and Run Them Down at someone marked
    (brace them; unbraced, it carries through their row)."""
    KIT = (0.7, 0.65)
    MECHS = [M("vuln", "Tear Out", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("blow", "Run Them Down", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               punish=(6, 12))]


@boss("Thrass, the Geyser Spirit")
class ThrassTheGeyserSpirit(B4):
    """Boiling Column on one row (brace) and Full Pressure, the whole geyser through everyone, shared (all brace)."""
    KIT = (0.75, 0.7)
    MECHS = [M("row", "Boiling Column", every=(4, 4), turns=2, power=(0.3, 0.45), school="fire"),
             M("soak", "Full Pressure", every=(6, 5), first=3, turns=(2, 2), power=(1.2, 2.2), school="fire")]


@boss("Basalt Guardian Vok")
class BasaltGuardianVok(B4):
    """Unbroken Stone (hold the burst) and Rune Shock, someone held (a magic dispel)."""
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.7}
    KIT = (2.98, 1.0)
    MECHS = [M("wall", "Unbroken Stone", every=(7, 6), power=(-0.6, -0.7), turns=2),
             M("hold", "Rune Shock", every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("The Molten Serpent")
class TheMoltenSerpent(B4):
    """The Living Flame (the Emberdeep's rule) rises in its lake, and Coil and Crush: someone held in its coils until
    healing pulls them out (a healing absorb)."""
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.72}
    KIT = (1.06, 1.0)
    MECHS = [M("absorb", "Coil and Crush", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="fire", punish=(8, 15))]


@boss("Flame Oracle Ysmel")
class FlameOracleYsmel(B4):
    """Read to the Weakest, gathered at whoever's lowest (interrupt it), and The Last Prophecy, a countdown on someone
    (remove the curse, or brace when it falls)."""
    KIT = (1.37, 0.9)
    MECHS = [M("cast", "Read to the Weakest", every=(5, 4), at="lowest", effect="hit", power=(0.4, 0.8), school="fire",
               punish=(6, 12)),
             M("doom", "The Last Prophecy", every=(6, 5), first=3, turns=(3, 3), power=(0.6, 1.2), spill=(0.3, 0.5),
               dispel="curse", school="fire", punish=(8, 15))]


@boss("The Mountain's Heart")
class TheMountainsHeart(B4):
    """The Living Flame (the Emberdeep's rule) is its own blood, and Stone Through the Crack at the tank two turns out
    (brace)."""
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.79}
    KIT = (1.7, 1.0)
    MECHS = [M("blow", "Stone Through the Crack", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), spill=(0.3, 0.5),
               punish=(8, 12), answer="defensive cooldown")]


@boss("The Caldera")
class TheCaldera(B4):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.67}
    KIT = (0.91, 1.0)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The mountain stirs. Lava lords rise out of the crater lake.",
                   "The volcano wakes. The whole caldera is coming up.")
    MECHS = [M("row", "Falling Lava", every=(4, 4), turns=2, power=(0.3, 0.6), school="fire"),
             M("adds", "The Mountain Stirs", phase=2, creatures=("Lava Lord",), per=(15, 25)),
             M("ramp", "The Volcano Wakes", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Eruption", every=(5, 5), power=(0.2, 0.45), school="fire")]


# ====================================================================== THE ROTROOT DEEPS
@boss("Old Mossjaw")
class OldMossjaw(B4):
    """Wake the Clan: every furbolg he calls drives him (kill them), and Bier-Breaker, again and again on the tank until
    someone else covers them."""
    KIT = (1.72, 1.4)
    MECHS = [M("adds", "Wake the Clan", creatures=("Rotroot Furbolg",), per=(12, 20)),
             M("vuln", "Bier-Breaker", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15))]


@boss("Mother Sporeheart")
class MotherSporeheart(B4):
    """The Rot (the deeps' rule) is hers, and Sporestorm fills the chamber, shared by everyone (all brace)."""
    KIT = (0.98, 0.6)
    MECHS = [M("soak", "Sporestorm", every=(5, 5), first=3, turns=(2, 2), power=(1.2, 2.2), school="nature")]


@boss("Rotwarden Kaz'thul")
class RotwardenKazthul(B4):
    """Caged: someone shut in until healing brings them back (a healing absorb), and Fel Brand, a countdown on someone
    (remove the curse, or brace when it falls)."""
    KIT = (1.31, 1.0)
    MECHS = [M("absorb", "Caged", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("doom", "Fel Brand", every=(6, 5), first=2, turns=(3, 3), power=(0.6, 1.2), spill=(0.3, 0.5),
               dispel="curse", school="fire", punish=(8, 15))]


@boss("Thornblight")
class Thornblight(B4):
    """Entangling Roots, someone held (a magic dispel), and The Roof Comes Down on one row (brace)."""
    KIT = (1.56, 1.0)
    MECHS = [M("hold", "Entangling Roots", every=(5, 5), count=(1, 2), turns=(1, 2)),
             M("row", "The Roof Comes Down", every=(5, 5), power=(0.35, 0.45))]


@boss("Xavras the Gloomtender")
class XavrasTheGloomtender(B4):
    KIT = (0.88, 0.55)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Tenders, to me!\" Satyrs come running through the gloom.",
                   "The garden wakes, and everything in it turns toward you.")
    MECHS = [M("stack", "Seed of Rot", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045), school="nature",
               dispel="poison", answer="cure the poison"),
             M("adds", "Tenders, to Me", phase=2, creatures=("Gloomhollow Satyr",), per=(15, 25)),
             M("ramp", "The Garden Wakes", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "Fel Tide", every=(5, 5), power=(0.2, 0.45), school="nature")]


# ====================================================================== SCHOLOMANCE (and the Lower Halls)
@boss("Kirtonos the Herald")
class KirtonosTheHerald(B4):
    KIT = (2.13, 1.0)
    MECHS = [M("blow", "Swoop From Above", every=(4, 4), at="other", turns=1, power=(0.35, 0.7)),
             M("hold", "Disarming Shriek", every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("Jandice Barov")
class JandiceBarov(B4):
    KIT = (1.01, 0.85)
    MECHS = [M("adds", "Mirror Images", creatures=("Spectral Researcher",), per=(12, 20)),
             M("stack", "Curse of the Barovs", every=(4, 4), at="other", cap=(3, 3), power=(0.03, 0.045),
               school="shadow", dispel="curse", answer="remove the curse")]


@boss("Rattlegore")
class Rattlegore(B4):
    KIT = (2.13, 1.0)
    MECHS = [M("blow", "Grave Slam", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True,
               answer="defensive cooldown"),
             M("wall", "Bone Armour", every=(6, 6), power=(-0.5, -0.5), turns=2)]


@boss("Marduk Blackpool")
class MardukBlackpool(B4):
    KIT = (1.9, 1.0)
    MECHS = [M("cast", "Death Coil", every=(5, 4), at="healer", effect="hit", power=(0.35, 0.7), school="shadow"),
             M("row", "Death and Decay", every=(5, 5), power=(0.3, 0.4), school="shadow")]


@boss("Vectus")
class Vectus(B4):
    """Taking Notes (Scholomance's rule) runs in his fight: top of the class, and the students watch him. Firestorm
    fills the room, shared by everyone (all brace)."""
    KIT = (1.21, 1.0)
    MECHS = [M("soak", "Firestorm", every=(5, 5), first=3, turns=(2, 2), power=(1.2, 2.2), school="fire")]


@boss("Ras Frostwhisper")
class RasFrostwhisper(B4):
    """Frozen Tomb: someone sealed in ice until healing thaws them (a healing absorb), and Winter's Grip, again and
    again on the tank until someone else covers them."""
    MECHS = [M("absorb", "Frozen Tomb", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="frost", punish=(8, 15)),
             M("vuln", "Winter's Grip", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), school="frost", punish=(8, 15))]


@boss("Instructor Malicia")
class InstructorMalicia(B4):
    """Taking Notes (Scholomance's rule) runs in her class, and Final Examination, gathered on everyone (interrupt
    it)."""
    KIT = (1.18, 0.7)
    MECHS = [M("cast", "Final Examination", every=(5, 5), power=(0.2, 0.4), school="shadow", punish=(6, 12))]


@boss("Doctor Theolen Krastinov")
class DoctorTheolenKrastinov(B4):
    """Rend Flesh, again and again on the tank until someone else covers them, and Hack Apart at someone marked
    (brace them)."""
    KIT = (2.77, 1.0)
    MECHS = [M("vuln", "Rend Flesh", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("blow", "Hack Apart", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               punish=(6, 12))]


@boss("Lorekeeper Polkelt")
class LorekeeperPolkelt(B4):
    KIT = (1.4, 1.0)
    MECHS = [M("stack", "Volatile Infection", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045),
               school="nature", dispel="disease", answer="cure the disease"),
             M("soak", "Catalyst Erupts", every=(5, 5), first=3, turns=(2, 2), power=(1.2, 2.2), school="nature")]


@boss("The Ravenian")
class TheRavenian(B4):
    KIT = (2.16, 1.4)
    MECHS = [M("blow", "Sundering Blow", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.3)),
             M("row", "Great Cleave", every=(5, 5), power=(0.3, 0.4))]


@boss("Lord Alexei Barov")
class LordAlexeiBarov(B4):
    KIT = (1.0, 1.0)
    """Unholy Aura: spells cast at him come back (casters hold), and Barov Rot, a poison that jumps from one of the
    party to the next (cure it)."""
    MECHS = [M("reflect", "Unholy Aura", every=(6, 5), first=3, turns=(2, 2), power=(0.3, 0.45)),
             M("spread", "Barov Rot", every=(4, 3), first=2, power=(0.05, 0.08), dispel="poison", school="nature")]


@boss("Lady Illucia Barov")
class LadyIlluciaBarov(B4):
    """Dominate Mind, someone held (a magic dispel), and the Lady's Contempt, a slow on the healer (remove the
    curse)."""
    KIT = (1.63, 1.0)
    MECHS = [M("hold", "Dominate Mind", every=(5, 5), count=(1, 2), turns=(1, 1)),
             M("slow", "The Lady's Contempt", every=(5, 5), first=3, at="healer", power=(45, 60), turns=(4, 4),
               dispel="curse")]


@boss("Darkmaster Gandling")
class DarkmasterGandling(B4):
    KIT = (0.65, 0.95)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"You will learn your place.\" The Darkmaster's curse settles on the class.",
                   "\"School's out!\" The Headmaster's patience is gone.")
    MECHS = [M("absorb", "Shadow Portal", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("stack", "Curse of the Darkmaster", phase=2, every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045),
               school="shadow", dispel="curse", answer="remove the curse"),
             M("ramp", "The Headmaster's Wrath", phase=3, per=(6, 9), cap=(6, 6)),
             M("cast", "School's Out", every=(5, 5), power=(0.2, 0.45), school="shadow")]
