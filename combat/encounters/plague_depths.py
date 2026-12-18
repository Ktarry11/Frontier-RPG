"""
Plague Depths (30-32, bosses 31-34): the plague works under the city. docs/encounter_rollout.md, batch 2.

The rule: the plague, in Voss's and Zul'keth's fights only since the 18 Dec 2026 audit. Every few boss turns the plague takes someone, and it stacks if it lands again. A disease cure
clears it (a priest's Cure Disease, a paladin's Purify, a shaman's Cure Disease). Several bosses here feed on it, so a
party that leaves the plague standing pays twice. Plague Depths teaches curing disease.
Every heroic (level 60) adds a twist.

  Plagueweaver Vex (31)           Pestilence: gathered; if it lands, everyone takes a stack of the plague (interrupt it).
                                  Heroic: Shadow Shield, a damage shield as she starts to weave.
  The Infected Noble (32)         Curse of Nobility: a curse on the tank, much less damage dealt (remove it). Heroic:
                                  Undead Might, harder every turn the curse stays.
  Plague Keeper Voss (32)         Plague Transmission: marks someone; two turns later their plague bursts onto their
                                  whole row (cure them first). Heroic: every worm his kit calls carries the plague.
  Vile Plague Abomination (33)    Putrid Explosion: a burst on everyone two turns out (shields, defensives, heal ahead),
                                  harder for every plague stack in the party. Heroic: Plague Aura, a constant drain.
  Dark Sorcerer Zul'keth (34,     Three phases: Corruption Hex halves the healer's healing (dispel the magic); from 60%,
  last)                           Plague Heart Power, his hits grow with every plague stack in the party, with his own
                                  rats; from 25%, Sorcerer's Aegis and Plague Bolt on everyone (break the shield, race).
                                  Heroic: the plague comes twice as often.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, tank_of, warn, unwarn)


def plague_stacks(engine):
    total = 0
    for a in getattr(engine, "allies", []):
        for e in getattr(a, "active_effects", []) or []:
            if getattr(e, "effect_id", None) == "enc_plague":
                total += getattr(e, "_stacks", 1)
    return total


def plague(enc, a):
    rule_ = next((s for s in getattr(enc.engine, "_encounters", []) if isinstance(s, ThePlague)), None)
    power = rule_.v("plague") if rule_ else 0.02
    n = enc.stack_on(a, "enc_plague", "Plague", 3, 8, power=power, school="nature", dispel="disease")
    warn(enc.engine, "plague", "The Plague: cure the disease", None, a)
    return n


@rule("Plague Depths")
class ThePlague(BossRule):
    # Voss's and Zul'keth's fights only since the 18 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights
    # max? I do want variety"): Voss's Transmission needs the plague to burst and Zul'keth's power feeds on it. Two of
    # five, a little over, because those two fights are built on it.
    ONLY = ("Plague Keeper Voss", "Dark Sorcerer Zul'keth")
    NORMAL = {"every": 4, "plague": 0.03}
    HEROIC = {"every": 5, "plague": 0.025}
    ATLAS_NAME = 'The Plague'
    ATLAS = (
        ('The Plague', "Disease. In Voss's and Zul'keth's fights, every {v:every} boss turns, the plague takes a party member: {dmg:plague} Nature damage every turn per stack, up to 3 stacks. Lasts 8 turns. On heroic, Zul'keth spreads it twice as often.", {'seen': ('plague takes',)}),
    )

    def _every(self):
        n = self.v("every")
        return max(2, n // 2) if (self.heroic and self.boss.name == "Dark Sorcerer Zul'keth") else n

    def boss_turn(self):
        if self.every(self._every(), 2):
            t = self.pick()
            if t:
                n = plague(self, t)
                self.say(f"The plague takes {t.name} ({n}).")
        return False

    def tick(self, actor):
        if not plague_stacks(self.engine):
            unwarn(self.engine, "plague")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_plague"):
                out["dispel"].append((a, "disease"))


@boss("Plagueweaver Vex")
class PlagueweaverVex(Encounter):
    OWNS = ("Pestilence", "Shadow Shield")
    NORMAL = {"every": 4, "shield": 0}
    HEROIC = {"every": 4, "shield": 0.12, "kit_damage": 1.5}
    ATLAS = (
        ('Pestilence', 'Every {v:every} turns, a 2-turn cast. Gives every party member a stack of the plague.'),
        ('Shadow Shield', 'As the cast begins, shields himself for {hp:shield} for 3 turns.', {'when': 'shield', 'seen': ('Pestilence',)}),
    )

    def boss_turn(self):
        if self.gathered():
            for a in self.allies():
                plague(self, a)
            self.say(f"{self.boss.name}'s Pestilence rolls through the party: the plague on everyone!")
            unwarn(self.engine, "pest")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Pestilence", window=2)
            if self.v("shield"):
                self.effect_on(self.boss, "enc_sshield", "Shadow Shield", 3, kind="buff",
                               absorb=int(self.boss.max_health * self.v("shield")))
            warn(self.engine, "pest", "Pestilence: interrupt it or everyone catches the plague", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "pest")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("The Infected Noble")
class InfectedNoble(Encounter):
    OWNS = ("Curse of Nobility", "Undead Might")
    NORMAL = {"every": 4, "weak": -40, "might": 0}
    HEROIC = {"every": 4, "weak": -60, "might": 40, "kit_damage": 1.8}
    ATLAS = (
        ('Curse of Nobility', 'Curse. Every {v:every} turns, curses the tank for 6 turns: the damage they deal is reduced by {pctp:weak}.'),
        ('Undead Might', 'While the tank is cursed, {boss} deals {pctp:might} more damage for every boss turn.', {'when': 'might', 'seen': ('Curse of Nobility',)}),
    )

    def start(self):
        self.might = 0

    def boss_turn(self):
        t = tank_of(self.engine)
        cursed = t is not None and self.effect(t, "enc_nobility")
        if cursed and self.v("might"):
            self.might += 1
            self.effect_on(self.boss, "enc_might", f"Undead Might x{self.might}", 99,
                           stat_mods={"damage_dealt_pct": self.might * self.v("might")}, kind="buff")
        if not cursed and self.every(self.v("every"), 2) and t:
            self.effect_on(t, "enc_nobility", "Curse of Nobility", 6, stat_mods={"damage_dealt_pct": self.v("weak")},
                           dispel="curse")
            warn(self.engine, "nobility", f"Curse of Nobility on {t.name}: remove the curse", None, t)
            self.say(f"{self.boss.name} lays the Curse of Nobility on {t.name}: their blows go weak.")
            return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_nobility") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "nobility")
            if self.might:
                self.might = 0
                self._strip(self.boss, "enc_might")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_nobility"):
                out["dispel"].append((a, "curse"))


@boss("Plague Keeper Voss")
class PlagueKeeperVoss(Encounter):
    OWNS = ("Plague Transmission",)
    NORMAL = {"every": 4, "burst": 0.109, "worms": False}
    HEROIC = {"every": 4, "burst": 0.22, "worms": True, "kit_damage": 1.4}
    ATLAS = (
        ('Plague Transmission', "Every {v:every} turns, marks a party member. 2 turns later the plague in them bursts across their row: {dmg:burst} Nature damage per plague stack they carry. Nothing happens if they're clean."),
        ('Rot Worms', 'Every Rot Worm alive bites a stack of the plague into a party member each of its turns.', {'when': 'worms', 'seen': ('Plague Transmission',)}),
    )

    def boss_turn(self):
        due = self.tele_due("trans")
        if due:
            t = due["target"]
            e = self.effect(t, "enc_plague") if t.is_alive() else None
            if e is not None:
                from combat import rows
                row = rows.row_of(t)
                n = getattr(e, "_stacks", 1)
                for a in [a for a in self.allies() if rows.row_of(a) == row]:
                    self.hit(a, self.set_damage(self.v("burst") * n), "nature")
                    if a is not t:
                        plague(self, a)
                self.say(f"The plague in {t.name} bursts across the {row} row!")
            else:
                self.say(f"The Plague Transmission fizzles: {t.name} was clean.")
            return True
        if not self.telegraphed("trans") and self.every(self.v("every"), 2):
            sick = [a for a in self.allies() if self.effect(a, "enc_plague")]
            t = random.choice(sick) if sick else self.pick()
            if t:
                if not self.effect(t, "enc_plague"):
                    plague(self, t)
                self.telegraph("trans", t, 2, f"Plague Transmission on {t.name}: cure them before it bursts")
                self.say(f"{self.boss.name} marks {t.name} for Plague Transmission.")
                return True
        return False

    def tick(self, actor):
        # heroic: a worm his kit called bites the plague into whoever it reaches, once each of its turns
        if self.v("worms") and getattr(actor, "name", None) == "Rot Worm" and actor.is_alive():
            t = self.pick()
            if t:
                plague(self, t)

    def hint(self, out):
        s = self.telegraphed("trans")
        if s:
            out["dispel"].insert(0, (s["target"], "disease"))
        if self.v("worms"):
            out["focus"] += self.kit_adds("Rot Worm")


@boss("Vile Plague Abomination")
class VilePlagueAbomination(Encounter):
    OWNS = ("Putrid Explosion", "Plague Aura")
    # kit_health on normal (5 Dec 2026, the boss sweep): a party playing the plague right lost 8 of 8 with him on
    # 11-24% - a damage race lost at the line, on 1.2x the health of the bosses round his level.
    NORMAL = {"every": 4, "boom": 0.2, "per_stack": 0.02, "aura": 0, "kit_health": 0.8}
    HEROIC = {"every": 4, "boom": 0.5, "per_stack": 0.05, "aura": 0.025, "kit_damage": 1.5}
    ATLAS = (
        ('Putrid Explosion', 'Every {v:every} turns, after a 2-turn warning, deals {dmg:boom} Shadow damage to every party member, plus {dmg:per_stack} for every plague stack in the party.'),
        ('Plague Aura', 'Deals {dmg:aura} Nature damage to every party member every turn.', {'when': 'aura', 'seen': ('Putrid Explosion',)}),
    )

    def boss_turn(self):
        if self.v("aura"):
            self.hit_all(self.v("aura"), "nature")
        due = self.tele_due("boom")
        if due:
            power = self.v("boom") + self.v("per_stack") * plague_stacks(self.engine)
            self.hit_all(power, "shadow", braced_halves=True)
            self.say(f"Putrid Explosion! The whole party is caught in the burst.")
            return True
        if not self.telegraphed("boom") and self.every(self.v("every"), 2):
            self.telegraph("boom", None, 2, "Putrid Explosion on everyone: cure the plague, shields, heal ahead")
            self.say(f"{self.boss.name} swells and splits at the seams.")
        return False

    def hint(self, out):
        if self.telegraphed("boom"):
            out["defend"] += self.allies()


@boss("Dark Sorcerer Zul'keth")
class DarkSorcererZulketh(Encounter):
    OWNS = ("Corruption Hex", "Plague Heart Power", "Sorcerer's Aegis")
    NORMAL = {"hex_every": 4, "hex": -50, "per_stack": 6, "aegis": 0.1, "bolt": 0.218, "bolt_every": 3}
    HEROIC = {"hex_every": 4, "hex": -60, "per_stack": 10, "aegis": 0.12, "bolt": 0.4, "bolt_every": 3, "kit_damage": 1.4}
    ATLAS = (
        ('Corruption Hex', 'Every {v:hex_every} turns, hexes the healer for 4 turns: healing done reduced by {pctp:hex}. Magic.'),
        ('Plague Heart Power', 'Below 60% health: deals {pctp:per_stack} more damage for every plague stack in the party.'),
        ("Sorcerer's Aegis", 'At 25% health, raises a shield of {hp:aegis}.'),
        ('Plague Bolts', 'Below 25% health, every {v:bolt_every} turns: deals {dmg:bolt} Shadow damage to every party member.'),
    )

    def boss_turn(self):
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"{self.boss.name} drinks the plague out of the air: Plague Heart Power.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.effect_on(self.boss, "enc_aegis", "Sorcerer's Aegis", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("aegis")))
            self.say(f"{self.boss.name} raises Sorcerer's Aegis and starts hurling Plague Bolts.")
        if self.phase == 3 and self.every(self.v("bolt_every"), 1):
            self.hit_all(self.v("bolt"), "shadow")
            self.say("Plague Bolts hammer the whole party.")
            return True
        if self.every(self.v("hex_every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_corr_hex", "Corruption Hex", 4, stat_mods={"healing_done_pct": self.v("hex")},
                               dispel="magic")
                warn(self.engine, "chex", f"Corruption Hex on {t.name}: dispel the magic", None, t)
                return True
        return False

    def tick(self, actor):
        if self.phase >= 2 and self.boss.is_alive():
            n = plague_stacks(self.engine)
            self.effect_on(self.boss, "enc_heart", f"Plague Heart Power ({n})", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per_stack")}, kind="buff")
        if not any(self.effect(a, "enc_corr_hex") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "chex")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_corr_hex"):
                out["dispel"].append((a, "magic"))
        out["focus"] += self.kit_adds("Plagued Rat")
