"""
The Caverns of Time's seven raid-like bosses, one an age (tools/build_caverns_bosses.py, docs/caverns_of_time_brief.md).

Kyle, 23 Dec 2026: "raid-like ilvl 75 bosses", and "Morrigan champion can be the hardest boss. When you kill it she's
disappointed but won't waste good blood." Each is somebody or something that met one of the two gods and didn't come off well.
None of them is a god, and there's no fighting either god anywhere.

They're held to docs/raid_standard.md: a proper fight all the way through, one thing that only this boss does, and one short phase
at two thirds and one third of its health with a job of its own.

  The First Animal            hasn't settled on a shape.      DON'T LET IT RUN: get in front of it.
  The Last Wave               pulls people under.              THREE CRESTS: break them smallest first.
  Lord Aelthas of the Lanterns  lives off other people's years.  THE TOAST: whoever has a glass keeps still.
  The Governor of Kalimdor    fines people.                    BY ORDER: weapons one turn and magic the next.
  The Farseer Who Noticed     hits you with what's missing.    EMPTY CHAIRS: everybody breaks their own.
  The Last Warchief           calls people out.                THE CHALLENGE: one of you fights him.
  Morrigan's Champion         has strings.                     SOMEBODY HAS TO PAY: whoever's braced splits the bill.

The answers are class tools, as everywhere: defensives, taunts, stuns, dispels, interrupts, heals and picking the right target.
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, is_defensive, is_interrupt, is_offensive, is_spell, is_taunt, tank_of, warn
from combat.encounters.patterns import M
from combat.encounters.raid import RaidBoss


class AgeBoss(RaidBoss):
    """Out in the open, raid strength, and somebody pays for it by the week."""

    def on_phase(self, phase):
        self.start_short()

    def ally(self, pool=None):
        pool = [a for a in (pool or self.allies()) if a is not None]
        return random.choice(pool) if pool else None

    def not_tank(self):
        tank = tank_of(self.engine)
        return [a for a in self.allies() if a is not tank] or self.allies()


# ================================================================================================ the First Morning
@boss("The First Animal")
class TheFirstAnimal(AgeBoss):
    """It's never settled on what it is, so it tries another one every few turns."""
    OPEN = "The First Animal looks at you with far too many eyes. It's shaking. It doesn't know what's the matter with it."
    PHASE_LINES = ("The First Animal goes up on its back legs and looks for a way out. It's going to run, and it's going to go through "
                   "everybody.", "It's trying to run again. It's making a noise that hasn't got a name.")
    MECHS = [M("blow", "All of Its Weight", every=5, first=3, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("spread", "The First Fever", every=4, power=0.045, school="shadow", dispel="disease"),
             M("stack", "Trodden Flowers", every=5, first=4, at="other", cap=4, power=0.035, school="nature", dispel="poison"),
             M("ramp", "It Can't Stop Shaking", phase=3, per=7, cap=6),
             M("soak", "The Ground Remembers", every=7, first=5, turns=2, power=1.5, school="nature")]
    SHORT = {"name": "Don't Let It Run", "turns": 3, "guard": 0.7, "reward": 0.35, "open": "Out of Breath",
             "job": "get in front of it: four taunts, stuns or defensive abilities between you"}
    STOPS, BOLT = 4, 0.85
    EVERY, MAUL, BREACH, KICK = 4, 0.5, 0.28, 0.42
    NORMAL = {"stops": STOPS, "bolt": BOLT, "every": EVERY, "maul": MAUL, "breach": BREACH, "kick": KICK}
    SHAPES = ("Something Like a Bear", "Something Like a Whale", "Something Like a Horse")
    ATLAS = (("What It Is Today", "Every {v:every} turns it changes shape, and each shape has its own hit. The bear mauls the tank for "
                                  "{dmg:maul} damage. The whale comes down on everyone for {dmg:breach} damage. The horse kicks someone who "
                                  "isn't the tank for {dmg:kick} damage."),
             ("Don't Let It Run", "At 66% and 33% health, for up to 3 turns, it takes 70% less damage and gets ready to bolt. Use "
                                  "{v:stops} taunts, stuns, interrupts or defensive abilities between you and it takes 35% more damage for 2 "
                                  "turns. If you don't, it runs through everyone for {dmg:bolt} damage."))

    def begin(self):
        self.shape = -1

    def sig(self):
        if not self.every(self.EVERY, 2):
            return False
        self.shape = (self.shape + 1) % 3
        what = self.SHAPES[self.shape]
        if self.shape == 0:
            t = tank_of(self.engine) or self.ally()
            if t is None:
                return False
            self.say(f"What It Is Today: {what}. It mauls {t.name} ({self.hit(t, self.set_damage(self.MAUL))}).")
        elif self.shape == 1:
            self.hit_all(self.BREACH)
            self.say(f"What It Is Today: {what}. It goes up, and it comes down on everybody.")
        else:
            t = self.ally(self.not_tank())
            if t is None:
                return False
            self.say(f"What It Is Today: {what}. It kicks {t.name} ({self.hit(t, self.set_damage(self.KICK))}).")
        return True

    def short_start(self):
        self.stopped = 0

    def short_done(self):
        return self.stopped >= self.STOPS

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and actor in self.allies() and (is_taunt(ability) or is_interrupt(ability) or is_defensive(ability)):
            self.stopped += 1
            left = max(0, self.STOPS - self.stopped)
            if left:
                warn(self.engine, "raid_short", f"Don't Let It Run: {left} more in front of it", self.short)

    def short_won(self):
        self.say("You're all in front of it, and there isn't a way round. It stands there with its sides going in and out, and it looks at you.")

    def short_failed(self):
        self.hit_all(self.BOLT, braced_halves=True)
        self.say("It runs. It goes through everyone, and round, and back, because there isn't anywhere that it hurts less.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            out["defend"] += [a for a in self.allies() if not braced(a)]


# ================================================================================================ the Stopped Sea
@boss("The Last Wave")
class TheLastWave(AgeBoss):
    """The only thing left that moves. It comes in three pieces when it's hurt, and they've got to be taken in order."""
    OPEN = "The biggest wave there ever was turns its head."
    PHASE_LINES = ("The Last Wave draws right back, and three crests stand up where it was. There's a little one, a middling one, and one that "
                   "blots out the sun.", "It draws back again. This time you can see a ship's mast in the middle of the big one.")
    MECHS = [M("blow", "Broken Mast", every=4, at="tank", turns=2, power=0.9, school="frost", answer="defensive cooldown"),
             M("cast", "Low and Rising", every=6, first=4, power=0.45, school="frost"),
             M("row", "Backwash", every=5, first=3, turns=2, power=0.5, school="frost"),
             M("slow", "Up to the Knees", every=6, first=5, at="healer", turns=3, power=40, dispel="magic", school="frost"),
             M("timer", "The Tide's Coming In", phase=3, after=4, per=7, cap=5),
             M("soak", "All of It at Once", every=7, turns=2, power=1.6, school="frost")]
    SHORT = {"name": "Three Crests", "turns": 4, "guard": 0.95, "reward": 0.4, "open": "Flat Calm",
             "job": "break the crests smallest first"}
    CRESTS = (("The Little One", 0.022), ("The Middling One", 0.035), ("The Great One's Shadow", 0.05))
    WRONG, CRASH, UNDER, EVERY = 0.45, 0.8, 0.32, 5
    NORMAL = {"wrong": WRONG, "crash": CRASH, "under": UNDER, "every": EVERY, "little": 0.022, "middling": 0.035, "great": 0.05}
    ATLAS = (("Pulled Under", "Every {v:every} turns, pulls one person who isn't the tank under for a turn and deals {dmg:under} Frost damage to "
                              "them. They can't act until they come up."),
             ("Three Crests", "At 66% and 33% health, for up to 4 turns, it takes 95% less damage and three crests stand up with {hp:little}, "
                              "{hp:middling} and {hp:great} health. Break them smallest first and it takes 40% more damage for 2 turns. "
                              "Breaking one out of order deals {dmg:wrong} Frost damage to everyone. Any still standing at the end come down "
                              "together for {dmg:crash} Frost damage to everyone."))

    def sig(self):
        if not self.every(self.EVERY, 3):
            return False
        t = self.ally(self.not_tank())
        if t is None:
            return False
        dealt = self.hit(t, self.set_damage(self.UNDER), "frost")
        if t.is_alive():
            self.remove(t, 1, "Pulled Under", "cv_under")
        self.say(f"Pulled Under: {t.name} goes down without a sound ({dealt}).")
        return True

    def short_start(self):
        self.crests = []
        for name, hp in self.CRESTS:
            for m in self.summon("Sea-Glass Swimmer", 1, role="crest", hp=hp, damage=0.35, row="front"):
                m.name = name
                self.crests.append(m)
        self.sloppy = False

    def short_done(self):
        for m in list(self.crests):
            if m.is_alive():
                continue
            smaller = [c for c in self.crests[:self.crests.index(m)] if c.is_alive()]
            self.crests.remove(m)
            if smaller:
                self.sloppy = True
                self.hit_all(self.WRONG, "frost")
                self.say(f"{m.name} goes over before {smaller[0].name.lower()} does, and it takes everybody with it.")
        return not self.crests

    def short_won(self):
        self.say("Three Crests, and they've gone down one after the other, the way that waves are meant to. For a moment it's flat calm.")

    def short_failed(self):
        self.clear_adds_of("crest")
        self.crests = []
        self.hit_all(self.CRASH, "frost", braced_halves=True)
        self.say("What's left of the crests comes down together.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            up = [c for c in getattr(self, "crests", []) if c.is_alive()]
            out["focus"] = up[:1] + out["focus"]
            out["leave"] = out.get("leave", []) + up[1:]


# ================================================================================================ the Night Before
@boss("Lord Aelthas of the Lanterns")
class LordAelthas(AgeBoss):
    """He asked her for one more year, and there are four hundred names on his guest list."""
    OPEN = "\"You're not on the list,\" says Lord Aelthas, and he smiles, and he's never looked better. \"How lovely. Do have a glass of something.\""
    PHASE_LINES = ("\"A toast!\" Lord Aelthas claps his hands, and there's a glass in somebody's fingers, and nobody saw who put it there.",
                   "\"One more,\" he says. \"One more, and then we'll all go home.\" His hands have started to shake.")
    MECHS = [M("blow", "The Host Insists", every=4, at="tank", turns=2, power=0.85, school="shadow", answer="defensive cooldown"),
             M("cast", "Another Year, Please", every=6, first=5, effect="heal", power=0.05, school="shadow"),
             M("spread", "Red Thread", every=4, power=0.045, school="shadow", dispel="curse"),
             M("doom", "Name on the List", every=7, first=4, turns=3, power=0.75, school="shadow", dispel="magic"),
             M("ramp", "Midnight", phase=3, per=7, cap=6),
             M("soak", "All the Lanterns at Once", every=7, turns=2, power=1.5, school="arcane")]
    SHORT = {"name": "The Toast", "turns": 3, "guard": 0.5, "reward": 0.35, "open": "Feeling His Age",
             "job": "whoever's holding a glass doesn't attack, or gets it dispelled"}
    GLASSES, SIP, MEND, EVERY, LAMP, LAMP_HP = 2, 0.3, 0.02, 5, 0.09, 0.02
    NORMAL = {"glasses": GLASSES, "sip": SIP, "mend": MEND, "every": EVERY, "lamp": LAMP, "lamp_hp": LAMP_HP}
    ATLAS = (("Somebody Else's Year", "Every {v:every} turns a lantern drifts over from the party with {hp:lamp_hp} health. While it burns he deals "
                                      "{pct:lamp} more damage. They add up, so put them out."),
             ("The Toast", "At 66% and 33% health, for 3 turns, he does nothing and takes 50% less damage, and {v:glasses} of you are handed a "
                           "glass. Each time someone with a glass attacks, they take {dmg:sip} Shadow damage and he heals for {pct:mend} of his "
                           "health. A glass can be dispelled as magic. If nobody drinks, he takes 35% more damage for 2 turns."))

    def sig(self):
        up = len(self.adds("lamp"))
        if up:
            self.effect_on(self.boss, "cv_years", "Somebody Else's Year", 3, kind="buff", stat_mods={"damage_dealt_pct": self.LAMP * 100 * up})
        if self.every(self.EVERY, 3) and up < 3:
            for m in self.summon("Fever-Bright Guest", 1, role="lamp", hp=self.LAMP_HP, damage=0.4, row="front"):
                m.name = "Somebody Else's Lantern"
            self.say("A lantern comes in over the hedge. There's a name on the side of it, and it isn't his.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("lamp")
        if self.short is not None:
            out["hold_for"] = (out.get("hold_for") or []) + self._holding()

    def _holding(self):
        return [a for a in self.allies() if self.effect(a, "cv_glass") is not None]

    def short_start(self):
        self.drunk = 0
        pool = self.allies()
        random.shuffle(pool)
        got = pool[:self.GLASSES]
        for a in got:
            self.effect_on(a, "cv_glass", "The Red Vintage", 4, dispel="magic")
        self.say(f"There's a glass in {' and '.join(a.name for a in got)}'s hand.")

    def short_done(self):
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and is_offensive(ability) and actor in self._holding():
            self.drunk += 1
            dealt = self.hit(actor, self.set_damage(self.SIP), "shadow")
            self.boss.heal(int(self.boss.max_health * self.MEND))
            self.say(f"The glass tips as {actor.name} swings, and Lord Aelthas breathes in ({dealt}).")

    def short_failed(self):
        for a in self._holding():
            self._strip(a, "cv_glass")
        if self.drunk:
            self.say("\"Your very good health,\" says Lord Aelthas.")
            return
        self.effect_on(self.boss, "raid_open", self.SHORT["open"], 2, stat_mods={"damage_taken_pct": self.SHORT["reward"]})
        self.say("Nobody drinks. He looks round at all of the full glasses, and for a moment he's a very sick old man in a beautiful coat.")


# ================================================================================================ the Long Burning
@boss("The Governor of Kalimdor")
class TheGovernor(AgeBoss):
    """He won everything a thousand years ago. He's delighted that you've come."""
    OPEN = "\"Do you have an appointment?\" says the Governor. He gets up. It takes him a while. \"No? Oh, thank goodness.\""
    PHASE_LINES = ("\"BY ORDER,\" says the Governor, and you can hear a pen somewhere. He's sat down again, and he's reading from a list.",
                   "\"BY ORDER,\" he says again, and he's grinning now. He's got one wing up, and it's got a hole in it, and he's forgotten that it hurts.")
    MECHS = [M("blow", "The Ceremonial Blade", every=4, at="tank", turns=2, power=1.0, answer="defensive cooldown"),
             M("cast", "Any Other Business", every=6, first=3, power=0.45, school="fire"),
             M("vuln", "On the Record", every=4, first=2, cap=4, per=0.06, power=0.7),
             M("summon", "Quorum", phase=2, every=1, creature="Street Constable, Second Class", count=2, hp=0.03, damage=0.6),
             M("ramp", "He Remembers How", phase=3, per=8, cap=6),
             M("soak", "Fire in the Records Office", every=7, turns=2, power=1.6, school="fire")]
    SHORT = {"name": "By Order", "turns": 4, "guard": 0.4, "reward": 0.35, "open": "Out of Regulations",
             "job": "no magic this turn, and no weapons the next: read the order"}
    FINE, TAX, EVERY = 0.3, 0.24, 5
    NORMAL = {"fine": FINE, "tax": TAX, "every": EVERY}
    ATLAS = (("Arrears", "Every {v:every} turns, charges the two healthiest of you {dmg:tax} Fire damage each."),
             ("By Order", "At 66% and 33% health, for 4 turns, he does nothing and takes 40% less damage, and he reads out an order. It's \"No Magic\", then "
                          "\"No Weapons\", turn about. An attack that breaks the order deals {dmg:fine} Fire damage to whoever made it. Healing and "
                          "defending are always allowed. If the party breaks two orders or fewer, he takes 35% more damage for 2 turns."))

    def sig(self):
        if not self.every(self.EVERY, 4):
            return False
        pool = sorted(self.allies(), key=lambda a: -a.current_health / max(1, a.health))[:2]
        for a in pool:
            self.hit(a, self.set_damage(self.TAX), "fire")
        self.say(f"Arrears: {' and '.join(a.name for a in pool)} look as if they can afford it.")
        return bool(pool)

    def short_start(self):
        self.fines, self.banned = 0, "magic"
        self.say("\"No Magic,\" the Governor reads. \"It was carried.\"")

    def _warn_short(self):
        what = "No Magic: weapons only" if self.banned == "magic" else "No Weapons: magic only"
        warn(self.engine, "raid_short", f"By Order: {what}", self.short)

    def short_turn(self):
        self.banned = "weapons" if self.banned == "magic" else "magic"
        self.say("\"No Weapons,\" the Governor reads." if self.banned == "weapons" else "\"No Magic,\" the Governor reads.")

    def short_done(self):
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is None or not ok or not is_offensive(ability) or actor not in self.allies():
            return
        magic = getattr(ability, "damage_school", None) or getattr(ability, "school", None) or ("magic" if is_spell(ability) else "physical")
        if (magic != "physical") == (self.banned == "magic"):
            self.fines += 1
            self.say(f"{actor.name} is out of order ({self.hit(actor, self.set_damage(self.FINE), 'fire')}).")

    def short_failed(self):
        if self.fines > 2:
            self.say(f"\"That's {self.fines} fines,\" says the Governor. \"I haven't had such a good afternoon in years.\"")
            return
        self.effect_on(self.boss, "raid_open", self.SHORT["open"], 2, stat_mods={"damage_taken_pct": self.SHORT["reward"]})
        self.say("The Governor turns the page over, and there's nothing on the back. \"Everything seems to be in order,\" he says, and he sounds quite lost.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            wrong = []
            for a in self.allies():
                spells = sum(1 for ab in (getattr(a, "abilities", None) or []) if is_offensive(ab) and is_spell(ab))
                blows = sum(1 for ab in (getattr(a, "abilities", None) or []) if is_offensive(ab) and not is_spell(ab))
                if (self.banned == "magic") == (spells > blows):
                    wrong.append(a)
            out["hold_for"] = (out.get("hold_for") or []) + wrong


# ================================================================================================ the Quiet Azeroth
@boss("The Farseer Who Noticed")
class TheFarseer(AgeBoss):
    """He was Ragath's teacher, and he noticed first. He's been trying to make the noise himself."""
    OPEN = "\"SHHH!\" says the farseer. \"SHHH! Can't you hear it? Can't you hear that you can't?\""
    PHASE_LINES = ("\"SIT DOWN!\" he shouts. \"All of you! I've kept your places!\" And he has. There's a chair for everybody.",
                   "\"There,\" he says, very gently, \"there, now, I've got them out again,\" and the chairs come back.")
    MECHS = [M("blow", "Something Missing", every=4, at="tank", turns=2, power=0.9, school="nature", answer="defensive cooldown"),
             M("cast", "Be Louder", every=5, first=3, power=0.45, school="nature"),
             M("reflect", "He Hears It Back", every=8, first=6, turns=2, power=0.12),
             M("hold", "Listen", every=7, first=4, count=1, turns=1),
             M("drain", "Used to Be Here", phase=3, every=4, at="lowest", power=0.4, school="arcane"),
             M("soak", "Where Is Everybody", every=7, turns=2, power=1.6, school="nature")]
    SHORT = {"name": "Empty Chairs", "turns": 4, "guard": 0.9, "reward": 0.45, "open": "Somebody Came",
             "job": "everybody breaks their own chair"}
    CHAIR_HP, LOUD, BRANCH, EVERY = 0.2, 0.28, 0.34, 5
    NORMAL = {"loud": LOUD, "branch": BRANCH, "every": EVERY}
    ATLAS = (("Four Totems", "Every {v:every} turns lightning goes from him to one of you, and from them to another, for {dmg:branch} Nature damage each."),
             ("Empty Chairs", "At 66% and 33% health, for up to 4 turns, he takes 90% less damage and puts out a chair with each of your names on "
                              "it. A chair breaks the moment its owner attacks it, and nobody else can hurt it. Break them all and he takes 45% more "
                              "damage for 2 turns. Every turn, each chair still standing deals {dmg:loud} Arcane damage to whoever it belongs to."))

    def sig(self):
        if not self.every(self.EVERY, 2):
            return False
        pool = self.allies()
        random.shuffle(pool)
        for a in pool[:2]:
            self.hit(a, self.set_damage(self.BRANCH), "nature")
        self.say(f"Four Totems: it goes through {' and into '.join(a.name for a in pool[:2])}.")
        return bool(pool)

    def short_start(self):
        self.chairs = {}
        folk = self.allies()
        made = self.summon("Unarrived Builder", len(folk), role="chair", hp=self.CHAIR_HP, damage=0.0, row="front")
        for a, m in zip(folk, made):
            m.name = f"{a.name}'s Chair"
            self.effect_on(m, "cv_chair", "Kept for You", 99, kind="buff", stat_mods={"damage_taken_pct": -1.0})
            self.chairs[m] = a

    def _gone(self, m):
        self.chairs.pop(m, None)
        m.current_health = 0

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and ok and is_offensive(ability) and self.chairs.get(target) is actor:
            self._gone(target)
            self.say(f"{actor.name} breaks it. It was a good chair.")

    def short_done(self):
        for m, a in list(self.chairs.items()):
            if not m.is_alive() or not a.is_alive():
                self._gone(m)
        return not self.chairs

    def short_turn(self):
        for m, a in list(self.chairs.items()):
            if a.is_alive():
                self.hit(a, self.set_damage(self.LOUD), "arcane")
        if self.chairs:
            self.say("The chairs that are left are very, very quiet.")

    def short_won(self):
        self.say("Every one of the Empty Chairs is broken. \"Oh,\" says the farseer. \"You came! You're here, you came!\" And he forgets to lift his staff.")

    def short_failed(self):
        for m in list(self.chairs):
            self._gone(m)
        self.say("He carries the chairs back in, one at a time, and he won't look at you.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None:
            mine = {a: m for m, a in self.chairs.items() if m.is_alive()}
            out["mine"] = mine
            out["leave"] = out.get("leave", []) + list(mine.values())


# ================================================================================================ Old Orgrimmar
@boss("The Last Warchief")
class TheLastWarchief(AgeBoss):
    """He died in the chair, and they buried him. When nobody else would sit in it, he got up."""
    OPEN = "\"COURT,\" says the Last Warchief, and dust comes out with it, \"IS IN SESSION.\""
    PHASE_LINES = ("The Last Warchief holds up one hand, and the ivy stops moving. He's pointing at one of you. \"YOU.\"",
                   "\"YOU,\" says the Last Warchief, and he throws his shield away. \"COME ON, THEN.\"")
    MECHS = [M("blow", "Oathbreaker", every=4, at="tank", turns=2, power=1.0, answer="defensive cooldown"),
             M("row", "Swept Off the Steps", every=5, first=3, turns=2, power=0.5),
             M("stack", "Grave Rot", every=4, at="tank", cap=5, power=0.045, school="shadow", dispel="disease"),
             M("summon", "The Guard Stands To", phase=2, every=1, creature="Ivy Guard", count=2, hp=0.035, damage=0.7),
             M("absorb", "Held to Account", every=8, first=6, turns=4, fill=0.22, burst=0.6, school="shadow"),
             M("timer", "The Roof's Coming Down", phase=3, after=4, per=7, cap=6),
             M("soak", "For the Horde", every=7, turns=2, power=1.7)]
    SHORT = {"name": "The Challenge", "turns": 4, "guard": 0.0, "reward": 0.4, "open": "Down on One Knee",
             "job": "only the one he's named can hurt him: keep them alive"}
    NEED, DUEL, LOST, EVERY, SHOUT = 0.045, 0.3, 0.06, 6, 0.26
    NORMAL = {"need": NEED, "duel": DUEL, "lost": LOST, "every": EVERY, "shout": SHOUT}
    ATLAS = (("Nobody Is Dismissed", "Every {v:every} turns, bellows at everyone for {dmg:shout} damage."),
             ("The Challenge", "At 66% and 33% health, he names whoever's done him the most harm and fights them alone for up to 4 turns, hitting them "
                               "for {dmg:duel} damage every turn. Nobody else can hurt him, and the one he's named deals double. Take {hp:need} health "
                               "off him that way and he takes 40% more damage for 2 turns. If you can't, he heals for {pct:lost} of his health."))

    def begin(self):
        self.harm = {}

    def sig(self):
        if self.every(self.EVERY, 4):
            self.hit_all(self.SHOUT)
            self.say("Nobody Is Dismissed! It rattles the slates on what's left of the roof.")
            return True
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and target is self.boss and is_offensive(ability) and actor in self.allies():
            self.harm[actor] = self.harm.get(actor, 0) + max(0, getattr(self, "_was_hp", self.boss.current_health) - self.boss.current_health)
        self._was_hp = self.boss.current_health

    def tick(self, actor):
        self._was_hp = self.boss.current_health
        super().tick(actor)

    def short_start(self):
        tank = tank_of(self.engine)
        pool = [a for a in self.allies() if a is not tank] or self.allies()
        self.named = max(pool, key=lambda a: self.harm.get(a, 0)) if pool else None
        self.line = self.boss.current_health - int(self.boss.max_health * self.NEED)
        for a in self.allies():
            if a is self.named:
                self.effect_on(a, "cv_named", "Named by the Warchief", 9, kind="buff", stat_mods={"damage_dealt_pct": 100})
            else:
                self.effect_on(a, "cv_unnamed", "Not Your Fight", 9, stat_mods={"damage_dealt_pct": -98})

    def short_turn(self):
        if self.named is not None and self.named.is_alive():
            dealt = self.hit(self.named, self.set_damage(self.DUEL))
            self.say(f"The Last Warchief brings the axe down on {self.named.name} ({dealt}).")

    def short_done(self):
        return self.boss.current_health <= self.line

    def _over(self):
        for a in self.allies():
            self._strip(a, "cv_named")
            self._strip(a, "cv_unnamed")

    def short_won(self):
        self._over()
        self.say("The Challenge is over, and the Last Warchief's on one knee. He laughs. It sounds like a door. \"GOOD,\" he says.")

    def short_failed(self):
        self._over()
        self.boss.heal(int(self.boss.max_health * self.LOST))
        self.say("\"NOT YET,\" says the Last Warchief, and he sounds as if he'd hoped for better.")

    def hint(self, out):
        super().hint(out)
        if self.short is not None and self.named is not None and self.named.is_alive():
            out.setdefault("mend", []).insert(0, self.named)
            out["save"] = [self.named] + out.get("save", [])


# ================================================================================================ the Red Court
@boss("Morrigan's Champion")
class MorrigansChampion(AgeBoss):
    """He signed, and he thought that he'd be the only one. He's still trying to pay for it all himself."""
    OPEN = "The Champion stands up very straight. There's a thread at every joint of his armour, and every thread goes down into the floor. \"Forgive me,\" he says."
    PHASE_LINES = ("The threads pull tight. \"The bill,\" says the Champion, and it isn't his voice, \"has come.\"",
                   "\"What was spilled,\" says the Champion. \"What is spilled. What is yet to be.\" He's holding out one hand to stop you, and the other one's "
                   "lifting the sword.")
    MECHS = [M("blow", "The King's Own Hand", every=4, at="tank", turns=2, power=1.05, spill=0.3, answer="defensive cooldown"),
             M("cast", "The Ninth Clause", every=5, first=3, power=0.5, school="shadow"),
             M("vuln", "Drop by Drop", every=3, first=4, cap=4, per=0.08, power=0.8),
             M("spread", "Ruby Rust", every=4, power=0.05, school="shadow", dispel="disease"),
             M("steal", "Pulled to His Feet", every=7, first=5, turns=1),
             M("doom", "On Her List", phase=2, every=8, first=6, turns=3, power=0.8, school="shadow", dispel="curse"),
             M("ramp", "He Can't Put It Down", phase=3, per=8, cap=7),
             M("soak", "It All Runs Downhill", every=7, turns=2, power=1.7, school="shadow")]
    SHORT = {"name": "Somebody Has to Pay", "turns": 4, "guard": 0.6, "reward": 0.4, "open": "Slack Strings",
             "job": "be braced: whoever is splits the bill, and if nobody is then everyone pays all of it"}
    BILL, FULL, EVERY, STRINGS, STRING_HP, TUG = 1.5, 0.62, 6, 2, 0.022, 0.16
    NORMAL = {"bill": BILL, "full": FULL, "every": EVERY, "strings": STRINGS, "string_hp": STRING_HP, "tug": TUG}
    ATLAS = (("Strings", "Every {v:every} turns, {v:strings} of the threads come up out of the floor with {hp:string_hp} health each. Every turn, each one "
                         "that's still there deals {dmg:tug} Shadow damage to someone and gives him 6% more damage. Cut them."),
             ("Somebody Has to Pay", "At 66% and 33% health, for 4 turns, he does nothing and takes 60% less damage. The bill comes at the end of each of those "
                                     "turns. It's {dmg:bill} Shadow damage, split between everyone who's braced or shielded. If nobody is, everyone takes "
                                     "{dmg:full} Shadow damage. If somebody pays every time, he takes 40% more damage for 2 turns."))

    def begin(self):
        self.pull = 0

    def sig(self):
        lines = self.adds("string")
        for _ in lines:
            t = self.ally()
            if t is not None:
                self.hit(t, self.set_damage(self.TUG), "shadow")
        if lines:
            self.pull = min(5, self.pull + len(lines))
        else:
            self.pull = max(0, self.pull - 1)
        if self.pull:
            self.effect_on(self.boss, "cv_pull", "Pulled Tight", 3, kind="buff", stat_mods={"damage_dealt_pct": 6 * self.pull})
        if self.every(self.EVERY, 3) and len(lines) < 4:
            for m in self.summon("Red Glass Hound", self.STRINGS, role="string", hp=self.STRING_HP, damage=0.0, row="front"):
                m.name = "A Red Thread"
            self.say("Strings: two of the threads come up out of the floor, looking for something else to hold on to.")
            return True
        return False

    def short_start(self):
        self.owed = 0

    def short_done(self):
        return False

    def short_turn(self):
        payers = [a for a in self.allies() if braced(a)]
        if payers:
            share = self.BILL / len(payers)
            for a in payers:
                self.hit(a, self.set_damage(share), "shadow")
            self.say(f"Somebody Has to Pay, and {', '.join(a.name for a in payers)} {'does' if len(payers) == 1 else 'do'}.")
        else:
            self.owed += 1
            self.hit_all(self.FULL, "shadow")
            self.say("Nobody steps forward, so everybody pays.")

    def short_failed(self):
        if self.owed:
            self.say("\"Thank you,\" says the voice that isn't his.")
            return
        self.effect_on(self.boss, "raid_open", self.SHORT["open"], 2, stat_mods={"damage_taken_pct": self.SHORT["reward"]})
        self.say("Every bill's been met. The strings go slack, and the Champion looks at his own hand as if it had just been given back to him.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("string")
        if self.short is not None and not any(braced(a) for a in self.allies()):
            out["defend"] += sorted(self.allies(), key=lambda a: -a.current_health)[:2]      # two share it, and the rest get on with it


#: what happens when he falls (Kyle: "When you kill it she's disappointed but won't waste good blood"). It's the fight's last words
#: (tools/build_caverns_bosses.py "won"), and there's nothing that the player can do to her
