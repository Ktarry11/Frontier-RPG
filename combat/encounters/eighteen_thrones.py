"""THE EIGHTEEN THRONES, tier 2's large raid (docs/eighteen_thrones_raid.md, tools/build_eighteen_thrones.py). Item level 89, and the last two are 92.

Kyle, 28 and 29 Dec 2026: "The dead kings' court", "Big raid needs to be built up across continent", "make proper bosses", "complex trash", "Make the raids memorable right." Every king has a weapon, a place and a rule of his own, and by the time
you get here somebody in his country's told you what he needs to hear. He hears it at the end.

THE FRONT DOOR      ORVAR      is marble, and it takes everybody to chip it
THE LOW THRONES     SIGVAT     the hall's filling up. Break the sluice
                    SVERKER    somebody's always crying, and a heal passes it on
                    ARNBJORN   three lights in the marsh, and only the one is kind
                    ROALD      gives everybody more than they can carry. You can say no
THE HIGH THRONES    EIRVIND    hunts one of you. Somebody can stand in the way
                    HRODGAR    the lightning's coming for whoever hit him hardest
                    THORKEL    nobody's to be left behind
THE LIT THRONES     HALDAN     every blow that you live through cracks his own link
                    AURVALD    too bright, or too dark
                    VARDULF    doesn't let go
THE LAST THRONE     NOBODY'S KING   picks up what the others have put down
                    THE OATH        all eighteen of them, and then seventeen
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, tank_of, unwarn, warn
from combat.encounters.himmelhval import HvalBoss, HvalTrash
from combat.encounters.longfall import swap
from combat.encounters.patterns import M, _row
from combat.rows import MELEE, reach_of

RAID = "eighteen_thrones"


class King(HvalBoss):
    THINGS = ("Marble Kingsman", "Sluice of the Low Hall", "Marsh Light", "Kind Light", "Standing Sheaf", "Thicket of Thorns", "Block of Old Ice", "New Link", "Lamp of Lysby", "Chain Hand", "Facet of the Oath")
    #: what he says when he's heard it
    HEARD = ""

    def low(self):
        return min(self.people(), key=lambda a: a.current_health / max(1, a.health), default=None)

    def end(self, victory):
        super().end(victory)
        if victory and self.HEARD:
            self.say(self.HEARD)


def _at(boss_, target):
    return boss_ in (target if isinstance(target, (list, tuple)) else [target])


# ====================================================================== 1. Vemund, the Marble King
@boss("Vemund, the Marble King")
class Vemund(King):
    """He's kept the door for eight hundred years, and he's stood so still at it that it took."""
    OPEN = "The statue by the door turns its head, and there's a noise like a millstone. \"One moment,\" says Vemund. \"Don't tell me. I'll have it. I know *everybody's.*\" He can't find it, and he brings the spear down."
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"You there!\" says Vemund, and he stops, and he looks as though somebody's hit him. \"No. No, I never say that.\" Down both sides of the hall, the statues put a foot off the plinth.",
                   "There's a crack from his crown to his belt. You can hear him in there, a very long way in, going through all of the names.")
    SCENES = {1: "et_door", 2: "et_door_cold", 3: "et_door_cracked"}
    MECHS = [M("blow", "Spear Through the Shield", every=4, first=2, at="tank", turns=2, power=1.25, answer="defensive cooldown"), M("row", "Marble Comes Off the Roof", every=4, first=3, turns=2, power=0.8)]
    PLATES, EACH, BACK, NAMED, GUARD, KIN, SHATTER = 10, 0.06, 2, 0.3, 0.4, 0.045, 0.5
    NORMAL = {"plates": PLATES, "each": EACH, "back": BACK, "named": NAMED, "guard": GUARD, "kin": KIN, "shatter": SHATTER}
    ATLAS = (("Stood Still Too Long", "He's got {v:plates} plates of marble on, and each one's {pct:each} less damage to him. Everybody who attacks him knocks 1 off, once a turn each, and he grows {v:back} back on each of his own."),
             ("You There", "Every 3 turns he forgets 1 person's name, and they start to go the way that he did: {dmg:named} damage a turn, and 30% less haste, until somebody heals them."),
             ("Off the Plinth", "At 65% and 30% health 2 Marble Kingsmen step down, with {hp:kin} health each. He takes {pct:guard} less damage while either one's standing. Each of them goes with a bang, for {dmg:shatter} damage to everyone, halved if they're braced."))
    HEARD = "\"Himmelhval,\" you tell him. \"She's on the wall. She came back every spring.\" Vemund doesn't say anything. Then he says it, very carefully, to get it right. \"Himmelhval,\" says the king. \"Of course it is. *Himmelhval.*\" He sits down on the step, and he's a statue."

    def begin(self):
        self.plates, self.tapped, self.named = self.PLATES, set(), None
        self._skin()

    def _skin(self):
        self._strip(self.boss, "et_plates")
        if self.plates:
            self.effect_on(self.boss, "et_plates", f"Marble x{self.plates}", 999, kind="buff", stat_mods={"damage_taken_pct": -self.EACH * self.plates})
        self.track("Marble", [str(i) for i in range(1, self.PLATES + 1)], at=self.plates - 1)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        from combat.encounters.base import is_offensive
        if ok and actor in self.allies() and _at(self.boss, target) and is_offensive(ability) and actor not in self.tapped:
            self.tapped.add(actor)
            if self.plates:
                self.plates -= 1
                self._skin()
                if not self.plates:
                    self.say_next("bare", "There's an old man under there. He's got a very kind face, and he's horrified. Hit him now!", "That's all of the marble off him again!")

    def tick(self, actor):
        super().tick(actor)
        if self.named is not None:
            who, was = self.named
            if not who.is_alive() or who.current_health > was:
                self._strip(who, "et_named")
                self.named = None
            else:
                self.named = (who, who.current_health)
        for m in list(self.kin):
            if not m.is_alive():
                self.kin.remove(m)
                self.hit_all(self.SHATTER, "physical", braced_halves=True)
                self.say_next("bang", "It goes to pieces, and the pieces go everywhere.", "And there goes the other one.")
        if not self.kin:
            self._strip(self.boss, "et_guard")

    kin = ()

    def on_phase(self, phase):
        self.kin = list(self.summon("Marble Kingsman", 2, role="kin", hp=self.KIN, damage=0.0, row="front"))
        self.effect_on(self.boss, "et_guard", "Kingsmen Up", 999, kind="buff", stat_mods={"damage_taken_pct": -self.GUARD})

    def sig(self):
        self.tapped = set()
        self.plates = min(self.PLATES, self.plates + self.BACK + (self.phase >= 3))
        self._skin()
        if self.named is not None:
            self.strike(self.named[0], self.NAMED)
            self.named = (self.named[0], self.named[0].current_health)
        elif self.every(3, 1):
            t = self.pick(self.others())
            if t is not None:
                self.effect_on(t, "et_named", "Turning to Stone", 99, stat_mods={"haste": -30})
                self.named = (t, t.current_health)
                self.say_next("who", f"\"You there,\" says Vemund, and {t.name}'s boots go white.", f"\"And you're, ah. You're,\" says Vemund. {t.name} can't feel their feet.", f"He's forgotten {t.name}.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.kin if m.is_alive()]
        if self.named is not None:
            out.setdefault("mend", []).append(self.named[0])


# ====================================================================== 2. Sigvat, the Drowned King
@boss("Sigvat, the Drowned King")
class Sigvat(King):
    """He held the harbor open with no gate, and he's been under it ever since."""
    OPEN = "There's a harbor in here, at the bottom of a flight of stairs, and it's coming up them. He's standing in it to his chest with an anchor over his shoulder. \"Is there room?\" says Sigvat. \"There's *always* room.\""
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Every boat that ever went down off Skarhavn comes up the stairs on the one wave. \"Come aboard!\" roars Sigvat. \"Come aboard! All of you!\"", "The tide comes in for the last time. It's over the lamps. You can see him down there by his crown.")
    SCENES = {1: "et_harbor", 2: "et_harbor_high", 3: "et_harbor_under"}
    MECHS = [M("blow", "Anchor, Overarm", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown")]
    DEEP, SLUICE, UNDER, DRAG, CREW, PULL, TIED = 6, 0.045, 0.3, 0.4, 0.022, 0.06, 4
    NORMAL = {"deep": DEEP, "sluice": SLUICE, "under": UNDER, "drag": DRAG, "crew": CREW, "pull": PULL, "tied": TIED}
    ATLAS = (("Water on the Steps", "The water comes up a step every turn. At {v:deep} steps it's over your heads, and everyone takes {dmg:under} Frost damage every turn. Break the sluice, with {hp:sluice} health, and it all runs out."),
             ("Made Fast", "Every 5 turns he ties 1 person to the anchor. They take {dmg:pull} damage a turn, and double for each step past 3 that the water's on, for {v:tied} turns."),
             ("Come Aboard", "From 60% health, every 6 turns 2 of the Drowned Crew climb in, with {hp:crew} health each, and they stand on the sluice: it takes half damage while they're there."),
             ("Undertow on the Stairs", "Every 6 turns 2 people are pulled into the other row, for {dmg:drag} damage, halved if they're braced."))
    HEARD = "\"She asked,\" you tell him. \"She came in to the harbor, and she laid an oar down. She was only asking.\" The water stops. \"And did we make room?\" says Sigvat. Nobody answers him. He takes the anchor off his shoulder, and he lets go of it, and you never hear it land."

    def begin(self):
        self.steps, self.tied, self.gate, self.shut = 1, None, None, 0
        self._gate()
        self._show()

    def _gate(self):
        made = self.summon("Sluice of the Low Hall", 1, role="gate", hp=self.SLUICE, damage=0.0, row="back")
        self.gate = made[0] if made else None

    def _show(self):
        self.track("The water", ["boots", "knees", "belt", "ribs", "chin", "over your head"][:self.DEEP], at=min(self.steps, self.DEEP) - 1, bad=(self.DEEP - 1,))

    def tick(self, actor):
        super().tick(actor)
        if self.gate is not None and not self.gate.is_alive() and self.boss.is_alive():
            self.gate, self.steps, self.shut = None, 0, 3
            self.say_next("out", "The sluice goes, and the whole harbor runs away down the steps with a noise like a bath.", "Out it goes again!", "That's got rid of it, for now.")
            self._show()

    def sig(self):
        if self.gate is None:
            self.shut -= 1
            if self.shut <= 0:
                self._gate()
        self.steps = min(self.DEEP, self.steps + 1 + (self.phase >= 3 and self.turns % 2 == 0))
        self._show()
        if self.steps >= self.DEEP:
            self.hit_all(self.UNDER, "frost")
            self.say_next("under", "It's over your heads.", "Hold your breath!", "You can't tell which way's up.")
        if self.tied is not None:
            who, left = self.tied
            if who.is_alive():
                self.strike(who, self.PULL * 2 ** max(0, self.steps - 3), "frost")
            self.tied = (who, left - 1) if left > 1 and who.is_alive() else None
            if self.tied is None:
                self._strip(who, "et_tied")
        elif self.every(5, 2):
            t = self.pick(self.others(healer=True))
            if t is not None:
                self.tied = (t, self.TIED)
                self.effect_on(t, "et_tied", "Made Fast", 9)
                self.say_next("tie", f"There's a rope round {t.name}, and the anchor's on the other end.", f"He's Made Fast to {t.name} this time.")
        if self.every(6, 3):
            for a in random.sample(self.people(), min(2, len(self.people()))):
                swap(self, a, 2, "Undertow")
                self.strike(a, self.DRAG, "frost")
        if self.phase >= 2 and self.every(6, 0) and len(self.adds("crew")) < 3:
            self.summon("Crewman of the Low Hall", 2, role="crew", hp=self.CREW, damage=0.5, row="front")
            self.say_next("crew", "\"Make room there!\" says Sigvat. Two of them climb in over the rail, and they stand on the sluice to see better.", "\"Room for two more!\"")
        if self.gate is not None:
            self._strip(self.gate, "et_stood")
            if self.adds("crew"):
                self.effect_on(self.gate, "et_stood", "Stood On", 99, kind="buff", stat_mods={"damage_taken_pct": -0.5})
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("crew") + ([self.gate] if self.gate is not None and self.steps >= 3 else [])
        if self.tied is not None and self.steps >= 4:
            out["defend"].append(self.tied[0])


# ====================================================================== 3. Sverker, the Weeping King
@boss("Sverker, the Weeping King")
class Sverker(King):
    """He does it for the whole country. He's never once been asked if he'd like to stop."""
    OPEN = "It's raining in here. It's coming off his crown, and down his sleeves, and it's up to your ankles. \"Give it here,\" says Sverker, and he holds out his hand, and there's a curved sword in the other one. \"Give it here, I'll do it. You've had a horrible day.\""
    PHASE_LINES = ("\"You're *all* upset,\" says Sverker. \"Why did nobody say?\" The rain comes down twice as hard.", "He's stopped crying. That's worse. It's all still in there, and it's coming up to his eyes.")
    SCENES = {1: "et_rain", 2: "et_rain_hard", 3: "et_rain_black"}
    MECHS = [M("row", "Long Wet Edge", every=4, first=2, turns=2, power=0.5), M("cast", "Have a Good Cry", every=7, first=5, effect="heal", power=0.05, window=2)]
    TEARS, GROW, WET, SOBS, TAKE, FLOOD = 0.06, 0.05, 6, 0.2, 0.35, 0.34
    NORMAL = {"tears": TEARS, "grow": GROW, "wet": WET, "sobs": SOBS, "take": TAKE, "flood": FLOOD}
    ATLAS = (("Somebody Has To", "1 person's always crying. It's {dmg:tears} Frost damage, and {dmg:grow} more each turn that it's stayed with the same one. A heal on them passes it to somebody else. From 66% health there are 2 of them."),
             ("Wet to the Skin", "Every turn everyone's healing taken goes down by {v:wet}%, up to 48%. Bracing wrings it out."),
             ("Give It Here", "If anybody's below {pct:take} health on his turn he takes it off them: he heals for 1% of his own, and they get a hug, for {dmg:sobs} damage."),
             ("Dry Eyes", "Below 33% health, every 4 turns it all comes out at once: {dmg:flood} Frost damage to everyone, halved if they're braced."))
    HEARD = "\"Bergljot's got her own, thank you,\" you tell him. \"She'd like to do it herself.\" \"Oh,\" says Sverker. \"Can she manage?\" She can. He looks at his hands. He puts it down, all of it, and it stops raining, and there's only a tired old man, blinking."

    def begin(self):
        self.crying, self.wet = {}, {}
        self._start()

    def _start(self, not_=()):
        t = self.pick([a for a in self.people() if a not in self.crying and a not in not_] or [a for a in self.people() if a not in self.crying])
        if t is not None:
            self.crying[t] = 0
            self.effect_on(t, "et_cry", "Crying", 99)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")):
            for t in [a for a in (target if isinstance(target, (list, tuple)) else [target]) if a in self.crying]:
                if self.crying.pop(t, None):                              # not in the same breath as it came
                    self._strip(t, "et_cry")
                    self._start((t,))
                    self.say_next("pass", f"{t.name} feels better. Somebody else doesn't.", f"{t.name}'s stopped. It's gone round the table.")
                else:
                    self.crying[t] = 0

    def sig(self):
        for a in [a for a in self.crying if not a.is_alive()]:
            self.crying.pop(a)
        while len(self.crying) < min(1 + (self.phase >= 2), len(self.people())):
            before = len(self.crying)
            self._start()
            if len(self.crying) == before:
                break
        for a, n in list(self.crying.items()):
            self.strike(a, self.TEARS + self.GROW * n, "frost")
            self.crying[a] = n + 1
        for a in self.people():
            self.wet[a] = 0 if braced(a) else min(48, self.wet.get(a, 0) + self.WET)
            self._strip(a, "et_wet")
            if self.wet[a]:
                self.effect_on(a, "et_wet", f"Wet to the Skin {self.wet[a]}%", 99, stat_mods={"healing_taken_pct": -self.wet[a]})
        low = self.low()
        if low is not None and low.current_health < low.health * self.TAKE and self.turns % 2:
            self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * 0.01))
            self.strike(low, self.SOBS)
            self.say_next("hug", f"\"Give It Here,\" says Sverker, and he hugs {low.name} so hard that something clicks.", f"\"There, there,\" he says to {low.name}, and he means it. It's like being hugged by a pond.")
        if self.phase >= 3:
            if self.tele_due("flood") if self.telegraphed("flood") else None:
                self.hit_all(self.FLOOD, "frost", braced_halves=True)
                self.say_next("flood", "It all comes up at once, eight hundred years of other people's.", "Here's some more.")
            elif self.every(4, 0):
                self.telegraph("flood", None, 2, "Dry Eyes: it's all coming out, everybody brace")
        return False

    def hint(self, out):
        super().hint(out)
        out.setdefault("mend", []).extend(a for a, n in self.crying.items() if n >= 2)


# ====================================================================== 4. Arnbjorn, the Mire King
@boss("Arnbjorn, the Mire King")
class Arnbjorn(King):
    """Anybody who wants to go may go. He's only never gone himself."""
    OPEN = "The floor's soft. There's a king standing in the middle of it with moss on him, leaning on a stick, and he's been standing there for so long that there's a path that goes round him. \"You can go,\" says Arnbjorn, kindly. \"I shan't ask you why.\" You try to lift your foot."
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("He bangs the stick on the marsh, twice, as if he were calling somebody in. Hands come up.", "He's sinking. He's been sinking for eight hundred years, and he's got as far as his beard. \"It's quite all right,\" says Arnbjorn. \"It's warm.\"")
    SCENES = {1: "et_mire", 2: "et_mire_hands", 3: "et_mire_deep"}
    MECHS = [M("blow", "Crook Round the Ankle", every=5, first=2, at="tank", turns=2, power=1.2, answer="defensive cooldown"), M("stack", "Marsh Fever", every=3, first=2, at="tank", cap=5, power=0.03, school="nature", dispel="disease")]
    LIGHT, LAST, KIND, WRONG, GAS, HANDS, HOLD, SINK = 0.02, 3, 0.16, 0.3, 0.42, 0.02, 0.07, 0.05
    NORMAL = {"light": LIGHT, "last": LAST, "kind": KIND, "wrong": WRONG, "gas": GAS, "hands": HANDS, "hold": HOLD, "sink": SINK}
    ATLAS = (("Three Lights in the Marsh", "Every 6 turns there are 3 lights, with {hp:light} health each. The Kind Light heals everyone for {pct:kind} of their health when it goes out by itself, after {v:last} turns. If you put it out then everyone takes {dmg:wrong} Nature damage."),
             ("They Lead You Off", "Each of the other 2 Marsh Lights that's still lit after {v:last} turns goes up with a bang, for {dmg:gas} Fire damage to everyone, halved if they're braced."),
             ("Hands Come Up", "From 65% health, every 5 turns a pair of Marsh Hands takes hold of 1 person. They can't act, and they take {dmg:hold} damage a turn, until the hands are broken, with {hp:hands} health."),
             ("Up to the Beard", "Below 30% health everyone sinks: {dmg:sink} Nature damage a turn, and more every turn."))
    HEARD = "\"You can go,\" you tell him, \"if you want to.\" \"Me?\" says Arnbjorn. He looks round, to see if there's somebody behind him. \"Oh,\" he says. \"I never thought to ask.\" He pulls one foot up out of the marsh, and it comes, with a sound like a kiss."

    def begin(self):
        self.lights, self.held, self.down = {}, {}, 0

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.lights if not m.is_alive()]:
            self.lights.pop(m)
            if m.name == "Kind Light" and self.boss.is_alive():
                self.hit_all(self.WRONG, "nature")
                self.say_next("wrong", "That was the kind one. It goes out, and the whole marsh groans.", "Not that one!")
        for m in [m for m in self.held if not m.is_alive()]:
            self._strip(self.held.pop(m), "et_hands")

    def sig(self):
        for m in list(self.lights):
            self.lights[m] -= 1
            if self.lights[m] <= 0:
                self.lights.pop(m)
                m.current_health = 0
                if m.name == "Kind Light":
                    for a in self.people():
                        a.current_health = min(a.health, a.current_health + int(a.health * self.KIND))
                    self.say_next("kind", "The Kind Light comes right up to you, and it goes round everybody once, and it's warm.", "There's the kind one. You can feel your toes again.")
                else:
                    self.hit_all(self.GAS, "fire", braced_halves=True)
                    self.say_next("gas", "You'd followed it. They Lead You Off, and then they go bang.", "Bang goes another one.")
        for m, a in list(self.held.items()):
            self.strike(a, self.HOLD, "nature")
        if self.every(6, 1) and not self.lights:
            for name, n in (("Marsh Light", 2), ("Kind Light", 1)):
                for m in self.summon(name, n, role="light", hp=self.LIGHT, damage=0.0, row="back"):
                    self.lights[m] = self.LAST
            self.say_next("light", "There are Three Lights in the Marsh, and only the one of them's kind.", "Here are some more lights. Look at them properly.")
        if self.phase >= 2 and self.every(5, 2) and len(self.held) < 2:
            t = self.pick([a for a in self.others() if a not in self.held.values()])
            made = self.summon("Marsh Hands", 1, role="hands", hp=self.HANDS, damage=0.0, row="front") if t is not None else []
            if made:
                self.held[made[0]] = t
                self.effect_on(t, "et_hands", "Held in the Marsh", 99, is_stun=True)
                self.say_next("hands", f"Hands Come Up out of the marsh, and they've got {t.name} by the belt.", f"Now they've got {t.name}.")
        if self.phase >= 3:
            self.down += 1
            self.hit_all(self.SINK * (1 + self.down * 0.35), "nature")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += list(self.held) + [m for m in self.lights if m.name == "Marsh Light"]
        out["leave"] = out.get("leave", []) + [m for m in self.lights if m.name == "Kind Light"]


# ====================================================================== 5. Roald, the Harvest King
@boss("Roald, the Harvest King")
class Roald(King):
    """There'll be enough for everybody. He's still standing up, with the ladle."""
    OPEN = "There's a table in here as long as a street, and it's laid. Nobody's sitting at it. There's a king at the end in a coat of straw, with a flail over his arm. \"You've not *eaten,*\" says Roald, and he's appalled. \"Sit down! Sit down, the lot of you!\""
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("\"You're not going until that's finished,\" says Roald. Along both of the walls, the sheaves stand up.", "\"There's *plenty!*\" he shouts, and he's thrown the flail right through the table. \"There's got to be plenty! I said that there'd be plenty!\"")
    SCENES = {1: "et_table", 2: "et_table_gold", 3: "et_table_bare"}
    MECHS = [M("blow", "Flail Round the Back of the Shield", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"), M("row", "Threshing", every=5, first=3, turns=2, power=0.46)]
    HELP, OVER, BURST, SHEAF, IN, FEED = 8, 5, 0.6, 0.026, 3, 0.02
    NORMAL = {"help": HELP, "over": OVER, "burst": BURST, "sheaf": SHEAF, "in": IN, "feed": FEED}
    ATLAS = (("Another Helping", "Every 2 turns he fills everybody's plate. A helping's {v:help}% more damage done, and {v:help}% more damage taken, and it stays. Brace, and you've said no, and you put 2 back."),
             ("Couldn't Manage It", "At {v:over} helpings you burst: {dmg:burst} damage, and a good deal of it goes on whoever's next to you."),
             ("The Sheaves Stand Up", "From 66% health, every 6 turns 2 Standing Sheaves get up, with {hp:sheaf} health each. Any that's still up {v:in} turns later is brought in, and he heals for {pct:feed} of his health."),
             ("Nobody Leaves Hungry", "Below 33% health he serves every turn."))
    HEARD = "\"They've all had some,\" you tell him. \"Everyone has. And there's a chair.\" \"Everyone?\" says Roald. He counts you. He looks at the chair for a long time. Then he sits down in it, last of all, and somebody passes him a spoon."

    def begin(self):
        self.plate, self.sheaves = {}, {}

    def _fill(self, a):
        n = self.plate.get(a, 0)
        self._strip(a, "et_plate")
        if n:
            self.effect_on(a, "et_plate", f"Another Helping x{n}", 99, stat_mods={"damage_dealt_pct": self.HELP * n, "damage_taken_pct": self.HELP * n / 100})

    def sig(self):
        if self.phase >= 3 or self.every(2, 1):
            for a in self.people():
                n = self.plate.get(a, 0)
                self.plate[a] = max(0, n - 2) if braced(a) else n + 1
                if self.plate[a] >= self.OVER:
                    self.plate[a] = 1
                    dealt = self.strike(a, self.BURST)
                    same = [b for b in self.people() if b is not a and _row(b) == _row(a)]
                    if same:
                        self.strike(random.choice(same), self.BURST * 0.4)
                    self.say_next("burst", f"{a.name} Couldn't Manage It.", f"{a.name} ought to have said no to the pudding.", f"And there goes {a.name}.")
                self._fill(a)
            self.say_next("serve", "\"Another Helping?\" says Roald. He doesn't wait to hear.", "Round he comes again with the ladle.", "\"You're all *bones,*\" says Roald.")
        for m in list(self.sheaves):
            if not m.is_alive():
                self.sheaves.pop(m)
                continue
            self.sheaves[m] -= 1
            if self.sheaves[m] <= 0:
                self.sheaves.pop(m)
                m.current_health = 0
                self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * self.FEED))
                self.say_next("in", "He's brought one in. He looks a good deal better for it.", "There's another in the barn.")
        if self.phase >= 2 and self.every(6, 0):
            for m in self.summon("Standing Sheaf", 2, role="sheaf", hp=self.SHEAF, damage=0.0, row="back"):
                self.sheaves[m] = self.IN
        self.track("Helpings", [f"{a.name} {self.plate.get(a, 0)}" for a in self.people()], at=max(range(len(self.people())), key=lambda i: self.plate.get(self.people()[i], 0), default=0))
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.sheaves if m.is_alive()]
        out["defend"] += [a for a in self.people() if self.plate.get(a, 0) >= self.OVER - 1]


# ====================================================================== 6. Eirvind Hartsblood
@boss("Eirvind Hartsblood")
class Eirvind(King):
    """He'd never lay a hand on what's standing. So he waits until you aren't."""
    OPEN = "There are trees in here, and they're all in different months. He's sitting in the fork of one with a bow across his knees, and he's got antlers, and they aren't on a hat. \"I'll take what's down,\" says Eirvind. He puts an arrow on the string. \"So I'd stay up, if I were you.\""
    PHASES = (0.7, 0.35)
    PHASE_LINES = ("He whistles. It goes a long way off into the wood, and something a long way off in the wood gets up.", "He drops down out of the tree, and he puts his head down, and he's a very great deal bigger than he was.")
    SCENES = {1: "et_wood", 2: "et_wood_autumn", 3: "et_wood_red"}
    MECHS = [M("spread", "Thorn Under the Skin", every=6, first=4, power=0.05, dispel="poison", school="nature")]
    ARROW, MORE, COVER, HOUND, THICK, HID, GORE, FELL = 0.16, 0.06, 0.7, 0.024, 0.03, 0.9, 0.5, 0.45
    NORMAL = {"arrow": ARROW, "more": MORE, "cover": COVER, "hound": HOUND, "thick": THICK, "hid": HID, "gore": GORE, "fell": FELL}
    ATLAS = (("Quarry", "He hunts 1 person at a time, for {dmg:arrow} damage a turn, and {dmg:more} more with each arrow. If anybody in front of them's braced, they take {pct:cover} less of it. He picks somebody new every 4 turns."),
             ("What's Down", "Anybody who drops below 30% health is what he's been waiting for, and he turns his bow on them for {dmg:fell} damage."),
             ("Into the Trees", "At 70% and 35% health he's gone, and he takes {pct:hid} less damage, until you've cut down 3 Thickets with {hp:thick} health each. 2 Hartsblood Hounds come out of the wood, with {hp:hound} health each."),
             ("Antlers First", "Below 35% health he charges the tank every 3 turns for {dmg:gore} damage, and throws somebody out of the back row into the front."))
    HEARD = "\"They've pulled the nails out,\" you tell him. \"Out of the feast tree. It isn't too late to let go.\" There's a leaf coming down, very slowly, and he puts out his hand and it lands there. \"She's *standing,*\" says Eirvind. \"She was standing the whole time, wasn't she?\" He unstrings the bow."

    def begin(self):
        self.prey, self.shots, self.trees = None, 0, []
        self._mark()

    def _mark(self):
        if self.prey is not None:
            self._strip(self.prey, "et_prey")
        self.prey, self.shots = self.pick([a for a in self.others(healer=True) if a is not self.prey]), 0
        if self.prey is not None:
            self.effect_on(self.prey, "et_prey", "Quarry", 99)
            self.say_next("prey", f"An arrow goes into the ground between {self.prey.name}'s feet. That was only to say hello.", f"He's looking at {self.prey.name} now.", f"Now it's {self.prey.name} he's after.")

    def on_phase(self, phase):
        self.trees = list(self.summon("Thicket of Thorns", 3, role="tree", hp=self.THICK, damage=0.0, row="front"))
        self.effect_on(self.boss, "et_hid", "Into the Trees", 999, kind="buff", stat_mods={"damage_taken_pct": -self.HID})
        self.summon("Hartsblood Hound", 2, role="hound", hp=self.HOUND, damage=0.6, row="front")

    def tick(self, actor):
        super().tick(actor)
        if self.trees and not any(m.is_alive() for m in self.trees):
            self.trees = []
            self._strip(self.boss, "et_hid")
            self.say_next("seen", "There he is! He was only ever behind the third one.", "The last of the thorns comes down, and he's standing there with his mouth open.")

    def sig(self):
        if self.prey is None or not self.prey.is_alive() or self.turns % 4 == 0:
            self._mark()
        if self.prey is not None:
            cover = _row(self.prey) == "back" and any(braced(a) for a in self.people() if _row(a) == "front")
            self.strike(self.prey, (self.ARROW + self.MORE * self.shots) * (1 - self.COVER if cover else 1))
            self.shots += 1
        low = self.low()
        if low is not None and low is not self.prey and low.current_health < low.health * 0.3:
            self.strike(low, self.FELL)
            self.say_next("down", f"\"That's down,\" says Eirvind, and he's looking at {low.name}.", f"He's seen {low.name} on one knee.")
        if self.phase >= 3 and not self.trees and self.every(3, 1):
            t = tank_of(self.engine)
            if t is not None:
                self.strike(t, self.GORE)
            back = [a for a in self.people() if _row(a) == "back"]
            if back:
                swap(self, random.choice(back), 2, "Tossed")
            self.say_next("gore", "Antlers First, and here he comes.", "He's coming round again. Mind the points!")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.trees if m.is_alive()] + self.adds("hound")
        if self.prey is not None and self.shots >= 2:
            front = [a for a in self.people() if _row(a) == "front"]
            out["defend"] += front[:1] or [self.prey]


# ====================================================================== 7. Hrodgar Stormcrown
@boss("Hrodgar Stormcrown")
class Hrodgar(King):
    """If it's got to come down on somebody, then let it be him."""
    OPEN = "You smell it before you see it. There's armor, and there's a crown, and there isn't anybody in it, only the storm. \"Stand behind me,\" says Hrodgar. There's nothing in front of him except for you."
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("He's standing with both arms out, to stop it from getting past him, and it goes straight through. \"*I said that it'd be me!*\"", "There's nothing holding the armor up any more. There's a gauntlet over there, and there's another one over here, and there's thunder in every bit of it.")
    SCENES = {1: "et_storm", 2: "et_storm_near", 3: "et_storm_in"}
    MECHS = [M("blow", "Fist Full of Sky", every=5, first=2, at="tank", turns=2, power=1.25, school="nature", answer="defensive cooldown"), M("cast", "Everybody's Hair", every=7, first=5, effect="aoe", power=0.45, school="nature", window=2)]
    BOLT, NEXT, ROLL, BALLS, BALL, JUMP = 0.55, 0.35, 0.3, 2, 0.022, 0.11
    NORMAL = {"bolt": BOLT, "next": NEXT, "roll": ROLL, "balls": BALLS, "ball": BALL, "jump": JUMP}
    ATLAS = (("Lets It Be You", "On his turn the lightning hits whoever's hurt him the most since his last one, for {dmg:bolt} Nature damage, halved if they've braced since. It jumps to 1 more person for {pct:next} of it."),
             ("And Then the Thunder", "From 66% health there's thunder a turn after every bolt: {dmg:roll} damage to the whole row that it hit, halved if they're braced."),
             ("Loose Change", "From 66% health, every 6 turns {v:balls} Balls of Lightning drop out of him, with {hp:ball} health each. They hit 1 person each a turn for {dmg:jump} Nature damage."),
             ("Nobody in the Armor", "Below 33% health it hits the 2 people who've hurt him the most."))
    HEARD = "\"Nobody's got to stand in front of anybody,\" you tell him. \"There's cake either way.\" You hold out Sigga's pins, all nine of them. The storm goes very quiet. \"*Nine?*\" says Hrodgar. \"She stood under *nine?*\" There's a flash, and it's a small one, and it's laughing. The armor sits down, a bit at a time."

    def begin(self):
        self.done, self.last, self.roll = {}, self.boss.current_health, None

    def tick(self, actor):
        super().tick(actor)
        lost, self.last = max(0, self.last - self.boss.current_health), self.boss.current_health
        if lost and actor in self.people():
            self.done[actor] = self.done.get(actor, 0) + lost
        top = max((a for a in self.done if a.is_alive()), key=self.done.get, default=None)
        if top is not None and self.boss.is_alive():
            warn(self.engine, "et_bolt", f"The lightning's looking at {top.name}", None, top, quiet=True)

    def sig(self):
        if self.roll:
            row, self.roll = self.roll, None
            for a in [a for a in self.people() if _row(a) == row]:
                self.strike(a, self.ROLL)
            self.say_next("roll", f"And Then the Thunder comes, all along the {row} row.", "There's the thunder.")
        first = sorted((a for a in self.done if a.is_alive()), key=self.done.get, reverse=True)[:2 if self.phase >= 3 else 1]
        for t in first:
            self.strike(t, self.BOLT, "nature")
            near = [a for a in self.people() if a not in first]
            if near:
                self.strike(random.choice(near), self.BOLT * self.NEXT, "nature")
            self.say_next("bolt", f"It comes down on {t.name}.", f"{t.name} lights up like a window.", f"Straight down {t.name}'s sword.")
        if first and self.phase >= 2:
            self.roll = _row(first[0])
        self.done = {}
        if self.phase >= 2:
            for _m in self.adds("ball"):
                t = self.pick(self.people())
                if t is not None:
                    self.strike(t, self.JUMP, "nature")
            if self.every(6, 0) and len(self.adds("ball")) < 4:
                self.summon("Ball of Lightning", self.BALLS, role="ball", hp=self.BALL, damage=0.0, row="back")
        return False

    def end(self, victory):
        unwarn(self.engine, "et_bolt")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("ball")
        top = max((a for a in self.done if a.is_alive()), key=self.done.get, default=None)
        if top is not None and self.done[top] > self.boss.max_health * 0.03:
            out["defend"].append(top)


# ====================================================================== 8. Thorkel, the Winter King
@boss("Thorkel, the Winter King")
class Thorkel(King):
    """He goes as slowly as the slowest. The slowest stopped a very long time ago."""
    OPEN = "There's snow, and there are footprints, and they go round in a ring. He's walking at the back of nobody at all, with a sword as long as a boat over his shoulder. \"Close up!\" says Thorkel. \"Close up at the back, there! We're not leaving *anybody!*\""
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("He stops, and he counts you. He counts you again. \"There's one short,\" says Thorkel. The wind gets up.", "\"I can't hear them,\" says Thorkel. He's got a hand behind his ear, and the hand's gone white. \"I can't hear them behind me any more.\"")
    SCENES = {1: "et_snow", 2: "et_snow_blow", 3: "et_snow_white"}
    MECHS = [M("blow", "Sword as Long as a Boat", every=4, first=2, at="tank", turns=2, power=1.35, school="frost", answer="defensive cooldown")]
    BEHIND, LEFT, COLD, STIFF, ICE, SOLID, GUST = 0.45, 0.4, 7, 5, 0.03, 0.05, 0.13
    NORMAL = {"behind": BEHIND, "left": LEFT, "cold": COLD, "stiff": STIFF, "ice": ICE, "solid": SOLID, "gust": GUST}
    ATLAS = (("Left Behind", "If anybody's below {pct:left} health on his turn then everyone takes {dmg:behind} Frost damage, no more than every other turn. He won't have it. Nobody's to fall back."),
             ("It Gets In Your Boots", "Everyone's {v:cold}% slower for each turn that they don't brace. At {v:stiff} turns they stop, and there's a Block of Old Ice round them with {hp:ice} health, and they take {dmg:solid} damage a turn in it."),
             ("A Wind With Teeth", "From 66% health everyone takes {dmg:gust} Frost damage a turn."),
             ("One Short", "Below 33% health it's twice as quick to get in your boots."))
    HEARD = "You've got a coal in a cup. It's come all the way from Nordglim, and it's still lit. \"They got turned round,\" you tell him. \"They're on their way now. They're only slow.\" Thorkel takes it in both hands. There's water running out of his beard. \"I'll wait, then,\" says the king, and he sits down in the snow."

    def begin(self):
        self.cold, self.ice, self.waited = {}, {}, -9

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.ice if not m.is_alive()]:
            who = self.ice.pop(m)
            self._strip(who, "et_ice")
            self.cold[who] = 0

    def sig(self):
        low = self.low()
        if low is not None and low.current_health < low.health * self.LEFT and self.turns - self.waited >= 2:          # he gives you a turn to pick them up
            self.waited = self.turns
            self.hit_all(self.BEHIND, "frost")
            self.say_next("left", f"\"*Wait!*\" roars Thorkel. {low.name}'s being Left Behind.", f"He's stopped the whole column for {low.name}.", f"\"Pick {low.name} up!\"")
        if self.phase >= 2:
            self.hit_all(self.GUST, "frost")
        for a in self.people():
            if a in self.ice.values():
                self.strike(a, self.SOLID, "frost")
                continue
            self.cold[a] = 0 if braced(a) else self.cold.get(a, 0) + (2 if self.phase >= 3 else 1)
            self._strip(a, "et_cold")
            if self.cold[a] >= self.STIFF and len(self.ice) < 2:
                made = self.summon("Block of Old Ice", 1, role="ice", hp=self.ICE, damage=0.0, row="front")
                if made:
                    self.ice[made[0]] = a
                    self.effect_on(a, "et_ice", "Stopped", 99, is_stun=True)
                    self.say_next("ice", f"{a.name}'s stopped. Get them out of there!", f"That's {a.name} gone solid.")
            elif self.cold[a]:
                self.effect_on(a, "et_cold", f"Cold Feet x{self.cold[a]}", 99, stat_mods={"haste": -self.COLD * self.cold[a]})
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.ice if m.is_alive()]
        low = self.low()
        if low is not None and low.current_health < low.health * (self.LEFT + 0.15):
            out.setdefault("mend", []).append(low)
        near = self.STIFF - (2 if self.phase >= 3 else 1)
        out["defend"] += sorted((a for a in self.people() if self.cold.get(a, 0) >= near and a not in self.ice.values()), key=lambda a: -self.cold.get(a, 0))[:2]


# ====================================================================== 9. Haldan Emberhand
@boss("Haldan Emberhand")
class HaldanOld(King):
    """He said that he'd be the one to break it. They've put four hundred links round it since, and he can't get at his."""
    OPEN = "It's hot, and it's red, and somebody's hammering. He's got the end of a chain across the anvil, and he hits it, and it doesn't break, and he hits it. He looks round. You've met him, once, in a dream, and he was twenty-six. \"Hold this,\" says Haldan."
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"It's got to be hotter,\" says Haldan. He opens the damper with his foot, and he doesn't look to see where the fire goes.", "He's stopped aiming at you. He's hitting the chain with everything that he's got, and you just happen to be on both sides of it.")
    SCENES = {1: "et_forge", 2: "et_forge_hot", 3: "et_forge_white"}
    MECHS = [M("stack", "Struck While It's Hot", every=2, first=1, at="tank", cap=5, power=0.03, school="fire", dispel="magic")]
    HAMMER, CRACKS, CRACK, LINK, SHARE, HEAT, SPARK = 0.9, 5, 0.06, 0.028, 0.14, 0.12, 0.28
    NORMAL = {"hammer": HAMMER, "cracks": CRACKS, "crack": CRACK, "link": LINK, "share": SHARE, "heat": HEAT, "spark": SPARK}
    ATLAS = (("Hold This", "Every 3 turns he brings the hammer down on whoever's holding the chain, for {dmg:hammer} Fire damage, halved if they're braced. Live through it and the chain's cracked. At {v:cracks} cracks a link breaks, and it takes {pct:crack} of his health with it."),
             ("Shackled Together", "Every 6 turns he puts a New Link on 2 people. They take {dmg:share} damage a turn each, until it's broken, with {hp:link} health."),
             ("Doesn't Look Where It Goes", "From 60% health it's {dmg:heat} Fire damage a turn to the row that he opened the damper on. He kicks it over every 3 turns."),
             ("Both Sides of It", "Below 25% health the hammer comes every 2 turns, and everyone's hit by the sparks for {dmg:spark}."))
    HEARD = "\"You left a way in,\" you tell him. \"It's as big as a thumbnail. They've found it. They're taking the others off, from the outside.\" Haldan stops with the hammer over his head. \"If you'll let me,\" he says. You take it off him. It's very heavy. He's got small, burned, clever hands, and he doesn't know what to do with them."

    def begin(self):
        self.cracks, self.pair, self.link, self.side = 0, (), None, "front"
        self._show()

    def _show(self):
        self.track("Cracks in the link", [str(i) for i in range(1, self.CRACKS + 1)], at=self.cracks - 1)

    def tick(self, actor):
        super().tick(actor)
        if self.link is not None and not self.link.is_alive():
            self._loose()

    def _loose(self):
        for a in self.pair:
            self._strip(a, "et_pair")
        self.pair, self.link = (), None

    def sig(self):
        due = self.tele_due("hold") if self.telegraphed("hold") else None
        if due:
            t = due["target"] if isinstance(due, dict) else getattr(due, "target", None)
            t = t if t is not None and t.is_alive() else self.holder
            if t is not None and t.is_alive():
                self.strike(t, self.HAMMER, "fire")
                if t.is_alive():
                    self.cracks += 1
                    self.say_next("crack", f"{t.name}'s still standing, and there's a crack in the link.", "There's another crack in it.", "It's going!")
            if self.phase >= 3:
                self.hit_all(self.SPARK, "fire")
            if self.cracks >= self.CRACKS:
                self.cracks = 0
                self.boss.current_health = max(1, self.boss.current_health - int(self.boss.max_health * self.CRACK))
                self.say_next("broke", "It *breaks!* Haldan sits down as if somebody'd cut his strings. Then he sees that there's another one round it, and he gets up.", "That's another one off! He doesn't even stop to look.")
            self._show()
        elif self.every(2 if self.phase >= 3 else 3, 1):
            self.holder = self.pick(self.others(healer=True)) if self.phase < 3 else self.pick(self.people())
            if self.holder is not None:
                self.telegraph("hold", self.holder, 2, f"\"Hold This\": {self.holder.name}'s got the chain, and they've got to brace")
        for a in self.pair:
            if a.is_alive():
                self.strike(a, self.SHARE, "fire")
        if self.every(6, 2) and self.link is None:
            two = random.sample(self.people(), min(2, len(self.people())))
            made = self.summon("New Link", 1, role="link", hp=self.LINK, damage=0.0, row="front") if len(two) == 2 else []
            if made:
                self.link, self.pair = made[0], tuple(two)
                for a in two:
                    self.effect_on(a, "et_pair", "Shackled Together", 99)
                self.say_next("pair", f"There's a New Link, and it's got {two[0].name} on the one side of it, and {two[1].name} on the other.", f"{two[0].name} and {two[1].name}, this time.")
        if self.phase >= 2:
            if self.turns % 3 == 0:
                self.side = "back" if self.side == "front" else "front"
                self.say_next("damper", f"He kicks the damper over, and it's the {self.side} row's turn.", "Over it goes.")
            for a in [a for a in self.people() if _row(a) == self.side]:
                self.strike(a, self.HEAT, "fire")
        return False

    holder = None

    def hint(self, out):
        super().hint(out)
        if self.link is not None:
            out["focus"].append(self.link)
        if self.holder is not None and self.telegraphed("hold"):
            out["defend"].append(self.holder)


# ====================================================================== 10. Aurvald, Light of Lysby
@boss("Aurvald, Light of Lysby")
class AurvaldOld(King):
    """A light in every window, and he'll answer for it. He's never been able to find the switch."""
    OPEN = "It's so bright that you've got to feel your way in along the wall. There's a red coat in the middle of it, with a lamp on every button, and there isn't a face, there's only the light. \"Is that somebody?\" says Aurvald. \"Has somebody *come?* I'll put another one on.\""
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("\"You can't see,\" says Aurvald. He's got that the wrong way round. He lights the ones on the ceiling.", "\"I can't make them stop,\" he says. Every one of the lamps on him has started to scream, very high up, like a kettle.")
    SCENES = {1: "et_lamps", 2: "et_lamps_bright", 3: "et_lamps_white"}
    MECHS = [M("blow", "Lamp on a Long Chain", every=4, first=2, at="tank", turns=2, power=1.2, school="holy", answer="defensive cooldown"), M("cast", "Look Straight at It", every=6, first=4, effect="aoe", power=0.42, school="holy", window=2)]
    GLARE, LAMP, DIM, DARK, TWICE, TOP = 0.05, 0.022, 2, 0.5, 40, 8
    NORMAL = {"glare": GLARE, "lamp": LAMP, "dim": DIM, "dark": DARK, "twice": TWICE, "top": TOP}
    ATLAS = (("One in Every Window", "It gets brighter every turn. Everyone takes {dmg:glare} Holy damage a turn for every step that it's at past 2. Every 3 turns he lights another Lamp of Lysby, with {hp:lamp} health, and it's a step brighter for each that's up."),
             ("Turn It Down", "Put a lamp out, and it's {v:dim} steps darker."),
             ("What the Light Kept Off", "At 0 it's dark, and there's something in it: 1 person takes {dmg:dark} Shadow damage, and he's frightened, and deals {v:twice}% more until it's light again."),
             ("Like a Kettle", "Below 33% health it gets brighter twice as fast."))
    HEARD = "\"She says that she was very good to say so,\" you tell him, \"and that it *was* too bright. You can turn it down.\" \"Is she asleep?\" says Aurvald. Everybody is. He goes round the lamps, one at a time, with two fingers. He leaves one on. \"I'll stay up,\" he says, very quietly, \"just in case.\""

    def begin(self):
        self.step, self.lamps = 3, []
        self._light()
        self._show()

    def _light(self):
        if len([m for m in self.lamps if m.is_alive()]) < 4:
            self.lamps += self.summon("Lamp of Lysby", 1, role="lamp", hp=self.LAMP, damage=0.0, row="back")

    def _show(self):
        self.track("The light", ["dark"] + [str(i) for i in range(1, self.TOP + 1)], at=self.step, bad=(0, *range(5, self.TOP + 1)))

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.lamps if not m.is_alive()]:
            self.lamps.remove(m)
            self.step = max(0, self.step - self.DIM)
            self.say_next("dim", "That's one of them out, and you can see your hands.", "Another one's out.", "Easier on the eyes, that.")
            self._show()

    def sig(self):
        self._strip(self.boss, "et_dark")
        if self.step <= 0:
            t = self.pick(self.people())
            if t is not None:
                self.strike(t, self.DARK, "shadow")
            self.effect_on(self.boss, "et_dark", "Frightened", 3, kind="buff", stat_mods={"damage_dealt_pct": self.TWICE})
            self.say_next("dark", "It's gone dark. There's something in here with you, and it was only waiting. \"*No!*\" says Aurvald.", "Too dark! There it is again.")
        elif self.step > 2:
            self.hit_all(self.GLARE * (self.step - 2), "holy")
        up = len([m for m in self.lamps if m.is_alive()])
        self.step = min(self.TOP, self.step + (2 if self.phase >= 3 else 1) + (up >= 3))
        if self.every(2 if self.phase >= 2 else 3, 1):
            self._light()
        self._show()
        return False

    def hint(self, out):
        super().hint(out)
        if self.step >= 4:
            out["focus"] += [m for m in self.lamps if m.is_alive()][:1]
        else:
            out["leave"] = out.get("leave", []) + [m for m in self.lamps if m.is_alive()]
        if self.casting():
            out["interrupt"].append(self.boss)


# ====================================================================== 11. Vardulf Chainbearer
@boss("Vardulf Chainbearer")
class Vardulf(King):
    """He took the first link, and he said in front of everybody that he'd not let go of it."""
    OPEN = "There's a chain through the wall. It's as thick as a house, and it goes straight down through the floor of the sky, and it's tight. He's on the end of it. He's got his feet against the wall, and he's been leaning back for eight hundred years. He's only got the one hand to spare, and he makes a fist."
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("There's a jerk on the chain, a long way down. He's pulled a yard nearer to the wall, and he shouts, and he hauls it back, and he hauls you with it.", "His feet are going. He gets the chain round his neck, and round his chest, and he *leans.*")
    SCENES = {1: "et_chain", 2: "et_chain_red", 3: "et_chain_sky"}
    MECHS = [M("blow", "The Hand That He Can Spare", every=3, first=2, at="tank", turns=2, power=1.15, answer="defensive cooldown")]
    GRIP, SQUEEZE, HAUL, ROUND, HANG, LEAN, SONG = 0.03, 0.1, 0.36, 5, 4, 0.2, 0.06
    NORMAL = {"grip": GRIP, "squeeze": SQUEEZE, "haul": HAUL, "round": ROUND, "hang": HANG, "lean": LEAN, "song": SONG}
    ATLAS = (("Not Letting Go", "Every 5 turns a Chain Hand gets hold of 1 person, with {hp:grip} health. They can't act, and they take {dmg:squeeze} damage a turn, until it's broken. From 65% health it's 2 people."),
             ("All Together, Heave", "Every 6 turns he pulls the whole back row into the front for 2 turns, and everyone takes {dmg:haul} damage, halved if they're braced."),
             ("Another Turn Round His Arm", "Each turn he deals {v:round}% more damage. An interrupt or a stun makes him lose his grip, and he starts from nothing."),
             ("Somebody Will Have to Tell Him", "He can't fall while he's still holding on. At the end he hangs on for {v:hang} turns, and everyone takes {dmg:lean} damage a turn, and it's {dmg:song} less for every person who's healed or braced since his last one."))
    HEARD = "Somebody starts it. It's the tenth verse, the one that he scratched on a stone where nobody'd see. Then you've all got it. *You can let go. You did what you said. You can let go now.* \"Is it done?\" says Vardulf. He opens his hand. It takes him a very long time, a finger at a time, and he looks at it as though it were somebody else's."

    def begin(self):
        self.turn, self.held, self.hanging, self.sang = 0, {}, None, set()

    def monster_turn(self, monster):
        if monster is self.boss and any(getattr(e, "is_stun", False) for e in getattr(self.boss, "active_effects", None) or []):
            self.turn = 0
        return super().monster_turn(monster)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and actor in self.allies():
            kind = str(getattr(ability, "effect_type", ""))
            if "heal" in kind:
                self.sang.update(t for t in (target if isinstance(target, (list, tuple)) else [target]) if t in self.allies())
            from combat.encounters.base import is_interrupt
            if _at(self.boss, target) and is_interrupt(ability) and self.turn:
                self.turn = 0
                self._wound()
                self.say_next("slip", "He loses his grip, and he's got to start again from the wrist.", "It slips!")

    def _wound(self):
        self._strip(self.boss, "et_round")
        if self.turn:
            self.effect_on(self.boss, "et_round", f"Round His Arm x{self.turn}", 999, kind="buff", stat_mods={"damage_dealt_pct": self.ROUND * self.turn})

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.held if not m.is_alive()]:
            self._strip(self.held.pop(m), "et_grip")
        if self.hanging:
            self._hang()

    def _hang(self):
        """He's hanging on, and nothing gets him down any further: he'd lose his turn if he fell, and he'd be there all night."""
        self.boss.current_health, self.boss.is_defeated = max(2, self.boss.max_health // 50), False

    def not_over(self):
        if self.hanging is None:
            self.hanging = self.HANG
            self.effect_on(self.boss, "et_hang", "Hanging On", 99, kind="buff", stat_mods={"damage_taken_pct": -1.0})
            self.say("He's finished. He's got nothing left at all, and he hasn't let go. He's hanging off the end of it by the one arm. Somebody Will Have to Tell Him. Hold on until he hears you.")
        if self.hanging > 0:
            self._hang()
            return True
        return False

    def sig(self):
        if self.hanging is not None:
            sung = self.sang | {a for a in self.people() if braced(a)}
            self.hit_all(max(0.04, self.LEAN - self.SONG * len(sung & set(self.people()))), "physical")
            self.sang = set()
            self.hanging -= 1
            self.track("The tenth verse", ["the first line", "the second line", "the third line", "the last line"][:self.HANG], at=self.HANG - self.hanging - 1)
            if self.hanging <= 0:
                self.boss.current_health = 0
                self.boss.is_defeated = True
            else:
                self.say_next("sing", "Somebody's humming it. He turns his head.", "There are two of you now. \"What's that?\" says Vardulf.", "\"I know that,\" he says. \"That's mine.\"")
            return True
        self.sang = set()
        self.turn += 1
        self._wound()
        for m, a in list(self.held.items()):
            self.strike(a, self.SQUEEZE)
        if self.every(5, 1):
            for _ in range(2 if self.phase >= 2 else 1):
                t = self.pick([a for a in self.others() if a not in self.held.values()])
                made = self.summon("Chain Hand", 1, role="hand", hp=self.GRIP, damage=0.0, row="front") if t is not None else []
                if made:
                    self.held[made[0]] = t
                    self.effect_on(t, "et_grip", "Not Letting Go", 99, is_stun=True)
                    self.say_next("grip", f"A bit of the chain's got a hand on it, and it's got {t.name}.", f"It's got hold of {t.name}.")
        if self.tele_due("haul") if self.telegraphed("haul") else None:
            for a in [a for a in self.people() if _row(a) == "back"]:
                swap(self, a, 2, "Hauled")
            self.hit_all(self.HAUL, "physical", braced_halves=True)
            self.say_next("haul", "\"*Heave!*\" says Vardulf, and everybody comes.", "Heave!")
            return True
        if self.every(6, 3):
            self.telegraph("haul", None, 2, "All Together, Heave: everybody brace")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += list(self.held)
        if self.turn >= 4:
            out["interrupt"].append(self.boss)
        if self.hanging is not None:
            out["defend"] += self.people()


# ====================================================================== 12. Nobody's King
@boss("Nobody's King")
class Nobody(King):
    """He'd nothing to bring. He'll hold whatever anybody else lets go of, and they've all just let go."""
    OPEN = "The rest of them have put it down, and somebody's got to have it. There's a coat with all of the stars in it, and a crown with nothing under it, and two hands. There's an anchor in one of them, and it's still wet. \"I've got it,\" says Nobody's King. \"It's all right. *I've* got it.\""
    PHASES = (0.75, 0.5, 0.25)
    PHASE_LINES = ("He puts the anchor down, very gently, and there's a lamp on the floor, and he picks that up. \"I'll have that,\" he says.", "He's dropped the lamp. He's on his knees, feeling about for it, and what he finds is the hammer. \"I've got it.\"",
                   "There's nothing else on the floor. He feels for it. There's nothing left to hold, and he doesn't know who he is without it. He comes at you with his hands.")
    SCENES = {1: "et_last", 2: "et_last_lamp", 3: "et_last_forge", 4: "et_last_dark"}
    MECHS = [M("stack", "Take This for Me", every=3, first=2, at="tank", cap=6, power=0.03, school="shadow", dispel="curse")]
    ANCHOR, DRAG, LAMP, OUT, HAMMER, SPLASH, BARE, TAKES, HOLDS = 0.5, 2, 0.08, 0.06, 1.35, 0.35, 0.2, 2, 6
    NORMAL = {"anchor": ANCHOR, "lamp": LAMP, "out": OUT, "hammer": HAMMER, "splash": SPLASH, "bare": BARE, "holds": HOLDS}
    ATLAS = (("Sigvat's Anchor", "Down to 75% health he throws it at a row every 3 turns, for {dmg:anchor} Frost damage, halved if they're braced, and it drags 1 of them into the other one."),
             ("Aurvald's Lamp", "From 75% health it burns everyone for {dmg:lamp} Holy damage a turn, and more every turn. Do {hp:out} damage to him in a turn and it goes out, and he has to light it again."),
             ("Haldan's Hammer", "From 50% health he brings it down on whoever's got the most health left, for {dmg:hammer} Fire damage, halved if they're braced, and {dmg:splash} to everybody next to them. He says who."),
             ("Whatever You Let Go Of", "All the way through, whenever a good thing wears off one of you, he's got it: {v:holds}% more damage for 3 turns, up to 5 times."),
             ("Nothing Left to Hold", "Below 25% health he hits 2 people every turn for {dmg:bare} Shadow damage, and he's 25% quicker."))
    HEARD = "\"Whatever anybody else lets go of,\" you say to him. \"They've let go. You can as well.\" The hands turn over, and they're empty. \"Then who's got it?\" says Nobody's King. You don't know what to say. Somebody puts a hand in his. After a moment, it holds on."

    def begin(self):
        self.burn, self.got, self.buffs, self.aim = 0, [], {}, None
        self._count()

    def _count(self):
        """How many good things each of you has got on, so that he can tell when one goes."""
        now = {}
        for a in self.people():
            now[a] = {e.effect_id for e in getattr(a, "active_effects", None) or [] if getattr(getattr(e, "effect_type", None), "value", "") == "buff" and getattr(e, "duration", 99) < 50}
        gone = sum(1 for a, s in self.buffs.items() if a in now and s - now[a])
        self.buffs = now
        return gone

    def tick(self, actor):
        super().tick(actor)
        if not self.boss.is_alive():
            return
        gone = self._count()
        if gone and len(self.got) < 5:
            self.got += [3] * min(gone, 5 - len(self.got))
            self._hold()
            self.say_next("got", "\"I've got it,\" he says, and he has.", "Somebody let go of something. It never reached the floor.")

    def _hold(self):
        self._strip(self.boss, "et_got")
        if self.got:
            self.effect_on(self.boss, "et_got", f"I've Got It x{len(self.got)}", 99, kind="buff", stat_mods={"damage_dealt_pct": self.HOLDS * len(self.got)})

    def on_phase(self, phase):
        self.burn = 0
        self.lost_since("lamp")
        if phase == 4:
            self.effect_on(self.boss, "et_bare", "Nothing Left to Hold", 999, kind="buff", stat_mods={"haste": 25})
        unwarn(self.engine, "et_aim")

    def sig(self):
        self.got = [n - 1 for n in self.got if n > 1]
        self._hold()
        if self.phase == 1:
            if self.tele_due("anchor") if self.telegraphed("anchor") else None:
                there = [a for a in self.people() if _row(a) == self.way]
                for a in there:
                    self.strike(a, self.ANCHOR, "frost")
                if there:
                    swap(self, random.choice(there), self.DRAG, "Dragged")
                self.say_next("anchor", f"Sigvat's Anchor goes through the {self.way} row, and it brings somebody back with it.", "There it goes again.")
                return True
            if self.every(3, 1):
                self.way = random.choice(("front", "back"))
                self.telegraph("anchor", None, 2, f"Sigvat's Anchor: the {self.way} row braces")
        elif self.phase == 2:
            if self.lost_since("lamp") >= self.boss.max_health * self.OUT:
                self.burn = 0
                self.say_next("out", "It's gone out! \"Sorry,\" he says. \"Sorry. I've got it.\" He's looking for a match.", "Out it goes again.")
            else:
                self.burn += 1
                self.hit_all(self.LAMP * self.burn, "holy")
        elif self.phase == 3:
            if self.aim is not None and self.aim.is_alive():
                self.strike(self.aim, self.HAMMER, "fire")
                for a in [a for a in self.people() if a is not self.aim and _row(a) == _row(self.aim)]:
                    self.strike(a, self.SPLASH, "fire")
                self.aim = None
                unwarn(self.engine, "et_aim")
                return True
            self.aim = max(self.people(), key=lambda a: a.current_health, default=None)
            if self.aim is not None:
                warn(self.engine, "et_aim", f"Haldan's Hammer is coming down on {self.aim.name}: brace", 1, self.aim)
        else:
            for a in random.sample(self.people(), min(2, len(self.people()))):
                self.strike(a, self.BARE, "shadow")
        return False

    def end(self, victory):
        unwarn(self.engine, "et_aim")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.aim is not None:
            out["defend"].append(self.aim)


# ====================================================================== 13. The Oath of Eighteen
@boss("The Oath of Eighteen")
class Oath(King):
    """Eighteen people said it at the same time, and they meant it, and it got up."""
    OPEN = "The kings have let go. You can hear them behind you, sitting down. But they said it out loud, all of them together, in front of everybody, and it doesn't need them now. It gets up off the floor of the crown. It's made of what they promised, and it's got the end of the chain in its hand. **\"WE SAID,\"** it says, in eighteen voices."
    PHASES = (0.7, 0.35)
    PHASE_LINES = ("**\"ALL OF US,\"** says the Oath, and it puts the chain round everybody in the room.", "There's a crack in it, all the way down, and there's light coming out. One of the voices has stopped. You can hear somebody behind you, quite quietly, saying, \"I'd like to take mine back.\"")
    SCENES = {1: "et_oath", 2: "et_oath_chain", 3: "et_oath_breaking"}
    MECHS = [M("blow", "What Was Sworn", every=4, first=2, at="tank", turns=2, power=1.35, school="arcane", answer="defensive cooldown"), M("cast", "All Eighteen at Once", phase=1, every=7, first=4, effect="aoe", power=0.5, school="arcane", window=2)]
    FACET, EDGE, GLASS, BOUND, EVEN, SNAP, VOICE, BLAST, OUT, STAND = 0.03, 0.12, 0.3, 0.1, 0.35, 0.55, 4, 0.2, 0.4, 0.3
    NORMAL = {"facet": FACET, "edge": EDGE, "glass": GLASS, "bound": BOUND, "even": EVEN, "snap": SNAP, "voice": VOICE, "blast": BLAST, "out": OUT, "stand": STAND}
    ATLAS = (("Three Faces of It", "Down to 70% health, every 6 turns it puts up 3 Facets, with {hp:facet} health each. Each one throws light at 1 person a turn, for {dmg:edge} Arcane damage, and it takes {pct:glass} less damage while any of them's up."),
             ("We All Hold It", "From 70% health you're all on the one chain. Everyone takes {dmg:bound} damage a turn. Every 5 turns it pulls tight, and if anybody's got {pct:even} less of their health than somebody else, then it snaps: {dmg:snap} damage to everyone. Keep each "
                                "other level."),
             ("I'd Like Mine Back", "Below 35% health one of the eighteen takes his promise back every turn. Everyone takes {dmg:blast} Arcane damage as it goes, and the party deals {v:voice}% more damage for each one."),
             ("Pull Together", "Below 35% health, every 4 turns it hauls on the chain with all that it's got left: {dmg:out} damage to everyone, and {pct:stand} less of it for each person who's braced."))
    HEARD = ("The last voice goes. It's Vardulf's. There isn't anything holding the chain, up here, and it runs out over the edge of the crown with a noise like the end of the world, and it stops. It's still on her. That's iron, and it'll take years. But nobody's *pulling.* A very long way down, and to the south, something "
             "as big as a country breathes out.\n\nThey fall. They're old, and there's nothing under them. And Dypnatt's got the net there. It took them all night. You can hear the ring-master, counting them in: \"That's fifteen. That's sixteen. Come *on,* your Majesty, let go. We've got you.\"")

    def begin(self):
        self.voices, self.gone = 18, 0
        self._show()

    def _show(self):
        if self.phase >= 3:
            self.track("Voices left", [str(self.voices)], at=0)

    def on_phase(self, phase):
        self.clear_adds_of("facet")
        self._strip(self.boss, "et_faces")
        if phase == 2:
            for a in self.people():
                self.effect_on(a, "et_chain", "On the Chain", 999)
        else:
            for a in self.people():
                self._strip(a, "et_chain")
            self.boss._looks_like = "The Oath, Breaking"
        self._show()

    def tick(self, actor):
        super().tick(actor)
        if self.effect(self.boss, "et_faces") and not [m for m in self.adds("facet") if m.is_alive()]:
            self._strip(self.boss, "et_faces")
            self.say_next("faces", "The last of the faces goes, and the light goes out of it, and you can see right in.", "That's all three of them down again.")

    def _spread(self):
        share = [a.current_health / max(1, a.health) for a in self.people()]
        return max(share) - min(share) if share else 0

    def sig(self):
        if self.phase == 1:
            for _m in [m for m in self.adds("facet") if m.is_alive()]:
                t = self.pick(self.people())
                if t is not None:
                    self.strike(t, self.EDGE, "arcane")
            if self.every(6, 1) and not self.adds("facet"):
                self.summon("Facet of the Oath", 3, role="facet", hp=self.FACET, damage=0.0, row="front")
                self.effect_on(self.boss, "et_faces", "Three Faces", 999, kind="buff", stat_mods={"damage_taken_pct": -self.GLASS})
                self.say_next("three", "It turns, and there are Three Faces of It, and they've each got a different king's eyes.", "Three more of them.")
        elif self.phase == 2:
            self.hit_all(self.BOUND, "physical")
            if self.tele_due("even") if self.telegraphed("even") else None:
                if self._spread() >= self.EVEN:
                    self.hit_all(self.SNAP, "physical")
                    self.say_next("snap", "It pulls tight, and one end's a good deal lower than the other, and it *snaps* back.", "It isn't level! Down you all go.")
                else:
                    self.say_next("held", "It pulls tight, and it holds. You've all got it. It's nearly light, between the lot of you.", "It holds again.")
            elif self.every(5, 2):
                self.telegraph("even", None, 2, "We All Hold It: get everybody's health level")
        else:
            if self.voices > 1:
                self.voices -= 1
                self.gone += 1
                self.hit_all(self.BLAST, "arcane", braced_halves=True)
                for a in self.people():
                    self._strip(a, "et_mine")
                    self.effect_on(a, "et_mine", f"{self.gone} of Them With You", 99, kind="buff", stat_mods={"damage_dealt_pct": self.VOICE * self.gone})
                self.say_next("back", "\"If anybody calls out, then I'll have heard them,\" says Solmund, with his hands. \"I heard her. I'd like mine back.\"", "\"I counted wrong,\" says Gudrod. \"I'd like mine back, please.\"",
                              "\"If I'm frightened, I'll say so,\" says Arnkel. \"I'm frightened. I'm coming anyway.\"", "\"I'll stand on the other side,\" says Bjornar, and he walks round, and he stands with you.",
                              "\"I never looked to see who was on the end of it,\" says Gunnbjorn. \"Give me it back.\"", "\"If you fall,\" says Steinolf, to all of the others, \"I'll catch you.\"", "\"And mine,\" says somebody. \"And mine.\"", "\"Mine as well.\"")
            if self.tele_due("pull") if self.telegraphed("pull") else None:
                n = sum(1 for a in self.people() if braced(a))
                self.hit_all(self.OUT * max(0.1, 1 - self.STAND * n), "physical")
                self.say_next("pull", f"It hauls, and there are {n} of you with your heels in." if n else "It hauls, and there's nobody holding, and you all go down.", "It hauls again. There isn't so much of it now.")
            elif self.every(4, 1):
                self.telegraph("pull", None, 2, "Pull Together: brace, as many of you as can")
            self._show()
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.adds("facet") if m.is_alive()]
        if self.phase == 2 and self.people():
            low = self.low()
            if self._spread() >= 0.2:
                out.setdefault("mend", []).append(low)
        if self.phase >= 3 and self.telegraphed("pull"):
            out["defend"] += self.people()
        if self.casting():
            out["interrupt"].append(self.boss)


# ====================================================================== the trash
class Courtier(HvalTrash):
    """They've kept the place going for eight hundred years, with nobody to tell them that they could stop."""
    RAID = RAID


# ---------------------------------------------------------------------- the front door: it all takes more than one of you
@boss("Footman of the Eighteen")
class Footman(Courtier):
    """He's one of a pair. Put down the other one, and he's got the whole tray to carry, and he's furious."""
    HELLO = ("\"You're not on the list,\" says the footman. He hasn't got a list.", "\"Coats,\" says the footman, and he holds out an arm, and there's a sword at the end of it.")
    MECHS = [M("row", "Silver Tray, Swung", every=4, first=2, turns=2, power=0.24)]

    def lost(self, other):
        if other.name == self.boss.name:
            self.grow("et_tray", "Doing It All Himself", 30)
            self.say("\"Oh, *lovely,*\" says the footman. \"I'll do it all myself, then, shall I?\"")


@boss("Marble Courtier")
class MarbleCourtier(Courtier):
    """A small one of Vemund's: it's got plates on, and it takes several of you to get them off."""
    HELLO = ("There's a statue of a lady with a fan. She shuts it.",)

    def start(self):
        super().start()
        self.plates = 4
        self._skin()

    def _skin(self):
        self._strip(self.boss, "et_skin")
        if self.plates:
            self.effect_on(self.boss, "et_skin", f"Marble x{self.plates}", 99, kind="buff", stat_mods={"damage_taken_pct": -0.12 * self.plates})

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and self.plates and actor in self.allies() and _at(self.boss, target):
            self.plates -= 1
            self._skin()


@boss("Tapestry Lion")
class TapestryLion(Courtier):
    """It comes down off the wall, and it goes for whoever's got the least on."""
    HELLO = ("There's a lion on the wall, done in wool, with a man in its mouth. It puts the man down.",)

    def boss_turn(self):
        if self.every(4, 1):
            t = min(self.others(healer=True) if hasattr(self, "others") else self.allies(), key=lambda a: a.current_health, default=None)
            if t is not None:
                self.hit(t, self.set_damage(0.2) // (2 if braced(t) else 1))
                self.effect_on(t, "et_wool", "Snagged", 3, stat_mods={"haste": -15})
                self.say(f"The lion goes straight over the top of everybody and lands on {t.name}.")
                return True
        return super().boss_turn()


@boss("Lady of the Long Wait")
class LadyInWaiting(Courtier):
    """She's been waiting. She mends the others while she does it."""
    HELLO = ("\"They won't be long,\" says the lady-in-waiting. She's got a needle in her hand, and she's been sewing the same cuff since before your country had a name.",)
    MECHS = [M("cast", "Just a Stitch", every=4, first=2, effect="heal", power=0.14, window=2)]

    def last_words(self):
        for e in self.engine.living_enemies():
            self.grow("et_unstitched", "Coming Apart", -12, on=e)
        self.say("Every thread that she's ever put in comes undone.")


@boss("Halberdier of the Long Hall")
class Halberdier(Courtier):
    """He bars the way. While he's standing, nobody can get at the ones behind him."""
    ELITE = True
    HELLO = ("\"Halt,\" says the halberdier. \"Who goes there?\" He's never once been told.",)
    MECHS = [M("blow", "Halberd Comes Down", every=4, first=2, at="tank", turns=2, power=0.5)]

    def tick(self, actor):
        super().tick(actor)
        for e in self.kin():
            if e.is_alive() and self.boss.is_alive() and not self.effect(e, "et_barred"):
                self.effect_on(e, "et_barred", "Behind the Halberd", 99, kind="buff", stat_mods={"damage_taken_pct": -0.35})

    def last_words(self):
        for e in self.engine.living_enemies():
            self._strip(e, "et_barred")


# ---------------------------------------------------------------------- the Low Thrones: water, and mud, and straw
@boss("Drowned Harbormaster")
class Harbormaster(Courtier):
    """He's still got the bell. Each time he rings it there's more water on the floor."""
    HELLO = ("\"Name of vessel?\" says the harbormaster. There's a small crab in his hat.",)
    MECHS = [M("ramp", "Tide Table", per=8, cap=5), M("blow", "Bell Off the Quay", every=4, first=3, at="other", turns=2, power=0.3)]


@boss("Rain-Sodden Mourner")
class Mourner(Courtier):
    """A small one of Sverker's. She cries on somebody, and a heal passes it on."""
    HELLO = ("\"I never knew him,\" says the mourner, \"but he sounds so *nice.*\"",)

    def boss_turn(self):
        t = self.__dict__.get("on")
        if t is not None and t.is_alive() and self.effect(t, "et_sob"):
            self.hit(t, self.set_damage(0.06), "frost")
        elif self.every(3, 1):
            t = self.pick()
            if t is not None:
                self.on = t
                self.effect_on(t, "et_sob", "Set You Off", 6)
                self.say(f"She's crying, and now {t.name} is.")
                return True
        return super().boss_turn()

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        t = self.__dict__.get("on")
        if ok and t is not None and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")) and _at(t, target):
            self._strip(t, "et_sob")
            self.on = None


@boss("Bog Candle")
class BogCandle(Courtier):
    """Something small and bright that wants you to come this way. It goes off when it's hit, so do it last, or do it braced."""
    HELLO = ("There's a little light over there. It bobs. It's quite sure that you want to see something.",)

    def last_words(self):
        for a in self.allies():
            self.hit(a, self.set_damage(0.13) // (2 if braced(a) else 1), "fire")
        self.say("It goes *bang,* and it's a good deal bigger on the inside.")


@boss("Mire Ox")
class MireOx(Courtier):
    """It's got a king's garden growing on its back. It goes through a row, and whoever's in the row goes with it."""
    ELITE = True
    HELLO = ("The bank gets up. It's got horns, and there are primroses on it.",)

    def boss_turn(self):
        due = self.tele_due("ox") if self.telegraphed("ox") else None
        if due:
            there = [a for a in self.allies() if _row(a) == self.way]
            for a in there:
                self.hit(a, self.set_damage(0.26) // (2 if braced(a) else 1))
            if there:
                swap(self, random.choice(there), 2, "On Its Horns")
            self.say(f"The ox goes through the {self.way} row, and it comes out of the other side with somebody.")
            return True
        if self.every(4, 1):
            self.way = random.choice(("front", "back"))
            self.telegraph("ox", None, 2, f"Straight Through the Garden: the {self.way} row braces")
        return super().boss_turn()


@boss("Straw Reaper")
class StrawReaper(Courtier):
    """There's a scarecrow in every field in Sunnavang. This is the one that they're modeled on."""
    HELLO = ("\"Shoo,\" says the scarecrow.",)
    MECHS = [M("row", "Low, Along the Ground", every=4, first=1, turns=2, power=0.26)]

    def boss_turn(self):
        low = min(self.allies(), key=lambda a: a.current_health / max(1, a.health), default=None)
        if low is not None and low.current_health < low.health * 0.5 and self.every(2, 0):
            self.effect_on(low, "et_stubble", "Cut to Stubble", 3, kind="dot", potency=self.set_damage(0.04), school="physical", dispel="bleed")
        return super().boss_turn()


# ---------------------------------------------------------------------- the High Thrones: the wood, the storm and the snow
@boss("Huntress of the Red Wood")
class Huntress(Courtier):
    """A small one of Eirvind's. She picks somebody, and she doesn't pick anybody else until they're down."""
    HELLO = ("\"That one,\" says the huntress, and all of the birds stop.",)

    def boss_turn(self):
        t = self.__dict__.get("prey")
        if t is None or not t.is_alive():
            self.prey = t = self.pick()
            if t is not None:
                self.effect_on(t, "et_hers", "That One", 99)
                self.say(f"She's picked {t.name}.")
                return True
        if t is not None and self.every(2, 0):
            self.hit(t, self.set_damage(0.13) // (2 if braced(t) else 1))
        return super().boss_turn()

    def last_words(self):
        for a in self.allies():
            self._strip(a, "et_hers")


@boss("Stag of Four Seasons")
class SeasonStag(Courtier):
    """It's spring on the one side of it. It goes round the year as it fights: it heals, it burns, it bleeds you, it slows you."""
    HELLO = ("There's blossom on its left antler, and there's snow on its right.",)

    def boss_turn(self):
        self.year = (self.__dict__.get("year", -1) + 1) % 4
        t = self.pick()
        if self.year == 0:
            for e in [self.boss] + self.kin():
                e.current_health = min(e.max_health, e.current_health + int(e.max_health * 0.05))
        elif self.year == 1:
            self.grow("et_summer", "High Summer", 25, turns=2)
        elif t is not None and self.year == 2:
            self.effect_on(t, "et_fall", "Under the Leaves", 3, kind="dot", potency=self.set_damage(0.035), school="nature", dispel="disease")
        elif t is not None:
            self.effect_on(t, "et_deep", "Deep Winter", 3, stat_mods={"haste": -30}, dispel="magic")
        return super().boss_turn()


@boss("Stormcrown Lancer")
class StormLancer(Courtier):
    """Hit him hard, and it comes back up the sword."""
    ELITE = True
    HELLO = ("\"Stand clear of the king,\" says the lancer, and there's a blue spark going round and round his spurs.",)
    MECHS = [M("blow", "Lance With the Weather On", every=5, first=2, at="tank", turns=2, power=0.5, school="nature")]

    def tick(self, actor):
        lost, self.seen = self.__dict__.get("seen", self.boss.current_health) - self.boss.current_health, self.boss.current_health
        super().tick(actor)
        if actor in self.allies() and lost >= self.boss.max_health * 0.14 and self.boss.is_alive():
            self.hit(actor, self.set_damage(0.09), "nature")
            self.say_next("up", f"It goes straight back up {actor.name}'s arm.", f"There's a crack, and {actor.name}'s hair's standing on end.")


@boss("Straggler From the Ring")
class Straggler(Courtier):
    """He's been walking for six hundred years. He won't leave anybody behind, and if one of them's hurt then they all stop for him."""
    HELLO = ("\"Don't stop,\" says the straggler. \"If you stop, that's it.\"",)

    def boss_turn(self):
        if self.every(4, 1):
            for a in self.allies():
                self.effect_on(a, "et_slow", "Walking Pace", 3, stat_mods={"haste": -12})
            self.say("You fall into step with him. You can't help it.")
        return super().boss_turn()

    def lost(self, other):
        self.boss.current_health = min(self.boss.max_health, self.boss.current_health + int(self.boss.max_health * 0.12))
        self.say("\"I've got you,\" he says, to the one who's fallen, and he puts him over his shoulder.")


@boss("White Owl of the Watch")
class WatchOwl(Courtier):
    """She doesn't like noise. She picks a caster."""
    HELLO = ("There's an owl on the back of the throne. She turns her head all the way round, to see who's *talking.*",)

    def boss_turn(self):
        if self.every(4, 1):
            pool = [a for a in self.allies() if _row(a) == "back"] or self.allies()
            t = random.choice(pool) if pool else None
            if t is not None:
                self.effect_on(t, "et_shush", "Shushed", 1, stat_mods={"silenced": 1})
                self.hit(t, self.set_damage(0.1))
                self.say(f"She goes by {t.name}'s ear without a sound, and it's catching.")
                return True
        return super().boss_turn()


# ---------------------------------------------------------------------- the Lit Thrones: the forge, the lamps and the chain
@boss("Emberhand Smith")
class EmberSmith(Courtier):
    """He's only got the one thing to do, and he's going to do it. He heats everybody's sword up, his own side's as well."""
    ELITE = True
    HELLO = ("\"Mind your backs,\" says the smith. It's a very big hammer.",)
    MECHS = [M("blow", "Hot Side of the Hammer", every=4, first=2, at="tank", turns=2, power=0.52, school="fire"), M("ramp", "Bellows Going", per=7, cap=6)]


@boss("Lamp That Won't Go Out")
class StubbornLamp(Courtier):
    """A small one of Aurvald's. It gets brighter for as long as it's left."""
    HELLO = ("Somebody's lit it, and nobody's ever told it to stop.",)

    def boss_turn(self):
        self.bright = min(7, self.__dict__.get("bright", 0) + 1)
        for a in self.allies():
            self.hit(a, self.set_damage(0.011 * self.bright), "holy")
        return super().boss_turn()


@boss("Wax Chamberlain")
class WaxChamberlain(Courtier):
    """He's got a candle for everybody. Whoever he gives it to, he can see them."""
    HELLO = ("\"Mind the drips,\" says the chamberlain. He's mostly drips.",)

    def boss_turn(self):
        if self.every(4, 1):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "et_lit", "Holding the Candle", 3, stat_mods={"damage_taken_pct": 0.2}, dispel="magic")
                self.say(f"He gives {t.name} the candle, and everybody turns round to look.")
                return True
        return super().boss_turn()


@boss("Loose Length of Chain")
class LooseChain(Courtier):
    """It's about forty yards that they never found a use for. It ties two of you together."""
    HELLO = ("There's some chain on the floor. It's tidying itself up.",)

    def boss_turn(self):
        if self.every(5, 1):
            two = random.sample(self.allies(), min(2, len(self.allies())))
            for a in two:
                self.effect_on(a, "et_tangle", "Tangled Up", 3, kind="dot", potency=self.set_damage(0.03), school="physical", stat_mods={"haste": -15})
            if len(two) == 2:
                self.say(f"It's gone round {two[0].name}, and round {two[1].name}, and through its own middle.")
                return True
        return super().boss_turn()


@boss("Hauler of the Fourth Chain")
class Hauler(Courtier):
    """He pulls when the king pulls. He pulls you out of your row."""
    HELLO = ("\"*Heave!*\" says the hauler, and nine people who aren't there say it with him.",)

    def boss_turn(self):
        if self.every(4, 2):
            pool = [a for a in self.allies() if _row(a) == "back"]
            t = random.choice(pool) if pool else self.pick()
            if t is not None:
                swap(self, t, 2, "Hauled Over")
                self.hit(t, self.set_damage(0.14) // (2 if braced(t) else 1))
                self.say(f"The chain goes out, and it comes back, and it's brought {t.name}.")
                return True
        return super().boss_turn()


# ---------------------------------------------------------------------- the last throne: what they promised
@boss("Guard in a Coat of Stars")
class StarGuard(Courtier):
    """He's got nobody to guard, and he does it very well. What you throw at him he keeps."""
    ELITE = True
    HELLO = ("\"There's nobody here,\" says the guard. He sounds as if he's been told to say it.",)
    MECHS = [M("row", "Whole Sky, Swung Flat", every=4, first=2, turns=2, power=0.3, school="arcane")]

    def tick(self, actor):
        lost, self.seen = self.__dict__.get("seen", self.boss.current_health) - self.boss.current_health, self.boss.current_health
        super().tick(actor)
        if lost > 0 and self.boss.is_alive():
            self.kept = self.__dict__.get("kept", 0) + lost
            if self.kept >= self.boss.max_health * 0.4:
                self.kept = 0
                self.hit_all(0.1, "arcane", braced_halves=True)
                self.say("He opens the coat, and he gives you all of it back.")


@boss("Promise With Nobody In It")
class EmptyPromise(Courtier):
    """Somebody said it, and then they went home. It wants to be somebody's."""
    HELLO = ("\"I'll always,\" it says. \"I'll never. I'll *always.*\"",)

    def boss_turn(self):
        if self.every(4, 1):
            for t in random.sample(self.allies(), len(self.allies())):
                got = [e for e in (getattr(t, "active_effects", None) or []) if getattr(getattr(e, "effect_type", None), "value", "") == "buff" and getattr(e, "duration", 99) < 50]
                if got:
                    e = random.choice(got)
                    self._strip(t, e.effect_id)
                    self.grow("et_kept", "Somebody's Word", 14)
                    self.say(f"It takes {e.name} off {t.name}. \"You *promised,*\" it says.")
                    return True
        return super().boss_turn()


@boss("One of Eighteen Voices")
class OneVoice(Courtier):
    """It starts, and the rest of them join in. Stop it before they do."""
    HELLO = ("\"WE,\" says somebody. There isn't anybody. \"WE. WE.\"",)
    MECHS = [M("cast", "Say It Together", every=4, first=1, effect="aoe", power=0.24, school="arcane", window=2)]


@boss("Splinter of the Crown")
class CrownSplinter(Courtier):
    """There's a dent in it, from the inside. When it breaks, it breaks at you."""
    HELLO = ("It's a bit of the crown. It's sharp on all of the sides, and it's looking for its place.",)

    def last_words(self):
        t = self.pick()
        if t is not None:
            self.effect_on(t, "et_splinter", "Splinter", 4, kind="dot", potency=self.set_damage(0.05), school="physical", dispel="bleed")
            self.say(f"It goes to bits, and {t.name}'s got the longest one.")


@boss("Weigher of Oaths")
class Weigher(Courtier):
    """He's got a pair of scales, and he'd like you to be level. He takes it off whoever's got the most."""
    HELLO = ("\"It's a question of balance,\" says something with a great many small brass arms.",)

    def boss_turn(self):
        if self.every(3, 1):
            t = max(self.allies(), key=lambda a: a.current_health / max(1, a.health), default=None)
            if t is not None:
                self.hit(t, self.set_damage(0.16) // (2 if braced(t) else 1), "arcane")
                self.say(f"{t.name}'s side of the scales is too high.")
                return True
        return super().boss_turn()


# ---------------------------------------------------------------------- the ones that the kings call in
@boss("Crewman of the Low Hall")
class Crewman(Courtier):
    """There's room for him. There was always room."""


@boss("Hartsblood Hound")
class HartHound(Courtier):
    """He's got leaves in his ears."""
