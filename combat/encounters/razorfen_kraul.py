"""
Razorfen Kraul (25-34): the quilboar warren under the thorns. docs/encounter_rollout.md, batch 2.

The rule: the totems, in Roogug's and Charlga's fights only since the 17 Dec 2026 audit. Those fights open with a Razorfen Totemic planting a spirit totem beside the boss; while the
totemic lives, the boss's Spirit Ward soaks damage and refills every few turns. Kill the totemic, and the ward stays
down. Razorfen Kraul teaches killing the support first, and it comes back every fight.
Every heroic (level 60) adds a twist.

  Roogug (28)                 Roogug's Fury: harder every turn until a stun or interrupt knocks it out of him. Heroic:
                              Rend Flesh on the tank too (heal through it).
  Blind Hunter (29)           Hunter's Mark: marks someone and puts a Serrated Arrow in them every turn until a magic
                              dispel takes the mark off. Heroic: two marks.
  Aggem Thorncurse (30)       Thorn Curse: a curse on two of the party that stacks (remove it). Heroic: every
                              bristleboar his kit calls drives him harder.
  Death Speaker Jargba (30)   Dominate Mind: gathered on someone; if it lands they're his for two turns, out of the fight
                              (interrupt it). Heroic: the dominated one strikes an ally each turn.
  Earthcaller Halmgar (31)    Earthbind: a totem that slows the whole party while it stands (kill it). Heroic: Earthshock
                              on the healer as the totem goes down.
  Thornjaw the Gorger (31)    Thorn-Hide: for two turns, weapon hits on him draw blood back (melee hold). Heroic: Gorging
                              Bite heals him off the tank.
  Overlord Ramtusk (32)       Trampling Charge: charges the back row two turns out (shields, defensives). Heroic: War Cry,
                              his hits grow every charge.
  Agathelos the Raging (32)   Raging Charge: picks someone out and gores them a turn later (shield them). Heroic: Savage
                              Roar on everyone as he charges.
  Charlga Razorflank (34, last) The totemic, then from 60% her own spearhides, then from 25% Thornwrack on everyone every
                              turn (a race). Heroic: Chieftain's Mending, gathered (interrupt it), Mighty Cursing on
                              everyone from 60% (remove the curse), and the totemic comes back each phase.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, is_offensive, is_spell,
                                    shielded, tank_of, warn, unwarn)


@rule("Razorfen Kraul")
class TheTotems(BossRule):
    # Roogug's and Charlga's fights only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the
    # fights max? I do want variety"): the first fight teaches it, the chieftain's tests it
    ONLY = ("Roogug", "Charlga Razorflank")
    NORMAL = {"hp": 0.06, "ward": 0.12, "every": 3}
    HEROIC = {"hp": 0.06, "ward": 0.1, "every": 3}
    ATLAS_NAME = 'The Totems'
    ATLAS = (
        ('The Totems', "In Roogug's and Charlga's fights, a Razorfen Totemic plants a spirit totem beside the boss. While it lives, the boss carries a Spirit Ward of {hp:ward}, refilled every {v:every} turns.", {'seen': ('Spirit Ward',)}),
    )

    def start(self):
        if self.active:
            self._plant()

    def _plant(self):
        got = self.summon("Razorfen Totemic", 1, role="totemic", hp=self.v("hp"), damage=0.4, row="front")
        if got:
            self._ward()
            warn(self.engine, "totem", "Spirit Ward: kill the Totemic and the ward stays down")
            self.say(f"A Razorfen Totemic plants a spirit totem beside {self.boss.name}. While it lives, a Spirit Ward "
                     f"soaks your hits. Kill the Totemic.")

    def _ward(self):
        self.effect_on(self.boss, "enc_spirit_ward", "Spirit Ward", 99, kind="buff",
                       absorb=int(self.boss.max_health * self.v("ward")))

    def boss_turn(self):
        if self.adds("totemic") and self.every(self.v("every")):
            self._ward()
            self.say(f"The totem pulses, and {self.boss.name}'s Spirit Ward fills again.")
        return False

    def tick(self, actor):
        if not self.adds("totemic"):
            unwarn(self.engine, "totem")

    def hint(self, out):
        out["focus"] += self.adds("totemic")


@boss("Roogug")
class Roogug(Encounter):
    OWNS = ("Roogug's Fury", "Rend Flesh")
    NORMAL = {"per": 8, "cap": 8, "rend": 0}
    HEROIC = {"per": 35, "cap": 14, "rend": 0.1, "kit_damage": 1.4}
    ATLAS = (
        ("Roogug's Fury", 'Deals {pctp:per} more damage for every boss turn, up to {v:cap} stacks. A stun or interrupt knocks it out of him.'),
        ('Rend Flesh', 'Every 4 turns, tears into the tank: {dmg:rend} Physical damage every turn for 5 turns.', {'when': 'rend'}),
    )

    def start(self):
        self.fury = 0
        self.boss._interruptible = True

    def boss_turn(self):
        self.fury = min(self.v("cap"), self.fury + 1)
        self.effect_on(self.boss, "enc_roogug_fury", f"Roogug's Fury x{self.fury}", 99,
                       stat_mods={"damage_dealt_pct": self.fury * self.v("per")}, kind="buff")
        if self.fury >= 4:
            warn(self.engine, "fury", f"Roogug's Fury x{self.fury}: stun or interrupt to knock it out of him")
        if self.v("rend") and self.every(4, 2):
            t = tank_of(self.engine)
            if t:
                self.effect_on(t, "enc_rend", "Rend Flesh", 5, kind="dot", potency=self.set_damage(self.v("rend")))
                self._atlas("Rend Flesh")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.fury:
            self.fury = 0
            self._strip(self.boss, "enc_roogug_fury")
            unwarn(self.engine, "fury")
            self.say(f"{actor.name} knocks the fury out of {self.boss.name}.")

    def hint(self, out):
        if self.fury >= 5:
            out["interrupt"].append(self.boss)


@boss("Blind Hunter")
class BlindHunter(Encounter):
    OWNS = ("Hunter's Mark", "Serrated Arrow")
    NORMAL = {"every": 4, "marks": 1, "arrow": 0.109}
    HEROIC = {"every": 4, "marks": 2, "arrow": 0.45, "kit_damage": 1.4}
    ATLAS = (
        ("Hunter's Mark", 'Magic. Every {v:every} turns, marks {v:marks} party member(s). Every turn a mark stays, a Serrated Arrow follows it for {dmg:arrow} Physical damage.', {'seen': ("Hunter's Mark", 'Serrated Arrow')}),
    )

    def boss_turn(self):
        marked = [a for a in self.allies() if self.effect(a, "enc_mark")]
        for a in marked:
            dealt = self.hit(a, self.set_damage(self.v("arrow")))
            self.say(f"A Serrated Arrow finds the mark on {a.name} ({dealt}).")
        if not marked and self.every(self.v("every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(self.v("marks"), len(pool))):
                self.effect_on(t, "enc_mark", "Hunter's Mark", 99, dispel="magic")
                warn(self.engine, "mark", f"Hunter's Mark on {t.name}: dispel the magic", None, t)
            self.say(f"{self.boss.name} lays Hunter's Mark. Every turn it stays, an arrow follows it.")
            return True
        return bool(marked)

    def tick(self, actor):
        if not any(self.effect(a, "enc_mark") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "mark")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_mark"):
                out["dispel"].append((a, "magic"))


@boss("Aggem Thorncurse")
class AggemThorncurse(Encounter):
    OWNS = ("Thorn Curse",)
    NORMAL = {"every": 4, "curse": 0.046, "cap": 3, "per_boar": 0}
    HEROIC = {"every": 4, "curse": 0.045, "cap": 3, "per_boar": 20, "kit_damage": 1.0}
    ATLAS = (
        ('Thorn Curse', 'Curse. Every {v:every} turns, curses two party members: {dmg:curse} Nature damage every turn per stack, up to {v:cap} stacks. Lasts 6 turns.'),
        ('Boar Spirits', 'Each Kraul Bristleboar alive increases the damage {boss} deals by {pctp:per_boar}.', {'when': 'per_boar'}),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                self.stack_on(t, "enc_thorn_curse", "Thorn Curse", self.v("cap"), 6, power=self.v("curse"),
                              school="nature", dispel="curse")
            warn(self.engine, "tcurse", "Thorn Curse: remove the curse")
            self.say(f"{self.boss.name} lays a Thorn Curse on two of you.")
            return True
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Kraul Bristleboar")) if self.v("per_boar") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_boars", "Boar Spirits", 99, stat_mods={"damage_dealt_pct": n * self.v("per_boar")},
                           kind="buff")
        elif self.effect(self.boss, "enc_boars"):
            self._strip(self.boss, "enc_boars")
        if not any(self.effect(a, "enc_thorn_curse") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "tcurse")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_thorn_curse"):
                out["dispel"].append((a, "curse"))
        if self.v("per_boar"):
            out["focus"] += self.kit_adds("Kraul Bristleboar")


@boss("Death Speaker Jargba")
class DeathSpeakerJargba(Encounter):
    OWNS = ("Dominate Mind",)
    NORMAL = {"every": 4, "turns": 2, "betray": 0}
    HEROIC = {"every": 4, "turns": 3, "betray": 0.4, "kit_damage": 1.4}
    ATLAS = (
        ('Dominate Mind', 'Every {v:every} turns, a 2-turn cast. Takes a party member out of the fight for {turns:turns}.'),
        ('Turned Ally', 'While dominated, they turn on another party member every turn for {dmg:betray} Physical damage.', {'when': 'betray', 'seen': ('turns on',)}),
    )

    def start(self):
        self.puppet = None

    def boss_turn(self):
        if self.puppet is not None and self.v("betray") and self.puppet in self.removed:
            others = [a for a in self.allies()]
            if others:
                v = random.choice(others)
                dealt = self.hit(v, self.set_damage(self.v("betray")))
                self.say(f"The dominated {self.puppet.name} turns on {v.name} ({dealt})!")
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                self.puppet = t
                self.remove(t, self.v("turns"), "Dominated", "enc_dominated",
                            on_return=lambda a: (unwarn(self.engine, "dominate"), setattr(self, "puppet", None)))
                warn(self.engine, "dominate", f"{t.name} is Dominated", self.v("turns"), t)
                self.say(f"{self.boss.name}'s will closes over {t.name}: they're his for {self.v('turns')} turns.")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.gather("Dominate Mind", window=2, who=t)
                warn(self.engine, "dominate", f"Dominate Mind at {t.name}: interrupt it", 2, t)
                return True
        return False

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Earthcaller Halmgar")
class EarthcallerHalmgar(Encounter):
    OWNS = ("Earthbind",)
    NORMAL = {"every": 5, "slow": 20, "hp": 0.05, "shock": 0}
    HEROIC = {"every": 5, "slow": 30, "hp": 0.05, "shock": 0.6, "kit_damage": 1.2}
    ATLAS = (
        ('Earthbind', "Every {v:every} turns, a Razorfen Geomancer holds an Earthbind: every party member's haste is reduced by {v:slow} while it stands.", {'seen': ('Earthbind',)}),
        ('Earthshock', 'When the Earthbind breaks, sends an Earthshock into the healer for {dmg:shock} Nature damage.', {'when': 'shock'}),
    )

    def boss_turn(self):
        if not self.adds("totem") and self.every(self.v("every"), 2):
            got = self.summon("Razorfen Geomancer", 1, role="totem", hp=self.v("hp"), damage=0.3, row="front")
            if got:
                for a in self.allies():
                    self.effect_on(a, "enc_earthbind", "Earthbind", 99, stat_mods={"haste": -self.v("slow")})
                warn(self.engine, "earthbind", "Earthbind: the whole party is slowed until the Geomancer dies")
                self.say(f"{self.boss.name} calls up an Earthbind: a Geomancer holds it, and the whole party drags.")
                return True
        return False

    def tick(self, actor):
        if not self.adds("totem") and any(self.effect(a, "enc_earthbind") for a in getattr(self.engine, "allies", [])):
            for a in getattr(self.engine, "allies", []):
                self._strip(a, "enc_earthbind")
            unwarn(self.engine, "earthbind")
            if self.v("shock") and self.boss.is_alive():
                h = healer_of(self.engine, self.allies()) or self.pick()
                if h:
                    dealt = self.hit(h, self.set_damage(self.v("shock")) // (2 if braced(h) else 1), "nature")
                    self.say(f"The Earthbind breaks, and {self.boss.name} sends an Earthshock into {h.name} ({dealt}).")

    def hint(self, out):
        out["focus"] += self.adds("totem")


@boss("Thornjaw the Gorger")
class ThornjawGorger(Encounter):
    OWNS = ("Thorn-Hide", "Gorging Bite")
    NORMAL = {"every": 4, "turns": 2, "thorns": 0.146, "gorge": 0}
    HEROIC = {"every": 4, "turns": 2, "thorns": 0.7, "gorge": 0.1, "kit_damage": 1.4}
    ATLAS = (
        ('Thorn-Hide', 'Every {v:every} turns, thorns bristle from his hide for {turns:turns}: anyone who hits him with a weapon takes {dmg:thorns} Physical damage.'),
        ('Gorging Bite', 'Every 3 turns, gorges on the tank for {dmg:0.2} Physical damage and heals for {hp:gorge}.', {'when': 'gorge', 'seen': ('gorges on',)}),
    )

    def start(self):
        self.hide = 0

    def boss_turn(self):
        if self.v("gorge") and self.every(3, 2):
            t = tank_of(self.engine)
            if t:
                dealt = self.hit(t, self.set_damage(self.v("gorge") * 5))
                self.boss.heal(int(self.boss.max_health * self.v("gorge")))
                self.say(f"{self.boss.name} gorges on {t.name} ({dealt}) and heals.")
        if self.hide:
            self.hide -= 1
            if not self.hide:
                self._strip(self.boss, "enc_thornhide")
                unwarn(self.engine, "thorns")
            return False
        if self.every(self.v("every"), 3):
            self.hide = self.v("turns")
            self.effect_on(self.boss, "enc_thornhide", "Thorn-Hide", 99, kind="buff")
            warn(self.engine, "thorns", "Thorn-Hide: weapon hits draw blood back", self.hide)
            self.say(f"Thorns bristle out of {self.boss.name}'s hide. Weapons that hit him now come back bloody.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.hide and ok and is_offensive(ability) and not is_spell(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            dealt = self.hit(actor, self.set_damage(self.v("thorns")))
            self.say(f"{actor.name} is torn by the Thorn-Hide ({dealt}).")

    def hint(self, out):
        if self.hide:
            out["hold"] = "attack"


@boss("Overlord Ramtusk")
class OverlordRamtusk(Encounter):
    OWNS = ("Trampling Charge", "War Cry")
    NORMAL = {"every": 4, "charge": 0.455, "cry": 0}
    HEROIC = {"every": 4, "charge": 0.7, "cry": 15, "kit_damage": 1.4}
    ATLAS = (
        ('Trampling Charge', 'Every {v:every} turns, after a 2-turn warning, deals {dmg:charge} Physical damage to the back row.'),
        ('War Cry', 'Each charge increases the damage {boss} deals by {pctp:cry} for the rest of the fight.', {'when': 'cry'}),
    )

    def start(self):
        self.cries = 0

    def boss_turn(self):
        due = self.tele_due("charge")
        if due:
            from combat import rows
            back = [a for a in self.allies() if rows.row_of(a) == "back"] or self.allies()
            self.hit_all(self.v("charge"), braced_halves=True, pool=back)
            self.say(f"{self.boss.name}'s Trampling Charge ploughs through the back row!")
            if self.v("cry"):
                self.cries += 1
                self.effect_on(self.boss, "enc_war_cry", f"War Cry x{self.cries}", 99,
                               stat_mods={"damage_dealt_pct": self.cries * self.v("cry")}, kind="buff")
            return True
        if not self.telegraphed("charge") and self.every(self.v("every"), 2):
            self.telegraph("charge", None, 2, "Trampling Charge at the back row: shields and defensives")
            self.say(f"{self.boss.name} paws the ground, eyes on the back row.")
        return False

    def hint(self, out):
        if self.telegraphed("charge"):
            from combat import rows
            out["defend"] += [a for a in self.allies() if rows.row_of(a) == "back"]


@boss("Agathelos the Raging")
class AgathelosRaging(Encounter):
    OWNS = ("Raging Charge", "Savage Roar")
    NORMAL = {"every": 3, "gore": 0.546, "roar": 0}
    HEROIC = {"every": 4, "gore": 1.2, "roar": 0.35, "kit_damage": 1.4}
    ATLAS = (
        ('Raging Charge', 'Every {v:every} turns, turns on a party member other than the tank and gores them 1 turn later for {dmg:gore} Physical damage.', {'seen': ('Raging Charge',)}),
        ('Savage Roar', 'Each charge starts with a roar: {dmg:roar} Physical damage to every party member.', {'when': 'roar', 'seen': ('roars and',)}),
    )

    def boss_turn(self):
        due = self.tele_due("gore")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("gore")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name}'s Raging Charge gores {t.name} for {dealt}!")
            return True
        if not self.telegraphed("gore") and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.telegraph("gore", t, 1, f"Raging Charge at {t.name}: shield them")
                if self.v("roar"):
                    self.hit_all(self.v("roar"))
                self.say(f"{self.boss.name} {'roars and ' if self.v('roar') else ''}turns on {t.name}.")
        return False

    def hint(self, out):
        s = self.telegraphed("gore")
        if s:
            out["defend"].append(s["target"])


@boss("Charlga Razorflank")
class CharlgaRazorflank(Encounter):
    OWNS = ("Chieftain's Mending", "Mighty Cursing", "Thornwrack")
    # the Mending and the Cursing only on heroic (the 17 Dec 2026 audit): Roogug and Jargba already ask for interrupts
    # and Aggem for decursing, so her normal fight is the totemic, her spearhides and the race at the end
    NORMAL = {"every": 4, "mend": 0, "curse": 0, "curse_every": 3, "wrack": 0.073}
    HEROIC = {"every": 4, "mend": 0.15, "curse": 0.05, "curse_every": 4, "wrack": 0.08, "kit_damage": 1.15}
    ATLAS = (
        ("Chieftain's Mending", 'Above 60% health, every {v:every} turns: a 2-turn cast. Heals {boss} for {hp:mend}.', {'when': 'mend'}),
        ('Mighty Cursing', 'Curse. Below 60% health, every {v:curse_every} turns: {dmg:curse} Shadow damage to every party member every turn for 5 turns.', {'when': 'curse', 'seen': ('Mighty Cursing',)}),
        ('Thornwrack', 'Below 25% health: deals {dmg:wrack} Nature damage to every party member every turn.', {'seen': ('Thornwrack',)}),
    )

    def boss_turn(self):
        if self.gathered():
            amt = int(self.boss.max_health * self.v("mend"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name} finishes Chieftain's Mending (+{amt}).")
            unwarn(self.engine, "mend")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say(f"\"Razorfen, to me!\" {self.boss.name} " + ("starts calling down her Mighty Cursing."
                                                                  if self.v("curse") else "calls her spearhides in."))
            self._totemic()
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"{self.boss.name} tears the thorns loose: Thornwrack, on everyone, every turn.")
            self._totemic()
        if self.phase == 3:
            self.hit_all(self.v("wrack"), "nature")
        if self.v("curse") and self.phase >= 2 and self.every(self.v("curse_every"), 1):
            for a in self.allies():
                self.effect_on(a, "enc_mighty_curse", "Mighty Cursing", 5, kind="dot",
                               potency=self.set_damage(self.v("curse")), school="shadow", dispel="curse")
            warn(self.engine, "mcurse", "Mighty Cursing: remove the curses")
            return True
        if self.v("mend") and self.phase == 1 and not self.casting() and self.every(self.v("every"), 2):
            self.gather("Chieftain's Mending", window=2)
            warn(self.engine, "mend", "Chieftain's Mending: interrupt it", 2)
            return True
        return False

    def _totemic(self):
        if not self.heroic:
            return   # on normal the totemic plants once, at the start
        rule_ = next((s for s in self.engine._encounters if isinstance(s, TheTotems)), None)
        if rule_ is not None and not rule_.adds("totemic"):
            rule_._plant()

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "mend")
        if not any(self.effect(a, "enc_mighty_curse") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "mcurse")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_mighty_curse"):
                out["dispel"].append((a, "curse"))
