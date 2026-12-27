"""THE FALLEN BLUFF, the largest of the four T1 raids (docs/fallen_bluff_raid_design.md, tools/build_fallen_bluff.py).

Kyle, 23 Dec 2026: "Gimmicks are fun in small phases. Like a phase where we must do x or y, not a whole fight like that",
and "But what do these abilities do ... But damage? Heal?" So every boss is a proper fight first, and has one short phase
with one plain job in it. A step above the other three raids: held to docs/raid_standard.md.

THE LANDING      THE LIFT-WARDEN      scoops two of you into its cage, and they break the chain while the rest hold it
THE HUNTER RISE  THE HUNGERING PACK   three heads with a turn each; the one you beat off its kill is dead for good
                 SKORRAG THE TANNER   takes somebody's hide and wears it until it's torn off him
                 NAHARI               gets up twice, and hides among her own trophies when she does

THE DARKENED RISE: whichever rise is left until last hits harder, uses its phase once more, and drops one more item a
boss (world/raid.darkened).
"""
import random

from combat.encounters import boss
from combat.encounters.base import healer_of, is_offensive, tank_of, unwarn, warn
from combat.encounters.patterns import M, _is_guard, _row
from combat.encounters.raid import RaidBoss, RaidTrash


class BluffBoss(RaidBoss):
    """The Fallen Bluff's bosses. SHORT["fights"]: it goes on swinging through its phase."""
    #: how much harder a Darkened boss hits, and the health it uses its phase again at
    DARK, DARK_AT = 0.15, 0.17

    def start(self):
        from world.raid import darkened
        self.dark = bool(darkened(self.boss.name))
        super().start()
        if self.dark:
            self.effect_on(self.boss, "fb_dark", "Darkened", 999, kind="buff",
                           stat_mods={"damage_dealt_pct": self.DARK * 100})
            self.say(f"The black sun hangs right over this rise, and {self.boss.name} is stronger under it.")

    def boss_turn(self):
        if self.dark and self.SHORT and self.PHASES and self.short is None and self.crossed(self.DARK_AT, "dark"):
            self.start_short()
            return True
        return super().boss_turn()

    def monster_turn(self, monster):
        if monster is self.boss and not self.allies():
            return False                             # only a pet's left standing: nothing here to choose between
        return super().monster_turn(monster)

    def short_turn(self):
        if self.SHORT.get("fights"):
            self.swing()

    def others(self, healer=False):
        """The party without its tank, and without its healer unless there's nobody else."""
        t, h = tank_of(self.engine), healer_of(self.engine, self.allies())
        out = [a for a in self.allies() if a is not t and (healer or a is not h) and not getattr(a, "is_pet", False)]
        return out or [a for a in self.allies() if a is not t] or self.allies()

    def end(self, victory):
        super().end(victory)
        for a in self.engine.allies:
            a._enc_place = None
        self.engine._places = False
        self.engine.encounter_choice = None
        self.track()


class BluffTrash(RaidTrash):
    """The ordinary dead. Kyle, 23 Dec 2026: "trash should have character too. Not generic trash". Each kind has something it
    says (HELLO, one of them a pull) and something it does that no other kind does."""
    RAID = "fallen_bluff"
    HELLO = ()

    def start(self):
        super().start()
        self._down = set()
        if self.HELLO and not self.engine.__dict__.get("_bluff_hello"):
            self.engine._bluff_hello = True             # one voice a pull
            self.say(random.choice(self.HELLO).format(name=self.boss.name))

    def kin(self):
        """The others it came with, still up."""
        return [e for e in self.engine.living_enemies() if e is not self.boss and getattr(e, "_enc_role", None) != "short"]

    def tick(self, actor):
        super().tick(actor)
        for e in self.engine.enemies:
            if e is not self.boss and not e.is_alive() and id(e) not in self._down:
                self._down.add(id(e))
                if self.boss.is_alive():
                    self.lost(e)
        if not self.boss.is_alive() and not self.__dict__.get("_gone"):
            self._gone = True
            self.last_words()

    def lost(self, other):
        """One of the ones it came with has gone down."""

    def last_words(self):
        """It's gone down itself."""

    def grow(self, eid, name, pct, turns=999):
        self.effect_on(self.boss, eid, name, turns, kind="buff", stat_mods={"damage_dealt_pct": pct})


# ====================================================================== the Landing
@boss("The Lift-Warden")
class LiftWarden(BluffBoss):
    """Two of you go up in the cage and break the chain; the rest hold the kodo."""
    OPEN = ("The great lift's cage is grown into the back of a dead kodo, and there are people in it. They stop talking when "
            "you step off the platform, and the kodo turns round.")
    PHASE_LINES = ("The kodo drops its head under two of you and throws, and the cage door bangs shut.",
                   "Down goes the head again, and the hands in the cage are ready this time.")
    MECHS = [M("blow", "Gore", every=3, at="tank", turns=2, power=1.25, answer="defensive cooldown"),
             M("row", "Stampede", every=5, first=3, turns=2, power=0.7, row="front"),
             M("stack", "Cage Hooks", every=3, first=2, at="back", cap=4, power=0.05, dispel="magic"),
             M("soak", "Swinging Cage", phase=2, every=5, first=1, turns=2, power=2.2)]
    SHORT = {"name": "Going Up", "turns": 3, "guard": 0.4, "reward": 0.3, "open": "Off Its Chain", "fights": True,
             "job": "the two in the cage break the chain"}
    CHAIN, FALL = 0.05, 0.6
    NORMAL = {"chain": CHAIN, "fall": FALL}
    ATLAS = (("Going Up", "At 66% and 33% health, for up to 3 turns, 2 people are thrown into the cage. They can only reach "
                          "the Lift Chain, which has {hp:chain} health, and everyone else can only reach the "
                          "Lift-Warden, which takes 40% less damage. Heals and shields reach everybody. Break the "
                          "chain and it takes 30% more damage for 2 turns. If the chain holds, both people in the "
                          "cage take {dmg:fall} damage."),)

    def begin(self):
        self.up = []

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        pool = self.others()
        self.up = random.sample(pool, min(2, len(pool)))
        for a in self.up:
            self.put(a, "cage")
        for m in self.summon("The Lift Chain", 1, role="short", hp=self.CHAIN, damage=0.0, row="front"):
            self.put(m, "cage")
        self.say(f"{' and '.join(a.name for a in self.up)} "
                 f"{'are' if len(self.up) > 1 else 'is'} in the cage, and it's going up.")

    def _end_short(self, won):
        self.caged = [a for a in self.up if a.is_alive()]
        for a in self.up:
            self.put(a, None)
        self.up = []
        super()._end_short(won)

    def short_won(self):
        self.say("The chain goes, and the cage comes down on the kodo's own back with everybody still in it.")

    def short_failed(self):
        self.clear_adds_of("short")
        for a in self.caged:
            self.strike(a, self.FALL)
        self.say("The chain holds, and the cage tips its two passengers out from the top.")


# ====================================================================== the Hunter Rise
@boss("The Hungering Pack")
class HungeringPack(BluffBoss):
    """Three heads, a turn each. The one that has somebody down can be beaten off them, and that kills it."""
    OPEN = ("It used to be wolves, a kodo and a plains lion. They went for the same kill, and they've been one animal ever "
            "since. All three heads look up.")
    PHASES = (0.5, 0.25)
    PHASE_LINES = ("The Pack bowls somebody over, and one of its heads gets there first.",
                   "What's left of the Pack stops circling.")
    MECHS = [M("row", "Kodo Trample", every=5, first=2, turns=2, power=0.55, row="front")]
    SHORT = {"name": "The Kill", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "A Head Short",
             "job": "beat the head off whoever it's got"}
    HEADS = ("Wolf", "Kodo", "Lion")
    WOLF, LION, BLEED, FEED, HEAD, MEAL, FRENZY = 0.4, 0.3, 0.05, 0.22, 0.055, 0.06, 5
    NORMAL = {"wolf": WOLF, "wolf2": WOLF * 2, "lion": LION, "bleed": BLEED, "feed": FEED, "head": HEAD, "meal": MEAL,
              "frenzy": FRENZY}
    ATLAS = (("Wolf's Pick", "Every 5 turns, {dmg:wolf} damage to whoever has the least health, or {dmg:wolf2} if they're "
                             "below half."),
             ("Lion's Pounce", "Every 4 turns, {dmg:lion} damage to 1 person in the back row, and a bleed for {dmg:bleed} "
                               "damage a turn for 4 turns."),
             ("Blood Frenzy", "Every 3 turns it deals {v:frenzy}% more damage, up to 40%."),
             ("The Kill", "At 50% health, for up to 3 turns, one head pins 1 person and deals {dmg:feed} damage to them a "
                          "turn. The head has {hp:head} health. Kill it and it stays dead: its attack is gone, and the "
                          "Pack takes 30% more damage for 2 turns. If it's still feeding at the end, the Pack heals "
                          "{pct:meal} of its health."))

    def begin(self):
        self.dead, self.frenzy, self.prey, self.eating = set(), 0, None, None

    def live(self, m):
        return super().live(m) and "Kodo" not in self.dead

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.prey = random.choice(self.others())
        self.eating = random.choice([h for h in self.HEADS if h not in self.dead])
        self.effect_on(self.prey, "fb_pinned", "The Kill", 4, is_stun=True)
        for m in self.summon(f"The {self.eating}'s Head", 1, role="short", hp=self.HEAD, damage=0.0, row="front"):
            self.effect_on(m, "fb_feeding", f"Feeding on {self.prey.name}", 99, kind="buff")
        self.say(f"The {self.eating} has {self.prey.name} by the throat.")

    def short_turn(self):
        if self.prey is not None and self.prey.is_alive():
            self.strike(self.prey, self.FEED)

    def _end_short(self, won):
        if self.prey is not None:
            self._strip(self.prey, "fb_pinned")
        super()._end_short(won)

    def short_won(self):
        self.dead.add(self.eating)
        self.tele_cancel("kodo_trample") if self.eating == "Kodo" else None
        self.say(f"The {self.eating}'s head comes up off {self.prey.name} and hangs there. The other"
                 f"{'s' if len(self.dead) < 2 else ''} drag it along.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.boss.heal(int(self.boss.max_health * self.MEAL))
        self.say("The Pack's eaten, and it's better for it.")

    def sig(self):
        if self.every(3, 3) and self.frenzy < 8:
            self.frenzy += 1
            self.effect_on(self.boss, "fb_frenzy", f"Blood Frenzy x{self.frenzy}", 999, kind="buff",
                           stat_mods={"damage_dealt_pct": self.FRENZY * self.frenzy})
        quick = 1 if self.phase >= 3 else 0             # fewer heads, or a last quarter: the rest go round faster
        if "Lion" not in self.dead and self.every(4 - quick, 1):
            t = self.target("back")
            if t is not None:
                self.strike(t, self.LION)
                self.effect_on(t, "fb_pounce", "Lion's Pounce", 4, kind="dot", potency=self.set_damage(self.BLEED))
                self.say(f"The Lion goes over the front row and lands on {t.name}: Lion's Pounce.")
                return True
        if "Wolf" not in self.dead and self.every(5 - quick, 4):
            t = self.target("lowest")
            if t is not None:
                weak = t.current_health < t.health * 0.5
                self.strike(t, self.WOLF * (2 if weak else 1))
                self.say(f"The Wolf picks {t.name}: Wolf's Pick." + (" It could smell the blood." if weak else ""))
                return True
        return False


@boss("Skorrag the Tanner")
class Skorrag(BluffBoss):
    """The knife opens the tank up until somebody covers them. Twice he takes a hide and fights in it."""
    OPEN = ("\"Stand still,\" Skorrag says. His coat's made of eleven people, and he's looking at you the way a tailor "
            "does. \"I only want to see how it hangs.\"")
    PHASE_LINES = ("\"That one,\" says Skorrag, and he holds his thumb up to measure.",
                   "Skorrag throws the thumb rule away and takes a knife in each hand.")
    MECHS = [M("vuln", "Flensing Knife", every=2, first=1, per=0.05, cap=6, power=1.1, spill=0.3),
             M("row", "Tanning Acid", every=5, first=2, turns=2, power=0.5, school="nature"),
             M("slow", "Hide Hook", every=6, first=4, at="healer", power=40, turns=5, dot=0.05, dispel="magic")]
    SHORT = {"name": "Measured For It", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Out of His Coat",
             "fights": True, "job": "4 different people each have to get a hand on the hide"}
    HANDS, LOST = 4, 0.2
    NORMAL = {"hands": HANDS, "lost": LOST}
    ATLAS = (("Measured For It", "At 66% and 33% health, for up to 3 turns, he takes the hide off whoever was last given "
                                 "a shield or a guard and wears it, and takes 80% less damage. Once "
                                 "{v:hands} different people have attacked the Stolen Hide it comes off, and he takes 30% "
                                 "more damage for 2 turns. If he keeps it, its owner loses {pct:lost} of their maximum health for the rest of the fight. "
                                 "Below 33% health, Flensing Knife lands every turn."),)

    def begin(self):
        self.covered = self.owner = None

    def due(self, m):
        return True if m.kind == "vuln" and self.phase >= 3 else super().due(m)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and _is_guard(ability) and target in self.engine.allies:
            self.covered = target
        t = target[0] if isinstance(target, (list, tuple)) and target else target
        if self.short is not None and ok and getattr(t, "_enc_role", None) == "short" and is_offensive(ability) \
                and actor in self.engine.allies:
            self.hands.add(actor)
            self._tug(t)

    def _need(self):
        return min(self.HANDS, len([a for a in self.allies() if not getattr(a, "is_pet", False)]))

    def _tug(self, hide):
        self.effect_on(hide, "fb_hide", f"{self.owner.name}'s: {len(self.hands)} of {self._need()} hands on it", 99, kind="buff")

    def short_done(self):
        return len(self.hands) >= self._need()

    def hint(self, out):
        super().hint(out)
        hide = self.adds("short")
        if self.short is not None and hide:
            out["mine"] = {a: hide[0] for a in self.allies() if a not in self.hands}
            out["leave"] = hide
            out["focus"] = [e for e in out["focus"] if e not in hide]

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        c = self.covered
        self.owner = c if c in self.allies() else random.choice(self.others(healer=True))
        self.hands = set()
        for m in self.summon("Stolen Hide", 1, role="short", hp=5.0, damage=0.0, row="front"):
            self._tug(m)
        self.say(f"One long cut, and Skorrag's wearing {self.owner.name}. \"There,\" he says. \"Hangs beautifully.\"")

    def short_won(self):
        self.clear_adds_of("short")
        self.say(f"The hide comes off Skorrag in one piece, and {self.owner.name} has it back.")

    def short_failed(self):
        self.clear_adds_of("short")
        o = self.owner
        if o.is_alive():
            self.effect_on(o, "fb_flayed", "Flayed", 999, stat_mods={"max_health_pct": -self.LOST})
            if hasattr(o, "_recalculate_derived_stats"):
                o._recalculate_derived_stats()
            o.current_health = min(o.current_health, o.health)
        self.say(f"Skorrag does the last button up. {o.name}'s hide is his now.")


@boss("Nahari, the Huntress Who Rises")
class Nahari(BluffBoss):
    """She dies three times. Each time she gets up she's hiding among her trophies, and only one of the three shapes is
    alive."""
    OPEN = ("Nahari pulls an arrow out of her own ribs and puts it on the string. \"Make it a good one,\" she says. "
            "\"The last lot couldn't.\"")
    PHASES = ()
    PHASE_SAYS = {3: "After she gets up the second time"}
    MECHS = [M("blow", "Aimed Shot", every=3, at="other", turns=2, power=0.55, answer="shield or guard them"),
             M("hold", "Snare", every=6, first=4, count=1, turns=1),
             M("blow", "Skinning Knife", phase=3, every=4, first=1, at="tank", turns=2, power=0.95,
               answer="defensive cooldown")]
    SHORT = {"name": "Three in the Trees", "turns": 3, "guard": 0.95, "reward": 0.3, "open": "Found Her",
             "job": "one of the three shapes is alive. Look at them, then attack that one"}
    TELLS = ("Breathing", "Bleeding", "Watching you")
    STILL = ("Glass eyes", "Full of straw", "Dust on it", "Nailed up", "Moth holes")
    RISE, DOWN, MARK, HOUND, FINDS, SHOT, VOLLEY, GRUDGE, LIVES = 0.4, 1, 0.25, 0.06, 3, 0.5, 0.5, 0.3, 2
    NORMAL = {"rise": RISE, "mark": MARK, "hound": HOUND, "finds": FINDS, "shot": SHOT, "volley": VOLLEY, "grudge": GRUDGE}
    ATLAS = (("Hunter's Mark", "1 person takes {pct:mark} more damage. It moves to somebody else every 4 turns."),
             ("Gets Up Again", "The first 2 times she dies, she gets up 1 turn later with {pct:rise} of her health. The "
                               "first time she brings 2 hounds with {hp:hound} health each, and they go for the healer. "
                               "The second time she draws her Skinning Knife."),
             ("She Remembers", "Whoever lands the killing blow deals {pct:grudge} less damage for the rest of the fight."),
             ("Three in the Trees", "Each time she gets up, she hides for up to 3 turns as 1 of 3 shapes. 2 are trophies "
                                    "and 1 is alive, and what's written under each one tells you which. Attack a trophy "
                                    "and she deals {dmg:shot} damage to the attacker. Land {v:finds} attacks on the "
                                    "live one and she takes 30% more damage for 2 turns. If you don't find her, everyone "
                                    "takes {dmg:volley} damage."))

    def begin(self):
        self.lives, self.down, self.killer, self.marked, self.found, self.real = self.LIVES, 0, None, None, 0, None
        if self.dark:
            self.lives += 1

    def boss_held(self):
        return self.down > 0 or super().boss_held()

    def not_over(self):
        if self.lives <= 0 or self.boss.is_alive():
            return False
        self.lives -= 1
        # counted on the party's turns, not hers: she's out of reach (another place) until she gets up
        self.down = self.DOWN * max(1, len(self.allies()))
        self.boss.current_health = 1
        for key in list(self.__dict__.get("_tele", {})):
            self.tele_cancel(key)
        self.boss._windup = None
        self.short = None
        for e in list(self.boss.active_effects):
            if getattr(e, "potency", 0) and str(getattr(e.effect_type, "value", "")) == "dot":
                self._strip(self.boss, e.effect_id)
        self.effect_on(self.boss, "fb_down", "Down", 99, kind="buff")
        self.put(self.boss, "down")
        k = self.killer
        if k is not None and k in self.engine.allies:
            self.effect_on(k, "fb_grudge", "She Remembers", 999, stat_mods={"damage_dealt_pct": -self.GRUDGE * 100})
            self.say(f"Nahari goes down, and she's looking at {k.name} when she does. She Remembers.")
        warn(self.engine, "fb_down", "Nahari's down. She won't stay down", self.DOWN)
        return True

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if not ok or not is_offensive(ability):
            return
        hit = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in hit:
            self.killer = actor
        if self.short is None or isinstance(target, (list, tuple)):
            return
        if target is self.real:
            self.found += 1
        elif getattr(target, "_enc_role", None) == "short":
            target.current_health = 0
            self.strike(actor, self.SHOT)
            self.say(f"It's a trophy, and the arrow comes from somewhere else. {actor.name} should have looked.")

    def tick(self, actor):
        super().tick(actor)
        if not self.down or actor not in self.allies() or getattr(actor, "is_pet", False):
            return
        self.down -= 1
        if self.down:
            warn(self.engine, "fb_down", "Nahari's down. She won't stay down",
                 -(-self.down // max(1, len(self.allies()))))
            return
        unwarn(self.engine, "fb_down")
        self._strip(self.boss, "fb_down")
        self.put(self.boss, None)
        self.boss.current_health = int(self.boss.max_health * self.RISE)
        self.phase = min(3, self.phase + 1)
        self.say("Nahari Gets Up Again. She was hoping that one would take.")
        self.start_short()

    def short_start(self):
        self.found = 0
        got = self.summon("A Shape in the Trees", 3, role="short", hp=5.0, damage=0.0, row="back")
        self.real = random.choice(got) if got else None
        still = random.sample(self.STILL, 3)
        for i, m in enumerate(got):
            self.effect_on(m, "fb_tell", random.choice(self.TELLS) if m is self.real else still[i], 99, kind="buff")

    def short_done(self):
        return self.found >= self.FINDS

    def short_won(self):
        self.clear_adds_of("short")
        self.say("That one bleeds. Nahari drops out of the trees with three of you to thank for it.")
        self._hounds()

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.VOLLEY, "physical", braced_halves=True)
        self.say("Nobody finds her, and she has all the time in the world to shoot.")
        self._hounds()

    def _hounds(self):
        if self.phase != 2 or self.__dict__.get("_loosed"):
            return
        self._loosed = True
        h = healer_of(self.engine, self.allies())
        for m in self.summon("Nahari's Hound", 2, role="hound", hp=self.HOUND, damage=0.7, row="front"):
            if h is not None:
                self.fixate(m, h)
        self.say("She whistles, and two hounds that have been dead as long as she has come out from behind the hides.")

    def sig(self):
        if self.every(4, 1):
            pool = [a for a in self.others(healer=True) if a is not self.marked]
            if self.marked is not None:
                self._strip(self.marked, "fb_mark")
            if pool:
                self.marked = random.choice(pool)
                self.effect_on(self.marked, "fb_mark", "Hunter's Mark", 99, stat_mods={"damage_taken_pct": self.MARK})
                warn(self.engine, "fb_mark", f"Hunter's Mark on {self.marked.name}: they take more damage", None,
                     self.marked, quiet=True)
        return False

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            out["focus"] = [self.real] if self.real is not None and self.real.is_alive() else []
            out["only"] = self.real
        hounds = self.adds("hound")
        if hounds:
            out["focus"] = hounds + out["focus"]
            t = tank_of(self.engine)
            loose = [h for h in hounds if self.engine._aggro.get(h) is not t]
            if loose:
                out["taunt"] = loose[0]


# ====================================================================== the ordinary dead
@boss("Risen Bluff-Guard")
class RisenBluffGuard(BluffTrash):
    """Still on duty. The fewer of them there are, the harder the last one holds."""
    HELLO = ("\"Password,\" says the {name}. It's been three years, and he doesn't know it either.",
             "The {name} salutes, and then he remembers which side he's on.")
    MECHS = [M("wall", "Last Post", every=6, first=3, turns=2, power=-0.4)]

    def lost(self, other):
        if other.name == self.boss.name:
            self.grow("fb_watch", "Double Watch", 30)
            self.say("The guard who's left takes the other one's half of the watch as well. Double Watch.")


@boss("Chain-Fed Hound")
class ChainFedHound(BluffTrash):
    """Two hounds on one chain. Kill one and the other's off it."""
    HELLO = ("There are two hounds on one chain, and they've never agreed about which way to pull it.",)
    MECHS = [M("stack", "Tangled", every=3, first=2, at="tank", cap=3, power=0.02, stat="haste", per=-5, dispel="magic")]

    def lost(self, other):
        if other.name == self.boss.name:
            self.effect_on(self.boss, "fb_loose", "Off the Chain", 999, kind="buff", stat_mods={"haste": 40})
            self.say("The chain goes slack, and the other hound works out that it's Off the Chain.")


@boss("Lift-Winder")
class LiftWinder(BluffTrash):
    """It winds, whatever's on the other end."""
    ELITE = True
    HELLO = ("\"Going up,\" says the {name}, and it starts turning a handle that isn't attached to anything.",)
    MECHS = [M("blow", "Counterweight", every=4, at="tank", turns=2, power=0.6, answer="defensive cooldown"),
             M("cast", "Wind Them In", every=6, first=3, effect="aoe", power=0.25, school="physical", window=4)]


@boss("Tanner's Flayer")
class TannersFlayer(BluffTrash):
    """An apprentice with a list of what the coat still needs."""
    HELLO = ("\"He needs a left sleeve,\" says the {name}, looking along the line of you.",
             "The {name} has a list. You're on it, under Lining.")
    MECHS = [M("stack", "Flaying Cut", every=2, at="tank", cap=4, power=0.02, dispel="magic")]

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and _is_guard(ability) and target in self.engine.allies and not self.__dict__.get("_fussed"):
            self._fussed = True
            self.grow("fb_spoiled", "You've Spoiled It", 25, 3)
            self.say(f"\"Don't cover it up,\" the Tanner's Flayer says. You've Spoiled It, whatever it was he wanted off {target.name}.")


@boss("Trophy Stalker")
class TrophyStalker(BluffTrash):
    """It hangs on its post like the rest of the trophies until somebody's looking the other way."""
    HELLO = ("One of the trophies blinks.", "You count the skins on the posts as you go by, and there's one too many.")
    MECHS = [M("blow", "Out of the Hides", every=4, first=1, at="back", turns=2, power=0.35, answer="brace")]

    def start(self):
        super().start()
        self.effect_on(self.boss, "fb_still", "Hanging Very Still", 2, kind="buff", stat_mods={"damage_taken_pct": -0.6})


@boss("Risen Huntsman")
class RisenHuntsman(BluffTrash):
    """He calls the shot, and everything else on his side takes it."""
    HELLO = ("\"That one,\" says the {name}, and everything on the rise looks at the same person.",)
    MECHS = []

    def tick(self, actor):
        super().tick(actor)

    def boss_turn(self):
        if self.every(4, 1):
            t = self.target("other")
            if t is not None:
                self.effect_on(t, "fb_called", "Called", 3, stat_mods={"damage_taken_pct": 0.3}, dispel="magic")
                for e in self.kin():
                    self.engine._aggro[e] = t
                self.say(f"The Risen Huntsman calls {t.name}, and the rest of them turn round.")
        return super().boss_turn()

    def hint(self, out):
        super().hint(out)
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_called")]


@boss("Hide-Laden Kodo")
class HideLadenKodo(BluffTrash):
    """It's carrying hides, and when it goes down they get off."""
    ELITE = True
    HELLO = ("The {name} has a week's hides on its back, and one of them's holding on.",)
    MECHS = [M("row", "Rolling Charge", every=4, first=2, turns=2, power=0.4, row="front")]

    def last_words(self):
        for m in self.summon("Hide With Nobody In It", 2, role="hide", hp=0.3, damage=0.7, row="front"):
            self.effect_on(m, "fb_empty", "Nobody In It", 99, kind="buff")
        self.say("The kodo goes over, the straps go, and two of the hides stand up on their own.")

    def not_over(self):
        if not self.__dict__.get("_gone"):
            self._gone = True
            self.last_words()
            return bool(self.engine.living_enemies())
        return False


@boss("Drowned Seer")
class DrownedSeer(BluffTrash):
    """It tells you who's next, and it's right unless somebody does something about it."""
    HELLO = ("\"You go left,\" the {name} tells you. \"Then you go down.\"",
             "The {name} already looks sorry about how this went.")
    MECHS = [M("doom", "I Saw You Fall", every=5, first=1, at="other", turns=3, power=0.5, spill=0.3, school="frost", dispel="magic")]


@boss("Strung Wailer")
class StrungWailer(BluffTrash):
    """They're all on the same string. Whatever hurts one is shared out along it."""
    HELLO = ("The wailers are strung together at the wrist, and when one of them turns to look at you they all do.",)
    MECHS = [M("cast", "All Together", every=5, first=2, effect="aoe", power=0.25, school="shadow", window=4)]

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        others = [e for e in self.kin() if e.name == self.boss.name]
        if ok and others and is_offensive(ability) and target is self.boss and self.boss.is_alive():
            back = int(self.boss.max_health * 0.03 * len(others))
            self.boss.heal(back)

    def lost(self, other):
        if other.name == self.boss.name and not self.engine.__dict__.get("_slack"):
            self.engine._slack = True
            self.say("One end of the string goes slack. The wailer on the other end keeps pulling at it.")


@boss("Pool Crawler")
class PoolCrawler(BluffTrash):
    """It lived in the pools before they were drained, and it's thirsty."""
    HELLO = ("The {name} licks the wall where the water used to be, and then it smells yours.",)
    MECHS = [M("drain", "Thirsty", every=4, first=2, at="lowest", power=0.2, school="nature")]


@boss("Mourner-in-Chains")
class MournerInChains(BluffTrash):
    """It stops for the dead. Then it gets up."""
    ELITE = True
    HELLO = ("The {name} is saying somebody's name over and over, and it's nearly yours.",)
    MECHS = [M("blow", "Grief With a Chain On", every=4, first=2, at="tank", turns=2, power=0.6, answer="defensive cooldown")]

    def start(self):
        super().start()
        self.kneel = 0

    def lost(self, other):
        self.kneel = 1
        self.say("The Mourner-in-Chains stops, and gets down on its knees by the one you've killed.")

    def boss_turn(self):
        if self.kneel:
            self.kneel = 0
            n = self._n = self.__dict__.get("_n", 0) + 1
            self.grow("fb_grief", f"Grief x{n}", 50 * n)
            return True
        return super().boss_turn()


@boss("Rootbound Elder")
class RootboundElder(BluffTrash):
    """He thinks you're here for the lesson, and he'll know if you haven't been listening."""
    HELLO = ("\"Sit down, all of you,\" says the {name}. \"We were doing roots.\"",)
    MECHS = [M("cast", "The Lesson", every=5, first=1, effect="silence", turns=1, window=5, school="nature")]


@boss("Grasping Root")
class GraspingRoot(BluffTrash):
    """The tree's hands. They let go of the dead ones."""
    HELLO = ("The roots have hold of a boot. They put it down when they see yours.",)
    MECHS = [M("hold", "Got You", every=5, first=2, count=1, turns=1)]


@boss("Wheel-Hand")
class WheelHand(BluffTrash):
    """It works the Engine, it's paid by the turn, and it isn't stopping for you."""
    ELITE = True
    HELLO = ("\"Mind the wheel,\" says the {name}, without stopping. \"We've not had an accident in three days.\"",)
    MECHS = [M("ramp", "Behind on the Count", per=6, cap=8),
             M("soak", "Mind Your Backs", every=6, first=3, turns=2, power=0.9)]


@boss("Heartwood Hulk")
class HeartwoodHulk(BluffTrash):
    """What was left over when they'd finished the tree. Something's nesting in it."""
    ELITE = True
    HELLO = ("The {name} is made of what they had left over, and they had a lot of arms left over.",)
    MECHS = [M("row", "Falling Branch", every=4, first=1, turns=2, power=0.42)]


@boss("Chieftain's Guard")
class ChieftainsGuard(BluffTrash):
    """The chieftain's own. They're proud of how well he's looking."""
    HELLO = ("\"The chieftain's resting,\" says the {name}, and something up the stair laughs for a long time.",
             "\"He's never looked better,\" says the {name}.")
    MECHS = [M("blow", "For Cairne", every=4, first=2, at="tank", turns=2, power=0.5, answer="defensive cooldown")]

    def lost(self, other):
        if not [e for e in self.kin() if e.name == self.boss.name]:
            self.grow("fb_alone", "Nobody Else on the Stair", 50)
            self.say("The last of the guard backs up onto the stair. There's Nobody Else on the Stair, and he won't be moved off it.")


@boss("Butcher's Boy")
class ButchersBoy(BluffTrash):
    """He's learning, and he's proud of it. Every cut's better than the last one."""
    HELLO = ("\"He said I could do this one,\" says the {name}.",
             "The {name} holds the cleaver the wrong way round, looks at it, and turns it over.")
    MECHS = [M("ramp", "Getting Better", per=8, cap=6)]

    def last_words(self):
        if not [e for e in self.kin() if e.name == self.boss.name]:
            self.say("\"Don't tell him,\" says the Butcher's Boy.")


@boss("Hook Novice")
class HookNovice(BluffTrash):
    """She counts under her breath. If she gets to the end, somebody's finished."""
    HELLO = ("The {name} is counting stitches under her breath. She's lost count, and she looks up to see who's to blame.",)
    MECHS = [M("cast", "The Last Stitch", every=5, first=1, effect="heal", power=0.25, window=5, school="shadow"),
             M("spread", "A Loose Thread", every=4, first=2, power=0.03, dispel="magic")]


@boss("Rack Brute")
class RackBrute(BluffTrash):
    """The rack's on its back, and everything on it has a name on a label."""
    ELITE = True
    HELLO = ("The {name} turns round so you can see the rack. There are labels, and there's a blank one.",)
    MECHS = [M("blow", "Written In", every=4, first=1, at="other", turns=2, power=0.55, answer="shield or guard them"),
             M("wall", "Behind the Rack", every=6, first=3, turns=2, power=-0.4)]


# ====================================================================== shared by the higher rises
def _healing(ability):
    return getattr(ability, "effect_type", "") in ("heal", "hot", "heal_over_time", "group_heal", "damage_and_heal")


class Tracker(BluffBoss):
    """Adds what a few of them need: who's done the most damage lately, and hands that hold people."""

    def begin(self):
        self.done, self._was_total, self.held = {}, self._total(), []

    def _total(self):
        return sum(max(0, e.current_health) for e in self.engine.enemies)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        now = self._total()
        if ok and actor in self.engine.allies and now < self._was_total:
            self.done[actor] = self.done.get(actor, 0) + self._was_total - now
        self._was_total = now

    def tick(self, actor):
        super().tick(actor)
        self._was_total = self._total()
        self._let_go()

    def busiest(self, pool=None):
        """Whoever's done the most damage since the count last started, the tank aside."""
        pool = pool or [a for a in self.others(healer=True)]
        return max(pool, key=lambda a: self.done.get(a, 0)) if pool else None

    def grab(self, n, creature, hp, dot=0.0, label="Held", turns=3):
        """Hands: each holds one person until it's killed, a magic dispel takes it off, or it lets go."""
        pool = [a for a in self.others() if not any(a is h[0] for h in self.held)]
        for a in random.sample(pool, min(n, len(pool))):
            self.effect_on(a, "fb_held", label, turns, is_stun=True, dispel="magic", kind="dot" if dot else "debuff",
                           potency=self.set_damage(dot) if dot else 0)
            for m in self.summon(creature, 1, role="hand", hp=hp, damage=0.0, row="front"):
                self.effect_on(m, "fb_grip", f"Holding {a.name}", 99, kind="buff")
                self.held.append((a, m))
        return self.held

    def _let_go(self):
        for a, m in list(self.held):
            if not m.is_alive() or not a.is_alive() or not self.effect(a, "fb_held"):
                if m.is_alive():
                    m.current_health = 0
                self._strip(a, "fb_held")
                self.held.remove((a, m))

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for _a, m in self.held if m.is_alive()]
        out["dispel"] += [(a, "magic") for a, _m in self.held]


# ====================================================================== the Spirit Rise
@boss("Oroken, the Strung Shaman")
class Oroken(BluffBoss):
    """Four totems wake one at a time and each changes the fight until it's killed. At half, healing him hurts him."""
    OPEN = ("Four totems hang in the air with chains between them, and the shaman's strung up in the middle where the chains "
            "cross. \"I asked them to let me down,\" Oroken says. \"They're thinking about it.\"")
    PHASES = (0.5, 0.25)
    PHASE_LINES = ("The totems swing over all at once, and up goes down.",
                   "The last of the totems wake together, and Oroken's chains sing.")
    MECHS = [M("blow", "Earth Shock", every=4, first=1, at="tank", turns=2, power=0.9, school="nature",
               answer="defensive cooldown"),
             M("blow", "Chain Lightning", every=4, first=3, at="other", turns=2, power=0.5, splash=0.25, school="nature",
               answer="everyone in their row braces"),
             M("cast", "Healing Rain", every=6, first=5, effect="heal", power=0.05, window=5)]
    SHORT = {"name": "The World Turned Over", "turns": 2, "guard": 0.0, "reward": 0.0, "fights": True,
             "job": "healing him hurts him. Your own heals still work on each other"}
    TOTEMS = {"Totem of Cinders": "fire", "Totem of Drowning": "water", "Totem of Grinding": "earth", "Totem of Howling": "air"}
    TOTEM_HP, EVERY, BURN, SLOW, GRIND, TURNED = 0.05, 6, 0.045, 30, 25, 2.0
    NORMAL = {"totem": TOTEM_HP, "burn": BURN, "slow": SLOW, "grind": GRIND}
    ATLAS = (("The Four Totems", "Every 6 turns another totem wakes, with {hp:totem} health. Cinders deals {dmg:burn} Fire "
                                 "damage to everyone each turn. Drowning slows everyone by {v:slow}%. Grinding makes him deal "
                                 "{v:grind}% more damage. Howling gives him a second attack each turn. Killing a totem ends it. "
                                 "Below 25% health they wake 2 at a time."),
             ("The World Turned Over", "At 50% health, for 2 turns, healing him damages him for double the amount. Everything "
                                       "else works as usual. Party members can target him with heals."))

    def begin(self):
        self.order = list(self.TOTEMS)
        random.shuffle(self.order)
        self.next = 0

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.boss._heal_hurts = self.TURNED

    def short_done(self):
        return False

    def _end_short(self, won):
        self.boss._heal_hurts = 0
        super()._end_short(True)
        self.say("The totems swing back, and Oroken's the right way up again, for what that's worth.")

    def end(self, victory):
        self.boss._heal_hurts = 0
        super().end(victory)

    def _wake(self):
        up = {m.name for m in self.adds("totem")}
        for _ in range(4):
            name = self.order[self.next % 4]
            self.next += 1
            if name not in up:
                self.summon(name, 1, role="totem", hp=self.TOTEM_HP, damage=0.0, row="back")
                self.say(f"One of The Four Totems opens its eyes: the {name}.")
                return

    def sig(self):
        up = {self.TOTEMS[m.name] for m in self.adds("totem")}
        if "fire" in up:
            self.hit_all(self.BURN, "fire")
        for a in self.allies() if "water" in up else ():
            self.effect_on(a, "fb_drown", "Totem of Drowning", 2, stat_mods={"haste": -self.SLOW})
        if "earth" in up:
            self.effect_on(self.boss, "fb_grind", "Totem of Grinding", 2, kind="buff", stat_mods={"damage_dealt_pct": self.GRIND})
        if "air" in up:
            self.swing()
        if self.every(self.EVERY, 2):
            self._wake()
            if self.phase >= 3:
                self._wake()
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("totem")
        if self.short is not None:
            out["mend_foe"] = self.boss


@boss("The Vision-Drinker")
class VisionDrinker(BluffBoss):
    """Gazes, loose eyes and a drink. Twice it says what each of you is going to do, and you do something else."""
    OPEN = ("It's got its face in the last of the Pools of Vision, and it takes a while to notice you, considering how many eyes "
            "it has.")
    PHASE_LINES = ("Every eye on it closes, and then they all open on you. \"Seen it,\" says the Vision-Drinker.",
                   "The Vision-Drinker stops blinking.")
    MECHS = [M("row", "Gaze", every=5, first=2, turns=2, power=0.45, school="arcane", stun=True),
             M("blow", "Swallow", every=4, first=1, at="tank", turns=2, power=0.8, answer="defensive cooldown")]
    SHORT = {"name": "It's Already Seen This", "turns": 3, "guard": 0.8, "reward": 0.0,
             "job": "it's named the move each of you is about to make. Use a different one"}
    EYE_HP, EYES, DRY, SIP, STUNG, FED = 0.03, 6, 30, 0.15, 0.08, 0.13
    NORMAL = {"eye": EYE_HP, "dry": DRY, "sip": SIP, "stung": STUNG, "fed": FED}
    ATLAS = (("Loose Eyes", "Every 6 turns 2 eyes with {hp:eye} health drop off it and attack on their own."),
             ("Long Drink", "Magic. Every 5 turns, 1 person deals {v:dry}% less damage and healing until it's dispelled, and "
                            "loses {pct:sip} of their mana."),
             ("It's Already Seen This", "At 66% and 33% health it writes the last move each person used over their head. "
                                        "Everyone who uses a different move on their next turn makes it take {pct:stung} more "
                                        "damage for 3 turns. Everyone who repeats theirs makes it deal {dmg:fed} Arcane damage "
                                        "to the whole party. Below 33% health it Gazes every 3 turns."))

    def begin(self):
        self.last, self.seen, self.fooled, self.fed = {}, {}, 0, 0

    def due(self, m):
        return self.every(3) if m.name == "Gaze" and self.phase >= 3 else super().due(m)

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.seen, self.fooled, self.fed = {}, 0, 0
        for a in self.allies():
            if getattr(a, "is_pet", False) or a not in self.last:
                continue
            aid, name = self.last[a]
            self.seen[a] = aid
            self.effect_on(a, "fb_seen", f"Seen: {name}", 99)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if not ok or ability is None:
            return
        aid = getattr(ability, "ability_id", None)
        if self.short is not None and actor in self.seen:
            same = self.seen.pop(actor) == aid
            self._strip(actor, "fb_seen")
            if same:
                self.fed += 1
                self.say(f"{actor.name} does exactly what it said, and it drinks that too. It's Already Seen This.")
            else:
                self.fooled += 1
                self.say(f"It hadn't seen {actor.name} do that. An eye bursts.")
        self.last[actor] = (aid, getattr(ability, "name", "that"))

    def short_done(self):
        return not any(a.is_alive() for a in self.seen)

    def _end_short(self, won):
        for a in list(self.seen):
            self._strip(a, "fb_seen")
            if a.is_alive():
                self.fed += 1                       # stood there and did nothing, which it had seen as well
        self.seen = {}
        super()._end_short(won)
        if self.fooled:
            self.effect_on(self.boss, "raid_open", f"Didn't See That x{self.fooled}", 3,
                           stat_mods={"damage_taken_pct": self.STUNG * self.fooled})
        if self.fed:
            self.hit_all(self.FED * self.fed, "arcane")

    def sig(self):
        if self.every(self.EYES, 3) and len(self.adds("eye")) < 4:
            self.summon("Loose Eye", 2, role="eye", hp=self.EYE_HP, damage=0.6, row="back")
            self.say("Two Loose Eyes drop off it and go looking for somebody.")
            return True
        if self.every(5, 4):
            t = self.pick(self.others())
            if t is not None:
                if getattr(t, "mana", 0):
                    t.current_mana = max(0, t.current_mana - int(t.mana * self.SIP))
                self.effect_on(t, "fb_drink", "Long Drink", 6, dispel="magic",
                               stat_mods={"damage_dealt_pct": -self.DRY, "healing_done_pct": -self.DRY})
                self.say(f"The Vision-Drinker takes a Long Drink out of {t.name}.")
                return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("eye")
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_drink")]
        if self.short is not None:
            out["not"] = dict(self.seen)


@boss("The Mourning Mother")
class MourningMother(Tracker):
    """Her weeping grows until somebody's gone inside the cloak and stopped it."""
    OPEN = ("She's crying, very quietly, and she has more arms than anybody should. All of them open when she sees you. "
            "\"There you are,\" says the Mourning Mother.")
    PHASE_LINES = ("\"Come here,\" she says, and one of you is already inside the cloak.",
                   "\"You're cold,\" she says. The cloak opens again.")
    MECHS = [M("blow", "Great Arms", every=4, first=1, at="tank", turns=2, power=0.95, answer="defensive cooldown"),
             M("row", "All Her Arms", every=6, first=5, turns=2, power=0.4)]
    SHORT = {"name": "Come Here", "turns": 3, "guard": 0.3, "reward": 0.0, "fights": True,
             "job": "whoever's in the cloak attacks what's in there with them, twice"}
    WEEP, GROWS, HAND, KEPT, BLOWS, INSIDE, HELD, WON = 0.03, 0.004, 0.028, 0.05, 2, 0.2, 0.5, 0.06
    NORMAL = {"weep": WEEP, "grows": GROWS, "hand": HAND, "kept": KEPT, "blows": BLOWS, "inside": INSIDE, "held": HELD, "won": WON}
    ATLAS = (("Weeping", "Every turn everyone takes {dmg:weep} Shadow damage, and {dmg:grows} more each turn. Below 20% health "
                         "it deals double."),
             ("Reaching Hands", "Every 6 turns, 2 people are held for up to 3 turns by hands with {hp:hand} health each. Kill "
                                "the hand or dispel the hold (Magic)."),
             ("The Kept", "Every 8 turns, 2 of the dead she's kept come out of the cloak with {hp:kept} health each."),
             ("Come Here", "At 66% and 33% health, for up to 3 turns, 1 person is inside her cloak with one of the dead, which "
                           "deals {dmg:inside} damage to them a turn. Heals still reach them. If they land {v:blows} attacks "
                           "on it, she loses {pct:won} of her health and Weeping starts again. If not, they take {dmg:held} "
                           "damage."))

    def begin(self):
        super().begin()
        self.tears, self.inside, self.blows = 0, None, 0

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        pool = [a for a in self.others(healer=True) if not self.effect(a, "fb_held")]
        self.inside, self.blows = random.choice(pool or self.others(healer=True)), 0
        self._strip(self.inside, "fb_held")
        self.put(self.inside, "cloak")
        for m in self.summon("The One She Held Longest", 1, role="short", hp=5.0, damage=0.0, row="front"):
            self.put(m, "cloak")
        self.say(f"{self.inside.name} goes into the dark of the cloak, and there's somebody in there already.")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and actor is self.inside and is_offensive(ability):
            self.blows += 1

    def short_done(self):
        return self.blows >= self.BLOWS or not self.inside.is_alive()

    def short_turn(self):
        super().short_turn()
        if self.inside.is_alive():
            self.strike(self.inside, self.INSIDE, "shadow")

    def _end_short(self, won):
        self.clear_adds_of("short")
        self.put(self.inside, None)
        super()._end_short(won and self.blows >= self.BLOWS)

    def short_won(self):
        self.tears = 0
        self.boss.current_health = max(1, self.boss.current_health - int(self.boss.max_health * self.WON))
        self.say(f"{self.inside.name} cuts a way out of the cloak, and for a moment she stops crying. She looks at the hole.")

    def short_failed(self):
        if self.inside.is_alive():
            self.strike(self.inside, self.HELD, "shadow")
        self.say(f"She lets {self.inside.name} go in the end. She held on very tight.")

    def sig(self):
        self.tears += 1
        self.hit_all((self.WEEP + self.GROWS * self.tears) * (2 if self.hp() < 0.2 else 1), "shadow")
        warn(self.engine, "fb_weep", f"Weeping x{self.tears}", None, quiet=True)
        if self.every(6, 3):
            self.grab(2, "Reaching Hand", self.HAND)
            self.say("Hands come up out of the ground and take hold: Reaching Hands.")
            return True
        if self.every(8, 6):
            self.summon("One of the Kept", 2, role="kept", hp=self.KEPT, damage=0.6, row="front")
            self.say("The cloak opens, and two of The Kept come out to see who it is.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("kept")


# ====================================================================== the Elder Rise
@boss("The Choir of Elders")
class ChoirOfElders(BluffBoss):
    """Four old druids in one robe. Two casts worth interrupting, and a song that has to be broken before its fourth note."""
    OPEN = ("Four old druids, one robe. They're humming, and none of them's humming the same thing. \"Sit,\" says one of them. "
            "\"We're nearly in tune.\"")
    PHASES = (0.66, 0.33, 0.25)
    PHASE_LINES = ("All four of them breathe in together.", "They breathe in again, and the tree breathes in with them.",
                   "One of the four stops singing. He looks at his hands, and then at you, and he starts to mend you instead.")
    MECHS = [M("blow", "Claws", every=4, first=1, at="tank", turns=2, power=1.1, answer="defensive cooldown"),
             M("cast", "Roots", every=5, first=2, effect="sleep", count=2, turns=2, window=5, school="nature"),
             M("cast", "Mending", every=6, first=5, effect="heal", power=0.05, window=5, school="nature")]
    SHORT = {"name": "The Old Song", "turns": 4, "guard": 0.5, "reward": 0.3, "open": "Out of Tune",
             "job": "interrupt two notes before the fourth"}
    NOTES = ("Root", "Trunk", "Branch", "Leaf")
    FLASH, BURN, CHORD, KIND, HUM, NEED = 0.34, 0.055, 0.75, 0.12, 0.12, 2
    NORMAL = {"flash": FLASH, "burn": BURN, "chord": CHORD, "kind": KIND, "hum": HUM, "need": NEED}
    ATLAS = (("Moonfire", "Magic. Every 3 turns, {dmg:flash} Arcane damage to 2 people and {dmg:burn} a turn for 4 turns."),
             ("The Old Song", "At 66% and 33% health the four of them sing 1 note a turn and take 50% less damage. Each note "
                              "deals {dmg:hum} Nature damage to everyone. Interrupt {v:need} notes and they take 30% more damage "
                              "for 2 turns. If the fourth note sounds first, everyone takes {dmg:chord} Nature damage."),
             ("One Remembers", "Below 25% health, one of them heals the party member with the least health for {pct:kind} of it "
                               "each turn."))

    def begin(self):
        self.note = 0

    def on_phase(self, phase):
        if phase in (2, 3):
            self.start_short()

    def short_start(self):
        self.note, self.broken = 0, 0
        self.gather("The Old Song", window=999)
        self.track("The Old Song", self.NOTES, 0, bad=(3,))

    def short_done(self):
        """A note's been cut off if the cast's gone. The other three pick the song back up until NEED of them have been."""
        if self.casting() is None:
            self.broken += 1
            if self.broken < self.NEED:
                self.say("One voice stops. The other three don't, and they pick the song straight back up.")
                self.gather("The Old Song", window=999)
        return self.broken >= self.NEED

    def short_turn(self):
        self.note += 1
        self.hit_all(self.HUM, "nature")
        self.track("The Old Song", self.NOTES, min(self.note, 3), bad=(3,))

    def _end_short(self, won):
        won = won and self.broken >= self.NEED
        self.boss._windup = None
        self.track()
        super()._end_short(won)

    def short_won(self):
        self.say("A second voice drops out, and the two that are left can't find where they were.")

    def short_failed(self):
        self.hit_all(self.CHORD, "nature", braced_halves=True)
        self.say("The fourth note sounds, and everything that was ever planted here hears it.")

    def sig(self):
        if self.phase >= 4:
            t = min(self.allies(), key=lambda a: a.current_health / max(1, a.health))
            t.heal(int(t.health * self.KIND))
            self.say(f"One Remembers, and he puts a hand on {t.name}.")
        if self.every(3, 2) and not self.casting():
            two = random.sample(self.others(healer=True), min(2, len(self.others(healer=True))))
            for t in two:
                self.strike(t, self.FLASH, "arcane")
                self.effect_on(t, "fb_moonfire", "Moonfire", 4, kind="dot", potency=self.set_damage(self.BURN), school="arcane",
                               dispel="magic")
            if two:
                self.say(f"Moonfire comes down on {' and '.join(t.name for t in two)}.")
            return bool(two)
        return False

    def hint(self, out):
        super().hint(out)
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_moonfire")]


@boss("The Ancestor-Engine")
class AncestorEngine(BluffBoss):
    """A wheel. Twice it stops spinning, and every attack on it knocks it on one more notch."""
    OPEN = ("They've made a wheel out of the ancestors. It's turning, and every time it comes round one of them says something, "
            "and every time it's the same thing.")
    PHASE_LINES = ("The Engine throws its brake, and the whole wheel starts to run down.",
                   "The brake goes on again. Something in there has started to crack.")
    MECHS = [M("blow", "Crush", every=4, first=1, at="tank", turns=2, power=1.2, answer="defensive cooldown"),
             M("row", "Loose Chains", every=5, first=3, turns=2, power=0.7, row="back")]
    SHORT = {"name": "The Wheel", "turns": 3, "guard": 0.8, "reward": 0.0,
             "job": "every attack on the wheel moves it on one. Stop it on Breath"}
    SPOKES = ("Bone", "Hoof", "Breath", "Horn", "Black Sun")
    GOOD, WORST = 2, 4
    BOUND, GRACE, FEEDS, GRIND, SUN, BREATH, ROUND = 0.055, 3, 15, 0.5, 0.85, 0.4, 0.26
    NORMAL = {"bound": BOUND, "grace": GRACE, "feeds": FEEDS, "grind": GRIND, "sun": SUN, "breath": BREATH, "round": ROUND}
    ATLAS = (("Bound Ancestor", "Every 6 turns an ancestor with {hp:bound} health comes off the wheel. Kill it within {v:grace} of "
                                "the Engine's turns or the wheel takes it back, and the Engine deals {v:feeds}% more damage "
                                "for the rest of the fight."),
             ("The Wheel", "At 66% and 33% health the wheel stops being the Engine's for 3 turns. It shows the spoke it's on, and "
                           "each attack on it moves it 1 spoke. After 3 turns, Bone, Hoof and Horn deal {dmg:grind} damage "
                           "to everyone, Black Sun deals {dmg:sun}, and Breath heals everyone for {pct:breath} of their health."),
             ("Round Again", "Every 3 turns the wheel comes round and deals {dmg:round} damage to everyone."),
             ("A Broken Spoke", "Below 20% health it deals 20% more damage."))

    def begin(self):
        self.at, self.fedup, self.bound = 0, 0, []

    def on_phase(self, phase):
        self.start_short()

    def _show(self):
        self.track("The Wheel", self.SPOKES, self.at, bad=[i for i in range(5) if i != self.GOOD])

    def short_start(self):
        self.at = random.choice([i for i in range(5) if i != self.GOOD])
        self.summon("The Wheel Itself", 1, role="short", hp=5.0, damage=0.0, row="front")
        self._show()

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        t = target[0] if isinstance(target, (list, tuple)) and target else target
        if self.short is not None and ok and getattr(t, "_enc_role", None) == "short" and is_offensive(ability):
            self.at = (self.at + 1) % 5
            self._show()

    def short_done(self):
        return False

    def _end_short(self, won):
        self.clear_adds_of("short")
        self.track()
        super()._end_short(self.at == self.GOOD)

    def short_won(self):
        for a in self.allies():
            a.heal(int(a.health * self.BREATH))
        self.say("The Wheel stops on Breath, and for once all of the ancestors breathe out together.")

    def short_failed(self):
        self.hit_all(self.SUN if self.at == self.WORST else self.GRIND, "physical", braced_halves=True)
        self.say(f"The Wheel stops on {self.SPOKES[self.at]}.")

    def sig(self):
        if self.crossed(0.2, "spoke"):
            self.effect_on(self.boss, "fb_spoke", "A Broken Spoke", 999, kind="buff", stat_mods={"damage_dealt_pct": 20})
        if self.every(3, 1):
            self.hit_all(self.ROUND, "physical")
            self.say("The wheel comes round again, and nobody's out of its way.")
        for row in list(self.bound):
            row[1] -= 1
            if not row[0].is_alive():
                self.bound.remove(row)
            elif row[1] <= 0:
                self.bound.remove(row)
                row[0].current_health = 0
                self.fedup += 1
                self.effect_on(self.boss, "fb_fed", f"Fed x{self.fedup}", 999, kind="buff",
                               stat_mods={"damage_dealt_pct": self.FEEDS * self.fedup})
                self.say("The chain goes tight, and the wheel has its Bound Ancestor back.")
        if self.every(6, 2):
            for m in self.summon("Bound Ancestor", 1, role="bound", hp=self.BOUND, damage=0.6, row="front"):
                self.bound.append([m, self.GRACE + 1])
            self.say("A spoke swings down and lets go. The Bound Ancestor on it can't stop itself, and it's sorry.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [r[0] for r in self.bound]
        if self.short is not None:
            wheel = self.adds("short")
            out["focus"] = wheel if self.at != self.GOOD else [e for e in out["focus"] if e not in wheel]
            out["leave"] = [] if self.at != self.GOOD else wheel


@boss("Neyani Gloomwalker, the Unbloomed")
class Neyani(BluffBoss):
    """She makes the party choose who she's going to kill, and then she tries to."""
    OPEN = ("She's grown into the dead tree, or it's grown into her. There's a flower on every branch, and none of them has "
            "opened. \"You came up the stairs,\" says Neyani. \"Nobody comes up the stairs.\"")
    PHASES = (0.5, 0.2)
    PHASE_LINES = ("Neyani lets go of everybody at once, and looks along the line of you.",
                   "Every bud on the tree opens, all together, and it's the worst thing you've ever seen a flower do.")
    MECHS = [M("row", "Creeping Roots", every=5, first=2, turns=2, power=0.45, school="nature", roots=2)]
    SHORT = {"name": "Choose", "turns": 3, "guard": 0.3, "reward": 0.3, "open": "Worn Out",
             "job": "keep the one you chose alive"}
    CAP, BURST, SPILL, BUD, MENDS, HUNT, RAGE, BLOOM = 4, 1.0, 0.28, 0.035, 0.015, 0.33, 40, 0.06
    NORMAL = {"cap": CAP, "burst": BURST, "spill": SPILL, "bud": BUD, "mends": MENDS, "hunt": HUNT, "rage": RAGE, "bloom": BLOOM}
    ATLAS = (("Thorns", "Magic. Every 2 turns the tank gains a stack. At {v:cap} stacks they burst for {dmg:burst} Nature damage "
                        "to the tank and {dmg:spill} to the rest of the front row."),
             ("Buds", "Every 6 turns, 2 buds with {hp:bud} health each open on her. Each one heals her for 1.5% of her health a "
                      "turn."),
             ("Choose", "Once, at 50% health, she makes you pick who she marks, and it can't be the tank. For 3 turns she leaves "
                        "the tank and deals {dmg:hunt} damage a turn to that person, and she can't be taunted. If they live, "
                        "she takes 30% more damage for 2 turns. If they die, she deals {v:rage}% more damage for the rest of "
                        "the fight."),
             ("In Bloom", "Below 20% health, everyone takes {dmg:bloom} Nature damage every turn."))

    def begin(self):
        self.chosen, self.thorns, self.waiting = None, 0, False

    def start(self):
        super().start()
        self.dark_once = self.dark                    # Darkened or not, she only asks once
        if self.dark:
            self._crossed_dark = True

    def on_phase(self, phase):
        if phase != 2:
            return
        pool = [a for a in self.others(healer=True) if not getattr(a, "is_pet", False)]
        best = max(pool, key=lambda a: a.current_health)
        self.ask("Which one?", "Neyani will mark whoever you name and try to kill them. Keep them alive and she'll stop.",
                 pool, self._chose, best)

    def _chose(self, who):
        self.chosen = who
        self.say(f"\"That one,\" says Neyani, and she puts a hand flat on the ground. Roots come up round {who.name}. Choose, "
                 "she said, and you have.")
        self.effect_on(who, "fb_chosen", "Chosen", 99)
        self.start_short()

    def short_done(self):
        return not self.chosen.is_alive()

    def short_turn(self):
        if self.chosen.is_alive():
            self.strike(self.chosen, self.HUNT, "nature")
            warn(self.engine, "fb_chosen", f"Neyani's after {self.chosen.name}: keep them alive", self.short, self.chosen)

    def _end_short(self, won):
        unwarn(self.engine, "fb_chosen")
        self._strip(self.chosen, "fb_chosen")
        super()._end_short(self.chosen.is_alive())

    def short_won(self):
        self.say(f"Neyani stops. {self.chosen.name}'s still standing, and she looks at them for a long time.")

    def short_failed(self):
        self.effect_on(self.boss, "fb_rage", "Nothing Left to Lose", 999, kind="buff", stat_mods={"damage_dealt_pct": self.RAGE})
        self.say(f"{self.chosen.name} goes down, and something in Neyani that was holding still lets go.")

    def sig(self):
        for b in self.adds("bud"):
            self.boss.heal(int(self.boss.max_health * self.MENDS))
        if self.phase >= 3:
            self.hit_all(self.BLOOM, "nature")
        if self.every(2, 1):
            t = tank_of(self.engine) or self.pick()
            if t is None:                                # the bloom took the last of them
                return True
            e = self.effect(t, "fb_thorns")
            n = (getattr(e, "_layers", 0) if e else 0) + 1
            if n >= self.CAP:
                self._strip(t, "fb_thorns")
                unwarn(self.engine, "fb_thorns")
                self.say(f"The Thorns in {t.name} burst.")
                self.strike(t, self.BURST, "nature")
                self.hit_all(self.SPILL, "nature", braced_halves=True,
                             pool=[a for a in self.allies() if a is not t and _row(a) == _row(t)])
                return True
            e = self.effect_on(t, "fb_thorns", f"Thorns x{n}", 99, dispel="magic")
            if e is not None:
                e._layers = n
            warn(self.engine, "fb_thorns", f"Thorns x{n} on {t.name}: they burst at {self.CAP}. Dispel them", None, t)
        if self.every(6, 3) and len(self.adds("bud")) < 4:
            self.summon("Bud on the Branch", 2, role="bud", hp=self.BUD, damage=0.0, row="back")
            self.say("Two Buds swell up on her, and she starts to look better.")
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "fb_thorns")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("bud")
        t = tank_of(self.engine)
        e = self.effect(t, "fb_thorns") if t is not None else None
        if e is not None and getattr(e, "_layers", 0) >= self.CAP - 1:
            out["dispel"].append((t, "magic"))
        if self.short is not None:
            out["defend"].append(self.chosen)
            out.setdefault("save", []).append(self.chosen)


# ====================================================================== the High Rise
@boss("The Totem of Mouths")
class TotemOfMouths(BluffBoss):
    """Four mouths take turns, in an order you can see. Twice they listen, and shout back whatever you did to them."""
    OPEN = ("It's the great totem out of the middle of the city, more or less. The faces are in the wrong order, and all of them "
            "start talking at once.")
    PHASE_LINES = ("Every mouth on it shuts. It's listening.", "It shuts its mouths again, and leans in to hear better.")
    MECHS = [M("row", "Grabbing Arms", every=5, first=2, turns=2, power=0.5, row="front"),
             M("blow", "Lean In", every=4, first=1, at="tank", turns=2, power=0.85, answer="defensive cooldown")]
    SHORT = {"name": "Say It Again", "turns": 3, "guard": 0.0, "reward": 0.0,
             "job": "stop hitting it. It's going to shout back whatever you do to it"}
    MOUTHS = ("Fear", "Silence", "Pain", "the Call")
    PAIN, CALLED, ECHO, QUIET, HUSH = 0.28, 0.04, 0.7, 0.035, 0.3
    NORMAL = {"pain": PAIN, "called": CALLED, "echo": ECHO, "quiet": QUIET, "hush": HUSH}
    ATLAS = (("The Four Mouths", "Every 2 turns the next mouth screams, and the order's shown under the totem. Fear holds 1 person "
                                 "for 1 turn (Magic). Silence stops spells for 1 turn. Pain deals {dmg:pain} Shadow damage to "
                                 "everyone. The Call brings 2 of the risen with {hp:called} health each. Below 25% health 2 "
                                 "mouths scream at a time."),
             ("Say It Again", "At 66% and 33% health the mouths go quiet for 3 turns and store the damage you do. Then it deals up "
                              "to {dmg:echo} Shadow damage to everyone, more the more you did. Do less than {hp:quiet} damage in "
                              "those turns and it takes {pct:hush} more damage for 3 turns."))

    def begin(self):
        self.order = list(self.MOUTHS)
        random.shuffle(self.order)
        self.at = 0
        self._show()

    def _show(self):
        self.track("Next", self.order, self.at)

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.track()
        self.heard = self.boss.current_health

    def short_done(self):
        return False

    def _end_short(self, won):
        did = max(0, self.heard - self.boss.current_health)
        self.quietly = did < self.boss.max_health * self.QUIET
        super()._end_short(False)
        loud = min(1.0, did / max(1, self.boss.max_health * 0.14))
        self.hit_all(max(0.08, self.ECHO * loud), "shadow", braced_halves=True)
        self.say("It says it all back to you, in your own voices. Say It Again." if loud > .3 else
                 "It opens its mouths to shout, and there's almost nothing to say.")
        if self.quietly:
            self.effect_on(self.boss, "raid_open", "Lost for Words", 3, stat_mods={"damage_taken_pct": self.HUSH})
        self._show()

    def _scream(self):
        who = self.order[self.at]
        self.at = (self.at + 1) % 4
        if who == "Fear":
            for a in self.some(1):
                self.effect_on(a, "fb_fear", "Fear", 1, is_stun=True, dispel="magic")
                self.say(f"The first mouth says something only {a.name} can hear. Fear.")
        elif who == "Silence":
            for a in self.allies():
                self.effect_on(a, "fb_hush", "Silence", 1, stat_mods={"silenced": 1})
            self.say("The second mouth opens, and nobody can hear themselves cast. Silence.")
        elif who == "Pain":
            self.hit_all(self.PAIN, "shadow", braced_halves=True)
            self.say("The third mouth screams, and it hurts all of you the same. Pain.")
        else:
            self.summon("Risen by the Call", 2, role="called", hp=self.CALLED, damage=0.6, row="front")
            self.say("The fourth mouth shouts a name, and two people who used to have it get up. The Call.")

    def sig(self):
        if self.every(2, 2):
            self._scream()
            if self.hp() < 0.25:
                self._scream()
            self._show()
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("called")
        if self.short is not None:
            out["hold"] = "attack"


@boss("Vorghast, the Butcher of the Bluff")
class Vorghast(BluffBoss):
    """The brawl. Twice he carves his way along the line, and you can see who's next."""
    OPEN = ("\"Queue,\" says Vorghast, without looking up. He's got a cleaver the size of a door, and he's wiping it on a flag.")
    PHASE_LINES = ("\"Right,\" says Vorghast, and he chalks three names on the block.",
                   "He turns the block over, and there's room for three more.")
    MECHS = [M("blow", "Cleave", every=4, first=1, at="tank", turns=2, power=1.05, spill=0.45,
               answer="defensive cooldown, or it carries into the front row")]
    SHORT = {"name": "Next, Please", "turns": 3, "guard": 0.5, "reward": 0.0,
             "job": "shield, guard or brace each name before their turn comes"}
    HOOK, BLEED, TEMPER, CARVE, CUT = 0.32, 0.05, 6, 0.75, 0.15
    NORMAL = {"hook": HOOK, "bleed": BLEED, "temper": TEMPER, "carve": CARVE, "cut": CUT}
    ATLAS = (("Meat-Hook", "Every 5 turns, {dmg:hook} damage to 1 person in the back row. They're dragged into the front row for 2 "
                           "turns and bleed for {dmg:bleed} damage a turn for 4 turns (Magic)."),
             ("Losing His Temper", "Every 4 turns he deals {v:temper}% more damage. There's no limit."),
             ("Next, Please", "At 66% and 33% health he takes 50% less damage for 3 turns and carves 1 person a turn for {dmg:carve} "
                              "damage, in the order written under him. A shield or a defensive halves it. Anyone who takes it "
                              "without one loses {pct:cut} of their maximum health for the rest of the fight, and it goes on his "
                              "rack with their name on it. Cover all 3 and he takes 30% more damage for 3 turns."),
             ("Bare Hands", "Below 20% health he attacks twice a turn."))

    def begin(self):
        self.temper, self.block, self.clean, self.cuts = 0, [], 0, {}

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        pool = [a for a in self.allies() if not getattr(a, "is_pet", False)]
        self.block = random.sample(pool, min(3, len(pool)))
        self.i, self.clean = 0, 0
        self._show()

    def _show(self):
        self.track("Next, Please", [a.name for a in self.block], self.i)
        if self.i < len(self.block):
            t = self.block[self.i]
            warn(self.engine, "fb_next", f"Next, Please: {t.name}. Shield, guard or brace them", 1, t)

    def short_done(self):
        return False

    def short_turn(self):
        from combat.encounters.base import braced
        if self.i < len(self.block):
            t = self.block[self.i]
            if t.is_alive() and t in self.allies():
                ready = braced(t)
                self.strike(t, self.CARVE)
                if ready:
                    self.clean += 1
                    self.say(f"The cleaver comes down on {t.name}, and it doesn't go in.")
                else:
                    n = self.cuts[t] = self.cuts.get(t, 0) + 1
                    self.effect_on(t, "fb_cut", f"{t.name}'s Cut", 999, stat_mods={"max_health_pct": -self.CUT * n})
                    if hasattr(t, "_recalculate_derived_stats"):
                        t._recalculate_derived_stats()
                    t.current_health = min(t.current_health, t.health)
                    self.say(f"Vorghast hangs something on the rack and writes a label for it. {t.name}'s Cut.")
        self.i += 1
        self._show()

    def _end_short(self, won):
        self.track()
        unwarn(self.engine, "fb_next")
        super()._end_short(won)
        if self.block and self.clean >= len(self.block):
            self.effect_on(self.boss, "raid_open", "Blunt", 3, stat_mods={"damage_taken_pct": 0.3})
            self.say("Vorghast looks at the edge of the cleaver. It hasn't got one any more.")

    def sig(self):
        if self.hp() < 0.2:
            self.swing()
        if self.every(4, 4):
            self.temper += 1
            self.effect_on(self.boss, "fb_temper", f"Losing His Temper x{self.temper}", 999, kind="buff",
                           stat_mods={"damage_dealt_pct": self.TEMPER * self.temper})
        if self.every(5, 2):
            t = self.target("back")
            if t is not None:
                self.strike(t, self.HOOK)
                self.effect_on(t, "fb_hooked", "Meat-Hook", 4, kind="dot", potency=self.set_damage(self.BLEED), dispel="magic")
                self.effect_on(t, "fb_dragged", "Dragged Forward", 2, stat_mods={"forced_front": 1})
                self.say(f"The Meat-Hook goes over the front row and comes back with {t.name} on it.")
                return True
        return False

    def hint(self, out):
        super().hint(out)
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_hooked")]
        if self.short is not None and self.i < len(self.block):
            out["defend"].insert(0, self.block[self.i])
            out.setdefault("save", []).append(self.block[self.i])


@boss("Ixaveth, Mother of Hooks")
class Ixaveth(Tracker):
    """Cold and exact. Twice she chains people together in pairs, and only the two on a chain can break it."""
    OPEN = ("\"You'll want to put those down,\" says Ixaveth. She hasn't raised her voice. Behind her, very neatly, everybody who "
            "didn't is hanging up.")
    PHASE_LINES = ("\"Together, then,\" says Ixaveth, and she threads a chain through the four of you.",
                   "\"Again,\" she says. \"You weren't listening.\"")
    MECHS = [M("blow", "Slow Knife", every=6, first=2, at="tank", turns=3, power=1.35, answer="defensive cooldown or a shield"),
             M("blow", "Eyes On You", every=5, first=4, at="busiest", turns=2, power=0.5, school="shadow", answer="brace")]
    SHORT = {"name": "The Chain", "turns": 3, "guard": 0.6, "reward": 0.3, "open": "Empty Hands", "fights": True,
             "job": "both people on a chain have to hit it"}
    HOOK, HANDMAID, MENDS, SHARE, TORN, PULL = 0.05, 0.05, 0.02, 0.4, 0.6, 0.12
    NORMAL = {"hook": HOOK, "maid": HANDMAID, "share": SHARE, "torn": TORN, "pull": PULL}
    ATLAS = (("Hooks", "Magic. Every 3 turns, {dmg:hook} damage a turn to 1 person until it's dispelled. Up to 3 people at once."),
             ("Change Places", "Every 6 turns she swaps 1 person from the front row with 1 from the back row for 2 turns."),
             ("Handmaids", "Every 8 turns 2 handmaids come with {hp:maid} health each, and each heals her for 2% of her health a "
                           "turn."),
             ("The Chain", "At 66% and 33% health, for up to 3 turns, 2 pairs of people are chained together. When one of a pair "
                           "takes damage the other takes {pct:share} of it. A chain breaks once both of the people on it have "
                           "attacked it. Break both and she takes 30% more damage for 2 turns. Everyone still chained at the end "
                           "takes {dmg:torn} damage."),
             ("Both Hands", "Below 20% health she pulls every chain in the room, dealing {dmg:pull} damage to everyone each turn."))

    def target(self, how):
        return self.busiest() if how == "busiest" else super().target(how)

    def begin(self):
        super().begin()
        self.chains = []

    def due(self, m):
        got = super().due(m)
        return got

    def tele_due_once(self, m):
        got = super().tele_due_once(m)
        if got and m.name == "Eyes On You":
            self.done = {}                             # she starts counting again
        return got

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        pool = [a for a in self.allies() if not getattr(a, "is_pet", False)]
        random.shuffle(pool)
        self.chains = []
        for i in range(0, min(4, len(pool) - len(pool) % 2), 2):
            a, b = pool[i], pool[i + 1]
            for m in self.summon("A Chain Between Two", 1, role="short", hp=5.0, damage=0.0, row="front"):
                self.effect_on(m, "fb_pair", f"{a.name} and {b.name}", 99, kind="buff")
                self.chains.append({"pair": (a, b), "mob": m, "hit": set(), "was": {a: a.current_health, b: b.current_health}})
            for x, y in ((a, b), (b, a)):
                self.effect_on(x, "fb_chained", f"Chained to {y.name}", 99)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        t = target[0] if isinstance(target, (list, tuple)) and target else target
        for c in self.chains:
            if self.short is not None and ok and t is c["mob"] and is_offensive(ability):
                if actor in c["pair"]:
                    c["hit"].add(actor)
                    self.effect_on(t, "fb_pull", f"{len(c['hit'])} of 2 pulling", 99, kind="buff")

    def tick(self, actor):
        for c in list(self.chains):
            a, b = c["pair"]
            if len([x for x in c["pair"] if x in c["hit"] or not x.is_alive()]) == 2:
                self._drop(c)
                continue
            lost = {x: max(0, c["was"][x] - max(0, x.current_health)) for x in (a, b)}
            for x, y in ((a, b), (b, a)):
                if lost[x] and y.is_alive():
                    y.current_health = max(1, int(y.current_health - lost[x] * self.SHARE))
            c["was"] = {x: max(0, x.current_health) for x in (a, b)}
        super().tick(actor)

    def _drop(self, c):
        c["mob"].current_health = 0
        for x in c["pair"]:
            self._strip(x, "fb_chained")
        if c in self.chains:
            self.chains.remove(c)

    def short_done(self):
        return not self.chains

    def _end_short(self, won):
        self.torn = [x for c in self.chains for x in c["pair"] if x.is_alive()]
        for c in list(self.chains):
            self._drop(c)
        super()._end_short(won)

    def short_won(self):
        self.say("Both ends of The Chain come back to her with nobody on them. Ixaveth looks almost pleased.")

    def short_failed(self):
        for x in self.torn:
            self.strike(x, self.TORN)
        self.say("Ixaveth takes The Chain back, and she doesn't undo it first.")

    def sig(self):
        for m in self.adds("maid"):
            self.boss.heal(int(self.boss.max_health * self.MENDS))
        if self.hp() < 0.2:
            self.hit_all(self.PULL, "physical", braced_halves=True)
        if self.every(3, 1):
            free = [a for a in self.others(healer=True) if not self.effect(a, "fb_hook")]
            on = sum(1 for a in self.allies() if self.effect(a, "fb_hook"))
            if free and on < 3:
                t = random.choice(free)
                self.effect_on(t, "fb_hook", "Hooks", 99, kind="dot", potency=self.set_damage(self.HOOK), dispel="magic")
                self.say(f"A hook goes into {t.name}, quite gently. She's put a lot of these in: Hooks.")
        if self.every(6, 5):
            tank = tank_of(self.engine)
            f = [a for a in self.allies() if _row(a) == "front" and a is not tank and not getattr(a, "is_pet", False)]
            b = [a for a in self.allies() if _row(a) == "back" and not getattr(a, "is_pet", False)]
            if f and b:
                x, y = random.choice(f), random.choice(b)
                self.effect_on(x, "fb_swap", "Change Places", 2, stat_mods={"forced_back": 1})
                self.effect_on(y, "fb_swap", "Change Places", 2, stat_mods={"forced_front": 1})
                self.say(f"\"Change Places,\" says Ixaveth, and {x.name} and {y.name} already have.")
                return True
        if self.every(8, 3) and len(self.adds("maid")) < 3:
            self.summon("Handmaid of Hooks", 2, role="maid", hp=self.HANDMAID, damage=0.4, row="back")
            self.say("Two Handmaids come in with needles and start on her.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("maid")
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_hook")]
        if self.short is not None:
            out["mine"] = {a: c["mob"] for c in self.chains for a in c["pair"] if a not in c["hit"]}
            out["focus"] = [e for e in out["focus"] if getattr(e, "_enc_role", None) != "short"]
            out["leave"] = [c["mob"] for c in self.chains]


# ====================================================================== the Black Sun
@boss("Cairne Bloodhoof, Unmade")
class Cairne(Tracker):
    """Four of him, one after another. What one stage starts, the next one keeps, except its phase.

    Kyle, 23 Dec 2026: "cairne mutates in 4 stages, he lost his mind", and "cairne should be a challenge for a few weeks". He
    never comes back to himself. He talks the whole way through, to people who aren't in the room."""
    OPEN = ("There's nothing up here but rock and the sun, and an old tauren on his feet in the middle of it with chains on his "
            "arms. \"You're late,\" says Cairne. \"I've had the kettle on since the war.\"")
    PHASES = ()
    #: the health each stage ends at, what he looks like after it, and what he says
    STAGES = ((0.75, "Cairne, Splitting", "\"Hold this,\" says Cairne, and there's another arm to hold it with. The chains come off "
                                          "because there isn't a wrist left that fits them."),
              (0.50, "Cairne, Two of Him", "\"No, let him finish,\" says Cairne. The other head was already talking."),
              (0.25, "Cairne, Unmade", "He laughs until he comes apart, and the black sun's in there, in his chest, wide open. "
                                       "\"Oh, that's where I put it,\" says all of him."))
    ASIDES = ("\"Is that the rider from Mulgore? Tell him I'm out.\"", "\"We settled this in the spring. We settled it.\"",
              "\"You're standing on my wife's garden.\"", "\"I never said that. Who said that? He did. Good man.\"",
              "\"Sit up straight, all of you. He's coming to dinner.\"", "\"Seven. No, there were eight. I ate one.\"",
              "\"That's a good spear. Whose is it?\"", "\"I'm not laughing at you. I'm laughing at him, behind you.\"")
    MECHS = [M("blow", "Runespear", every=4, first=1, at="tank", turns=2, power=1.05, answer="defensive cooldown"),
             M("row", "Loose Chain", every=5, first=3, turns=2, power=0.42)]
    TUG = {"name": "Tug of War", "turns": 3, "guard": 0.6, "reward": 0.3, "open": "Two Arms Down", "fights": True,
           "job": "break either arm before they pull somebody in half"}
    ROW = {"name": "The Argument", "turns": 2, "guard": 0.6, "reward": 0.3, "open": "Both Lost", "fights": False,
           "job": "interrupt Cairne's spell, and break the other head's before it finishes"}
    SHORT = {}
    TUG_AT, ROW_AT, LAST_AT = 0.62, 0.37, 0.05
    CHANGE, STOMP, SECOND, HAND, HOLD, ARM, PULL, TORN, HEAD, SPELL, OTHER, MENDS, LIGHT, DARKER, BLEED, LAST = \
        0.33, 0.5, 0.5, 0.016, 0.06, 0.02, 0.17, 0.65, 0.2, 0.55, 0.024, 0.05, 0.035, 0.013, 0.05, 1.1
    NORMAL = {"change": CHANGE, "stomp": STOMP, "second": SECOND, "hand": HAND, "hold": HOLD, "arm": ARM, "pull": PULL,
              "torn": TORN, "head": HEAD, "spell": SPELL, "other": OTHER, "mends": MENDS, "light": LIGHT, "darker": DARKER,
              "bleed": BLEED, "last": LAST}
    ATLAS = (("Unmade", "At 75%, 50% and 25% health he changes. Everyone takes {dmg:change} Shadow damage, everything he's put on "
                        "the party comes off, and he takes 90% less damage until his next turn. He keeps his attacks from "
                        "the stages before."),
             ("War Stomp", "Every 6 turns, {dmg:stomp} damage to everyone. Anyone who isn't braced or shielded is stunned for 1 "
                           "turn."),
             ("Second Hand", "From 75% health, each Runespear also hits 1 person in the back row for {dmg:second} damage. They're "
                             "marked 2 turns ahead."),
             ("Grabbing Hands", "From 75% health, every 6 turns a hand with {hp:hand} health holds 1 person for up to 3 turns and "
                                "deals {dmg:hold} damage to them a turn. Kill it or dispel the hold (Magic)."),
             ("Tug of War", "At 62% health, for up to 3 turns, 2 arms with {hp:arm} health each pull 1 person apart for {dmg:pull} "
                            "damage a turn. Break either arm and he takes 30% more damage for 2 turns. If neither breaks, "
                            "that person takes {dmg:torn} damage."),
             ("The Other Head", "From 50% health, every turn it deals {dmg:head} Shadow damage to whoever's done the most damage "
                                "lately. It picks again every 4 turns. A taunt turns it on the tank for 2 turns."),
             ("The Argument", "At 37% health both heads cast at once. Interrupt Cairne's spell, or it deals {dmg:spell} Shadow "
                              "damage to everyone. Deal {hp:other} damage to the other head, or it heals him for {pct:mends} of "
                              "his health. Stop both and he takes 30% more damage for 2 turns."),
             ("The Light Goes", "From 25% health, everyone takes {dmg:light} Shadow damage every turn, and {dmg:darker} more each "
                                "turn after."),
             ("What's Left of the Rises", "From 25% health, every 4 turns he does one of 3 things: a warned hit on a row, a "
                                          "Grabbing Hand, or {dmg:bleed} damage a turn for 4 turns to 2 people (Magic)."),
             ("The Last of It", "At 5% health he pulls everyone in. After 2 turns everyone takes {dmg:last} Shadow damage, halved "
                                "for anyone braced or shielded."))

    def begin(self):
        super().begin()
        self.stage, self.mark, self.turned, self.other, self.gone, self.changing = 1, None, 0, None, 0, False
        self.boss._looks_like = "Cairne, Chained"
        self.asides = list(self.ASIDES)
        random.shuffle(self.asides)

    # ---------------------------------------------------------------- changing
    def tick(self, actor):
        super().tick(actor)
        if self.stage <= 3 and self.boss.is_alive() and self.hp() <= self.STAGES[self.stage - 1][0]:
            self._change()

    def not_over(self):
        """Hit from one stage to the floor in a blow: he still has to go through the rest of them."""
        if self.stage > 3:
            return False
        self._change()
        return True

    def _change(self):
        line, look, says = self.STAGES[self.stage - 1]
        if self.short is not None:
            self._end_short(False)
        self.boss.current_health = max(1, int(self.boss.max_health * line))
        self.stage += 1
        self.phase = self.stage
        self.boss._looks_like = look
        self.boss._windup = None
        for key in list(self.__dict__.get("_tele", {})):
            self.tele_cancel(key)
        for _a, m in self.held:
            m.current_health = 0
        self._let_go()
        self.say(says)
        for a in self.engine.living_allies():
            for e in list(getattr(a, "active_effects", None) or []):
                if getattr(e, "source_name", None) == self.boss.name and str(e.effect_id).startswith(("enc_", "fb_")):
                    self._strip(a, e.effect_id)
        self.hit_all(self.CHANGE, "shadow", braced_halves=True)
        self.effect_on(self.boss, "fb_change", "Unmade", 99, kind="buff", stat_mods={"damage_taken_pct": -0.9})
        self.changing = True
        if self.stage == 3:
            self._pick_mark()

    # ---------------------------------------------------------------- his turns
    def boss_turn(self):
        if self.changing:
            self.changing = False
            self._strip(self.boss, "fb_change")
            return True
        if self.short is None and self.stage == 2 and self.crossed(self.TUG_AT, "tug"):
            self.SHORT = self.TUG
            self.start_short()
            return True
        if self.short is None and self.stage == 3 and self.crossed(self.ROW_AT, "row"):
            self.SHORT = self.ROW
            self.start_short()
            return True
        if self.turns % 5 == 0 and self.asides:
            self.say(f"{self.asides.pop()} says Cairne, to nobody.".replace(".\" says", ",\" says").replace("?\" says", "?\" says"))
        return super().boss_turn()

    def sig(self):
        if self.stage >= 3:
            self._other_head()
        if self.stage >= 4:
            self.gone += 1
            self.hit_all(self.LIGHT + self.DARKER * (self.gone - 1), "shadow")
            warn(self.engine, "fb_light", f"The Light Goes: worse every turn ({self.gone})", None, quiet=True)
            if self._last_of_it():
                return True
        stomp = self.tele_due("stomp") if self.telegraphed("stomp") else None
        if stomp:
            from combat.encounters.base import braced
            loose = [a for a in self.allies() if not braced(a)]
            self.hit_all(self.STOMP, "physical", braced_halves=True)
            for a in loose:
                self.effect_on(a, "fb_stomped", "War Stomp", 1, is_stun=True)
            self.say("War Stomp! The whole rock jumps.")
            return True
        if self.every(6, 4):
            self.telegraph("stomp", None, 2, "War Stomp on everyone: brace, or lose a turn")
        if self.stage >= 2 and self.every(6, 1):
            self.grab(1, "Grabbing Hand", self.HAND, dot=self.HOLD, label="Grabbing Hands")
            self.say("Grabbing Hands. One of them's got hold of somebody and doesn't seem to know why.")
            return True
        if self.stage >= 4 and self.every(4, 2):
            return self._rises()
        return False

    def _begin(self, m):
        got = super()._begin(m)
        if m.name == "Runespear" and self.stage >= 2 and self.telegraphed(m.key):
            t = self.target("back")
            if t is not None:
                self.telegraph("second", t, 2, f"Second Hand at {t.name}: shield or guard them")
        return got

    def tele_due_once(self, m):
        got = super().tele_due_once(m)
        if m.name == "Runespear" and got:
            due = self.__dict__.get("_tele", {}).get("second")
            if due:
                self.tele_cancel("second")
                t = due["target"]
                if t.is_alive() and t in self.allies():
                    self.strike(t, self.SECOND)
                    self.say(f"The Second Hand picks up the other end of the spear and finds {t.name} with it.")
        return got

    def _rises(self):
        n = random.randrange(3)
        if n == 0 and not self.telegraphed("loose_chain"):
            m = next(m for m in self.MECHS if m.name == "Loose Chain")
            self._begin(m)
            self.say("What's Left of the Rises comes up in his hands, a lodge and half a bridge.")
            return False
        if n == 1:
            self.grab(1, "Grabbing Hand", self.HAND, dot=self.HOLD, label="Grabbing Hands")
            return True
        pool = self.others()
        for a in random.sample(pool, min(2, len(pool))):
            self.effect_on(a, "fb_hooks", "What's Left of the Rises", 4, kind="dot", potency=self.set_damage(self.BLEED),
                           dispel="magic")
        self.say("He throws What's Left of the Rises, a handful of hooks and roots, and it sticks in two of you.")
        return True

    # ---------------------------------------------------------------- the second head
    def _pick_mark(self):
        self.mark, self.done = self.busiest(), {}
        if self.mark is not None:
            warn(self.engine, "fb_head", f"The Other Head wants {self.mark.name}", None, self.mark, quiet=True)

    def _other_head(self):
        if self.short is not None:
            return
        if self.every(4, 1) or self.mark is None or not self.mark.is_alive():
            self._pick_mark()
        t = self.mark
        if self.turned:
            self.turned -= 1
            t = tank_of(self.engine) or t
        if t is not None and t.is_alive() and t in self.allies():
            self.strike(t, self.HEAD, "shadow")
            self.say(f"The Other Head bites {t.name}.")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        from combat.encounters.base import is_taunt
        if ok and self.stage >= 3 and is_taunt(ability):
            self.turned = 2

    # ---------------------------------------------------------------- the two phases
    def short_start(self):
        if self.SHORT is self.TUG:
            self.mark_t = random.choice(self.others())
            self.effect_on(self.mark_t, "fb_tug", "Tug of War", 99)
            self.arms = self.summon("One of His Arms", 2, role="short", hp=self.ARM, damage=0.0, row="front")
            self.say(f"Two of his arms have got {self.mark_t.name}, one end each, and neither of them's going to let go first. "
                     "Tug of War.")
        else:
            self.gather("The Argument", window=999)
            self.summon("The Other Head", 1, role="short", hp=self.OTHER, damage=0.0, row="front")
            self.say("\"I'm telling this one,\" say both of the heads, and they both start at once. The Argument.")

    def short_done(self):
        if self.SHORT is self.TUG:
            return len(self.adds("short")) < 2 or not self.mark_t.is_alive()
        return self.casting() is None and not self.adds("short")

    def short_turn(self):
        super().short_turn()
        if self.SHORT is self.TUG and self.mark_t.is_alive():
            self.strike(self.mark_t, self.PULL)

    def _end_short(self, won):
        self.spell, self.head_up = self.casting() is not None, bool(self.adds("short"))
        self.boss._windup = None
        self.clear_adds_of("short")
        if self.SHORT is self.TUG:
            self._strip(self.mark_t, "fb_tug")
        super()._end_short(won)

    def short_won(self):
        self.say("One arm comes away in the other one's hand, and he shakes it. \"Pleased to meet you.\"" if self.SHORT is self.TUG
                 else "Neither of them can remember how it ended.")

    def short_failed(self):
        if self.SHORT is self.TUG:
            if self.mark_t.is_alive():
                self.strike(self.mark_t, self.TORN)
            self.say("Both arms win.")
            return
        if self.spell:
            self.hit_all(self.SPELL, "shadow", braced_halves=True)
            self.say("Cairne gets to the end of his story, and he's the only one laughing. The Argument lands on everyone.")
        if self.head_up:
            self.boss.heal(int(self.boss.max_health * self.MENDS))
            self.say("The Other Head finishes first, and he looks better for it.")

    # ---------------------------------------------------------------- the last of it
    def _last_of_it(self):
        due = self.tele_due("last") if self.telegraphed("last") else None
        if due:
            self.hit_all(self.LAST, "shadow", braced_halves=True)
            self.say("The Last of It. The sun in his chest shuts, with all of you up against it.")
            return True
        if self.crossed(self.LAST_AT, "last"):
            self.boss._looks_like = "Cairne, the Last of Him"
            self.telegraph("last", None, 2, "The Last of It on everyone: brace, or finish him")
            self.say("\"Come in, come in,\" says Cairne. \"Mind the step.\" And the whole rock leans toward him.")
            return True
        return bool(self.telegraphed("last"))

    def end(self, victory):
        for k in ("fb_light", "fb_head"):
            unwarn(self.engine, k)
        if victory:
            self.say("It's quiet. You get as far as the top of the stair before you hear him getting up behind you, and he's "
                     "still laughing.")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        for key in ("stomp", "last"):
            if self.telegraphed(key):
                out["defend"] += self.allies()
        s = self.telegraphed("second")
        if s:
            out["defend"].append(s["target"])
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "fb_hooks")]
        if self.stage >= 3 and self.short is None and not self.turned:
            out["taunt"] = out.get("taunt") or self.boss
        if self.short is not None and self.SHORT is self.TUG:
            arms = self.adds("short")
            out["focus"] = arms[:1] + [e for e in out["focus"] if e not in arms]
