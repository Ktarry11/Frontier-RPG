"""
Sunken Grotto of the Deep (7-12): the first dungeon most players see. docs/encounter_rollout.md, batch 1.

The rule: the tide. In Captain Blackwake's fight, in the flooded wreck, every few boss turns the tide comes in and the
drowned crew hit harder while it's high. It used to run in all three fights; audited 17 Dec 2026 (Kyle: "for teaching
maybe about 25-30% of the fights max? I do want variety"), and tools/audit_dungeon_bosses.py holds the kits.
Under level 20 a normal boss gets one mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist.

  Old Ironshell            Shell Up: withdraws into its shell and shrugs off most damage for two turns. Heroic: comes out
                        with a Pincer Crush on the tank (a defensive timed to the shell dropping).
  Captain Silas Blackwake Black Spot: marks someone, then cuts them down two turns later. A shield or a defensive cooldown
                        blunts it. Heroic: an unblunted spot passes to someone new, and at half health he calls his crew.
  Ves'thalla the Shrinekeeper  Coralspeaker: calls a naga who heals her every turn while it lives (kill it). Heroic, from
                        half health: Shrine Curse, a gathered curse on the whole party (interrupt it).
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, Encounter, braced, tank_of, warn, unwarn


@rule("Sunken Grotto of the Deep")
class TheTide(BossRule):
    ONLY = ("Captain Silas Blackwake",)
    NORMAL = {"every": 6, "high": 2, "surge": 15}
    HEROIC = {"every": 4, "high": 2, "surge": 25}
    ATLAS_NAME = 'The Tide'
    ATLAS = (
        ('The Tide', "In Captain Blackwake's wreck, every {v:every} boss turns the tide comes in for {turns:high}, after a 1-turn warning: the drowned deal {pctp:surge} more damage while it's high."),
    )

    def start(self):
        self.high = 0

    def boss_turn(self):
        if self.high:
            self.high -= 1
            if not self.high:
                for e in self.engine.enemies:
                    self._strip(e, "enc_tide")
                unwarn(self.engine, "tide")
                self.say("The tide drains back out of the grotto.")
            else:
                warn(self.engine, "tide", "High tide: they hit harder", self.high)
        elif self.due_next(self.v("every")):
            warn(self.engine, "tide", "The tide is rising", 1)
        if self.every(self.v("every")):
            self.high = self.v("high")
            for e in self.engine.living_enemies():
                self.effect_on(e, "enc_tide", "High Tide", self.high + 1,
                               stat_mods={"damage_dealt_pct": self.v("surge")}, kind="buff")
            warn(self.engine, "tide", "High tide: they hit harder", self.high)
            self.say("Seawater pours in through the cracks. At high tide the grotto's drowned things hit harder.")
        return False


@boss("Old Ironshell")
class GiantCrab(Encounter):
    OWNS = ('Shell Harden',)
    NORMAL = {"every": 5, "turns": 2, "shell": -0.75, "crush": 0}
    HEROIC = {"every": 4, "turns": 2, "shell": -0.75, "crush": 3.6}
    ATLAS = (
        ('Shell Harden', 'Every {v:every} turns, pulls into its shell for {turns:turns}: takes {pct:shell} less damage.', {'seen': ('Shell Up',)}),
        ('Pincer Crush', 'Bursts out of its shell with a crush on the tank for {dmg:crush} Physical damage.', {'when': 'crush', 'seen': ('Pincer Crush',)}),
    )

    def start(self):
        self.shell = 0

    def boss_turn(self):
        if self.shell:
            self.shell -= 1
            if not self.shell:
                self._strip(self.boss, "enc_shell")
                unwarn(self.engine, "shell")
                tank = tank_of(self.engine) or self.pick()
                if self.v("crush") and tank:
                    amt = self.set_damage(self.v("crush")) // (2 if braced(tank) else 1)
                    dealt = self.hit(tank, amt)
                    self.say(f"{self.boss.name} bursts out of its shell with a Pincer Crush on {tank.name} for {dealt}"
                             f"{' (braced for it)' if braced(tank) else ''}!")
                    return True
                self.say(f"{self.boss.name} pokes back out of its shell.")
            else:
                warn(self.engine, "shell", "Shelled: it shrugs off most damage", self.shell)
            return False
        if self.every(self.v("every"), 3):
            self.shell = self.v("turns")
            self.effect_on(self.boss, "enc_shell", "Shell Up", 99, stat_mods={"damage_taken_pct": self.v("shell")},
                           kind="buff")
            text = "Shelled: it shrugs off most damage"
            if self.v("crush"):
                text = "Shelled: brace the tank for the Pincer Crush"
            warn(self.engine, "shell", text, self.shell, tank_of(self.engine) if self.v("crush") else None)
            self.say(f"{self.boss.name} pulls into its shell. Hitting it now is a waste; heal up and get ready.")
            return True
        return False

    def hint(self, out):
        if self.shell:
            out["hold"] = "attack"
            # from the moment it shells up, not the last turn: a tank's turns come slower than the boss's, and a
            # one-turn window was usually over before the tank could act (17 Dec 2026 audit)
            if self.v("crush"):
                t = tank_of(self.engine)
                if t:
                    out["defend"].append(t)


@boss("Captain Silas Blackwake")
class UndeadPirateCaptain(Encounter):
    DANGERS = ("big hit",)
    OWNS = ('Cursed Blade',)
    NORMAL = {"every": 5, "fuse": 2, "cut": 0.3, "passes": False}
    HEROIC = {"every": 3, "fuse": 2, "cut": 3.2, "passes": True, "kit_damage": 0.8}
    ATLAS = (
        ('Black Spot', 'Every {v:every} turns, marks a party member with the Black Spot and cuts them down {turns:fuse} later for {dmg:cut} Physical damage.'),
        ('All Hands', 'At 50% health, two Drowned Deckhands climb out of the water to join the fight. An unanswered Black Spot passes to someone new.', {'when': 'passes', 'seen': ('All hands',)}),
    )

    def boss_turn(self):
        due = self.tele_due("spot")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                blunted = braced(t)
                dealt = self.hit(t, self.set_damage(self.v("cut")) // (2 if blunted else 1))
                self.say(f"{self.boss.name} cuts down the Black Spot on {t.name} for {dealt}"
                         f"{', but they were ready for it' if blunted else ''}!")
                if self.v("passes") and not blunted:
                    self._spot(exclude=(t,))
                return True
        if self.heroic and self.crossed(0.5, "crew"):
            self.summon("Drowned Deckhand", 2, role="crew", hp=0.06, damage=0.5)
            self.say(f"\"All hands!\" {self.boss.name}'s drowned crew climb out of the water.")
        if not self.telegraphed("spot") and self.every(self.v("every"), 2):
            self._spot()
            return True
        return False

    def _spot(self, exclude=()):
        tank = tank_of(self.engine)
        t = self.pick(exclude=tuple(exclude) + ((tank,) if tank else ()))
        if t:
            self.telegraph("spot", t, self.v("fuse"), f"Black Spot on {t.name}: shield them or use a defensive")
            self.say(f"{self.boss.name} presses the Black Spot into {t.name}'s hand. In {self.v('fuse')} turns he comes "
                     f"for them.")

    def hint(self, out):
        s = self.telegraphed("spot")
        if s:
            out["defend"].append(s["target"])
        out["focus"] += self.adds("crew")


@boss("Ves'thalla the Shrinekeeper")
class NagaShrineGuardian(Encounter):
    OWNS = ('Shrine Curse',)
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"every": 6, "heal": 0.03, "speaker_hp": 0.08, "curse": 0, "kit_health": 0.87}
    HEROIC = {"every": 5, "heal": 0.08, "speaker_hp": 0.06, "curse": 1.2, "curse_every": 4, "curse_from": 0.7}
    ATLAS = (
        ('Coralspeaker', 'Every {v:every} turns, calls a Naga Coralspeaker to the shrine. While it sings, {boss} heals for {hp:heal} every turn.', {'seen': ('Coralspeaker',)}),
        ('Shrine Curse', 'Below {pct:curse_from} health, every {v:curse_every} turns: a 2-turn cast. Deals {dmg:curse} Shadow damage to every party member.', {'when': 'curse'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("curse")), "shadow")
            self.say(f"{self.boss.name}'s Shrine Curse washes over the whole party!")
            unwarn(self.engine, "curse")
            return True
        if self.v("curse") and self.hp() <= (self.v("curse_from") or 0.5) and not self.casting() and self.every(self.v("curse_every"), 1):
            self.gather("Shrine Curse", window=2)
            warn(self.engine, "curse", "Shrine Curse: interrupt it", 2)
            return True
        if self.every(self.v("every"), 3) and not self.adds("speaker"):
            self.summon("Naga Coralspeaker", 1, role="speaker", hp=self.v("speaker_hp"), damage=0.4)
            self.say(f"{self.boss.name} calls a Coralspeaker to the shrine. While it sings, she heals.")
            return True
        return False

    def tick(self, actor):
        if actor is self.boss and self.boss.is_alive() and self.adds("speaker"):
            self.boss.heal(int(self.boss.max_health * self.v("heal")))
            warn(self.engine, "speaker", "The Coralspeaker is healing her: kill it")
        elif not self.adds("speaker"):
            unwarn(self.engine, "speaker")
        if not self.casting():
            unwarn(self.engine, "curse")

    def hint(self, out):
        out["focus"] += self.adds("speaker")
        if self.casting():
            out["interrupt"].append(self.boss)
