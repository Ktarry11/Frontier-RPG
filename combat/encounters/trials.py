"""THE CLASS WEAPONS' LAST FIGHTS (world/class_weapons.py): a party's fights, each about what the class is for. Kyle, 29 Dec 2026: "They're party quests, through and
through... have a true story. Even at the end."

Each is the rule of one scripted quest fight ("trial" in data/quests/quest_fights.json), and anybody in the party can do what it asks:

    Vigil    somebody's in the bed, and they're coming for him. Keep him alive, and don't let the last one finish his breath.
    Gate     hold a gate with five bars. Turn the ones that run past you. Then the one who sold it comes.
    Hunt     it's a long way off, and it mustn't reach you. Anything that slows it or stuns it buys ground, whoever does it.

The row of marks under the enemies says how it stands (Encounter.track). tools/sim_trials.py measures them. A new class's fight is a new Trial here, or one of these with
other words ("trial_words").
"""
from combat.encounters.base import Encounter


def _fight():
    from world.quest_fights import fights, runner
    return fights().get(runner().fight_id) or {}


def guest_for(fight, party):
    """Somebody who's in the fight and isn't in your party: the one in the bed. They've about as much health as the average of you."""
    g = fight.get("guest")
    if not g:
        return None
    from entities.character import Character
    from entities.item import Item
    c = Character(g["name"], g.get("class", "Warrior"), 60)
    c._trial_guest, c.row, c.gender = True, "back", g.get("gender", "male")
    want = int(sum(m.health for m in party.members) / max(1, len(party.members)) * float(g.get("health", 1.0)))
    bare = c.health
    for _ in range(4):                             # health comes out of what they're wearing, the same as everybody's
        short = want - c.health
        if short <= 0:
            break
        had = c.equipment.get_equipped("chest")
        old = had.primary_stats["stamina"] if had else 0
        each = (c.health - bare) / old if old else 20.0                  # what a point of stamina's worth to them
        sta = old + max(1, int(short / max(1.0, each)))
        c.equipment.slots["chest"] = Item(item_id="trial_blanket", name="Blanket", slot="chest", item_level=1, rarity="common", primary_stats={"stamina": sta}, required_level=1)
        c._recalculate_derived_stats()
    c.current_health = int(c.health * float(g.get("starts", 1.0)))
    return c


class Trial(Encounter):
    def __init__(self, engine, monster):
        super().__init__(engine, monster)
        self.f = _fight()
        self.words = dict(self.f.get("trial_words") or {})
        self.gone, self.rounds, self.done = 0, 0, False

    def w(self, key, default=""):
        return self.words.get(key, default)

    def party(self):
        return [m for m in self.engine.party.members if not getattr(m, "_trial_guest", False) and m.is_alive()]

    def monster_turn(self, monster):                 # every enemy's turn, and not only the boss's
        if self.done:
            return False
        if monster is self.boss:
            self.turns += 1
        return bool(self.foe_turn(monster))

    def foe_turn(self, monster):
        return False

    def after_turn(self, actor):
        super().after_turn(actor)
        if self.done or actor not in self.engine.party.members or getattr(actor, "_trial_guest", False):
            return
        self.gone += 1
        if self.gone >= max(1, len(self.party())):       # everybody's had a turn: that's a round
            self.gone = 0
            self.rounds += 1
            self.round()

    def round(self):
        """After everybody in the party's had a turn."""

    def size(self, m, boss=False):
        """The same tuning that the fight's own enemies got (world/quest_fights.py)."""
        from world.difficulty import apply_health
        for what, by in (self.f.get("tune") or {}).items():
            setattr(m, f"_fight_{what}", float(by))
        m.location_type = "open"
        apply_health(m)

    def bring(self, name, boss=False):
        from entities.monster import Monster
        cm = getattr(Monster, "_creature_manager", None)
        if cm is None:
            from world.creature_manager import CreatureManager
            cm = Monster._creature_manager = CreatureManager()
        m = cm.spawn_creature(name, level=None if boss else self.f.get("level", 60), zone_name=self.f.get("zone"))
        self.size(m)
        self.engine.summon_enemies(self.boss, [m])
        if boss:
            self.boss = m
            self.turns = 0
        return m

    def win(self):
        if not self.done:
            self.done = True
            self.track()
            for e in self.engine.enemies:
                e.current_health = 0

    def lose(self, text):
        if self.done:
            return
        self.done = True
        self.track()
        self.say(text)
        self.engine.is_active, self.engine.victory = False, False
        self.engine.party.restore_after_combat()


class Vigil(Trial):
    """THE LONG NIGHT. He fades a little every round, and what comes goes for him unless a tank gives it a reason not to. In the last hour the one that they serve is at the
    foot of the bed, drawing the Last Breath out of him: any stun, silence or kick stops it."""
    HOURS = ("Dusk", "Midnight", "Two", "Four", "Morning")
    ROUNDS = 3                                   # to the hour
    FADE = .04                                   # of his health, a round
    BREATH_EVERY, BREATH, BREATH_HEALS = 4, .4, .06
    ATLAS_NAMES = ("The Last Breath",)

    def start(self):
        self.him = next(m for m in self.engine.party.members if getattr(m, "_trial_guest", False))
        self.effect_on(self.him, "trial_asleep", self.w("asleep", "Asleep"), 999, is_stun=True, kind="buff")
        self.hour, self.last = 0, False
        self._row()
        for e in self.engine.enemies:
            self.fixate(e, self.him)

    def _row(self):
        self.track(self.w("title", "The Long Night"), self.HOURS, self.hour)

    def round(self):
        self.him.current_health = max(0, self.him.current_health - int(self.him.health * self.FADE))
        if self.him.current_health <= 0:
            return self.lose(self.w("lost"))
        if not self.last and self.rounds % self.ROUNDS == 0:
            self._next()

    def _next(self):
        self.hour += 1
        lines, comes = self.w("hours", ()), self.f.get("comes") or []
        if self.hour - 1 < len(lines):
            self.say(lines[self.hour - 1])
        if self.hour - 1 < len(comes):
            for n in comes[self.hour - 1]:
                self.fixate(self.bring(n), self.him)
        else:
            self.last = True
            self.bring(self.f["boss"], boss=True)
            self.say(self.w("boss_says"))
        self._row()

    def foe_turn(self, monster):
        if not self.last or monster is not self.boss:
            return False
        if self.gathered():
            self.say(self.w("drawn"))
            self.him.current_health = max(0, self.him.current_health - int(self.him.health * self.BREATH))
            self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * self.BREATH_HEALS))
            self.holding = False
            if self.him.current_health <= 0:
                self.lose(self.w("lost"))
            return True
        if getattr(self, "holding", False) and not self.casting():
            self.holding = False
            self.say(self.w("stopped"))
        if self.every(self.BREATH_EVERY, 2) and not self.casting():
            self.holding = True
            self.gather(self.w("breath", "The Last Breath"), window=2)
            return True
        return False

    def tick(self, actor):
        if self.done:
            return
        if not self.him.is_alive():
            self.lose(self.w("lost"))
        elif self.last and not self.boss.is_alive():
            self.win()

    def not_over(self):
        if self.done or self.last:
            return False
        self._next()                                # nobody's left, so the next hour comes on
        return True


class Gate(Trial):
    """THE GATE. Eight rounds until morning, and there are always more of them. Every other round one of them runs past you: a good hard hit or a stun turns it back, or
    it takes a bar off. The dead champions come one at a time, and at first light the one that they follow. When he's half beaten he goes for the gate himself."""
    DAWN, BARS, RUNS, ROOM = 9, 5, 2, 3
    CHAMPIONS = (2, 4, 6)
    TURNS_AT = .2                                # of its health, before it turns round
    SHOVE_EVERY, SHOVE_NEEDS, SHOVE_BARS = 5, .09, 2
    HELP = 12                                    # percent more damage, with Karghul next to you

    def start(self):
        self.bars, self.runner, self.legs, self.next_in, self.last, self.shove = self.BARS, None, 0, 0, False, None
        self.next_champion = 0
        self._row()

    def _row(self):
        left = self.DAWN - self.rounds
        self.track(self.w("title", "The gate") if self.last else f"{left} round{'s' if left != 1 else ''} {self.w('until', 'until morning')}", [f"Bar {i + 1}" for i in range(self.BARS)], at=max(0, self.bars - 1),
                   bad=range(self.bars, self.BARS))

    def round(self):
        if not self.last:
            if self.rounds >= self.DAWN:
                self._dawn()
            else:
                if self.rounds in self.CHAMPIONS:
                    self._champion()
                elif self.rounds % 2:
                    self._more()
                if self.runner is None and self.rounds % self.RUNS == 0:
                    self._run()
        self._row()

    def _more(self):
        up = [e for e in self.engine.enemies if e.is_alive()]
        pool = self.f["comes"]
        while len(up) < self.ROOM:
            up.append(self.bring(pool[self.next_in % len(pool)]))
            self.next_in += 1

    def _champion(self):
        i, self.next_champion = self.next_champion, self.next_champion + 1
        if i < len(self.f["champions"]):
            self.say(self.w("champion")[i])
            self.bring(self.f["champions"][i])

    def _run(self):
        up = [e for e in self.engine.enemies if e.is_alive() and e.name not in self.f["champions"]]
        if up:
            self.runner, self.legs = max(up, key=lambda e: e.current_health), 1
            self.at = self.runner.current_health - int(self.runner.max_health * self.TURNS_AT)
            self.effect_on(self.runner, "trial_runs", self.w("runs"), 4)
            self.say(self.w("runner").replace("{who}", self.runner.name))

    def _dawn(self):
        self.last = True
        for e in self.engine.enemies:
            if e.is_alive() and e.name not in self.f["champions"]:
                e.current_health = 0
        self.runner = None
        self.say(self.w("dawn"))
        self.bring(self.f["boss"], boss=True)
        self.say(self.w("karghul"))
        for m in self.party():
            self.effect_on(m, "trial_karghul", self.f.get("help", "Karghul Stands With You"), 99, stat_mods={"damage_dealt_pct": self.HELP}, kind="buff")

    def _bar(self, n=1):
        self.bars -= n
        self.say(self.w("bar"))
        if self.bars <= 0:
            self.lose(self.w("lost"))
        else:
            self._row()

    def tick(self, actor):
        if self.done:
            return
        r = self.runner
        if r is not None and (not r.is_alive() or r.current_health <= self.at or getattr(r, "is_stunned", False)):
            self._strip(r, "trial_runs")
            if r.is_alive():
                self.say(self.w("turned"))
            self.runner = None
        if self.shove is not None and self.boss.current_health <= self.shove[1]:
            self.shove = None
            self.say(self.w("faced"))
        if self.last and not self.boss.is_alive():
            self.win()

    def foe_turn(self, monster):
        if monster is self.runner:
            if self.legs > 0:
                self.legs -= 1
                return True
            self._strip(monster, "trial_runs")
            self.runner = None
            self._bar()
            return True
        if not self.last or monster is not self.boss:
            return False
        if self.shove is not None:
            self.shove = (self.shove[0] - 1, self.shove[1])
            if self.shove[0] <= 0:
                self.shove = None
                self._bar(self.SHOVE_BARS)
            return True
        if self.hp() <= .6 and self.turns >= getattr(self, "shove_at", 0):
            self.shove_at = self.turns + self.SHOVE_EVERY
            self.shove = (2, self.boss.current_health - int(self.boss.max_health * self.SHOVE_NEEDS))
            self.say(self.w("breaks"))
            return True
        return False

    def not_over(self):
        if self.done or self.last:
            return False
        self._more()
        return True


class Hunt(Trial):
    """THE THOUSAND-HIDE. It comes a length nearer on each of its turns, and when it gets to you it goes through the whole party. A slow or a short stun from anybody costs it a
    length, and a long stun costs it two. Twice, as it comes apart, a beast tears loose."""
    FAR, CLEAR, MOST = 4, 2, 5
    BITE = 1.8
    ALSO = {"hunter_disengage": 1, "hunter_silencing_shot": 1}
    TEARS = (.66, .33)

    def start(self):
        self.gap, self.told, self.torn = self.FAR, 0, 0
        self.boss._interruptible = True               # a boss shrugs a stun off, but this one's only sewn together
        self._row()

    def _row(self):
        self.track(self.w("title"), [str(i) for i in range(self.MOST, 0, -1)] + [self.w("here", "On you")], at=self.MOST - self.gap)

    def held_by(self, ability):
        """How many lengths this costs it."""
        aid = getattr(ability, "ability_id", "")
        if getattr(ability, "is_stun", False):
            return 2 if (getattr(ability, "duration", 1) or 1) >= 2 else 1
        if (getattr(ability, "stat_mods", None) or {}).get("haste", 0) < 0:
            return 1
        return self.ALSO.get(aid, 0)

    def on_ability(self, actor, ability, target, ok):
        if self.done or not ok or actor in self.engine.enemies or (target is not self.boss and getattr(ability, "ability_id", "") not in self.ALSO):
            return
        n = self.held_by(ability)
        if n:
            for fx in list(getattr(self.boss, "active_effects", None) or []):      # it's paid in ground, and not in turns as well
                if getattr(fx, "is_stun", False):
                    self._strip(self.boss, fx.effect_id)
            self.gap = min(self.MOST, self.gap + n)
            self.say(self.w("held").replace("{n}", "a length" if n == 1 else "two lengths"))
            self._row()

    def foe_turn(self, monster):
        if monster is not self.boss:
            return False
        self.boss._interruptible = True
        self.gap -= 1
        if self.gap > 0:
            self._row()
            return self.turns % 2 == 0                # every other turn it throws something at you as it comes
        self.say(self.w("bite"))
        self.hit_all(self.BITE)
        self.gap = self.CLEAR
        self._row()
        return True

    def tick(self, actor):
        if self.done or not self.boss.is_alive():
            return
        while self.torn < len(self.TEARS) and self.hp() <= self.TEARS[self.torn]:
            i, self.torn = self.torn, self.torn + 1
            self.say(self.w("torn")[i])
            self.bring(self.f["torn"][i])
            if i < len(self.w("lines", ())):
                self.say(self.w("lines")[i])


TRIALS = {"vigil": Vigil, "gate": Gate, "hunt": Hunt}


# ------------------------------------------------------------------------------------------------ the second batch of rules (29 Dec 2026)
class BossTrial(Trial):
    """One boss from the start, and a rule about how you hurt it. rule: the numbers a fight changes ("rule" in quest_fights.json)."""
    RULE = {}

    def start(self):
        self.k = {**self.RULE, **(self.f.get("rule") or {})}
        self.begin()

    def begin(self):
        pass

    def add(self, name, role):
        m = self.bring(name)
        m._trial_role = role
        return m

    def mine(self, role):
        return [e for e in self.engine.enemies if e.is_alive() and getattr(e, "_trial_role", None) == role]

    def guard(self, percent, name):
        """How much damage gets through to the boss: a percent, less or more than usual. 0 takes it off."""
        if percent:
            self.effect_on(self.boss, "trial_guard", name, 99, stat_mods={"damage_taken_pct": percent / 100}, kind="buff" if percent < 0 else "debuff")
        else:
            self._strip(self.boss, "trial_guard")

    def rage(self, percent, name):
        self.effect_on(self.boss, "trial_rage", name, 99, stat_mods={"damage_dealt_pct": percent}, kind="buff")

    def focus(self):
        """Who a careful party would be hitting (tools/sim_trials.py)."""
        return None

    def tick(self, actor):
        if not self.done and not self.boss.is_alive() and not self.still():
            self.win()

    def still(self):
        return False


class Elements(BossTrial):
    """It wears one element at a time, and each comes with something of its own that you can kill. Kill that, and the boss is laid open until the next."""
    RULE = {"every": 4, "open": 35, "fire": .16, "mend": .035, "shell": 45, "gale": 30}

    def begin(self):
        self.i, self.next_at, self.open_ = -1, 0, False
        self._turn()

    def _turn(self):
        steps = self.f["elements"]                       # [[what it's called, the creature, fire|water|earth|air], ...]
        for e in self.mine("echo"):
            e.current_health = 0
        self.i = (self.i + 1) % len(steps)
        name, foe, kind = steps[self.i]
        self.kind, self.open_, self.next_at = kind, False, self.rounds + self.k["every"]
        self.guard(-self.k["shell"] if kind == "earth" else 0, name)
        self.rage(self.k["gale"] if kind == "air" else 0, name)
        self.track(self.w("title"), [s[0] for s in steps], at=self.i)
        self.say(self.w("turns")[self.i % len(self.w("turns"))])
        self.add(foe, "echo")

    def round(self):
        if self.open_ or not self.boss.is_alive():
            pass
        elif self.kind == "fire":
            self.hit_all(self.k["fire"], "fire")
        elif self.kind == "water":
            self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * self.k["mend"]))
        if self.rounds >= self.next_at:
            self._turn()

    def tick(self, actor):
        if not self.done and not self.open_ and self.boss.is_alive() and not self.mine("echo"):
            self.open_ = True
            self.next_at = min(self.next_at, self.rounds + 2)
            self.rage(0, "")
            self._strip(self.boss, "trial_rage")
            self.guard(self.k["open"], self.w("open_name"))
            self.say(self.w("open"))
        super().tick(actor)

    def focus(self):
        return next(iter(self.mine("echo")), self.boss)


class Wards(BossTrial):
    """Keepers hold a ward around it. One that falls gets back up in a few rounds unless the others go down with it, so bring them all down together."""
    RULE = {"ward": 75, "back": 3, "open": 25, "for": 5, "again": .5}

    def begin(self):
        self.down, self.up_at, self.sets = {}, None, 0
        self._raise()

    def _raise(self):
        self.up_at = None
        self.down = {}
        self.keepers = [self.add(n, "keeper") for n in self.f["keepers"]]
        self.guard(-self.k["ward"], self.w("ward_name"))
        self._row()

    def _row(self):
        self.track(self.w("title"), [k.name for k in self.keepers], at=-1, bad=[i for i, k in enumerate(self.keepers) if not k.is_alive()])

    def round(self):
        if self.up_at is not None:
            if self.rounds >= self.up_at and self.boss.is_alive() and self.hp() > .15:
                self.say(self.w("again"))
                self._raise()
            return
        for i, k in enumerate(self.keepers):
            if not k.is_alive() and self.rounds - self.down.get(i, self.rounds) >= self.k["back"]:
                self.down.pop(i, None)
                self.say(self.w("back").replace("{who}", k.name))
                new = self.add(k.name, "keeper")
                new.current_health = int(new.max_health * self.k["again"])
                self.keepers[i] = new
        self._row()

    def tick(self, actor):
        if not self.done and self.up_at is None and self.boss.is_alive():
            for i, k in enumerate(self.keepers):
                if not k.is_alive() and i not in self.down:
                    self.down[i] = self.rounds
                    self._row()
            if all(not k.is_alive() for k in self.keepers):
                self.up_at = self.rounds + self.k["for"]
                self.guard(self.k["open"], self.w("open_name"))
                self.track(self.w("open_title"), [self.w("open_name")], at=0)
                self.say(self.w("open"))
        super().tick(actor)

    def focus(self):
        up = [k for k in self.keepers if k.is_alive()] if self.up_at is None else []
        return max(up, key=lambda k: k.current_health / k.max_health) if up else self.boss


class Twins(BossTrial):
    """Two of them, and they have to come down together. The one that's further ahead mends and hits harder while they're apart, and either one gets back up if the other's
    left standing."""
    RULE = {"apart": .2, "mend": .05, "rage": 35, "back": 3, "again": .35}

    def begin(self):
        self.two = [self.boss, self.add(self.f["twin"], "twin")]
        self.fell = [None, None]
        self._row()

    def _gap(self):
        a, b = (self.hp(x) for x in self.two)
        return a - b

    def _row(self):
        g = self._gap()
        self.track(self.w("title"), [self.w("left"), self.w("even"), self.w("right")], at=1 if abs(g) <= self.k["apart"] else 0 if g > 0 else 2)

    def round(self):
        g = self._gap()
        for i, x in enumerate(self.two):
            other = self.two[1 - i]
            if not x.is_alive():
                if other.is_alive() and self.rounds - (self.fell[i] or 0) >= self.k["back"]:
                    x.current_health = int(x.max_health * self.k["again"])
                    self.fell[i] = None
                    self.say(self.w("back").replace("{who}", x.name))
                continue
            ahead = (g if i == 0 else -g) > self.k["apart"]
            if ahead:
                x.current_health = min(x.max_health, x.current_health + int(x.max_health * self.k["mend"]))
                self.effect_on(x, "trial_rage", self.w("apart_name"), 3, stat_mods={"damage_dealt_pct": self.k["rage"]}, kind="buff")
                self.say(self.w("apart").replace("{who}", x.name))
        self._row()

    def tick(self, actor):
        if self.done:
            return
        for i, x in enumerate(self.two):
            if not x.is_alive() and self.fell[i] is None:
                self.fell[i] = self.rounds
                if self.two[1 - i].is_alive():
                    self.say(self.w("down").replace("{who}", x.name))
        if not any(x.is_alive() for x in self.two):
            self.win()

    def focus(self):
        return max((x for x in self.two if x.is_alive()), key=self.hp, default=None)


class Ritual(BossTrial):
    """It's working its way through something, a step each turn, and it mustn't get to the end. Interrupt the verse and it loses two steps; hurt it badly between its turns
    and it loses one."""
    RULE = {"steps": 7, "hurt": .055, "end": .95, "back": 3, "rage": 20, "verse": 3}

    def begin(self):
        self.step, self.angry, self.last_hp, self.held = 0, 0, self.boss.current_health, False
        self._row()

    def _row(self):
        n = self.k["steps"]
        self.track(self.w("title"), [str(i + 1) for i in range(n)], at=self.step - 1, bad=[n - 1])

    def foe_turn(self, monster):
        if monster is not self.boss:
            return False
        if self.gathered():
            self.held = False
            self.step += 2
            self.say(self.w("verse_done"))
        elif self.held and not self.casting():
            self.held = False
            self.step -= 2
            self.say(self.w("verse_stopped"))
        elif self.last_hp - self.boss.current_health >= self.boss.max_health * self.k["hurt"]:
            self.step -= 1
            self.say(self.w("hurt"))
        else:
            self.step += 1
        self.step, self.last_hp = max(0, self.step), self.boss.current_health
        if self.step >= self.k["steps"]:
            self.step = self.k["back"]
            self.angry += self.k["rage"]
            self.say(self.w("ends"))
            self.hit_all(self.k["end"], self.f.get("school", "shadow"))
            self.rage(self.angry, self.w("rage_name"))
            self._row()
            return True
        self._row()
        if self.turns % self.k["verse"] == 0 and not self.casting():
            self.held = True
            self.gather(self.w("verse"), window=2)
            return True
        return False

    def focus(self):
        return self.boss


class Alarm(BossTrial):
    """There's a lookout, and if he gets two turns to himself then he raises the alarm. A stun or a knife stops him. Five alarms, and it's over."""
    RULE = {"every": 3, "alarms": 5, "legs": 1, "extra": 1}

    def begin(self):
        self.rung, self.next_at = 0, 1
        self._row()

    def _row(self):
        self.track(self.w("title"), self.w("marks"), at=self.rung - 1, bad=range(self.rung))

    def round(self):
        if self.rounds >= self.next_at and not self.mine("lookout") and self.boss.is_alive():
            self.next_at = self.rounds + self.k["every"]
            e = self.add(self.f["lookout"], "lookout")
            e._trial_legs = self.k["legs"]
            self.say(self.w("lookout"))

    def foe_turn(self, monster):
        if getattr(monster, "_trial_role", None) != "lookout":
            return False
        if monster._trial_legs > 0:
            monster._trial_legs -= 1
            return True
        monster.current_health = 0
        self.rung += 1
        self.say(self.w("rung"))
        self._row()
        if self.rung >= self.k["alarms"]:
            self.lose(self.w("lost"))
            return True
        for _ in range(self.k["extra"]):
            self.add(self.f["guard"], "guard")
        return True

    def focus(self):
        return next(iter(self.mine("lookout")), None) or next(iter(self.mine("guard")), self.boss)


class Shell(BossTrial):
    """There's a shell on it, and next to nothing gets through. Enough of what does will crack it, and for two rounds it's soft all the way in. It isn't still while it's
    soft."""
    RULE = {"shell": 65, "crack": .11, "soft": 70, "for": 2, "burst": .3}

    def begin(self):
        self.open_until = None
        self._shut()

    def _shut(self):
        self.open_until, self.at = None, self.boss.current_health - int(self.boss.max_health * self.k["crack"])
        self.from_ = self.boss.current_health
        self.guard(-self.k["shell"], self.w("shell_name"))
        self._row()

    def _row(self):
        if self.open_until is not None:
            return self.track(self.w("title"), [self.w("soft_name")], at=0)
        done = (self.from_ - self.boss.current_health) / max(1, self.from_ - self.at)
        return self.track(self.w("title"), [str(i + 1) for i in range(5)], at=min(4, int(done * 5)))

    def round(self):
        if not self.boss.is_alive():
            return
        if self.open_until is not None:
            self.say(self.w("burst"))
            self.hit_all(self.k["burst"], self.f.get("school", "physical"))
            if self.rounds >= self.open_until:
                self.say(self.w("shut"))
                self._shut()
        self._row()

    def tick(self, actor):
        if not self.done and self.boss.is_alive() and self.open_until is None and self.boss.current_health <= self.at:
            self.open_until = self.rounds + self.k["for"]
            self.guard(self.k["soft"], self.w("soft_name"))
            self.say(self.w("cracks"))
            self._row()
        super().tick(actor)

    def focus(self):
        return self.boss


class Challenge(BossTrial):
    """It points at one of you, and two of its turns later it comes for them with everything it's got. Whoever it is has to defend or be under a shield or a cooldown. Meet it
    and it staggers, and you can hurt it; don't, and it hits like a wall."""
    RULE = {"every": 4, "blow": 2.6, "met": .35, "stagger": 45, "for": 2}

    def begin(self):
        self.who, self.legs, self.back_at = None, 0, None
        self.track(self.w("title"), [self.w("nobody")], at=-1)

    def ready(self, ally):
        from combat.encounters.base import braced
        return bool(braced(ally) or getattr(ally, "_defended_at", -1) >= self.since)

    def foe_turn(self, monster):
        if monster is not self.boss:
            return False
        if self.who is not None:
            self.legs -= 1
            if self.legs > 0:
                return False
            ally, self.who = self.who, None
            self.track(self.w("title"), [self.w("nobody")], at=-1)
            self._strip(ally, "trial_marked")
            if not ally.is_alive():
                return False
            met = self.ready(ally)
            self.say(self.w("met" if met else "missed").replace("{who}", ally.name))
            self.hit(ally, self.power(self.k["met"] if met else self.k["blow"]), self.f.get("school", "physical"))
            if met:
                self.guard(self.k["stagger"], self.w("stagger_name"))
                self.back_at = self.rounds + self.k["for"]
            return True
        if self.every(self.k["every"], 2):
            pool = [m for m in self.party()]
            if pool:
                import random
                self.who, self.legs, self.since = random.choice(pool), 2, getattr(self.engine, "_turn_counter", 0)
                self.effect_on(self.who, "trial_marked", self.w("mark_name"), 6)
                self.track(self.w("title"), [self.who.name], at=0)
                self.say(self.w("mark").replace("{who}", self.who.name))
                return True
        return False

    def power(self, share):
        return self.set_damage(share)

    def round(self):
        if self.back_at is not None and self.rounds >= self.back_at:
            self.back_at = None
            self.guard(0, "")

    def focus(self):
        return self.boss


class Rising(BossTrial):
    """Something's rising. Every round it's up a step, and the higher it is the more it hurts everybody. What feeds it can be killed, and that brings it down again."""
    RULE = {"every": 1, "burn": .035, "top": 8, "spring": 3, "down": 3}

    def begin(self):
        self.level, self.next_at = 0, 1
        self._row()

    def _row(self):
        self.track(self.w("title"), [str(i) for i in range(1, self.k["top"] + 1)], at=self.level - 1, bad=range(5, self.k["top"]))

    def round(self):
        if not self.boss.is_alive():
            return
        if self.mine("spring"):
            self.level = min(self.k["top"], self.level + self.k["every"])
        if self.level:
            self.hit_all(self.k["burn"] * self.level, self.f.get("school", "fire"))
        if self.level >= self.k["top"]:
            self.say(self.w("top"))
        if self.rounds >= self.next_at and len(self.mine("spring")) < 2:
            self.next_at = self.rounds + self.k["spring"]
            self.say(self.w("spring"))
            self.add(self.f["spring"], "spring")._fed = True
        self._row()

    def tick(self, actor):
        if self.done:
            return
        for e in self.engine.enemies:
            if getattr(e, "_fed", False) and not e.is_alive():
                e._fed = False
                self.level = max(0, self.level - self.k["down"])
                self.say(self.w("falls"))
                self._row()
        super().tick(actor)

    def focus(self):
        return next(iter(self.mine("spring")), self.boss)


class Feast(BossTrial):
    """It keeps its own dinner by it. Every few turns it eats whichever of them's the nearest to dead, and it's bigger and better for it. Leave it nothing on the plate."""
    RULE = {"every": 4, "plates": 2, "mend": .09, "rage": 14}

    def begin(self):
        self.fat = 0
        self._serve()

    def _serve(self):
        names = self.f["plates"]
        for i in range(self.k["plates"]):
            self.add(names[i % len(names)], "plate")
        self._row()

    def _row(self):
        left = self.k["every"] - self.turns % self.k["every"]
        self.track(self.w("title"), [str(i) for i in range(self.k["every"], 0, -1)], at=self.k["every"] - left)

    def foe_turn(self, monster):
        if monster is not self.boss:
            return False
        if self.turns % self.k["every"] == 0:
            food = min(self.mine("plate"), key=lambda e: e.current_health, default=None)
            if food is None:
                self.say(self.w("hungry"))
                self.boss.current_health = max(1, self.boss.current_health - int(self.boss.max_health * .06))
            else:
                food.current_health = 0
                self.fat += self.k["rage"]
                self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * self.k["mend"]))
                self.rage(self.fat, self.w("rage_name"))
                self.say(self.w("eats").replace("{who}", food.name))
            self._serve()
            return True
        self._row()
        return False

    def focus(self):
        return min(self.mine("plate"), key=lambda e: e.current_health, default=self.boss)


TRIALS.update(elements=Elements, wards=Wards, twins=Twins, ritual=Ritual, alarm=Alarm, shell=Shell, challenge=Challenge, rising=Rising, feast=Feast)
