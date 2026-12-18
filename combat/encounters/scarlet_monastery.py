"""
Scarlet Monastery (30-42): four wings, four dungeons (one entrance each off the grounds). docs/encounter_rollout.md,
batch 3. Each wing has its own rule and its own finale.

GRAVEYARD (30-32). The rule: the unquiet graves, in the Fallen Champion's fight (the 17 Dec 2026 audit put each wing's
rule in one or two fights). Every few boss turns the dead claw up out of the ground; leave one
standing three turns and it feeds the boss.
  Interrogator Maelis       Tell Me Everything: gathered on someone; if it lands they're on the rack, out of the fight,
                            until the party hurts him enough (interrupt it). Heroic: Searing Brand on whoever's racked.
  Ironspine                 Graveyard Poison: a poison on the tank that stacks (cure it). Heroic: Bonequake, two turns
                            out, on everyone.
  Azshir the Sleepless      Terrify: someone frozen in fear for a turn (a magic dispel frees them; never the healer on
                            normal). Heroic: two at a time, and Siphon Soul, gathered (interrupt it).
  The Fallen Champion       Shield of the Tomb: for two turns weapons barely scratch him, spells still burn (casters
                            carry it). Heroic: Executioner's Swing at whoever's lowest a turn later.
  Bloodmage Thalnos (last)  Two light phases: Blood Curse (remove it); from 25%, The Blood Boils on everyone, hotter
                            every turn (a race). Heroic: from 60%, Flame Nova, gathered (interrupt it).

LIBRARY (33-36). The rule: heresy, in Inquisitor Rook's fight. Every few boss turns the Inquisition brands someone a heretic, and the whole room
hits them harder until a magic dispel takes the brand off.
  Inquisitor Vellan Rook    Consecrated Floor: the front row burns for two turns, a turn's warning. Heroic: Burn the
                            Heretic, the branded one takes a heavy hit when the brand lands.
  Houndmaster Loksey        Set the Dogs: the hounds his kit calls go for someone until the tank taunts them off.
                            Heroic: Let Them Feed, every hound alive drives him harder.
  Archivist Dana Mercer     Hush: gathered; if it lands every caster is silenced for two turns (interrupt it). Heroic:
                            The Whole Stack Comes Down, a shelf on a row two turns out.
  Curator Halbrecht         Under Glass: someone cased out of the fight until the party breaks it with damage. Heroic:
                            the monks his kit calls guard him while they stand.
  Arcanist Doan (last)      Three phases: Polymorph on the healer (a magic dispel ends it); from 60%, Silence of the
                            Stacks on the casters every few turns; from 25%, Shielded by Pages (break it). Heroic: the
                            Polymorph is gathered (interrupt it), and Detonation, gathered, from 25%.

ARMORY (36-39). The rule: the drill, in Sergeant Major Brennan's fight. Every few boss turns the boss switches stance, announced: Offensive (hits much
harder: defensives up) and Defensive (takes much less: hold the burst).
  Sergeant Major Brennan    Fall In: while any trainee his kit calls stands, he's drilling them and hits harder.
  Quartermaster Ellison     Crate Drop: crates on a row two turns out (brace). Heroic: Pinned Under the Stock, someone
                            pinned out of the fight until the party hurts him enough.
  Smithmaster Bellweather   Temper: for two turns her plate shrugs off weapons; spells still bite. Heroic: Molten Slag
                            on a row as she tempers.
  Master-at-Arms Pike       Disarm: a blow at the tank's weapon a turn out; unbraced, they hit for half and take more
                            for two turns. Heroic: Riposte, weapon hits on him are turned back while he's disarmed them.
  Herod (last)              Three phases: Rushing Charge at someone a turn out (shield them); from 60%, Whirlwind
                            through the front row every few turns; from 25%, Bladestorm, much harder hits (brace, race).

CATHEDRAL (39-42). The rule: the faithful, in the two brothers' fights (Thorne's and Ashe's). In those a Scarlet Chaplain stands at the boss's side and heals them
every turn while he lives. Kill the chaplain.
  Brother Garrick Thorne    Entangling Roots: someone held fast for a turn (a magic dispel frees them; never the healer
                            on normal). Heroic: two at a time, and Bramble Eruption under a row as they're rooted.
  Captain Elric Stane       Shield Wall: three turns of taking almost nothing, announced (hold the burst). Heroic:
                            every centurion his kit calls holds the line with him (they take a share).
  High Inquisitor Aldric    Grave Grip: someone dragged half into the grave, out of the fight until the party hurts him
                            enough. Heroic: Curse of Blood on the party as he grips (remove it).
  Brother Corwin Ashe       Sermon of the Nave: gathered on everyone (interrupt it). Heroic: Shield of Faith as he
                            starts preaching.
  Scarlet Commander Mograine Divine Shield: at half health, two turns of taking nothing (hold the burst), and
                            Consecration under the front row.
  High Inquisitor Whitemane (last) Three phases: Deep Sleep, gathered (interrupt it): two asleep on normal (never the
                            healer), the whole party on heroic; from 50%, Arise, My
                            Champion: her commander rises at her side; from 25%, Scarlet Resurrection, a big heal,
                            gathered (interrupt it).
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, is_offensive, is_spell,
                                    is_taunt, shielded, tank_of, warn, unwarn)


def _removal(enc, t, turns, label, eid, free, text, dot=0, school="physical"):
    need = int(enc.boss.max_health * free)
    enc.remove(t, turns, label, eid, dot=dot, school=school, free_damage=need,
               freed=f"{t.name} breaks free of {enc.boss.name}!", on_return=lambda a, k=eid: unwarn(enc.engine, k))
    warn(enc.engine, eid, f"{t.name} {text}: deal {need} damage to free them", turns, t)
    return need


def _not_tank(enc):
    tank = tank_of(enc.engine)
    return enc.pick(exclude=(tank,) if tank else ())


def _some(enc, n):
    """Up to `n` of the party for a hold (a fear, roots, a freeze). On normal the healer is spared: ignoring a mechanic
    on normal should hurt, not wipe the run, and a held healer at these levels is a wipe."""
    pool = enc.allies()
    if not enc.heroic:
        h = healer_of(enc.engine, pool)
        pool = [a for a in pool if a is not h] or pool
    return random.sample(pool, min(n, len(pool)))


# ====================================================================== GRAVEYARD
@rule("Scarlet Monastery: Graveyard")
class UnquietGraves(BossRule):
    # the Fallen Champion's fight only: the tomb is his
    # (the 17 Dec 2026 audit; Kyle: "for teaching maybe about 25-30% of the fights max? I do want variety")
    ONLY = ("The Fallen Champion",)
    NORMAL = {"every": 6, "hp": 0.04, "feed": 15}
    HEROIC = {"every": 6, "hp": 0.04, "feed": 20}
    ATLAS_NAME = 'The Unquiet Graves'
    ATLAS = (
        ('The Unquiet Graves', "In the Fallen Champion's fight, every {v:every} boss turns an Anguished Dead claws out of the ground. If it's still standing 3 turns later it sinks into {boss}, who deals {pctp:feed} more damage for each one taken, for the rest of the fight."),
    )

    def start(self):
        self.risen = {}
        self.fed = 0

    def boss_turn(self):
        for add in list(self.risen):
            if not add.is_alive():
                self.risen.pop(add)
                continue
            self.risen[add] -= 1
            if self.risen[add] <= 0:
                self.risen.pop(add)
                add.current_health = 0
                self.fed += 1
                self.effect_on(self.boss, "enc_fed", f"Fed by the Dead x{self.fed}", 99,
                               stat_mods={"damage_dealt_pct": self.fed * self.v("feed")}, kind="buff")
                self.say(f"An Anguished Dead sinks back into the earth and into {self.boss.name}.")
        if self.every(self.v("every"), 3):
            got = self.summon("Anguished Dead", 1, role="dead", hp=self.v("hp"), damage=0.4, row="front")
            for g in got:
                self.risen[g] = 3
            if got:
                warn(self.engine, "dead", "An Anguished Dead: kill it within 3 turns or it feeds the boss", 3)
                self.say("The ground splits and an Anguished Dead claws its way up.")
        if not self.risen:
            unwarn(self.engine, "dead")
        return False

    def hint(self, out):
        out["focus"] += [a for a in self.risen if a.is_alive()]


@boss("Interrogator Maelis")
class InterrogatorMaelis(Encounter):
    OWNS = ("Tell Me Everything", "Searing Brand", "The Rack")
    NORMAL = {"every": 5, "turns": 2, "free": 0.06, "brand": 0}
    HEROIC = {"every": 5, "turns": 2, "free": 0.07, "brand": 0.05, "kit_damage": 0.65}
    ATLAS = (
        ('Tell Me Everything', "Every {v:every} turns, a 2-turn cast at a party member other than the tank. When it lands they're put on the rack: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage."),
        ('Searing Brand', 'Whoever is on the rack burns for {dmg:brand} Fire damage every turn.', {'when': 'brand'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                _removal(self, t, self.v("turns"), "On the Rack", "rack", self.v("free"), "is on the rack",
                         dot=self.set_damage(self.v("brand")) if self.v("brand") else 0, school="fire")
                if self.v("brand"):
                    self._atlas("Searing Brand")
                self.say(f"\"Tell me everything.\" {t.name} is strapped to the rack.")
            return True
        if not self.casting() and not self.removed and self.every(self.v("every"), 2):
            t = _not_tank(self)
            if t:
                self.gather("Tell Me Everything", window=2, who=t)
                warn(self.engine, "tell", f"Tell Me Everything at {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "tell")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Ironspine")
class Ironspine(Encounter):
    OWNS = ("Graveyard Poison", "Bonequake")
    NORMAL = {"every": 3, "poison": 0.03, "cap": 4, "quake": 0}
    HEROIC = {"every": 3, "poison": 0.04, "cap": 4, "quake": 0.3, "quake_every": 6}
    ATLAS = (
        ('Graveyard Poison', 'Poison. Stacks on the tank every {v:every} turns: deals {dmg:poison} Nature damage every turn per stack, up to {v:cap} stacks. Lasts 8 turns.'),
        ('Bonequake', 'Every {v:quake_every} turns, after a 2-turn warning, deals {dmg:quake} Physical damage to every party member.', {'when': 'quake'}),
    )

    def boss_turn(self):
        if self.tele_due("quake"):
            self.hit_all(self.v("quake"), braced_halves=True)
            self.say("Bonequake! The graveyard heaves under everyone.")
            return True
        if self.v("quake") and not self.telegraphed("quake") and self.every(self.v("quake_every"), 4):
            self.telegraph("quake", None, 2, "Bonequake on everyone: brace, heal ahead")
            return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                n = self.stack_on(t, "enc_gy_poison", "Graveyard Poison", self.v("cap"), 8, power=self.v("poison"),
                                  school="nature", dispel="poison")
                warn(self.engine, "gypoison", f"Graveyard Poison x{n} on {t.name}: cure the poison", None, t)
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_gy_poison") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "gypoison")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_gy_poison")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "poison"))
        if self.telegraphed("quake"):
            out["defend"] += self.allies()


@boss("Azshir the Sleepless")
class AzshirSleepless(Encounter):
    OWNS = ("Terrify", "Siphon Soul")
    NORMAL = {"every": 5, "fear": 1, "count": 1, "siphon": 0}
    HEROIC = {"every": 6, "fear": 1, "count": 2, "siphon": 0.08, "siphon_every": 6, "kit_damage": 0.55}
    ATLAS = (
        ('Terrify', 'Magic. Every {v:every} turns, freezes party members in fear for {turns:fear}, {v:count} at a time.'),
        ('Siphon Soul', 'Every {v:siphon_every} turns, a 2-turn cast. Deals {dmg:0.1} Shadow damage to every party member and heals {boss} for {hp:siphon}.', {'when': 'siphon'}),
    )

    def boss_turn(self):
        if self.gathered():
            amt = int(self.boss.max_health * self.v("siphon"))
            self.boss.heal(amt)
            self.hit_all(0.1, "shadow")
            self.say(f"{self.boss.name}'s Siphon Soul drags the life out of the party (+{amt}).")
            unwarn(self.engine, "siphon")
            return True
        if self.v("siphon") and not self.casting() and self.every(self.v("siphon_every"), 4):
            self.gather("Siphon Soul", window=2)
            warn(self.engine, "siphon", "Siphon Soul: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            for t in _some(self, self.v("count")):
                self.effect_on(t, "enc_terrify", "Terrified", self.v("fear"), is_stun=True, dispel="magic")
            warn(self.engine, "terrify", "Terrified: a magic dispel frees them", self.v("fear"))
            self.say(f"{self.boss.name} screams, and terror takes hold.")
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "siphon")
        if not any(self.effect(a, "enc_terrify") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "terrify")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_terrify"):
                out["dispel"].append((a, "magic"))


@boss("The Fallen Champion")
class FallenChampion(Encounter):
    OWNS = ("Shield of the Tomb", "Executioner's Swing")
    NORMAL = {"every": 5, "turns": 2, "swing": 0}
    HEROIC = {"every": 4, "turns": 2, "swing": 0.8, "swing_every": 4, "kit_damage": 0.7}
    ATLAS = (
        ('Shield of the Tomb', 'Every {v:every} turns, reduces the physical damage he takes by 80% for {turns:turns}.'),
        ("Executioner's Swing", 'Every {v:swing_every} turns, marks the most wounded party member and strikes 1 turn later for {dmg:swing} Physical damage.', {'when': 'swing'}),
    )

    def start(self):
        self.shield = 0

    def boss_turn(self):
        due = self.tele_due("swing")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("swing")) // (2 if braced(t) else 1))
                self.say(f"The Executioner's Swing falls on {t.name} for {dealt}!")
            return True
        if self.shield:
            self.shield -= 1
            if not self.shield:
                self._strip(self.boss, "enc_tomb_shield")
                unwarn(self.engine, "tomb")
        if self.v("swing") and not self.telegraphed("swing") and self.every(self.v("swing_every"), 3):
            pool = self.allies()
            if pool:
                t = min(pool, key=lambda a: a.current_health / max(1, a.health))
                self.telegraph("swing", t, 1, f"Executioner's Swing at {t.name}: top them up or shield them")
        if not self.shield and self.every(self.v("every"), 2):
            self.shield = self.v("turns")
            self.effect_on(self.boss, "enc_tomb_shield", "Shield of the Tomb", 99, kind="buff",
                           stat_mods={"physical_damage_taken_pct": -80})
            warn(self.engine, "tomb", "Shield of the Tomb: weapons barely scratch him, spells burn", self.shield)
            self.say(f"{self.boss.name} raises the Shield of the Tomb. Steel won't touch him; spells will.")
            return True
        return False

    def hint(self, out):
        s = self.telegraphed("swing")
        if s:
            out["defend"].append(s["target"])


@boss("Bloodmage Thalnos")
class BloodmageThalnos(Encounter):
    OWNS = ("Blood Curse", "Flame Nova", "The Blood Boils")
    # Flame Nova only on heroic (the 17 Dec 2026 audit): Maelis already asks the Graveyard for its interrupt, and the
    # normal fight is the two light phases, the curse and the boiling
    NORMAL = {"curse_every": 4, "curse": 0.03, "nova": 0, "nova_every": 4, "boil": 0.03}
    HEROIC = {"curse_every": 4, "curse": 0.05, "nova": 0.6, "nova_every": 4, "boil": 0.06, "kit_damage": 0.65}
    ATLAS = (
        ('Blood Curse', 'Curse. Every {v:curse_every} turns, stacks on two party members: deals {dmg:curse} Shadow damage every turn per stack, up to 3 stacks. Lasts 6 turns.'),
        ('Flame Nova', 'From 60% health: a 2-turn cast every {v:nova_every} turns. Deals {dmg:nova} Fire damage to every party member.', {'when': 'nova'}),
        ('The Blood Boils', 'From 25% health: deals Fire damage to every party member every turn, starting at {dmg:boil} and rising by that much each turn, up to five times as much.'),
    )

    def start(self):
        self.boil = 0

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("nova"), "fire")
            self.say(f"{self.boss.name}'s Flame Nova engulfs the party!")
            unwarn(self.engine, "nova")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"{self.boss.name}'s hands catch fire.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"\"The blood boils!\" Every one of you starts to burn from the inside.")
        if self.phase == 3:
            self.boil += 1
            self.hit_all(self.v("boil") * min(self.boil, 5), "fire")
            warn(self.engine, "boil", f"The Blood Boils: hotter every turn ({self.boil})")
        if self.v("nova") and self.phase == 2 and not self.casting() and self.every(self.v("nova_every"), 1):
            self.gather("Flame Nova", window=2)
            warn(self.engine, "nova", "Flame Nova: interrupt it", 2)
            return True
        if self.every(self.v("curse_every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                self.stack_on(t, "enc_blood_curse", "Blood Curse", 3, 6, power=self.v("curse"), school="shadow",
                              dispel="curse")
            warn(self.engine, "bcurse", "Blood Curse: remove the curse")
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "nova")
        if not any(self.effect(a, "enc_blood_curse") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "bcurse")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_blood_curse"):
                out["dispel"].append((a, "curse"))


# ====================================================================== LIBRARY
@rule("Scarlet Monastery: Library")
class Heresy(BossRule):
    # Inquisitor Rook's fight only: it's his brand, and his heroic Burn the Heretic feeds on it
    # (the 17 Dec 2026 audit; Kyle: "for teaching maybe about 25-30% of the fights max? I do want variety")
    ONLY = ("Inquisitor Vellan Rook",)
    NORMAL = {"every": 5, "brand": 0.25, "turns": 4}
    HEROIC = {"every": 5, "brand": 0.3, "turns": 4}
    ATLAS_NAME = 'Heresy'
    ATLAS = (
        ('Heresy', "Magic. In Inquisitor Rook's fight, every {v:every} boss turns, brands a party member a heretic for {turns:turns}: they take {pct:brand} more damage."),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2) and not any(self.effect(a, "enc_heresy") for a in self.allies()):
            t = self.pick()
            if t:
                self.effect_on(t, "enc_heresy", "Branded a Heretic", self.v("turns"),
                               stat_mods={"damage_taken_pct": self.v("brand")}, dispel="magic")
                warn(self.engine, "heresy", f"{t.name} branded a Heretic: dispel the magic", self.v("turns"), t)
                self.say(f"The Inquisition brands {t.name} a heretic. The whole room hits them harder.")
                b = next((s for s in self.engine._encounters if isinstance(s, InquisitorVellanRook)), None)
                if b is not None and b.v("burn"):
                    dealt = self.hit(t, self.set_damage(b.v("burn")), "holy")
                    b._atlas("Burn the Heretic")
                    self.say(f"\"Burn the heretic!\" ({dealt})")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_heresy") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "heresy")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_heresy"):
                out["dispel"].append((a, "magic"))


@boss("Inquisitor Vellan Rook")
class InquisitorVellanRook(Encounter):
    OWNS = ("Consecrated Floor", "Burn the Heretic")
    NORMAL = {"every": 4, "floor": 0.06, "burn": 0}
    HEROIC = {"every": 4, "floor": 0.18, "burn": 0.5}
    ATLAS = (
        ('Consecrated Floor', 'Every {v:every} turns, after a 1-turn warning, burns the front row for {dmg:floor} Holy damage every turn for 2 turns.'),
        ('Burn the Heretic', 'When a heretic is branded, deals {dmg:burn} Holy damage to them.', {'when': 'burn'}),
    )

    def boss_turn(self):
        if self.tele_due("floor"):
            from combat import rows
            for a in [a for a in self.allies() if rows.row_of(a) == "front"]:
                self.effect_on(a, "enc_consecrated", "Consecrated Floor", 2, kind="dot",
                               potency=self.set_damage(self.v("floor")), school="holy")
            self.say("The front row's floor flares white: Consecrated Floor.")
            return True
        if not self.telegraphed("floor") and self.every(self.v("every"), 2):
            self.telegraph("floor", None, 1, "Consecrated Floor under the front row: shields and heals")
        return False


@boss("Houndmaster Loksey")
class HoundmasterLoksey(Encounter):
    OWNS = ("Set the Dogs", "Let Them Feed")
    NORMAL = {"every": 5, "per": 0}
    HEROIC = {"every": 3, "per": 35, "kit_damage": 1.5}
    ATLAS = (
        ('Set the Dogs', 'Every {v:every} turns, sends his Scarlet Tracking Hounds after a party member other than the tank.'),
        ('Let Them Feed', 'Each Scarlet Tracking Hound alive increases the damage {boss} deals by {pctp:per}.', {'when': 'per'}),
    )

    def start(self):
        self.prey = None

    def boss_turn(self):
        hounds = self.kit_adds("Scarlet Tracking Hound")
        if hounds and self.every(self.v("every"), 2):
            t = _not_tank(self)
            if t:
                self.prey = t
                for h in hounds:
                    self.fixate(h, t)
                warn(self.engine, "dogs", f"The hounds are on {t.name}: taunt them off", None, t)
                self.say(f"\"Set the dogs on {t.name}!\"")
                return True
        return False

    def tick(self, actor):
        hounds = self.kit_adds("Scarlet Tracking Hound")
        if not hounds:
            self.prey = None
            unwarn(self.engine, "dogs")
        n = len(hounds) if self.v("per") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_feed", "Let Them Feed", 99, stat_mods={"damage_dealt_pct": n * self.v("per")},
                           kind="buff")
        elif self.effect(self.boss, "enc_feed"):
            self._strip(self.boss, "enc_feed")

    def hint(self, out):
        out["focus"] += self.kit_adds("Scarlet Tracking Hound")
        if self.prey is not None:
            h = self.kit_adds("Scarlet Tracking Hound")
            if h:
                out["taunt"] = h[0]


@boss("Archivist Dana Mercer")
class ArchivistDanaMercer(Encounter):
    OWNS = ("Hush", "The Whole Stack Comes Down")
    NORMAL = {"every": 5, "hush": 2, "stack": 0}
    HEROIC = {"every": 4, "hush": 3, "stack": 0.9, "stack_every": 5, "kit_damage": 1.5}
    ATLAS = (
        ('Hush', 'Every {v:every} turns, a 2-turn cast. Silences every spellcaster in the party for {turns:hush}.'),
        ('The Whole Stack Comes Down', 'Every {v:stack_every} turns, marks one row and brings a shelf down on it 2 turns later for {dmg:stack} Physical damage to each party member in it.', {'when': 'stack'}),
    )

    def boss_turn(self):
        if self.gathered():
            h = healer_of(self.engine, self.allies())
            for a in self.allies():
                if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3:
                    self.effect_on(a, "enc_hush", "Hushed", self.v("hush"), stat_mods={"silenced": 1})
            self.say(f"\"Hush.\" {self.boss.name}'s word lands and every caster's voice is gone.")
            unwarn(self.engine, "hush")
            return True
        due = self.tele_due("stack")
        if due:
            from combat import rows
            self.hit_all(self.v("stack"), braced_halves=True,
                         pool=[a for a in self.allies() if rows.row_of(a) == due["row"]])
            self.say(f"The whole stack comes down on the {due['row']} row!")
            return True
        if self.v("stack") and not self.telegraphed("stack") and self.every(self.v("stack_every"), 4):
            row = random.choice(["front", "back"])
            self.telegraph("stack", None, 2, f"A shelf is coming down on the {row} row: brace")
            self.__dict__["_tele"]["stack"]["row"] = row
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Hush", window=2)
            warn(self.engine, "hush", "Hush: interrupt it or every caster is silenced", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "hush")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Curator Halbrecht")
class CuratorHalbrecht(Encounter):
    OWNS = ("Under Glass",)
    NORMAL = {"every": 6, "turns": 2, "free": 0.06, "guard": 0}
    HEROIC = {"every": 6, "turns": 2, "free": 0.05, "guard": -0.12, "kit_damage": 0.55}
    ATLAS = (
        ('Under Glass', 'Every {v:every} turns, seals a party member other than the tank under glass: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage.'),
        ('Gallery Guards', 'Each Scarlet Monk alive reduces the damage {boss} takes by {pct:guard}, up to 60%.', {'when': 'guard'}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            t = _not_tank(self)
            if t:
                _removal(self, t, self.v("turns"), "Under Glass", "glass", self.v("free"), "is under glass")
                self.say(f"\"Do not touch.\" {t.name} is sealed under glass.")
                return True
        return False

    def tick(self, actor):
        monks = self.kit_adds("Scarlet Monk") if self.v("guard") else []
        if monks and self.boss.is_alive():
            self.effect_on(self.boss, "enc_gallery", "Gallery Guards", 99,
                           stat_mods={"damage_taken_pct": max(-0.6, len(monks) * self.v("guard"))}, kind="buff")
        elif self.effect(self.boss, "enc_gallery"):
            self._strip(self.boss, "enc_gallery")

    def hint(self, out):
        if self.v("guard"):
            out["focus"] += self.kit_adds("Scarlet Monk")


@boss("Arcanist Doan")
class ArcanistDoan(Encounter):
    OWNS = ("Polymorph", "Silence of the Stacks", "Detonation", "Shielded by Pages")
    # on normal the Polymorph lands without a cast and there's no Detonation (the 17 Dec 2026 audit): Mercer already
    # asks the Library for its interrupt, so Doan's normal answers are the magic dispel and breaking the pages
    NORMAL = {"every": 5, "sheep": 2, "silence_every": 4, "pages": 0.08, "boom": 0, "cast": False}
    HEROIC = {"every": 4, "sheep": 3, "silence_every": 3, "pages": 0.12, "boom": 0.9, "cast": True}
    ATLAS = (
        ('Polymorph', 'Every {v:every} turns, turns the healer into a sheep for {turns:sheep}. Magic.', {'seen': ('turned into a sheep',)}),
        ('Silence of the Stacks', 'From 60% health, every {v:silence_every} turns: silences every spellcaster in the party for 1 turn.'),
        ('Shielded by Pages', 'At 25% health, shields {boss} for {hp:pages}.'),
        ('Detonation', 'From 25% health: a 2-turn cast every 3 turns. Deals {dmg:boom} Arcane damage to every party member.', {'when': 'boom'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            if held.get("name") == "Detonation":
                self.hit_all(self.v("boom"), "arcane")
                self.say(f"Detonation! Arcane fire tears through the whole party.")
            else:
                t = held.get("who")
                if t is not None and t.is_alive() and t in self.allies():
                    self.effect_on(t, "enc_sheep", "Polymorphed", self.v("sheep"), is_stun=True, dispel="magic")
                    warn(self.engine, "sheep", f"{t.name} polymorphed: a magic dispel ends it", self.v("sheep"), t)
                    self.say(f"{t.name} is turned into a sheep.")
            unwarn(self.engine, "doan")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.effect_on(self.boss, "enc_pages", "Shielded by Pages", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("pages")))
            self.say(f"Pages whirl up around {self.boss.name}." + (" He's getting ready to detonate." if self.v("boom") else ""))
        if self.v("boom") and self.phase == 3 and not self.casting() and self.every(3, 1):
            self.gather("Detonation", window=2)
            warn(self.engine, "doan", "Detonation: interrupt it", 2)
            return True
        if self.phase >= 2 and self.every(self.v("silence_every"), 1):
            for a in self.allies():
                if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3:
                    self.effect_on(a, "enc_stacks_silence", "Silence of the Stacks", 1, stat_mods={"silenced": 1})
            self.say("Silence of the Stacks: every caster loses their voice for a turn.")
        if not self.v("cast") and self.phase == 1 and self.every(self.v("every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_sheep", "Polymorphed", self.v("sheep"), is_stun=True, dispel="magic")
                warn(self.engine, "sheep", f"{t.name} polymorphed: a magic dispel ends it", self.v("sheep"), t)
                self.say(f"{t.name} is turned into a sheep.")
                return True
        if self.v("cast") and self.phase == 1 and not self.casting() and self.every(self.v("every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.gather("Polymorph", window=2, who=t)
                warn(self.engine, "doan", f"Polymorph at {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_sheep") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "sheep")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_sheep"):
                out["dispel"].append((a, "magic"))


# ====================================================================== ARMORY
@rule("Scarlet Monastery: Armory")
class TheDrill(BossRule):
    # Sergeant Major Brennan's fight only: he runs the drill
    # (the 17 Dec 2026 audit; Kyle: "for teaching maybe about 25-30% of the fights max? I do want variety")
    ONLY = ("Sergeant Major Cole Brennan",)
    NORMAL = {"every": 4, "off": 30, "def": -0.4}
    HEROIC = {"every": 4, "off": 35, "def": -0.4}
    ATLAS_NAME = 'The Drill'
    ATLAS = (
        ('The Drill', "In Sergeant Major Brennan's fight, every {v:every} boss turns he switches stance. Offensive Stance: deals {pctp:off} more damage. Defensive Stance: takes {pct:def} less damage."),
    )

    def start(self):
        self.stance = None

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            self._strip(self.boss, "enc_drill")
            self.stance = "defensive" if self.stance == "offensive" else "offensive"
            if self.stance == "offensive":
                self.effect_on(self.boss, "enc_drill", "Offensive Stance", 99,
                               stat_mods={"damage_dealt_pct": self.v("off")}, kind="buff")
                warn(self.engine, "drill", "Offensive Stance: he hits much harder, defensives up", self.v("every"))
            else:
                self.effect_on(self.boss, "enc_drill", "Defensive Stance", 99,
                               stat_mods={"damage_taken_pct": self.v("def")}, kind="buff")
                warn(self.engine, "drill", "Defensive Stance: he takes much less, hold the burst", self.v("every"))
            self.say(f"\"Drill!\" {self.boss.name} drops into {self.stance} stance.")
        return False

    def hint(self, out):
        if self.stance == "offensive":
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)


@boss("Sergeant Major Cole Brennan")
class SergeantMajorBrennan(Encounter):
    OWNS = ("On Your Feet",)
    NORMAL = {"per": 15}
    HEROIC = {"per": 45, "kit_damage": 1.3}
    ATLAS = (
        ('Drilling the Ranks', 'Each Scarlet Trainee alive increases the damage {boss} deals by {pctp:per}.'),
    )

    def tick(self, actor):
        n = len(self.kit_adds("Scarlet Trainee"))
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_drilling", "Drilling the Ranks", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per")}, kind="buff")
            warn(self.engine, "trainees", "Drilling the ranks: every trainee makes him hit harder")
        elif self.effect(self.boss, "enc_drilling"):
            self._strip(self.boss, "enc_drilling")
            unwarn(self.engine, "trainees")

    def hint(self, out):
        out["focus"] += self.kit_adds("Scarlet Trainee")


@boss("Quartermaster Bram Ellison")
class QuartermasterEllison(Encounter):
    OWNS = ("Crate Drop", "Pinned Under the Stock")
    NORMAL = {"every": 4, "crate": 0.3, "pin": False}
    HEROIC = {"every": 4, "crate": 0.9, "pin": True, "pin_every": 7, "free": 0.06, "kit_damage": 1.6}
    ATLAS = (
        ('Crate Drop', 'Every {v:every} turns, marks one row and drops crates on it 2 turns later for {dmg:crate} Physical damage to each party member in it.'),
        ('Pinned Under the Stock', 'Every {v:pin_every} turns, pins a party member other than the tank: out of the fight for 2 turns, or until {boss} takes {hp:free} damage.', {'when': 'pin'}),
    )

    def boss_turn(self):
        due = self.tele_due("crate")
        if due:
            from combat import rows
            self.hit_all(self.v("crate"), braced_halves=True,
                         pool=[a for a in self.allies() if rows.row_of(a) == due["row"]])
            self.say(f"Crates come down on the {due['row']} row!")
            return True
        if self.v("pin") and not self.removed and self.every(self.v("pin_every"), 5):
            t = _not_tank(self)
            if t:
                _removal(self, t, 2, "Pinned", "pinned", self.v("free"), "is pinned under the stock")
                return True
        if not self.telegraphed("crate") and self.every(self.v("every"), 2):
            row = random.choice(["front", "back"])
            self.telegraph("crate", None, 2, f"Crate Drop on the {row} row: brace")
            self.__dict__["_tele"]["crate"]["row"] = row
        return False


@boss("Smithmaster Corra Bellweather")
class SmithmasterBellweather(Encounter):
    OWNS = ("Temper", "Molten Slag")
    NORMAL = {"every": 5, "turns": 2, "slag": 0, "temper": -60}
    HEROIC = {"every": 5, "turns": 2, "slag": 0.14, "temper": -55, "kit_damage": 0.9}
    ATLAS = (
        ('Temper', 'Every {v:every} turns, reduces the physical damage she takes by {pctp:temper} for {turns:turns}.'),
        ('Molten Slag', 'As she tempers, burns one row for {dmg:slag} Fire damage every turn for 2 turns.', {'when': 'slag'}),
    )

    def start(self):
        self.temper = 0

    def boss_turn(self):
        if self.temper:
            self.temper -= 1
            if not self.temper:
                self._strip(self.boss, "enc_temper")
                unwarn(self.engine, "temper")
            return False
        if self.every(self.v("every"), 2):
            self.temper = self.v("turns")
            self.effect_on(self.boss, "enc_temper", "Tempered", 99, kind="buff",
                           stat_mods={"physical_damage_taken_pct": self.v("temper")})
            warn(self.engine, "temper", "Tempered: weapons glance off, spells bite", self.temper)
            if self.v("slag"):
                row = random.choice(["front", "back"])
                from combat import rows
                for a in [a for a in self.allies() if rows.row_of(a) == row]:
                    self.effect_on(a, "enc_slag", "Molten Slag", 2, kind="dot", potency=self.set_damage(self.v("slag")),
                                   school="fire")
            self.say(f"{self.boss.name} tempers her plate in the forge. Steel won't bite her for a moment.")
            return True
        return False


@boss("Master-at-Arms Dorran Pike")
class MasterAtArmsPike(Encounter):
    OWNS = ("Disarm", "Riposte")
    NORMAL = {"every": 4, "weak": -50, "open": 0.2, "riposte": 0}
    HEROIC = {"every": 4, "weak": -50, "open": 0.6, "riposte": 0.3, "kit_damage": 1.5}
    ATLAS = (
        ('Disarm', 'Every {v:every} turns, marks the tank and strikes at their weapon 1 turn later: for 2 turns they deal {pctp:weak} less damage and take {pct:open} more.'),
        ('Riposte', 'While anyone is disarmed, every weapon attack on {boss} is answered with {dmg:riposte} Physical damage.', {'when': 'riposte'}),
    )

    def boss_turn(self):
        due = self.tele_due("disarm")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                if braced(t):
                    self.say(f"{t.name} keeps hold of their weapon.")
                else:
                    self.effect_on(t, "enc_disarmed", "Disarmed", 2,
                                   stat_mods={"damage_dealt_pct": self.v("weak"), "damage_taken_pct": self.v("open")})
                    warn(self.engine, "disarmed", f"{t.name} disarmed", 2, t)
                    self.say(f"{self.boss.name} strips {t.name}'s weapon away!")
            return True
        if not self.telegraphed("disarm") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("disarm", t, 1, f"Disarm at {t.name}: brace")
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.v("riposte") and ok and is_offensive(ability) and not is_spell(ability)):
            return
        if not any(self.effect(a, "enc_disarmed") for a in getattr(self.engine, "allies", [])):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            self.hit(actor, self.set_damage(self.v("riposte")))
            self._atlas("Riposte")

    def hint(self, out):
        s = self.telegraphed("disarm")
        if s:
            out["defend"].append(s["target"])


@boss("Herod")
class Herod(Encounter):
    OWNS = ("Rushing Charge", "Whirlwind", "Bladestorm")
    NORMAL = {"every": 4, "charge": 0.3, "whirl": 0.15, "whirl_every": 3, "storm": 35}
    HEROIC = {"every": 4, "charge": 1.2, "whirl": 0.6, "whirl_every": 3, "storm": 80, "kit_damage": 1.5}
    ATLAS = (
        ('Rushing Charge', 'Every {v:every} turns, marks a party member other than the tank and charges them 1 turn later for {dmg:charge} Physical damage.'),
        ('Whirlwind', 'From 60% health, every {v:whirl_every} turns: deals {dmg:whirl} Physical damage to each party member in the front row.'),
        ('Bladestorm', 'From 25% health: deals {pctp:storm} more damage for the rest of the fight.'),
    )

    def boss_turn(self):
        due = self.tele_due("charge")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("charge")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name}'s Rushing Charge slams into {t.name} for {dealt}!")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"\"Ah, I've been waiting for a real challenge!\" {self.boss.name} starts to whirl.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.effect_on(self.boss, "enc_bladestorm", "Bladestorm", 99, stat_mods={"damage_dealt_pct": self.v("storm")},
                           kind="buff")
            warn(self.engine, "bladestorm", "Bladestorm: brace and burn him down", None, tank_of(self.engine))
        if self.phase >= 2 and self.every(self.v("whirl_every"), 1):
            from combat import rows
            self.hit_all(self.v("whirl"), pool=[a for a in self.allies() if rows.row_of(a) == "front"])
            self.say("Whirlwind! Steel through the whole front row.")
            return True
        if not self.telegraphed("charge") and self.every(self.v("every"), 2):
            t = _not_tank(self)
            if t:
                self.telegraph("charge", t, 1, f"Rushing Charge at {t.name}: shield them")
        return False

    def hint(self, out):
        s = self.telegraphed("charge")
        if s:
            out["defend"].append(s["target"])
        if self.phase == 3:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)


# ====================================================================== CATHEDRAL
@rule("Scarlet Monastery: Cathedral")
class TheFaithful(BossRule):
    # the two brothers' fights only, two of six
    # (the 17 Dec 2026 audit; Kyle: "for teaching maybe about 25-30% of the fights max? I do want variety")
    ONLY = ("Brother Garrick Thorne", "Brother Corwin Ashe")
    NORMAL = {"hp": 0.04, "heal": 0.015}
    HEROIC = {"hp": 0.05, "heal": 0.025}
    ATLAS_NAME = 'The Faithful'
    ATLAS = (
        ('The Faithful', "In the two brothers' fights, a Scarlet Chaplain stands at the boss's side and heals it for {hp:heal} every turn while he lives."),
    )

    def start(self):
        if not self.active:
            return
        got = self.summon("Scarlet Chaplain", 1, role="chaplain", hp=self.v("hp"), damage=0.3, row="front")
        if got:
            warn(self.engine, "chaplain", "A Scarlet Chaplain heals the boss every turn: kill him")
            self.say(f"A Scarlet Chaplain stands at {self.boss.name}'s side, praying. Kill him first.")

    def tick(self, actor):
        if actor is self.boss and self.boss.is_alive() and self.adds("chaplain"):
            self.boss.heal(int(self.boss.max_health * self.v("heal")))
        if not self.adds("chaplain"):
            unwarn(self.engine, "chaplain")

    def hint(self, out):
        out["focus"] += self.adds("chaplain")


@boss("Brother Garrick Thorne")
class BrotherGarrickThorne(Encounter):
    OWNS = ("Entangling Roots", "Bramble Eruption")
    NORMAL = {"every": 5, "turns": 1, "count": 1, "bramble": 0}
    HEROIC = {"every": 5, "turns": 1, "count": 2, "bramble": 0.2, "kit_damage": 0.45}
    ATLAS = (
        ('Entangling Roots', 'Magic. Every {v:every} turns, roots party members in place for {turns:turns}, {v:count} at a time.'),
        ('Bramble Eruption', "As they're rooted, deals {dmg:bramble} Nature damage to that row.", {'when': 'bramble'}),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            picked = _some(self, self.v("count"))
            for t in picked:
                self.effect_on(t, "enc_roots_sm", "Entangling Roots", self.v("turns"), is_stun=True, dispel="magic")
            if self.v("bramble") and picked:
                from combat import rows
                row = rows.row_of(picked[0])
                self.hit_all(self.v("bramble"), "nature", pool=[a for a in self.allies() if rows.row_of(a) == row])
                self._atlas("Bramble Eruption")
            warn(self.engine, "roots", "Entangling Roots: a magic dispel frees them", self.v("turns"))
            self.say("Roots burst out of the cathedral garden.")
            return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_roots_sm") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "roots")

    def hint(self, out):
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_roots_sm"):
                out["dispel"].append((a, "magic"))


@boss("Captain Elric Stane")
class CaptainElricStane(Encounter):
    OWNS = ("Shield Wall", "Hold the Line")
    NORMAL = {"every": 6, "turns": 2, "wall": -0.6, "share": 0}
    HEROIC = {"every": 5, "turns": 3, "wall": -0.8, "share": -0.15}
    ATLAS = (
        ('Shield Wall', 'Every {v:every} turns, reduces the damage he takes by {pct:wall} for {turns:turns}.'),
        ('Hold the Line', 'Each Scarlet Centurion alive reduces the damage {boss} takes by {pct:share}, up to 50%.', {'when': 'share'}),
    )

    def start(self):
        self.wall = 0

    def boss_turn(self):
        if self.wall:
            self.wall -= 1
            if not self.wall:
                self._strip(self.boss, "enc_shield_wall")
                unwarn(self.engine, "wall")
            return False
        if self.every(self.v("every"), 3):
            self.wall = self.v("turns")
            self.effect_on(self.boss, "enc_shield_wall", "Shield Wall", 99, stat_mods={"damage_taken_pct": self.v("wall")},
                           kind="buff")
            warn(self.engine, "wall", "Shield Wall: he takes almost nothing, hold your cooldowns", self.wall)
            self.say(f"{self.boss.name} sets his Shield Wall. Save your best for when it drops.")
            return True
        return False

    def tick(self, actor):
        c = self.kit_adds("Scarlet Centurion") if self.v("share") else []
        if c and self.boss.is_alive():
            self.effect_on(self.boss, "enc_hold_line", "Hold the Line", 99,
                           stat_mods={"damage_taken_pct": max(-0.5, len(c) * self.v("share"))}, kind="buff")
        elif self.effect(self.boss, "enc_hold_line"):
            self._strip(self.boss, "enc_hold_line")

    def hint(self, out):
        if self.wall:
            out["hold"] = "burst"
        if self.v("share"):
            out["focus"] += self.kit_adds("Scarlet Centurion")


@boss("High Inquisitor Aldric")
class HighInquisitorAldric(Encounter):
    OWNS = ("Grave Grip", "Curse of Blood")
    NORMAL = {"every": 6, "turns": 2, "free": 0.06, "curse": 0}
    HEROIC = {"every": 6, "turns": 2, "free": 0.07, "curse": 0.03, "kit_damage": 0.7}
    ATLAS = (
        ('Grave Grip', 'Every {v:every} turns, drags a party member other than the tank half into the grave: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage. Deals {dmg:0.04} Shadow damage to them every turn while held.'),
        ('Curse of Blood', 'Curse. As he grips, deals {dmg:curse} Shadow damage to every party member every turn for 5 turns.', {'when': 'curse'}),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            t = _not_tank(self)
            if t:
                _removal(self, t, self.v("turns"), "Grave Grip", "grip", self.v("free"), "is dragged into the grave",
                         dot=self.set_damage(0.04), school="shadow")
                if self.v("curse"):
                    for a in self.allies():
                        self.effect_on(a, "enc_curse_blood", "Curse of Blood", 5, kind="dot",
                                       potency=self.set_damage(self.v("curse")), school="shadow", dispel="curse")
                self.say(f"A cold hand closes on {t.name} and drags them half into the grave.")
                return True
        return False

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_curse_blood"):
                out["dispel"].append((a, "curse"))


@boss("Brother Corwin Ashe")
class BrotherCorwinAshe(Encounter):
    OWNS = ("Sermon of the Nave", "Shield of Faith")
    NORMAL = {"every": 5, "sermon": 0.15, "shield": 0, "kit_damage": 0.9}
    HEROIC = {"every": 4, "sermon": 0.45, "shield": 0.1}
    ATLAS = (
        ('Sermon of the Nave', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:sermon} Holy damage to every party member.'),
        ('Shield of Faith', 'As he starts preaching, shields {boss} for {hp:shield}.', {'when': 'shield'}),
    )

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("sermon"), "holy")
            self.say(f"{self.boss.name}'s Sermon of the Nave scours the whole party.")
            unwarn(self.engine, "sermon")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Sermon of the Nave", window=2)
            if self.v("shield"):
                self.effect_on(self.boss, "enc_faith", "Shield of Faith", 3, kind="buff",
                               absorb=int(self.boss.max_health * self.v("shield")))
            warn(self.engine, "sermon", "Sermon of the Nave: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "sermon")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Scarlet Commander Mograine")
class ScarletCommanderMograine(Encounter):
    OWNS = ("Divine Shield", "Consecration")
    # kit_health on normal for the pair (5 Dec 2026, the dungeon screen): with Whitemane at once, careless 0/8, smart 3/8
    NORMAL = {"cons": 0.06, "cons_every": 4, "kit_health": 0.7, "kit_damage": 0.7}
    HEROIC = {"cons": 0.22, "cons_every": 3, "kit_damage": 1.4}
    ATLAS = (
        ('Divine Shield', 'At 50% health, takes no damage for 2 turns.'),
        ('Consecration', 'Every {v:cons_every} turns, burns the front row for {dmg:cons} Holy damage every turn for 2 turns.'),
    )

    def start(self):
        self.bubble = 0

    def boss_turn(self):
        if self.bubble:
            self.bubble -= 1
            if not self.bubble:
                self._strip(self.boss, "enc_divine_shield")
                unwarn(self.engine, "bubble")
        if self.crossed(0.5, "bubble"):
            self.bubble = 2
            self.effect_on(self.boss, "enc_divine_shield", "Divine Shield", 99, stat_mods={"damage_taken_pct": -1.0},
                           kind="buff")
            warn(self.engine, "bubble", "Divine Shield: he takes nothing, hold your cooldowns", 2)
            self.say(f"{self.boss.name} wraps himself in a Divine Shield.")
            return True
        if self.every(self.v("cons_every"), 2):
            from combat import rows
            for a in [a for a in self.allies() if rows.row_of(a) == "front"]:
                self.effect_on(a, "enc_consecration", "Consecration", 2, kind="dot",
                               potency=self.set_damage(self.v("cons")), school="holy")
            self.say("Consecration burns under the front row.")
        return False

    def hint(self, out):
        if self.bubble:
            out["hold"] = "burst"


@boss("High Inquisitor Whitemane")
class HighInquisitorWhitemane(Encounter):
    OWNS = ("Deep Sleep", "Arise, My Champion", "Scarlet Resurrection")
    NORMAL = {"every": 5, "sleep": 1, "count": 2, "champ_hp": 0.25, "res": 0.15, "kit_damage": 0.65, "kit_health": 0.7}
    HEROIC = {"every": 5, "sleep": 1, "count": 5, "champ_hp": 0.3, "res": 0.2, "kit_damage": 0.75}
    ATLAS = (
        ('Deep Sleep', 'Every {v:every} turns, a 2-turn cast. Puts {v:count} party members to sleep for {turns:sleep}.'),
        ('Arise, My Champion', 'At 50% health, Scarlet Commander Mograine rises at her side with {pct:champ_hp} of his health.'),
        ('Scarlet Resurrection', 'From 25% health: a 2-turn cast every 4 turns. Heals {boss} for {hp:res}.'),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            if held.get("name") == "Scarlet Resurrection":
                amt = int(self.boss.max_health * self.v("res"))
                self.boss.heal(amt)
                self.say(f"Scarlet Resurrection! {self.boss.name} rises again (+{amt}).")
            else:
                for a in _some(self, self.v("count")):
                    self.effect_on(a, "enc_deep_sleep", "Deep Sleep", self.v("sleep"), is_stun=True, dispel="magic")
                self.say(f"{self.boss.name}'s Deep Sleep takes hold.")
            unwarn(self.engine, "wm")
            return True
        if self.crossed(0.5, "champ"):
            self.phase = 2
            mo = next((e for e in self.engine.enemies if e.name == "Scarlet Commander Mograine"), None)
            if mo is not None and not mo.is_alive():
                mo.current_health = int(mo.max_health * self.v("champ_hp"))
                self.say(f"\"Arise, my champion!\" {mo.name} gets back up.")
            elif mo is None:
                self.summon("Scarlet Commander Mograine", 1, role="champion", hp=self.v("champ_hp"), damage=0.7,
                            row="front")
                self.say(f"\"Arise, my champion!\" Her commander stands at her side.")
            warn(self.engine, "champ", "Her champion fights beside her")
            return True
        if self.crossed(0.25, "p3"):
            self.phase = 3
        if self.phase == 3 and not self.casting() and self.every(4, 1):
            self.gather("Scarlet Resurrection", window=2)
            warn(self.engine, "wm", "Scarlet Resurrection: interrupt it", 2)
            return True
        if self.phase < 3 and not self.casting() and self.every(self.v("every"), 2):
            self.gather("Deep Sleep", window=2)
            warn(self.engine, "wm", "Deep Sleep: interrupt it or the whole party sleeps", 2)
            return True
        return False

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        out["focus"] += self.adds("champion")
