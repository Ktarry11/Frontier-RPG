"""
The Eldest Sequoia (30-33, with the Eldest's Crown as its upper floor): the Venture Co. cutting into the oldest tree in
the world. docs/encounter_rollout.md, batch 2. One dungeon, one entrance: the Crown is only reached from inside.

The rule: falling timber, in Rigboss Gazzle's and the Eldest's fights only since the 18 Dec 2026 audit. Every few boss
turns the Venture Co.'s cutting brings a branch down on one row, a turn's
warning ahead. A shield or a defensive halves it. The Eldest Sequoia teaches reading the warning and bracing the right
people.
Every heroic (level 60) adds a twist.

  Rigboss Gazzle (31)        Hazard Pay: every rigger his kit calls makes him hit harder (kill them). Heroic: Cut the
                             Rope, a pulley swung through a row two turns out.
  The Heartrot Queen (32)    Heartrot: a disease on the tank that stacks (cure it). Heroic: Egg-Sac Bursts, the borers
                             her kit calls hatch with a bite on everyone.
  Ambermaw (32)              Engulf: swallows someone into the amber, out of the fight until the party hurts it enough.
                             Heroic: Hardening Amber, it takes much less damage while someone's inside.
  Old Talonwing (33, Crown)  Storm Dive: picks someone and dives on them a turn later (shield them). Heroic: Pinned to
                             the Branch, the one it dives on can't act for a turn.
  Topper Kezzik (33, Crown)  Overdrive: harder every turn until a stun or interrupt jams the saw. Heroic: Plating Up, a
                             damage shield every few turns.
  The Eldest (33, last)      Two light phases: Rooted, someone held fast (a magic dispel frees them); from 25%, The
                             Weight of a Thousand Years on everyone, heavier every turn (a race). Heroic: from 60%, every
                             warden its kit calls shields it (kill them), and the timber falls twice as often.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, tank_of, warn, unwarn)


@rule("The Eldest Sequoia", "The Eldest's Crown")
class FallingTimber(BossRule):
    # Gazzle's and the Eldest's fights only since the 18 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the
    # fights max? I do want variety"): the first fight teaches the warning, and the Eldest's heroic doubles it
    ONLY = ("Rigboss Gazzle", "The Eldest")
    NORMAL = {"every": 4, "timber": 0.28}
    HEROIC = {"every": 4, "timber": 0.4}
    ATLAS_NAME = 'Falling Timber'
    ATLAS = (
        ('Falling Timber', "In Rigboss Gazzle's and the Eldest's fights, every {v:every} boss turns, a saw screams somewhere above. 1 turn later a branch comes down on a row for {dmg:timber} Physical damage. On heroic, it falls twice as often around The Eldest.", {'seen': ('branch the size', 'saw screams')}),
    )

    def _every(self):
        n = self.v("every")
        return max(2, n // 2) if (self.heroic and self.boss.name == "The Eldest") else n

    def boss_turn(self):
        due = self.tele_due("timber")
        if due:
            from combat import rows
            row = due["row"]
            self.hit_all(self.v("timber"), braced_halves=True, pool=[a for a in self.allies() if rows.row_of(a) == row])
            self.say(f"A branch the size of a house comes down on the {row} row!")
        elif self.every(self._every(), 3):
            row = random.choice(["front", "back"])
            self.telegraph("timber", None, 1, f"Timber falling on the {row} row: brace")
            self.__dict__["_tele"]["timber"]["row"] = row
            self.say(f"A saw screams somewhere above. Something is coming down on the {row} row.")
        return False

    def hint(self, out):
        t = self.telegraphed("timber")
        if t:
            from combat import rows
            out["defend"] += [a for a in self.allies() if rows.row_of(a) == t["row"]]


@boss("Rigboss Gazzle")
class RigbossGazzle(Encounter):
    OWNS = ("Hazard Pay", "Cut the Rope")
    NORMAL = {"per": 15, "rope": 0}
    HEROIC = {"per": 40, "rope": 1.6, "rope_every": 4, "kit_damage": 1.8}
    ATLAS = (
        ('Hazard Pay', 'Each Venture Co. Trunk Rigger alive increases the damage {boss} deals by {pctp:per}.', {'seen': ('Hazard Pay',)}),
        ('Cut the Rope', 'Every {v:rope_every} turns, after a 2-turn warning, a pulley block swings through a row for {dmg:rope} Physical damage.', {'when': 'rope'}),
    )

    def boss_turn(self):
        due = self.tele_due("rope")
        if due:
            from combat import rows
            row = due["row"]
            self.hit_all(self.v("rope"), braced_halves=True, pool=[a for a in self.allies() if rows.row_of(a) == row])
            self.say(f"{self.boss.name} cuts the rope, and a pulley block swings through the {row} row!")
            return True
        if self.v("rope") and not self.telegraphed("rope") and self.every(self.v("rope_every"), 3):
            row = random.choice(["front", "back"])
            self.telegraph("rope", None, 2, f"Cut the Rope: a pulley swings through the {row} row, brace")
            self.__dict__["_tele"]["rope"]["row"] = row
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Venture Co. Trunk Rigger"))
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_hazard", "Hazard Pay", 99, stat_mods={"damage_dealt_pct": n * self.v("per")},
                           kind="buff")
            warn(self.engine, "hazard", "Hazard Pay: every rigger makes him hit harder")
        elif self.effect(self.boss, "enc_hazard"):
            self._strip(self.boss, "enc_hazard")
            unwarn(self.engine, "hazard")

    def hint(self, out):
        out["focus"] += self.kit_adds("Venture Co. Trunk Rigger")


@boss("The Heartrot Queen")
class HeartrotQueen(Encounter):
    OWNS = ("Heartrot", "Egg-Sac Bursts")
    NORMAL = {"every": 3, "rot": 0.046, "cap": 4, "burst": 0}
    HEROIC = {"every": 3, "rot": 0.2, "cap": 4, "burst": 0.4, "kit_damage": 1.6}
    ATLAS = (
        ('Heartrot', 'Every {v:every} turns, stacks on the tank: {dmg:rot} Nature damage every turn per stack, up to {v:cap} stacks. Lasts 8 turns.', {'seen': ('Heartrot',)}),
        ('Egg-Sac Bursts', 'Each Heartrot Borer that hatches bites every party member for {dmg:burst} Physical damage.', {'when': 'burst', 'seen': ('egg sac bursts',)}),
    )

    def start(self):
        self.seen = set()

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                n = self.stack_on(t, "enc_heartrot", "Heartrot", self.v("cap"), 8, power=self.v("rot"),
                                  school="nature", dispel="disease")
                warn(self.engine, "heartrot", f"Heartrot x{n} on {t.name}: cure the disease", None, t)
        return False

    def tick(self, actor):
        if self.v("burst"):
            for b in self.kit_adds("Heartrot Borer"):
                if id(b) not in self.seen:
                    self.seen.add(id(b))
                    self.hit_all(self.v("burst"))
                    self.say("An egg sac bursts and the borers come out biting.")
        if not any(self.effect(a, "enc_heartrot") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "heartrot")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_heartrot")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "disease"))


@boss("Ambermaw")
class Ambermaw(Encounter):
    OWNS = ("Engulf", "Hardening Amber")
    NORMAL = {"every": 5, "turns": 2, "free": 0.07, "sap": 0.073, "harden": 0}
    HEROIC = {"every": 5, "turns": 3, "free": 0.1, "sap": 0.2, "harden": -0.5, "kit_damage": 2.4}
    ATLAS = (
        ('Engulf', 'Every {v:every} turns, engulfs a party member other than the tank in amber: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage, taking {dmg:sap} Nature damage every turn inside.'),
        ('Hardening Amber', 'While someone is engulfed, {boss} takes {pct:harden} less damage.', {'when': 'harden', 'seen': ('engulfs',)}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, self.v("turns"), "Engulfed", "enc_engulf", dot=self.set_damage(self.v("sap")),
                            school="nature", free_damage=need, freed=f"The amber cracks and {t.name} spills out!",
                            on_return=lambda a: unwarn(self.engine, "engulf"))
                warn(self.engine, "engulf", f"{t.name} engulfed: deal {need} damage to crack them out",
                     self.v("turns"), t)
                self.say(f"{self.boss.name} engulfs {t.name} in amber! Hurt it ({need}) to crack them out.")
                return True
        return False

    def tick(self, actor):
        if self.v("harden"):
            if self.removed and self.boss.is_alive():
                self.effect_on(self.boss, "enc_harden", "Hardening Amber", 99,
                               stat_mods={"damage_taken_pct": self.v("harden")}, kind="buff")
            elif self.effect(self.boss, "enc_harden"):
                self._strip(self.boss, "enc_harden")


@boss("Old Talonwing")
class OldTalonwing(Encounter):
    OWNS = ("Storm Dive", "Pinned to the Branch")
    NORMAL = {"every": 3, "dive": 0.4, "pin": False}
    HEROIC = {"every": 4, "dive": 1.2, "pin": True, "kit_damage": 1.4}
    ATLAS = (
        ('Storm Dive', 'Every {v:every} turns, wheels over a party member other than the tank and dives 1 turn later for {dmg:dive} Nature damage.', {'seen': ('storm-dives', 'wheels over')}),
        ('Pinned to the Branch', 'An unbraced dive pins its target: stunned for 1 turn.', {'when': 'pin', 'seen': ('storm-dives',)}),
    )

    def boss_turn(self):
        due = self.tele_due("dive")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("dive")) // (2 if braced(t) else 1), "nature")
                self.say(f"{self.boss.name} storm-dives on {t.name} for {dealt}!")
                if self.v("pin") and not braced(t):
                    self.effect_on(t, "enc_pinned", "Pinned to the Branch", 1, is_stun=True)
            return True
        if not self.telegraphed("dive") and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.telegraph("dive", t, 1, f"Storm Dive at {t.name}: shield them")
                self.say(f"{self.boss.name} climbs, and wheels over {t.name}.")
        return False

    def hint(self, out):
        s = self.telegraphed("dive")
        if s:
            out["defend"].append(s["target"])


@boss("Topper Kezzik")
class TopperKezzik(Encounter):
    OWNS = ("Overdrive", "Plating Up")
    NORMAL = {"per": 8, "cap": 8, "plating": 0}
    HEROIC = {"per": 45, "cap": 15, "plating": 0.1, "kit_damage": 1.8}
    ATLAS = (
        ('Overdrive', 'Deals {pctp:per} more damage for every boss turn, up to {v:cap} stacks. A stun or interrupt jams the saw and resets it.', {'seen': ('Overdrive',)}),
        ('Plating Up', 'Every 5 turns, bolts on another plate: a shield of {hp:plating}.', {'when': 'plating'}),
    )

    def start(self):
        self.drive = 0
        self.boss._interruptible = True

    def boss_turn(self):
        self.drive = min(self.v("cap"), self.drive + 1)
        self.effect_on(self.boss, "enc_overdrive", f"Overdrive x{self.drive}", 99,
                       stat_mods={"damage_dealt_pct": self.drive * self.v("per")}, kind="buff")
        if self.drive >= 4:
            warn(self.engine, "drive", f"Overdrive x{self.drive}: stun or interrupt to jam the saw")
        if self.v("plating") and self.every(5, 3):
            self.effect_on(self.boss, "enc_plating_up", "Plating Up", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("plating")))
            self.say(f"{self.boss.name} bolts on another plate.")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.drive:
            self.drive = 0
            self._strip(self.boss, "enc_overdrive")
            unwarn(self.engine, "drive")
            self.say(f"{actor.name} jams {self.boss.name}'s saw, and the Overdrive grinds down.")

    def hint(self, out):
        if self.drive >= 5:
            out["interrupt"].append(self.boss)


@boss("The Eldest")
class TheEldest(Encounter):
    DANGERS = ("ramp",)
    OWNS = ("Rooted", "The Weight of a Thousand Years")
    # the wardens only on heroic (the 18 Dec 2026 audit): Gazzle's riggers already ask the Sequoia to kill adds, so the
    # normal fight is the two light phases, Rooted (a magic dispel) and the Weight (a race)
    NORMAL = {"root_every": 4, "per_warden": -0.25, "weight": 0.028, "wardens": False}
    HEROIC = {"root_every": 4, "per_warden": -0.3, "weight": 0.045, "wardens": True}
    ATLAS = (
        ('Rooted', 'Magic. Every {v:root_every} turns, roots close over the feet of a party member other than the tank: stunned for 2 turns.', {'seen': ('Roots close',)}),
        ('Wardens of the Eldest', "Below 60% health, each Eldest's Warden alive reduces the damage {boss} takes by {pct:per_warden}.", {'when': 'wardens', 'seen': ('wardens step out',)}),
        ('The Weight of a Thousand Years', 'Below 25% health: deals Nature damage to every party member every turn, {dmg:weight} more each turn than the last.'),
    )

    def start(self):
        self.weight = 0
        if not self.v("wardens"):    # the kit's own summon goes too, or they'd still step out on normal
            self.boss.abilities = [ab for ab in self.boss.abilities if getattr(ab, "name", None) != "Wardens of the Eldest"]

    def boss_turn(self):
        if self.crossed(0.6, "p2"):
            self.phase = 2
            if self.v("wardens"):
                self.say(f"{self.boss.name}'s wardens step out of the bark to stand between it and the saws.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"{self.boss.name} leans, and the Weight of a Thousand Years comes down on everyone.")
        if self.phase == 3:
            self.weight += 1
            self.hit_all(self.v("weight") * self.weight, "nature")
            warn(self.engine, "weight", f"The Weight of a Thousand Years: heavier every turn ({self.weight})")
        if self.every(self.v("root_every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.effect_on(t, "enc_rooted", "Rooted", 2, is_stun=True, dispel="magic")
                warn(self.engine, "rooted", f"{t.name} Rooted: a magic dispel frees them", 2, t)
                self.say(f"Roots close over {t.name}'s feet.")
                return True
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Eldest's Warden")) if self.phase >= 2 else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_wardens", "Wardens of the Eldest", 99,
                           stat_mods={"damage_taken_pct": max(-0.75, n * self.v("per_warden"))}, kind="buff")
        elif self.effect(self.boss, "enc_wardens"):
            self._strip(self.boss, "enc_wardens")
        if not any(self.effect(a, "enc_rooted") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "rooted")

    def hint(self, out):
        if self.phase >= 2:
            out["focus"] += self.kit_adds("Eldest's Warden")
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_rooted"):
                out["dispel"].append((a, "magic"))
