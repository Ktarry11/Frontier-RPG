"""
Stromgarde Keep (31-34): the Syndicate in the ruined Arathi capital. docs/encounter_rollout.md, batch 2.

The rule: the old wards, in the Vault-Thing's fight only since the 18 Dec 2026 audit. Every few boss turns the keep's old Arathi wards flare, announced a turn ahead; for that turn,
anyone who casts a spell at the enemy takes arcane feedback (heals and shields on friends are safe). Damage casters hold
for the flare, weapons carry on. Stromgarde teaches holding
on the warning.
Every heroic (level 60) adds a twist.

  Grevan the Gatekeeper (32)  Shove Back: shoves the tank into the back row and goes for whoever's left in front, until
                              the tank taunts him back. Heroic: Barred Way, he takes much less damage from the front
                              row while the tank is shoved out.
  Sister Mollis (33)          False Absolution: gathers a big heal on herself (interrupt it). Heroic: Silence the Choir,
                              every caster silenced for a turn as she starts.
  Lord Falconcrest (34)       Executioner's Cut: picks out whoever's lowest and cuts them a turn later (top them up, or
                              shield them). Heroic: Last Son of Alterac, much harder hits under 30%.
  The Vault-Thing (34, last)  Two light phases: Grasp From Below, someone dragged out of the fight until the party hurts
                              it enough; from 60%, Reclaim, it strips a buff off someone every turn and heals for it.
                              Heroic: from 25%, Arcane Storm, gathered on everyone (interrupt it), and the wards flare
                              twice as often.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, is_offensive, is_spell, is_taunt, tank_of, warn, unwarn)
from combat.status_effects import EffectType, is_displayable_buff


@rule("Stromgarde Keep")
class OldWards(BossRule):
    # the Vault-Thing's fight only since the 18 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights
    # max? I do want variety"): the wards are the vault's, and its heroic doubles them
    ONLY = ("The Vault-Thing",)
    NORMAL = {"every": 4, "feedback": 0.25}
    HEROIC = {"every": 4, "feedback": 0.4}
    ATLAS_NAME = 'The Old Wards'
    ATLAS = (
        ('The Old Wards', "In the Vault-Thing's fight, every {v:every} boss turns, after a 1-turn warning, the old Arathi wards flare for a turn: any spell cast at an enemy burns the caster for {dmg:feedback} Arcane damage. On heroic, they flare twice as often around the Vault-Thing.", {'seen': ('wards in the walls flare',)}),
    )

    def start(self):
        self.flaring = False

    def _every(self):
        n = self.v("every")
        return max(2, n // 2) if (self.heroic and self.boss.name == "The Vault-Thing") else n

    def boss_turn(self):
        if self.flaring:
            self.flaring = False
            unwarn(self.engine, "wards")
        if self.due_next(self._every(), 3):
            warn(self.engine, "wards", "The old wards are waking: casters hold next turn", 1)
        if self.every(self._every(), 3):
            self.flaring = True
            warn(self.engine, "wards", "The wards flare: spells burn the caster this turn", 1)
            self.say("The old Arathi wards in the walls flare white. Cast now and they burn you for it.")
        return False

    def on_ability(self, actor, ability, target, ok):
        # spells cast AT the enemy: a heal or a shield on a friend is safe, so the healer keeps working through a flare
        if self.flaring and ok and is_spell(ability) and is_offensive(ability) \
                and actor in getattr(self.engine, "allies", []):
            dealt = self.hit(actor, self.set_damage(self.v("feedback")), "arcane")
            self.say(f"The wards burn {actor.name} for casting ({dealt}).")

    def hint(self, out):
        if self.flaring:
            out["hold"] = "spells"


@boss("Grevan the Gatekeeper")
class GrevanGatekeeper(Encounter):
    OWNS = ("Shove Back", "Barred Way")
    NORMAL = {"every": 5, "barred": 0}
    HEROIC = {"every": 4, "barred": -0.6, "kit_damage": 2.0}
    ATLAS = (
        ('Shove Back', 'Every {v:every} turns, shoves the tank into the back row and turns on the rest of the party until taunted.', {'seen': ('shoves',)}),
        ('Barred Way', 'While the tank is shoved back, {boss} takes {pct:barred} less damage.', {'when': 'barred', 'seen': ('shoves',)}),
    )

    def start(self):
        self.shoved = None

    def _clear(self, note):
        if self.shoved is not None:
            self._strip(self.shoved, "enc_shoved")
        self.shoved = None
        self._strip(self.boss, "enc_barred_way")
        unwarn(self.engine, "shove")
        self.say(note)

    def boss_turn(self):
        if self.shoved is None and self.every(self.v("every"), 3):
            t = tank_of(self.engine)
            if t:
                self.shoved = t
                self.effect_on(t, "enc_shoved", "Shoved Back", 99, stat_mods={"forced_back": 1})
                aggro = self.engine.threat_tables.setdefault(self.boss, {})
                aggro[t] = 0
                self.engine._aggro.pop(self.boss, None)
                if self.v("barred"):
                    self.effect_on(self.boss, "enc_barred_way", "Barred Way", 99,
                                   stat_mods={"damage_taken_pct": self.v("barred")}, kind="buff")
                warn(self.engine, "shove", f"{t.name} shoved back: taunt him to get him off the others", None, t)
                self.say(f"{self.boss.name} shoves {t.name} into the back row and turns on whoever's left. A taunt "
                         f"brings him back.")
                return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and self.shoved is not None and is_taunt(ability):
            targets = target if isinstance(target, (list, tuple)) else [target]
            if self.boss in targets or getattr(ability, "taunts_all", False):
                self._clear(f"{actor.name} pulls {self.boss.name} back to the gate.")

    def hint(self, out):
        if self.shoved is not None:
            out["taunt"] = self.boss


@boss("Sister Mollis")
class SisterMollis(Encounter):
    OWNS = ("False Absolution", "Silence the Choir")
    NORMAL = {"every": 4, "heal": 0.1, "silence": False}
    HEROIC = {"every": 4, "heal": 0.25, "silence": True, "kit_damage": 1.8}  # True: off since batch 2 by mistake
    ATLAS = (
        ('False Absolution', 'Every {v:every} turns, a 2-turn cast. Heals {boss} for {hp:heal}.'),
        ('Silence the Choir', 'Silences every caster for 1 turn.', {'when': 'silence'}),
    )

    def boss_turn(self):
        if self.gathered():
            amt = int(self.boss.max_health * self.v("heal"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name} grants herself False Absolution (+{amt}).")
            unwarn(self.engine, "absolution")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("False Absolution", window=2)
            if self.v("silence"):
                from combat.encounters.base import healer_of
                h = healer_of(self.engine, self.allies())
                for a in self.allies():
                    # the choir is the damage casters: the healer keeps their voice
                    if a is not h and sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3:
                        self.effect_on(a, "enc_choir", "Silence the Choir", 1, stat_mods={"silenced": 1})
                self.say(f"\"Silence, the choir!\" Every caster's voice dies in their throat.")
            warn(self.engine, "absolution", "False Absolution: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "absolution")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        out["focus"] += self.kit_adds("Syndicate Watchman")


@boss("Lord Falconcrest")
class LordFalconcrest(Encounter):
    OWNS = ("Executioner's Cut", "Last Son of Alterac")
    NORMAL = {"every": 3, "cut": 0.546, "last": 0}
    HEROIC = {"every": 3, "cut": 1.4, "last": 80, "kit_damage": 1.6}
    ATLAS = (
        ("Executioner's Cut", 'Every {v:every} turns, measures the weakest party member and cuts 1 turn later for {dmg:cut} Physical damage.', {'seen': ("Executioner's Cut",)}),
        ('Last Son of Alterac', 'At 30% health: deals {pctp:last} more damage for the rest of the fight.', {'when': 'last', 'seen': ('last son of Alterac',)}),
    )

    def boss_turn(self):
        if self.v("last") and self.crossed(0.3, "last"):
            self.effect_on(self.boss, "enc_last_son", "Last Son of Alterac", 99,
                           stat_mods={"damage_dealt_pct": self.v("last")}, kind="buff")
            self.say(f"\"I am the last son of Alterac!\" {self.boss.name} fights like a cornered wolf.")
        due = self.tele_due("cut")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("cut")) // (2 if braced(t) else 1))
                self.say(f"The Executioner's Cut falls on {t.name} for {dealt}!")
            return True
        if not self.telegraphed("cut") and self.every(self.v("every"), 2):
            pool = self.allies()
            if pool:
                t = min(pool, key=lambda a: a.current_health / max(1, a.health))
                self.telegraph("cut", t, 1, f"Executioner's Cut at {t.name}: top them up or shield them")
                self.say(f"{self.boss.name} measures {t.name} for the Executioner's Cut.")
        return False

    def hint(self, out):
        s = self.telegraphed("cut")
        if s:
            out["defend"].append(s["target"])
        out["focus"] += self.kit_adds("Syndicate Footpad")


@boss("The Vault-Thing")
class TheVaultThing(Encounter):
    OWNS = ("Grasp From Below", "Reclaim", "Arcane Storm")
    # Arcane Storm only on heroic (the 18 Dec 2026 audit): Sister Mollis asks Stromgarde for its interrupt, so the
    # normal fight is the two light phases, the grasp and the reclaiming
    NORMAL = {"grasp_every": 5, "turns": 2, "free": 0.06, "reclaim": 0.03, "storm": 0, "storm_every": 3}
    HEROIC = {"grasp_every": 5, "turns": 3, "free": 0.09, "reclaim": 0.03, "storm": 0.45, "storm_every": 3}
    ATLAS = (
        ('Grasp From Below', 'Every {v:grasp_every} turns, drags a party member down into the vault floor: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage.', {'seen': ('reaches up out of the vault',)}),
        ('Reclaim', 'Below 60% health, every turn: takes a beneficial effect off a party member and heals for {hp:reclaim}.', {'seen': ('Reclaim',)}),
        ('Arcane Storm', 'Below 25% health, every {v:storm_every} turns: a 2-turn cast. Deals {dmg:storm} Arcane damage to every party member.', {'when': 'storm'}),
    )

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("storm"), "arcane")
            self.say("Arcane Storm tears through the whole party!")
            unwarn(self.engine, "storm")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"{self.boss.name} begins to Reclaim what it's owed.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            if self.v("storm"):
                self.say(f"The air around {self.boss.name} starts to howl.")
        if self.v("storm") and self.phase == 3 and not self.casting() and self.every(self.v("storm_every"), 1):
            self.gather("Arcane Storm", window=2)
            warn(self.engine, "storm", "Arcane Storm: interrupt it", 2)
            return True
        if self.phase >= 2:
            pool = [a for a in self.allies() if any(is_displayable_buff(e) and e.effect_type == EffectType.BUFF
                                                    for e in getattr(a, "active_effects", []) or [])]
            if pool:
                t = random.choice(pool)
                buff = next(e for e in t.active_effects if is_displayable_buff(e) and e.effect_type == EffectType.BUFF)
                self._strip(t, buff.effect_id)
                self.boss.heal(int(self.boss.max_health * self.v("reclaim")))
                self.say(f"{self.boss.name} Reclaims {buff.name} from {t.name} and grows from it.")
        if not self.removed and self.every(self.v("grasp_every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, self.v("turns"), "Grasped", "enc_grasped", free_damage=need,
                            freed=f"{self.boss.name} loses its grip on {t.name}!",
                            on_return=lambda a: unwarn(self.engine, "grasp"))
                warn(self.engine, "grasp", f"{t.name} grasped from below: deal {need} damage to free them",
                     self.v("turns"), t)
                self.say(f"Something reaches up out of the vault floor and drags {t.name} down! Hurt it ({need}).")
                return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "storm")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
