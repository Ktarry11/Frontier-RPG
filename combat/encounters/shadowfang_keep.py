"""
Shadowfang Keep (19-25, bosses 21-25): Arugal's haunted keep. docs/encounter_rollout.md, batch 1.

The rule: the keep remembers, in Baron Silverlaine's fight only since the 17 Dec 2026 audit. Every few boss turns one of the keep's dead (a Tormented Officer) rises and haunts someone,
and while it lingers that person takes more damage. Kill the ghost. Shadowfang teaches watching the whole room.
Phases (Kyle, 29 Nov 2026): a 20-25 last boss gets two light ones at most. Every heroic (level 60) adds a twist.

  Rethilgore (21)            Skull Crack: a blow at the tank a turn out; unless they're braced, it stuns them for a turn
                             and he runs loose on the party. Heroic: every crack that lands winds him up harder.
  Razorclaw the Butcher (22) Meat Hook: drags someone from the back row into the front, with a Gushing Wound on them
                             (heal through it, or a shield). Heroic: the wound runs deeper and the hook comes faster.
  Baron Silverlaine (23)     Veil of Shadow: halves the healing on the tank until a magic dispel. Heroic: Banshee Wail,
                             gathered on the whole party (interrupt it).
  Fenrus the Devourer (24)   Toxic Spittle: a poison on two of the party that stacks if it lands again (a poison cure, or
                             heal through it). Heroic: Devouring Rage, he hits harder every turn until a stun or
                             interrupt.
  Archmage Arugal (25, last) Two light phases: Void Bolt, gathered on someone (interrupt it), with his own Forsaken
                             warriors; from 40%, Curse of the Wolf, someone turned and out of the fight until a curse
                             removal. Heroic: from 40% the void bolts come twice as often.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_interrupt, shielded, tank_of, warn,
                                    unwarn)


@rule("Shadowfang Keep")
class KeepRemembers(BossRule):
    # Baron Silverlaine's fight only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights
    # max? I do want variety"): his keep, his officers
    ONLY = ("Baron Silverlaine",)
    NORMAL = {"every": 6, "haunt": 0.2, "hp": 0.04}
    HEROIC = {"every": 5, "haunt": 0.35, "hp": 0.04}
    ATLAS_NAME = 'The Keep Remembers'
    ATLAS = (
        ('The Keep Remembers', "In Baron Silverlaine's fight, every {v:every} boss turns, a Tormented Officer rises and haunts a party member: they take {pct:haunt} more damage while it lingers.", {'seen': ('Tormented Officer',)}),
    )

    def start(self):
        self.haunted = None

    def boss_turn(self):
        if self.every(self.v("every"), 4) and not self.adds("ghost"):
            pool = self.allies()
            if pool:
                t = random.choice(pool)
                got = self.summon("Tormented Officer", 1, role="ghost", hp=self.v("hp"), damage=0.4, row="front")
                if got:
                    self.haunted = t
                    self.effect_on(t, "enc_haunted", "Haunted", 99, stat_mods={"damage_taken_pct": self.v("haunt")})
                    warn(self.engine, "haunt", f"{t.name} is Haunted: kill the Tormented Officer", None, t)
                    self.say(f"The keep remembers: a Tormented Officer rises and fixes on {t.name}. While it lingers "
                             f"they take more damage.")
        return False

    def tick(self, actor):
        if self.haunted is not None and not self.adds("ghost"):
            self._strip(self.haunted, "enc_haunted")
            self.haunted = None
            unwarn(self.engine, "haunt")

    def hint(self, out):
        out["focus"] += self.adds("ghost")


@boss("Rethilgore")
class Rethilgore(Encounter):
    OWNS = ('Skull Crack', 'Howl of Rage')
    NORMAL = {"every": 5, "crack": 0.25, "wind": 0}
    HEROIC = {"every": 4, "crack": 2.0, "wind": 50}
    ATLAS = (
        ('Skull Crack', 'Every {v:every} turns, draws back at a party member and swings 1 turn later: {dmg:crack} Physical damage and a 1-turn stun. Half damage and no stun if they brace.'),
        ('Howl of Rage', 'Each Skull Crack that lands clean increases the damage {boss} deals by {pctp:wind}.', {'when': 'wind'}),
    )

    def start(self):
        self.wound_up = 0

    def boss_turn(self):
        due = self.tele_due("crack")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                if braced(t):
                    dealt = self.hit(t, self.set_damage(self.v("crack")) // 2)
                    self.say(f"{t.name} takes the Skull Crack on their guard ({dealt}) and stays on their feet.")
                else:
                    dealt = self.hit(t, self.set_damage(self.v("crack")))
                    self.effect_on(t, "enc_skull_crack", "Skull Crack", 1, is_stun=True)
                    self.say(f"Skull Crack catches {t.name} clean ({dealt}): they're stunned, and {self.boss.name} "
                             f"is loose!")
                    if self.v("wind"):
                        self.wound_up += 1
                        self.effect_on(self.boss, "enc_rage", f"Howl of Rage x{self.wound_up}", 99,
                                       stat_mods={"damage_dealt_pct": self.wound_up * self.v("wind")}, kind="buff")
            return True
        if not self.telegraphed("crack") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("crack", t, 1, f"Skull Crack at {t.name}: brace or be stunned")
                self.say(f"{self.boss.name} draws back for a Skull Crack at {t.name}.")
        return False

    def hint(self, out):
        s = self.telegraphed("crack")
        if s:
            out["defend"].append(s["target"])


@boss("Razorclaw the Butcher")
class RazorclawButcher(Encounter):
    OWNS = ('Meat Hook', 'Gushing Wound')
    NORMAL = {"every": 5, "wound": 0.05, "turns": 4}
    HEROIC = {"every": 4, "wound": 0.12, "turns": 4}
    ATLAS = (
        ('Meat Hook', 'Every {v:every} turns, hooks a party member and drags them to the front row for 2 turns.'),
        ('Gushing Wound', 'The hook leaves a wound: {dmg:wound} Physical damage every turn for {turns:turns}.'),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            from combat import rows
            back = [a for a in self.allies() if rows.row_of(a) == "back"]
            t = random.choice(back) if back else self.pick()
            if t:
                self.effect_on(t, "enc_hooked", "Meat Hook", 2, stat_mods={"forced_front": 1})
                if not shielded(t):
                    self.effect_on(t, "enc_gushing", "Gushing Wound", self.v("turns"), kind="dot",
                                   potency=self.set_damage(self.v("wound")))
                warn(self.engine, "hook", f"Meat Hook on {t.name}: dragged to the front, heal them", 2, t)
                self.say(f"{self.boss.name} whips the Meat Hook into {t.name} and drags them up front"
                         f"{', bleeding' if not shielded(t) else ' (the shield takes the barb)'}!")
                return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_hooked") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "hook")


@boss("Baron Silverlaine")
class BaronSilverlaine(Encounter):
    OWNS = ('Veil of Shadow', 'Banshee Wail')
    NORMAL = {"every": 5, "veil": -50, "wail": 0}
    HEROIC = {"every": 4, "veil": -60, "wail": 0.7, "wail_every": 5}
    ATLAS = (
        ('Veil of Shadow', 'Magic. Every {v:every} turns, veils a party member for 5 turns: healing taken reduced by {pctp:veil}.'),
        ('Banshee Wail', 'Every {v:wail_every} turns, a 2-turn cast. Deals {dmg:wail} Shadow damage to every party member.', {'when': 'wail'}),
    )

    def boss_turn(self):
        if self.gathered():
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("wail")), "shadow")
            self.say(f"{self.boss.name}'s Banshee Wail tears through the whole party!")
            unwarn(self.engine, "wail")
            return True
        if self.v("wail") and not self.casting() and self.every(self.v("wail_every"), 4):
            self.gather("Banshee Wail", window=2)
            warn(self.engine, "wail", "Banshee Wail: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.effect_on(t, "enc_veil", "Veil of Shadow", 5, stat_mods={"healing_taken_pct": self.v("veil")},
                               dispel="magic")
                warn(self.engine, "veil", f"Veil of Shadow on {t.name}: dispel the magic", None, t)
                self.say(f"{self.boss.name} draws a Veil of Shadow over {t.name}: healing barely reaches them.")
                return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_veil") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "veil")
        if not self.casting():
            unwarn(self.engine, "wail")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            if self.effect(a, "enc_veil"):
                out["dispel"].append((a, "magic"))


@boss("Fenrus the Devourer")
class FenrusDevourer(Encounter):
    OWNS = ('Toxic Spittle', 'Devouring Rage')
    NORMAL = {"every": 5, "spit": 0.03, "cap": 3, "rage": 0}
    HEROIC = {"every": 4, "spit": 0.06, "cap": 3, "rage": 32, "rage_cap": 10}
    ATLAS = (
        ('Toxic Spittle', 'Poison. Every {v:every} turns, spits on two party members: {dmg:spit} Nature damage every turn per stack, up to {v:cap} stacks. Lasts 5 turns.'),
        ('Devouring Rage', 'Deals {pctp:rage} more damage for every boss turn, up to {v:rage_cap} stacks. A stun or interrupt resets it.', {'when': 'rage'}),
    )

    def start(self):
        self.rage = 0
        if self.v("rage"):
            self.boss._interruptible = True

    def boss_turn(self):
        if self.v("rage"):
            self.rage = min(self.v("rage_cap"), self.rage + 1)
            self.effect_on(self.boss, "enc_devouring", f"Devouring Rage x{self.rage}", 99,
                           stat_mods={"damage_dealt_pct": self.rage * self.v("rage")}, kind="buff")
            if self.rage >= 3:
                warn(self.engine, "rage", f"Devouring Rage x{self.rage}: stun or interrupt to reset it")
        if self.every(self.v("every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                e = self.effect(t, "enc_spittle")
                stacks = min(self.v("cap"), (getattr(e, "_stacks", 0) if e is not None else 0) + 1)
                new = self.effect_on(t, "enc_spittle", f"Toxic Spittle x{stacks}", 5, kind="dot",
                                     potency=self.set_damage(self.v("spit") * stacks), school="nature",
                                     dispel="poison")
                if new is not None:
                    new._stacks = stacks
            warn(self.engine, "spit", "Toxic Spittle: cure the poison or heal through it")
            self.say(f"{self.boss.name} spits venom over two of you.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.rage:
            self.rage = 0
            self._strip(self.boss, "enc_devouring")
            unwarn(self.engine, "rage")
            self.say(f"{actor.name} knocks {self.boss.name} out of his Devouring Rage.")

    def tick(self, actor):
        if not any(self.effect(a, "enc_spittle") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "spit")

    def hint(self, out):
        if self.rage >= 5:
            out["interrupt"].append(self.boss)
        for a in self.allies():
            e = self.effect(a, "enc_spittle")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "poison"))


@boss("Archmage Arugal")
class ArchmageArugal(Encounter):
    OWNS = ('Void Bolt', 'Curse of the Wolf')
    NORMAL = {"every": 4, "late_every": 4, "bolt": 0.3, "wolf_every": 5}
    HEROIC = {"every": 4, "late_every": 3, "bolt": 1.1, "wolf_every": 4}
    ATLAS = (
        ('Void Bolt', 'Every {v:every} turns, a 2-turn cast at the healer. Deals {dmg:bolt} Shadow damage. Below 40% health he casts it every {v:late_every} turns.'),
        ('Curse of the Wolf', 'Curse. Below 40% health, every {v:wolf_every} turns: a party member other than the tank is stunned for 3 turns.'),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                dealt = self.hit(t, self.set_damage(self.v("bolt")), "shadow")
                self.say(f"The Void Bolt slams into {t.name} for {dealt}.")
            unwarn(self.engine, "void")
            return True
        if self.crossed(0.4, "wolf"):
            self.phase = 2
            self.say(f"\"You will all become my wolves!\" {self.boss.name} reaches for the Curse of the Wolf.")
        if self.phase == 2 and self.every(self.v("wolf_every"), 1):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t and not any(self.effect(a, "enc_wolf_curse") for a in self.allies()):
                self.effect_on(t, "enc_wolf_curse", "Curse of the Wolf", 3, is_stun=True, dispel="curse")
                warn(self.engine, "wolf", f"Curse of the Wolf on {t.name}: remove the curse", 3, t)
                self.say(f"{t.name} doubles over as the Curse of the Wolf takes them. Remove the curse to get them "
                         f"back.")
                return True
        n = self.v("late_every") if self.phase == 2 else self.v("every")
        if not self.casting() and self.every(n, 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.gather("Void Bolt", window=2, who=t)
                warn(self.engine, "void", f"Void Bolt at {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "void")
        if not any(self.effect(a, "enc_wolf_curse") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "wolf")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        out["focus"] += self.kit_adds("Forsaken Warrior")
        for a in self.allies():
            if self.effect(a, "enc_wolf_curse"):
                out["dispel"].append((a, "curse"))
