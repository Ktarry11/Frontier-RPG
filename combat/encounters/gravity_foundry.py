"""
The Gravity Foundry (56-58): the war factory bends the floor. docs/memorable_dungeons_pilot.md.

The rule: the gravity engines cycle, Heavy and Light, every four rounds, on both sides. The signatures: the Warden's
hound, the Colossus's pours and break, the twin Pourmasters, Prototype Nine's reflecting shield, Cassor Vane's three
phases, Dessa Marn's satchel charges, Iselle Varr's pins, the Coreless's rings, and the Warheart's three phases.

Every answer is a class tool (Kyle, 29 Nov 2026: no generic Defend as the answer): interrupts, dispels, shields,
defensive cooldowns, taunts, crowd control and choosing what to kill.
"""
from combat.encounters import boss, rule
from combat.encounters.base import (Encounter, is_offensive, is_spell, shielded, braced, tank_of, warn, unwarn)


@rule("The Gravity Foundry")
class GravityEngines(Encounter):
    NORMAL = {"every": 4, "haste": 12, "heavy": 0.12}
    HEROIC = {"every": 4, "haste": 15, "heavy": 0.18}
    ATLAS_NAME = 'The Gravity Engines'
    ATLAS = (
        ('The Gravity Engines', 'Every {v:every} turns the engines switch. Heavy: everyone in the fight loses {v:haste} haste and takes {pct:heavy} more damage. Light: everyone gains {v:haste} haste.', {'seen': ('gravity engines',)}),
    )

    def __init__(self, engine, monster):
        super().__init__(engine, monster)
        self.state = None

    def start(self):
        self._set("heavy")

    def _everyone(self):
        return [c for c in list(getattr(self.engine, "allies", [])) + list(self.engine.enemies) if c.is_alive()]

    def _set(self, state):
        self.state = state
        for c in self._everyone():
            self._strip(c, "enc_gravity")
            if state == "heavy":
                self.effect_on(c, "enc_gravity", "Heavy Gravity", 99,
                               stat_mods={"haste": -self.v("haste"), "damage_taken_pct": self.v("heavy")}, kind="debuff")
            else:
                self.effect_on(c, "enc_gravity", "Light Gravity", 99, stat_mods={"haste": self.v("haste")},
                               kind="buff")
        if state == "heavy":
            self.say("The gravity engines groan to HEAVY: everyone slows, and every blow lands harder.")
            warn(self.engine, "gravity", "HEAVY gravity: slower, every hit lands harder", quiet=True)
        else:
            self.say("The gravity engines lift to LIGHT: everyone moves quicker.")
            warn(self.engine, "gravity", "LIGHT gravity: everyone quicker", quiet=True)

    def monster_turn(self, monster):
        # the cycle runs on the first enemy's turns, so trash pulls feel it too
        if monster is not self.boss:
            if not self.boss.is_alive() and monster.is_alive():
                self.boss = monster
            else:
                return False
        self.turns += 1
        if self.turns % self.v("every") == 0:
            self._set("light" if self.state == "heavy" else "heavy")
        return False

    def tick(self, actor):
        # adds that arrive mid-fight feel the gravity too
        for c in self._everyone():
            if self.effect(c, "enc_gravity") is None:
                if self.state == "heavy":
                    self.effect_on(c, "enc_gravity", "Heavy Gravity", 99,
                                   stat_mods={"haste": -self.v("haste"), "damage_taken_pct": self.v("heavy")})
                else:
                    self.effect_on(c, "enc_gravity", "Light Gravity", 99, stat_mods={"haste": self.v("haste")},
                                   kind="buff")

    def end(self, victory):
        unwarn(self.engine, "gravity")
        for c in getattr(self.engine, "allies", []):
            self._strip(c, "enc_gravity")


@boss("Intake-Warden Brannoc Teal")
class BrannocTeal(Encounter):
    NORMAL = {"every": 5, "turns": 3, "hound_hp": 0.05, "kit_damage": 1.3}
    HEROIC = {"every": 3, "turns": 3, "hound_hp": 0.06, "kit_damage": 1.0}
    ATLAS = (
        ('Hound, Take Them', 'Every {v:every} turns, his Intake Hound fixes on a party member for {turns:turns} and hits harder while it hunts.', {'seen': ('Hound, take them',)}),
        ('Lock It Down', 'At 30% health, two Foundry Guards come running.', {'seen': ('Lock it down',)}),
    )

    def start(self):
        self.fix, self.fix_left = None, 0
        self.summon("Intake Hound", 1, role="hound", hp=self.v("hound_hp"), damage=1.5 if self.heroic else 0.8)
        self.say(f"{self.boss.name}'s construct hound strains at its leash.")

    def boss_turn(self):
        hound = self.adds("hound")
        if hound and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            self.fix = self.pick(exclude=(tank,) if tank else ())
            self.fix_left = self.v("turns")
            if self.fix:
                self.say(f"\"Hound, take them!\" The hound fixes on {self.fix.name} and won't let go for "
                         f"{self.fix_left} turns. Stun it, trap it or kill it.")
                warn(self.engine, "hound", f"The hound is hunting {self.fix.name}", self.fix_left, self.fix)
        if self.crossed(0.3, "lockdown"):
            self.summon("Foundry Guard", 2, role="guard", hp=0.07, damage=0.6)
            self.say("\"Lock it down!\" The gate guards come running.")
            return True
        return False

    def tick(self, actor):
        hound = next(iter(self.adds("hound")), None)
        if hound is None or self.fix is None:
            unwarn(self.engine, "hound")
            return
        if actor is hound:
            self.fix_left -= 1
        if self.fix_left <= 0 or not self.fix.is_alive():
            self.fix = None
            unwarn(self.engine, "hound")
            return
        self.engine._aggro[hound] = self.fix
        self.effect_on(hound, "enc_hunting", "Hunting", 1, stat_mods={"damage_dealt_pct": 80 if self.heroic else 40},
                       kind="buff")
        table = self.engine.threat_tables.setdefault(hound, {})
        table[self.fix] = max(table.values(), default=0) * 2 + 1000

    def hint(self, out):
        if self.fix is not None:
            out["focus"] += self.adds("hound")
            out["interrupt"] += self.adds("hound")


@boss("The Slag Colossus")
class SlagColossus(Encounter):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"every": 5, "pour": 0.045, "pour_turns": 3, "kit_health": 0.7, "kit_damage": 1.3}
    HEROIC = {"every": 4, "pour": 0.07, "pour_turns": 3, "kit_damage": 1.0}
    ATLAS = (
        ('Pour Over', 'Every {v:every} turns, pours molten slag across the floor: {dmg:pour} Fire damage to every party member every turn for {turns:pour_turns}.', {'seen': ('Pours Over',)}),
        ('Breaks Open', 'At 30% health, two Slag Elementals lurch free, and {boss} deals 30% less damage.', {'seen': ('Breaks Open',)}),
    )

    def boss_turn(self):
        if self.crossed(0.3, "breaks"):
            self.summon("Slag Elemental", 2, role="piece", hp=0.15, damage=0.6)
            self.effect_on(self.boss, "enc_broken", "Broken Open", 99, stat_mods={"damage_dealt_pct": -30}, kind="buff")
            self.say(f"{self.boss.name} Breaks Open! Two burning pieces of it lurch free.")
            return True
        if self.every(self.v("every"), 2):
            tick = self.set_damage(self.v("pour"))
            for a in self.allies():
                self.effect_on(a, "enc_pour", "Pour Over", self.v("pour_turns"), kind="dot", potency=tick,
                               school="fire")
            self.say(f"{self.boss.name} Pours Over the floor: molten slag burns the whole party for "
                     f"{self.v('pour_turns')} turns.")
            warn(self.engine, "pour", "Pour Over: the floor burns everyone", self.v("pour_turns"))
            return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("piece")


class _Pourmaster(Encounter):
    """Ilka (Molten) and Dov (Quenched): one fight. Anyone carrying both marks takes Thermal Shock."""
    NORMAL = {"every": 4, "mark_turns": 5, "shock": 0.4, "grief": 60, "kit_health": 0.5, "kit_damage": 0.5}
    HEROIC = {"every": 2, "mark_turns": 5, "shock": 0.55, "grief": 75, "kit_health": 0.45, "kit_damage": 0.4}
    MARK, LABEL, SIBLING, CRY = "", "", "", ""

    def start(self):
        self.grieving = False

    def _sibling(self):
        return next((e for e in self.engine.enemies if e.name == self.SIBLING), None)

    def boss_turn(self):
        if self.every(self.v("every"), 2 if self.MARK == "molten" else 3):
            target = self.pick()
            if target:
                self.effect_on(target, f"enc_{self.MARK}", self.LABEL, self.v("mark_turns"), dispel="magic")
                self.say(f"{self.boss.name} marks {target.name} {self.LABEL}.")
                self._shock()
                return True
        return False

    def _shock(self):
        for a in self.allies():
            if self.effect(a, "enc_molten") and self.effect(a, "enc_quenched"):
                self._strip(a, "enc_molten")
                self._strip(a, "enc_quenched")
                dealt = self.hit(a, self.set_damage(self.v("shock")), "fire")
                self.say(f"Fire meets ice in {a.name}: Thermal Shock for {dealt}!")

    def tick(self, actor):
        sib = self._sibling()
        if not self.grieving and sib is not None and not sib.is_alive() and self.boss.is_alive():
            self.grieving = True
            self.effect_on(self.boss, "enc_grief", self.CRY, 99, stat_mods={"damage_dealt_pct": self.v("grief")},
                           kind="buff")
            self.say(f"\"{self.CRY}!\" {self.boss.name} hits much harder now.")
            warn(self.engine, "grief", f"{self.boss.name} grieves: much harder hits", quiet=True)
        marked = [a.name for a in self.allies() if self.effect(a, "enc_molten") or self.effect(a, "enc_quenched")]
        if marked:
            warn(self.engine, "marks", "Molten/Quenched: never let one person carry both")
        else:
            unwarn(self.engine, "marks")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_molten") and self.effect(a, "enc_quenched"):
                out["dispel"].append((a, "magic"))
            elif self.effect(a, f"enc_{self.MARK}") and self.effect(a, f"enc_{'quenched' if self.MARK == 'molten' else 'molten'}"):
                out["dispel"].append((a, "magic"))
        sib = self._sibling()
        if sib is not None and sib.is_alive() and self.boss.is_alive() and self.hp() > self.hp(sib) + 0.1:
            # bring them down together: hit whichever twin has more health left
            out["focus"].append(self.boss)


@boss("Pourmaster Ilka")
class PourmasterIlka(_Pourmaster):
    MARK, LABEL, SIBLING, CRY = "molten", "Molten", "Pourmaster Dov", "For My Brother"
    ATLAS = (
        ('Molten', 'Magic. Every {v:every} turns, marks a party member Molten for {turns:mark_turns}. Anyone carrying Molten and Quenched at once takes {dmg:shock} Fire damage from Thermal Shock.', {'seen': ('Molten',)}),
        ('For My Brother', 'If Pourmaster Dov falls first, {boss} deals {pctp:grief} more damage for the rest of the fight.', {'seen': ('For My Brother',)}),
    )


@boss("Pourmaster Dov")
class PourmasterDov(_Pourmaster):
    MARK, LABEL, SIBLING, CRY = "quenched", "Quenched", "Pourmaster Ilka", "For My Sister"
    ATLAS = (
        ('Quenched', 'Magic. Every {v:every} turns, marks a party member Quenched for {turns:mark_turns}. Anyone carrying Quenched and Molten at once takes {dmg:shock} Fire damage from Thermal Shock.', {'seen': ('Quenched',)}),
        ('For My Sister', 'If Pourmaster Ilka falls first, {boss} deals {pctp:grief} more damage for the rest of the fight.', {'seen': ('For My Sister',)}),
    )


@boss("Prototype Nine")
class PrototypeNine(Encounter):
    NORMAL = {"every": 6, "reflect": 0.25, "open": 0.35, "kit_damage": 1.2}
    HEROIC = {"every": 5, "reflect": 0.45, "open": 0.5, "kit_damage": 1.0}
    ATLAS = (
        ('Reflecting Shield', 'Every {v:every} turns, raises its shield for 2 turns: any spell cast at it comes back on the caster for {dmg:reflect} Arcane damage.'),
        ('Arm Open', 'When the shield drops, it takes {pct:open} more damage for 1 turn.', {'seen': ('shield arm drops',)}),
    )

    def start(self):
        self.shield, self.open = 0, 0

    def boss_turn(self):
        if self.shield:
            self.shield -= 1
            if not self.shield:
                self.open = 1
                self._strip(self.boss, "enc_reflect")
                self.effect_on(self.boss, "enc_open", "Arm Open", 1, stat_mods={"damage_taken_pct": self.v("open")})
                self.say(f"{self.boss.name}'s shield arm drops. It's open: hit it now!")
                warn(self.engine, "reflect", "Arm open: it takes extra damage this turn", 1)
        elif self.open:
            self.open = 0
            unwarn(self.engine, "reflect")
        if self.every(self.v("every"), 3):
            self.shield = 2
            self.effect_on(self.boss, "enc_reflect", "Reflecting Shield", 99, kind="buff")
            self.say(f"{self.boss.name} raises its Reflecting Shield: spells come straight back for 2 turns. Weapons "
                     f"still land.")
            warn(self.engine, "reflect", "REFLECTING SHIELD: hold your spells", 2)
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.shield and ok and is_offensive(ability) and is_spell(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            dealt = self.hit(actor, self.set_damage(self.v("reflect")), "arcane")
            self.say(f"Returned to Sender: {actor.name}'s spell comes straight back for {dealt}.")

    def hint(self, out):
        if self.shield:
            out["hold"] = "spells"


@boss("Foundry-Master Cassor Vane")
class CassorVane(Encounter):
    NORMAL = {"weight": 4, "crush": 0.5, "frame": 5, "build": 3, "falls": 0.04}
    HEROIC = {"weight": 4, "crush": 0.5, "frame": 5, "build": 4, "falls": 0.04}
    ATLAS = (
        ('Doubled Weight', 'Magic. Every {v:weight} turns, lays weight on a party member other than the tank, heavier each turn. At three it crushes them for {dmg:crush} Physical damage.', {'seen': ('Doubled Weight',)}),
        ('Bring Me a Frame', 'Below 60% health, every {v:frame} turns: a Proving Frame clatters into place. If it still stands {turns:build} later, it walks as an Assembly Construct.', {'seen': ('Proving Frame',)}),
        ('Everything Falls', 'Below 25% health: the ceiling comes down on every party member every turn, Physical damage {dmg:falls} more each turn than the last.', {'seen': ('Everything falls',)}),
    )

    def start(self):
        self.weighted, self.stacks, self.fall = None, 0, 0

    def boss_turn(self):
        if self.crossed(0.6, "frames"):
            self.phase = 2
            self.say(f"\"Bring me a frame!\" {self.boss.name} starts building war constructs out of the scaffolds.")
        if self.crossed(0.25, "falls"):
            self.phase = 3
            self.say("\"Everything falls.\" The Foundry's ceiling starts coming down.")
        for f in self.adds("frame"):
            f._build -= 1
            if f._build <= 0:
                f.current_health = 0
                self.summon("Assembly Construct", 1, role="construct", hp=0.12, damage=0.8)
                self.say("A frame is finished: an Assembly Construct joins the fight!")
        if self.phase == 3:
            self.fall += 1
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("falls") * self.fall), "physical")
            warn(self.engine, "falls", f"Everything Falls ({self.fall}): harder every turn")
        if self.phase == 2 and self.every(self.v("frame"), 1):
            made = self.summon("Proving Frame", 1, role="frame", hp=0.05, damage=0.3)
            for f in made:
                f._build = self.v("build")
            self.say(f"A Proving Frame clatters into place. Break it within {self.v('build')} turns or it walks.")
            return True
        # Doubled Weight, the whole fight
        if self.weighted is not None and (not self.weighted.is_alive() or not self.effect(self.weighted, "enc_weight")):
            self.weighted, self.stacks = None, 0
            unwarn(self.engine, "weight")
        if self.every(self.v("weight"), 2) or self.weighted is not None:
            if self.weighted is None:
                tank = tank_of(self.engine)
                self.weighted = self.pick(exclude=(tank,) if tank else ())
                self.stacks = 0
            if self.weighted is not None:
                self.stacks += 1
                if self.stacks >= 3:
                    if shielded(self.weighted) or braced(self.weighted):
                        self.say(f"Doubled Weight bears down on {self.weighted.name}, but their guard holds.")
                    else:
                        dealt = self.hit(self.weighted, self.set_damage(self.v("crush")), "physical")
                        self.say(f"Doubled Weight crushes {self.weighted.name} for {dealt}!")
                    self._strip(self.weighted, "enc_weight")
                    self.weighted, self.stacks = None, 0
                    unwarn(self.engine, "weight")
                else:
                    self.effect_on(self.weighted, "enc_weight", f"Doubled Weight ({self.stacks})", 99, dispel="magic")
                    self.say(f"Doubled Weight on {self.weighted.name}: {self.stacks} of 3. Dispel it (magic) or "
                             f"shield them.")
                    warn(self.engine, "weight", f"Doubled Weight on {self.weighted.name}: {self.stacks}/3", None,
                         self.weighted)
        return False

    def hint(self, out):
        out["focus"] += sorted(self.adds("frame"), key=lambda f: f._build) + self.adds("construct")
        if self.weighted is not None and self.stacks >= 1:
            out["dispel"].append((self.weighted, "magic"))
            out["defend"].append(self.weighted)


@boss("Gantry-Chief Dessa Marn")
class DessaMarn(Encounter):
    NORMAL = {"every": 5, "late": 3, "fuse": 2, "blast": 0.25, "kit_damage": 0.7}
    HEROIC = {"every": 4, "late": 2, "fuse": 2, "blast": 0.4, "kit_damage": 0.6}
    ATLAS = (
        ('Satchel Charge', 'Magic. Every {v:every} turns, sticks a charge on a party member. {turns:fuse} later it blows on their whole row for {dmg:blast} Fire damage. Below 35% health she hands one out every {v:late} turns.', {'seen': ('Satchel Charge',)}),
        ('Gantry Bomber', 'Her little bomber hangs back in the back row for the whole fight.', {'seen': ('bomber lifts off',)}),
    )

    def start(self):
        self.carrier, self.fuse = None, 0
        self.summon("Gantry Bomber", 1, role="bomber", hp=0.05, damage=0.3, row="back")
        self.say(f"{self.boss.name}'s little bomber lifts off and hangs back out of blade reach.")

    def boss_turn(self):
        if self.crossed(0.35, "fuses"):
            self.phase = 2
            self.say("\"Light the fuses!\" She's handing out charges as fast as she can now.")
        if self.carrier is not None:
            self.fuse -= 1
            if not self.carrier.is_alive() or self.effect(self.carrier, "enc_satchel") is None:
                self.say("The Satchel Charge is pulled off and tossed away harmlessly.")
                self.carrier = None
                unwarn(self.engine, "satchel")
            elif self.fuse <= 0:
                if shielded(self.carrier) or braced(self.carrier):
                    self.say(f"The Satchel Charge goes off against {self.carrier.name}'s guard and smothers.")
                else:
                    from combat import rows
                    row = rows.row_of(self.carrier)
                    for a in self.allies():
                        if rows.row_of(a) == row:
                            self.hit(a, self.set_damage(self.v("blast")), "fire")
                    self.say(f"The Satchel Charge on {self.carrier.name} blows, taking their whole row with it!")
                self._strip(self.carrier, "enc_satchel")
                self.carrier = None
                unwarn(self.engine, "satchel")
            else:
                warn(self.engine, "satchel", f"Satchel Charge on {self.carrier.name}", self.fuse,
                     self.carrier)
        n = self.v("late") if self.phase == 2 else self.v("every")
        if self.carrier is None and self.every(n, 2):
            self.carrier = self.pick()
            self.fuse = self.v("fuse")
            if self.carrier:
                self.effect_on(self.carrier, "enc_satchel", "Satchel Charge", 99, dispel="magic")
                self.say(f"{self.boss.name} sticks a Satchel Charge on {self.carrier.name}! It blows on their row in "
                         f"{self.fuse} turns: a shield or a defensive cooldown smothers it, a magic dispel pulls it off.")
                warn(self.engine, "satchel", f"Satchel Charge on {self.carrier.name}", self.fuse,
                     self.carrier)
                return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("bomber")
        if self.carrier is not None:
            out["dispel"].append((self.carrier, "magic"))
            out["defend"].append(self.carrier)


@boss("Gravity-Wright Iselle Varr")
class IselleVarr(Encounter):
    NORMAL = {"every": 5, "late": 4, "turns": 2, "drop": 0.35, "free": 0.05, "kit_damage": 1.15}
    HEROIC = {"every": 4, "late": 3, "turns": 2, "drop": 0.5, "free": 0.06, "kit_damage": 1.0}
    ATLAS = (
        ('Pinned to the Ceiling', 'Every {v:every} turns, pins a party member to the ceiling: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage. If they ride it out, they fall for {dmg:drop} Physical damage.', {'seen': ('pins',)}),
        ('Weightless', 'Below 35% health, pins someone every {v:late} turns.', {'seen': ('goes Weightless',)}),
    )

    def boss_turn(self):
        if self.crossed(0.35, "weightless"):
            self.phase = 2
            self.say(f"{self.boss.name} goes Weightless and starts lifting people faster.")
        n = self.v("late") if self.phase == 2 else self.v("every")
        if self.every(n, 2) and not self.removed:
            tank = tank_of(self.engine)
            target = self.pick(exclude=(tank,) if tank else ())
            if target:
                need = int(self.boss.max_health * self.v("free"))

                def drop(a, self=self):
                    unwarn(self.engine, "pinned")
                    if a.is_alive() and not getattr(a, "_freed_soft", False):
                        if shielded(a) or braced(a):
                            self.say(f"{a.name} drops from the ceiling, and their guard takes the fall.")
                        else:
                            dealt = self.hit(a, self.set_damage(self.v("drop")), "physical")
                            self.say(f"{a.name} falls from the ceiling for {dealt}!")
                    a._freed_soft = False

                self.remove(target, self.v("turns"), "Pinned to the Ceiling", "enc_pinned", free_damage=need,
                            freed=f"{self.boss.name} loses her grip and {target.name} floats gently down.",
                            on_return=drop)
                warn(self.engine, "pinned", f"{target.name} pinned: deal {need} to bring them down softly",
                     self.v("turns"), target)
                self.say(f"{self.boss.name} pins {target.name} to the ceiling! They drop in {self.v('turns')} turns. "
                         f"Hurt her enough ({need}) and she lets them down gently; a shield takes the fall.")
                return True
        return False

    def after_turn(self, actor):
        for ally, info in list(self.removed.items()):
            if info.get("free_at") is not None and self.boss.current_health <= info["free_at"]:
                ally._freed_soft = True
        super().after_turn(actor)


@boss("The Coreless")
class Coreless(Encounter):
    NORMAL = {"rise": 6, "per_ring": 5, "meltdown": 0.6, "ring_hp": 0.05, "kit_damage": 1.25}
    HEROIC = {"rise": 5, "per_ring": 5, "meltdown": 0.7, "ring_hp": 0.05, "kit_damage": 1.0}
    ATLAS = (
        ('Containment Rings', 'Three Keel Sentinels hold it. Its Overload climbs {v:rise} each turn, plus {v:per_ring} for every ring broken.', {'seen': ('Containment Rings',)}),
        ('Core Meltdown', 'At 100 Overload: deals {dmg:meltdown} Arcane damage to every party member, then drops back to 30.', {'seen': ('CORE MELTDOWN',)}),
    )

    def start(self):
        self.overload = 0
        self.summon("Keel Sentinel", 3, role="ring", hp=self.v("ring_hp"), damage=0.3)
        self.say(f"Three Containment Rings hold {self.boss.name}. Its Overload climbs every turn, faster for every "
                 f"ring broken. Kill the core, not the rings.")

    def boss_turn(self):
        broken = 3 - len(self.adds("ring"))
        self.overload += self.v("rise") + broken * self.v("per_ring")
        if self.overload >= 100:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("meltdown")), "arcane")
            self.say("CORE MELTDOWN! The Coreless vents everything at once.")
            self.overload = 30
        warn(self.engine, "overload", f"Overload {min(100, self.overload)}%: {broken} ring(s) broken")
        return False

    def end(self, victory):
        unwarn(self.engine, "overload")
        if victory:
            return

    def tick(self, actor):
        if not self.boss.is_alive() and self.adds("ring"):
            self.clear_adds("With the core dead, the Containment Rings go dark.")


@boss("The Warheart")
class Warheart(Encounter):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"broadside": 0.06, "burn": 0.08, "ram_every": 4, "ram": 0.3, "crew_hp": 0.05, "kit_health": 0.83, "kit_damage": 1.1}
    HEROIC = {"broadside": 0.09, "burn": 0.2, "ram_every": 3, "ram": 0.55, "crew_hp": 0.06, "kit_damage": 1.0}
    ATLAS = (
        ('Broadside', 'Each Keelworks Marine alive fires a deck gun every boss turn: {dmg:broadside} Fire damage to a party member.', {'seen': ('Broadside',)}),
        ('Full Burn', 'Below 60% health: a 1-turn cast, over and over. Each one that lands deals {dmg:burn} Fire damage to every party member.', {'seen': ('Full Burn',)}),
        ('Ram', "Below 25% health, every {v:ram_every} turns: a 2-turn cast that can't be stopped. Deals {dmg:ram} Physical damage to every party member.", {'seen': ('RAMS',)}),
    )

    def start(self):
        self.summon("Keelworks Marine", 2, role="crew", hp=self.v("crew_hp"), damage=0.5)
        self.say(f"\"Crew to stations!\" Gun crews run to the deck guns around {self.boss.name}.")

    def boss_turn(self):
        held = self.gathered()
        if held:
            if held["name"] == "Full Burn":
                for a in self.allies():
                    self.hit(a, self.set_damage(self.v("burn")), "fire")
                self.say("The engine vents in a Full Burn: scalding steam across the deck!")
            else:
                for a in self.allies():
                    self.hit(a, self.set_damage(self.v("ram")), "physical")
                self.say(f"{self.boss.name} RAMS!")
            unwarn(self.engine, "warheart")
            return True
        if self.crossed(0.6, "burn"):
            self.phase = 2
            self.say(f"{self.boss.name} goes to Full Burn: it'll vent steam on the whole deck until someone stops it.")
        if self.crossed(0.25, "ram"):
            self.phase = 3
            self.say(f"{self.boss.name} lines up to Ram. Brace and burst.")
        if self.phase == 2 and not self.casting():
            self.gather("Full Burn", window=1)
            warn(self.engine, "warheart", "Full Burn venting: interrupt it", 1, self.boss)
            return True
        if self.phase == 3 and not self.casting() and self.every(self.v("ram_every"), 1):
            self.gather("Ram", window=2, interruptible=False)
            warn(self.engine, "warheart", "RAM incoming: defensive cooldowns and shields", 2)
            return True
        return False

    def tick(self, actor):
        if actor is self.boss and self.boss.is_alive():
            crews = self.adds("crew")
            for _c in crews:
                t = self.pick()
                if t:
                    self.hit(t, self.set_damage(self.v("broadside")), "fire")
            if crews:
                self.say(f"{len(crews)} deck gun{'s' if len(crews) > 1 else ''} fire a Broadside!")

    def hint(self, out):
        out["focus"] += self.adds("crew")
        held = self.casting()
        if held and held.get("name") == "Full Burn":
            out["interrupt"].append(self.boss)
        if held and held.get("name") == "Ram":
            out["defend"] += self.allies()
