"""
Blackfathom Deeps (24-27): the Twilight's Hammer in the drowned temple. docs/encounter_rollout.md, batch 2.

The rule: things in the water, in Ghamoo-ra's and Gelihast's fights only since the 17 Dec 2026 audit. Every few boss
turns a hydra surfaces behind the party and goes straight for the healer.
The tank taunts it off, or the party kills it before the healer goes down. Blackfathom teaches peeling.
Every heroic (level 60) adds a twist.

  Ghamoo-ra (26)            Aqua Shell: a damage shield, and it tramples harder while the shell holds (break it).
                            Heroic: a Trample telegraphed on the tank (defensive cooldown).
  Lady Sarevess (26)        Forked Lightning: gathered, then forks through three of the party (interrupt it). Heroic:
                            every naga warrior her kit calls wards her (kill them).
  Gelihast (26)             Fishing Net: nets someone out of the fight until the party hurts him enough to cut them free.
                            Heroic: the net comes faster and stings while it holds.
  Lorgus Jett (26)          Lorgus' Venom: a poison on everyone that stacks each time it lands (cure it, or heal through).
                            Heroic: Lightning Shield, weapon hits on him are struck back.
  Old Serra'kis (26)        Thundercrack: a crack through the whole party two turns out (shields, defensives, heal ahead).
                            Heroic: Skull Crack on the tank as well.
  Twilight Lord Kelris (26) Mind Sleep on the healer (a magic dispel wakes them). Heroic: it's gathered first (interrupt
                            it), and Twilight's Curse on two of the party (remove the curse).
  Aku'mai (27, last)        Two light phases: from 60%, Frenzied Rage, much harder hits on the tank (brace); from 25%,
                            Ground Slam on everyone (a race). Heroic: Poison Cloud on everyone every few turns (cure it).
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_offensive, is_spell, tank_of, warn,
                                    unwarn)


@rule("Blackfathom Deeps")
class ThingsInTheWater(BossRule):
    # Ghamoo-ra's and Gelihast's fights only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the
    # fights max? I do want variety"): the two in the water with nothing else asking for a taunt
    ONLY = ("Ghamoo-ra", "Gelihast")
    NORMAL = {"every": 5, "hp": 0.05, "damage": 0.9}
    HEROIC = {"every": 5, "hp": 0.05, "damage": 0.8}
    ATLAS_NAME = 'Things in the Water'
    ATLAS = (
        ('Things in the Water', "In Ghamoo-ra's and Gelihast's fights, every {v:every} boss turns, after a 1-turn warning, a Murloc Hydra heaves out of the water behind the party and goes for the healer.", {'seen': ('hydra heaves',)}),
    )

    def _every(self):
        n = self.v("every")
        if self.heroic and self.boss.name == "Aku'mai":
            n = max(2, n // 2)
        return n

    def boss_turn(self):
        if self.due_next(self._every(), 3):
            warn(self.engine, "hydra", "Something moves in the water behind you", 1)
        if self.every(self._every(), 3):
            got = self.summon("Murloc Hydra", 1, role="hydra", hp=self.v("hp"), damage=self.v("damage"), row="front")
            h = healer_of(self.engine, self.allies()) or self.pick()
            if got and h:
                self.fixate(got[0], h)
                warn(self.engine, "hydra", f"A hydra is after {h.name}: taunt it off or kill it", None, h)
                self.say(f"A hydra heaves out of the water behind the party and goes for {h.name}! Taunt it off, or "
                         f"kill it.")
        return False

    def tick(self, actor):
        if not self.adds("hydra"):
            unwarn(self.engine, "hydra")

    def hint(self, out):
        out["focus"] += self.adds("hydra")


@boss("Ghamoo-ra")
class Ghamoora(Encounter):
    OWNS = ("Aqua Shell", "Trample")
    NORMAL = {"every": 5, "shell": 0.1, "trample": 20, "stomp": 0}
    HEROIC = {"every": 5, "shell": 0.12, "trample": 60, "stomp": 2.2, "stomp_every": 4}
    ATLAS = (
        ('Aqua Shell', 'Every {v:every} turns, pulls up a shell of {hp:shell}. While it holds, {boss} deals {pctp:trample} more damage.'),
        ('Trample', 'Every {v:stomp_every} turns, lowers its head at the tank and tramples them 2 turns later for {dmg:stomp} Physical damage.', {'when': 'stomp'}),
    )

    def _shelled(self):
        e = self.effect(self.boss, "enc_aqua")
        return e is not None and getattr(e, "absorb", 0) > 0

    def boss_turn(self):
        due = self.tele_due("trample")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("stomp")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name} tramples {t.name} for {dealt}!")
            return True
        if self.v("stomp") and not self.telegraphed("trample") and self.every(self.v("stomp_every"), 3):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("trample", t, 2, f"Trample on {t.name}: defensive cooldown")
                self.say(f"{self.boss.name} lowers its head at {t.name}.")
                return True
        if not self._shelled() and self.every(self.v("every"), 2):
            self.effect_on(self.boss, "enc_aqua", "Aqua Shell", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("shell")),
                           stat_mods={"damage_dealt_pct": self.v("trample")})
            warn(self.engine, "aqua", "Aqua Shell: it hits harder until you break it")
            self.say(f"{self.boss.name} pulls up an Aqua Shell. It hits harder until the shell breaks.")
            return True
        return False

    def tick(self, actor):
        if not self._shelled():
            if self.effect(self.boss, "enc_aqua"):
                self._strip(self.boss, "enc_aqua")
                self.say(f"{self.boss.name}'s Aqua Shell bursts.")
            unwarn(self.engine, "aqua")

    def hint(self, out):
        s = self.telegraphed("trample")
        if s:
            out["defend"].append(s["target"])


@boss("Lady Sarevess")
class LadySarevess(Encounter):
    OWNS = ("Forked Lightning", "Tidal Ward")
    NORMAL = {"every": 4, "fork": 0.22, "ward": 0}
    HEROIC = {"every": 4, "fork": 0.45, "ward": -0.25}
    ATLAS = (
        ('Forked Lightning', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:fork} Nature damage to three party members.'),
        ('Tidal Ward', 'Each Naga Warrior alive reduces the damage {boss} takes by {pct:ward}.', {'when': 'ward'}),
    )

    def boss_turn(self):
        if self.gathered():
            pool = self.allies()
            for a in random.sample(pool, min(3, len(pool))):
                self.hit(a, self.set_damage(self.v("fork")), "nature")
            self.say(f"{self.boss.name}'s Forked Lightning tears through three of the party!")
            unwarn(self.engine, "fork")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Forked Lightning", window=2)
            warn(self.engine, "fork", "Forked Lightning: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "fork")
        n = len(self.kit_adds("Naga Warrior")) if self.v("ward") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_tidal", "Tidal Ward", 99,
                           stat_mods={"damage_taken_pct": max(-0.75, n * self.v("ward"))}, kind="buff")
        elif self.effect(self.boss, "enc_tidal"):
            self._strip(self.boss, "enc_tidal")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.v("ward"):
            out["focus"] += self.kit_adds("Naga Warrior")


@boss("Gelihast")
class Gelihast(Encounter):
    OWNS = ("Fishing Net",)
    NORMAL = {"every": 5, "turns": 2, "free": 0.06, "sting": 0}
    HEROIC = {"every": 4, "turns": 3, "free": 0.1, "sting": 0.1}
    ATLAS = (
        ('Fishing Net', 'Every {v:every} turns, nets a party member other than the tank: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage.'),
        ('Stinging Net', 'The net stings while it holds: {dmg:sting} Nature damage every turn.', {'when': 'sting', 'seen': ('Fishing Net',)}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, self.v("turns"), "Netted", "enc_net",
                            dot=self.set_damage(self.v("sting")) if self.v("sting") else 0,
                            free_damage=need, freed=f"The net around {t.name} tears!",
                            on_return=lambda a: unwarn(self.engine, "net"))
                warn(self.engine, "net", f"{t.name} netted: deal {need} damage to cut them free", self.v("turns"), t)
                self.say(f"{self.boss.name} hauls {t.name} up in a Fishing Net! Hurt him ({need}) to cut them free.")
                return True
        return False


@boss("Lorgus Jett")
class LorgusJett(Encounter):
    OWNS = ("Lorgus' Venom", "Lightning Shield")
    NORMAL = {"every": 4, "venom": 0.027, "cap": 4, "shield": 0}
    HEROIC = {"every": 4, "venom": 0.06, "cap": 4, "shield": 0.12}
    ATLAS = (
        ("Lorgus' Venom", 'Every {v:every} turns, sprays the whole party: {dmg:venom} Nature damage every turn per stack, up to {v:cap} stacks. Lasts 6 turns.'),
        ('Lightning Shield', 'Anyone who hits him with a weapon takes {dmg:shield} Nature damage.', {'when': 'shield'}),
    )

    def start(self):
        if self.v("shield"):
            self.effect_on(self.boss, "enc_lshield", "Lightning Shield", 999, kind="buff")

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            for a in self.allies():
                self.stack_on(a, "enc_lvenom", "Lorgus' Venom", self.v("cap"), 6, power=self.v("venom"),
                              school="nature", dispel="poison")
            warn(self.engine, "lvenom", "Lorgus' Venom: cure the poison or heal through it")
            self.say(f"{self.boss.name} sprays Lorgus' Venom across the whole party.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.v("shield") and ok and is_offensive(ability) and not is_spell(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            self.hit(actor, self.set_damage(self.v("shield")), "nature")

    def tick(self, actor):
        if not any(self.effect(a, "enc_lvenom") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "lvenom")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_lvenom")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "poison"))


@boss("Old Serra'kis")
class OldSerrakis(Encounter):
    OWNS = ("Thundercrack", "Skull Crack")
    NORMAL = {"every": 4, "crack": 0.364, "skull": 0}
    HEROIC = {"every": 4, "crack": 0.8, "skull": 2.0}
    ATLAS = (
        ('Thundercrack', 'Every {v:every} turns, after a 2-turn warning, deals {dmg:crack} Physical damage to every party member.'),
        ('Skull Crack', 'Each Thundercrack also cracks one party member across the skull for {dmg:skull} Physical damage.', {'when': 'skull', 'seen': ('across the skull',)}),
    )

    def boss_turn(self):
        due = self.tele_due("crack")
        if due:
            self.hit_all(self.v("crack"), braced_halves=True)
            self.say(f"{self.boss.name}'s Thundercrack shakes the whole party!")
            t = tank_of(self.engine)
            if self.v("skull") and t:
                self.hit(t, self.set_damage(self.v("skull")) // (2 if braced(t) else 1))
                self.say(f"...and it cracks {t.name} across the skull.")
            return True
        if not self.telegraphed("crack") and self.every(self.v("every"), 2):
            self.telegraph("crack", None, 2, "Thundercrack on everyone: shields, defensives, heal ahead")
            self.say(f"{self.boss.name} rears back, claws raised.")
        return False

    def hint(self, out):
        if self.telegraphed("crack"):
            out["defend"] += self.allies()


@boss("Twilight Lord Kelris")
class TwilightLordKelris(Encounter):
    OWNS = ("Mind Sleep", "Twilight's Curse")
    # on normal the sleep lands without a cast (the 17 Dec 2026 audit): Sarevess already asks for the interrupt, so
    # Kelris's normal answer is the magic dispel; heroic gathers it first
    NORMAL = {"every": 4, "sleep": 2, "curse": 0, "cast": False}
    HEROIC = {"every": 4, "sleep": 3, "curse": 0.08, "curse_every": 5, "cast": True}
    ATLAS = (
        ('Mind Sleep', 'Every {v:every} turns, puts the healer to sleep. Magic: asleep for {turns:sleep}.', {'seen': ('Mind Sleep',)}),
        ("Twilight's Curse", 'Curse. Every {v:curse_every} turns, curses two party members for {dmg:curse} Shadow damage every turn for 5 turns.', {'when': 'curse'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                self.effect_on(t, "enc_mind_sleep", "Mind Sleep", self.v("sleep"), is_stun=True, dispel="magic")
                warn(self.engine, "msleep", f"{t.name} in Mind Sleep: a magic dispel wakes them", self.v("sleep"), t)
                self.say(f"Mind Sleep takes {t.name}.")
            return True
        if self.v("curse") and self.every(self.v("curse_every"), 4):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                self.effect_on(t, "enc_twi_curse", "Twilight's Curse", 5, kind="dot",
                               potency=self.set_damage(self.v("curse")), school="shadow", dispel="curse")
            self.say(f"{self.boss.name} lays Twilight's Curse on two of you.")
            return True
        if not self.v("cast") and self.every(self.v("every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_mind_sleep", "Mind Sleep", self.v("sleep"), is_stun=True, dispel="magic")
                warn(self.engine, "msleep", f"{t.name} in Mind Sleep: a magic dispel wakes them", self.v("sleep"), t)
                self.say(f"{self.boss.name} reaches into {t.name}'s mind. Mind Sleep takes them.")
                return True
        if self.v("cast") and not self.casting() and self.every(self.v("every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.gather("Mind Sleep", window=2, who=t)
                warn(self.engine, "msleep", f"Mind Sleep at {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not self.casting() and not any(self.effect(a, "enc_mind_sleep") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "msleep")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_mind_sleep"):
                out["dispel"].append((a, "magic"))
            if self.effect(a, "enc_twi_curse"):
                out["dispel"].append((a, "curse"))


@boss("Aku'mai")
class Akumai(Encounter):
    OWNS = ("Poison Cloud", "Frenzied Rage", "Ground Slam")
    # the Poison Cloud only on heroic (the 17 Dec 2026 audit): Lorgus already asks for the poison cure, so the normal
    # fight is the two light phases, the rage (brace) and the slams (a race)
    NORMAL = {"cloud_every": 4, "cloud": 0, "rage": 30, "slam": 0.218, "slam_every": 3}
    HEROIC = {"cloud_every": 4, "cloud": 0.1, "rage": 70, "slam": 0.3, "slam_every": 3}
    ATLAS = (
        ('Poison Cloud', 'Poison. Every {v:cloud_every} turns, breathes over the party: {dmg:cloud} Nature damage every turn for 4 turns.', {'when': 'cloud'}),
        ('Frenzied Rage', 'At 60% health: deals {pctp:rage} more damage for the rest of the fight.'),
        ('Ground Slam', 'Below 25% health, every {v:slam_every} turns: deals {dmg:slam} Physical damage to every party member.'),
    )

    def boss_turn(self):
        if self.crossed(0.6, "rage"):
            self.phase = 2
            self.effect_on(self.boss, "enc_frenzied", "Frenzied Rage", 99,
                           stat_mods={"damage_dealt_pct": self.v("rage")}, kind="buff")
            warn(self.engine, "frenzied", "Frenzied Rage: the tank braces", None, tank_of(self.engine))
            self.say(f"{self.boss.name} thrashes into a Frenzied Rage!")
        if self.crossed(0.25, "slam"):
            self.phase = 3
            self.say(f"{self.boss.name} starts slamming the temple floor.")
        if self.phase == 3 and self.every(self.v("slam_every"), 1):
            self.hit_all(self.v("slam"))
            self.say("Ground Slam: the whole party is thrown off its feet.")
            return True
        if self.v("cloud") and self.every(self.v("cloud_every"), 2):
            for a in self.allies():
                self.effect_on(a, "enc_akumai_cloud", "Poison Cloud", 4, kind="dot",
                               potency=self.set_damage(self.v("cloud")), school="nature", dispel="poison")
            warn(self.engine, "cloud", "Poison Cloud: cure the poison or heal through it")
            self.say(f"{self.boss.name} breathes a Poison Cloud over the party.")
            return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_akumai_cloud") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "cloud")

    def hint(self, out):
        if self.phase >= 2:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
        for a in self.allies():
            if self.effect(a, "enc_akumai_cloud"):
                out["dispel"].append((a, "poison"))
