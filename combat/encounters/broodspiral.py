"""
The Broodspiral (18-24): the hive wakes. docs/memorable_dungeons_pilot.md.

The rule: every boss fight runs a hatching clock; larvae spill out of the walls and every one alive makes the boss hit
harder. The signatures: the Warden's shell and molt, the Broodkeeper's mending, the Broodguard's larval screen, the
Queen's three phases, and the three rares' web, swallow and swarm.
"""
from combat.encounters import boss, rule
from combat.encounters.base import Encounter, is_interrupt, tank_of, warn, unwarn


#: the fights the hive clock runs in
ONLY = ("Carapace Warden", "Mother Amberwing")


@rule("The Broodspiral")
class HiveWakes(Encounter):
    NORMAL = {"every": 6, "count": 1, "per_larva": 6, "larva_hp": 0.025, "larva_damage": 0.5}
    HEROIC = {"every": 4, "count": 2, "per_larva": 10, "larva_hp": 0.03, "larva_damage": 0.6}
    ATLAS_NAME = 'The Hive Wakes'
    ATLAS = (
        ('The Hive Wakes', "In the Carapace Warden's and Mother Amberwing's fights, every {v:every} boss turns, the wall splits and {v:count} Gorged Larva spill out. Each one alive increases the damage the boss deals by {pctp:per_larva}.", {'seen': ('larva',)}),
    )

    def __init__(self, engine, monster):
        super().__init__(engine, monster)
        # the clock runs on the fight's boss; a trash pull has no clock
        self.boss = next((e for e in engine.enemies if getattr(e, "is_boss", False)), None) or monster
        # two fights of eight since the 17 Dec 2026 audit (Kyle: "for teaching maybe about 25-30% of the fights max? I
        # do want variety"): the Warden's and Amberwing's, where the brood is the lesson the Broodguard's screen tests
        self.active = getattr(self.boss, "is_boss", False) and self.boss.name in ONLY

    def start(self):
        if self.active:
            self.say("The walls of the Broodspiral twitch. The hive is waking: kill fast, or the brood will join in.")

    def boss_turn(self):
        if not self.active:
            return False
        if self.turns + 1 == self.v("every") or (self.turns > self.v("every") and
                                                   (self.turns + 1 - self.v("every")) % self.v("every") == 0):
            warn(self.engine, "hatch", "The walls bulge: larvae next turn", 1)
        if self.every(self.v("every")):
            got = self.summon("Gorged Larva", self.v("count"), role="larva", hp=self.v("larva_hp"),
                              damage=self.v("larva_damage"))
            unwarn(self.engine, "hatch")
            if got:
                self.say(f"The wall splits and {len(got)} larva{'e' if len(got) > 1 else ''} spill out! Every one "
                         f"alive drives {self.boss.name} harder.")
        return False

    def tick(self, actor):
        if not self.active or not self.boss.is_alive():
            return
        n = len(self.adds("larva"))
        if n:
            self.effect_on(self.boss, "enc_hive_drive", "Driven by the Brood", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per_larva")}, kind="buff")
        elif self.effect(self.boss, "enc_hive_drive"):
            self._strip(self.boss, "enc_hive_drive")

    def hint(self, out):
        out["focus"] += self.adds("larva")


@boss("Carapace Warden")
class CarapaceWarden(Encounter):
    NORMAL = {"every": 3, "cut": 60, "soft": 25}
    HEROIC = {"every": 3, "cut": 75, "soft": 40}
    ATLAS = (
        ('Hardened Shell', 'Starts hardened: takes {pctp:cut} less Physical damage.', {'seen': ('shell hardens',)}),
        ('Molting', 'Every {v:every} turns it switches. Molting, it takes {pctp:cut} less magic damage and {pctp:soft} more Physical damage.', {'seen': ('molts',)}),
    )

    def start(self):
        self.form = None
        self._harden()

    def _harden(self):
        self.form = "hardened"
        self._strip(self.boss, "enc_molt")
        self.effect_on(self.boss, "enc_hard", "Hardened Shell", 99,
                       stat_mods={"physical_damage_taken_pct": -self.v("cut")}, kind="buff")
        self.say(f"{self.boss.name}'s shell hardens: weapons glance off it. Spells still go in.")
        warn(self.engine, "shell", "Hardened: physical damage glances off", quiet=True)

    def _molt(self):
        self.form = "molting"
        self._strip(self.boss, "enc_hard")
        self.effect_on(self.boss, "enc_molt", "Molting", 99,
                       stat_mods={"magic_damage_taken_pct": -self.v("cut"), "physical_damage_taken_pct": self.v("soft")},
                       kind="buff")
        self.say(f"{self.boss.name} molts! Its soft body shrugs off spells, but blades bite deep.")
        warn(self.engine, "shell", "Molting: spells glance off, blades bite", quiet=True)

    def boss_turn(self):
        if self.every(self.v("every")):
            self._molt() if self.form == "hardened" else self._harden()
        return False

    def end(self, victory):
        unwarn(self.engine, "shell")


@boss("The Broodkeeper")
class Broodkeeper(Encounter):
    # the Tenders only on heroic (the 17 Dec 2026 audit): the Broodguard's screen already asks the party to kill adds
    NORMAL = {"every": 5, "heal": 0.12, "tender_heal": 0.02, "tender_hp": 0.05, "tenders": False}
    HEROIC = {"every": 4, "heal": 0.2, "tender_heal": 0.035, "tender_hp": 0.06, "tenders": True}
    ATLAS = (
        ('Brood Mending', 'Every {v:every} turns, a 2-turn cast. Heals {boss} for {hp:heal}.'),
        ('Brood Tenders', 'At 66% health, two Brood Tenders arrive. Each one alive heals {boss} for {hp:tender_heal} every turn.', {'when': 'tenders', 'seen': ('Brood Tenders',)}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            amt = int(self.boss.max_health * self.v("heal"))
            self.boss.heal(amt)
            self.say(f"{self.boss.name} finishes Brood Mending and knits herself back together (+{amt}).")
            unwarn(self.engine, "mend")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("Brood Mending", window=2)
            warn(self.engine, "mend", "Brood Mending: interrupt it", 2, self.boss)
            return True
        if self.v("tenders") and self.crossed(0.66, "tenders"):
            self.summon("Brood Tender", 2, role="tender", hp=self.v("tender_hp"), damage=0.4)
            self.say(f"{self.boss.name} calls her Brood Tenders. While they live, they pour healing into her.")
        return False

    def tick(self, actor):
        if actor is self.boss and self.boss.is_alive():
            for t in self.adds("tender"):
                self.boss.heal(int(self.boss.max_health * self.v("tender_heal")))
            if not self.casting():
                unwarn(self.engine, "mend")

    def hint(self, out):
        out["focus"] += self.adds("tender")
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Larval Broodguard")
class LarvalBroodguard(Encounter):
    DANGERS = ("adds",)
    NORMAL = {"every": 4, "count": 2, "cut": 50, "hp": 0.025}
    HEROIC = {"every": 4, "count": 2, "cut": 55, "hp": 0.025, "kit_damage": 0.92}
    ATLAS = (
        ('Larval Screen', 'Hides behind {v:count} Gorged Larva: takes {pctp:cut} less damage while any of them live. The screen returns after it has stood bare for {v:every} of its turns.', {'seen': ('writhing screen',)}),
    )

    def start(self):
        self.exposed = 0
        self._screen()

    def _screen(self):
        self.summon("Gorged Larva", self.v("count"), role="screen", hp=self.v("hp"), damage=0.4)
        self.say(f"{self.boss.name} hides behind a writhing screen of larvae. Clear it, then hit it while it's bare.")

    def boss_turn(self):
        # the screen comes back only after the boss has stood bare for `every` of its turns: a real burst window
        if not self.adds("screen"):
            self.exposed += 1
            if self.exposed >= self.v("every"):
                self.exposed = 0
                self._screen()
                return True
            warn(self.engine, "screen", "Exposed! Burst it before the screen re-forms", self.v("every") - self.exposed)
        return False

    def tick(self, actor):
        if not self.boss.is_alive():
            return
        if self.adds("screen"):
            self.effect_on(self.boss, "enc_screen", "Larval Screen", 99,
                           stat_mods={"damage_taken_pct": -self.v("cut") / 100.0}, kind="buff")
            warn(self.engine, "screen", "Behind the Larval Screen: kill the larvae")
        elif self.effect(self.boss, "enc_screen"):
            self._strip(self.boss, "enc_screen")
            unwarn(self.engine, "screen")
            self.say(f"The screen is down! {self.boss.name} is exposed.")

    def hint(self, out):
        out["focus"] += self.adds("screen")


@boss("Broodspiral Queen")
class BroodspiralQueen(Encounter):
    DANGERS = ("ramp",)
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    # the Royal Guardians only on heroic (the 17 Dec 2026 audit): the Broodguard's screen is the same answer
    NORMAL = {"screech": 5, "screech_dmg": 0.1, "guard_hp": 0.09, "guard_cut": 0.6, "frenzy": 6, "kit_health": 0.67,
              "guards": False}
    HEROIC = {"screech": 5, "screech_dmg": 0.15, "guard_hp": 0.07, "guard_cut": 0.5, "frenzy": 6, "guards": True,
              "kit_damage": 0.85}
    ATLAS = (
        ('Hivemind Screech', 'Above 60% health, every {v:screech} turns: deals {dmg:screech_dmg} Nature damage to every party member and silences them for 1 turn.'),
        ('Royal Guardians', 'At 60% health, two Silithid Guardians close over her. While any stand, she takes {pct:guard_cut} less damage.', {'when': 'guards', 'seen': ('Royal Guardians',)}),
        ('Brood Frenzy', 'Below 25% health: deals {pctp:frenzy} more damage for every boss turn.'),
    )

    def start(self):
        self.frenzy = 0
        self.say(f"{self.boss.name} rises from her throne of resin.")

    def boss_turn(self):
        if self.crossed(0.6, "guard"):
            self.phase = 2
            if not self.v("guards"):
                self.say(f"{self.boss.name} stops screeching and drops low over her brood, mandibles wide.")
                return False
            self.summon("Silithid Guardian", 2, role="guard", hp=self.v("guard_hp"), damage=0.6)
            self.say(f"{self.boss.name} draws back into the brood! Two Royal Guardians close over her. "
                     f"While they live, she takes almost nothing.")
            return True
        if self.crossed(0.25, "frenzy"):
            self.phase = 3
            self.say(f"{self.boss.name} goes into a Brood Frenzy! Every turn she hits harder than the last. End it.")
        if self.phase == 3:
            self.frenzy += 1
            self.effect_on(self.boss, "enc_frenzy", "Brood Frenzy", 99,
                           stat_mods={"damage_dealt_pct": self.frenzy * self.v("frenzy")}, kind="buff")
            warn(self.engine, "frenzy", f"Brood Frenzy: +{self.frenzy * self.v('frenzy')}% damage, rising")
        if self.phase == 1 and self.every(self.v("screech"), 2):
            hit = []
            for a in self.allies():
                if getattr(a, "mana", 0) and (getattr(a, "current_mana", 0) or 0) > 0:
                    self.effect_on(a, "enc_screech", "Hivemind Screech", 1, stat_mods={"silenced": 1})
                    hit.append(a.name)
                self.hit(a, self.set_damage(self.v("screech_dmg")), "nature")
            self.say(f"{self.boss.name} lets out a Hivemind Screech! " +
                     (f"{', '.join(hit)} can't cast for a turn." if hit else ""))
            return True
        return False

    def tick(self, actor):
        if not self.boss.is_alive():
            return
        if self.adds("guard"):
            self.effect_on(self.boss, "enc_guarded", "Behind the Guard", 99,
                           stat_mods={"damage_taken_pct": -self.v("guard_cut")}, kind="buff")
            warn(self.engine, "guard", "Royal Guardians: she takes almost nothing until they fall")
        elif self.effect(self.boss, "enc_guarded"):
            self._strip(self.boss, "enc_guarded")
            unwarn(self.engine, "guard")
            self.say(f"The last Royal Guardian falls. {self.boss.name} is open!")

    def hint(self, out):
        out["focus"] += self.adds("guard")

    def end(self, victory):
        for k in ("guard", "frenzy"):
            unwarn(self.engine, k)


@boss("Mother Amberwing")
class MotherAmberwing(Encounter):
    NORMAL = {"every": 4, "turns": 2}
    HEROIC = {"every": 5, "turns": 1, "kit_damage": 0.65}
    ATLAS = (
        ('Sticky Web', 'Poison. Every {v:every} turns, wraps a party member other than the tank: stunned for {turns:turns}.'),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            tank = tank_of(self.engine)
            target = self.pick(exclude=(tank,) if tank else ())
            if target:
                self.effect_on(target, "enc_web", "Sticky Web", self.v("turns"), stat_mods={}, is_stun=True,
                               dispel="poison")
                self.say(f"{self.boss.name} wraps {target.name} in Sticky Web! They can't act until a poison cleanse "
                         f"cuts them free.")
                return True
        return False

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_web"):
                out["dispel"].append((a, "poison"))


@boss("Gnash the Hollow-Maw")
class GnashHollowMaw(Encounter):
    DANGERS = ("killing DoT",)
    NORMAL = {"every": 5, "turns": 3, "acid": 0.06, "free": 0.08, "digest": 0.25}
    HEROIC = {"every": 3, "turns": 3, "acid": 0.14, "free": 0.16, "digest": 0.75}
    ATLAS = (
        ('Swallow Whole', "Every {v:every} turns, swallows a party member other than the tank: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage, taking {dmg:acid} Nature damage every turn inside. If nobody gets them out, they're retched up for {dmg:digest} Nature damage.", {'seen': ('swallows',)}),
    )

    def boss_turn(self):
        if self.every(self.v("every"), 3) and not self.removed:
            tank = tank_of(self.engine)
            target = self.pick(exclude=(tank,) if tank else ())
            if target:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(target, self.v("turns"), "Swallowed", "enc_swallowed",
                            dot=self.set_damage(self.v("acid")), school="nature", free_damage=need,
                            freed=f"{self.boss.name} gags and spits {target.name} back out!",
                            on_return=self._released)
                warn(self.engine, "swallow", f"{target.name} swallowed: deal {need} damage to free them",
                     self.v("turns"), target)
                self.say(f"{self.boss.name} swallows {target.name} whole! Hurt him enough ({need}) and he'll spit "
                         f"them out.")
                return True
        return False


def _gnash_released(self, ally):
    unwarn(self.engine, "swallow")
    if getattr(ally, "_spat_out", False):
        ally._spat_out = False
        return
    if ally.is_alive():
        dealt = self.hit(ally, self.set_damage(self.v("digest")), "nature")
        self.say(f"Nobody got {ally.name} out in time: Gnash digests a while, then retches them up for {dealt}.")


GnashHollowMaw._released = _gnash_released


def _gnash_after(self, actor):
    for ally, info in list(self.removed.items()):
        if info.get("free_at") is not None and self.boss.current_health <= info["free_at"]:
            ally._spat_out = True
    Encounter.after_turn(self, actor)


GnashHollowMaw.after_turn = _gnash_after


@boss("Chitterlord Skrix")
class ChitterlordSkrix(Encounter):
    NORMAL = {"per_stack": 0.02}
    HEROIC = {"per_stack": 0.015}
    ATLAS = (
        ('The Swarm', 'A cloud of chitterers grows around him every boss turn: {dmg:per_stack} Nature damage to every party member each turn per stack. An interrupt scatters it.', {'seen': ('cloud of chitterers', 'The Swarm')}),
    )

    def start(self):
        self.stacks = 0
        self.boss._interruptible = True      # a kick or a stun reaches him (bosses otherwise refuse pure stuns)
        self.say(f"A cloud of chitterers rises around {self.boss.name}. It grows until someone interrupts him.")

    def boss_turn(self):
        self.stacks += 1
        tick = self.set_damage(self.v("per_stack") * self.stacks)
        for a in self.allies():
            self.effect_on(a, "enc_swarm", "The Swarm", 2, kind="dot", potency=tick, school="nature")
        warn(self.engine, "swarm", f"The Swarm: {self.stacks} stack{'s' if self.stacks > 1 else ''}, interrupt Skrix")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and is_interrupt(ability) and self.stacks:
            self.stacks = 0
            for a in self.allies():
                self._strip(a, "enc_swarm")
            unwarn(self.engine, "swarm")
            self.say(f"{actor.name} breaks Skrix's concentration and the swarm scatters!")

    def hint(self, out):
        if self.stacks >= 2:
            out["interrupt"].append(self.boss)
