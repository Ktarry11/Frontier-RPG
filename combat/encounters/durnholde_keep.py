"""
Durnholde Keep (26-30): the Syndicate's hold in the old Alterac fortress. docs/encounter_rollout.md, batch 2.

The rule: the watch, in Warden Stillwater's and Baron Perenolde's fights only since the 17 Dec 2026 audit. Every few
boss turns a Durnholde Watchman takes up a post in the back row; while he watches, the
boss's blows find their mark (they hit harder). He stands where only ranged attacks and spells reach him. Durnholde
teaches back-row targets.
Every heroic (level 60) adds a twist.

  Warden Stillwater (27)       Bleed Them Out: a bleed on the tank that deepens every few turns; a defensive cooldown or
                               shield stops it deepening. Heroic: Stillwater's Sundering, telegraphed on the tank.
  Sergeant-at-Arms Varth (27)  Bar the Gate: while any spellbinder his kit calls is up, he takes much less damage (kill
                               them). Heroic: Pike Sweep through the front row whenever the gate is barred.
  Houndmaster Sable (28)       Set the Pack On: the hounds go for someone for two turns unless the tank taunts Sable off
                               them. Heroic: Throat-Tearer, a bleed on whoever the pack caught.
  Magister Yvaine (28)         Yvaine's Hex on the healer (dispel the magic). Heroic: Leech Arcana, gathered; drains the
                               casters' mana and heals her (interrupt it).
  The Turnkey (29)             Still Turning the Lock: gathered on someone; if it lands they're locked out of the fight for
                               two turns (interrupt it). Heroic: the lock takes two.
  Baron Aliden Perenolde (30,  Two light phases: Bleed the Lowlands on everyone (heal through it); from 25%, his blade
  last)                        at full fury (the tank braces). Heroic: Call the Syndicate at 60% (kill them), and the
                               watchmen come twice as often.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_spell, is_taunt, shielded, tank_of, warn,
                                    unwarn)


@rule("Durnholde Keep")
class TheWatch(BossRule):
    # Stillwater's and Perenolde's fights only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of
    # the fights max? I do want variety"): the first fight teaches it, and Perenolde's heroic doubles it
    ONLY = ("Warden Stillwater", "Baron Aliden Perenolde")
    NORMAL = {"every": 5, "hp": 0.04, "keen": 30}
    HEROIC = {"every": 5, "hp": 0.04, "keen": 35}
    ATLAS_NAME = 'The Watch'
    ATLAS = (
        ('The Watch', "In Warden Stillwater's and Baron Perenolde's fights, every {v:every} boss turns, a Durnholde Watchman takes his post in the back row and calls the party's moves: the boss deals {pctp:keen} more damage while he stands. On heroic, he posts the watch twice as often against Baron Perenolde.", {'seen': ('Durnholde Watchman',)}),
    )

    def _every(self):
        n = self.v("every")
        return max(2, n // 2) if (self.heroic and self.boss.name == "Baron Aliden Perenolde") else n

    def boss_turn(self):
        if not self.adds("watch") and self.every(self._every(), 3):
            got = self.summon("Durnholde Watchman", 1, role="watch", hp=self.v("hp"), damage=0.3, row="back")
            if got:
                warn(self.engine, "watch", "A Watchman in the back row: ranged and spells, kill him")
                self.say(f"A Durnholde Watchman takes his post in the back row, calling the party's moves to "
                         f"{self.boss.name}. Only ranged attacks and spells reach him.")
        return False

    def tick(self, actor):
        if self.adds("watch") and self.boss.is_alive():
            self.effect_on(self.boss, "enc_watched", "The Watch", 99, stat_mods={"damage_dealt_pct": self.v("keen")},
                           kind="buff")
        elif self.effect(self.boss, "enc_watched"):
            self._strip(self.boss, "enc_watched")
            unwarn(self.engine, "watch")

    def hint(self, out):
        out["focus"] += self.adds("watch")


@boss("Warden Stillwater")
class WardenStillwater(Encounter):
    OWNS = ("Bleed Them Out", "Stillwater's Sundering")
    NORMAL = {"every": 3, "bleed": 0.046, "cap": 5, "sunder": 0}
    HEROIC = {"every": 3, "bleed": 0.09, "cap": 5, "sunder": 2.2, "sunder_every": 5, "kit_damage": 1.5}
    ATLAS = (
        ('Bleed Them Out', 'Every {v:every} turns, opens the tank up a little further: {dmg:bleed} Physical damage every turn per stack, up to {v:cap} stacks. Lasts 8 turns.', {'seen': ('opens', "bleed doesn't deepen")}),
        ("Stillwater's Sundering", 'Every {v:sunder_every} turns, brings the blade down on the tank 2 turns later for {dmg:sunder} Physical damage.', {'when': 'sunder'}),
    )

    def boss_turn(self):
        due = self.tele_due("sunder")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("sunder")) // (2 if braced(t) else 1))
                self.say(f"Stillwater's Sundering splits {t.name}'s guard for {dealt}!")
            return True
        if self.v("sunder") and not self.telegraphed("sunder") and self.every(self.v("sunder_every"), 4):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("sunder", t, 2, f"Stillwater's Sundering on {t.name}: defensive cooldown")
                return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t and not braced(t):
                n = self.stack_on(t, "enc_bleed_out", "Bleed Them Out", self.v("cap"), 8, power=self.v("bleed"))
                warn(self.engine, "bleed", f"Bleed Them Out x{n} on {t.name}: a defensive or shield stops it", None, t)
                self.say(f"{self.boss.name} opens {t.name} up a little further ({n}).")
            elif t:
                self.say(f"{t.name}'s guard turns the warden's blade: the bleed doesn't deepen.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_bleed_out") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "bleed")

    def hint(self, out):
        t = tank_of(self.engine)
        if t and self.effect(t, "enc_bleed_out") and getattr(self.effect(t, "enc_bleed_out"), "_stacks", 0) >= 3:
            out["defend"].append(t)
        s = self.telegraphed("sunder")
        if s:
            out["defend"].append(s["target"])


@boss("Sergeant-at-Arms Varth")
class SergeantVarth(Encounter):
    OWNS = ("Bar the Gate", "Pike Sweep")
    NORMAL = {"barred": -0.5, "sweep": 0}
    HEROIC = {"barred": -0.6, "sweep": 0.6, "kit_damage": 1.5, "late": 12, "late_per": 25, "late_cap": 250}
    ATLAS = (
        ('Hold Until Relieved', 'After {v:late} boss turns, deals {pctp:late_per} more damage for every boss turn after that.', {'when': 'late', 'seen': ('Hold Until Relieved',)}),
        ('Bar the Gate', 'While a Syndicate Spellbinder stands, {boss} takes {pct:barred} less damage.', {'seen': ('Bar the Gate',)}),
        ('Pike Sweep', 'While the gate is barred, every 3 turns: deals {dmg:sweep} Physical damage to the front row.', {'when': 'sweep'}),
    )

    def boss_turn(self):
        # heroic soft enrage (the 18 Dec 2026 audit): careless parties stalled behind the barred gate to 144 turns
        late = self.v("late")
        if late and self.turns > late:
            n = min(self.v("late_cap"), (self.turns - late) * self.v("late_per"))
            self.effect_on(self.boss, "enc_varth_late", "Hold Until Relieved", 99, stat_mods={"damage_dealt_pct": n},
                           kind="buff")
            if self.turns == late + 1:
                self.say(f"\"We hold until we're relieved!\" {self.boss.name} roars, and every swing comes harder.")
        if self.v("sweep") and self.kit_adds("Syndicate Spellbinder") and self.every(3, 2):
            from combat import rows
            self.hit_all(self.v("sweep"), pool=[a for a in self.allies() if rows.row_of(a) == "front"])
            self.say(f"{self.boss.name}'s Pike Sweep rakes the front row from behind the barred gate.")
            return True
        return False

    def tick(self, actor):
        if self.kit_adds("Syndicate Spellbinder") and self.boss.is_alive():
            self.effect_on(self.boss, "enc_barred", "Bar the Gate", 99, stat_mods={"damage_taken_pct": self.v("barred")},
                           kind="buff")
            warn(self.engine, "barred", "Bar the Gate: kill the spellbinders first")
        elif self.effect(self.boss, "enc_barred"):
            self._strip(self.boss, "enc_barred")
            unwarn(self.engine, "barred")

    def hint(self, out):
        out["focus"] += self.kit_adds("Syndicate Spellbinder")


@boss("Houndmaster Sable")
class HoundmasterSable(Encounter):
    OWNS = ("Set the Pack On", "Throat-Tearer")
    NORMAL = {"every": 4, "turns": 2, "maul": 0.182, "tear": 0}
    HEROIC = {"every": 4, "turns": 2, "maul": 0.3, "tear": 0.1, "kit_damage": 1.6}
    ATLAS = (
        ('Set the Pack On', 'Every {v:every} turns, sets the pack on a party member other than the tank for {turns:turns}: {dmg:maul} Physical damage each turn. A taunt on {boss} calls them off.', {'seen': ('Set the pack on',)}),
        ('Throat-Tearer', 'Each mauling leaves a wound: {dmg:tear} Physical damage every turn for 4 turns.', {'when': 'tear', 'seen': ('pack savages',)}),
    )

    def start(self):
        self.prey, self.left = None, 0

    def boss_turn(self):
        if self.prey is not None:
            t = self.prey
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("maul")))
                self.say(f"The pack savages {t.name} ({dealt}).")
                if self.v("tear"):
                    self.effect_on(t, "enc_throat", "Throat-Tearer", 4, kind="dot", potency=self.set_damage(self.v("tear")))
            self.left -= 1
            if self.left <= 0 or not t.is_alive():
                self.prey = None
                unwarn(self.engine, "pack")
            else:
                warn(self.engine, "pack", f"The pack is on {t.name}: the tank taunts Sable to call them off",
                     self.left, t)
            return False
        if self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.prey, self.left = t, self.v("turns")
                warn(self.engine, "pack", f"The pack is on {t.name}: the tank taunts Sable to call them off",
                     self.left, t)
                self.say(f"\"Set the pack on {t.name}!\" A taunt on {self.boss.name} calls them off.")
                return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and self.prey is not None and is_taunt(ability):
            targets = target if isinstance(target, (list, tuple)) else [target]
            if self.boss in targets or getattr(ability, "taunts_all", False):
                self.say(f"{actor.name} draws {self.boss.name}'s eye, and the pack breaks off {self.prey.name}.")
                self.prey = None
                unwarn(self.engine, "pack")

    def hint(self, out):
        if self.prey is not None:
            out["taunt"] = self.boss


@boss("Magister Yvaine")
class MagisterYvaine(Encounter):
    OWNS = ("Leech Arcana", "Yvaine's Hex")
    # the Hex on normal and Leech Arcana only on heroic (the 17 Dec 2026 audit): the Turnkey asks Durnholde for its
    # interrupt, so Yvaine's normal answer is the magic dispel
    NORMAL = {"every": 4, "drain": 0, "heal": 0.06, "hex": -40}
    HEROIC = {"every": 4, "drain": 0.6, "heal": 0.15, "hex": -60, "kit_damage": 1.5}
    ATLAS = (
        ('Leech Arcana', "Every {v:every} turns, a 2-turn cast. Drains {pct:drain} of every caster's mana and heals {boss} for {hp:heal}.", {'when': 'drain'}),
        ("Yvaine's Hex", 'Magic. Every 5 turns, hexes the healer for 4 turns: healing done reduced by {pctp:hex}.', {'when': 'hex'}),
    )

    def boss_turn(self):
        if self.gathered():
            for a in self.allies():
                if getattr(a, "max_mana", 0) or getattr(a, "mana", 0):
                    mx = getattr(a, "max_mana", 0) or getattr(a, "mana", 0)
                    a.current_mana = max(0, getattr(a, "current_mana", 0) - int(mx * self.v("drain")))
            amt = int(self.boss.max_health * self.v("heal"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name}'s Leech Arcana pulls the mana out of every caster and into her (+{amt}).")
            unwarn(self.engine, "leech")
            return True
        if self.v("hex") and self.every(5, 3):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_yhex", "Yvaine's Hex", 4, stat_mods={"healing_done_pct": self.v("hex")},
                               dispel="magic")
                warn(self.engine, "yhex", f"Yvaine's Hex on {t.name}: dispel the magic", None, t)
                return True
        if self.v("drain") and not self.casting() and self.every(self.v("every"), 2):
            self.gather("Leech Arcana", window=2)
            warn(self.engine, "leech", "Leech Arcana: interrupt it or lose your mana", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "leech")
        if not any(self.effect(a, "enc_yhex") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "yhex")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_yhex"):
                out["dispel"].append((a, "magic"))


@boss("The Turnkey")
class TheTurnkey(Encounter):
    OWNS = ("Still Turning the Lock",)
    NORMAL = {"every": 4, "turns": 2, "takes": 1}
    HEROIC = {"every": 4, "turns": 3, "takes": 2, "kit_damage": 2.6}
    ATLAS = (
        ('Still Turning the Lock', 'Every {v:every} turns, a 2-turn cast at {v:takes} party member(s). Shuts them out of the fight for {turns:turns}.'),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for t in held.get("who") or []:
                if t.is_alive() and t in self.allies():
                    self.remove(t, self.v("turns"), "Locked Out", "enc_locked",
                                on_return=lambda a: unwarn(self.engine, "lock"))
                    self.say(f"The lock turns, and {t.name} is shut out of the fight for {self.v('turns')} turns.")
            return True
        if not self.casting() and not self.removed and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            pool = [a for a in self.allies() if a is not tank]
            who = random.sample(pool, min(self.v("takes"), len(pool))) if pool else []
            if who:
                self.gather("Still Turning the Lock", window=2, who=who)
                warn(self.engine, "lock", f"The lock turns on {', '.join(a.name for a in who)}: interrupt it", 2,
                     who[0])
                return True
        return False

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Baron Aliden Perenolde")
class BaronPerenolde(Encounter):
    OWNS = ("Bleed the Lowlands", "Call the Syndicate")
    # the Syndicate only on heroic (the 17 Dec 2026 audit): Varth's spellbinders already ask Durnholde to kill adds
    NORMAL = {"bleed_every": 3, "bleed": 0.036, "fury": 35, "syndicate": False}
    HEROIC = {"bleed_every": 4, "bleed": 0.08, "fury": 80, "syndicate": True, "kit_damage": 1.5}
    ATLAS = (
        ('Bleed the Lowlands', 'Every {v:bleed_every} turns, opens a cut on every party member: {dmg:bleed} Physical damage every turn for 4 turns.'),
        ('Call the Syndicate', 'At 60% health, two Syndicate Bandits pour in.', {'when': 'syndicate', 'seen': ('Syndicate!',)}),
        ("Perenolde's Fury", 'At 25% health: deals {pctp:fury} more damage for the rest of the fight.', {'seen': ('stops holding back',)}),
    )

    def boss_turn(self):
        if self.crossed(0.6, "p2") and self.v("syndicate"):
            self.phase = 2
            self.summon("Syndicate Bandit", 2, role="syndicate", hp=0.05, damage=0.6, row="front")
            self.say(f"\"Syndicate!\" {self.boss.name}'s men pour in. Cut them down.")
            return True
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.effect_on(self.boss, "enc_perenolde_fury", "Perenolde's Fury", 99,
                           stat_mods={"damage_dealt_pct": self.v("fury")}, kind="buff")
            warn(self.engine, "pfury", "Perenolde's Fury: the tank braces, burn him down", None, tank_of(self.engine))
            self.say(f"{self.boss.name} stops holding back.")
        if self.every(self.v("bleed_every"), 2):
            for a in self.allies():
                self.effect_on(a, "enc_lowlands", "Bleed the Lowlands", 4, kind="dot",
                               potency=self.set_damage(self.v("bleed")))
            self.say(f"{self.boss.name}'s blade opens a cut on every one of you.")
            return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("syndicate")
        if self.phase == 3:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
