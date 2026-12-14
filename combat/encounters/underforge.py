"""THE UNDERFORGE OF THE FIRST HOUSE, the Celestial raid (tools/build_underforge.py,
claude/raid_underforge_creatures_prompts.md).

Kyle, 13 Dec 2026: an Aetherian forge under a Kharad seal, in three wings, the bosses mostly named. Built from what a
turn-based fight can carry (Kyle, 20 Nov 2026: "For the raid we do know this is turn based....most of these can't
actually be abilities"): warned hits, casts to break, stacks to cleanse, rows, adds, windows. Every boss has a thing
that kills you if you ignore it, and every one of those has an answer a party can spend its turns on.

THE THANES' WATCH
    SKARNVALD, THE GATE-THANE   still on watch after an age, and sure you're letting it out. His Rune-Shield throws
                                spells back at whoever cast them for two turns at a time, so the casters stop and the
                                melee carry those turns; the Gate-Hammer comes round every fourth turn; at half he
                                swings at the whole front row.
    SKALD-CHIEF VEY'THRAR       the Veyr singer who sang the storm in, still singing it. His Bound Choir comes in
                                three at a time, and every singer alive takes a share of the damage meant for him (he
                                takes less for each one standing). Below a third he sings the Crescendo, and it has to
                                be broken.
THE FOUNDRY
    THE FOUNDRY SENTINEL        the forge's floor-hammer, still on its shift. Its Hammerfall comes down on a row every
                                third turn, warned a turn ahead, and leaves that row burning; past a third it works
                                faster.
    CALYX, THE LIVING CRUCIBLE  hardening crystal: every other turn its target takes a layer, and at five the
                                target shatters. Dispel it, or swap the tank before five.
    CORVANE, ISSELT, BRANNOC    three smiths fused into the forge, alive and begging. Isselt mends the others unless
                                she's broken off, and Brannoc's shell takes the hits meant for Corvane; when one dies,
                                its crystal goes into the other two.
THE STORM HEART
    FORGEMASTER ILVANE OSTRA    her ghost still runs the forge. Her rebuilt sentinels come in, and every one you
                                break she starts to reforge: break the reforging, or fight it again at full.
    THRUNDVAR                   the storm weapon. It eats: the Hunger drains whoever has the most left to give. At two
                                thirds it calls in conduits that feed it every turn they stand; at a third it overloads
                                and the clock starts.

The raid's elites can't be stunned (combat/encounters/gallery_zero.steady). Lines say what happens, plainly.
"""
import random

from combat.encounters import boss
from combat.encounters.base import tank_of, warn, unwarn
from combat.encounters.gallery_zero import steady
from combat.encounters.patterns import M, Patterned

ISSELT, BRANNOC = "Isselt the Grafted", "Brannoc the Grafted"


class ForgeBoss(Patterned):
    """Level 60, raid strength, three phases, like the other T1 raids."""
    KIT = (0.85, 0.85)
    PHASES = (0.66, 0.33)
    OPEN = ""

    def start(self):
        super().start()
        if self.OPEN:
            self.say(self.OPEN)
        self.begin()

    def begin(self):
        pass

    def sig(self):
        return False

    def boss_turn(self):
        for i, line in enumerate(self.PHASES):
            if self.crossed(line, f"p{i + 2}"):
                self.phase = i + 2
                if i < len(self.PHASE_LINES):
                    self.say(self.PHASE_LINES[i])
                self.on_phase(self.phase)
        if self.sig():
            return True
        return super().boss_turn()

    def on_phase(self, phase):
        pass


class ForgeTrash(Patterned):
    KIT = (1.0, 1.0)
    ELITE = False

    def start(self):
        super().start()
        if self.ELITE:
            steady(self)


# ====================================================================== the Thanes' Watch
@boss("Skarnvald, the Gate-Thane")
class Skarnvald(ForgeBoss):
    """The Rune-Shield: spells come back for two turns, warned. The melee carry those turns."""
    OPEN = ("The old giant at the gate lifts his shield. \"I've held this door longer than your people have had a "
            "name,\" Skarnvald says. \"Go back up.\"")
    PHASE_LINES = ("Skarnvald plants his feet and swings for the whole front line.",
                   "Thunder rolls through the stone under Skarnvald, and he stops holding anything back.")
    MECHS = [M("blow", "Gate-Hammer", every=4, at="tank", turns=2, power=0.95, answer="defensive cooldown"),
             M("reflect", "Rune-Shield", every=6, first=3, turns=2, power=0.15),
             M("row", "Thane's Sweep", phase=2, every=4, turns=2, power=0.5),
             M("hold", "Rune-Shield Bash", every=7, first=5, count=1, turns=1, power=0.1),
             M("soak", "The Gate Holds", phase=3, every=6, turns=2, power=1.5, school="nature")]


@boss("Skald-Chief Vey'thrar")
class SkaldChiefVeythrar(ForgeBoss):
    """The Bound Choir: three singers at a time, and he takes less damage for every one still singing. Below a third,
    the Crescendo has to be broken or it lands on everyone."""
    OPEN = ("Skald-Chief Vey'thrar opens his beak and sings, and the shackles on his wrists ring with it. Behind him "
            "the Bound Choir takes up the song.")
    PHASE_LINES = ("Vey'thrar calls the rest of the Choir in.",
                   "Vey'thrar's song climbs toward the Crescendo, and the whole hall shakes with it.")
    MECHS = [M("blow", "Storm-Verse", every=4, at="tank", turns=2, power=0.85, school="nature",
               answer="defensive cooldown"),
             M("spread", "Storm-Song", every=4, power=0.035, school="nature", dispel="magic"),
             M("cast", "Crescendo", phase=3, every=4, first=1, effect="aoe", power=0.3, school="nature", window=2),
             M("soak", "The Song Breaks Stone", every=7, turns=2, power=1.4, school="nature")]
    SINGERS, SINGER_HP, PER_SINGER = 3, 0.06, 12      # damage taken down 20% for each singer still standing
    CALL_EVERY = 8

    def begin(self):
        self._call()

    def _call(self):
        self.summon("Bound Choir Singer", self.SINGERS, role="singer", hp=self.SINGER_HP, damage=0.6, row="back")

    def _singers(self):
        return [e for e in self.engine.living_enemies() if e.name == "Bound Choir Singer"]

    def sig(self):
        n = len(self._singers())
        if n:
            self.effect_on(self.boss, "uf_choir_guard", "The Choir Sings Him Whole", 2, kind="buff",
                           stat_mods={"damage_taken_pct": -self.PER_SINGER * n / 100.0})
            warn(self.engine, "uf_choir", f"The Bound Choir: {n} singing, and he takes {self.PER_SINGER * n}% less "
                 "damage. Kill the singers")
        else:
            self._strip(self.boss, "uf_choir_guard")
            unwarn(self.engine, "uf_choir")
        if self.phase >= 2 and not n and self.every(self.CALL_EVERY, 2):
            self._call()
            self.say("Vey'thrar calls, and three more of the Choir answer.")
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "uf_choir")


# ====================================================================== the Foundry
@boss("The Foundry Sentinel")
class FoundrySentinel(ForgeBoss):
    """Hammerfall on a row every third turn, warned, and the row it hits burns for two turns after."""
    OPEN = "The Foundry Sentinel turns its slit of light toward you, and both hammers come up off the floor."
    PHASE_LINES = ("Steam blows out of the Sentinel's shoulders, and its hammers glow white.",
                   "The Sentinel's core runs molten, and it works the floor faster than it was ever meant to.")
    MECHS = [M("blow", "Forge Hammer", every=4, at="tank", turns=2, power=0.95, answer="defensive cooldown"),
             M("row", "Hammerfall", every=(3, 3), first=2, turns=1, power=0.45, school="fire"),
             M("stack", "Molten Spatter", every=4, first=3, at="other", cap=4, power=0.03, school="fire",
               dispel="magic"),
             M("ramp", "Overdriven", phase=3, per=8, cap=6),
             M("soak", "Both Hammers", every=7, turns=2, power=1.5)]


@boss("Calyx, the Living Crucible")
class Calyx(ForgeBoss):
    """Hardening: a layer on whoever it's hitting every other turn, and at five they shatter. A magic dispel clears
    it, and so does a tank swap: the layers stay on who they're on, and Calyx starts over on the new target."""
    OPEN = ("The great crucible tips over on its own, and what pours out of it stands up. Calyx glows white at the "
            "core and blue where it's cooling.")
    PHASE_LINES = ("Calyx pours itself thinner and faster, and shards break off it as it moves.",
                   "Calyx runs white-hot from end to end.")
    MECHS = [M("blow", "Crystal Claw", every=4, at="tank", turns=2, power=0.9, school="fire",
               answer="defensive cooldown"),
             M("spread", "White Heat", every=4, power=0.035, school="fire", dispel="magic"),
             M("summon", "Shards Break Off", phase=2, every=1, creature="Molten Shard", count=2, hp=0.04,
               damage=0.6),
             M("timer", "Running White", phase=3, after=4, per=8, cap=6),
             M("soak", "The Pour", every=7, turns=2, power=1.5, school="fire")]
    LAYERS, SHATTER = 5, 0.9

    def sig(self):
        if not self.every(2, 1):                 # a layer every other turn
            return False
        t = tank_of(self.engine) or self.pick()
        if t is None:
            return False
        e = self.effect(t, "uf_hardening")
        n = (getattr(e, "_layers", 0) if e else 0) + 1
        if n >= self.LAYERS:
            self._strip(t, "uf_hardening")
            unwarn(self.engine, "uf_hardening")
            self.say(f"The crystal on {t.name} sets solid, and shatters.")
            self.hit(t, self.set_damage(self.SHATTER), "fire")
            return True
        e = self.effect_on(t, "uf_hardening", f"Hardening x{n}", 8, stat_mods={"haste": -4 * n}, dispel="magic")
        if e is not None:
            e._layers = n
        warn(self.engine, "uf_hardening", f"Hardening x{n} on {t.name}: at {self.LAYERS} they shatter. Dispel it, "
             "or swap the tank", None, t)
        return False

    def end(self, victory):
        unwarn(self.engine, "uf_hardening")


@boss("Corvane the Grafted")
class CorvaneTheGrafted(ForgeBoss):
    """Three smiths, fused. Isselt's mend has to be broken; Brannoc's shell covers Corvane; when one dies its crystal
    goes into the others."""
    OPEN = ("Three smiths are grown into the forge floor, and they're still alive. \"Please,\" Corvane says, lifting "
            "the hammer his arm has become. \"We can't stop it. You'll have to.\"")
    PHASE_LINES = ("The crystal in the Grafted grows faster, and Corvane cries out as it spreads.",
                   "The forge pulls at the Grafted, and they fight like it's pulling their strings.")
    MECHS = [M("blow", "Crystal Hammer", every=4, at="tank", turns=2, power=1.0, answer="defensive cooldown"),
             M("row", "Shards Off the Arm", every=5, turns=2, power=0.55),
             M("soak", "Hammer and Anvil", every=7, turns=2, power=1.4)]
    SMITH_HP = 0.35
    MEND_EVERY, MEND = 5, 0.06
    SHELL_EVERY = 6
    SHARE = 25                      # damage up for the ones left, each time one of them dies

    def begin(self):
        self.summon(ISSELT, 1, role="grafted", hp=self.SMITH_HP, damage=1.0, row="back")
        self.summon(BRANNOC, 1, role="grafted", hp=self.SMITH_HP, damage=1.0, row="front")
        self.fallen = set()

    def _smith(self, name):
        return next((e for e in self.engine.living_enemies() if e.name == name), None)

    def _grafted(self):
        return [self.boss] + [e for e in self.engine.living_enemies() if e.name in (ISSELT, BRANNOC)]

    def sig(self):
        for name in (ISSELT, BRANNOC):
            if name not in self.fallen and self._smith(name) is None:
                self.fallen.add(name)
                left = self._grafted()
                for g in left:
                    self.effect_on(g, "uf_share", "Its Crystal Goes to the Others", 99, kind="buff",
                                   stat_mods={"damage_dealt_pct": self.SHARE * len(self.fallen)})
                self.say(f"{name} goes still, and the crystal in the others grows to take what was in them.")
        held = self.gathered()
        if held and held.get("mech") == "uf_mend":
            unwarn(self.engine, "uf_mend")
            for g in self._grafted():
                g.heal(int(g.max_health * self.MEND))
            self.say("Isselt's light runs through the crystal, and the Grafted close their wounds.")
            return True
        isselt = self._smith(ISSELT)
        if isselt is not None and not self.casting() and self.every(self.MEND_EVERY, 3):
            self.gather("Isselt's Mend", window=2, mech="uf_mend")
            warn(self.engine, "uf_mend", "Isselt's Mend: interrupt it, or all three of them heal", 2)
            self.say("Isselt lifts her crystal hands, and the light in them gathers.")
            return True
        brannoc = self._smith(BRANNOC)
        if brannoc is not None and self.every(self.SHELL_EVERY, 4):
            self.effect_on(self.boss, "uf_shell", "Brannoc's Shell", 2, kind="buff",
                           stat_mods={"damage_taken_pct": -0.5})
            warn(self.engine, "uf_shell", "Brannoc's Shell: Corvane takes half damage for two turns. Hit Brannoc", 2)
            self.say("Brannoc throws his crystal shell over Corvane.")
        return False

    def end(self, victory):
        for k in ("uf_mend", "uf_shell"):
            unwarn(self.engine, k)


# ====================================================================== the Storm Heart
@boss("Forgemaster Ilvane Ostra")
class ForgemasterIlvane(ForgeBoss):
    """Her sentinels come in two at a time. Every one that's broken she starts to reforge, and the reforging has to be
    broken, or it walks back in at full."""
    OPEN = ("The ghost at the great anvil doesn't look up. \"Another delivery,\" Forgemaster Ilvane Ostra says. \"Put "
            "it with the rest. We'll make something of it.\"")
    PHASE_LINES = ("Ilvane looks up from the anvil at last, and the forge behind her roars.",
                   "Ilvane pours the whole forge out across the floor.")
    MECHS = [M("blow", "Ghost Hammer", every=4, at="tank", turns=2, power=0.9, school="arcane",
               answer="defensive cooldown"),
             M("spread", "Branded", every=4, power=0.035, school="fire", dispel="magic"),
             M("timer", "The Whole Forge", phase=3, after=4, per=8, cap=6),
             M("soak", "Forge-Fire", every=7, turns=2, power=1.5, school="fire")]
    GOLEM, GOLEM_HP, CALL_EVERY = "Forge-Bound Golem", 0.08, 9

    def begin(self):
        self.made = []
        self.wreck = 0
        self._call()

    def _call(self):
        self.made += self.summon(self.GOLEM, 2, role="rebuilt", hp=self.GOLEM_HP, damage=0.6, row="front") or []

    def sig(self):
        held = self.gathered()
        if held and held.get("mech") == "uf_reforge":
            unwarn(self.engine, "uf_reforge")
            self.made += self.summon(self.GOLEM, 1, role="rebuilt", hp=self.GOLEM_HP, damage=0.6, row="front") or []
            self.say("Ilvane brings her hammer down, and the broken sentinel stands up whole.")
            return True
        broken = [g for g in self.made if not g.is_alive()]
        for g in broken:
            self.made.remove(g)
            self.wreck += 1
        if self.wreck and not self.casting():
            self.wreck -= 1
            self.gather("Reforge", window=2, mech="uf_reforge")
            warn(self.engine, "uf_reforge", "Reforge: interrupt it, or the sentinel you broke comes back whole", 2)
            self.say("Ilvane drags the broken sentinel to her anvil and starts to reforge it.")
            return True
        if not self.made and self.every(self.CALL_EVERY, 6):
            self._call()
            self.say("Ilvane calls two more sentinels off the line.")
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "uf_reforge")


@boss("Thrundvar, the Engine That Hungers")
class Thrundvar(ForgeBoss):
    """The Hunger drains whoever has the most to give. From two thirds its conduits feed it every turn they stand; from
    a third it overloads, and the clock runs. Once, at the very end, it won't stop."""
    OPEN = ("The engine wakes. The storm in its heart turns to look at you, and the whole Storm Heart goes quiet, the "
            "way air does before lightning.")
    PHASE_LINES = ("Thrundvar's chains snap, and its conduits drag themselves up off the floor to feed it.",
                   "The crystal round Thrundvar's heart cracks wide open. It's overloading.")
    MECHS = [M("blow", "Storm Arm", every=4, at="tank", turns=2, power=1.0, school="nature",
               answer="defensive cooldown"),
             M("drain", "The Hunger", every=5, first=3, power=0.45),
             M("row", "Discharge", every=5, turns=2, power=0.5, school="nature"),
             M("timer", "Overload", phase=3, after=3, per=10, cap=8),
             M("soak", "It Eats the Light", every=7, turns=2, power=1.7, school="nature")]
    CONDUIT_EVERY, CONDUIT_HP, FEED = 6, 0.05, 0.02
    FLOOR = 0.05

    def begin(self):
        self.held_once = False

    def sig(self):
        conduits = [e for e in self.engine.living_enemies() if e.name == "Storm-Fed Conduit"]
        if conduits:
            self.boss.heal(int(self.boss.max_health * self.FEED * len(conduits)))
            warn(self.engine, "uf_conduits", f"{len(conduits)} conduits feeding it every turn. Kill them")
        else:
            unwarn(self.engine, "uf_conduits")
        if not self.held_once and self.boss.current_health <= self.boss.max_health * self.FLOOR:
            self.held_once = True
            self.boss.heal(int(self.boss.max_health * 0.06))
            self.hit_all(0.35, "nature")
            self.say("Thrundvar won't stop. It pulls the last of the storm into itself and lashes out at everything.")
            return True
        if self.phase >= 2 and self.every(self.CONDUIT_EVERY, 1):
            self.summon("Storm-Fed Conduit", 2, role="conduit", hp=self.CONDUIT_HP, damage=0.5, row="back")
            self.say("Two conduits drag themselves to Thrundvar and start to feed it.")
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "uf_conduits")


# ====================================================================== the trash with a trick
@boss("Kharad Seal-Warden")
class KharadSealWarden(ForgeTrash):
    ELITE = True
    MECHS = [M("reflect", "Rune-Shield", every=6, first=3, turns=2, power=0.12),
             M("blow", "Stone Spear", every=4, at="tank", turns=2, power=0.7, answer="defensive cooldown")]


@boss("Lancer Prime Kaedris")
class LancerPrimeKaedris(ForgeTrash):
    """The copy of their greatest lancer copies the one in front of it: every few turns it takes the tank's own guard
    for itself, half the tank's armour, for three turns."""
    ELITE = True
    MECHS = [M("blow", "Storm Lance", every=4, at="tank", turns=2, power=0.75, school="nature",
               answer="defensive cooldown"),
             M("row", "Sweep of the Lance", every=5, turns=2, power=0.35)]

    def boss_turn(self):
        if self.every(5, 2):
            t = tank_of(self.engine)
            if t is not None:
                arm = int((getattr(t, "armor", 0) or 0) * 0.5)
                self.effect_on(self.boss, "uf_mirror", "Mirrored Guard", 3, kind="buff", stat_mods={"armor": arm})
                self.say(f"Lancer Prime Kaedris copies {t.name}'s stance exactly.")
        return super().boss_turn()


@boss("Forge-Bound Golem")
class ForgeBoundGolem(ForgeTrash):
    ELITE = True
    MECHS = [M("blow", "Anvil Arm", every=4, at="tank", turns=2, power=0.65, answer="defensive cooldown")]


@boss("First House Lancer")
class FirstHouseLancer(ForgeTrash):
    ELITE = True
    MECHS = [M("blow", "Charge of the First House", every=4, first=2, at="back", turns=1, power=0.35,
               school="nature", answer="it's charging the back row")]


@boss("Hunger-Wrought")
class HungerWrought(ForgeTrash):
    ELITE = True
    MECHS = [M("drain", "Starving", every=5, first=3, power=0.3)]


@boss("Bound Choir Singer")
class BoundChoirSinger(ForgeTrash):
    MECHS = [M("cast", "Harmony", every=5, first=3, effect="heal", power=0.12, window=2)]


@boss("Thunderhall Hound")
class ThunderhallHound(ForgeTrash):
    MECHS = [M("blow", "Storm Leap", every=3, first=2, at="healer", turns=1, power=0.3,
               answer="it's going for the healer")]


@boss("Rune-Hewn Sentry")
class RuneHewnSentry(ForgeTrash):
    MECHS = [M("wall", "Set in Stone", every=6, first=4, power=-0.5, turns=2)]


@boss("First House Bombardier")
class BombardierConstruct(ForgeTrash):
    MECHS = [M("row", "Bombing Run", every=4, first=2, turns=1, power=0.25, school="nature")]


@boss("Crystal-Grafted Apprentice")
class CrystalGraftedApprentice(ForgeTrash):
    MECHS = [M("stack", "Crystal Splinter", every=3, at="tank", cap=4, power=0.02, dispel="magic")]


@boss("Living Lightning")
class LivingLightning(ForgeTrash):
    MECHS = [M("spread", "Charged", every=4, power=0.025, school="nature", dispel="magic")]


@boss("Ghost of the First House")
class GhostOfTheFirstHouse(ForgeTrash):
    MECHS = [M("cast", "Sealed In", every=5, first=2, effect="silence", turns=1, window=1)]
