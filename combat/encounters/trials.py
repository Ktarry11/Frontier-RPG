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
        self.track("The gate" if self.last else f"{left} round{'s' if left != 1 else ''} until morning", [f"Bar {i + 1}" for i in range(self.BARS)], at=max(0, self.bars - 1),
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
            self.effect_on(m, "trial_karghul", "Karghul Stands With You", 99, stat_mods={"damage_dealt_pct": self.HELP}, kind="buff")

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
