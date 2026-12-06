"""
Wailing Caverns (16-22, bosses 19-24): the Druids of the Fang's nightmare. docs/encounter_rollout.md, batch 1.

The rule: the dreaming. Every few boss turns the Fanglords' nightmare drags someone (never the tank) into sleep for two
turns. A magic dispel wakes them early. Wailing Caverns teaches dispelling magic off your friends.
Phases (Kyle, 29 Nov 2026): none under level 20; a 20-25 last boss gets two light ones at most. Every heroic (level 60)
adds a twist.

  Lady Anacondra (19)        Drowsy Dream: gathers a sleep over the whole party (interrupt it, or everyone loses a turn).
                             Heroic: Thrashing Storm, a nature blast on everyone when the dream lands.
  Lord Cobrahn (20)          Serpent Form: shifts for three turns, hitting much harder but soft to spells (the tank
                             braces, the casters burst). Heroic: Poison Cloud on everyone as he shifts (cure the poison).
  Kresh (20)                 Snapping Jaws: picks out whoever's lowest on health and snaps at them a turn later (top
                             them up, or shield them). Heroic: withdraws and heals while the party's still hitting his shell.
  Lord Pythas (21)           Thunderclap: a clap at the whole front row, a turn's warning (brace or step back). Heroic:
                             Healing Touch, gathered on himself (interrupt it).
  Skum (21)                  Thunder Roar: a roar on the whole party two turns out (shield, defensives, heal ahead).
                             Heroic: Lightning Nova, gathered between roars (interrupt it).
  Lord Serpentis (21)        Serpent's Gaze: fixes on someone; if they attack him while it's on them, they're
                             petrified. Heroic: two gazes at once.
  Verdan the Everliving (22) Everliving: heals every turn while no damage-over-time effect of yours is on him (keep a dot,
                             bleed or burn ticking). Heroic: Grasping Vines root the healer every few turns.
  Mutanus the Devourer (24,  Two light phases: Nightmare Sleep, gathered on someone (interrupt it); from 40%, Thundercrack
  last)                      on everyone every few turns. Heroic: Devour, someone swallowed until he's hurt enough.
  Old Hissfang (19, rare)    Crushing Coil: coils someone out of the fight until the party hurts him enough.
  Drowsyroot (21, rare)      Lullaby: gathered sleep on everyone (interrupt it).
  Sporeback (22, rare)       Swell: swells harder every turn until a stun or interrupt pops him back.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, is_offensive, shielded,
                                    tank_of, warn, unwarn)
from combat.status_effects import EffectType


def _sleep(enc, a, turns, eid="enc_sleep", label="Asleep"):
    enc.effect_on(a, eid, label, turns, stat_mods={}, is_stun=True, dispel="magic")


@rule("Wailing Caverns")
class TheDreaming(BossRule):
    NORMAL = {"every": 6, "turns": 2}
    HEROIC = {"every": 4, "turns": 2}
    ATLAS_NAME = 'The Dreaming'
    ATLAS = (
        ('The Dreaming', 'Magic. Every {v:every} boss turns, after a 1-turn warning, the nightmare drops a party member into a dream: asleep for {turns:turns}.', {'seen': ('drops into a dream',)}),
    )

    def boss_turn(self):
        if self.due_next(self.v("every"), 4):
            warn(self.engine, "dream", "The nightmare stirs: someone sleeps next turn", 1)
        if self.every(self.v("every"), 4):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                _sleep(self, t, self.v("turns"), "enc_dreaming", "Dreaming")
                warn(self.engine, "dream", f"{t.name} is Dreaming: a magic dispel wakes them", self.v("turns"), t)
                self.say(f"The nightmare reaches out of the dark and {t.name} drops into a dream. A magic dispel "
                         f"wakes them.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_dreaming") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "dream")

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_dreaming"):
                out["dispel"].append((a, "magic"))


@boss("Lady Anacondra")
class LadyAnacondra(Encounter):
    OWNS = ('Drowsy Dream', 'Thrashing Storm')
    NORMAL = {"every": 5, "storm": 0}
    HEROIC = {"every": 4, "storm": 0.3}
    ATLAS = (
        ('Drowsy Dream', 'Every {v:every} turns, a 2-turn cast. Puts every party member to sleep for 1 turn.'),
        ('Thrashing Storm', 'Each Drowsy Dream also deals {dmg:storm} Nature damage to every sleeper.', {'when': 'storm', 'seen': ('Drowsy Dream',)}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for a in self.allies():
                _sleep(self, a, 1, "enc_drowsy", "Drowsy Dream")
                if self.v("storm"):
                    self.hit(a, self.set_damage(self.v("storm")), "nature")
            self.say(f"{self.boss.name}'s Drowsy Dream rolls over the party: everyone nods off for a turn"
                     f"{', and a Thrashing Storm tears through the sleepers' if self.v('storm') else ''}.")
            unwarn(self.engine, "drowsy")
            return True
        if not self.casting() and self.every(self.v("every"), 3):
            self.gather("Drowsy Dream", window=2)
            warn(self.engine, "drowsy", "Drowsy Dream: interrupt it or everyone sleeps", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "drowsy")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Lord Cobrahn")
class LordCobrahn(Encounter):
    OWNS = ('Serpent Form', 'Poison Cloud')
    NORMAL = {"every": 6, "turns": 3, "fang": 35, "soft": 0.3, "cloud": 0}
    HEROIC = {"every": 6, "turns": 3, "fang": 25, "soft": 0.3, "cloud": 0.025, "kit_damage": 0.9}
    ATLAS = (
        ('Serpent Form', 'Every {v:every} turns, twists into Serpent Form for {turns:turns}: deals {pctp:fang} more damage and takes {pct:soft} more damage from spells.'),
        ('Poison Cloud', 'Poison. Each shift also fills the air: {dmg:cloud} Nature damage to every party member every turn for 4 turns.', {'when': 'cloud'}),
    )

    def start(self):
        self.form = 0

    def boss_turn(self):
        if self.form:
            self.form -= 1
            if not self.form:
                self._strip(self.boss, "enc_serpent")
                unwarn(self.engine, "serpent")
                self.say(f"{self.boss.name} shifts back out of Serpent Form.")
            else:
                warn(self.engine, "serpent", "Serpent Form: tank braces, casters burst", self.form, tank_of(self.engine))
            return False
        if self.every(self.v("every"), 3):
            self.form = self.v("turns")
            self.effect_on(self.boss, "enc_serpent", "Serpent Form", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": self.v("fang"), "magic_damage_taken_pct": self.v("soft") * 100})
            warn(self.engine, "serpent", "Serpent Form: tank braces, casters burst", self.form, tank_of(self.engine))
            if self.v("cloud"):
                for a in self.allies():
                    self.effect_on(a, "enc_cobrahn_cloud", "Poison Cloud", 4, kind="dot",
                                   potency=self.set_damage(self.v("cloud")), school="nature", dispel="poison")
            self.say(f"{self.boss.name} twists into Serpent Form! He hits much harder now, but spells bite deep."
                     f"{' A Poison Cloud rolls off him.' if self.v('cloud') else ''}")
            return True
        return False

    def hint(self, out):
        if self.form:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
        for a in self.allies():
            if self.effect(a, "enc_cobrahn_cloud"):
                out["dispel"].append((a, "poison"))


@boss("Kresh")
class Kresh(Encounter):
    OWNS = ('Withdraw',)
    NORMAL = {"every": 4, "snap": 0.25, "withdraw": 0}
    HEROIC = {"every": 4, "snap": 0.55, "withdraw": 0.04, "withdraw_every": 6}
    ATLAS = (
        ('Snapping Jaws', 'Every {v:every} turns, smells blood on a party member and snaps 1 turn later for {dmg:snap} Physical damage.', {'seen': ('smells blood',)}),
        ('Withdraw', 'Every {v:withdraw_every} turns, withdraws into his shell for 2 turns: takes 80% less damage and heals {hp:withdraw} each turn.', {'when': 'withdraw', 'seen': ('withdraws into his shell',)}),
    )

    def start(self):
        self.shell = 0

    def boss_turn(self):
        due = self.tele_due("snap")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("snap")) // (2 if braced(t) else 1))
                self.say(f"{self.boss.name}'s jaws snap shut on {t.name} for {dealt}!")
            return True
        if self.shell:
            self.shell -= 1
            self.boss.heal(int(self.boss.max_health * self.v("withdraw")))
            if not self.shell:
                self._strip(self.boss, "enc_withdraw")
                unwarn(self.engine, "withdraw")
            return True
        if self.v("withdraw") and self.every(self.v("withdraw_every"), 5):
            self.shell = 2
            self.effect_on(self.boss, "enc_withdraw", "Withdrawn", 99, stat_mods={"damage_taken_pct": -0.8},
                           kind="buff")
            warn(self.engine, "withdraw", "Withdrawn: he heals in his shell", 2)
            self.say(f"{self.boss.name} withdraws into his shell and starts to heal.")
            return True
        if not self.telegraphed("snap") and self.every(self.v("every"), 2):
            pool = self.allies()
            if pool:
                t = min(pool, key=lambda a: a.current_health / max(1, a.health))
                self.telegraph("snap", t, 1, f"Snapping Jaws on {t.name}: top them up or shield them")
                self.say(f"{self.boss.name} smells blood on {t.name}.")
        return False

    def hint(self, out):
        s = self.telegraphed("snap")
        if s:
            out["defend"].append(s["target"])


@boss("Lord Pythas")
class LordPythas(Encounter):
    OWNS = ('Thunderclap', 'Healing Touch')
    NORMAL = {"every": 5, "clap": 0.2, "touch": 0}
    HEROIC = {"every": 5, "clap": 0.3, "touch": 0.1, "touch_every": 6}
    ATLAS = (
        ('Thunderclap', 'Every {v:every} turns, after a 1-turn warning, deals {dmg:clap} Nature damage to the front row.'),
        ('Healing Touch', 'Every {v:touch_every} turns, a 2-turn cast. Heals {boss} for {hp:touch}.', {'when': 'touch'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            amt = int(self.boss.max_health * self.v("touch"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name} finishes Healing Touch (+{amt}).")
            unwarn(self.engine, "touch")
            return True
        due = self.tele_due("clap")
        if due:
            from combat import rows
            for a in [a for a in self.allies() if rows.row_of(a) == "front"]:
                self.hit(a, self.set_damage(self.v("clap")) // (2 if braced(a) else 1), "nature")
            self.say(f"{self.boss.name}'s Thunderclap slams the whole front row.")
            return True
        if self.v("touch") and not self.casting() and self.every(self.v("touch_every"), 4):
            self.gather("Healing Touch", window=2)
            warn(self.engine, "touch", "Healing Touch: interrupt it", 2)
            return True
        if not self.telegraphed("clap") and self.every(self.v("every"), 2):
            self.telegraph("clap", None, 1, "Thunderclap on the front row: brace")
            self.say(f"{self.boss.name} raises both hands, thunder gathering between them.")
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "touch")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.telegraphed("clap"):
            from combat import rows
            out["defend"] += [a for a in self.allies() if rows.row_of(a) == "front"]


@boss("Skum")
class Skum(Encounter):
    OWNS = ('Thunder Roar', 'Lightning Nova')
    NORMAL = {"every": 5, "roar": 0.18, "nova": 0}
    HEROIC = {"every": 5, "roar": 0.3, "nova": 0.25}
    ATLAS = (
        ('Thunder Roar', 'Every {v:every} turns, after a 2-turn warning, deals {dmg:roar} Nature damage to every party member.'),
        ('Lightning Nova', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:nova} Nature damage to every party member.', {'when': 'nova'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("nova")), "nature")
            self.say(f"{self.boss.name}'s Lightning Nova crackles through the whole party!")
            unwarn(self.engine, "nova")
            return True
        due = self.tele_due("roar")
        if due:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("roar")) // (2 if braced(a) else 1), "nature")
            self.say(f"{self.boss.name}'s Thunder Roar shakes the whole cave!")
            return True
        if not self.telegraphed("roar") and self.every(self.v("every"), 2):
            self.telegraph("roar", None, 2, "Thunder Roar on everyone: shield, defensives, heal ahead")
            self.say(f"{self.boss.name} swells up for a roar.")
            return False
        if self.v("nova") and not self.casting() and self.every(self.v("every"), 4):
            self.gather("Lightning Nova", window=2)
            warn(self.engine, "nova", "Lightning Nova: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "nova")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.telegraphed("roar"):
            out["defend"] += self.allies()


@boss("Lord Serpentis")
class LordSerpentis(Encounter):
    OWNS = ("Serpent's Gaze",)
    NORMAL = {"every": 5, "turns": 2, "gazes": 1, "stone": 2}
    HEROIC = {"every": 5, "turns": 2, "gazes": 1, "stone": 1}
    ATLAS = (
        ("Serpent's Gaze", "Every {v:every} turns, fixes his gaze on {v:gazes} party member for {turns:turns}. If they attack him, they're turned to stone for {turns:stone}. Magic."),
    )

    def start(self):
        self.gazed = {}

    def boss_turn(self):
        for a in list(self.gazed):
            self.gazed[a] -= 1
            if self.gazed[a] <= 0 or not a.is_alive():
                self.gazed.pop(a)
                self._strip(a, "enc_gaze")
        if not self.gazed:
            unwarn(self.engine, "gaze")
        if not self.gazed and self.every(self.v("every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(self.v("gazes"), len(pool))):
                self.gazed[t] = self.v("turns")
                self.effect_on(t, "enc_gaze", "Serpent's Gaze", self.v("turns") + 1)
            names = " and ".join(a.name for a in self.gazed)
            warn(self.engine, "gaze", f"Serpent's Gaze on {names}: don't attack him", self.v("turns"),
                 next(iter(self.gazed), None))
            self.say(f"{self.boss.name} fixes his Serpent's Gaze on {names}. Attack him now and be turned to stone.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if actor not in self.gazed or not ok or not is_offensive(ability):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets:
            self.gazed.pop(actor, None)
            self._strip(actor, "enc_gaze")
            self.effect_on(actor, "enc_stone", "Petrified", self.v("stone"), is_stun=True, dispel="magic")
            self.say(f"{actor.name} meets Serpentis's gaze and turns to stone!")

    def hint(self, out):
        if self.gazed:
            out["hold_for"] += list(self.gazed)


@boss("Verdan the Everliving")
class VerdanEverliving(Encounter):
    OWNS = ('Grasping Vines', 'Everliving Bark')
    NORMAL = {"regen": 0.025, "vines": 0}
    HEROIC = {"regen": 0.03, "vines": 2, "vines_every": 5}
    ATLAS = (
        ('Everliving Bark', 'Heals {hp:regen} every turn unless a damage-over-time effect is ticking on him.', {'seen': ('Everliving',)}),
        ('Grasping Vines', 'Magic. Every {v:vines_every} turns, roots the healer where they stand: stunned for {turns:vines}.', {'when': 'vines'}),
    )

    def _dotted(self):
        return any(getattr(e, "effect_type", None) == EffectType.DOT for e in getattr(self.boss, "active_effects", []))

    def boss_turn(self):
        if self.v("vines") and self.every(self.v("vines_every"), 3):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.effect_on(t, "enc_vines", "Grasping Vines", self.v("vines"), is_stun=True, dispel="magic")
                warn(self.engine, "vines", f"Grasping Vines on {t.name}: a magic dispel frees them", self.v("vines"), t)
                self.say(f"Grasping Vines wrap {t.name} where they stand.")
                return True
        return False

    def tick(self, actor):
        if actor is self.boss and self.boss.is_alive():
            if self._dotted():
                unwarn(self.engine, "everliving")
            else:
                self.boss.heal(int(self.boss.max_health * self.v("regen")))
                self._atlas("Everliving Bark")
                warn(self.engine, "everliving", "Everliving: he regrows unless a dot, bleed or burn is ticking on him")
        if not any(self.effect(a, "enc_vines") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "vines")

    def hint(self, out):
        if not self._dotted():
            out["dot"] = self.boss
        for a in self.allies():
            if self.effect(a, "enc_vines"):
                out["dispel"].append((a, "magic"))


@boss("Mutanus the Devourer")
class MutanusDevourer(Encounter):
    OWNS = ('Nightmare Sleep', 'Thundercrack', 'Devour')
    # kit_health on normal (5 Dec 2026, Kyle's wipe: "almost 20k health, took a long time to whittle it down"): the
    # last boss is level 24 in a dungeon people run at 18 to 22, and at 18,795 a level-21 party lost nine in ten after
    # 60 to 99 turns. tools/sim_viability's careless five at 0.7: see the commit for the numbers.
    NORMAL = {"every": 5, "sleep": 2, "crack": 0.12, "crack_every": 3, "devour": False, "kit_health": 0.7}
    HEROIC = {"every": 4, "sleep": 2, "crack": 0.25, "crack_every": 3, "devour": True, "devour_every": 6,
              "free": 0.08, "acid": 0.08}
    ATLAS = (
        ('Nightmare Sleep', 'Every {v:every} turns, a 2-turn cast at a party member other than the tank. Magic: asleep for {turns:sleep}.'),
        ('Thundercrack', 'Below 40% health, every {v:crack_every} turns: deals {dmg:crack} Nature damage to every party member.'),
        ('Devour', 'Every {v:devour_every} turns, swallows a party member other than the tank: out of the fight for 3 turns or until {boss} takes {hp:free} damage, taking {dmg:acid} Nature damage every turn inside.', {'when': 'devour'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                _sleep(self, t, self.v("sleep"), "enc_nightmare", "Nightmare Sleep")
                warn(self.engine, "nsleep", f"{t.name} in Nightmare Sleep: a magic dispel wakes them",
                     self.v("sleep"), t)
                self.say(f"Nightmare Sleep takes {t.name}.")
            return True
        if self.crossed(0.4, "phase2"):
            self.phase = 2
            self.say(f"{self.boss.name} rears up, and thunder cracks off the cave walls.")
        if self.phase == 2 and self.every(self.v("crack_every"), 1):
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("crack")), "nature")
            self.say("Thundercrack rolls through the whole party.")
            # the crack IS his turn (5 Dec 2026, Kyle: "as soon as he killed my druid everyone died instantly"): it used
            # to fall through to a full kit ability the same turn, Thundercrack on everyone plus a Whirlwind on the
            # front row in one go, which wiped a party the moment its healer was down
            return True
        if self.v("devour") and not self.removed and self.every(self.v("devour_every"), 4):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, 3, "Devoured", "enc_devoured", dot=self.set_damage(self.v("acid")), school="nature",
                            free_damage=need, freed=f"{self.boss.name} retches {t.name} back up!",
                            on_return=lambda a: unwarn(self.engine, "devour"))
                warn(self.engine, "devour", f"{t.name} devoured: deal {need} damage to free them", 3, t)
                self.say(f"{self.boss.name} devours {t.name}! Hurt him ({need}) to get them back.")
                return True
        if not self.casting() and self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.gather("Nightmare Sleep", window=2, who=t)
                warn(self.engine, "nsleep", f"Nightmare Sleep on {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not self.casting() and not any(self.effect(a, "enc_nightmare") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "nsleep")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_nightmare"):
                out["dispel"].append((a, "magic"))


@boss("Old Hissfang")
class OldHissfang(Encounter):
    OWNS = ('Crushing Coil',)
    NORMAL = {"every": 5, "turns": 2, "squeeze": 0.05, "free": 0.06}
    HEROIC = {"every": 4, "turns": 3, "squeeze": 0.12, "free": 0.1}
    ATLAS = (
        ('Crushing Coil', 'Every {v:every} turns, coils around a party member other than the tank: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage, taking {dmg:squeeze} Physical damage every turn.'),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, self.v("turns"), "Crushing Coil", "enc_coil", dot=self.set_damage(self.v("squeeze")),
                            free_damage=need, freed=f"{self.boss.name} uncoils from {t.name}!",
                            on_return=lambda a: unwarn(self.engine, "coil"))
                warn(self.engine, "coil", f"{t.name} coiled: deal {need} damage to free them", self.v("turns"), t)
                self.say(f"{self.boss.name} wraps {t.name} in a Crushing Coil! Hurt him ({need}) to free them.")
                return True
        return False


@boss("Drowsyroot the Dreamer")
class Drowsyroot(Encounter):
    OWNS = ('Lullaby',)
    NORMAL = {"every": 5}
    HEROIC = {"every": 5}
    ATLAS = (
        ('Lullaby', 'Every {v:every} turns, a 2-turn cast. Puts every party member to sleep for 1 turn.'),
    )

    def boss_turn(self):
        if self.gathered():
            for a in self.allies():
                _sleep(self, a, 1, "enc_lullaby", "Lullaby")
            self.say(f"{self.boss.name}'s Lullaby puts the whole party to sleep for a turn.")
            unwarn(self.engine, "lullaby")
            return True
        if not self.casting() and self.every(self.v("every"), 3):
            self.gather("Lullaby", window=2)
            warn(self.engine, "lullaby", "Lullaby: interrupt it or everyone sleeps", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "lullaby")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Sporeback the Bloated")
class Sporeback(Encounter):
    OWNS = ('Swell',)
    NORMAL = {"per": 8, "cap": 6}
    HEROIC = {"per": 12, "cap": 8}
    ATLAS = (
        ('Swell', 'Deals {pctp:per} more damage for every boss turn, up to {v:cap} stacks. A stun or interrupt pops him back down.'),
    )

    def start(self):
        self.swell = 0
        self.boss._interruptible = True

    def boss_turn(self):
        self.swell = min(self.v("cap"), self.swell + 1)
        self.effect_on(self.boss, "enc_swell", f"Swell x{self.swell}", 99,
                       stat_mods={"damage_dealt_pct": self.swell * self.v("per")}, kind="buff")
        if self.swell >= 3:
            warn(self.engine, "swell", f"Swell x{self.swell}: stun or interrupt to pop him back")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.swell:
            self.swell = 0
            self._strip(self.boss, "enc_swell")
            unwarn(self.engine, "swell")
            self.say(f"{actor.name} knocks the wind out of {self.boss.name} and he deflates!")

    def hint(self, out):
        if self.swell >= 3:
            out["interrupt"].append(self.boss)
