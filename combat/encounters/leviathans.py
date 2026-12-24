"""
The sea's seven leviathans as raid-level world bosses (tools/build_leviathan_raids.py).

Kyle, 11 Dec 2026: "Make leviathan raid level perhaps". They were rare-roll elites at item level 68; now each is a
fight you go looking for, at its lair, once a week, harder than any heroic's last boss, with item level 75 loot (the
raid tier, T1's level). There's no heroic mode out in the open sea, so every number is a plain value.

Kyle, 23 Dec 2026: "before fallen bluffs we look at the other T1 raids + leviathans....scale these and work these". All
seven used to be the same fight with the names changed. Now each has one thing only it does, and one short phase at two
thirds and one third of its health (combat/encounters/raid.py) with a job of its own:

  Grandmother Coil   swallows people whole.          HER BROOD COMES HOME: stop them reaching her.
  The Pale Shark     goes for whoever's hurt worst.  SHE CAN SMELL IT: get everyone healed up before she's back.
  The Lure           turns spells round.             WHICH LIGHT: hit the real one and leave the others alone.
  The Trench Ghost   its cold jumps between you.     THE LIGHTS GO OUT: two turns of not attacking.
  The Walking Hill   shuts itself in its shell.      TURN IT OVER: break through the shell.
  The Bell Mother    rings the healer silent.        EVERY THREAD AT ONCE: five threads to cut.
  The Boiling Fist   scalds the tank.                THE LONG WIND-UP: every hit takes something off the punch.

The answers are class tools, as in every dungeon (Kyle: "answers must be class tools, not a generic Defend"): defensives
for the blows, dispels for the holds, cleanses for the spreads, interrupts for the casts, burst for the removals, and
the whole party bracing for the soaks.
"""
from combat.encounters import boss
from combat.encounters.base import is_offensive, warn
from combat.encounters.patterns import M
from combat.encounters.raid import RaidBoss


class Leviathan(RaidBoss):
    """The sea's seven: out in the open, raid strength."""

    def on_phase(self, phase):
        self.start_short()


@boss("Grandmother Coil")
class GrandmotherCoil(Leviathan):
    PHASE_LINES = ("The kelp round the Serpent's Coil starts to move on its own. Her brood has woken, and they've come "
                   "home to her.",
                   "Grandmother Coil stops thrashing and goes very still. The rest of her brood come in to her.")
    MECHS = [M("blow", "Thrash of the Ages", every=4, at="tank", turns=2, power=0.9, school="nature",
               answer="defensive cooldown"),
             M("remove", "Swallowed Whole", every=6, first=3, turns=2, free=0.03, dot=0.06, school="nature"),
             M("spread", "Venom of Ages", every=4, power=0.045, school="nature", dispel="poison"),
             M("ramp", "Grandmother's Patience", phase=3, per=7, cap=6),
             M("soak", "The Kelp Goes Still", every=6, turns=2, power=1.6, school="nature")]
    SHORT = {"name": "Her Brood Comes Home", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Grieving",
             "job": "kill the Coilspawn before they reach her"}
    BROOD, BROOD_HP, BROOD_HEAL = 4, 0.028, 0.03
    NORMAL = {"brood": BROOD, "brood_hp": BROOD_HP, "brood_heal": BROOD_HEAL}
    ATLAS = (("Her Brood Comes Home", "At 66% and 33% health, for 3 turns, she does nothing and takes 80% less damage "
                                      "while {v:brood} Coilspawn with {hp:brood_hp} health swim to her. Each one that "
                                      "reaches her heals her for {pct:brood_heal} of her health. If none do, she takes "
                                      "30% more damage for 2 turns."),)

    def short_start(self):
        self.summon("Coilspawn", self.BROOD, role="short", hp=self.BROOD_HP, damage=0.6, row="front")

    def short_won(self):
        self.say("None of the brood gets home. Grandmother Coil makes a sound you feel in your teeth.")

    def short_failed(self):
        n = len(self.adds("short"))
        self.clear_adds()
        self.boss.heal(int(self.boss.max_health * self.BROOD_HEAL * n))
        self.say(f"{n} of her brood reach her, and she folds them in under her coils and her wounds close.")


@boss("The Pale Shark")
class ThePaleShark(Leviathan):
    PHASE_LINES = ("The Pale Shark turns away into the blue, and there's nothing out there to see. She's still there.",
                   "She's gone again. The water's red now, and it's all yours.")
    MECHS = [M("blow", "Pale Jaws", every=4, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("row", "Tail Sweep", every=5, turns=2, power=0.5),
             M("spread", "Blood in the Water", every=4, power=0.045, school="physical", dispel="bleed"),
             M("timer", "No Sound at All", phase=3, after=4, per=7, cap=5),
             M("soak", "Out of the Blue", every=7, turns=2, power=1.5)]
    SHORT = {"name": "She Can Smell It", "turns": 3, "guard": 0.9, "reward": 0.3, "open": "Came Up Empty",
             "job": "get everyone above 75% health before she comes back"}
    EVERY, BITE, LINE, RUSH = 5, 0.45, 0.75, 0.75
    NORMAL = {"every": EVERY, "bite": BITE, "line": LINE, "rush": RUSH}
    ATLAS = (("The Weakest One", "Every {v:every} turns, bites the most wounded party member for {dmg:bite} damage. "
                                 "The bite deals double to anyone below 50% health."),
             ("She Can Smell It", "At 66% and 33% health, she's gone for 3 turns and takes 90% less damage. When she "
                                  "comes back, everyone below {pct:line} health takes {dmg:rush} damage. If nobody is, "
                                  "she takes 30% more damage for 2 turns."))

    def _hurt(self):
        return [a for a in self.allies() if a.current_health < a.health * self.LINE]

    def short_done(self):
        return False

    def short_failed(self):
        hurt = self._hurt()
        if not hurt:
            self.effect_on(self.boss, "raid_open", self.SHORT["open"], 2,
                           stat_mods={"damage_taken_pct": self.SHORT["reward"]})
            self.say("She Can Smell It, and there's nothing to smell. The Pale Shark comes in slow, looking, and shows "
                     "you her side.")
            return
        for a in hurt:
            self.hit(a, self.set_damage(self.RUSH))
        self.say(f"The Pale Shark comes straight up out of the dark at {', '.join(a.name for a in hurt)}.")

    def sig(self):
        if self.every(self.EVERY, 3):
            pool = self.allies()
            if pool:
                a = min(pool, key=lambda c: c.current_health / max(1, c.health))
                double = a.current_health < a.health * 0.5
                dealt = self.hit(a, self.set_damage(self.BITE * (2 if double else 1)))
                self.say(f"The Weakest One: the Pale Shark goes straight for {a.name} ({dealt}).")
                return True
        return False

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            out.setdefault("mend", []).extend(sorted(self._hurt(), key=lambda a: a.current_health / a.health))


@boss("The Lure")
class TheLure(Leviathan):
    PHASE_LINES = ("The light on the stalk goes out, and four lights come on where it was.",
                   "It's dark, and then there are four lights again. You can hear the jaws this time.")
    MECHS = [M("blow", "The Mouth Closes", every=4, at="tank", turns=1, power=0.85, open=0.25,
               answer="defensive cooldown"),
             M("cast", "A Light Like Theirs", every=5, power=0.45, school="arcane"),
             M("reflect", "The Lure Turns", every=7, turns=2, power=0.12),
             M("drain", "Feeding in the Dark", phase=3, every=4, at="lowest", power=0.4, school="arcane"),
             M("soak", "The Plains Go Dark", every=6, turns=2, power=1.6, school="arcane")]
    SHORT = {"name": "Which Light", "turns": 3, "guard": 0.9, "reward": 0.4, "open": "Out in the Open",
             "job": "hit the light with something behind it, and leave the others alone"}
    LIGHTS, REAL_HP, FALSE_HP, POP, SNAP = 4, 0.07, 0.015, 0.3, 0.8
    NORMAL = {"real_hp": REAL_HP, "false_hp": FALSE_HP, "pop": POP, "snap": SNAP}
    ATLAS = (("Which Light", "At 66% and 33% health, for up to 3 turns, it does nothing and takes 90% less damage while "
                             "four lights come on. The real one is marked Something Behind It and has {hp:real_hp} "
                             "health. Put it out and the Lure takes 40% more damage for 2 turns. The other three have "
                             "{hp:false_hp} health, and each one put out deals {dmg:pop} Arcane damage to everyone. If "
                             "time runs out, everyone takes {dmg:snap} Arcane damage."),)

    def short_start(self):
        import random
        self.real, self.false = None, []
        spot = random.randrange(self.LIGHTS)
        for i in range(self.LIGHTS):
            real = i == spot
            for m in self.summon("Abyssal Lanternfish", 1, role="light" if real else "false",
                                 hp=self.REAL_HP if real else self.FALSE_HP, damage=0.3, row="front"):
                m.name = f"{('First', 'Second', 'Third', 'Fourth')[i]} Light"
                if real:
                    self.real = m
                    self.effect_on(m, "lev_real", "Something Behind It", 99, kind="buff")
                else:
                    self.false.append(m)

    def short_done(self):
        for m in list(self.false):
            if not m.is_alive():
                self.false.remove(m)
                self.hit_all(self.POP, "arcane")
                self.say(f"The {m.name} was only a light, and it goes off in everyone's face.")
        return self.real is None or not self.real.is_alive()

    def _dark(self):
        self.false = []
        self.clear_adds()

    def short_won(self):
        self._dark()
        self.say("Which Light was it? That one. The Lure's right there behind it with its mouth open.")

    def short_failed(self):
        self._dark()
        self.hit_all(self.SNAP, "arcane", braced_halves=True)
        self.say("All four lights go out together, and the jaws come through where they were.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("light")


@boss("The Trench Ghost")
class TheTrenchGhost(Leviathan):
    PHASE_LINES = ("The motes go dark all round the Hollow. The Trench Ghost drifts over your heads, listening.",
                   "The whisper under everything stops. So does the Trench Ghost, right on top of you.")
    MECHS = [M("blow", "Bone-White Jaw", every=4, at="tank", turns=2, power=0.9, school="frost",
               answer="defensive cooldown"),
             M("spread", "The Cold Under Everything", every=4, power=0.05, school="shadow", dispel="magic"),
             M("row", "Torn-Sail Fins", every=5, turns=2, power=0.5, school="frost"),
             M("doom", "Taken From the Ledge", every=7, first=4, turns=3, power=0.8, school="frost", dispel="magic"),
             M("ramp", "The Trench Remembers", phase=3, per=7, cap=6),
             M("soak", "Passing Over", every=6, turns=2, power=1.6, school="frost")]
    SHORT = {"name": "The Lights Go Out", "turns": 2, "guard": 0.9, "reward": 0.4, "open": "Lost You",
             "job": "don't attack for 2 turns"}
    HEARD, QUIET = 0.35, 2
    NORMAL = {"heard": HEARD, "quiet": QUIET}
    ATLAS = (("The Lights Go Out", "At 66% and 33% health, for 2 turns, it does nothing and takes 90% less damage. Any "
                                   "attack deals {dmg:heard} Frost damage to whoever made it. Healing and defensive "
                                   "abilities are safe. If the party makes {v:quiet} attacks or fewer, it takes 40% "
                                   "more damage for 2 turns."),)

    def short_start(self):
        self.noise = 0

    def short_done(self):
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and is_offensive(ability) and actor in self.allies():
            self.noise += 1
            dealt = self.hit(actor, self.set_damage(self.HEARD), "frost")
            self.say(f"The Trench Ghost hears {actor.name} ({dealt}).")

    def short_failed(self):
        if self.noise > self.QUIET:
            self.say("The motes come back on, and it's looking at you.")
            return
        self.effect_on(self.boss, "raid_open", self.SHORT["open"], 2,
                       stat_mods={"damage_taken_pct": self.SHORT["reward"]})
        self.say("The motes come back on. The Trench Ghost has drifted right past you, and it's facing the wrong way.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            out["hold"] = "attack"


# ---- the three more (Kyle, 11 Dec 2026: "how about we add 3 new leviathans")

@boss("The Walking Hill")
class TheWalkingHill(Leviathan):
    """The slow one: it shuts itself in its shell, and you go in after it."""
    PHASE_LINES = ("The Walking Hill pulls its head in, and the whole shell comes down flat on the sea floor.",
                   "The Walking Hill shuts itself in again. Everything growing on its back is shaking.")
    MECHS = [M("blow", "The Shell Comes Down", every=4, at="tank", turns=2, power=0.95, answer="defensive cooldown"),
             M("hold", "Pinned Under a Flipper", every=7, count=1, turns=1, power=0.15),
             M("row", "Flipper Sweep", every=5, turns=2, power=0.5),
             M("stack", "Silt in the Lungs", every=4, at="other", cap=4, power=0.035, school="nature", dispel="magic"),
             M("summon", "The Forest on Its Back", phase=2, every=1, creature="Holdfast Crawler", count=2, hp=0.03,
               damage=0.6),
             M("ramp", "A Hundred Years Awake", phase=3, per=7, cap=6),
             M("soak", "The Floor Tilts", every=6, turns=2, power=1.6, school="nature")]
    SHORT = {"name": "Turn It Over", "turns": 3, "guard": 0.0, "shield": 0.1, "reward": 0.5, "open": "On Its Back",
             "job": "break through the shell"}
    ROCK, MEND = 0.18, 0.05
    NORMAL = {"shell": 0.1, "rock": ROCK, "mend": MEND}
    ATLAS = (("Turn It Over", "At 66% and 33% health, shuts itself in its shell for 3 turns, which absorbs {hp:shell} "
                              "damage. It does nothing but rock, dealing {dmg:rock} Nature damage to everyone each "
                              "turn. Break the shell and it takes 50% more damage for 2 turns. If you don't, it heals "
                              "for {pct:mend} of its health."),)

    def short_done(self):
        e = self.effect(self.boss, "raid_short")
        return e is None or getattr(e, "absorb", 0) <= 0

    def short_turn(self):
        self.hit_all(self.ROCK, "nature")
        self.say("The shell rocks, and the sea floor goes with it.")

    def short_won(self):
        self.say("The shell gives, and the Walking Hill goes right over with its flippers in the air. Turn It Over? "
                 "You just did.")

    def short_failed(self):
        self.boss.heal(int(self.boss.max_health * self.MEND))
        self.say("The Walking Hill puts its head out again, rested.")


@boss("The Bell Mother")
class TheBellMother(Leviathan):
    """The bright one: her threads poison and hold, and when she rings, the healer can't cast."""
    PHASE_LINES = ("Every thread the Bell Mother has comes down at once.",
                   "The Bell Mother's light goes white, and her threads come down again, all of them.")
    MECHS = [M("blow", "Bell-Weight", every=4, at="tank", turns=2, power=0.85, school="holy",
               answer="defensive cooldown"),
             M("spread", "Stinging Threads", every=4, power=0.045, school="nature", dispel="poison"),
             M("cast", "The Bell Rings", every=6, first=5, at="healer", effect="silence", turns=1),
             M("drain", "Light Drawn Upward", phase=3, every=4, at="lowest", power=0.4, school="holy"),
             M("soak", "Toll", every=6, turns=2, power=1.6, school="holy")]
    SHORT = {"name": "Every Thread at Once", "turns": 4, "guard": 0.9, "reward": 0.3, "open": "Trailing Loose",
             "job": "cut the threads, each one drinks from somebody every turn"}
    THREADS, THREAD_HP, SIP = 5, 0.022, 0.2
    NORMAL = {"threads": THREADS, "thread_hp": THREAD_HP, "sip": SIP}
    ATLAS = (("Every Thread at Once", "At 66% and 33% health, for up to 4 turns, she does nothing and takes 90% less "
                                      "damage while {v:threads} threads with {hp:thread_hp} health hang down. Every "
                                      "turn, each thread deals {dmg:sip} Holy damage to a different party member and "
                                      "heals her for as much. Cut them all and she takes 30% more damage for 2 turns."),)

    def short_start(self):
        for i, m in enumerate(self.summon("Bladder Jelly", self.THREADS, role="short", hp=self.THREAD_HP, damage=0.0,
                                          row="front")):
            m.name = f"Thread {i + 1}"

    def short_turn(self):
        import random
        pool = self.allies()
        random.shuffle(pool)
        got = 0
        for _t, a in zip(self.adds("short"), pool):
            got += self.hit(a, self.set_damage(self.SIP), "holy")
        if got:
            self.boss.heal(got)
            self.say("Light runs up the threads and into the bell.")

    def short_won(self):
        self.say("Every Thread at Once, and every one of them cut. The bell swings loose with nothing to hold on to.")

    def short_failed(self):
        self.clear_adds()
        self.say("The Bell Mother draws her threads back up, full.")


@boss("The Boiling Fist")
class TheBoilingFist(Leviathan):
    """The fast one: every strike scalds the tank a little more, and once the water boils the clock is running."""
    PHASE_LINES = ("The Boiling Fist folds its arm back, and back, and the water round it starts to scream.",
                   "The Boiling Fist folds its arm back again, and this time the whole pen's boiling.")
    MECHS = [M("blow", "The Fist", every=4, at="tank", turns=1, power=0.95, open=0.25, answer="defensive cooldown"),
             M("stack", "Scalded", every=4, at="tank", cap=5, power=0.045, school="fire", dispel="magic"),
             M("row", "Cavitation", every=5, turns=2, power=0.55, school="fire"),
             M("summon", "The Keepers Come", phase=2, every=1, creature="Brine Court Eelmaster", count=2, hp=0.03,
               damage=0.6),
             M("timer", "The Water Boils", phase=3, after=3, per=6, cap=6),
             M("soak", "Shell-Crack Shockwave", every=6, turns=2, power=1.7, school="fire")]
    SHORT = {"name": "The Long Wind-Up", "turns": 3, "guard": 0.4, "reward": 0.3, "open": "Arm Hanging",
             "job": "keep hitting it, every attack from anyone takes 8% off the punch"}
    PUNCH, OFF = 1.1, 0.08
    NORMAL = {"punch": PUNCH, "off": OFF}
    ATLAS = (("The Long Wind-Up", "At 66% and 33% health, winds up for 3 turns and takes 40% less damage. Then it "
                                  "punches everyone for {dmg:punch} Fire damage. Every attack that lands on it, "
                                  "whoever makes it, takes {pct:off} off the punch. Take off all of it and it takes "
                                  "30% more damage for 2 turns."),)

    def short_start(self):
        self.taken = 0

    def short_done(self):
        return self.taken * self.OFF >= 1.0

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and target is self.boss and is_offensive(ability):
            self.taken += 1
            left = max(0, 100 - int(self.taken * self.OFF * 100))
            warn(self.engine, "raid_short", f"The Long Wind-Up: the punch is at {left}%, keep hitting it", self.short)

    def short_won(self):
        self.say("The arm drops with nothing left in it, and the Boiling Fist looks almost embarrassed.")

    def short_failed(self):
        share = max(0.0, 1 - self.taken * self.OFF)
        self.hit_all(self.PUNCH * share, "fire", braced_halves=True)
        self.say(f"The Long Wind-Up lets go, with {int(share * 100)}% of it left.")
