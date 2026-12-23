"""
Widow's Lair (17-19): a spider nest. docs/encounter_rollout.md, batch 1.

The rule: lair venom, in Silka's fight only since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of
the fights max? I do want variety"). Every few boss turns the boss's bite leaves Lair Venom on whoever it's fighting, a poison that
stacks each time it lands again. A poison cure clears it (a paladin's Purify, a druid's or shaman's Cure Poison);
otherwise the healer heals through it. Widow's Lair teaches cleansing.
Under level 20 a normal boss gets one mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist.

  Broodmother Silka  Brood Call: hatchlings that drive her harder while they live (kill them, an area attack shines).
                     Heroic, from half health: Web Wrap, the healer wrapped and out of the fight until the party deals
                     enough damage to cut them free.
  Weaver Skitter     Entangling Silk: wraps a caster's hands, silenced for two turns, unless they're shielded or under
                     a defensive when it lands (it's announced a turn ahead). Heroic: Weaver's Curse on two of the
                     party (dispel the curse).
  Matriarch Velaxis  Brood Call: her hatchlings go for the healer (the tank taunts them off). Heroic: a Silk Cocoon
                     from 60% (hold your burst) and Necrotic Venom from 25%, harder every turn (a race).
"""
import random

from combat.encounters import boss, rule
from combat.encounters.patterns import M, Patterned
from combat.encounters.base import BossRule, Encounter, braced, healer_of, shielded, tank_of, warn, unwarn


@rule("Widow's Lair")
class LairVenom(BossRule):
    ONLY = ("Broodmother Silka",)
    NORMAL = {"every": 4, "venom": 0.02, "turns": 6, "cap": 4}
    HEROIC = {"every": 4, "venom": 0.025, "turns": 8, "cap": 4}
    ATLAS_NAME = 'Lair Venom'
    ATLAS = (
        ('Lair Venom', "Poison. In Silka's fight, every {v:every} boss turns, her bite stacks venom on the tank: {dmg:venom} Nature damage every turn per stack, up to {v:cap} stacks. Lasts {turns:turns}."),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                e = self.effect(t, "enc_lair_venom")
                stacks = min(self.v("cap"), (getattr(e, "_stacks", 1) + 1) if e is not None else 1)
                new = self.effect_on(t, "enc_lair_venom", f"Lair Venom x{stacks}", self.v("turns"), kind="dot",
                                     potency=self.set_damage(self.v("venom") * stacks), school="nature",
                                     dispel="poison")
                if new is not None:
                    new._stacks = stacks
                if stacks >= 2:
                    warn(self.engine, "venom", f"Lair Venom x{stacks} on {t.name}: cure the poison", None, t)
                self.say(f"{self.boss.name}'s bite leaves Lair Venom in {t.name} ({stacks}).")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_lair_venom") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "venom")

    def hint(self, out):
        for a in self.allies():
            e = self.effect(a, "enc_lair_venom")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "poison"))


@boss("Broodmother Silka")
class BroodmotherSilka(Encounter):
    DANGERS = ("adds",)
    OWNS = ('Web Wrap',)
    NORMAL = {"every": 5, "count": 2, "hp": 0.03, "per": 10, "wrap": False}
    HEROIC = {"every": 5, "count": 2, "hp": 0.03, "per": 22, "wrap": True, "wrap_every": 5, "free": 0.07}
    ATLAS = (
        ('Brood Call', 'Every {v:every} turns, calls {v:count} Lair Hatchlings. Each one alive increases the damage {boss} deals by {pctp:per}.'),
        ('Web Wrap', 'Below 50% health, every {v:wrap_every} turns: wraps a party member in silk, out of the fight for 3 turns or until {boss} takes {hp:free} damage.', {'when': 'wrap', 'seen': ('Web Wrapped',)}),
    )

    def boss_turn(self):
        if self.v("wrap") and self.hp() <= 0.5 and not self.removed and self.every(self.v("wrap_every"), 1):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, 3, "Web Wrapped", "enc_wrapped", free_damage=need,
                            freed=f"The web around {t.name} tears open!",
                            on_return=lambda a: unwarn(self.engine, "wrap"))
                warn(self.engine, "wrap", f"{t.name} wrapped: deal {need} damage to cut them free", 3, t)
                self.say(f"{self.boss.name} wraps {t.name} in silk! Hurt her ({need}) to tear it open.")
                return True
        if self.every(self.v("every"), 3):
            got = self.summon("Lair Hatchling", self.v("count"), role="hatchling", hp=self.v("hp"), damage=0.4)
            if got:
                self.say(f"{self.boss.name} calls her brood: {len(got)} hatchlings skitter in. Every one alive drives "
                         f"her harder.")
                return True
        return False

    def tick(self, actor):
        n = len(self.adds("hatchling"))
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_brood_drive", "Brood Call", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per")}, kind="buff")
        elif self.effect(self.boss, "enc_brood_drive"):
            self._strip(self.boss, "enc_brood_drive")

    def hint(self, out):
        out["focus"] += self.adds("hatchling")


@boss("Weaver Skitter")
class WeaverSkitter(Encounter):
    OWNS = ('Entangling Silk', "Weaver's Curse")
    NORMAL = {"every": 5, "silence": 2, "curse": 0}
    HEROIC = {"every": 3, "silence": 3, "curse": 0.07, "curse_every": 5, "kit_damage": 0.8}
    ATLAS = (
        ('Entangling Silk', 'Every {v:every} turns, spins silk at a party member. 1 turn later it binds their hands: no spells for {turns:silence}.'),
        ("Weaver's Curse", 'Curse. Every {v:curse_every} turns, curses two party members for {dmg:curse} Shadow damage every turn for 5 turns.', {'when': 'curse'}),
    )

    def _caster(self):
        from combat.encounters.base import is_spell
        casters = [a for a in self.allies()
                   if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3]
        return random.choice(casters) if casters else None

    def boss_turn(self):
        due = self.tele_due("silk")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                if braced(t) or shielded(t):
                    self.say(f"The Entangling Silk slides off {t.name}'s guard.")
                else:
                    self.effect_on(t, "enc_silk", "Entangling Silk", self.v("silence"), stat_mods={"silenced": 1})
                    self.say(f"Entangling Silk binds {t.name}'s hands: no spells for {self.v('silence')} turns.")
            return True
        if self.v("curse") and self.every(self.v("curse_every"), 4):
            pool = self.allies()
            for t in random.sample(pool, min(2, len(pool))):
                self.effect_on(t, "enc_weaver_curse", "Weaver's Curse", 5, kind="dot",
                               potency=self.set_damage(self.v("curse")), school="shadow", dispel="curse")
            warn(self.engine, "wcurse", "Weaver's Curse: dispel the curse")
            self.say(f"{self.boss.name} lays the Weaver's Curse on two of you.")
            return True
        if not self.telegraphed("silk") and self.every(self.v("every"), 2):
            t = self._caster() or self.pick()
            if t:
                self.telegraph("silk", t, 1, f"Entangling Silk on {t.name}: shield them or use a defensive")
                self.say(f"{self.boss.name} spins a line of silk at {t.name}.")
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_weaver_curse") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "wcurse")

    def hint(self, out):
        s = self.telegraphed("silk")
        if s:
            out["defend"].append(s["target"])
        for a in self.allies():
            if self.effect(a, "enc_weaver_curse"):
                out["dispel"].append((a, "curse"))


@boss("Matriarch Velaxis")
class MatriarchVelaxis(Patterned):
    """Brood Call: her hatchlings come for the healer (taunt them off). Widow's Kiss used to be a poison to cure, the
    same answer as the lair venom, so it's in her kit now (the 17 Dec 2026 audit). Heroic: from 60% she wraps herself
    in a Silk Cocoon (hold your burst), and from 25% Necrotic Venom makes her harder every turn (a race)."""
    KIT = (1.0, 0.85)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Matriarch hauls herself up the web, and every eye she has turns on you.",
                   "Black venom runs from her fangs and spatters the silk.")
    MECHS = [M("fixate", "Brood Call", every=(5, 5), first=3, creatures=("Lair Hatchling",)),
             M("wall", "Silk Cocoon", heroic=True, phase=2, every=(0, 5), first=1, power=(0.0, -0.85), turns=2),
             M("ramp", "Necrotic Venom", heroic=True, phase=3, per=(0, 12), cap=(0, 8))]
