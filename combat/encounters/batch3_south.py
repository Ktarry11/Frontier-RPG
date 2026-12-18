"""
Batch 3, the south (docs/encounter_rollout.md): Gurbashi Arena (36-38), the Deep Bloom (36-40), and the Bloodsail
Raider with its Hold (40-42, one dungeon: the Hold is a floor reached through the bow hatch).

GURBASHI ARENA. The rule: blood for the crowd, in Jen'shala's fight only since the 18 Dec 2026 audit. Every few boss
turns the crowd picks out whoever's lowest; if they fall
while the crowd is watching, the champion feeds on the roar and hits harder. Keep everyone up.
  Vek'tar the Unbeaten      Works the Body: a blow that softens the tank's armour, stacking; a defensive cooldown stops
                            it stacking. Heroic: Plays to the Rim, harder for every stack on the tank.
  Grateward Mok'tal         The Floor Gets Hot: the vents open under one row, then the other (heal the burning row).
                            Heroic: Open the Vents, gathered on everyone (interrupt it).
  Rakjan the Ribcracker     Holds You Still: someone held out of the fight until the party hurts him enough. Heroic:
                            Leans On It, the held one takes a crushing hit each turn.
  Zul'gar Hammerfall        Sets His Feet: a two-handed blow at someone other than the tank, two turns out (shield
                            them). Heroic: at the tank instead, and Shears the Plate leaves them open.
  Jen'shala, the House      Two light phases: from 60%, Gives the Rim a Show, she plays to the crowd and the house
  Favourite (last)          sends in two pit fighters; from 25%, What the House Paid For, much harder hits, a race.
                            Heroic: Breaks the Guard at the tank (brace).

THE DEEP BLOOM. The rule: spores, in the Deep Bloom's own fight only since the 18 Dec 2026 audit. Every few boss turns the bloom breathes spores over one row, a poison that a cure
takes off.
  The Index                 See Also: Pain, gathered on someone (interrupt it). Heroic: every thrall its kit calls
                            cross-references the blow onto a second target.
  The Second Copy           And Again: it repeats its last blow on the tank, announced (brace). Heroic: Duplicate the
                            Error, it copies itself once at half health.
  The Scriptor              Strike It Through: someone struck out of the fight until the party hurts it enough. Heroic:
                            Transcribe the Wound, a bleed on whoever comes back (tourniquet or heal).
  Errata                    Compounding Error: harder every turn until a stun or interrupt corrects it. Heroic: Printed
                            As Written, a shield every few turns.
  The Deep Bloom (last)     Three phases: Reaching Through, someone in the back row dragged to the front and poisoned;
                            from 60%, The Whole Network Answers, spore scribes that shield it; from 25%, What It Has
                            Learned, harder every turn.

THE BLOODSAIL RAIDER. The rule: powder kegs. Every few boss turns a swab runs in with a lit keg; kill him before he
reaches the party (two turns) or the keg goes off on his row.
  Bosun Harl Greave         Rally the Watch: while any swab his kit calls stands, he hits harder.
  Topman Yanni Sear         Drop from the Rigging: picks someone and drops on them a turn later (shield them). Heroic:
                            Cut the Lines, rigging down on a row as he drops.
  First Mate Oskar Vane     Clear the Hatchway: a sweep through the front row two turns out (brace). Heroic: No One
                            Passes, he shoves the tank back and turns on the rest until taunted.
  Captain Ruel Scuttler     Three phases: Pistol at the Belt, a shot at whoever's lowest every few turns (keep them up);
  (last)                    from 60%, Fight for the Ship, the swabs his kit calls drive him; from 25%, Sweep the Cabin
                            through the front row every few turns.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, is_taunt, tank_of, warn,
                                    unwarn)
from combat.encounters.scarlet_monastery import _not_tank, _removal


def _lowest(enc):
    pool = enc.allies()
    return min(pool, key=lambda a: a.current_health / max(1, a.health)) if pool else None


def _row_of(a):
    from combat import rows
    return rows.row_of(a)


# ====================================================================== GURBASHI ARENA
@rule("Gurbashi Arena")
class BloodForTheCrowd(BossRule):
    # Jen'shala's fight only since the 18 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights max? I do
    # want variety"): the house favourite is who the crowd came to see
    ONLY = ("Jen'shala, the House Favourite",)
    NORMAL = {"every": 5, "turns": 2, "roar": 25}
    HEROIC = {"every": 4, "turns": 2, "roar": 60}
    ATLAS_NAME = 'Blood for the Crowd'
    ATLAS = (
        ('Blood for the Crowd', "In Jen'shala's fight, every {v:every} boss turns the crowd picks out the most wounded party member for {turns:turns}. If they fall while the crowd is watching, {boss} deals {pctp:roar} more damage for the rest of the fight, for each one."),
    )

    def start(self):
        self.marked, self.left, self.roars = None, 0, 0

    def boss_turn(self):
        if self.marked is not None:
            self.left -= 1
            if self.left <= 0:
                self.marked = None
                unwarn(self.engine, "crowd")
        elif self.every(self.v("every"), 3):
            t = _lowest(self)
            if t:
                self.marked, self.left = t, self.v("turns")
                warn(self.engine, "crowd", f"The crowd wants {t.name}: keep them standing", self.left, t)
                self.say(f"The crowd picks out {t.name} and howls for blood.")
        return False

    def tick(self, actor):
        if self.marked is not None and not self.marked.is_alive():
            self.roars += 1
            self.effect_on(self.boss, "enc_roar", f"Roar of the Crowd x{self.roars}", 99,
                           stat_mods={"damage_dealt_pct": self.roars * self.v("roar")}, kind="buff")
            self.say(f"{self.marked.name} goes down and the arena roars. {self.boss.name} drinks it in.")
            self.marked = None
            unwarn(self.engine, "crowd")

    def hint(self, out):
        if self.marked is not None:
            out["defend"].append(self.marked)


@boss("Vek'tar the Unbeaten")
class VektarUnbeaten(Encounter):
    OWNS = ("Works the Body", "Plays to the Rim")
    NORMAL = {"every": 3, "per": -0.0, "soft": 0.06, "cap": 5, "rim": 0}
    HEROIC = {"every": 3, "soft": 0.15, "cap": 5, "rim": 20, "kit_damage": 2.0}
    ATLAS = (
        ('Works the Body', "Every {v:every} turns, a blow that softens the tank: each stack makes them take {pct:soft} more damage, up to {v:cap} stacks. Lasts 10 turns. A braced tank isn't hit.", {'seen': ('Worked Over',)}),
        ('Plays to the Rim', 'Each stack on the tank increases the damage {boss} deals by {pctp:rim}.', {'when': 'rim'}),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t and not braced(t):
                n = self.stack_on(t, "enc_body", "Worked Over", self.v("cap"), 10, stat="damage_taken_pct",
                                  per_stat=self.v("soft"))
                if self.v("rim"):
                    self.effect_on(self.boss, "enc_rim", "Plays to the Rim", 99,
                                   stat_mods={"damage_dealt_pct": n * self.v("rim")}, kind="buff")
                warn(self.engine, "body", f"Worked Over x{n} on {t.name}: a defensive stops it stacking", None, t)
            elif t:
                self.say(f"{t.name} covers up, and the body shots don't land.")
        return False

    def hint(self, out):
        t = tank_of(self.engine)
        e = self.effect(t, "enc_body") if t else None
        if e is not None and getattr(e, "_stacks", 0) >= 3:
            out["defend"].append(t)


@boss("Grateward Mok'tal")
class GratewardMoktal(Encounter):
    OWNS = ("The Floor Gets Hot", "Open the Vents")
    NORMAL = {"every": 4, "heat": 0.06, "vents": 0}
    HEROIC = {"every": 4, "heat": 0.16, "vents": 0.6, "vents_every": 5, "kit_damage": 1.8}
    ATLAS = (
        ('The Floor Gets Hot', 'Every {v:every} turns the grates open under one row, then the other: {dmg:heat} Fire damage every turn for 3 turns to each party member in it.'),
        ('Open the Vents', 'Every {v:vents_every} turns, a 2-turn cast. Deals {dmg:vents} Fire damage to every party member.', {'when': 'vents'}),
    )

    def start(self):
        self.row = "front"

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("vents"), "fire")
            self.say("The vents open across the whole arena floor!")
            unwarn(self.engine, "vents")
            return True
        if self.v("vents") and not self.casting() and self.every(self.v("vents_every"), 4):
            self.gather("Open the Vents", window=2)
            warn(self.engine, "vents", "Open the Vents: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            for a in [a for a in self.allies() if _row_of(a) == self.row]:
                self.effect_on(a, "enc_hot_floor", "The Floor Gets Hot", 3, kind="dot",
                               potency=self.set_damage(self.v("heat")), school="fire")
            self.say(f"The grates glow under the {self.row} row.")
            self.row = "back" if self.row == "front" else "front"
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "vents")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Rakjan the Ribcracker")
class RakjanRibcracker(Encounter):
    OWNS = ("Holds You Still", "Leans On It")
    NORMAL = {"every": 6, "turns": 2, "free": 0.06, "lean": 0.04}
    HEROIC = {"every": 5, "turns": 3, "free": 0.09, "lean": 0.3, "kit_damage": 1.8}
    ATLAS = (
        ('Holds You Still', 'Every {v:every} turns, holds a party member other than the tank: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage. Deals {dmg:lean} Physical damage to them every turn while held.', {'seen': ('Held Still',)}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            t = _not_tank(self)
            if t:
                _removal(self, t, self.v("turns"), "Held Still", "held", self.v("free"), "is held",
                         dot=self.set_damage(self.v("lean")))
                self.say(f"{self.boss.name} wraps {t.name} up and holds them still.")
                return True
        return False


@boss("Zul'gar Hammerfall")
class ZulgarHammerfall(Encounter):
    OWNS = ("Sets His Feet", "Shears the Plate")
    # on normal he picks someone other than the tank (the 18 Dec 2026 audit): Vek'tar already asks the Arena's tank
    # for the defensive, so Zul'gar's normal answer is a shield on whoever he picks
    NORMAL = {"every": 4, "blow": 0.45, "shear": 0, "tank": False}
    HEROIC = {"every": 4, "blow": 1.8, "shear": 0.4, "tank": True, "kit_damage": 1.8}
    ATLAS = (
        ('Sets His Feet', 'Every {v:every} turns, marks a party member other than the tank and brings the hammer down 2 turns later for {dmg:blow} Physical damage.', {'when': 'blow', 'seen': ('sets his feet',)}),
        ('Sets His Feet', 'On heroic he marks the tank instead.', {'when': 'tank'}),
        ('Shears the Plate', 'The blow leaves the tank taking {pct:shear} more damage for 3 turns.', {'when': 'shear', 'seen': ('Sheared Plate',)}),
    )

    def boss_turn(self):
        due = self.tele_due("feet")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("blow")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name} brings the hammer down on {t.name} for {dealt}!")
                if self.v("shear") and not braced(t):
                    self.effect_on(t, "enc_sheared", "Sheared Plate", 3, stat_mods={"damage_taken_pct": self.v("shear")})
            return True
        if not self.telegraphed("feet") and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = (tank or self.pick()) if self.v("tank") else self.pick(exclude=(tank,) if tank else ())
            if t:
                self.telegraph("feet", t, 2, f"{self.boss.name} sets his feet at {t.name}: "
                                             + ("defensive cooldown" if t is tank else "shield them"))
        return False

    def hint(self, out):
        s = self.telegraphed("feet")
        if s:
            out["defend"].append(s["target"])


@boss("Jen'shala, the House Favourite")
class JenshalaHouseFavourite(Encounter):
    OWNS = ("Breaks the Guard", "Gives the Rim a Show", "What the House Paid For")
    # Breaks the Guard only on heroic (the 18 Dec 2026 audit): Vek'tar asks the Arena's tank for the defensive, so the
    # normal fight is the pit fighters and the race
    NORMAL = {"every": 4, "guard": 0, "paid": 40, "pit": 0.06, "kit_damage": 1.25}
    HEROIC = {"every": 3, "guard": 2.0, "paid": 90, "pit": 0.1, "kit_damage": 3.0}
    ATLAS = (
        ('Breaks the Guard', 'Every {v:every} turns, marks the tank and breaks their guard 1 turn later for {dmg:guard} Physical damage.', {'when': 'guard'}),
        ('Gives the Rim a Show', 'At 60% health, two Pit-Bound Gladiators join the fight.', {'seen': ('plays to the rim',)}),
        ('What the House Paid For', 'From 25% health: deals {pctp:paid} more damage for the rest of the fight.'),
    )

    def boss_turn(self):
        due = self.tele_due("guard")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("guard")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name} breaks {t.name}'s guard for {dealt}!")
            return True
        if self.crossed(0.6, "show"):
            self.phase = 2
            self.summon("Pit-Bound Gladiator", 2, role="pit", hp=self.v("pit"), damage=0.6, row="front")
            self.say(f"{self.boss.name} plays to the rim, and the house sends two pit fighters in.")
        if self.crossed(0.25, "paid"):
            self.phase = 3
            self.effect_on(self.boss, "enc_paid", "What the House Paid For", 99,
                           stat_mods={"damage_dealt_pct": self.v("paid")}, kind="buff")
            warn(self.engine, "paid", "What the House Paid For: much harder hits, race her", None, tank_of(self.engine))
        if self.v("guard") and not self.telegraphed("guard") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("guard", t, 1, f"Breaks the Guard at {t.name}: brace")
        return False

    def hint(self, out):
        s = self.telegraphed("guard")
        if s:
            out["defend"].append(s["target"])
        out["focus"] += self.adds("pit")


# ====================================================================== THE DEEP BLOOM
@rule("The Deep Bloom")
class Spores(BossRule):
    # the Deep Bloom's own fight only since the 18 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights
    # max? I do want variety"): the spores are its breath
    ONLY = ("The Deep Bloom",)
    NORMAL = {"every": 5, "spore": 0.04}
    HEROIC = {"every": 4, "spore": 0.08}
    ATLAS_NAME = 'Spores'
    ATLAS = (
        ('Spores', "Poison. In the Deep Bloom's own fight, every {v:every} boss turns, spores settle over one row: {dmg:spore} Nature damage every turn for 5 turns to each party member in it."),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 3):
            row = random.choice(["front", "back"])
            for a in [a for a in self.allies() if _row_of(a) == row]:
                self.effect_on(a, "enc_spores", "Spores", 5, kind="dot", potency=self.set_damage(self.v("spore")),
                               school="nature", dispel="poison")
            warn(self.engine, "spores", f"Spores on the {row} row: cure the poison")
            self.say(f"The bloom breathes out, and spores settle over the {row} row.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_spores") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "spores")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_spores"):
                out["dispel"].append((a, "poison"))


@boss("The Index")
class TheIndex(Encounter):
    OWNS = ("See Also: Pain", "Cross-Reference")
    NORMAL = {"every": 5, "pain": 0.3, "cross": False}
    HEROIC = {"every": 4, "pain": 0.9, "cross": True, "kit_damage": 1.8}
    ATLAS = (
        ('See Also: Pain', 'Every {v:every} turns, a 2-turn cast at a party member. Deals {dmg:pain} Arcane damage.'),
        ('Cross-Reference', 'While a Bloom Thrall stands, See Also: Pain hits a second party member too.', {'when': 'cross'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            hit = [t] if t is not None and t.is_alive() and t in self.allies() else []
            if self.v("cross") and self.kit_adds("Bloom Thrall"):
                others = [a for a in self.allies() if a not in hit]
                if others:
                    hit.append(random.choice(others))
                    self._atlas("Cross-Reference")
            for a in hit:
                self.hit(a, self.set_damage(self.v("pain")), "arcane")
            self.say(f"See Also: Pain. It lands on {', '.join(a.name for a in hit)}.")
            unwarn(self.engine, "pain")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                self.gather("See Also: Pain", window=2, who=t)
                warn(self.engine, "pain", f"See Also: Pain at {t.name}: interrupt it", 2, t)
                return True
        return False

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("The Second Copy")
class TheSecondCopy(Encounter):
    OWNS = ("And Again", "Duplicate the Error")
    NORMAL = {"every": 4, "again": 0.35, "dup": False}
    HEROIC = {"every": 4, "again": 1.6, "dup": True, "kit_damage": 1.8}
    ATLAS = (
        ('And Again', 'Every {v:every} turns, marks the tank and repeats its blow 1 turn later for {dmg:again} Physical damage.'),
        ('Duplicate the Error', 'At 50% health, a second copy of it joins the fight.', {'when': 'dup', 'seen': ('duplicates the error',)}),
    )

    def boss_turn(self):
        due = self.tele_due("again")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("again")) // (2 if braced(t) else 1))
                self.say(f"And again: {self.boss.name} repeats its blow on {t.name} ({dealt}).")
            return True
        if self.v("dup") and self.crossed(0.5, "dup"):
            self.summon("The Second Copy", 1, role="copy", hp=0.2, damage=0.5, row="front")
            self.say(f"{self.boss.name} duplicates the error: there are two of it now.")
            return True
        if not self.telegraphed("again") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("again", t, 1, f"And Again at {t.name}: brace")
        return False

    def hint(self, out):
        s = self.telegraphed("again")
        if s:
            out["defend"].append(s["target"])
        out["focus"] += self.adds("copy")


@boss("The Scriptor")
class TheScriptor(Encounter):
    OWNS = ("Strike It Through", "Transcribe the Wound")
    NORMAL = {"every": 6, "turns": 2, "free": 0.06, "wound": 0}
    HEROIC = {"every": 5, "turns": 3, "free": 0.09, "wound": 0.2, "kit_damage": 1.8}
    ATLAS = (
        ('Strike It Through', 'Every {v:every} turns, strikes a party member other than the tank out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage.', {'seen': ('Struck Through',)}),
        ('Transcribe the Wound', 'Whoever is written back in bleeds for {dmg:wound} Physical damage every turn for 4 turns.', {'when': 'wound', 'seen': ('Transcribed Wound',)}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            t = _not_tank(self)
            if t:
                need = int(self.boss.max_health * self.v("free"))

                def back(a):
                    unwarn(self.engine, "struck")
                    if self.v("wound") and a.is_alive():
                        self.effect_on(a, "enc_transcribed", "Transcribed Wound", 4, kind="dot",
                                       potency=self.set_damage(self.v("wound")))
                self.remove(t, self.v("turns"), "Struck Through", "enc_struck", free_damage=need,
                            freed=f"{t.name} is written back in!", on_return=back)
                warn(self.engine, "struck", f"{t.name} struck through: deal {need} damage to write them back",
                     self.v("turns"), t)
                self.say(f"{self.boss.name} strikes {t.name} through.")
                return True
        return False


@boss("Errata")
class Errata(Encounter):
    OWNS = ("Compounding Error", "Printed As Written")
    NORMAL = {"per": 8, "cap": 6, "shield": 0}
    HEROIC = {"per": 25, "cap": 8, "shield": 0.08, "kit_damage": 1.8}
    ATLAS = (
        ('Compounding Error', 'Deals {pctp:per} more damage for every boss turn, up to {v:cap} stacks. A stun or interrupt resets it.'),
        ('Printed As Written', 'Every 5 turns, shields {boss} for {hp:shield}.', {'when': 'shield'}),
    )

    def start(self):
        self.err = 0
        self.boss._interruptible = True

    def boss_turn(self):
        self.err = min(self.v("cap"), self.err + 1)
        self.effect_on(self.boss, "enc_errors", f"Compounding Error x{self.err}", 99,
                       stat_mods={"damage_dealt_pct": self.err * self.v("per")}, kind="buff")
        if self.err >= 4:
            warn(self.engine, "errors", f"Compounding Error x{self.err}: stun or interrupt to correct it")
        if self.v("shield") and self.every(5, 3):
            self.effect_on(self.boss, "enc_printed", "Printed As Written", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("shield")))
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.err:
            self.err = 0
            self._strip(self.boss, "enc_errors")
            unwarn(self.engine, "errors")
            self.say(f"{actor.name} corrects the error.")

    def hint(self, out):
        if self.err >= 5:
            out["interrupt"].append(self.boss)


@boss("The Deep Bloom")
class TheDeepBloomBoss(Encounter):
    OWNS = ("Reaching Through", "The Whole Network Answers", "What It Has Learned")
    NORMAL = {"every": 5, "reach": 0.04, "shield": -0.25, "learn": 6}
    HEROIC = {"every": 4, "reach": 0.09, "shield": -0.3, "learn": 10}
    ATLAS = (
        ('Reaching Through', 'Every {v:every} turns, drags a party member from the back row to the front. Poison: {dmg:reach} Nature damage every turn for 4 turns.', {'seen': ('Reached Through',)}),
        ('The Whole Network Answers', 'At 60% health, two Spore Scribes grow out of the walls. Each one alive reduces the damage {boss} takes by {pct:shield}.'),
        ('What It Has Learned', 'From 25% health: deals {pctp:learn} more damage every turn, without limit.'),
    )

    def start(self):
        self.learned = 0

    def boss_turn(self):
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.summon("Spore Scribe", 2, role="scribe", hp=0.05, damage=0.4, row="front")
            self.say("The whole network answers: spore scribes grow out of the walls to shield it.")
            return True
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"{self.boss.name} has learned enough.")
        if self.phase == 3:
            self.learned += 1
            self.effect_on(self.boss, "enc_learned", f"What It Has Learned x{self.learned}", 99,
                           stat_mods={"damage_dealt_pct": self.learned * self.v("learn")}, kind="buff")
            warn(self.engine, "learned", f"What It Has Learned: harder every turn ({self.learned})")
        if self.every(self.v("every"), 2):
            back = [a for a in self.allies() if _row_of(a) == "back"]
            t = random.choice(back) if back else self.pick()
            if t:
                self.effect_on(t, "enc_reached", "Reached Through", 2, stat_mods={"forced_front": 1})
                self.effect_on(t, "enc_reach_poison", "Bloom Venom", 4, kind="dot",
                               potency=self.set_damage(self.v("reach")), school="nature", dispel="poison")
                self.say(f"Something reaches through the wall and drags {t.name} forward.")
                return True
        return False

    def tick(self, actor):
        s = self.adds("scribe")
        if s and self.boss.is_alive():
            self.effect_on(self.boss, "enc_network", "The Network", 99,
                           stat_mods={"damage_taken_pct": max(-0.6, len(s) * self.v("shield"))}, kind="buff")
        elif self.effect(self.boss, "enc_network"):
            self._strip(self.boss, "enc_network")

    def hint(self, out):
        out["focus"] += self.adds("scribe")
        for a in self.allies():
            if self.effect(a, "enc_reach_poison"):
                out["dispel"].append((a, "poison"))


# ====================================================================== THE BLOODSAIL RAIDER (and its Hold)
@rule("The Bloodsail Raider", "The Raider's Hold")
class PowderKegs(BossRule):
    NORMAL = {"every": 6, "hp": 0.04, "boom": 0.25}
    HEROIC = {"every": 5, "hp": 0.04, "boom": 0.55}
    ATLAS_NAME = 'Powder Kegs'
    ATLAS = (
        ('Powder Kegs', "Every {v:every} boss turns a Bloodsail Swab runs in with a lit keg. If he's still alive 2 turns later the keg goes off on one row for {dmg:boom} Fire damage to each party member in it."),
    )

    def start(self):
        self.kegs = {}

    def boss_turn(self):
        for k in list(self.kegs):
            if not k.is_alive():
                self.kegs.pop(k)
                continue
            self.kegs[k] -= 1
            if self.kegs[k] <= 0:
                self.kegs.pop(k)
                k.current_health = 0
                row = random.choice(["front", "back"])
                self.hit_all(self.v("boom"), "fire", pool=[a for a in self.allies() if _row_of(a) == row])
                self.say(f"The keg goes off on the {row} row!")
        if self.every(self.v("every"), 3):
            got = self.summon("Bloodsail Swab", 1, role="keg", hp=self.v("hp"), damage=0.3, row="front")
            for g in got:
                self.kegs[g] = 2
            if got:
                warn(self.engine, "keg", "A swab with a lit keg: kill him in 2 turns", 2)
                self.say("A swab comes running with a lit powder keg!")
        if not self.kegs:
            unwarn(self.engine, "keg")
        return False

    def hint(self, out):
        out["focus"] = [k for k in self.kegs if k.is_alive()] + out["focus"]


@boss("Bosun Harl Greave")
class BosunHarlGreave(Encounter):
    OWNS = ("Rally the Watch",)
    NORMAL = {"per": 10, "kit_damage": 0.9}
    HEROIC = {"per": 15, "kit_damage": 0.85}
    ATLAS = (
        ('Rally the Watch', 'Each Bloodsail Swab alive increases the damage {boss} deals by {pctp:per}.'),
    )

    def tick(self, actor):
        n = len(self.kit_adds("Bloodsail Swab"))
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_rally", "Rally the Watch", 99, stat_mods={"damage_dealt_pct": n * self.v("per")},
                           kind="buff")
        elif self.effect(self.boss, "enc_rally"):
            self._strip(self.boss, "enc_rally")

    def hint(self, out):
        out["focus"] += self.kit_adds("Bloodsail Swab")


@boss("Topman Yanni Sear")
class TopmanYanniSear(Encounter):
    OWNS = ("Drop from the Rigging", "Cut the Lines")
    NORMAL = {"every": 4, "drop": 0.35, "lines": 0.1}
    HEROIC = {"every": 4, "drop": 0.6, "lines": 0.15}
    ATLAS = (
        ('Drop from the Rigging', 'Every {v:every} turns, marks a party member other than the tank and drops on them 1 turn later for {dmg:drop} Physical damage.'),
        ('Cut the Lines', 'As he drops, rigging comes down on that row for {dmg:lines} Physical damage to each party member in it.', {'when': 'lines'}),
    )

    def boss_turn(self):
        due = self.tele_due("drop")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("drop")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name} drops out of the rigging onto {t.name} ({dealt})!")
                if self.v("lines"):
                    self.hit_all(self.v("lines"), pool=[a for a in self.allies() if _row_of(a) == _row_of(t)])
                    self._atlas("Cut the Lines")
            return True
        if not self.telegraphed("drop") and self.every(self.v("every"), 2):
            t = _not_tank(self)
            if t:
                self.telegraph("drop", t, 1, f"Drop from the Rigging at {t.name}: shield them")
        return False

    def hint(self, out):
        s = self.telegraphed("drop")
        if s:
            out["defend"].append(s["target"])


@boss("First Mate Oskar Vane")
class FirstMateOskarVane(Encounter):
    OWNS = ("Clear the Hatchway", "No One Passes")
    NORMAL = {"every": 4, "sweep": 0.3, "shove": True}
    HEROIC = {"every": 4, "sweep": 0.6, "shove": True}
    ATLAS = (
        ('Clear the Hatchway', 'Every {v:every} turns, after a 2-turn warning, sweeps the front row for {dmg:sweep} Physical damage.'),
        ('No One Passes', 'Every 6 turns, shoves the tank back and turns on the rest of the party until taunted.', {'when': 'shove', 'seen': ('Shoved Back',)}),
    )

    def start(self):
        self.shoved = None

    def boss_turn(self):
        if self.tele_due("hatch"):
            self.hit_all(self.v("sweep"), braced_halves=True,
                         pool=[a for a in self.allies() if _row_of(a) == "front"])
            self.say("\"Clear the hatchway!\" The front row is swept.")
            return True
        if self.v("shove") and self.shoved is None and self.every(6, 5):
            t = tank_of(self.engine)
            if t:
                self.shoved = t
                self.effect_on(t, "enc_no_pass", "Shoved Back", 99, stat_mods={"forced_back": 1})
                self.engine.threat_tables.setdefault(self.boss, {})[t] = 0
                self.engine._aggro.pop(self.boss, None)
                warn(self.engine, "nopass", f"{t.name} shoved back: taunt him", None, t)
                return True
        if not self.telegraphed("hatch") and self.every(self.v("every"), 2):
            self.telegraph("hatch", None, 2, "Clear the Hatchway on the front row: brace")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and self.shoved is not None and is_taunt(ability):
            self._strip(self.shoved, "enc_no_pass")
            self.shoved = None
            unwarn(self.engine, "nopass")

    def hint(self, out):
        if self.telegraphed("hatch"):
            out["defend"] += [a for a in self.allies() if _row_of(a) == "front"]
        if self.shoved is not None:
            out["taunt"] = self.boss


@boss("Captain Ruel Scuttler")
class CaptainRuelScuttler(Encounter):
    OWNS = ("Pistol at the Belt", "Fight for the Ship", "Sweep the Cabin")
    NORMAL = {"shot_every": 4, "shot": 0.3, "per": 15, "sweep": 0.15, "sweep_every": 3}
    HEROIC = {"shot_every": 3, "shot": 0.65, "per": 25, "sweep": 0.35, "sweep_every": 3}
    ATLAS = (
        ('Pistol at the Belt', 'Every {v:shot_every} turns, shoots the most wounded party member for {dmg:shot} Physical damage.', {'seen': ('pistol at his belt',)}),
        ('Fight for the Ship', 'From 60% health: each Bloodsail Swab alive increases the damage {boss} deals by {pctp:per}.'),
        ('Sweep the Cabin', 'From 25% health, every {v:sweep_every} turns: deals {dmg:sweep} Physical damage to each party member in the front row.', {'seen': ('sweeps the cabin',)}),
    )

    def boss_turn(self):
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say("\"Fight for the ship!\"")
        if self.crossed(0.25, "p3"):
            self.phase = 3
        if self.phase == 3 and self.every(self.v("sweep_every"), 1):
            self.hit_all(self.v("sweep"), pool=[a for a in self.allies() if _row_of(a) == "front"])
            self.say(f"{self.boss.name} sweeps the cabin with his cutlass.")
            return True
        if self.every(self.v("shot_every"), 2):
            t = _lowest(self)
            if t:
                dealt = self.hit(t, self.set_damage(self.v("shot")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name} draws the pistol at his belt and shoots {t.name} ({dealt}).")
                return True
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Bloodsail Swab")) if self.phase >= 2 else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_ship", "Fight for the Ship", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per")}, kind="buff")
        elif self.effect(self.boss, "enc_ship"):
            self._strip(self.boss, "enc_ship")

    def hint(self, out):
        if self.phase >= 2:
            out["focus"] += self.kit_adds("Bloodsail Swab")
