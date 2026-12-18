"""
Ragefire Chasm (13-16): the Searing Blade's caves under Orgrimmar. docs/encounter_rollout.md, batch 1; audited 17 Dec
2026 (tools/audit_dungeon_bosses.py holds the kits and lore).

The rule: the Searing Blade. In two fights, Jergosh's and Grulgash's, a cultist chants at the boss's side, and while the
chant goes on the boss is empowered. Kill the cultist first. It used to run in every fight, which made the whole
chasm one lesson seven times; Kyle, 17 Dec 2026: "for teaching maybe about 25-30% of the fights max? I do want
variety". So it's two of eight, and no boss's own fight asks for kill priority. Under level 20 a normal boss gets one
mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist. Seven bosses, seven answers.

  Oggleflint              Warband Bellow: his troggs go for the healer (taunt them off). Heroic, from half health:
                          Crushing Roar, the whole party, shared (brace).
  Taragaman the Hungerer  Molten Hide: for two turns, anyone who hits him with a weapon gets burned (melee hold, casters
                          go). Heroic, from half health: Fire Nova, gathered on the whole party (interrupt it).
  Jergosh the Invoker     Dark Mending: gathers a big heal on himself (interrupt it). The rule's chanter. Heroic:
                          Searing Chains on the healer, landing two turns later (shield them or use a defensive).
  Bazzalan                Bazzalan's Venom: it builds in the tank until it's cured (cure the poison). Heroic: Garrote,
                          someone taken out of the fight (burst them free).
  Grulgash the Pitbreaker Pit-Hammer: raises his hammer over the tank and brings it down two turns later (the tank's
                          defensive). The rule's chanter. Heroic: the slam quakes the whole party too.
  Acolyte Zhurra Bloodhex Blood Hex: it jumps to someone new every turn until it's removed (remove the curse). Heroic:
                          Hex of Weakness halves the healer's healing until a magic dispel.
  Cinderfang              Cinder Spray: burning cinders across a row (brace). Heroic: Pyroclasm, a race once it's hurt.
"""
from combat.encounters import boss, rule
import random

from combat.encounters.patterns import M, Patterned
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_offensive, is_spell, tank_of, warn,
                                    unwarn)


@rule("Ragefire Chasm")
class SearingBlade(BossRule):
    ONLY = ("Jergosh the Invoker", "Grulgash the Pitbreaker")
    NORMAL = {"hp": 0.06, "empower": 15}
    HEROIC = {"hp": 0.05, "empower": 20}
    ATLAS_NAME = 'The Searing Blade'
    ATLAS = (
        ('The Searing Blade', "In Jergosh's and Grulgash's fights, a Searing Blade Invoker chants at the boss's side: while he lives, the boss deals {pctp:empower} more damage.", {'seen': ('Searing Chant',)}),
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
class Oggleflint(Patterned):
    """Warband Bellow: his troggs go for whoever's healing until someone pulls them off."""
    KIT = (1.0, 1.1)
    MECHS = [M("fixate", "Warband Bellow", every=(5, 3), first=3, creatures=["Ragefire Trogg"]),
             M("soak", "Crushing Roar", heroic=True, every=(0, 5), turns=2, power=(0.0, 4.0))]


@boss("Taragaman the Hungerer")
class Taragaman(Encounter):
    OWNS = ('Molten Hide', 'Fire Nova')
    NORMAL = {"every": 5, "turns": 2, "burn": 0.1, "nova": 0}
    HEROIC = {"every": 3, "turns": 2, "burn": 0.8, "nova": 1.1, "nova_every": 3, "nova_from": 0.8, "kit_damage": 0.8}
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
    HEROIC = {"every": 4, "heal": 0.35, "chains": 1.5, "chains_every": 4}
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
class Bazzalan(Patterned):
    """Bazzalan's Venom: it builds in the tank until it's cured. Heroic: Garrote, someone pulled out of the fight."""
    KIT = (1.0, 0.6)
    MECHS = [M("stack", "Bazzalan's Venom", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.05, 0.26), dispel="poison", school="nature", answer="cure the poison"),
             M("remove", "Garrote", heroic=True, every=(0, 5), first=4, turns=(0, 3), free=(0.0, 0.2), dot=(0.0, 1.2))]


@boss("Grulgash the Pitbreaker")
class Grulgash(Encounter):
    OWNS = ('Pit-Hammer', 'Quake Slam')
    NORMAL = {"every": 5, "hammer": 0.4, "quake": 0}
    HEROIC = {"every": 6, "hammer": 7.0, "quake": 0.5, "kit_damage": 0.85}   # a gap a tank's defensive can answer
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
class ZhurraBloodhex(Patterned):
    """Blood Hex: a curse that jumps to someone new every turn until it's removed. Heroic: Hex of Weakness on the
    healer, until a magic dispel."""
    KIT = (1.0, 0.8)
    MECHS = [M("spread", "Blood Hex", every=(4, 3), first=2, power=(0.12, 0.5), dispel="curse", school="shadow"),
             M("stack", "Hex of Weakness", heroic=True, at="healer", every=(0, 4), first=3, cap=(0, 3), lasts=(8, 8),
               power=(0.0, 0.2), dispel="magic", school="shadow", answer="dispel it (magic)")]


@boss("Cinderfang")
class Cinderfang(Patterned):
    """Cinder Spray: burning cinders across a row. Heroic: Pyroclasm, worse every turn once it's hurt."""
    KIT = (0.85, 0.6)
    MECHS = [M("row", "Cinder Spray", every=(5, 4), first=2, turns=2, power=(0.3, 1.2), school="fire"),
             M("timer", "Pyroclasm", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 8))]
