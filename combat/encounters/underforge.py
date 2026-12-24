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

The raid's elites can't be stunned (combat/encounters/raid.RaidTrash). Lines say what happens, plainly.
"""
import random

from combat.encounters import boss
from combat.encounters.base import is_offensive, tank_of, warn, unwarn
from combat.encounters.patterns import M, Patterned
from combat.encounters.raid import RaidBoss, RaidTrash

ISSELT, BRANNOC = "Isselt the Grafted", "Brannoc the Grafted"


class ForgeBoss(RaidBoss):
    """The Underforge's bosses."""


class ForgeTrash(RaidTrash):
    RAID = "underforge"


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
    SHORT = {"name": "The Two Seals", "turns": 4, "guard": 0.8, "reward": 0.3, "open": "The Gate Is Open",
             "job": "break the Steel Seal with weapons and the Spell Seal with spells"}
    SEAL_HP, WRONG, SLAM = 0.045, 0.5, 0.35
    NORMAL = {"seal_hp": SEAL_HP, "slam": SLAM}
    ATLAS = (("The Two Seals", "At 66% and 33% health, for up to 4 turns, he does nothing and takes 80% less damage "
                               "while two seals with {hp:seal_hp} health hold the gate. The Steel Seal takes 50% less "
                               "damage from spells, and the Spell Seal takes 50% less from physical attacks. Break "
                               "both and he takes 30% more damage for 2 turns. Each seal left at the end deals "
                               "{dmg:slam} Nature damage to everyone."),)

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        for name, stat in (("The Steel Seal", "magic_damage_taken_pct"), ("The Spell Seal", "physical_damage_taken_pct")):
            for m in self.summon(name, 1, role="short", hp=self.SEAL_HP, damage=0.0, row="front"):
                self.effect_on(m, "uf_seal", "Sealed", 99, kind="buff", stat_mods={stat: -self.WRONG})

    def short_won(self):
        self.say("Both seals are in pieces, and Skarnvald looks at the open gate as if he's never seen it before.")

    def short_failed(self):
        left = len(self.adds("short"))
        self.clear_adds()
        self.hit_all(self.SLAM * left, "nature", braced_halves=True)
        self.say("The Two Seals hold, and the gate slams with everyone in front of it.")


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
    SHORT = {"name": "Drown Him Out", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Lost the Tune",
             "job": "hit the great drum, and every hit counts the same whoever lands it"}
    BEATS, VERSE = 9, 0.6
    NORMAL = {"per": PER_SINGER, "singer_hp": SINGER_HP, "beats": BEATS, "verse": VERSE}
    ATLAS = (("The Bound Choir", "Three singers with {hp:singer_hp} health each. He takes {v:per}% less damage for each "
                                 "one singing. Below 66% health he calls three more once the last of them is dead."),
             ("Drown Him Out", "At 66% and 33% health, for up to 3 turns, he sings and does nothing else, and takes 80% "
                               "less damage. Attacks from anyone on the great drum count as one beat each, whatever "
                               "they hit for. Land {v:beats} beats and he takes 30% more damage for 2 turns. If the "
                               "song ends first, everyone takes {dmg:verse} Nature damage."))

    def begin(self):
        self.beats = 0
        self._call()

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.beats = 0
        for m in self.summon("The Great Drum", 1, role="short", hp=5.0, damage=0.0, row="front"):
            self._count(m)

    def _count(self, drum):
        self.effect_on(drum, "uf_beats", f"{self.beats} of {self.BEATS} beats", 99, kind="buff")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and getattr(target, "_enc_role", None) == "short" and is_offensive(ability):
            self.beats += 1
            self._count(target)

    def short_done(self):
        return self.beats >= self.BEATS

    def short_won(self):
        self.clear_adds_of("short")
        self.say("The drum's louder than he is. Vey'thrar loses his place in a song he's sung for a thousand years.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.VERSE, "nature", braced_halves=True)
        self.say("Vey'thrar finishes the verse, and it goes through everyone in the hall.")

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
             M("row", "Hammerfall", every=(3, 3), first=2, turns=1, power=0.3, school="fire"),
             M("stack", "Molten Spatter", every=4, first=3, at="other", cap=4, power=0.03, school="fire",
               dispel="magic"),
             M("ramp", "Overdriven", phase=3, per=8, cap=6),
             M("soak", "Both Hammers", every=7, turns=2, power=1.5)]
    SHORT = {"name": "Both Doors Open", "turns": 3, "guard": -0.5, "reward": 0.0,
             "job": "it takes 50% more damage, and every attack on it burns whoever made it"}
    SCALD = 0.09
    NORMAL = {"scald": SCALD}
    ATLAS = (("Both Doors Open", "At 66% and 33% health, its furnace doors stand open for 3 turns. It does nothing and "
                                 "takes 50% more damage. Every attack on it deals {dmg:scald} Fire damage to the "
                                 "attacker."),)

    def on_phase(self, phase):
        self.start_short()

    def short_done(self):
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and target is self.boss and is_offensive(ability) and actor in self.allies():
            self.hit(actor, self.set_damage(self.SCALD), "fire")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:                   # anyone nearly burned up leaves it alone
            out.setdefault("hold_for", []).extend(a for a in self.allies() if a.current_health < a.health * 0.35)

    def short_failed(self):
        self.say("Both doors clang shut, and the Sentinel picks its hammers up again.")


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
    LAYERS, SHATTER, SHARDS = 4, 1.4, 0.7
    SHORT = {"name": "Poured Into Shape", "turns": 4, "guard": 0.5, "reward": 0.3, "open": "Empty Mould",
             "job": "heal the casts off everyone before they set"}
    CAST, SETS = 0.08, 1.2
    NORMAL = {"layers": LAYERS, "shatter": SHATTER, "shards": SHARDS, "cast": CAST, "sets": SETS}
    ATLAS = (("Hardening", "Magic. Every 2 turns, whoever it's fighting gains a layer that slows them by 4%. At "
                           "{v:layers} layers they take {dmg:shatter} Fire damage, everyone else takes {dmg:shards}, "
                           "and the layers start again."),
             ("Poured Into Shape", "At 66% and 33% health, for up to 4 turns, it does nothing and takes 50% less damage "
                                   "while everyone is coated in a cast. Healing worth {pct:cast} of someone's health "
                                   "breaks their cast. Break them all and it takes 30% more damage for 2 turns. Anyone "
                                   "still coated at the end takes {dmg:sets} Fire damage."))

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        for a in self.allies():
            e = self.effect_on(a, "uf_cast", "Poured Into Shape", 99)
            if e is not None:
                e.heal_absorb = max(1, int(a.health * self.CAST))

    def _coated(self):
        out = []
        for a in self.allies():
            e = self.effect(a, "uf_cast")
            if e is not None and getattr(e, "heal_absorb", 0) > 0:
                out.append(a)
            elif e is not None:
                self._strip(a, "uf_cast")
        return out

    def short_done(self):
        return not self._coated()

    def short_won(self):
        self.say("The last cast cracks and falls off, and there's nothing of Calyx left in the crucible to pour.")

    def short_failed(self):
        for a in self._coated():
            self._strip(a, "uf_cast")
            dealt = self.hit(a, self.set_damage(self.SETS), "fire")
            self.say(f"The cast sets on {a.name}, and breaks with them inside it ({dealt}).")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            out.setdefault("mend", []).extend(self._coated())
        t = tank_of(self.engine)
        e = self.effect(t, "uf_hardening") if t is not None else None
        if e is not None and getattr(e, "_layers", 0) >= self.LAYERS - 1:
            out["dispel"].append((t, "magic"))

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
            self.hit_all(self.SHARDS, "fire", braced_halves=True, pool=[c for c in self.allies() if c is not t])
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
    PHASES = (0.66, 0.33)               # three of them at once is the trick: no short phase here
    SMITH_HP = 0.3
    MEND_EVERY, MEND = 4, 0.06
    SHELL_EVERY = 6
    SHARE = 25                      # damage up for the ones left, each time one of them dies
    NORMAL = {"smith_hp": SMITH_HP, "mend_every": MEND_EVERY, "mend": MEND, "shell_every": SHELL_EVERY, "share": SHARE}
    ATLAS = (("The Grafted", "Isselt and Brannoc fight beside him with {hp:smith_hp} health each. Each time one of the "
                             "three dies, the others deal {v:share}% more damage."),
             ("Isselt's Mend", "While Isselt lives, casts every {v:mend_every} turns. If it isn't interrupted, all "
                               "three heal for {pct:mend} of their health."),
             ("Brannoc's Shell", "While Brannoc lives, every {v:shell_every} turns Corvane takes 50% less damage for 2 "
                                 "turns."))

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
    GOLEM, GOLEM_HP, CALL_EVERY = "Forge-Bound Golem", 0.05, 9
    SHORT = {"name": "Three Blows", "turns": 6, "guard": 0.3, "reward": 0.3, "open": "Dropped the Hammer",
             "job": "stop each blow with an interrupt or a stun"}
    BLOW, BLOWS, NEED = 0.45, 3, 2
    NORMAL = {"golem_hp": GOLEM_HP, "blow": BLOW, "blows": BLOWS, "need": NEED}
    ATLAS = (("Reforge", "When a Forge-Bound Golem with {hp:golem_hp} health is broken, casts for 2 turns. If it isn't "
                         "interrupted, the golem comes back at full health."),
             ("Three Blows", "At 66% and 33% health, takes 30% less damage and raises her hammer {v:blows} times, one "
                             "blow every 2 turns. Each blow that isn't interrupted deals {dmg:blow} Arcane damage to "
                             "everyone. Stop {v:need} of them and she takes 30% more damage for 2 turns."))

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.landed = 0
        self.blows = 0
        unwarn(self.engine, "uf_reforge")
        self._raise()

    def _raise(self):
        self.blows += 1
        self.gather("Three Blows", window=1, mech="uf_blow")

    def short_done(self):
        return False

    def short_turn(self):
        if self.gathered():
            self.landed += 1
            self.hit_all(self.BLOW, "arcane", braced_halves=True)
            self.say("Ilvane's hammer comes down, and the floor jumps under everyone.")
            self.short = max(self.short, 1)
        if self.casting():
            return
        if self.blows < self.BLOWS:
            self._raise()
        elif self.landed <= self.BLOWS - self.NEED:
            self._end_short(True)
        else:
            self.short = 1

    def short_won(self):
        self.say("Ilvane looks at her empty hand, and then at the hammer on the floor.")

    def short_failed(self):
        self.boss._windup = None
        self.say("Ilvane nods at the anvil. \"Better,\" she says.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("rebuilt")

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
             M("drain", "The Hunger", every=5, first=3, power=0.55),
             M("row", "Discharge", every=5, turns=2, power=0.5, school="nature"),
             M("timer", "Overload", phase=3, after=3, per=10, cap=8),
             M("soak", "It Eats the Light", every=7, turns=2, power=1.7, school="nature")]
    CONDUIT_EVERY, CONDUIT_HP, FEED = 7, 0.03, 0.01
    SHORT = {"name": "The Hunger Opens", "turns": 3, "guard": 0.0, "reward": 0.3, "open": "Starving",
             "job": "hurt it faster than it can feed"}
    NEED, GULP, FED = 0.10, 0.18, 25
    NORMAL = {"conduit_every": CONDUIT_EVERY, "conduit_hp": CONDUIT_HP, "feed": FEED, "need": NEED, "gulp": GULP,
              "fed": FED}
    ATLAS = (("Storm-Fed Conduit", "Below 66% health, calls 2 conduits with {hp:conduit_hp} health every "
                                   "{v:conduit_every} turns. Each one alive heals it for {pct:feed} of its health every "
                                   "turn."),
             ("The Hunger Opens", "At 66% and 33% health, does nothing for 3 turns but feed, and everyone takes "
                                  "{dmg:gulp} Nature damage each turn. Deal {hp:need} damage to it in that time and it "
                                  "takes 30% more damage for 2 turns. If you don't, it deals {v:fed}% more damage for "
                                  "the rest of the fight."),
             ("One Last Pull", "The first time it falls to 5% health, heals for 6% and deals {dmg:0.35} Nature damage "
                               "to everyone."))

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.from_health = self.boss.current_health

    def short_done(self):
        return self.from_health - self.boss.current_health >= self.boss.max_health * self.NEED

    def short_turn(self):
        self.hit_all(self.GULP, "nature")
        self.say("Thrundvar opens up, and the light goes out of everything near it.")

    def short_won(self):
        self.say("It can't feed fast enough. The storm in Thrundvar's heart gutters.")

    def short_failed(self):
        self.fed = getattr(self, "fed", 0) + 1
        self.effect_on(self.boss, "uf_fed", f"Fed x{self.fed}", 999, kind="buff",
                       stat_mods={"damage_dealt_pct": self.FED * self.fed})
        self.say("Thrundvar closes over everything it's eaten, and it's bigger.")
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
            self.say("One Last Pull: Thrundvar won't stop. It pulls the last of the storm into itself and lashes out at everything.")
            return True
        if self.phase >= 2 and self.every(self.CONDUIT_EVERY, 1):
            self.summon("Storm-Fed Conduit", 2, role="conduit", hp=self.CONDUIT_HP, damage=0.5, row="back")
            self.say("Two conduits drag themselves to Thrundvar and start to feed it.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        if self.short is None:
            out["focus"] += self.adds("conduit")

    def end(self, victory):
        unwarn(self.engine, "uf_conduits")


# ====================================================================== the trash with a trick
@boss("Kharad Seal-Warden")
class KharadSealWarden(ForgeTrash):
    ELITE = True
    MECHS = [M("reflect", "Rune-Shield", every=6, first=3, turns=2, power=0.12),
             M("blow", "Stone Spear", every=4, at="tank", turns=2, power=0.7, answer="defensive cooldown")]


@boss("Lancer Prime Kaedris")
class LancerPrimeKaedris(ForgeBoss):
    """The copy of their greatest lancer copies the one in front of it: every few turns it takes the tank's own guard
    for itself, half the tank's armour, for three turns."""
    PHASES = ()
    ATLAS = (("Mirrored Guard", "Every 5 turns, gains armor worth half the tank's own for 3 turns."),)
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
