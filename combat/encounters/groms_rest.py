"""
Grom's Rest (26-32): the fel-soaked grove where the demon blood still seeps. docs/encounter_rollout.md, batch 2.

The rule: the corruption spreads. Every few boss turns fel corruption takes hold of someone, and each boss turn it stays
it jumps to someone else as well. A magic dispel burns it out; left alone it creeps through the whole party. Grom's Rest
teaches dispelling early, before one problem is five.
Every heroic (level 60) adds a twist.

  Satyr Warlord (28)        Fel Rampage: for two turns he tears into the party at random instead of the tank; a taunt
                            ends it. Heroic: Warlord's Roar, everyone takes more damage while he rampages.
  Void Handmaiden (29)      Siphon Hope: gathered; drains every party member and heals her (interrupt it). Heroic: Veil
                            of the Void, a damage shield as she starts to siphon.
  Doomguard Sentinel (29)   Burning Ground: sets one row alight for two turns, announced (shields, heals). Heroic:
                            Infernal Plating, a shield that makes him hit harder until broken.
  Corrupted Ancient (30)    Choking Roots: roots the healer in place, unable to act, until a magic dispel. Heroic: Bark
                            of Ages, he regrows every turn the roots hold.
  Felguard Overseer (31)    Mortal Rend: a rend on the tank a turn out; unless they're braced, healing on them is halved
                            for three turns. Heroic: every treant his kit calls drives him harder.
  Lord Nightmare (32, last) Three phases: Eldritch Horror, someone frozen in terror (a magic dispel frees them); from
                            60%, Void Corruption on everyone, with his own revenants; from 25%, Consuming Dread, gathered
                            on the whole party (interrupt it). Heroic: Void Corruption every three turns, and the dread lands harder.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_taunt, tank_of, warn, unwarn)


@rule("Grom's Rest")
class CorruptionSpreads(BossRule):
    NORMAL = {"every": 5, "fel": 0.035, "max": 3}
    HEROIC = {"every": 5, "fel": 0.04, "max": 3}
    ATLAS_NAME = 'The Corruption Spreads'
    ATLAS = (
        ('The Corruption Spreads', 'Magic. Every {v:every} boss turns, fel corruption seeps into a party member: {dmg:fel} Shadow damage every turn until dispelled. Every other turn it creeps into someone new, up to {v:max} carriers.', {'seen': ('Fel corruption', 'fel corruption')}),
    )

    def boss_turn(self):
        carriers = [a for a in self.allies() if self.effect(a, "enc_fel")]
        # it creeps every other boss turn, and never past three carriers: one dispeller can still catch it
        if carriers and len(carriers) < self.v("max") and self.turns % 2 == 0:
            clean = [a for a in self.allies() if not self.effect(a, "enc_fel")]
            if clean:
                t = random.choice(clean)
                self._infect(t)
                self.say(f"The fel corruption creeps from {carriers[0].name} into {t.name}.")
        elif not carriers and self.every(self.v("every"), 3):
            t = self.pick()
            if t:
                self._infect(t)
                self.say(f"Fel corruption seeps up out of the ground and into {t.name}. Burn it out before it spreads.")
        return False

    def _infect(self, t):
        self.effect_on(t, "enc_fel", "Fel Corruption", 99, kind="dot", potency=self.set_damage(self.v("fel")),
                       school="shadow", dispel="magic")
        warn(self.engine, "fel", "Fel Corruption spreads every turn: dispel the magic", None, t)

    def tick(self, actor):
        if not any(self.effect(a, "enc_fel") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "fel")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_fel"):
                out["dispel"].append((a, "magic"))


@boss("Satyr Warlord")
class SatyrWarlord(Encounter):
    OWNS = ("Fel Rampage", "Warlord's Roar")
    #: what the rampage is, for tools/audit_boss_turns.py: about a fifth of a tank's health a hit, at whoever it likes
    DANGERS = ("random hits",)
    NORMAL = {"every": 4, "turns": 2, "maul": 0.218, "roar": 0}
    HEROIC = {"every": 4, "turns": 2, "maul": 0.3, "roar": 0.25}
    ATLAS = (
        ('Fel Rampage', 'Every {v:every} turns, rampages for {turns:turns}: each turn hits a random party member for {dmg:maul} Physical damage. A taunt drags him back.'),
        ("Warlord's Roar", 'Each rampage opens with a roar: every party member takes {pct:roar} more damage while it lasts.', {'when': 'roar', 'seen': ('Fel Rampage',)}),
    )

    def start(self):
        self.rampage = 0

    def _end(self, note):
        self.rampage = 0
        for a in getattr(self.engine, "allies", []):
            self._strip(a, "enc_roared")
        unwarn(self.engine, "rampage")
        self.say(note)

    def boss_turn(self):
        if self.rampage:
            pool = self.allies()
            if pool:
                v = random.choice(pool)
                dealt = self.hit(v, self.set_damage(self.v("maul")))
                self.say(f"{self.boss.name} rampages into {v.name} ({dealt})!")
            self.rampage -= 1
            if not self.rampage:
                self._end(f"{self.boss.name}'s rampage burns out.")
            else:
                warn(self.engine, "rampage", "Fel Rampage: a taunt ends it", self.rampage, tank_of(self.engine))
            return True
        if self.every(self.v("every"), 2):
            self.rampage = self.v("turns")
            if self.v("roar"):
                for a in self.allies():
                    self.effect_on(a, "enc_roared", "Warlord's Roar", self.rampage + 1,
                                   stat_mods={"damage_taken_pct": self.v("roar")})
            warn(self.engine, "rampage", "Fel Rampage: a taunt ends it", self.rampage, tank_of(self.engine))
            self.say(f"{self.boss.name} goes into a Fel Rampage! A taunt drags him back.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and self.rampage and is_taunt(ability):
            targets = target if isinstance(target, (list, tuple)) else [target]
            if self.boss in targets or getattr(ability, "taunts_all", False):
                self._end(f"{actor.name} drags {self.boss.name} out of his rampage.")

    def hint(self, out):
        if self.rampage:
            out["taunt"] = self.boss


@boss("Void Handmaiden")
class VoidHandmaiden(Encounter):
    OWNS = ("Siphon Hope", "Veil of the Void")
    NORMAL = {"every": 4, "siphon": 0.146, "heal": 1.0, "veil": 0}
    HEROIC = {"every": 4, "siphon": 0.14, "heal": 1.0, "veil": 0.08}
    ATLAS = (
        ('Siphon Hope', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:siphon} Shadow damage to every party member and heals {boss} for the damage dealt.'),
        ('Veil of the Void', 'Each Siphon Hope also veils her in a shield of {hp:veil} for 3 turns.', {'when': 'veil', 'seen': ('Siphon Hope',)}),
    )

    def boss_turn(self):
        if self.gathered():
            total = self.hit_all(self.v("siphon"), "shadow")
            self.boss.heal(int(total * self.v("heal")))
            self.say(f"{self.boss.name}'s Siphon Hope drains the whole party ({total}) and feeds her.")
            unwarn(self.engine, "siphon")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Siphon Hope", window=2)
            if self.v("veil"):
                self.effect_on(self.boss, "enc_veil_void", "Veil of the Void", 3, kind="buff",
                               absorb=int(self.boss.max_health * self.v("veil")))
            warn(self.engine, "siphon", "Siphon Hope: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "siphon")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Doomguard Sentinel")
class DoomguardSentinel(Encounter):
    OWNS = ("Burning Ground", "Infernal Plating")
    NORMAL = {"every": 4, "burn": 0.109, "turns": 2, "plating": 0}
    HEROIC = {"every": 4, "burn": 0.12, "turns": 2, "plating": 0.12, "plated": 35}
    ATLAS = (
        ('Burning Ground', 'Every {v:every} turns, drives his blade into the ground under a row. 1 turn later it burns: {dmg:burn} Fire damage every turn for {turns:turns}.'),
        ('Infernal Plating', 'Every 6 turns, plates himself in a shield of {hp:plating}. While it holds, {boss} deals {pctp:plated} more damage.', {'when': 'plating'}),
    )

    def _plated(self):
        e = self.effect(self.boss, "enc_plating")
        return e is not None and getattr(e, "absorb", 0) > 0

    def boss_turn(self):
        due = self.tele_due("burn")
        if due:
            from combat import rows
            row = due["row"]
            for a in [a for a in self.allies() if rows.row_of(a) == row]:
                self.effect_on(a, "enc_burning", "Burning Ground", self.v("turns"), kind="dot",
                               potency=self.set_damage(self.v("burn")), school="fire")
            self.say(f"The {row} row goes up in fel flame.")
            return True
        if self.v("plating") and not self._plated() and self.every(6, 4):
            self.effect_on(self.boss, "enc_plating", "Infernal Plating", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("plating")),
                           stat_mods={"damage_dealt_pct": self.v("plated")})
            warn(self.engine, "plating", "Infernal Plating: it hits harder until you break it")
            self._atlas("Infernal Plating")
            return True
        if not self.telegraphed("burn") and self.every(self.v("every"), 2):
            row = random.choice(["front", "back"])
            self.telegraph("burn", None, 1, f"Burning Ground under the {row} row: shields and heals")
            self.__dict__["_tele"]["burn"]["row"] = row
            self.say(f"{self.boss.name} drives his blade into the ground under the {row} row.")
        return False

    def tick(self, actor):
        if self.v("plating") and not self._plated():
            if self.effect(self.boss, "enc_plating"):
                self._strip(self.boss, "enc_plating")
            unwarn(self.engine, "plating")


@boss("Corrupted Ancient")
class CorruptedAncient(Encounter):
    OWNS = ("Choking Roots", "Bark of Ages")
    NORMAL = {"every": 4, "turns": 2, "regrow": 0}
    HEROIC = {"every": 5, "turns": 2, "regrow": 0.02}
    ATLAS = (
        ('Choking Roots', 'Magic. Every {v:every} turns, roots a party member other than the tank: stunned for {turns:turns}.'),
        ('Bark of Ages', 'While anyone is rooted, {boss} heals {hp:regrow} every turn.', {'when': 'regrow'}),
    )

    def boss_turn(self):
        rooted = [a for a in self.allies() if self.effect(a, "enc_roots")] + \
                 [a for a in getattr(self.engine, "allies", []) if self.effect(a, "enc_roots") and a not in self.allies()]
        if rooted and self.v("regrow"):
            self.boss.heal(int(self.boss.max_health * self.v("regrow")))
            self.say(f"{self.boss.name}'s Bark of Ages knits while the roots hold.")
        if not rooted and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.effect_on(t, "enc_roots", "Choking Roots", self.v("turns"), is_stun=True, dispel="magic")
                warn(self.engine, "roots", f"Choking Roots on {t.name}: a magic dispel frees them", self.v("turns"), t)
                self.say(f"Choking Roots burst up around {t.name} and hold them fast.")
                return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_roots") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "roots")

    def hint(self, out):
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_roots"):
                out["dispel"].append((a, "magic"))


@boss("Felguard Overseer")
class FelguardOverseer(Encounter):
    OWNS = ("Mortal Rend",)
    NORMAL = {"every": 3, "rend": 0.273, "mortal": -50, "per_treant": 0}
    HEROIC = {"every": 4, "rend": 0.4, "mortal": -50, "per_treant": 10}
    ATLAS = (
        ('Mortal Rend', 'Every {v:every} turns, swings at the tank 1 turn later: {dmg:rend} Physical damage and healing taken reduced by {pctp:mortal} for 3 turns. Half damage and no wound if they brace.'),
        ('Overseeing', 'Each Corrupted Treant alive increases the damage {boss} deals by {pctp:per_treant}.', {'when': 'per_treant'}),
    )

    def boss_turn(self):
        due = self.tele_due("rend")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                if braced(t):
                    dealt = self.hit(t, self.set_damage(self.v("rend")) // 2)
                    self.say(f"{t.name} catches the Mortal Rend on their guard ({dealt}).")
                else:
                    dealt = self.hit(t, self.set_damage(self.v("rend")))
                    self.effect_on(t, "enc_mortal", "Mortal Rend", 3, stat_mods={"healing_taken_pct": self.v("mortal")})
                    self.say(f"Mortal Rend opens {t.name} up ({dealt}): healing barely takes on them now.")
            return True
        if not self.telegraphed("rend") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("rend", t, 1, f"Mortal Rend at {t.name}: brace")
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Corrupted Treant")) if self.v("per_treant") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_treants", "Overseeing", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per_treant")}, kind="buff")
        elif self.effect(self.boss, "enc_treants"):
            self._strip(self.boss, "enc_treants")

    def hint(self, out):
        s = self.telegraphed("rend")
        if s:
            out["defend"].append(s["target"])
        if self.v("per_treant"):
            out["focus"] += self.kit_adds("Corrupted Treant")


@boss("Lord Nightmare")
class LordNightmare(Encounter):
    OWNS = ("Eldritch Horror", "Void Corruption", "Consuming Dread")
    NORMAL = {"horror_every": 3, "void": 0.055, "void_every": 3, "dread": 0.455, "dread_every": 3}
    HEROIC = {"horror_every": 5, "void": 0.035, "void_every": 3, "dread": 0.35, "dread_every": 3}
    ATLAS = (
        ('Eldritch Horror', 'Magic. Every {v:horror_every} turns, a party member other than the tank sees something in his face: stunned for 2 turns.', {'seen': ("can't move",)}),
        ('Void Corruption', 'Below 60% health, every {v:void_every} turns: {dmg:void} Shadow damage to every party member every turn for 4 turns.'),
        ('Consuming Dread', 'Below 25% health, every {v:dread_every} turns: a 2-turn cast. Deals {dmg:dread} Shadow damage to every party member.'),
    )

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("dread"), "shadow")
            self.say(f"Consuming Dread washes over the whole party!")
            unwarn(self.engine, "dread")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"{self.boss.name} opens the void a little wider.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"{self.boss.name} reaches for the Consuming Dread.")
        if self.phase == 3 and not self.casting() and self.every(self.v("dread_every"), 1):
            self.gather("Consuming Dread", window=2)
            warn(self.engine, "dread", "Consuming Dread: interrupt it", 2)
            return True
        if self.phase >= 2 and self.every(self.v("void_every"), 1):
            for a in self.allies():
                self.effect_on(a, "enc_void_corr", "Void Corruption", 4, kind="dot",
                               potency=self.set_damage(self.v("void")), school="shadow")
            self.say("Void Corruption seeps into every one of you.")
        if self.every(self.v("horror_every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.effect_on(t, "enc_horror", "Eldritch Horror", 2, is_stun=True, dispel="magic")
                warn(self.engine, "horror", f"{t.name} frozen in Eldritch Horror: a magic dispel frees them", 2, t)
                self.say(f"{t.name} sees something in {self.boss.name}'s face and can't move.")
                return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "dread")
        if not any(self.effect(a, "enc_horror") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "horror")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        out["focus"] += self.kit_adds("Buried Revenant")
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_horror"):
                out["dispel"].append((a, "magic"))
