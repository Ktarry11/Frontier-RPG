"""What every raid boss and leviathan shares (23 Dec 2026).

Kyle: "before fallen bluffs we look at the other T1 raids + leviathans....scale these and work these", for players in item
level 69 to 75 gear. Measured in the game's real gear every one of them died in two to seven actions a member.

THE SCALE (data/raids/scale.json, fitted by tools/fit_raids.py) is three numbers a boss, on top of its creature's own tune:
    health   how much longer it lasts
    hits     every scripted mechanic's damage: a mechanic is written as a share of a geared level 60 tank's health
             (combat/windup.set_damage), and a raid tank has four times that
    kit      its ordinary attack, in BASIC points of raw damage (armor and avoidance come off after)
It swings at whoever it's fighting every turn, whatever else it does that turn, the way a raid boss does: that's what the
tank's gear and the healer are for. Everything else in its kit is held to a share of that swing (RaidBoss.scale_kit).
"""
import copy
import json
from pathlib import Path

from combat.encounters.base import unwarn, warn
from combat.encounters.patterns import Patterned

_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "raids" / "scale.json"
_SCALE = None
_TRASH = {}


def scale(name, what):
    global _SCALE
    if _SCALE is None:
        try:
            data = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        _SCALE = data.get("bosses") or {}
        _TRASH.clear()
        _TRASH.update(data.get("trash") or {})
    return float((_SCALE.get(name) or {}).get(what, 1.0))


def trash_scale(raid, what):
    """What a raid's ordinary creatures are multiplied by: health and damage (world/difficulty reads those) and hits,
    the scripted tricks on top of their kits."""
    scale("", "")
    return float((_TRASH.get(raid) or {}).get(what, 1.0))


class RaidTrash(Patterned):
    """A raid creature with a trick: its kit as written, and one or two shapes on top. An ELITE can't be stunned, like
    the bosses: a stun-locked Colossus was a free fight in the sims."""
    KIT = (1.0, 1.0)
    ELITE = False
    RAID = ""

    def set_damage(self, power):
        from world.raid_tiers import factor
        return int(super().set_damage(power) * trash_scale(self.RAID, "hits") * factor(getattr(self.boss, "_raid_tier", "normal"), "hits", trash=self.RAID))

    def start(self):
        super().start()
        if self.ELITE:
            self.effect_on(self.boss, "gz_steady", "Unshakeable", 999, kind="buff", stat_mods={"cc_immune": 1})


class RaidBoss(Patterned):
    """Level 60, raid strength, three phases. A boss's own trick goes in begin() and sig()."""
    PHASES = (0.66, 0.33)
    RAID_BOSS = True
    OPEN = ""
    #: phase: the painting behind it (Kyle, 29 Dec 2026: "We should have backgrounds change in different phases"). A phase that isn't here keeps the last one, and scene() changes it any other time. The battle screen fades between.
    SCENES = {}
    #: THE SHORT PHASE (Kyle: "Gimmicks are fun in small phases ... not a whole fight like that"). A boss that has one
    #: starts it in on_phase() with start_short(): for SHORT["turns"] of its turns it does nothing itself and takes
    #: SHORT["guard"] less damage, and the party has one plain job. short_done() says when the job's finished, which
    #: ends it on the spot and leaves the boss taking SHORT["reward"] more damage for two turns; run out of turns and
    #: short_failed() is what it costs. Both can be answered with whatever anyone brought.
    SHORT = {}

    def tier(self, what):
        """What the raid's difficulty multiplies this by (world/raid_tiers.py)."""
        from world.raid_tiers import factor
        return factor(getattr(self.boss, "_raid_tier", "normal"), what, self.boss.name)

    def v(self, key):
        got = super().v(key)
        if key == "kit_health":
            return (got or 1.0) * scale(self.boss.name, "health") * self.tier("health")
        return got

    #: raw damage of one ordinary attack at kit 1.0. A geared tank takes about a twelfth of a physical one, on average,
    #: after armor, avoidance and block, and nearly all of a spell
    BASIC = {"physical": 20000, "magic": 2000}
    #: the most a kit's special may do to one person, in swings
    SPECIAL = 1.8
    #: the most an area hit, or a turn of a dot, may do to each person at kit 1.0 (cloth stops half a physical one)
    AREA, DOT = {"physical": 2600, "magic": 1500}, {"physical": 1000, "magic": 700}

    def scale_kit(self):
        """Its health as any script does; its attacks set outright, so one creature's old tune can't make a swing that
        nobody survives (23 Dec 2026: the Hinge's read 123,136)."""
        super().scale_kit()
        kit = [copy.copy(ab) for ab in self.boss.abilities]
        self.boss.abilities = kit
        if not kit or kit[0].kind != "damage":
            return
        power = getattr(self.boss, "ability_power_bonus", 0)
        now = max(1e-6, self.boss.damage_output_multiplier)
        dial = scale(self.boss.name, "kit") * self.tier("kit")

        def of(table, ab):
            return table["physical" if ab.school == "physical" else "magic"] * dial
        want = of(self.BASIC, kit[0])
        self.effect_on(self.boss, "enc_kit_scale", "Fight Tuning", 999, kind="buff",
                       stat_mods={"damage_dealt_pct": (want / max(1.0, (kit[0].amount + power) * now) - 1) * 100})
        mult = max(1e-6, self.boss.damage_output_multiplier)
        for ab in kit[1:]:
            if ab.kind == "damage":
                area = ab.AOE_DAMAGE_MULTIPLIER if ab.is_aoe else 1.0
                most = of(self.AREA, ab) if ab.is_aoe else of(self.BASIC, ab) * self.SPECIAL
                if (ab.amount + power) * mult * area > most:
                    ab.amount = int(most / mult / area - power)
            elif ab.kind == "dot" and ab.amount * mult > of(self.DOT, ab):
                ab.amount = int(of(self.DOT, ab) / mult)

    def hit(self, ally, amount, school="physical"):
        """A warned hit goes through armor: three quarters of it off a tank made every physical one a tap, next to a
        spell of the same size. It can still be dodged, parried, blocked, shielded and braced for."""
        had = getattr(self.boss, "armor_penetration_pct", 0.0)
        self.boss.armor_penetration_pct = 1.0
        try:
            return super().hit(ally, amount, school)
        finally:
            self.boss.armor_penetration_pct = had

    def monster_turn(self, monster):
        resting = self.short is not None
        used = super().monster_turn(monster)
        if used and not resting and self.short is None and self.boss.is_alive() and not self.boss_held():
            self.swing()
        # what it's learned on a harder difficulty, on top of its turn (combat/encounters/raid_tiers.py)
        more = getattr(self, "learned", None)
        if monster is self.boss and more is not None and not resting and self.short is None and self.boss.is_alive():
            more.go()
        return used

    def boss_held(self):
        return bool(getattr(self.boss, "is_stunned", False))

    def swing(self):
        """Its ordinary attack, on top of whatever its script did this turn."""
        t = self.engine.default_target_for(self.boss)
        kit = self.boss.abilities
        if t is None or not kit or kit[0].kind != "damage":
            return
        ok, line = kit[0].use(self.boss, t, engine=self.engine)
        if ok and line:
            self.engine.combat_log.append(line)

    def set_damage(self, power):
        return int(super().set_damage(power) * scale(self.boss.name, "hits") * self.tier("hits"))

    def start(self):
        self.short = None
        super().start()
        if self.OPEN:
            self.say(self.OPEN)
        if 1 in self.SCENES:
            self.scene(self.SCENES[1])
        self.begin()

    def begin(self):
        pass

    def sig(self):
        """The boss's own trick, run before its ordinary mechanics. True if it used the turn."""
        return False

    def on_phase(self, phase):
        pass

    # ---------------------------------------------------------------- the short phase
    def start_short(self):
        for key in list(self.__dict__.get("_tele", {})):        # nothing already on its way lands in the middle of it
            self.tele_cancel(key)
        self.boss._windup = None
        self.short = self.SHORT["turns"]
        self.effect_on(self.boss, "raid_short", self.SHORT["name"], 99, kind="buff",
                       stat_mods={"damage_taken_pct": -self.SHORT.get("guard", 0.8)},
                       absorb=int(self.boss.max_health * self.SHORT.get("shield", 0)))
        self.short_start()
        self._warn_short()

    def _warn_short(self):
        warn(self.engine, "raid_short", f"{self.SHORT['name']}: {self.SHORT['job']}", self.short)

    def _end_short(self, won):
        self.short = None
        self._strip(self.boss, "raid_short")
        unwarn(self.engine, "raid_short")
        if won:
            if self.SHORT.get("reward", 0.3):
                self.effect_on(self.boss, "raid_open", self.SHORT.get("open", "Wide Open"), 2,
                               stat_mods={"damage_taken_pct": self.SHORT.get("reward", 0.3)})
            self.short_won()
        else:
            self.short_failed()

    def short_start(self):
        pass

    def clear_adds_of(self, role):
        for e in self.adds(role):
            e.current_health = 0

    def short_done(self):
        """By default the job is whatever short_start() summoned with role="short"."""
        return not self.adds("short")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("short")

    def short_turn(self):
        """One of the boss's turns inside the short phase."""

    def short_won(self):
        pass

    def short_failed(self):
        pass

    def tick(self, actor):
        super().tick(actor)
        if self.short is not None and self.boss.is_alive() and self.short_done():
            self._end_short(True)
        if self.short is not None and not self.boss.is_alive():
            self._drop_short()

    def _drop_short(self):
        """The boss died in the middle of it (a bleed will do that), so nobody's going to end it: whatever it brought in goes with it, and anybody it was holding on to is let go. Before this, whoever was inside the Mourning
        Mother's cloak had to finish off something with five times her health, by themselves (30 Dec 2026)."""
        self.short = None
        unwarn(self.engine, "raid_short")
        self.clear_adds_of("short")
        for c in self.engine.combatants:
            if getattr(c, "_enc_place", None):
                if c in self.engine.enemies and c is not self.boss:
                    c.current_health = 0
                self.put(c, None)

    def boss_turn(self):
        if self.short is not None:
            self.short_turn()
            if self.short is None:                    # the turn itself finished it
                return True
            self.short -= 1
            if self.short_done():
                self._end_short(True)
            elif self.short <= 0:
                self._end_short(False)
            else:
                self._warn_short()
            return True
        for i, line in enumerate(self.PHASES):
            if self.crossed(line, f"p{i + 2}"):
                self.phase = i + 2
                if i < len(self.PHASE_LINES):
                    self.say(self.PHASE_LINES[i])
                if self.phase in self.SCENES:
                    self.scene(self.SCENES[self.phase])
                self.on_phase(self.phase)
                break                                 # one at a time: a burst past two lines gets both, in order
        if self.short is not None:
            return True
        if self.sig():
            return True
        return super().boss_turn()
