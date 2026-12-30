"""LONGFALL, the third raid of tier 2 (tools/build_longfall.py, docs/longfall_raid.md). Item level 86, and it's a short one: four bosses at the bottom of the Eastern Sea, where everything that goes over the edge of the sky ends up.

Kyle asked for it under the Lantern Trench, and "just make proper bosses", with real phases and no two of them after the same thing:

GHOLM      a crab with a giant's watchtower on his back. Only a hard hit puts a crack in the shell
MORAGH     whoever hits her hardest is standing in the light, and she bites whoever's in the light. You can put it out
VELISSA    takes people's voices, and sings with them. Then she sings you to sleep, one at a time, and a heal's what wakes you
UTHGAR     the current turns, and everybody in the front's in the back. He throws the trident, and he's a different fight without it

THE TRASH TEACHES: each kind does a small version of what a boss on its map does.
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, tank_of, unwarn, warn
from combat.encounters.himmelhval import HvalBoss, HvalTrash
from combat.encounters.patterns import M, _row

RAID = "longfall"


class DeepBoss(HvalBoss):
    THINGS = ("Shell He Got Out Of", "Lure of Moragh", "Harp of Drowned Hair", "Trident, Stuck Fast", "Stolen Voice")


class DeepTrash(HvalTrash):
    RAID = RAID


def swap(enc, who, turns, name="Swept Across"):
    """Put somebody in the other row for a while. Their own row's not touched, so they go back by themselves."""
    enc._strip(who, "lf_swept")
    enc.effect_on(who, "lf_swept", name, turns, stat_mods={"forced_front" if _row(who) == "back" else "forced_back": 1})


# ====================================================================== 1. Gholm Shellbreaker
@boss("Gholm Shellbreaker")
class Gholm(DeepBoss):
    """He's got a watchtower on, and it's still manned."""
    OPEN = "The hill gets up. It's got a tower on it, with a light in the window, and somebody in the tower's just seen you."
    PHASES = (0.55, 0.22)
    PHASE_LINES = ("There's a noise like a barn door. The whole of the top of him comes up, and something soft and pink goes backward out of the bottom.", "There isn't another shell big enough. He's looked. He turns round with nothing on, and he's *furious.*")
    SCENES = {1: "lf_field", 2: "lf_field_silt", 3: "lf_field_red"}
    MECHS = [M("blow", "Left Claw, the Big One", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("remove", "Held in the Right One", every=7, first=4, at="other", turns=2, free=0.03, dot=0.08)]
    SHORT = {"name": "Between Shells", "turns": 3, "guard": 0.9, "reward": 0.4, "open": "Soft All Over", "job": "break the shell he got out of, before he's back in it"}
    SHELL, NEED, HARD, OPENED, GUNS, EMPTY, BACK, CLAWS = 0.35, 5, 0.017, 3, 0.36, 0.05, 0.7, 0.26
    NORMAL = {"shell": SHELL, "need": NEED, "hard": HARD, "opened": OPENED, "guns": GUNS, "empty": EMPTY, "back": BACK, "claws": CLAWS}
    ATLAS = (("Shut Up Tight", "While he's got a whole shell he takes {pct:shell} less damage. Any one attack for {hp:hard} or more puts a crack in it. At {v:need} cracks it comes open for {v:opened} turns, and then he pulls it shut again."),
             ("The Tower's Still Manned", "Every 4 turns there's a volley from the tower: {dmg:guns} damage to 2 people, halved if they're braced."),
             ("Between Shells", "At 55% health, for up to 3 turns, he's out of his shell and digging, and he takes 90% less damage. The shell he got out of has {hp:empty} health. Break it and he takes 40% more damage for 2 turns. If he gets back in, everyone takes "
                                "{dmg:back} damage."),
             ("Nothing Left to Wear", "Below 22% health he's got no shell at all, and he hits 2 people with both claws every turn for {dmg:claws} damage."))

    def begin(self):
        self.cracks, self.open_for, self.before = 0, 0, self.boss.current_health
        self._shell()

    def _shell(self):
        self._strip(self.boss, "lf_shell")
        if self.phase < 3 and not self.open_for:
            self.effect_on(self.boss, "lf_shell", "Shut Up Tight", 999, kind="buff", stat_mods={"damage_taken_pct": -self.SHELL})
        if self.phase >= 3:
            self.track()
        else:
            self.track("Cracks in the shell", [str(i) for i in range(1, self.NEED + 1)], at=self.cracks - 1, bad=())

    def tick(self, actor):
        super().tick(actor)
        lost, self.before = self.before - self.boss.current_health, self.boss.current_health
        if actor in self.allies() and self.short is None and self.phase < 3 and not self.open_for and lost >= self.boss.max_health * self.HARD:
            self.cracks += 1
            if self.cracks >= self.NEED:
                self.cracks, self.open_for = 0, self.OPENED
                self.say_next("open", "That's done it. The shell comes open along the seam, and you can see right in.", "It's open again. Get in there!")
            elif self.cracks == 1:
                self.say(f"{actor.name} hits him hard enough to leave a crack.")
            self._shell()

    def on_phase(self, phase):
        self.open_for = 0
        if phase == 2:
            self.start_short()
        self._shell()

    def short_start(self):
        self.summon("Shell He Got Out Of", 1, role="short", hp=self.EMPTY, damage=0.0, row="front")

    def short_won(self):
        self.cracks, self.open_for = 0, 2
        self._shell()
        self.say("It goes all at once, tower and everything. He comes up out of the sand, and he feels about for it, and it isn't there.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.BACK, "physical", braced_halves=True)
        self.say("He's back in. He settles himself, and the whole of the floor of the sea goes up in the air and comes down on you.")

    def sig(self):
        if self.open_for:
            self.open_for -= 1
            if not self.open_for:
                self.say_next("shut", "He gets hold of both edges, and he pulls it shut.", "The shell bangs shut again.")
                self._shell()
        due = self.tele_due("guns") if self.telegraphed("guns") else None
        if due:
            for a in [a for a in self.shot if a.is_alive() and a in self.allies()]:
                self.strike(a, self.GUNS)
            self.say_next("guns", "The Tower's Still Manned. A volley comes down off his back, and it's very good shooting for people who've been dead since the last king but nine.", "Another volley comes down from the tower.", "\"Reload!\" shouts somebody in the tower. Then they do.", "There's a row of flashes along the top of him.")
        elif self.phase < 3 and self.every(4, 1) and not self.telegraphed("guns"):
            pool = self.people()
            self.shot = random.sample(pool, min(2, len(pool)))
            self.telegraph("guns", self.shot[0] if self.shot else None, 1, "They're aiming at " + " and ".join(a.name for a in self.shot) + ": brace")
        if self.phase >= 3:
            for a in random.sample(self.people(), min(2, len(self.people()))):
                self.strike(a, self.CLAWS)
        return False

    def hint(self, out):
        super().hint(out)
        if self.telegraphed("guns"):
            out["defend"] += [a for a in self.shot if a.is_alive()]


# ====================================================================== 2. Moragh the Lurker
@boss("Moragh the Lurker")
class Moragh(DeepBoss):
    """She can only bite what she can see, and she can see whoever's in the light."""
    OPEN = "There's a lamp, a long way off, very low down. It's a nice one. It's got a warm sort of light, like a kitchen. You've all taken three steps toward it before anybody says anything."
    PHASE_LINES = ("The light swings back, and it swings forward, and it's lovely. Somebody's put down their weapon.", "There's a second lamp. Then there's a third. It's the same fish. You hadn't seen how wide she was.")
    SCENES = {1: "lf_dark_lamp", 2: "lf_dark_lamp", 3: "lf_dark_three"}
    MECHS = [M("blow", "Jaws From Underneath", every=5, first=3, at="tank", turns=2, power=1.2, answer="defensive cooldown"),
             M("row", "Gulp of the Whole Room", every=6, first=5, turns=2, power=0.5)]
    BITE, LAMP, DARK, COLD, FOLLOW, MORE = 0.5, 0.04, 2, 0.09, 6, 0.03
    NORMAL = {"bite": BITE, "lamp": LAMP, "dark": DARK, "cold": COLD, "follow": FOLLOW, "more": MORE}
    ATLAS = (("In the Light", "Whoever's done the most damage since her last turn is In the Light, and on her next turn she bites them for {dmg:bite} damage, halved if they're braced or shielded. Take turns."),
             ("Put That Light Out", "Her lure has {hp:lamp} health. Kill it, and it's dark for {v:dark} turns: nobody's bitten, but everyone takes {dmg:cold} Frost damage a turn and deals 15% less damage. Then it lights again."),
             ("Follow It Down", "Below 66% health, every {v:follow} turns 1 person walks off toward the light for 3 turns, and takes {dmg:more} damage a turn. Put the light out and they stop."),
             ("Three Lamps", "Below 33% health there are 3 lures, and she bites the 2 people who've done the most."))

    def begin(self):
        self.done, self.last, self.lit, self.dark, self.gone = {}, self.boss.current_health, [], 0, None
        self.lamps = []
        self._light()

    def _light(self):
        self.lamps = self.summon("Lure of Moragh", 3 if self.phase >= 3 else 1, role="lamp", hp=self.LAMP * (0.6 if self.phase >= 3 else 1), damage=0.0, row="back")
        self.dark = 0
        for a in self.engine.allies:
            self._strip(a, "lf_dark")
        self._choose()

    def _choose(self):
        """Who's In the Light until her next turn."""
        for a in self.lit:
            self._strip(a, "lf_lit")
        n = 2 if self.phase >= 3 else 1
        pool = sorted((a for a in self.people() if self.done.get(a)), key=lambda a: -self.done[a]) or sorted(self.people(), key=lambda a: a.current_health)[-1:]
        self.lit = [] if self.dark else pool[:n]
        self.done = {}
        for a in self.lit:
            self.effect_on(a, "lf_lit", "In the Light", 9)
        if self.lit:
            warn(self.engine, "lf_lit", "In the Light: " + " and ".join(a.name for a in self.lit) + ". Brace, or put it out", None, self.lit[0], quiet=True)
        else:
            unwarn(self.engine, "lf_lit")

    def tick(self, actor):
        super().tick(actor)
        lost, self.last = max(0, self.last - self.boss.current_health), self.boss.current_health
        who = getattr(actor, "owner", None) or actor
        if who in self.people():
            self.done[who] = self.done.get(who, 0) + lost
        if self.lamps and not self.dark and self.boss.is_alive() and not any(m.is_alive() for m in self.lamps):
            self.dark = self.DARK + 1
            self._choose()
            self._back()
            self.scene("lf_dark")
            for a in self.allies():
                self.effect_on(a, "lf_dark", "Pitch Black", 9, stat_mods={"damage_dealt_pct": -15})
            self.say_next("out", "Somebody's Put That Light Out. It's as black as the inside of a boot. You can hear her turning round, and round, and she can't find you.", "It's dark again. Nobody breathes.", "Out goes the light, and something very big goes by, feeling for you.")

    def _back(self):
        if self.gone is not None:
            self._strip(self.gone, "lf_follow")
            self.say(f"{self.gone.name} stops, and blinks, and starts swimming the other way as fast as they can.")
            self.gone = None

    def on_phase(self, phase):
        for m in self.lamps:
            m.current_health = 0
        self._back()
        self._light()

    def sig(self):
        if self.dark:
            self.dark -= 1
            self.hit_all(self.COLD, "frost")
            if self.dark <= 0:
                self.scene(self.SCENES[min(3, self.phase)])
                self._light()
                self.say_next("on", "It comes on again, a bit closer than it was. It's still a very nice light.", "There it is again. It's behind you, this time.", "The light's back, and she's in front of it.")
            return False
        for a in [a for a in self.lit if a.is_alive() and a in self.allies()]:
            self.strike(a, self.BITE)
        if self.gone is not None:
            self.follow -= 1
            if self.gone.is_alive():
                self.strike(self.gone, self.MORE, "frost")
            if self.follow <= 0 or not self.gone.is_alive():
                self._back()
        elif self.phase >= 2 and self.every(self.FOLLOW, 2):
            t = self.pick(self.others())
            if t is not None:
                self.gone, self.follow = t, 3
                self.effect_on(t, "lf_follow", "Follow It Down", 9, is_stun=True)
                self.say_next("follow", f"{t.name}'s let go of the rope. They're smiling. They're going to Follow It Down.", f"{t.name} says that it looks warm over there, and goes.", f"{t.name}'s off after the light. Somebody shouts, and they wave.")
        self._choose()
        return False

    def end(self, victory):
        unwarn(self.engine, "lf_lit")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        up = [m for m in self.lamps if m.is_alive()]
        out["defend"] += [a for a in self.lit if a.is_alive()]
        if self.gone is not None or any(a.current_health < a.health * 0.45 for a in self.lit):
            out["focus"] += up
        else:
            out["leave"] = out.get("leave", []) + up


# ====================================================================== 3. Velissa Blacktide
@boss("Velissa Blacktide")
class Velissa(DeepBoss):
    """She hasn't got a voice of her own. She's got four hundred of other people's."""
    OPEN = "\"Don't stop on my account,\" says Velissa, in your mother's voice. She draws one finger down the harp. \"I was only listening to you talk. You've such *lovely* voices, all of you.\""
    PHASE_LINES = ("\"You're tired,\" says Velissa, very kindly. \"You've come such a long way down.\"", "All of them come out of her at once, four hundred of them, and every one's saying a different name.")
    SCENES = {1: "lf_hall", 2: "lf_hall_sleep", 3: "lf_hall_choir"}
    MECHS = [M("blow", "Slap of the Tail", every=4, first=2, at="tank", turns=2, power=1.15, answer="defensive cooldown"),
             M("spread", "Salt Kiss", every=6, first=3, power=0.055, dispel="magic", school="frost")]
    SHORT = {"name": "Go to Sleep Now", "turns": 4, "guard": 0.9, "reward": 0.35, "open": "Out of Tune", "job": "cut the strings of the harp, and heal whoever's dropped off"}
    VOICE, KEEP, SONG, EACH, HARP, WOKE, CHOIR = 0.022, 4, 0.34, 0.14, 0.06, 0.6, 0.05
    NORMAL = {"voice": VOICE, "keep": KEEP, "song": SONG, "each": EACH, "harp": HARP, "woke": WOKE, "choir": CHOIR}
    ATLAS = (("Say Something", "Every 6 turns she takes 1 person's voice, and they can't cast. It turns up behind her as a Stolen Voice with {hp:voice} health. Kill it and they've got it back. She only keeps it for {v:keep} turns."),
             ("The Drowning Song", "Every 5 turns she starts to sing. Interrupt her, or everyone takes {dmg:song} Frost damage, and {dmg:each} more for every voice that she's holding."),
             ("Go to Sleep Now", "At 66% and 33% health, for up to 4 turns, she takes 90% less damage and somebody falls asleep every turn. Any heal wakes them. Her harp has {hp:harp} health: break it, and she takes 35% more damage for 2 turns. If she gets to the end of "
                         "it, everyone takes {dmg:woke} Frost damage."),
             ("Four Hundred Voices", "Below 33% health everyone takes {dmg:choir} Shadow damage a turn."))

    def begin(self):
        self.held = {}                 # a voice: (whose it is, how many turns she's got it for)
        self.asleep, self.was_at = set(), {}

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.summon("Harp of Drowned Hair", 1, role="short", hp=self.HARP, damage=0.0, row="front")

    def short_turn(self):
        pool = [a for a in self.others() if a not in self.asleep]
        t = self.pick(pool)
        if t is not None:
            self.asleep.add(t)
            self.effect_on(t, "lf_sleep", "Fast Asleep", 9, is_stun=True)
            self.was_at[t] = t.current_health
            self.say(f"{t.name} says that they'll just sit down for a minute.")

    def _wake(self, a):
        self.asleep.discard(a)
        self._strip(a, "lf_sleep")

    def _end_short(self, won):
        for a in list(self.asleep):
            self._wake(a)
        self.scene("lf_hall" if self.phase == 2 else "lf_hall_choir")
        super()._end_short(won)

    def short_won(self):
        self.say("The last of the strings goes, with a noise that you feel in your teeth. Everybody sits up.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.WOKE, "frost", braced_halves=True)
        self.say("She gets to the end of it. Go to Sleep Now, it says, and you have. You wake up under the water, which is a very bad way to do it.")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and self.asleep and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")):
            for t in target if isinstance(target, (list, tuple)) else [target]:
                if t in self.asleep:
                    self._wake(t)

    def tick(self, actor):
        super().tick(actor)
        for a in list(self.asleep):
            if not a.is_alive() or a.current_health > self.was_at.get(a, a.current_health):
                self._wake(a)
            else:
                self.was_at[a] = a.current_health
        for v in [v for v in self.held if not v.is_alive()]:
            self._give_back(v)

    def _give_back(self, v):
        who, _n = self.held.pop(v)
        v.current_health = 0
        self._strip(who, "lf_mute")
        if who.is_alive():
            self.say(f"\"*And another thing!*\" says {who.name}, very loudly.")

    def sig(self):
        for v in list(self.held):
            who, n = self.held[v]
            if n <= 1 or not who.is_alive():
                self._give_back(v)
            else:
                self.held[v] = (who, n - 1)
        if self.phase >= 3:
            self.hit_all(self.CHOIR, "shadow")
        if self.gathered():
            self.hit_all(self.SONG + self.EACH * len(self.held), "frost")
            self.say("The Drowning Song. It's got your own voice in it, somewhere near the back." if self.held else "The Drowning Song. It's in a language that you nearly know.")
            return True
        if self.every(5, 3) and not self.casting():
            self.gather("The Drowning Song", window=2)
            return True
        if self.every(6, 1):
            pool = [a for a in self.others(healer=True) if a not in [w for w, _n in self.held.values()]]
            casters = [a for a in pool if _row(a) == "back"] or pool
            t = self.pick(casters)
            if t is not None:
                made = self.summon("Stolen Voice", 1, role="voice", hp=self.VOICE, damage=0.0, row="back")
                if made:
                    self.held[made[0]] = (t, self.KEEP)
                    self.effect_on(t, "lf_mute", "Lost Your Voice", 9, stat_mods={"silenced": 1})
                    self.say(f"\"Say Something,\" says Velissa, and {t.name} opens their mouth, and it comes out of hers.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [v for v in self.held if v.is_alive()]
        out.setdefault("mend", []).extend(self.asleep)
        if self.casting():
            out["interrupt"].append(self.boss)


# ====================================================================== 4. Uthgar, King of the Deep
@boss("Uthgar, King of the Deep")
class Uthgar(DeepBoss):
    """He fell four miles, and he landed, and he said that it was his. He's got hold of a line, now, and the other end's tied to the sky."""
    OPEN = "There's a chain coming down through a hole in the roof, and it goes straight up, and up, and up. He's got it over his shoulder. \"It all comes down in the end,\" says Uthgar, and he takes another pull. \"And what comes down is *mine.* I'm only hurrying it along.\""
    PHASES = (0.62, 0.3)
    PHASE_LINES = ("He turns round with the chain in the one hand, and he throws with the other. The trident goes by you, and it goes into the keel as far as the barbs.", "\"Hold them for me,\" says Uthgar, and he spits on his palms. All over the floor there are hands coming up through the boards.")
    SCENES = {1: "lf_throne", 2: "lf_throne_still", 3: "lf_throne_hands"}
    MECHS = [M("blow", "Three at Once", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("stack", "Four Miles of Water", every=3, first=1, at="tank", cap=5, power=0.03, school="frost", dispel="magic")]
    SHORT = {"name": "Trident, Stuck Fast", "turns": 3, "guard": 0.8, "reward": 0.35, "open": "Empty-Handed", "fights": True, "job": "break it off before he gets it out"}
    TURN, SWEEP, UNDER, SHAFT, PULL, BARE, HANDS, GRIP, HAND = 4, 0.3, 0.1, 0.055, 0.85, 20, 3, 0.06, 0.018
    NORMAL = {"turn": TURN, "sweep": SWEEP, "under": UNDER, "shaft": SHAFT, "pull": PULL, "bare": BARE, "hands": HANDS, "grip": GRIP, "hand": HAND}
    ATLAS = (("The Current Turns", "Every {v:turn} turns the front row's swept to the back and the back row's swept to the front, for 2 turns. It deals {dmg:sweep} Frost damage to whoever it leaves in front, halved if they're braced, and {dmg:under} a turn while they're there."),
             ("Trident, Stuck Fast", "At 62% health he throws it. For up to 3 turns it's stuck in the keel, with {hp:shaft} health. Break it, and he deals {v:bare}% less damage from then on, and takes 35% more for 2 turns. If he gets it out again, everyone takes "
                                     "{dmg:pull} damage."),
             ("Hold Them for Me", "Below 30% health, every {v:hands} turns a Drowned Hand takes hold of 1 person. It's got {hp:hand} health. Until you kill it they're held, for {dmg:grip} damage a turn."))

    def begin(self):
        self.held, self.broke = {}, False
        self._gauge()

    def _gauge(self):
        n = (self.turns % self.TURN) if self.turns else 0
        self.track("Until the current turns", ["hold"] * (self.TURN - 1) + ["turn"], at=n, bad=(self.TURN - 1,))

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.summon("Trident, Stuck Fast", 1, role="short", hp=self.SHAFT, damage=0.0, row="front")

    def short_won(self):
        self.broke = True
        self.effect_on(self.boss, "lf_bare", "No Trident", 999, stat_mods={"damage_dealt_pct": -self.BARE})
        self.say("It breaks off short. Uthgar looks at the bit in his hand. \"That was *mine,*\" he says, as if nobody'd ever broken anything of his before.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.PULL, "physical", braced_halves=True)
        self.say("He's got it out. The keel comes up with it, and the deck comes up with the keel.")

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.held if not m.is_alive()]:
            self._strip(self.held.pop(m), "lf_grip")

    def sig(self):
        self._gauge()
        for m, a in list(self.held.items()):
            if a.is_alive():
                self.strike(a, self.GRIP)
            else:
                m.current_health = 0
                self.held.pop(m)
        swept = [a for a in self.allies() if self.effect(a, "lf_swept") and _row(a) == "front"]
        for a in swept:
            self.strike(a, self.UNDER, "frost")
        if self.phase >= 3 and self.every(self.HANDS, 0):
            t = self.pick([a for a in self.others() if a not in self.held.values()])
            made = self.summon("Drowned Hand", 1, role="hand", hp=self.HAND, damage=0.0, row="front") if t is not None else []
            if made:
                self.held[made[0]] = t
                self.effect_on(t, "lf_grip", "Held Down", 9, is_stun=True)
                self.say_next("hand", f"A hand comes up through the boards and takes {t.name} by the ankle. It's cold, and it's got all night.", f"Another hand's got hold of {t.name}.", f"The boards lift, and {t.name}'s caught.")
        if self.turns % self.TURN == 0:
            rows = [(a, _row(a)) for a in self.people()]
            for a, _r in rows:
                swap(self, a, 2)
            for a, r in rows:
                if r == "back":
                    self.strike(a, self.SWEEP, "frost")
            self.say_next("turn", "The Current Turns, and it takes everybody with it. You were behind him. You're not behind him now.", "Round it goes again, and round you go.", "The water leans on you, and the front's the back.")
        return False

    def end(self, victory):
        super().end(victory)
        if victory:
            self.say("He won't let go of it. He goes down on the one knee, and then on the other, and he's still got both hands round the chain. Then he hasn't. It goes up through the hole in the roof with a rattle, yard after yard after yard of it, and "
                     "it takes a very long time to finish going by. A long way over your head, something settles.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += list(self.held)
        if self.turns % self.TURN == self.TURN - 1:
            out["defend"] += [a for a in self.people() if _row(a) == "back"]


# ====================================================================== the trash: the field
@boss("Hermit in a Longboat")
class BoatHermit(DeepTrash):
    """Hit it hard, and the boat comes off."""
    HELLO = ("There's half a longboat upside down in the sand. It gets up on ten legs, and it looks at you from underneath.",)

    def boss_turn(self):
        if not self.__dict__.get("hat"):
            self.hat = "on"
            self.effect_on(self.boss, "lf_hat", "Boat On", 99, kind="buff", stat_mods={"damage_taken_pct": -0.45})
        return super().boss_turn()

    def tick(self, actor):
        lost, self.seen = self.__dict__.get("seen", self.boss.current_health) - self.boss.current_health, self.boss.current_health
        if self.__dict__.get("hat") == "on" and lost >= self.boss.max_health * 0.16:
            self.hat = "off"
            self._strip(self.boss, "lf_hat")
            self.effect_on(self.boss, "lf_bald", "Boat Off", 4, stat_mods={"damage_taken_pct": 0.25})
            self.say("Its boat comes off, and it doesn't know where to look.")
        super().tick(actor)


@boss("Tower Gunner")
class TowerGunner(DeepTrash):
    """He picks somebody, and he says so, and then he shoots them."""
    HELLO = ("\"Something moved,\" says the skeleton at the window. He's been saying it for a very long time, and tonight he's right.",)
    MECHS = [M("blow", "Steady, and Fire", every=3, first=1, at="other", turns=2, power=0.42)]


@boss("Little Kitchen Light")
class KitchenLight(DeepTrash):
    """A small one of Moragh's. It bites whoever hit it last."""
    HELLO = ("There's a small warm light, bobbing along by itself. It's got a good many teeth just behind it.",)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and actor in self.allies() and self.boss in (target if isinstance(target, (list, tuple)) else [target]):
            self.saw = actor

    def boss_turn(self):
        t = self.__dict__.get("saw")
        if self.every(3, 1) and t is not None and t.is_alive() and t in self.allies():
            self.hit(t, self.set_damage(0.16) // (2 if braced(t) else 1))
            self.say(f"{t.name} was standing in the light.")
            return True
        return super().boss_turn()


@boss("Long Gulper")
class LongGulper(DeepTrash):
    """It's all mouth. The hungrier it gets, the more of it there is."""
    ELITE = True
    HELLO = ("You'd taken it for a tent. It shuts.",)
    MECHS = [M("ramp", "Room for More", per=9, cap=6), M("row", "Whole Front of the Queue", every=4, first=2, turns=2, power=0.34)]


@boss("Deckhand Who Went Over")
class DeckhandOver(DeepTrash):
    """He holds on. He's been holding on ever since."""
    HELLO = ("\"Is it still going?\" says the deckhand. \"The ship. Did they stop for us?\"",)

    def boss_turn(self):
        if self.every(4, 1):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "lf_cling", "Holding On to You", 3, kind="dot", potency=self.set_damage(0.03), stat_mods={"haste": -20})
                self.say(f"He's got {t.name} by the coat, and he won't let go.")
                return True
        return super().boss_turn()


# ====================================================================== the trash: the ship
@boss("Somebody's Lost Voice")
class LostVoice(DeepTrash):
    """It says your name before you can. Put it down and everybody gets their breath back."""
    HELLO = ("\"Hello?\" says something. There's nobody there. \"Hello? It's only me.\"",)

    def boss_turn(self):
        if self.every(4, 1):
            pool = [a for a in self.allies() if _row(a) == "back" and not self.effect(a, "lf_hush")] or self.allies()
            t = random.choice(pool) if pool else None
            if t is not None:
                self.effect_on(t, "lf_hush", "Can't Get a Word In", 1, stat_mods={"silenced": 1})
                self.say(f"It says it for {t.name}, and it gets it wrong.")
                return True
        return super().boss_turn()

    def last_words(self):
        for a in self.allies():
            a.current_health = min(a.health, a.current_health + int(a.health * 0.06))
        self.say("There's a long breath out, and it goes up toward the top in a string of bubbles.")


@boss("Velissa's Understudy")
class Understudy(DeepTrash):
    """She knows the first verse. A heal wakes you up."""
    ELITE = True
    HELLO = ("\"She's resting,\" says the understudy. \"*I* do the matinees.\"",)
    MECHS = [M("cast", "First Verse", every=5, first=3, effect="aoe", power=0.28, school="frost", window=2)]

    def boss_turn(self):
        if self.every(5, 1):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "lf_doze", "Nodding Off", 2, is_stun=True)
                self.at = (t, t.current_health)
                self.say(f"{t.name}'s Nodding Off. Somebody heal them.")
                return True
        return super().boss_turn()

    def tick(self, actor):
        super().tick(actor)
        t, was = self.__dict__.get("at") or (None, 0)
        if t is not None:
            if t.current_health > was:
                self._strip(t, "lf_doze")
                self.at = None
            else:
                self.at = (t, t.current_health)

    def hint(self, out):
        super().hint(out)
        t, _w = self.__dict__.get("at") or (None, 0)
        if t is not None and self.effect(t, "lf_doze"):
            out.setdefault("mend", []).append(t)


@boss("Loose Undertow")
class LooseUndertow(DeepTrash):
    """It takes somebody out of the one row, and it puts them down in the other."""
    HELLO = ("The water's moving, in here, and the rest of the water isn't.",)

    def boss_turn(self):
        if self.every(4, 1):
            t = self.pick()
            if t is not None:
                swap(self, t, 2, "Swept Off Your Feet")
                self.hit(t, self.set_damage(0.09) // (2 if braced(t) else 1), "frost")
                self.say(f"It picks {t.name} up, and it puts them down on the other side.")
                return True
        return super().boss_turn()


@boss("Drowned Huscarl")
class Huscarl(DeepTrash):
    """Whatever you've got, he takes it, and then he's got it."""
    HELLO = ("\"That came down,\" says the huscarl, and he's looking at your boots. \"So that's his.\"",)

    def boss_turn(self):
        if self.every(4, 1):
            for t in random.sample(self.allies(), len(self.allies())):
                got = [e for e in (getattr(t, "active_effects", None) or []) if getattr(getattr(e, "effect_type", None), "value", "") == "buff" and getattr(e, "duration", 99) < 50]
                if got:
                    e = random.choice(got)
                    self._strip(t, e.effect_id)
                    self.grow("lf_mine", "That's His Now", 12)
                    self.say(f"The huscarl reaches over and takes {e.name} off {t.name}.")
                    return True
        return super().boss_turn()


@boss("Drowned Hand")
class DrownedHand(DeepTrash):
    """There's only the arm of him. The rest's busy."""
