"""
Batch 5 (docs/encounter_rollout.md): the level 57-60 dungeons. Six runs, every extra part a floor (checked in the
portals): Stratholme's Main Gate (living, finale Dathrohan), Stratholme's Service Entrance with Slaughter Square below
it (dead, finale Rivendare), Hearthglen with Mardenholde Keep (finale Victor Hale; boss scripts only), the Drowned
Palace with the Queen's Vault (finale the Echo of the Queen), the Ascendant Spire with the Command Spire (finale
Exarch Lucan Thessaly), and the Exclusion Zone with the Reactor Hall and the Foot (finale the Wound's Heart).

Kyle, 30 Nov 2026: "At higher level Dungeons we don't need a single trick either. Not every boss needs to be
identical", "No longer teaching", "Can do that from 40+". So these fights test combinations: two mechanics a boss on
normal (three phases and four or more for a finale), a third on heroic, and a mix of shapes, including the new ones in
patterns.py (reflect, soak, fixate, spread, timer). The rules are harder-working too: each asks for something every
fight, not one lesson.

RULES
  Stratholme (living)   The Crimson Watch: a rifleman takes the wall and shoots whoever's lowest every boss turn
                        until he's dead. Willey's fight only since the 18 Dec 2026 audit.
  Stratholme (dead)     The Plague of the City: a disease that spreads to one more of the party every boss turn
                        (three at most) until cured. Barthilas's and Ramstein's fights only since the audit.
  Hearthglen            Brand of the Heretic: a brand that makes its bearer take more; if it's still on them three
                        turns later, their whole row goes to the pyre. Tarsen's and Marjhan's fights only since the
                        18 Dec 2026 audit; no normal answer repeats on a floor.
  The Drowned Palace    The Tide: high tide every few turns for two turns: the naga hit harder and the party's healing
                        is weaker (heroic: someone is pulled under, a dot a magic dispel lifts).
  The Ascendant Spire   Lattice Wards: every few turns the boss is warded and spells cast at it come back. Vash's and
                        the Aegis Engine's fights only since the 18 Dec 2026 audit.
  The Exclusion Zone    Exposure: every boss turn the whole party gains a stack of a slow burn (five at most); a
                        magic dispel clears one person (heroic: at five, they lose a turn). The Reactor Hall's two
                        fights only since the 18 Dec 2026 audit.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import BossRule, braced, is_offensive, is_spell, warn, unwarn
from combat.encounters.patterns import M, Patterned, _row


class B5(Patterned):
    """Batch 4 showed the kits at 52-60 already carry the difficulty, and these bosses have more mechanics each,
    so the kit gives a little more back."""
    KIT = (0.7, 0.9)


# ====================================================================== RULES
@rule("Stratholme")
class TheCrimsonWatch(BossRule):
    ONLY = ("Cannon Master Willey",)              # his gun crews (18 Dec 2026 audit: one fight in seven)
    NORMAL = {"every": 6, "hp": 0.04, "shot": 0.12}
    HEROIC = {"every": 5, "hp": 0.04, "shot": 0.25}

    def start(self):
        self.rifle = None

    def boss_turn(self):
        if self.rifle is not None and self.rifle.is_alive():
            pool = self.allies()
            if pool:
                t = min(pool, key=lambda a: a.current_health / max(1, a.health))
                dealt = self.hit(t, self.set_damage(self.v("shot")) // (2 if braced(t) else 1))
                self.say(f"A shot from the wall hits {t.name} ({dealt}).")
        elif self.every(self.v("every"), 3):
            got = self.summon("Crimson Rifleman", 1, role="rifle", hp=self.v("hp"), damage=0.3, row="back")
            if got:
                self.rifle = got[0]
                warn(self.engine, "rifle", "A rifleman on the wall picks off the weakest: kill him")
                self.say("A Crimson Rifleman takes the wall above you.")
        if self.rifle is not None and not self.rifle.is_alive():
            self.rifle = None
            unwarn(self.engine, "rifle")
        return False

    def hint(self, out):
        if self.rifle is not None and self.rifle.is_alive():
            out["focus"].insert(0, self.rifle)


@rule("Stratholme: Service Entrance", "Stratholme: Slaughter Square")
class PlagueOfTheCity(BossRule):
    ONLY = ("Magistrate Barthilas", "Ramstein the Gorger")   # one fight a floor (18 Dec 2026 audit)
    NORMAL = {"every": 6, "plague": 0.03, "cap": 3}
    HEROIC = {"every": 5, "plague": 0.05, "cap": 3}

    def start(self):
        self.started = False

    def _ill(self):
        return [a for a in getattr(self.engine, "allies", []) if a.is_alive() and self.effect(a, "enc_city_plague")]

    def _give(self, t):
        self.effect_on(t, "enc_city_plague", "Plague of the City", 99, kind="dot",
                       potency=self.set_damage(self.v("plague")), school="nature", dispel="disease")

    def boss_turn(self):
        ill = self._ill()
        if ill:
            clean = [a for a in self.allies() if a not in ill]
            if clean and len(ill) < self.v("cap"):
                t = random.choice(clean)
                self._give(t)
                self.say(f"The plague spreads to {t.name}.")
            warn(self.engine, "plague", f"Plague of the City on {len(self._ill())}: cure the disease")
        elif self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                self._give(t)
                warn(self.engine, "plague", f"Plague of the City on {t.name}: cure it before it spreads", None, t)
        return False

    def tick(self, actor):
        if not self._ill():
            unwarn(self.engine, "plague")

    def hint(self, out):
        for a in self._ill():
            out["dispel"].append((a, "disease"))


@rule("Hearthglen", "Hearthglen: Mardenholde Keep")
class BrandOfTheHeretic(BossRule):
    ONLY = ("High Protector Tarsen", "Scarlet Commander Marjhan")   # one fight a floor (18 Dec 2026 audit)
    NORMAL = {"every": 6, "brand": 0.15, "pyre": 0.05}
    HEROIC = {"every": 5, "brand": 0.25, "pyre": 0.09}

    def start(self):
        self.branded, self.left = None, 0

    def boss_turn(self):
        if self.branded is not None:
            self.left -= 1
            if self.left <= 0:
                t, self.branded = self.branded, None
                unwarn(self.engine, "brand")
                if t.is_alive() and self.effect(t, "enc_heretic"):
                    self._strip(t, "enc_heretic")
                    row = _row(t)
                    for a in [a for a in self.allies() if _row(a) == row]:
                        self.effect_on(a, "enc_pyre", "The Pyre", 3, kind="dot", potency=self.set_damage(self.v("pyre")),
                                       school="fire")
                    self.say(f"{t.name} is still branded. The {row} row goes to the pyre!")
        elif self.every(self.v("every"), 3):
            t = self.pick()
            if t:
                self.branded, self.left = t, 3
                self.effect_on(t, "enc_heretic", "Brand of the Heretic", 4, dispel="magic",
                               stat_mods={"damage_taken_pct": self.v("brand")})
                warn(self.engine, "brand", f"{t.name} branded a heretic: dispel the magic within 3 turns", 3, t)
        return False

    def tick(self, actor):
        if self.branded is not None and not self.effect(self.branded, "enc_heretic"):
            self.branded = None
            unwarn(self.engine, "brand")

    def hint(self, out):
        if self.branded is not None:
            out["dispel"].append((self.branded, "magic"))


@rule("The Drowned Palace", "The Drowned Palace: The Queen's Vault")
class TheTide(BossRule):
    NORMAL = {"every": 5, "turns": 2, "surge": 25, "ebb": -20, "pull": 0}
    HEROIC = {"every": 5, "turns": 2, "surge": 30, "ebb": -25, "pull": 0.05}

    def start(self):
        self.high = 0

    def boss_turn(self):
        if self.high:
            self.high -= 1
            if not self.high:
                self._strip(self.boss, "enc_high_tide")
                for a in getattr(self.engine, "allies", []):
                    self._strip(a, "enc_ebb")
                unwarn(self.engine, "tide")
                self.say("The tide goes out.")
        elif self.every(self.v("every"), 3):
            self.high = self.v("turns")
            self.effect_on(self.boss, "enc_high_tide", "High Tide", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": self.v("surge")})
            for a in self.allies():
                self.effect_on(a, "enc_ebb", "Against the Tide", 99, stat_mods={"healing_taken_pct": self.v("ebb")})
            warn(self.engine, "tide", "High Tide: the naga hit harder and healing is weaker, defensives up", self.high)
            self.say("The tide comes in. The whole court surges with it.")
            if self.v("pull"):
                t = self.pick()
                if t:
                    self.effect_on(t, "enc_pulled_under", "Pulled Under", 4, kind="dot",
                                   potency=self.set_damage(self.v("pull")), school="frost", dispel="magic")
        return False

    def hint(self, out):
        if self.high:
            out["defend"] += [a for a in self.allies() if a.current_health < a.health * 0.6]
        for a in self.allies():
            if self.effect(a, "enc_pulled_under"):
                out["dispel"].append((a, "magic"))


@rule("The Ascendant Spire", "The Ascendant Spire: The Command Spire")
class LatticeWards(BossRule):
    ONLY = ("High Inquisitor Seren Vash", "The Aegis Engine")   # one fight a floor (18 Dec 2026 audit)
    NORMAL = {"every": 6, "turns": 2, "back": 0.12}
    HEROIC = {"every": 5, "turns": 2, "back": 0.25}

    def start(self):
        self.ward = 0

    def boss_turn(self):
        if self.ward:
            self.ward -= 1
            if not self.ward:
                self._strip(self.boss, "enc_lattice")
                unwarn(self.engine, "lattice")
        elif self.every(self.v("every"), 3):
            self.ward = self.v("turns")
            self.effect_on(self.boss, "enc_lattice", "Lattice Ward", 99, kind="buff")
            warn(self.engine, "lattice", "Lattice Ward: spells cast at the boss come back, casters hold", self.ward)
            self.say(f"The lattice lights up around {self.boss.name}. Spells will come back.")
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.ward and ok and is_spell(ability) and is_offensive(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets and actor in self.allies():
            dealt = self.hit(actor, self.set_damage(self.v("back")), "arcane")
            self.say(f"The Lattice Ward sends {actor.name}'s spell back ({dealt}).")

    def hint(self, out):
        if self.ward:
            out["hold"] = "spells"


@rule("The Exclusion Zone", "The Exclusion Zone: The Reactor Hall", "The Exclusion Zone: The Foot")
class Exposure(BossRule):
    ONLY = ("The Glow-Eater", "The Stopped Man")   # the Reactor Hall (18 Dec 2026 audit: two fights of six)
    NORMAL = {"burn": 0.006, "cap": 5, "stop": False}
    HEROIC = {"burn": 0.008, "cap": 5, "stop": True}

    def boss_turn(self):
        worst = 0
        for a in self.allies():
            n = self.stack_on(a, "enc_exposure", "Exposure", self.v("cap"), 99, power=self.v("burn"), school="nature",
                              dispel="magic")
            worst = max(worst, n)
            if self.v("stop") and n >= self.v("cap"):
                self._strip(a, "enc_exposure")
                self.effect_on(a, "enc_overexposed", "Overexposed", 1, is_stun=True)
                self.say(f"{a.name} has had too much exposure and loses a turn.")
        if worst >= 3:
            warn(self.engine, "exposure", f"Exposure x{worst}: a magic dispel clears one person")
        else:
            unwarn(self.engine, "exposure")
        return False

    def hint(self, out):
        worst = sorted(((getattr(self.effect(a, "enc_exposure"), "_stacks", 0), a) for a in self.allies()),
                       key=lambda x: -x[0])
        if worst and worst[0][0] >= 3:
            out["dispel"].append((worst[0][1], "magic"))


# ====================================================================== STRATHOLME (living)
@boss("Skul")
class Skul(B5):
    KIT = (2.0, 0.9)
    MECHS = [M("hold", "Frost Nova", every=(5, 5), count=(1, 2), turns=(1, 1)),
             M("row", "Blizzard", every=(4, 4), turns=2, power=(0.25, 0.5), school="frost"),
             M("timer", "Still on Duty", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Hearthsinger Forresten")
class HearthsingerForresten(B5):
    KIT = (1.77, 0.9)
    MECHS = [M("cast", "Enchanting Lullaby", every=(5, 4), effect="sleep", count=(2, 3), turns=(1, 1)),
             M("slow", "Dirge for the Living", every=(5, 5), first=3, at="healer", power=(45, 60), turns=(4, 4),
               dispel="curse"),
             M("reflect", "Song of the Dead", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Unforgiven")
class TheUnforgiven(B5):
    KIT = (0.91, 0.8)
    MECHS = [M("adds", "The Court Rises", creatures=("Vengeful Phantom",), per=(10, 15)),
             M("soak", "Unforgiving", every=(6, 6), first=3, turns=(2, 2), power=(1.2, 1.54), school="frost"),
             M("hold", "Psychic Scream", heroic=True, every=(0, 5), count=(0, 2), turns=(0, 1))]


@boss("Timmy the Cruel")
class TimmyTheCruel(B5):
    KIT = (3.0, 0.9)
    MECHS = [M("vuln", "Ravenous Claw", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("timer", "Feeding Frenzy", after=(12, 10), per=(10, 8), cap=(8, 5)),
             M("blow", "Pounce", heroic=True, every=(4, 4), at="lowest", turns=1, power=(0.35, 0.7))]


@boss("Cannon Master Willey")
class CannonMasterWilley(B5):
    """The Crimson Watch (the living city's rule) is his: the riflemen are his gun crews. Fire at Will at someone
    marked (brace them). Heroic: Cannon Barrage on a row."""
    KIT = (0.9, 0.75)
    MECHS = [M("blow", "Fire at Will", every=(5, 5), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               school="fire", punish=(6, 12)),
             M("row", "Cannon Barrage", heroic=True, every=(0, 4), turns=2, power=(0, 0.55), school="fire")]


@boss("Archivist Galford")
class ArchivistGalford(B5):
    KIT = (1.54, 0.9)
    MECHS = [M("absorb", "Filed Away", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="fire", punish=(8, 15)),
             M("spread", "Burning Pages", every=(4, 4), power=(0.035, 0.04), school="fire", dispel="magic"),
             M("reflect", "The Archive Burns", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("Grand Crusader Dathrohan")
class GrandCrusaderDathrohan(B5):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Grand Crusader's face slides away. Balnazzar stands where he was.",
                   "\"You were never fighting a man.\" The dreadlord stops pretending.")
    KIT = (1.4, 0.9)
    MECHS = [M("blow", "Crusader's Hammer", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), stun=True),
             M("cast", "Psychic Scream of the Dreadlord", phase=2, every=(5, 4), effect="sleep", count=(2, 3),
               turns=(1, 1)),
             M("drain", "Mind Blast", phase=2, every=(4, 4), at="lowest", power=(0.25, 0.5)),
             M("ramp", "Balnazzar Revealed", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Judgement of the Crusade", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="holy")]


# ====================================================================== STRATHOLME (dead): Service Entrance, Slaughter Square
@boss("Magistrate Barthilas")
class MagistrateBarthilas(B5):
    KIT = (2.31, 0.9)
    MECHS = [M("blow", "Mighty Blow", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), spill=(0.3, 0.5),
               punish=(8, 12), answer="defensive cooldown"),
             M("timer", "The Court Is Adjourned", heroic=True, after=(10, 10), per=(10, 8), cap=(8, 5))]


@boss("Stonespine")
class Stonespine(B5):
    KIT = (3.0, 0.9)
    MECHS = [M("wall", "Stoneskin", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("vuln", "Rend", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("row", "Crushing Dive", heroic=True, every=(5, 5), power=(0.3, 0.4))]


@boss("Nerub'enkan")
class Nerubenkan(B5):
    KIT = (0.98, 0.9)
    MECHS = [M("blow", "The Scarabs Swarm", at="healer", turns=1, every=(5, 4), first=3, power=(0.45, 0.9),
               spill=(0.3, 0.5), punish=(6, 15)),
             M("absorb", "Encasing Webs", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="nature", punish=(8, 15)),
             M("row", "Locust Swarm", heroic=True, every=(5, 5), power=(0.3, 0.4), school="nature")]


@boss("Baroness Anastari")
class BaronessAnastari(B5):
    KIT = (1.96, 0.9)
    MECHS = [M("hold", "Possess", every=(5, 5), count=(1, 1), turns=(1, 2)),
             M("stack", "Banshee Curse", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045), school="shadow",
               dispel="curse", answer="remove the curse"),
             M("cast", "Wail of the Lost", heroic=True, every=(6, 5), effect="silence", turns=(1, 2))]


@boss("Maleki the Pallid")
class MalekiThePallid(B5):
    KIT = (1.25, 0.9)
    MECHS = [M("cast", "Drain Mana", every=(5, 4), effect="mana", power=(0.2, 0.3), punish=(6, 12)),
             M("row", "Frostbolt Barrage", every=(5, 5), first=3, turns=2, power=(0.3, 0.4), school="frost"),
             M("spread", "Frostbite", heroic=True, every=(0, 4), first=2, power=(0, 0.07), school="frost",
               dispel="magic")]


@boss("Ramstein the Gorger")
class RamsteinTheGorger(B5):
    KIT = (2.39, 0.9)
    MECHS = [M("blow", "Knockout", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True,
               answer="defensive cooldown"),
             M("soak", "Gorging Trample", every=(6, 6), turns=(2, 2), power=(1.2, 1.54)),
             M("timer", "Still Hungry", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Baron Rivendare")
class BaronRivendare(B5):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Death Pact!\" The Baron reaches for the dead around him.",
                   "Rivendare stops holding anything back.")
    KIT = (1.12, 0.9)
    MECHS = [M("blow", "Mortal Strike", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.3)),
             M("adds", "Raise the Dead", creatures=("Mindless Undead",), per=(8, 12)),
             M("cast", "Death Pact", phase=2, every=(5, 4), effect="heal", power=(0.08, 0.12)),
             M("ramp", "Rivendare's Fury", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Baron's Last Charge", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68))]


# ====================================================================== HEARTHGLEN (and Mardenholde Keep)
@boss("High Protector Tarsen")
class HighProtectorTarsen(B5):
    KIT = (2.35, 0.9)
    MECHS = [M("wall", "Shield Wall", every=(6, 6), power=(-0.6, -0.7), turns=2),
             M("blow", "Crushing Shield", heroic=True, every=(4, 4), at="tank", turns=2, power=(0.45, 0.9),
               answer="defensive cooldown")]


@boss("Huntsman Radley")
class HuntsmanRadley(B5):
    KIT = (2.35, 0.9)
    MECHS = [M("absorb", "Freezing Trap", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="frost", punish=(8, 15)),
             M("blow", "Aimed Shot", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), spill=(0.3, 0.5),
               punish=(6, 12)),
             M("adds", "Release the Kennel", heroic=True, creatures=("Hearthglen Mastiff",), per=(10, 15))]


@boss("Chirurgeon Maeve Ostrowski")
class ChirurgeonMaeveOstrowski(B5):
    KIT = (2.25, 0.9)
    MECHS = [M("vuln", "Open Wound", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("cast", "Stitch Them Up", every=(5, 4), effect="heal", power=(0.07, 0.11), punish=(6, 12)),
             M("hold", "Ether Cloud", heroic=True, every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("High Clerist Hendrick")
class HighCleristHendrick(B5):
    KIT = (1.12, 0.9)
    MECHS = [M("reflect", "Holy Ward", every=(6, 5), first=3, turns=(2, 2), power=(0.3, 0.45)),
             M("row", "Consecration", every=(4, 4), turns=2, power=(0.25, 0.45), school="holy"),
             M("spread", "Purifying Flame", heroic=True, every=(4, 4), power=(0.035, 0.04), school="holy",
               dispel="magic")]


@boss("High Protector Lorik")
class HighProtectorLorik(B5):
    KIT = (1.82, 0.9)
    MECHS = [M("soak", "Barbican Bladestorm", every=(6, 6), turns=(2, 2), power=(1.2, 1.54)),
             M("slow", "Intimidating Shout", every=(5, 5), first=2, at="healer", power=(45, 60), turns=(4, 4),
               dispel="curse"),
             M("timer", "The Barbican Holds", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Scarlet Commander Marjhan")
class ScarletCommanderMarjhan(B5):
    KIT = (1.82, 0.9)
    MECHS = [M("row", "Flamestrike", every=(4, 4), turns=2, power=(0.3, 0.55), school="fire"),
             M("cast", "Pyroblast", heroic=True, every=(5, 5), at="healer", effect="hit", power=(0.4, 0.8),
               school="fire")]


@boss("Armsmaster Grell")
class ArmsmasterGrell(B5):
    KIT = (2.35, 0.9)
    MECHS = [M("blow", "The Armsmaster's Blow", every=(4, 4), at="tank", turns=2, power=(0.45, 0.95),
               answer="defensive cooldown"),
             M("spread", "Envenomed Daggers", every=(4, 3), first=2, power=(0.05, 0.08), dispel="poison",
               school="nature"),
             M("row", "Hail of Daggers", heroic=True, every=(5, 5), power=(0.3, 0.4))]


@boss("Drillmaster Osric Pell")
class DrillmasterOsricPell(B5):
    KIT = (2.18, 0.9)
    MECHS = [M("adds", "Fall In!", creatures=("Mardenholde Halberdier",), per=(10, 15)),
             M("blow", "Charge the Line", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), splash=(0.15, 0.25)),
             M("timer", "Double Time", heroic=True, after=(10, 10), per=(10, 8), cap=(8, 5))]


@boss("High General Abbendis")
class HighGeneralAbbendis(B5):
    KIT = (1.31, 0.9)
    MECHS = [M("cast", "Lay on Hands", every=(7, 6), effect="heal", power=(0.1, 0.15), punish=(6, 12)),
             M("soak", "Divine Storm", every=(5, 5), first=3, turns=(2, 2), power=(1.2, 2.2), school="holy"),
             M("blow", "Hammer of Justice", heroic=True, every=(0, 4), at="other", turns=1, power=(0, 0.4), stun=True)]


@boss("Grand Crusader Victor Hale")
class GrandCrusaderVictorHale(B5):
    KIT = (1.05, 0.8)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Hale will not fall.\" The Grand Crusader's blade catches fire.",
                   "\"Nobody leaves Hearthglen.\"")
    MECHS = [M("row", "Pillar of Flame", every=(4, 4), turns=2, power=(0.3, 0.55), school="fire"),
             M("blow", "Burning Blade", every=(4, 4), first=3, at="tank", turns=1, power=(0.4, 0.85)),
             M("wall", "Hale Will Not Fall", phase=2, every=(6, 6), power=(-0.5, -0.6), turns=2),
             M("spread", "Burning Crusade", phase=2, every=(4, 4), power=(0.035, 0.04), school="fire",
               dispel="magic"),
             M("ramp", "Nobody Leaves Hearthglen", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Hammer of the Crusade", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="holy")]


# ====================================================================== THE DROWNED PALACE (and the Queen's Vault)
@boss("Lady Ssiriss")
class LadySsiriss(B5):
    KIT = (1.49, 0.9)
    MECHS = [M("cast", "Enthralling Song", every=(5, 4), effect="sleep", count=(2, 3), turns=(1, 1)),
             M("adds", "Sisters, Sing", creatures=("Zin-Azshari Siren",), per=(10, 15)),
             M("doom", "Drown", heroic=True, every=(0, 6), first=3, turns=(0, 3), power=(0, 1.2), spill=(0, 0.5),
               dispel="curse", school="frost", punish=(0, 15))]


@boss("The Drowned Chamberlain")
class TheDrownedChamberlain(B5):
    KIT = (1.09, 0.9)
    MECHS = [M("stack", "Interest", every=(3, 3), at="tank", cap=(5, 5), stat="damage_taken_pct", per=(0.05, 0.07),
               dispel="magic", answer="dispel the magic"),
             M("absorb", "Locked In", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="physical", punish=(8, 15)),
             M("timer", "Ten Thousand Years Overdue", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Tidelord Vashj'ren")
class TidelordVashjren(B5):
    KIT = (0.32, 0.75)
    MECHS = [M("soak", "Tsunami", every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="frost"),
             M("blow", "Guard, to Me", at="healer", turns=1, every=(5, 4), first=3, power=(0.3, 0.9),
               spill=(0.3, 0.5), punish=(6, 15)),
             M("row", "Riptide", heroic=True, every=(5, 5), power=(0.3, 0.4), school="frost")]


@boss("The Moonguard Revenant")
class TheMoonguardRevenant(B5):
    KIT = (1.82, 0.9)
    MECHS = [M("wall", "Shield Wall", every=(6, 6), power=(-0.6, -0.7), turns=2),
             M("blow", "Drowned Charge", every=(4, 4), at="other", turns=1, power=(0.35, 0.75)),
             M("timer", "Last of the Moonguard", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Magistrix Elaria the Undying")
class MagistrixElaria(B5):
    KIT = (1.43, 0.8)
    MECHS = [M("reflect", "Spell Shackle", every=(6, 6), turns=(2, 2), power=(0.15, 0.3)),
             M("cast", "Drink the Well", every=(5, 4), effect="heal", power=(0.07, 0.11)),
             M("spread", "Blue Flame", heroic=True, every=(4, 4), power=(0.035, 0.04), school="arcane",
               dispel="magic")]


@boss("Echo of the Queen")
class EchoOfTheQueen(B5):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"My court!\" Her handmaidens rise out of the water to stand beside her.",
                   "\"Ten thousand years. I remember every one of them.\"")
    KIT = (1.26, 0.9)
    MECHS = [M("cast", "Kneel Before Me", every=(5, 4), effect="sleep", count=(2, 3), turns=(1, 1)),
             M("blow", "Moonlit Lash", every=(4, 4), at="other", turns=1, power=(0.35, 0.7), school="arcane"),
             M("adds", "My Court", phase=2, creatures=("Queen's Handmaiden",), per=(15, 25)),
             M("spread", "Unworthy", phase=2, every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="magic"),
             M("ramp", "Ten Thousand Years", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Sea Returns", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68), school="frost")]


# ====================================================================== THE ASCENDANT SPIRE (and the Command Spire)
@boss("Drillmaster Kaine Vorr")
class DrillmasterKaineVorr(B5):
    KIT = (1.46, 0.9)
    MECHS = [M("adds", "Recruits, Forward", creatures=("Spire Recruit",), per=(10, 15)),
             M("wall", "Shield Wall", every=(6, 6), power=(-0.6, -0.7), turns=2),
             M("timer", "Again, Properly", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Lance-Commander Aris Thane")
class LanceCommanderArisThane(B5):
    KIT = (0.96, 0.8)
    MECHS = [M("blow", "Lance Through", every=(4, 4), at="other", turns=1, power=(0.35, 0.75)),
             M("soak", "The Grand Charge", every=(6, 6), turns=(2, 2), power=(1.2, 1.54)),
             M("adds", "Wing, Form Up", heroic=True, creatures=("Mounted Spire Lancer",), per=(10, 15))]


@boss("The Storm Choir")
class TheStormChoir(B5):
    KIT = (1.27, 0.8)
    MECHS = [M("cast", "Deafening", every=(5, 4), effect="silence", turns=(1, 2)),
             M("spread", "Static Charge", every=(4, 4), power=(0.035, 0.04), school="nature", dispel="magic"),
             M("adds", "Call the Storm", heroic=True, creatures=("Bound Storm",), per=(10, 15))]


@boss("Archivist-Censor Mallen Roe")
class ArchivistCensorMallenRoe(B5):
    KIT = (0.82, 0.9)
    MECHS = [M("absorb", "Redacted", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="arcane", punish=(8, 15)),
             M("row", "Burn the Archive", every=(4, 4), turns=2, power=(0.3, 0.55), school="fire"),
             M("vuln", "Struck From the Record", heroic=True, every=(0, 2), first=2, per=(0, 0.15), cap=(0, 4),
               power=(0, 1.5), spill=(0, 0.6), punish=(0, 15))]


@boss("High Inquisitor Seren Vash")
class HighInquisitorSerenVash(B5):
    KIT = (0.98, 0.9)
    MECHS = [M("doom", "To the Cell", every=(6, 5), first=2, turns=(3, 3), power=(0.6, 1.2), spill=(0.3, 0.5),
               dispel="curse", school="holy", punish=(8, 15)),
             M("stack", "Censer Smoke", heroic=True, every=(4, 4), at="other", cap=(3, 3), stat="damage_dealt_pct",
               per=(-8, -10), dispel="magic", answer="dispel the magic")]


@boss("The Aegis Engine")
class TheAegisEngine(B5):
    KIT = (1.09, 0.9)
    MECHS = [M("adds", "Launch Drones", creatures=("Aegis Drone",), guard=(-0.12, -0.15)),
             M("soak", "Overcharge the Dome", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54),
               school="arcane")]


@boss("Warmarshal Dravin Kell")
class WarmarshalDravinKell(B5):
    KIT = (0.6, 0.8)
    MECHS = [M("blow", "Marked for the Guns", every=(5, 5), at="other", turns=2, power=(0.45, 0.9), school="fire",
               answer="shield them or brace"),
             M("row", "Bombardment", every=(4, 4), turns=2, power=(0.3, 0.55), school="fire"),
             M("timer", "All Batteries", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("Ascendant Guard Corvo")
class AscendantGuardCorvo(B5):
    KIT = (2.83, 0.9)
    MECHS = [M("wall", "Interpose", every=(6, 6), power=(-0.6, -0.7), turns=2),
             M("blow", "Bulwark Slam", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), stun=True),
             M("row", "Shield Sweep", heroic=True, every=(5, 5), power=(0.3, 0.4))]


@boss("Ascendant Guard Lysse")
class AscendantGuardLysse(B5):
    KIT = (1.36, 0.9)
    MECHS = [M("vuln", "Deep Cuts", every=(2, 2), first=2, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.5),
               spill=(0.4, 0.6), punish=(8, 15)),
             M("spread", "Through the Gap", every=(4, 3), first=3, power=(0.05, 0.08), dispel="poison",
               school="nature"),
             M("timer", "Blades Bright", heroic=True, after=(10, 10), per=(10, 8), cap=(8, 5))]


@boss("Exarch Lucan Thessaly")
class ExarchLucanThessaly(B5):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Honour guard!\" Crystal-armoured knights close ranks around the Exarch.",
                   "\"Ascendant.\" The light around him turns white and hard.")
    KIT = (1.33, 0.9)
    MECHS = [M("blow", "Judgement of the Sky", every=(4, 4), at="other", turns=1, power=(0.35, 0.75), school="holy"),
             M("cast", "Kneel to the Ascendancy", every=(5, 4), effect="sleep", count=(2, 3), turns=(1, 1)),
             M("adds", "Honour Guard", phase=2, creatures=("Ascendant Honour Guard",), guard=(-0.15, -0.2)),
             M("reflect", "Unworthy of the Sky", phase=2, every=(6, 6), turns=(2, 2), power=(0.15, 0.3)),
             M("ramp", "Ascendant", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Sky Falls", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68), school="holy")]


# ====================================================================== THE EXCLUSION ZONE (the Reactor Hall, the Foot)
@boss("Gristlemaw")
class Gristlemaw(B5):
    KIT = (2.55, 0.9)
    MECHS = [M("adds", "Pulled from the Heap", creatures=("Exclusion Ogre",), per=(10, 15)),
             M("soak", "The Heap Falls on You", every=(6, 6), turns=(2, 2), power=(1.2, 1.4)),
             M("blow", "Rolling Crush", heroic=True, every=(4, 4), at="lowest", turns=1, power=(0.35, 0.7))]


@boss("Broodmother Vexis")
class BroodmotherVexis(B5):
    KIT = (1.43, 0.8)
    MECHS = [M("blow", "Every Egg Opens", at="healer", turns=1, every=(5, 4), first=3, power=(0.45, 0.9),
               spill=(0.3, 0.5), punish=(6, 15)),
             M("stack", "Brood Venom", every=(3, 3), at="other", cap=(3, 3), power=(0.03, 0.045), school="nature",
               dispel="poison", answer="cure the poison"),
             M("absorb", "Webbed to the Wall", heroic=True, every=(0, 6), first=3, fill=(0, 0.3), turns=(0, 4),
               burst=(0, 0.8), school="nature", punish=(0, 15))]


@boss("Archivist Nine")
class ArchivistNine(B5):
    KIT = (1.82, 0.9)
    MECHS = [M("cast", "Your Own Death, Read to You", every=(5, 4), at="other", effect="hit", power=(0.4, 0.8),
               school="shadow"),
             M("absorb", "Filed Under Never", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("reflect", "Every Page Turns", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Glow-Eater")
class TheGlowEater(B5):
    KIT = (1.36, 0.9)
    MECHS = [M("absorb", "Swallow Whole", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="nature", punish=(8, 15)),
             M("cast", "Drinks from the Pool", every=(5, 4), effect="heal", power=(0.07, 0.11), punish=(6, 12)),
             M("timer", "Gorged", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("The Stopped Man")
class TheStoppedMan(B5):
    KIT = (1.46, 0.8)
    MECHS = [M("slow", "Stopped", every=(5, 5), first=2, at="healer", power=(50, 65), turns=(4, 4), dispel="curse"),
             M("timer", "Ninety Seconds", after=(14, 12), per=(10, 8), cap=(8, 5)),
             M("soak", "The Moment Breaks", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="arcane")]


@boss("The Wound's Heart")
class TheWoundsHeart(B5):
    KIT = (0.93, 0.75)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Wound breathes out, and shapes that remember being people stand up in the glow.",
                   "It remembers everything. All of it at once.")
    MECHS = [M("spread", "Too Close to the Foot", every=(4, 4), power=(0.035, 0.04), school="nature",
               dispel="magic"),
             M("row", "The Wound Breathes", every=(4, 4), turns=2, power=(0.3, 0.55), school="nature"),
             M("adds", "Remembered", phase=2, creatures=("Aged Volunteer",), per=(15, 25)),
             M("cast", "The Fallout", phase=2, every=(5, 4), power=(0.2, 0.4), school="nature"),
             M("ramp", "It Remembers Everything", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Every Copy Wakes", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="nature")]
