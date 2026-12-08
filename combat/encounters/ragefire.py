"""
Ragefire Chasm (13-16): the Searing Blade's caves under Orgrimmar. docs/encounter_rollout.md, batch 1.

The rule: the Searing Blade. Every boss fight opens with a cultist chanting at the boss's side; while the chant goes on
the boss is empowered. Kill the cultist first, and the whole fight gets easier. Ragefire teaches target priority.
Under level 20 a normal boss gets one mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist.

  Oggleflint              Warband Bellow: calls troggs every few turns. Heroic, from half health: Crushing Roar, a
                          blast on the whole party two turns out (brace).
  Taragaman the Hungerer  Molten Hide: for two turns, anyone who hits him with a weapon gets burned (melee hold, casters
                          go). Heroic, from half health: Fire Nova, gathered on the whole party (interrupt it).
  Jergosh the Invoker     Dark Mending: gathers a big heal on himself (interrupt it). Heroic: Searing Chains on the
                          healer, landing two turns later (shield them or use a defensive).
  Bazzalan                Call the Shamans: every shaman his kit calls wards him with a damage shield each turn it
                          lives (kill them; they stand in the back row, so it's a job for ranged and casters).
                          Heroic, from half health: Bazzalan's Curse on two of the party (dispel the curse).
  Grulgash the Pitbreaker Pit-Hammer: raises his hammer over the tank and brings it down two turns later (the tank's
                          defensive cooldown). Heroic: the slam quakes the whole party too.
  Acolyte Zhurra Bloodhex Call the Diggers: while any digger her kit calls lives, Blood Mending heals her every turn
                          (kill them).
                          Heroic: Hex of Weakness halves the healer's healing until a magic dispel.
  Cinderfang              Ember Frenzy: frenzies on the tank for two turns, announced (the tank braces). Heroic, from
                          half health: Pyroclasm on the whole party every few turns.
"""
from combat.encounters import boss, rule
import random

from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_offensive, is_spell, tank_of, warn,
                                    unwarn)


@rule("Ragefire Chasm")
class SearingBlade(BossRule):
    NORMAL = {"hp": 0.06, "empower": 15}
    HEROIC = {"hp": 0.05, "empower": 20}
    ATLAS_NAME = 'The Searing Blade'
    ATLAS = (
        ('The Searing Blade', "A Searing Blade Invoker chants at the boss's side for the whole fight: while he lives, the boss deals {pctp:empower} more damage.", {'seen': ('Searing Chant',)}),
    )

    def start(self):
        if not self.active:
            return
        got = self.summon("Searing Blade Invoker", 1, role="chanter", hp=self.v("hp"), damage=0.4, row="front")
        if got:
            self.effect_on(self.boss, "enc_chant", "Searing Chant", 99,
                           stat_mods={"damage_dealt_pct": self.v("empower")}, kind="buff")
            warn(self.engine, "chant", "Searing Chant: kill the Invoker and the boss weakens")
            self.say(f"A Searing Blade Invoker chants at {self.boss.name}'s side, and the fire in it rises. Kill the "
                     f"Invoker first.")

    def tick(self, actor):
        if self.effect(self.boss, "enc_chant") and not self.adds("chanter"):
            self._strip(self.boss, "enc_chant")
            unwarn(self.engine, "chant")
            self.say(f"The chant breaks off, and the fire in {self.boss.name} gutters.")

    def hint(self, out):
        out["focus"] += self.adds("chanter")


@boss("Oggleflint")
class Oggleflint(Encounter):
    OWNS = ('Crushing Roar',)
    NORMAL = {"every": 5, "count": 2, "hp": 0.05, "roar": 0}
    HEROIC = {"every": 4, "count": 2, "hp": 0.04, "roar": 0.25, "roar_every": 5, "kit_damage": 0.6}
    ATLAS = (
        ('Warband Bellow', 'Every {v:every} turns, {v:count} Ragefire Troggs come running.', {'seen': ('Warband Bellow',)}),
        ('Crushing Roar', 'Below 50% health, every {v:roar_every} turns: after a 2-turn warning, deals {dmg:roar} Physical damage to every party member.', {'when': 'roar'}),
    )

    def boss_turn(self):
        due = self.tele_due("roar")
        if due:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("roar")) // (2 if braced(a) else 1))
            self.say(f"{self.boss.name}'s Crushing Roar slams into the whole party!")
            return True
        if self.v("roar") and self.hp() <= 0.5 and not self.telegraphed("roar") and self.every(self.v("roar_every"), 1):
            self.telegraph("roar", None, 2, "Crushing Roar on everyone: brace")
            self.say(f"{self.boss.name} draws a huge breath.")
            return False
        if self.every(self.v("every"), 3):
            got = self.summon("Ragefire Trogg", self.v("count"), role="trogg", hp=self.v("hp"), damage=0.5)
            if got:
                self.say(f"{self.boss.name}'s Warband Bellow brings {len(got)} troggs running.")
                return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("trogg")
        if self.telegraphed("roar"):
            out["defend"] += self.allies()


@boss("Taragaman the Hungerer")
class Taragaman(Encounter):
    OWNS = ('Molten Hide', 'Fire Nova')
    NORMAL = {"every": 5, "turns": 2, "burn": 0.1, "nova": 0}
    HEROIC = {"every": 3, "turns": 2, "burn": 0.6, "nova": 0.6, "nova_every": 3, "nova_from": 0.8}
    ATLAS = (
        ('Molten Hide', 'Every {v:every} turns, his hide runs molten for {turns:turns}: anyone who hits him with a weapon takes {dmg:burn} Fire damage.'),
        ('Fire Nova', 'Below {pct:nova_from} health, every {v:nova_every} turns: a 2-turn cast. Deals {dmg:nova} Fire damage to every party member.', {'when': 'nova'}),
    )

    def start(self):
        self.hide = 0

    def boss_turn(self):
        held = self.gathered()
        if held:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("nova")), "fire")
            self.say(f"{self.boss.name}'s Fire Nova engulfs the whole party!")
            unwarn(self.engine, "nova")
            return True
        if self.hide:
            self.hide -= 1
            if not self.hide:
                self._strip(self.boss, "enc_molten")
                unwarn(self.engine, "molten")
                self.say(f"{self.boss.name}'s hide cools.")
            else:
                warn(self.engine, "molten", "Molten Hide: weapon hits burn the attacker", self.hide)
        if self.v("nova") and self.hp() <= (self.v("nova_from") or 0.5) and not self.casting() and self.every(self.v("nova_every"), 1):
            self.gather("Fire Nova", window=2)
            warn(self.engine, "nova", "Fire Nova: interrupt it", 2)
            return True
        if not self.hide and self.every(self.v("every"), 3):
            self.hide = self.v("turns")
            self.effect_on(self.boss, "enc_molten", "Molten Hide", 99, kind="buff")
            warn(self.engine, "molten", "Molten Hide: weapon hits burn the attacker", self.hide)
            self.say(f"{self.boss.name}'s hide runs molten. Anyone who hits him with a weapon now gets burned.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.hide and ok and is_offensive(ability) and not is_spell(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            dealt = self.hit(actor, self.set_damage(self.v("burn")), "fire")
            self.say(f"{actor.name} is burned by the Molten Hide for {dealt}.")

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "nova")

    def hint(self, out):
        if self.hide:
            out["hold"] = "attack"
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Jergosh the Invoker")
class Jergosh(Encounter):
    OWNS = ('Dark Mending', 'Searing Chains')
    NORMAL = {"every": 5, "heal": 0.1, "chains": 0}
    HEROIC = {"every": 4, "heal": 0.25, "chains": 0.8, "chains_every": 4}
    ATLAS = (
        ('Dark Mending', 'Every {v:every} turns, a 2-turn cast. Heals {boss} for {hp:heal}.'),
        ('Searing Chains', 'Every {v:chains_every} turns, wraps a party member in chains that tighten 2 turns later for {dmg:chains} Fire damage.', {'when': 'chains'}),
    )

    def boss_turn(self):
        due = self.tele_due("chains")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("chains")) // (2 if braced(t) else 1), "fire")
                self.say(f"Searing Chains close on {t.name} for {dealt}!")
            return True
        held = self.gathered()
        if held:
            amt = int(self.boss.max_health * self.v("heal"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name} finishes Dark Mending (+{amt}).")
            unwarn(self.engine, "mend")
            return True
        if self.v("chains") and not self.telegraphed("chains") and self.every(self.v("chains_every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.telegraph("chains", t, 2, f"Searing Chains on {t.name}: shield them or use a defensive")
                self.say(f"{self.boss.name} wraps Searing Chains around {t.name}. They tighten in two turns.")
                return True
        if not self.casting() and self.every(self.v("every"), 3):
            self.gather("Dark Mending", window=2)
            warn(self.engine, "mend", "Dark Mending: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "mend")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        c = self.telegraphed("chains")
        if c:
            out["defend"].append(c["target"])


@boss("Bazzalan")
class Bazzalan(Encounter):
    OWNS = ("Bazzalan's Curse",)
    NORMAL = {"ward": 0.015, "ward_cap": 0.12, "curse": 0}          # per shaman his kit called, per boss turn
    HEROIC = {"ward": 0.02, "ward_cap": 0.15, "curse": 0.04, "curse_every": 6, "kit_damage": 0.6}  # his own kit was a wall here before the script
    ATLAS = (
        ("Shaman's Ward", 'Each Ragefire Shaman alive adds a {hp:ward} shield to {boss} every turn, up to {hp:ward_cap}.', {'seen': ("Shaman's Ward",)}),
        ("Bazzalan's Curse", 'Curse. Below 50% health, every {v:curse_every} turns: curses two party members for {dmg:curse} Shadow damage every turn for 5 turns.', {'when': 'curse'}),
    )

    def boss_turn(self):
        if self.v("curse") and self.hp() <= 0.5 and self.every(self.v("curse_every"), 1):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                self.effect_on(t, "enc_bazz_curse", "Bazzalan's Curse", 5, kind="dot",
                               potency=self.set_damage(self.v("curse")), school="shadow", dispel="curse")
            warn(self.engine, "curse", "Bazzalan's Curse: dispel the curse")
            self.say(f"{self.boss.name} lays his curse on two of you.")
            return True
        return False

    def tick(self, actor):
        shamans = self.kit_adds("Ragefire Shaman")
        if actor is self.boss and self.boss.is_alive() and shamans:
            e = self.effect(self.boss, "enc_shaman_ward")
            add = int(self.boss.max_health * self.v("ward") * len(shamans))
            cap = int(self.boss.max_health * self.v("ward_cap"))
            if e is not None:
                e.absorb = min(cap, getattr(e, "absorb", 0) + add)
            else:
                self.effect_on(self.boss, "enc_shaman_ward", "Shaman's Ward", 99, kind="buff", absorb=add)
            warn(self.engine, "shaman", "The shaman is warding him: kill it")
        elif not shamans:
            unwarn(self.engine, "shaman")
        if not any(self.effect(a, "enc_bazz_curse") for a in self.allies()):
            unwarn(self.engine, "curse")

    def hint(self, out):
        out["focus"] += self.kit_adds("Ragefire Shaman")
        for a in self.allies():
            if self.effect(a, "enc_bazz_curse"):
                out["dispel"].append((a, "curse"))


@boss("Grulgash the Pitbreaker")
class Grulgash(Encounter):
    OWNS = ('Pit-Hammer', 'Quake Slam')
    NORMAL = {"every": 5, "hammer": 0.4, "quake": 0}
    HEROIC = {"every": 3, "hammer": 1.3, "quake": 0.4}
    ATLAS = (
        ('Pit-Hammer', 'Every {v:every} turns, raises the hammer over the tank and brings it down 2 turns later for {dmg:hammer} Physical damage.'),
        ('Quake Slam', 'When the hammer lands, the floor quakes under everyone else for {dmg:quake} Physical damage.', {'when': 'quake', 'seen': ('floor quakes',)}),
    )

    def boss_turn(self):
        due = self.tele_due("hammer")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                blunted = braced(t)
                dealt = self.hit(t, self.set_damage(self.v("hammer")) // (2 if blunted else 1))
                self.say(f"The Pit-Hammer comes down on {t.name} for {dealt}{' (braced)' if blunted else ''}!")
            if self.v("quake"):
                for a in self.allies():
                    if a is not t:
                        self.hit(a, self.set_damage(self.v("quake")))
                self.say("The floor quakes under everyone else.")
            return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("hammer", t, 2, f"Pit-Hammer over {t.name}: defensive cooldown")
                self.say(f"{self.boss.name} raises the Pit-Hammer over {t.name}. It comes down in two turns.")
                return True
        return False

    def hint(self, out):
        h = self.telegraphed("hammer")
        if h:
            out["defend"].append(h["target"])


@boss("Acolyte Zhurra Bloodhex")
class ZhurraBloodhex(Encounter):
    OWNS = ('Hex of Weakness', 'Blood Mending')
    NORMAL = {"mend": 0.015, "hex": 0}                              # per digger her kit called, per boss turn
    HEROIC = {"mend": 0.015, "hex": -50, "hex_every": 6}
    ATLAS = (
        ('Blood Mending', 'Each Ragefire Digger alive heals {boss} for {hp:mend} every turn.'),
        ('Hex of Weakness', 'Magic. Every {v:hex_every} turns, hexes a party member for 4 turns: their healing done is reduced by {pctp:hex}.', {'when': 'hex'}),
    )

    def boss_turn(self):
        if self.v("hex") and self.every(self.v("hex_every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_hex_weak", "Hex of Weakness", 4, stat_mods={"healing_done_pct": self.v("hex")},
                               dispel="magic")
                warn(self.engine, "hex", f"Hex of Weakness on {t.name}: dispel the magic", None, t)
                self.say(f"{self.boss.name} hexes {t.name}: their healing is halved until it's dispelled.")
                return True
        return False

    def tick(self, actor):
        diggers = self.kit_adds("Ragefire Digger")
        if actor is self.boss and self.boss.is_alive() and diggers:
            self.boss.heal(int(self.boss.max_health * self.v("mend") * len(diggers)))
            self._atlas("Blood Mending")
            warn(self.engine, "digger", "Blood Mending feeds on the diggers: kill them")
        elif not diggers:
            unwarn(self.engine, "digger")
        if not any(self.effect(a, "enc_hex_weak") for a in self.allies()):
            unwarn(self.engine, "hex")

    def hint(self, out):
        out["focus"] += self.kit_adds("Ragefire Digger")
        for a in self.allies():
            if self.effect(a, "enc_hex_weak"):
                out["dispel"].append((a, "magic"))


@boss("Cinderfang")
class Cinderfang(Encounter):
    OWNS = ('Ember Frenzy', 'Pyroclasm')
    NORMAL = {"every": 6, "turns": 2, "frenzy": 25, "pyro": 0}
    HEROIC = {"every": 5, "turns": 2, "frenzy": 25, "pyro": 0.12, "pyro_every": 5, "kit_damage": 0.8}
    ATLAS = (
        ('Ember Frenzy', 'Every {v:every} turns, works into a frenzy for {turns:turns}: deals {pctp:frenzy} more damage.'),
        ('Pyroclasm', 'Below 50% health, every {v:pyro_every} turns: deals {dmg:pyro} Fire damage to every party member.', {'when': 'pyro'}),
    )

    def start(self):
        self.frenzy = 0

    def boss_turn(self):
        if self.v("pyro") and self.hp() <= 0.5 and self.every(self.v("pyro_every"), 1):
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("pyro")), "fire")
            self.say(f"Pyroclasm: {self.boss.name} shakes burning cinders over the whole party.")
        if self.frenzy:
            self.frenzy -= 1
            if not self.frenzy:
                self._strip(self.boss, "enc_ember")
                unwarn(self.engine, "ember")
            else:
                warn(self.engine, "ember", "Ember Frenzy: the tank braces", self.frenzy, tank_of(self.engine))
            return False
        if self.due_next_frenzy():
            warn(self.engine, "ember", "Cinderfang is working into a frenzy", 1, tank_of(self.engine))
        if self.every(self.v("every"), 4):
            self.frenzy = self.v("turns")
            self.effect_on(self.boss, "enc_ember", "Ember Frenzy", self.frenzy + 1,
                           stat_mods={"damage_dealt_pct": self.v("frenzy")}, kind="buff")
            warn(self.engine, "ember", "Ember Frenzy: the tank braces", self.frenzy, tank_of(self.engine))
            self.say(f"{self.boss.name} throws back its head and works itself into an Ember Frenzy!")
            return True
        return False

    def due_next_frenzy(self):
        n, first = self.v("every"), 4
        t = self.turns + 1
        return t >= first and (t - first) % n == 0

    def hint(self, out):
        if self.frenzy or self.due_next_frenzy():
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
