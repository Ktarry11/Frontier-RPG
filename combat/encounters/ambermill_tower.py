"""
Ambermill Tower (21-23): the Forsaken-held mage tower. docs/encounter_rollout.md, batch 1.

The rule: unstable magic, in Magister Hawren's fight only since the 17 Dec 2026 audit. Every few boss turns the tower's wards charge someone with Arcane Overload: two turns later it
bursts on everyone in their row, unless a magic dispel takes it off first. Ambermill teaches dispelling on a clock.
Phases (Kyle, 29 Nov 2026): a 20-25 last boss gets two light ones at most. Every heroic (level 60) adds a twist.

  Magister Hawren (22)     Spell Rupture: for two turns, anyone who casts a spell at him is silenced and burned (casters
                           hold, weapons carry on). Heroic: Mana Shield, a damage shield while the rupture is up.
  Apothecary Helbrim (23)  Elixir of Fury: drinks and hits much harder for three turns, announced (the tank braces).
                           Heroic: Rot Flask on everyone as he drinks (cure the poison or heal through).
  Archmage Atiesh (23,     Two light phases: Banishing Pulse, gathered on someone, banished out of the fight for two
  last)                    turns if it lands (interrupt it); from 40%, Void Collapse on everyone every few turns.
                           Heroic: from 40% the pulse banishes two.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, is_offensive, is_spell, tank_of, warn, unwarn)


@rule("Ambermill Tower")
class UnstableMagic(BossRule):
    # Magister Hawren's fight only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights
    # max? I do want variety"): the first fight, where the lesson belongs
    ONLY = ("Magister Hawren",)
    NORMAL = {"every": 6, "fuse": 2, "burst": 0.15}
    HEROIC = {"every": 5, "fuse": 2, "burst": 0.3}
    ATLAS_NAME = 'Unstable Magic'
    ATLAS = (
        ('Arcane Overload', "Magic. In Magister Hawren's fight, every {v:every} boss turns, the tower's wards charge a party member. {turns:fuse} later it bursts across their row for {dmg:burst} Arcane damage."),
    )

    def boss_turn(self):
        due = self.tele_due("overload")
        if due:
            t = due["target"]
            if t.is_alive() and self.effect(t, "enc_overload"):
                from combat import rows
                row = rows.row_of(t)
                for a in [a for a in self.allies() if rows.row_of(a) == row]:
                    self.hit(a, self.set_damage(self.v("burst")), "arcane")
                self._strip(t, "enc_overload")
                self.say(f"The Arcane Overload in {t.name} bursts across the whole {row} row!")
        elif self.every(self.v("every"), 3) and not self.telegraphed("overload"):
            t = self.pick()
            if t:
                self.effect_on(t, "enc_overload", "Arcane Overload", self.v("fuse") + 2, dispel="magic")
                self.telegraph("overload", t, self.v("fuse"), f"Arcane Overload on {t.name}: dispel the magic")
                self.say(f"The tower's wards flare and charge {t.name} with Arcane Overload. Dispel it before it "
                         f"bursts on their row.")
        return False

    def tick(self, actor):
        t = self.telegraphed("overload")
        if t and not self.effect(t["target"], "enc_overload"):
            self.tele_cancel("overload", f"The Arcane Overload is drawn off {t['target'].name} harmlessly.")

    def hint(self, out):
        t = self.telegraphed("overload")
        if t:
            out["dispel"].append((t["target"], "magic"))


@boss("Magister Hawren")
class MagisterHawren(Encounter):
    OWNS = ('Spell Rupture', 'Mana Shield')
    NORMAL = {"every": 5, "turns": 2, "burn": 0.15, "silence": 2, "shield": 0}
    HEROIC = {"every": 4, "turns": 2, "burn": 0.25, "silence": 2, "shield": 0.08, "kit_damage": 0.75}
    ATLAS = (
        ('Spell Rupture', 'Every {v:every} turns, weaves a Spell Rupture for {turns:turns}: anyone who casts a spell at him takes {dmg:burn} Arcane damage and is silenced for {turns:silence}.'),
        ('Mana Shield', 'While the rupture is up, a shield of {hp:shield} covers him.', {'when': 'shield', 'seen': ('Spell Rupture',)}),
    )

    def start(self):
        self.rupture = 0

    def boss_turn(self):
        if self.rupture:
            self.rupture -= 1
            if not self.rupture:
                self._strip(self.boss, "enc_rupture")
                unwarn(self.engine, "rupture")
            else:
                warn(self.engine, "rupture", "Spell Rupture: casters hold, weapons only", self.rupture)
            return False
        if self.every(self.v("every"), 3):
            self.rupture = self.v("turns")
            self.effect_on(self.boss, "enc_rupture", "Spell Rupture", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("shield")))
            warn(self.engine, "rupture", "Spell Rupture: casters hold, weapons only", self.rupture)
            self.say(f"{self.boss.name} weaves a Spell Rupture: cast at him now and the spell tears back through "
                     f"you.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.rupture and ok and is_offensive(ability) and is_spell(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            dealt = self.hit(actor, self.set_damage(self.v("burn")), "arcane")
            self.effect_on(actor, "enc_ruptured", "Ruptured", self.v("silence"), stat_mods={"silenced": 1})
            self.say(f"The Spell Rupture tears back through {actor.name} ({dealt}): silenced!")

    def hint(self, out):
        if self.rupture:
            out["hold"] = "spells"


@boss("Apothecary Helbrim")
class ApothecaryHelbrim(Encounter):
    OWNS = ('Elixir of Fury', 'Rot Flask')
    NORMAL = {"every": 6, "turns": 3, "fury": 40, "rot": 0}
    HEROIC = {"every": 5, "turns": 3, "fury": 130, "rot": 0.05}
    ATLAS = (
        ('Elixir of Fury', 'Every {v:every} turns, drinks an Elixir of Fury: deals {pctp:fury} more damage for {turns:turns}.'),
        ('Rot Flask', 'Poison. Each elixir also splashes the party: {dmg:rot} Nature damage every turn for 4 turns.', {'when': 'rot'}),
    )

    def start(self):
        self.fury = 0

    def boss_turn(self):
        if self.fury:
            self.fury -= 1
            if not self.fury:
                self._strip(self.boss, "enc_fury")
                unwarn(self.engine, "fury")
            else:
                warn(self.engine, "fury", "Elixir of Fury: the tank braces", self.fury, tank_of(self.engine))
            return False
        if self.every(self.v("every"), 3):
            self.fury = self.v("turns")
            self.effect_on(self.boss, "enc_fury", "Elixir of Fury", 99, stat_mods={"damage_dealt_pct": self.v("fury")},
                           kind="buff")
            warn(self.engine, "fury", "Elixir of Fury: the tank braces", self.fury, tank_of(self.engine))
            if self.v("rot"):
                for a in self.allies():
                    self.effect_on(a, "enc_rot_flask", "Rot Flask", 4, kind="dot",
                                   potency=self.set_damage(self.v("rot")), school="nature", dispel="poison")
            self.say(f"{self.boss.name} knocks back an Elixir of Fury!"
                     f"{' The empty Rot Flask shatters over the party.' if self.v('rot') else ''}")
            return True
        return False

    def hint(self, out):
        if self.fury:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
        for a in self.allies():
            if self.effect(a, "enc_rot_flask"):
                out["dispel"].append((a, "poison"))


@boss("Archmage Atiesh")
class ArchmageAtiesh(Encounter):
    OWNS = ('Banishing Pulse', 'Void Collapse')
    NORMAL = {"every": 5, "banish": 2, "late_targets": 1, "collapse": 0.12, "collapse_every": 3}
    HEROIC = {"every": 4, "banish": 3, "late_targets": 2, "collapse": 0.5, "collapse_every": 3}
    ATLAS = (
        ('Banishing Pulse', 'Every {v:every} turns, a 2-turn cast at a party member. Throws them out of the fight for {turns:banish}. Below 40% health it reaches {v:late_targets} at once.'),
        ('Void Collapse', 'At 40% health he tears the orrery open. From then on, every {v:collapse_every} turns: deals {dmg:collapse} Shadow damage to every party member.'),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for t in held.get("who") or []:
                if t.is_alive() and t in self.allies():
                    self.remove(t, self.v("banish"), "Banished", "enc_banished",
                                on_return=lambda a: unwarn(self.engine, "banish"))
                    self.say(f"The Banishing Pulse throws {t.name} out of the fight for {self.v('banish')} turns.")
            return True
        if self.crossed(0.4, "collapse"):
            self.phase = 2
            self.say(f"{self.boss.name} tears the orrery open, and the void starts to fall in.")
        if self.phase == 2 and self.every(self.v("collapse_every"), 1):
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("collapse")), "shadow")
            self.say("Void Collapse crushes in on the whole party.")
        if not self.casting() and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            pool = [a for a in self.allies() if a is not tank]
            n = self.v("late_targets") if self.phase == 2 else 1
            who = random.sample(pool, min(n, len(pool))) if pool else []
            if who:
                self.gather("Banishing Pulse", window=2, who=who)
                warn(self.engine, "banish", f"Banishing Pulse at {', '.join(a.name for a in who)}: interrupt it", 2,
                     who[0])
                return True
        return False

    def tick(self, actor):
        if not self.casting() and not self.removed:
            unwarn(self.engine, "banish")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
