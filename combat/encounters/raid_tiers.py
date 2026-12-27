"""What the raids' bosses learn on their harder difficulties (world/raid_tiers.py, docs/raid_tiers_brief.md). Kyle, 26 Dec 2026: "Just adjust numbers, new skills and test them thoroughly".

UNTAMED and UNBOUND: every boss has one new ability (LEARNED). It asks for something that the boss's own fight doesn't, and it comes on top of the boss's turn, never instead of it.
UNBOUND: the last boss of a raid doesn't stop when it should (LAST). The first time it falls it gets up again, with some of its health back and one thing on its mind, and every turn after that is worse.

Every number is a share of a set hit, as in the raids' own scripts, and the difficulty's own factor is on top of it (data/raids/tiers.json).
"""
from combat.encounters.base import unwarn, warn
from combat.encounters.patterns import M, Patterned
from combat.encounters.raid import RaidBoss


def _vuln(name, **kw):
    return M("vuln", name, **{**dict(every=2, first=1, per=0.05, cap=5, power=1.1, spill=0.3), **kw})


def _doom(name, **kw):
    return M("doom", name, **{**dict(every=6, first=3, at="other", turns=3, power=0.6, spill=0.3, dispel="magic", school="shadow"), **kw})


def _slow(name, **kw):
    return M("slow", name, **{**dict(every=6, first=3, at="healer", power=35, turns=4, dispel="magic"), **kw})


def _steal(name, **kw):
    return M("steal", name, **{**dict(every=6, first=4, turns=2), **kw})


def _row(name, **kw):
    return M("row", name, **{**dict(every=6, first=4, turns=2, power=0.45), **kw})


def _soak(name, **kw):
    return M("soak", name, **{**dict(every=7, first=5, turns=2, power=1.4), **kw})


def _absorb(name, **kw):
    return M("absorb", name, **{**dict(every=7, first=4, fill=0.2, turns=4, burst=0.35, school="shadow"), **kw})


def _spread(name, **kw):
    return M("spread", name, **{**dict(every=5, first=2, power=0.045, dispel="magic", school="shadow"), **kw})


def _reflect(name, **kw):
    return M("reflect", name, **{**dict(every=7, first=4, turns=2, power=0.12), **kw})


def _wall(name, **kw):
    return M("wall", name, **{**dict(every=7, first=4, power=-0.4, turns=2, thorns=0.05), **kw})


def _stack(name, **kw):
    return M("stack", name, **{**dict(every=4, first=2, at="tank", cap=5, power=0.03, dispel="magic"), **kw})


LEARNED = {
    # ---------------------------------------------------------------- Gallery Zero
    "Doorwatch Colossus": _vuln("Leans on You"),
    "Overseer Sannoreth": _doom("Your Shift's Up", school="arcane"),
    "The Counterpart": _steal("Moves When You Move"),
    "The Hinge": _slow("Rust in the Joints", dispel="magic", school="arcane"),
    # ---------------------------------------------------------------- the Sunless Call
    "The Chorus of Nine": _steal("Takes the Breath Before Yours"),
    "Tidewarden Ssarath": _doom("Marked for the Edge", school="frost"),
    "The Drowning Hand": _vuln("Finger by Finger"),
    "High Tidecaller Ysandra": _absorb("Filled With the Sea", school="frost"),
    "Shadow of Tethys": _spread("Somebody Else's Sorrow", school="shadow"),
    # ---------------------------------------------------------------- the Underforge
    "Skarnvald, the Gate-Thane": _slow("Old as the Gate", school="nature"),
    "Skald-Chief Vey'thrar": _row("The Verse Nobody Sings", school="nature"),
    "The Foundry Sentinel": _doom("Stamped for Scrap", school="fire"),
    "Calyx, the Living Crucible": _vuln("Softens the Metal"),
    "Corvane the Grafted": _spread("The Graft Takes", school="arcane"),
    "Lancer Prime Kaedris": _steal("First Off the Line"),
    "Forgemaster Ilvane Ostra": _row("Sparks Off the Anvil", school="fire"),
    "Thrundvar, the Engine That Hungers": _absorb("Swallows It Whole", school="nature"),
    # ---------------------------------------------------------------- the Fallen Bluff
    "The Lift-Warden": _doom("Somebody in the Cage Knows You"),
    "The Hungering Pack": _vuln("Tastes the Best Bit"),
    "Skorrag the Tanner": _soak("Hangs You Up to Dry"),
    "Nahari, the Huntress Who Rises": _slow("Barbed and Poisoned", dispel="poison", school="nature"),
    "Oroken, the Strung Shaman": _vuln("The Chains Go Tight"),
    "The Vision-Drinker": _doom("The Bit Where You Die", school="arcane"),
    "The Mourning Mother": _absorb("Won't Put You Down"),
    "The Choir of Elders": _slow("All of Them Talking at Once", school="nature"),
    "The Ancestor-Engine": _steal("Your Name Comes Round"),
    "Neyani Gloomwalker, the Unbloomed": _soak("Every Bud at Once", school="nature"),
    "The Totem of Mouths": _spread("Passing It Along"),
    "Vorghast, the Butcher of the Bluff": _doom("Next in the Queue", school="physical"),
    "Ixaveth, Mother of Hooks": _absorb("Sewn Up Neatly"),
    "Cairne Bloodhoof, Unmade": _steal("Finishes Your Sentence"),
}

#: how much of its health it gets back, what's said as it gets up and what's said at the end, what it's called, and what each turn does to everybody: a share of a set hit, and how
#: much more every turn after
LAST = {
    "The Hinge": dict(health=0.18, name="The Door on Its Back", school="arcane", power=0.10, more=0.035,
                      up="The Hinge goes down, and the door that it's been holding up all this time comes down on top of it. Then the door moves. It gets up with the whole of it on its back.",
                      job="the door's open and there's nobody holding it: finish it"),
    "Shadow of Tethys": dict(health=0.18, name="Nobody's Crown", school="frost", power=0.10, more=0.035,
                             up="He's on his knees. He takes the crown off by himself this time, and he looks at it, and he puts it down very carefully on the sand. The whole of the sea leans in to see.",
                             job="there isn't a crown to break this time: finish him"),
    "Thrundvar, the Engine That Hungers": dict(health=0.16, name="The Heart Goes On Without It", school="nature", power=0.11, more=0.035,
                                               up="The engine stops. Everything in the Storm Heart stops. Then the heart comes up out of the wreck of it, all on its own, and it's still hungry.",
                                               job="it's eating the room: finish it"),
    "Cairne Bloodhoof, Unmade": dict(health=0.14, name="The Kettle's On", school="shadow", power=0.10, more=0.03,
                                     up="It's quiet. You've turned round to go. \"You'll stay for one,\" says Cairne, behind you, and there are four of him, and they've all got the kettle.",
                                     job="all four of him at once: finish him"),
}


class Learned(RaidBoss):
    """The boss's new ability, and the end that isn't one. It runs beside the raid's own script (RaidBoss.monster_turn gives it its go) and never touches the boss's kit."""
    PHASES, PHASE_LINES, OPEN, SHORT = (), (), "", {}

    def __init__(self, engine, monster, last=False):
        self.MECHS = [LEARNED[monster.name]] if monster.name in LEARNED else []
        self.last = LAST.get(monster.name) if last else None
        super().__init__(engine, monster)
        self.risen = 0

    def scale_kit(self):
        pass

    def start(self):
        self.short = None
        Patterned.start(self)

    def monster_turn(self, monster):
        return False

    def go(self):
        """Its share of the boss's turn: after whatever the boss's own script did with it."""
        self.turns += 1
        if self.risen:
            each = self.set_damage(self.last["power"] + self.last["more"] * (self.risen - 1))
            for a in list(self.allies()):
                self.hit(a, each, self.last["school"])
            self.risen += 1
            warn(self.engine, "raid_last", f"{self.last['name']}: worse every turn. Finish it")
        Patterned.boss_turn(self)

    def not_over(self):
        if self.last is None or self.risen or self.boss.is_alive():
            return False
        self.boss.current_health = max(1, int(self.boss.max_health * self.last["health"]))
        self.boss.is_defeated = False
        self.risen = 1
        self.say(self.last["up"])
        warn(self.engine, "raid_last", f"{self.last['name']}: {self.last['job']}")
        return True

    def end(self, victory):
        unwarn(self.engine, "raid_last")


def learned_for(engine, monster):
    from world.raid_tiers import index
    i = index(getattr(monster, "_raid_tier", "normal"))
    if i < 2 or getattr(monster, "is_summoned", False) or not (monster.name in LEARNED or monster.name in LAST):
        return None
    return Learned(engine, monster, last=i >= 3)
