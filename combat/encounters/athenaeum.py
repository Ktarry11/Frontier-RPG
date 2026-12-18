"""
The Meridian Athenaeum (18-23): the academy still keeps its hours. docs/memorable_dungeons_pilot.md.

The rule: Graduation. Every boss beaten teaches the party a lesson it keeps for the rest of the run (lost on a wipe or
when you leave). The signatures: Pens Down, falling stars, Filed Away, the assistants, the Dean's three phases, the
Specimen's feeding and split, the floor that gives, the beam that focuses, and the Seal.

Lore held: the Gnawers stay a question, and what looks up through the Downward Lens is never named.
"""
from combat.encounters import boss, rule
from combat.encounters.base import (Encounter, is_offensive, is_spell, is_taunt, is_defensive, shielded, braced,
                                    tank_of, warn, unwarn)

DUNGEON = "The Meridian Athenaeum"

#: boss -> (lesson name, stat_mods): what each one teaches
LESSONS = {
    "The Proctor": ("Composure", {"crit_chance_physical": 3, "crit_chance_spell": 3}),
    "Astronomer Venn's Echo": ("Star-Reading", {"haste": 6}),
    "The Keeper of the Index": ("Cross-Reference", {"healing_power": 25}),
    "The Masterwork": ("Craftsmanship", {"armor": 300}),
    "Dean Aurelian Vey": ("Tenure", {"all_stats_pct": 5}),
}


def _late_bell(enc, name, line):
    """A heroic soft enrage (the 17 Dec 2026 audit): a careless party could stall the Masterwork and the Dean for twice
    as long as a careful one and still win, so past `late` boss turns the boss hits harder every turn."""
    late = enc.v("late")
    if not late or enc.turns <= late:
        return
    n = min(enc.v("late_cap"), (enc.turns - late) * enc.v("late_per"))
    enc.effect_on(enc.boss, "enc_late_bell", name, 99, stat_mods={"damage_dealt_pct": n}, kind="buff")
    if enc.turns == late + 1:
        enc.say(line)
    warn(enc.engine, "late_bell", f"{name}: harder every turn (+{n}%). Finish it.")


@rule(DUNGEON)
class Graduation(Encounter):
    """Lessons live on the party object: party.athenaeum_lessons = [names]. Applied at the start of every fight in the
    Athenaeum, cleared on a wipe; a fight anywhere else clears them too (you walked out)."""

    def __init__(self, engine, monster):
        super().__init__(engine, monster)
        self.boss_here = next((e for e in engine.enemies if getattr(e, "is_boss", False)), None)

    def start(self):
        party = getattr(self.engine, "party", None)
        lessons = getattr(party, "athenaeum_lessons", None) or []
        for name in lessons:
            entry = next((v for v in LESSONS.values() if v[0] == name), None)
            if not entry:
                continue
            for a in getattr(self.engine, "allies", []):
                self.effect_on(a, f"enc_lesson_{name.lower()}", f"Lesson: {name}", 999, stat_mods=entry[1],
                               kind="buff")

    def monster_turn(self, monster):
        return False

    def end(self, victory):
        party = getattr(self.engine, "party", None)
        if party is None:
            return
        if not victory:
            if getattr(party, "athenaeum_lessons", None):
                self.say("The lessons slip away with the wipe.")
            party.athenaeum_lessons = []
            return
        if self.boss_here is not None and self.boss_here.name in LESSONS:
            name = LESSONS[self.boss_here.name][0]
            got = list(getattr(party, "athenaeum_lessons", None) or [])
            if name not in got:
                got.append(name)
                party.athenaeum_lessons = got
                self.say(f"The party learns {name}. It'll stay with them for the rest of the Athenaeum.")


def clear_lessons_outside(engine):
    """Called by any fight start: lessons don't leave the Athenaeum."""
    party = getattr(engine, "party", None)
    if party is None or not getattr(party, "athenaeum_lessons", None):
        return
    zones = {getattr(e, "spawn_zone", None) or "" for e in getattr(engine, "enemies", [])}
    if not any(z == DUNGEON or z.startswith(DUNGEON + ":") for z in zones):
        party.athenaeum_lessons = []


@boss("The Proctor")
class Proctor(Encounter):
    # normal eased when the careless party changed (17 Dec 2026): careless parties won five in twelve
    NORMAL = {"every": 4, "pen": 0.2, "time": 0.06, "kit_damage": 0.75}
    HEROIC = {"every": 3, "pen": 0.6, "time": 0.11, "kit_damage": 1.0}
    ATLAS = (
        ('Pens Down', 'Every {v:every} turns, calls pens down until its next turn: anyone who attacks takes {dmg:pen} Arcane damage from the Red Pen.', {'seen': ('Pens down',)}),
        ('Time Is Up', 'Below 30% health: deals {dmg:time} Arcane damage to every party member every turn.'),
    )

    def start(self):
        self.pens = False

    def boss_turn(self):
        if self.pens:
            self.pens = False
            unwarn(self.engine, "pens")
            self.say("Pens up. The exam continues.")
        if self.crossed(0.3, "time"):
            self.phase = 2
            self.say(f"{self.boss.name}'s hourglass flips: Time Is Up! It strikes the whole hall every turn now.")
        if self.phase == 2:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("time")), "arcane")
            warn(self.engine, "time", "Time Is Up: the hall takes damage every turn")
        if self.every(self.v("every"), 2):
            self.pens = True
            self.say(f"{self.boss.name}: \"Pens down!\" Anyone who attacks before its next turn gets the Red Pen. "
                     f"Heal, shield or buff instead.")
            warn(self.engine, "pens", "PENS DOWN: don't attack until its next turn", 1)
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if not (self.pens and ok and is_offensive(ability)):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if any(t is not None and not self.engine.is_ally(t) for t in targets):
            dealt = self.hit(actor, self.set_damage(self.v("pen")), "arcane")
            self.say(f"The Red Pen cracks across {actor.name}'s knuckles for {dealt}. Pens were down.")

    def hint(self, out):
        if self.pens:
            out["hold"] = "attack"

    def end(self, victory):
        unwarn(self.engine, "pens")
        unwarn(self.engine, "time")


@boss("Astronomer Venn's Echo")
class AstronomerVenn(Encounter):
    NORMAL = {"every": 5, "count": 1, "fuse": 3, "blast": 0.2, "hp": 0.03, "kit_damage": 0.75}
    HEROIC = {"every": 4, "count": 1, "fuse": 3, "blast": 0.45, "hp": 0.025, "kit_damage": 1.0}
    ATLAS = (
        ('Fallen Starlight', 'Every {v:every} turns, calls {v:count} star down from the dome. If it still burns {turns:fuse} later, it detonates for {dmg:blast} Fire damage on every party member.', {'seen': ('star',)}),
    )

    def boss_turn(self):
        for s in self.adds("star"):
            s._fuse -= 1
            if s._fuse <= 0:
                s.current_health = 0
                for a in self.allies():
                    self.hit(a, self.set_damage(self.v("blast")), "fire")
                self.say("A fallen star detonates across the dome!")
        stars = self.adds("star")
        if stars:
            warn(self.engine, "stars", f"Fallen stars: {len(stars)} burning, kill them before they blow",
                 min(s._fuse for s in stars))
        else:
            unwarn(self.engine, "stars")
        if self.every(self.v("every"), 2):
            made = self.summon("Fallen Starlight", self.v("count"), role="star", hp=self.v("hp"), damage=0.3)
            for s in made:
                s._fuse = self.v("fuse")
            if made:
                self.say(f"{self.boss.name} calls {'stars' if len(made) > 1 else 'a star'} down from the dome! "
                         f"Kill {'them' if len(made) > 1 else 'it'} within {self.v('fuse')} turns or it detonates on "
                         f"everyone.")
                return True
        return False

    def hint(self, out):
        out["focus"] += sorted(self.adds("star"), key=lambda s: s._fuse)

    def end(self, victory):
        unwarn(self.engine, "stars")


@boss("The Keeper of the Index")
class KeeperOfTheIndex(Encounter):
    NORMAL = {"every": 6, "turns": 2, "books": 1, "overdue": 0.5}
    HEROIC = {"every": 4, "turns": 2, "books": 4, "overdue": 4.2}
    ATLAS = (
        ('Filed Away', 'Every {v:every} turns, files a party member other than the tank into the Index for {turns:turns}, and {v:books} Loose Bookswarm come off the shelves.', {'seen': ('files',)}),
        ('Overdue', "A 2-turn cast while they're filed. If it lands, they take {dmg:overdue} Arcane damage when they're shelved."),
    )

    def start(self):
        self.overdue_on = None

    def boss_turn(self):
        held = self.gathered()
        if held:
            self.overdue_on = held.get("who")
            self.say(f"Overdue: the Keeper stamps {self.overdue_on.name}'s card. It'll be waiting for them when they're "
                     f"shelved.")
            return True
        if self.every(self.v("every"), 3) and not self.removed:
            tank = tank_of(self.engine)
            target = self.pick(exclude=(tank,) if tank else ())
            if target:
                self.remove(target, self.v("turns"), "Filed Away", "enc_filed", on_return=self._shelved)
                self.summon("Loose Bookswarm", self.v("books"), role="books", hp=0.03, damage=0.5)
                warn(self.engine, "filed", f"{target.name} is Filed Away: interrupt Overdue", self.v("turns"), target)
                self.say(f"{self.boss.name} files {target.name} away into the Index! They're gone for "
                         f"{self.v('turns')} turns, and the books come Off the Shelves.")
                self.gather("Overdue", window=2, who=target)
                return True
        return False

    def _shelved(self, ally):
        unwarn(self.engine, "filed")
        self.say(f"{ally.name} is shelved back out of the Index.")
        if self.overdue_on is ally and ally.is_alive():
            dealt = self.hit(ally, self.set_damage(self.v("overdue")), "arcane")
            self.say(f"The Overdue notice lands on {ally.name} for {dealt}.")
        self.overdue_on = None

    def hint(self, out):
        out["focus"] += self.adds("books")
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("The Masterwork")
class Masterwork(Encounter):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"every": 6, "heal": 0.015, "armour": 0.25, "fury": 25, "hp": 0.07, "kit_health": 0.86}
    HEROIC = {"every": 5, "heal": 0.04, "armour": 0.45, "fury": 60, "hp": 0.08, "late": 12, "late_per": 25, "late_cap": 250}
    ATLAS = (
        ('Assistants', 'Every {v:every} turns, builds an assistant, in turn: a Welder that repairs it for {hp:heal} every turn, a Calibrator that makes it deal {pctp:fury} more damage, and a Riveter that makes it take {pct:armour} less damage. Up to three at once.', {'seen': ('builds an assistant',)}),
        ('Past Tolerance', 'After {v:late} boss turns, deals {pctp:late_per} more damage for every boss turn after that.', {'when': 'late', 'seen': ('Past Tolerance',)}),
    )
    BUILDS = (("welder", "Artifice Apprentice", "a Welder: it repairs the Masterwork every turn"),
              ("calibrator", "Waking Rune Golem", "a Calibrator: it makes the Masterwork hit harder"),
              ("riveter", "Spark-Arm Prototype", "a Riveter: it armours the Masterwork"))

    def start(self):
        self.built = 0

    def boss_turn(self):
        _late_bell(self, "Past Tolerance", f"{self.boss.name}'s seams glow white. It's running past tolerance.")
        if self.every(self.v("every"), 2) and len(self.adds()) < 3:
            role, creature, what = self.BUILDS[self.built % 3]
            self.built += 1
            self.summon(creature, 1, role=role, hp=self.v("hp"), damage=0.4)
            self.say(f"{self.boss.name} builds an assistant, {what}.")
            return True
        return False

    def tick(self, actor):
        if not self.boss.is_alive():
            return
        mods = {}
        if self.adds("riveter"):
            mods["damage_taken_pct"] = -self.v("armour")
        if self.adds("calibrator"):
            mods["damage_dealt_pct"] = self.v("fury")
        if mods:
            self.effect_on(self.boss, "enc_tools", "Assistants' Tools", 99, stat_mods=mods, kind="buff")
        elif self.effect(self.boss, "enc_tools"):
            self._strip(self.boss, "enc_tools")
        if actor is self.boss:
            for _w in self.adds("welder"):
                self.boss.heal(int(self.boss.max_health * self.v("heal")))
        tools = [r for r in ("welder", "calibrator", "riveter") if self.adds(r)]
        if tools:
            warn(self.engine, "tools", "Assistants: " + ", ".join(tools))
        else:
            unwarn(self.engine, "tools")

    def hint(self, out):
        out["focus"] += self.adds("welder") + self.adds("calibrator") + self.adds("riveter")


@boss("Dean Aurelian Vey")
class DeanVey(Encounter):
    NORMAL = {"tongue": 5, "tongue_dmg": 0.1, "fellow_cut": 0.15, "fellow_hp": 0.06, "dismiss": 4, "turns": 2,
              "kit_damage": 0.75}
    HEROIC = {"tongue": 4, "tongue_dmg": 0.25, "fellow_cut": 0.22, "fellow_hp": 0.05, "dismiss": 4, "turns": 2, "kit_damage": 0.85,
              "late": 14, "late_per": 15, "late_cap": 200}
    ATLAS = (
        ('Hold Your Tongue', 'Above 60% health, every {v:tongue} turns: deals {dmg:tongue_dmg} Shadow damage to every caster and silences them for 1 turn.', {'seen': ('Hold your tongue',)}),
        ('The Fellows Stayed', "At 60% health, three Fellow's Revenants rise. Each one alive reduces the damage {boss} takes by {pct:fellow_cut}."),
        ('Dismissed', 'Below 25% health, every {v:dismiss} turns: throws a party member out of the court for {turns:turns}.', {'seen': ('dismissed',)}),
        ('The Hour Is Late', 'After {v:late} boss turns, deals {pctp:late_per} more damage for every boss turn after that.', {'when': 'late', 'seen': ('The Hour Is Late',)}),
    )

    def start(self):
        self.say(f"{self.boss.name} raises a hand. \"Sit down. All of you.\"")

    def boss_turn(self):
        _late_bell(self, "The Hour Is Late", f"\"The hour is late,\" {self.boss.name} says, and something in the court "
                                             f"goes cold.")
        if self.crossed(0.6, "fellows"):
            self.phase = 2
            self.summon("Fellow's Revenant", 3, role="fellow", hp=self.v("fellow_hp"), damage=0.5)
            self.say(f"\"The Fellows Stayed.\" Three of {self.boss.name}'s fellows rise. Each one shields him while it "
                     f"stands.")
            return True
        if self.crossed(0.25, "dismissed"):
            self.phase = 3
            self.dismissed_at = self.turns
            self.say(f"\"Dismissed, all of you.\" {self.boss.name} starts throwing the party out of his court.")
        if self.phase == 1 and self.every(self.v("tongue"), 2):
            names = []
            for a in self.allies():
                if getattr(a, "mana", 0):
                    self.effect_on(a, "enc_tongue", "Hold Your Tongue", 1, stat_mods={"silenced": 1})
                    self.hit(a, self.set_damage(self.v("tongue_dmg")), "shadow")
                    names.append(a.name)
            if names:
                self.say(f"\"Hold your tongue.\" {', '.join(names)} are silenced for a turn.")
            return True
        if self.phase == 3 and (self.turns - self.dismissed_at) % self.v("dismiss") == 1 and not self.removed:
            target = self.pick()
            if target:
                self.remove(target, self.v("turns"), "Dismissed", "enc_dismissed",
                            on_return=lambda a: (self.say(f"{a.name} pushes back into the court."),
                                                 unwarn(self.engine, "dismissed")))
                warn(self.engine, "dismissed", f"{target.name} is Dismissed", self.v("turns"), target)
                self.say(f"\"You are dismissed.\" {target.name} is thrown out of the court for {self.v('turns')} turns.")
                return True
        return False

    def tick(self, actor):
        if not self.boss.is_alive():
            return
        n = len(self.adds("fellow"))
        if n:
            self.effect_on(self.boss, "enc_fellows", "The Fellows Stayed", 99,
                           stat_mods={"damage_taken_pct": -min(0.75, n * self.v("fellow_cut"))}, kind="buff")
            warn(self.engine, "fellows", f"{n} fellow{'s' if n > 1 else ''} shielding the Dean")
        elif self.effect(self.boss, "enc_fellows"):
            self._strip(self.boss, "enc_fellows")
            unwarn(self.engine, "fellows")

    def hint(self, out):
        out["focus"] += self.adds("fellow")


@boss("The Founding Specimen")
class FoundingSpecimen(Encounter):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"cases": 5, "feed": 0.12, "hp": 0.03, "kit_health": 0.82}
    HEROIC = {"cases": 4, "feed": 0.2, "hp": 0.03, "late": 7, "late_per": 40, "late_cap": 300}
    ATLAS = (
        ('Burst Cases', 'Every {v:cases} turns, two Sealed Specimens crawl out of the broken glass.'),
        ('Feed on the Cases', 'A 2-turn cast. Eats every Sealed Specimen left and heals {hp:feed} for each one.', {'seen': ('feeds on', 'reaches for its cases')}),
        ('Divided', 'At 25% health, tears itself in two. Both halves have to die, and each deals 35% less damage.', {'seen': ('tears itself in two',)}),
        ('Grows Restless', 'After {v:late} boss turns, deals {pctp:late_per} more damage for every boss turn after that.', {'when': 'late', 'seen': ('Grows Restless',)}),
    )

    def boss_turn(self):
        _late_bell(self, "Grows Restless", f"{self.boss.name} strains against the bench, and the straps start to give.")
        held = self.gathered()
        if held:
            food = self.adds("food")
            for f in food:
                f.current_health = 0
            if food:
                amt = int(self.boss.max_health * self.v("feed") * len(food))
                self.boss.heal(amt)
                self.say(f"{self.boss.name} feeds on {len(food)} of its cases and heals {amt}!")
            else:
                self.say(f"{self.boss.name} reaches for its cases and finds nothing left to eat.")
            unwarn(self.engine, "feed")
            return True
        if self.crossed(0.25, "divide"):
            self.summon("Sealed Specimen", 1, role="half", hp=0.2, damage=0.8)
            self.effect_on(self.boss, "enc_divided", "Divided", 99, stat_mods={"damage_dealt_pct": -35}, kind="buff")
            self.say(f"{self.boss.name} tears itself in two! Both halves have to die.")
            return True
        if self.every(self.v("cases"), 2):
            self.summon("Sealed Specimen", 2, role="food", hp=self.v("hp"), damage=0.4)
            self.say("Burst Cases! Two lesser specimens crawl out of the broken glass.")
            return True
        if self.adds("food") and not self.casting() and self.every(self.v("cases"), 4):
            self.gather("Feed on the Cases", window=2)
            warn(self.engine, "feed", "Feed on the Cases: interrupt it, or kill the specimens", 2, self.boss)
            return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("food")
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("The Breach-Queen")
class BreachQueen(Encounter):
    NORMAL = {"every": 5, "late": 4, "turns": 3, "under": 0.04, "free": 0.05}
    HEROIC = {"every": 3, "late": 3, "turns": 3, "under": 0.35, "free": 0.2}
    ATLAS = (
        ('Dragged Under', 'Every {v:every} turns, the floor gives under a party member other than the tank: out of the fight for {turns:turns} or until {boss} takes {hp:free} damage, taking {dmg:under} Physical damage every turn. Two Breach Gnawers climb out of the hole.'),
        ('The Floor Goes', 'Below 25% health, drags someone under every {v:late} turns.'),
    )

    def boss_turn(self):
        if self.crossed(0.25, "floorgoes"):
            self.phase = 2
            self.say("The Floor Goes: the whole breach is giving way now.")
        n = self.v("late") if self.phase == 2 else self.v("every")
        if self.every(n, 2) and not self.removed:
            tank = tank_of(self.engine)
            target = self.pick(exclude=(tank,) if tank else ())
            if target:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(target, self.v("turns"), "Dragged Under", "enc_under",
                            dot=self.set_damage(self.v("under")), free_damage=need,
                            freed=f"The Breach-Queen shrieks and lets {target.name} go!",
                            on_return=lambda a: unwarn(self.engine, "under"))
                self.summon("Breach Gnawer", 2, role="brood", hp=0.03, damage=0.5)
                warn(self.engine, "under", f"{target.name} Dragged Under: deal {need} to the Queen", self.v("turns"),
                     target)
                self.say(f"The floor gives under {target.name} and they're Dragged Under! Hurt the Breach-Queen "
                         f"({need}) to make her let go. Her brood climb out of the hole.")
                return True
        return False


@boss("The Downward Lens")
class DownwardLens(Encounter):
    NORMAL = {"base": 0.1, "grow": 1.3, "look": 0.1, "look_every": 4}
    HEROIC = {"base": 0.22, "grow": 1.8, "look": 0.25, "look_every": 3}
    ATLAS = (
        ('Held in Focus', 'The beam fixes on a party member other than the tank and burns them every turn: {dmg:base} Arcane damage, multiplied by {v:grow} each turn it stays on them.', {'seen': ('beam swings',)}),
        ('Something Looks Back Up', 'Below 25% health, every {v:look_every} turns: deals {dmg:look} Shadow damage to every party member.'),
    )

    def start(self):
        self.target, self.stacks = None, 0
        self._focus()

    def _focus(self, who=None):
        tank = tank_of(self.engine)
        self.target = who or self.pick(exclude=(tank,) if tank else ())
        self.stacks = 0
        if self.target:
            self.say(f"The beam swings and fixes on {self.target.name}. It burns hotter every turn it stays. A taunt, "
                     f"a shield or a defensive cooldown breaks the focus.")
            warn(self.engine, "focus", f"Held in Focus: {self.target.name}", None, self.target)

    def boss_turn(self):
        if self.target is None or not self.target.is_alive():
            self._focus()
        if self.target is not None:
            if shielded(self.target) or braced(self.target):
                self.say(f"The beam breaks against {self.target.name}'s guard and loses its focus.")
                self._focus()
            if self.target is not None:
                dmg = self.set_damage(self.v("base") * (self.v("grow") ** self.stacks))
                dealt = self.hit(self.target, dmg, "arcane")
                self.stacks += 1
                warn(self.engine, "focus", f"Held in Focus: {self.target.name} (x{self.stacks})", None, self.target)
                self.say(f"The Downward Lens burns {self.target.name} for {dealt}.")
        if self.crossed(0.25, "looks"):
            self.phase = 2
            self.say("Something Looks Back Up through the glass.")
        if self.phase == 2 and self.turns % self.v("look_every") == 0:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("look")), "shadow")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and is_taunt(ability) and (target is self.boss or (isinstance(target, (list, tuple))
                                                                and self.boss in target)):
            self.say(f"{actor.name} draws the beam onto themselves.")
            self._focus(actor)
        elif ok and actor is self.target and is_defensive(ability):
            self.say(f"{actor.name} turns the beam aside.")
            self._focus()

    def hint(self, out):
        if self.target is not None and self.stacks >= 2:
            out["defend"].append(self.target)

    def end(self, victory):
        unwarn(self.engine, "focus")


@boss("Archmagister Solenne")
class ArchmagisterSolenne(Encounter):
    # eased on normal (the 17 Dec 2026 audit): careless parties lost every fight and careful ones a third of them
    NORMAL = {"crush_at": 6, "crush": 0.35, "warden_cut": 0.25, "warden_hp": 0.08, "fall": 0.015, "kit_health": 0.85,
              "kit_damage": 0.85}
    HEROIC = {"crush_at": 6, "crush": 1.1, "warden_cut": 0.25, "warden_hp": 0.1, "fall": 0.06, "kit_health": 1.0,
              "kit_damage": 1.0}
    ATLAS = (
        ("The Founders' Seal", 'Magic. Lays the Seal on a party member. It grows heavier every turn, and at weight {v:crush_at} it crushes them for {dmg:crush} Arcane damage and moves on.'),
        ('Wardens, Hold', "At 60% health, two Founder's Wardens take their places at her side. Each one alive reduces the damage {boss} takes by {pct:warden_cut}.", {'seen': ('Wardens, hold',)}),
        ('She Lets Go', 'At 25% health, the Seal breaks. From then on its weight falls on every party member every turn: Arcane damage, {dmg:fall} more each turn than the last.', {'seen': ('Lets Go',)}),
    )

    def start(self):
        self.carrier, self.weight, self.fall = None, 0, 0
        self._lay()

    def _lay(self, who=None):
        self.carrier = who or self.pick()
        self.weight = 1
        if self.carrier:
            self.effect_on(self.carrier, "enc_seal", "The Founders' Seal", 99, dispel="magic")
            self.say(f"{self.boss.name} lays the Founders' Seal on {self.carrier.name}. It grows heavier every turn; "
                     f"a magic dispel passes it to whoever's healthiest.")
            warn(self.engine, "seal", f"The Seal on {self.carrier.name}: weight 1/{self.v('crush_at')}", None,
                 self.carrier)

    def boss_turn(self):
        if self.crossed(0.6, "wardens"):
            self.phase = 2
            self.summon("Founder's Warden", 2, role="warden", hp=self.v("warden_hp"), damage=0.5)
            self.say("\"Wardens, hold.\" Two Founder's Wardens take their places at her side.")
            return True
        if self.crossed(0.25, "letgo"):
            self.phase = 3
            if self.carrier is not None:
                self._strip(self.carrier, "enc_seal")
            self.carrier = None
            unwarn(self.engine, "seal")
            self.say(f"{self.boss.name} Lets Go. The Seal breaks, and its weight falls on everyone at once.")
        if self.phase == 3:
            self.fall += 1
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("fall") * self.fall), "arcane")
            warn(self.engine, "fall", f"The Seal's weight on everyone, rising ({self.fall})")
            return False
        if self.carrier is not None:
            if not self.carrier.is_alive():
                self._lay()
            elif self.effect(self.carrier, "enc_seal") is None:
                others = [a for a in self.allies() if a is not self.carrier]
                nxt = max(others, key=lambda a: a.current_health / max(1, a.health)) if others else None
                self.say(f"The Seal lifts from {self.carrier.name}.")
                if nxt:
                    self._lay(nxt)
            else:
                self.weight += 1
                if self.weight >= self.v("crush_at"):
                    dealt = self.hit(self.carrier, self.set_damage(self.v("crush")), "arcane")
                    self.say(f"The Seal crushes {self.carrier.name} for {dealt}!")
                    self._strip(self.carrier, "enc_seal")
                    self._lay(self.pick(exclude=(self.carrier,)))
                else:
                    warn(self.engine, "seal", f"The Seal on {self.carrier.name}: weight {self.weight}/"
                                              f"{self.v('crush_at')}", None, self.carrier)
        return False

    def tick(self, actor):
        if not self.boss.is_alive():
            return
        n = len(self.adds("warden"))
        if n:
            self.effect_on(self.boss, "enc_wardens", "Wardens, Hold", 99,
                           stat_mods={"damage_taken_pct": -min(0.8, n * self.v("warden_cut"))}, kind="buff")
        elif self.effect(self.boss, "enc_wardens"):
            self._strip(self.boss, "enc_wardens")

    def hint(self, out):
        out["focus"] += self.adds("warden")
        if self.carrier is not None and self.weight >= self.v("crush_at") - 2:
            out["dispel"].append((self.carrier, "magic"))

    def end(self, victory):
        for k in ("seal", "fall"):
            unwarn(self.engine, k)
