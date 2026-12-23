"""What every raid boss and leviathan shares (23 Dec 2026).

Kyle: "before fallen bluffs we look at the other T1 raids + leviathans....scale these and work these", for players in item
level 69 to 75 gear. Measured in the game's real gear every one of them died in two to seven actions a member.

THE SCALE (data/raids/scale.json, fitted by tools/fit_raids.py) is three numbers a boss, on top of its creature's own tune:
    health   how much longer it lasts
    hits     every scripted mechanic's damage: a mechanic is written as a share of a geared level 60 tank's health
             (combat/windup.set_damage), and a raid tank has four times that
    kit      its ordinary attacks
"""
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
        return int(super().set_damage(power) * trash_scale(self.RAID, "hits"))

    def start(self):
        super().start()
        if self.ELITE:
            self.effect_on(self.boss, "gz_steady", "Unshakeable", 999, kind="buff", stat_mods={"cc_immune": 1})


class RaidBoss(Patterned):
    """Level 60, raid strength, three phases. A boss's own trick goes in begin() and sig()."""
    KIT = (0.85, 0.85)
    PHASES = (0.66, 0.33)
    OPEN = ""
    #: THE SHORT PHASE (Kyle: "Gimmicks are fun in small phases ... not a whole fight like that"). A boss that has one
    #: starts it in on_phase() with start_short(): for SHORT["turns"] of its turns it does nothing itself and takes
    #: SHORT["guard"] less damage, and the party has one plain job. short_done() says when the job's finished, which
    #: ends it on the spot and leaves the boss taking SHORT["reward"] more damage for two turns; run out of turns and
    #: short_failed() is what it costs. Both can be answered with whatever anyone brought.
    SHORT = {}

    def v(self, key):
        got = super().v(key)
        if key == "kit_health":
            return (got or 1.0) * scale(self.boss.name, "health")
        if key == "kit_damage":
            return (got or 1.0) * scale(self.boss.name, "kit")
        return got

    def set_damage(self, power):
        return int(super().set_damage(power) * scale(self.boss.name, "hits"))

    def start(self):
        self.short = None
        super().start()
        if self.OPEN:
            self.say(self.OPEN)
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
                       stat_mods={"damage_taken_pct": -self.SHORT.get("guard", 0.8)})
        self.short_start()
        self._warn_short()

    def _warn_short(self):
        warn(self.engine, "raid_short", f"{self.SHORT['name']}: {self.SHORT['job']}", self.short)

    def _end_short(self, won):
        self.short = None
        self._strip(self.boss, "raid_short")
        unwarn(self.engine, "raid_short")
        if won:
            self.effect_on(self.boss, "raid_open", self.SHORT.get("open", "Wide Open"), 2,
                           stat_mods={"damage_taken_pct": self.SHORT.get("reward", 0.3)})
            self.short_won()
        else:
            self.short_failed()

    def short_start(self):
        pass

    def short_done(self):
        return False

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

    def boss_turn(self):
        if self.short is not None:
            self.short_turn()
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
                self.on_phase(self.phase)
                break                                 # one at a time: a burst past two lines gets both, in order
        if self.short is not None:
            return True
        if self.sig():
            return True
        return super().boss_turn()
