"""
Shadowpine Altar (18-24, bosses 21-24): the worgen cult's moon altar. docs/encounter_rollout.md, batch 1.

The rule: the Curse of Fenris, in Alpha Fenris's fight only since the 17 Dec 2026 audit (Tael's Moonbane still lays
it). Every few boss turns the altar lays the worgen curse on someone who isn't the tank, and
it stacks if it lands again. Each stack bites every turn; at three stacks the wolf takes them for a turn. A curse
removal clears it (a mage's Remove Lesser Curse, a druid's Remove Curse). Shadowpine teaches decursing.
Phases (Kyle, 29 Nov 2026): a 20-25 last boss gets two light ones at most. Every heroic (level 60) adds a twist.

  Bonewarden Aldric (21)   Grave Rot: a disease on the tank that cuts the healing they take, stacking (a disease
                           cure clears it). Heroic: Marrow Shatter on the tank two turns out (the tank's defensive).
  Curse Keeper Tael (22)   Moonbane: gathered over the party; if it lands, everyone takes a stack of the Curse of Fenris
                           (interrupt it). Heroic: Dark Frenzy, harder every turn she isn't interrupted.
  Alpha Fenris (24, last)  Two light phases: Howl of the Curse, every cursed member's curse deepens and a worgen answers
                           the howl; from 40%, Moonfire Frenzy, much harder hits on the tank (brace). Heroic: the howl
                           also lays a fresh stack on two more of the party.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, is_interrupt, tank_of, warn, unwarn)


def curse(enc, a, add=1, power=None):
    """One more stack of the Curse of Fenris on `a` (the rule's numbers). At three, the wolf takes them for a turn."""
    rule_ = next((s for s in getattr(enc.engine, "_encounters", []) if isinstance(s, CurseOfFenris)), None)
    power = power if power is not None else (rule_.v("bite") if rule_ else 0.02)
    e = enc.effect(a, "enc_fenris")
    stacks = min(3, (getattr(e, "_stacks", 0) if e is not None else 0) + add)
    new = enc.effect_on(a, "enc_fenris", f"Curse of Fenris x{stacks}", 6, kind="dot",
                        potency=enc.set_damage(power * stacks), school="shadow", dispel="curse")
    if new is not None:
        new._stacks = stacks
    if stacks >= 3:
        enc.effect_on(a, "enc_wolf", "The Wolf Takes Them", 1, is_stun=True)
        enc.say(f"The curse is full in {a.name}: the wolf takes them for a turn!")
    warn(enc.engine, "fenris", "Curse of Fenris: remove the curse before it reaches three", None, a)
    return stacks


@rule("Shadowpine Altar")
class CurseOfFenris(BossRule):
    # Fenris's fight only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights max? I do
    # want variety"): his howl deepens the curse, so his is the fight it belongs to. Tael's Moonbane still lays it.
    ONLY = ("Alpha Fenris",)
    NORMAL = {"every": 5, "bite": 0.02}
    HEROIC = {"every": 4, "bite": 0.04}
    ATLAS_NAME = 'The Curse of Fenris'
    ATLAS = (
        ('The Curse of Fenris', "Curse. In Alpha Fenris's fight, every {v:every} boss turns, a party member other than the tank gains a stack: {dmg:bite} Shadow damage every turn per stack for 6 turns. At three stacks the wolf takes them: stunned for 1 turn.", {'seen': ('Curse of Fenris',)}),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                n = curse(self, t)
                self.say(f"The altar's moon falls on {t.name}: the Curse of Fenris ({n}).")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_fenris") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "fenris")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_fenris")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "curse"))


@boss("Bonewarden Aldric")
class BonewardenAldric(Encounter):
    OWNS = ('Grave Rot', 'Marrow Shatter')
    NORMAL = {"every": 4, "rot": -15, "cap": 4, "shatter": 0}
    HEROIC = {"every": 3, "rot": -30, "cap": 4, "shatter": 2.2, "shatter_every": 4}
    ATLAS = (
        ('Grave Rot', 'Disease. Every {v:every} turns, stacks on the tank: each stack reduces healing taken by {pctp:rot}, up to {v:cap} stacks. Lasts 8 turns.'),
        ('Marrow Shatter', 'Every {v:shatter_every} turns, lifts the bone hammer over the tank and brings it down 2 turns later for {dmg:shatter} Physical damage.', {'when': 'shatter'}),
    )

    def boss_turn(self):
        due = self.tele_due("shatter")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("shatter")) // (2 if braced(t) else 1))
                self.say(f"Marrow Shatter crashes down on {t.name} for {dealt}!")
            return True
        if self.v("shatter") and not self.telegraphed("shatter") and self.every(self.v("shatter_every"), 4):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("shatter", t, 2, f"Marrow Shatter over {t.name}: defensive cooldown")
                self.say(f"{self.boss.name} lifts the bone hammer high over {t.name}.")
                return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                e = self.effect(t, "enc_grave_rot")
                stacks = min(self.v("cap"), (getattr(e, "_stacks", 0) if e is not None else 0) + 1)
                new = self.effect_on(t, "enc_grave_rot", f"Grave Rot x{stacks}", 8,
                                     stat_mods={"healing_taken_pct": self.v("rot") * stacks}, dispel="disease")
                if new is not None:
                    new._stacks = stacks
                warn(self.engine, "rot", f"Grave Rot x{stacks} on {t.name}: cure the disease", None, t)
                self.say(f"Grave Rot sinks into {t.name}: healing on them is weaker ({stacks}).")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_grave_rot") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "rot")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_grave_rot")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "disease"))
        s = self.telegraphed("shatter")
        if s:
            out["defend"].append(s["target"])


@boss("Curse Keeper Tael")
class CurseKeeperTael(Encounter):
    OWNS = ('Moonbane', 'Dark Frenzy')
    NORMAL = {"every": 5, "frenzy": 0}
    HEROIC = {"every": 4, "frenzy": 6, "cap": 8}
    ATLAS = (
        ('Moonbane', 'Every {v:every} turns, a 2-turn cast. Lays a stack of the Curse of Fenris on every party member.'),
        ('Dark Frenzy', 'Deals {pctp:frenzy} more damage for every boss turn, up to {v:cap} stacks. An interrupt resets it.', {'when': 'frenzy'}),
    )

    def start(self):
        self.stacks = 0
        if self.v("frenzy"):
            self.boss._interruptible = True

    def boss_turn(self):
        if self.v("frenzy"):
            self.stacks = min(self.v("cap"), self.stacks + 1)
            self.effect_on(self.boss, "enc_dark_frenzy", f"Dark Frenzy x{self.stacks}", 99,
                           stat_mods={"damage_dealt_pct": self.stacks * self.v("frenzy")}, kind="buff")
            if self.stacks >= 3:
                warn(self.engine, "frenzy", f"Dark Frenzy x{self.stacks}: interrupt her to reset it")
        if self.gathered():
            for a in self.allies():
                curse(self, a)
            self.say(f"{self.boss.name}'s Moonbane breaks over the party: the Curse of Fenris on everyone!")
            unwarn(self.engine, "moonbane")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Moonbane", window=2)
            warn(self.engine, "moonbane", "Moonbane: interrupt it or everyone is cursed", 2)
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.stacks:
            self.stacks = 0
            self._strip(self.boss, "enc_dark_frenzy")
            unwarn(self.engine, "frenzy")
            self.say(f"{actor.name} breaks {self.boss.name}'s Dark Frenzy.")

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "moonbane")

    def hint(self, out):
        if self.casting() or self.stacks >= 3:
            out["interrupt"].append(self.boss)


@boss("Alpha Fenris")
class AlphaFenris(Encounter):
    OWNS = ('Howl of the Curse', 'Moonfire Frenzy')
    NORMAL = {"every": 5, "frenzy": 35, "extra": 0}
    HEROIC = {"every": 5, "frenzy": 30, "extra": 1, "kit_damage": 0.85}
    ATLAS = (
        ('Moonfire Frenzy', 'At 40% health: deals {pctp:frenzy} more damage for the rest of the fight.'),
        ('Howl of the Curse', 'Every {v:every} turns, deepens the Curse of Fenris on everyone already carrying it and calls a Moonhowl Worgen.', {'seen': ('Howl of the Curse',)}),
        ('Spreading Curse', 'Each howl also lays the curse on {v:extra} party members who are not carrying it yet.', {'when': 'extra', 'seen': ('Howl of the Curse',)}),
    )

    def boss_turn(self):
        if self.crossed(0.4, "frenzy"):
            self.phase = 2
            self.effect_on(self.boss, "enc_moonfire", "Moonfire Frenzy", 99,
                           stat_mods={"damage_dealt_pct": self.v("frenzy")}, kind="buff")
            warn(self.engine, "moonfire", "Moonfire Frenzy: the tank braces, burn him down", None, tank_of(self.engine))
            self.say(f"{self.boss.name} howls at the moon and goes into a Moonfire Frenzy!")
        if self.every(self.v("every"), 3):
            touched = []
            pool = self.allies()
            fresh = random.sample(pool, min(self.v("extra") or 0, len(pool)))
            for a in pool:
                if self.effect(a, "enc_fenris") or a in fresh:
                    curse(self, a)
                    touched.append(a.name)
            self.summon("Moonhowl Worgen", 1, role="worgen", hp=0.05, damage=0.6, row="front")
            self.say(f"{self.boss.name}'s Howl of the Curse"
                     f"{' deepens the curse on ' + ', '.join(touched) if touched else ''}, and a worgen answers.")
            return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("worgen")
        if self.phase == 2:
            t = tank_of(self.engine)
            if t:
                out["defend"].append(t)
