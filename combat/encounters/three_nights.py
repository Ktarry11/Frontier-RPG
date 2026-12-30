"""THE THREE NIGHTS, the second raid of tier 2 (tools/build_three_nights.py). Item level 86.

Kyle, 29 Dec 2026: "Just make proper bosses", and "these are raids. So phases, abilities, differences between them", "Make the raids memorable right". It's three nights with a door to each, and no boss asks for what another
one does, here or in Himmelhval. What each of them does is in its ATLAS, and what the story means stays in the private notes (claude/t2_raid_designs.md in the Project), since this repo's public.

A FIGHT CHANGES WHAT'S BEHIND IT (Kyle, 29 Dec: "We should have backgrounds change in different phases"): SCENES says which painting goes with which phase, and tools/raid_scenes.py paints them.

THE TRASH TEACHES: each kind does a small version of what a boss on its night does.
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, healer_of, is_offensive, is_spell, tank_of, unwarn, warn
from combat.encounters.himmelhval import HvalBoss, HvalTrash
from combat.encounters.patterns import M, _row

RAID = "three_nights"


class NightBoss(HvalBoss):
    THINGS = ("Great Bellows", "Swallowed House", "King's Lamp", "Shape in the Dark")

    def attacker(self, actor, ability, target, ok):
        """Did somebody in the party just go for the boss?"""
        targets = target if isinstance(target, (list, tuple)) else [target]
        return ok and actor in self.allies() and self.boss in targets and is_offensive(ability)


class NightTrash(HvalTrash):
    RAID = RAID


# ====================================================================== 1. Haldan, the Forge King
@boss("Haldan, the Forge King")
class Haldan(NightBoss):
    """A young king, making the first link. What he touches goes white-hot, and it wants a cold pair of hands."""
    SCENES = {1: "tn_forge", 2: "tn_forge_air", 3: "tn_forge_slag"}
    OPEN = "He's no older than you are. \"Mind yourself, it's hot,\" says Haldan, and he means it kindly. He doesn't put down the hammer."
    PHASE_LINES = ("\"More air!\" shouts Haldan, and both of the great bellows start to go.", "\"It's nearly done,\" says Haldan. He's got tears running down his face, and it isn't the smoke. The floor's started to run.")
    MECHS = [M("blow", "White-Hot Hammer", every=4, first=2, at="tank", turns=2, power=1.25, school="fire", answer="defensive cooldown"),
             M("row", "Sparks Off the First Link", every=6, first=5, turns=2, power=0.5, school="fire")]
    SHORT = {"name": "More Air", "turns": 3, "guard": 0.7, "reward": 0.35, "open": "Fire's Out", "fights": True, "job": "put a hole in both of the bellows"}
    BRAND, WORSE, BELLOWS, ROAR, LINKS, TAKEN, FALLS, SLAG = 0.09, 0.06, 0.035, 0.6, 7, 3, 0.85, 0.17
    NORMAL = {"brand": BRAND, "worse": WORSE, "bellows": BELLOWS, "roar": ROAR, "links": LINKS, "taken": TAKEN, "falls": FALLS, "slag": SLAG}
    ATLAS = (("Red to White", "Every 4 turns he sets 1 person alight for {dmg:brand} Fire damage a turn, and {dmg:worse} more each turn after. It goes out as soon as they brace or get a shield. Below 66% health it's 2 people."),
             ("Close the Link", "The chain grows 1 link every turn. Every 4 turns he starts to Close the Link: interrupt him, and {v:taken} links come off again. If he finishes, he adds 2 more."),
             ("The Chain Comes Down", "At {v:links} links it all comes down: {dmg:falls} damage to everyone, halved if they're braced, and he starts again."),
             ("More Air", "At 66% and 33% health, for up to 3 turns, 2 Great Bellows with {hp:bellows} health each. Break both and he takes 35% more damage for 2 turns. If either's left, everyone takes {dmg:roar} Fire damage."),
             ("Slag Underfoot", "Below 33% health the floor runs with slag. It's the front row one turn and the back row the next, for {dmg:slag} Fire damage."))

    def begin(self):
        self.links, self.hot, self.side = 0, {}, "back"
        self._gauge()

    def _gauge(self):
        self.track("Links in the chain", [str(i) for i in range(1, self.LINKS + 1)], at=self.links - 1, bad=range(self.LINKS - 2, self.LINKS))

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.summon("Great Bellows", 2, role="short", hp=self.BELLOWS, damage=0.0, row="back")

    def short_won(self):
        self.say("The second of the bellows goes flat, with a long sad noise, and the fire drops down to nothing.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.ROAR, "fire", braced_halves=True)
        self.say("There's too much air. The forge comes out of its own front door at you.")

    def _quench(self, a):
        self.hot.pop(a, None)
        self._strip(a, "tn_hot")

    def tick(self, actor):
        super().tick(actor)
        for a in list(self.hot):
            if not a.is_alive():
                self.hot.pop(a)
            elif braced(a):
                self._quench(a)
                self.say(f"{a.name} gets both hands over it, and it goes out with a hiss.")

    def sig(self):
        for a in list(self.hot):
            self.hot[a] += 1
            if a in self.allies():
                self.strike(a, self.BRAND + self.WORSE * (self.hot[a] - 1), "fire")
                if a.is_alive():
                    self.effect_on(a, "tn_hot", f"Red to White x{self.hot[a]}: brace", 99)
        if self.phase >= 3:
            self.side = "front" if self.side == "back" else "back"
            for a in [a for a in self.allies() if _row(a) == self.side]:
                self.strike(a, self.SLAG, "fire")
            warn(self.engine, "tn_slag", f"Slag Underfoot: the {'back' if self.side == 'front' else 'front'} row's next", None, quiet=True)
            self.say_next("slag", f"Slag Underfoot. It runs all down the {self.side} row.", f"It's the {self.side} row's turn. Mind your feet.")
        self.links += 1
        if self.gathered():
            self.links += 2
            self.say("Haldan brings it down once, and it's shut. There's no seam. He's got to Close the Link again tomorrow, he says, and the day after that.")
        if self.links >= self.LINKS:
            self.links = 0
            self._gauge()
            self.hit_all(self.FALLS, "physical", braced_halves=True)
            self.say("The Chain Comes Down, every yard of it, off the hook and across the floor.")
            return True
        self._gauge()
        if self.every(4, 3) and not self.casting():
            self.busy = True
            self.gather("Close the Link", window=2)
            return True
        if getattr(self, "busy", False) and not self.casting():
            self.busy = False
            self.links = max(0, self.links - self.TAKEN)
            self._gauge()
            self.say("It cools before he can shut it, and he throws it down with the ones on either side.")
        if self.every(4, 1):
            pool = [a for a in self.others(healer=True) if a not in self.hot]
            for a in random.sample(pool, min(2 if self.phase >= 2 else 1, len(pool))):
                self.hot[a] = 0
                self.effect_on(a, "tn_hot", "Red to White: brace", 99)
                self.say(f"A spark as big as a fist lands on {a.name}, and it starts going from Red to White.")
        return False

    def end(self, victory):
        unwarn(self.engine, "tn_slag")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.casting():
            out["interrupt"].append(self.boss)
        out["defend"] += list(self.hot)
        if self.links >= self.LINKS - 1:
            out["defend"] += self.allies()


# ====================================================================== 2. the Kings' Champions
@boss("The Kings' Champions")
class Champions(NightBoss):
    """Ingvild, Torgeir and Eldrun. One's in front and sets the rules, and then it's somebody else's turn."""
    SCENES = {1: "tn_causeway", 2: "tn_causeway_wind", 3: "tn_causeway_storm"}
    OPEN = "There are three of them on the causeway, and they've drawn lots for you. \"Me first,\" says Ingvild, and the other two sit down on the wall to watch."
    PHASE_LINES = ("\"They're good,\" says Torgeir, from inside the helmet. Two of them stand up.", "Eldrun gets down off the wall. \"All together,\" she says, \"or we'll be here all night.\"")
    SPEAR, SHIELD, STORM = "Ingvild of the Two Spears", "Torgeir Sunshield", "Eldrun Stormhand"
    ORDER = (SPEAR, SHIELD, STORM)
    TURNS, PIERCE, SWING, BACK, WALL, CALL, SHOCK = 4, 0.5, 0.36, 0.07, 0.3, 0.62, 0.2
    NORMAL = {"turns": TURNS, "pierce": PIERCE, "swing": SWING, "back": BACK, "wall": WALL, "call": CALL, "shock": SHOCK}
    ATLAS = (("Turn and Turn About", "One champion's in front at a time, and they change every {v:turns} turns. Below 66% health there are 2 in front, and below 33% it's all 3. They share the one health bar."),
             ("Ingvild of the Two Spears", "Every other turn she picks the 2 people with the least health. A turn later each takes {dmg:pierce} damage, halved if they're braced."),
             ("Torgeir Sunshield", "While he's in front they take {pct:wall} less damage, and anybody who hits them with a weapon takes {dmg:back} damage back. Every other turn his flail deals {dmg:swing} damage to the front row."),
             ("Eldrun Stormhand", "She calls the storm down: interrupt her, or everyone takes {dmg:call} Nature damage. Every turn she's in front, 1 person takes {dmg:shock} Nature damage."))

    def begin(self):
        self.at, self.marked = 0, []
        self._forward()

    def front(self):
        return [self.ORDER[(self.at + i) % 3] for i in range(min(3, self.phase))]

    def _forward(self):
        up = self.front()
        self.boss._looks_like = "Champions, All Three" if len(up) == 3 else up[0] if len(up) == 1 else "Champions, " + " and ".join(n.split(" ")[0] for n in sorted(up))
        self._strip(self.boss, "tn_wall")
        if self.SHIELD in up:
            self.effect_on(self.boss, "tn_wall", "Behind Torgeir", 99, kind="buff", stat_mods={"damage_taken_pct": -self.WALL})
        self.track("In front", [n.split(" ")[0] for n in self.ORDER], at=self.at % 3, bad=[self.ORDER.index(n) for n in up])

    def on_phase(self, phase):
        self._forward()

    def sig(self):
        if self.phase < 3 and self.turns > 1 and (self.turns - 1) % self.TURNS == 0:
            self.at += 1
            self._forward()
            self.say("\"Turn and Turn About,\" somebody says, and it's " + " and ".join(self.front()) + ".")
        up, acted = self.front(), False
        due = self.tele_due("spears") if self.telegraphed("spears") else None
        if due:
            for a in [a for a in self.marked if a.is_alive() and a in self.allies()]:
                self.strike(a, self.PIERCE)
            self.say_next("spears", "Ingvild of the Two Spears throws with both hands, and she doesn't miss with either.", "Ingvild's spears go home, one and then the other.", "\"Sorry,\" says Ingvild, and both of them land.")
            acted = True
        if self.gathered():
            self.hit_all(self.CALL, "nature")
            self.say("Eldrun Stormhand opens her fingers, and the whole of the sky comes in through the gap.")
            return True
        if self.SPEAR in up and not self.telegraphed("spears") and self.turns % 2:
            self.marked = sorted(self.people(), key=lambda a: a.current_health / max(1, a.health))[:2]
            if self.marked:
                self.telegraph("spears", self.marked[0], 1, "Two Spears at " + " and ".join(a.name for a in self.marked) + ": brace")
        if self.SHIELD in up and self.turns % 2 == 0:
            for a in [a for a in self.allies() if _row(a) == "front"]:
                self.strike(a, self.SWING)
            self.say_next("flail", "Torgeir Sunshield's flail goes all along the front of you.", "Torgeir swings, and the whole front row feels it.", "Round comes the flail again.")
            acted = True
        if self.STORM in up:
            t = self.pick(self.others(healer=True))
            if t is not None:
                self.strike(t, self.SHOCK, "nature")
            if not self.casting() and self.every(3, 2):
                self.gather("Bring the Sky In", window=2)
        return acted

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.SHIELD in self.front() and self.attacker(actor, ability, target, ok) and not is_spell(ability):
            self.hit(actor, self.set_damage(self.BACK))

    def end(self, victory):
        super().end(victory)
        if victory:
            self.say("\"Well,\" says Ingvild. She's sitting down in the road with her back against Torgeir's. \"I'd have liked it if it had been for something else.\"")

    def hint(self, out):
        super().hint(out)
        if self.telegraphed("spears"):
            out["defend"] += [a for a in self.marked if a.is_alive()]
        if self.casting():
            out["interrupt"].append(self.boss)


# ====================================================================== 3. High King Eystein
@boss("High King Eystein")
class Eystein(NightBoss):
    """It's his idea. Somebody's got to carry it, and he'd like you to say who."""
    SCENES = {1: "tn_feast", 2: "tn_feast_kneel", 3: "tn_feast_after"}
    OPEN = "The tables are laid, and nobody's sat down yet. \"It's for the children,\" says Eystein. He's got a very reasonable voice. \"Somebody has to carry it. I only ask that you choose.\""
    PHASES = (0.5, 0.25)
    PHASE_LINES = ("\"You'll kneel,\" says Eystein, quite quietly, and you find that you have.", "He takes the chain off the blade, a turn at a time, and lets it drop. \"I'd hoped that it wouldn't be me,\" says the High King.")
    MECHS = [M("blow", "Seven Points of the Crown", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("row", "Swing the Loose End", every=5, first=4, turns=2, power=0.5)]
    SHORT = {"name": "Bend the Knee", "turns": 3, "guard": 0.9, "reward": 0.35, "open": "Nobody's Kneeling", "fights": False, "job": "four of you have to get up and hit him"}
    WEIGHT, HEAVIER, CARRY, GUARD, HALF, FELL, AXE = 0.20, 0.6, 3, 0.03, 0.5, 0.75, 0.95
    NORMAL = {"weight": WEIGHT, "heavier": HEAVIER, "carry": CARRY, "guard": GUARD, "half": HALF, "fell": FELL, "axe": AXE}
    ATLAS = (("Somebody Has to Carry It", "Every 6 turns you choose 1 person to carry the end of the chain for {v:carry} turns. It deals {dmg:weight} damage to them a turn and slows them by 25%. Each time the same person carries it, it's "
                                          "{pct:heavier} heavier."),
             ("The Kingsguard", "Every 7 turns 2 of his Kingsguard step in, with {hp:guard} health each. While either's standing he takes {pct:half} less damage."),
             ("Bend the Knee", "At 50% health, for up to 3 turns, he takes 90% less damage. Once 4 different people have hit him he takes 35% more damage for 2 turns. If you're still on your knees at the end, everyone takes {dmg:fell} damage."),
             ("A King Does It Himself", "Below 25% health, every 3 turns he goes for whoever has the least health: {dmg:axe} damage a turn later, halved if they're braced or shielded."))

    def begin(self):
        self.bearer, self.left, self.times, self.stood = None, 0, {}, set()

    def on_phase(self, phase):
        if phase == 2:
            self._put_down()
            self.start_short()

    # ---------------------------------------------------------------- the chain
    def _carry(self, who):
        self.times[who] = self.times.get(who, 0) + 1
        self.bearer, self.left = who, self.CARRY
        n = self.times[who]
        self.effect_on(who, "tn_carry", "Carrying It" + (f" x{n}" if n > 1 else ""), 99, stat_mods={"haste": -25})
        self.say(f"{who.name} picks up the end of it. Somebody Has to Carry It.")

    def _put_down(self):
        if self.bearer is not None:
            self._strip(self.bearer, "tn_carry")
        self.bearer = None

    # ---------------------------------------------------------------- the knee
    def short_start(self):
        self.stood = set()
        for a in self.people():
            self.effect_on(a, "tn_kneel", "Kneeling", 99)

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.short is not None and self.attacker(actor, ability, target, ok) and not getattr(actor, "is_pet", False) and actor not in self.stood:
            self.stood.add(actor)
            self._strip(actor, "tn_kneel")
            self.say(f"{actor.name} gets up.")

    def short_done(self):
        return len(self.stood) >= min(4, len(self.people()))

    def _end_short(self, won):
        for a in self.engine.allies:
            self._strip(a, "tn_kneel")
        super()._end_short(won)

    def short_won(self):
        self.scene("tn_feast")
        self.say("There's nobody left on the floor. Eystein looks along the row of you, and for the first time tonight he hasn't got anything to say.")

    def short_failed(self):
        self.scene("tn_feast")
        self.hit_all(self.FELL, "physical", braced_halves=True)
        self.say("\"Thank you,\" says the High King, and he brings the flat of the sword down on every one of you.")

    def sig(self):
        up = self.adds("guard")
        self._strip(self.boss, "tn_guard")
        if up:
            self.effect_on(self.boss, "tn_guard", "Behind the Kingsguard", 99, kind="buff", stat_mods={"damage_taken_pct": -self.HALF})
        if self.bearer is not None:
            if self.bearer.is_alive() and self.bearer in self.allies():
                self.strike(self.bearer, self.WEIGHT * (1 + self.HEAVIER * (self.times[self.bearer] - 1)))
            self.left -= 1
            if self.left <= 0 or not self.bearer.is_alive():
                self._put_down()
        due = self.tele_due("own") if self.telegraphed("own") else None
        if due:
            if due["target"].is_alive() and due["target"] in self.allies():
                self.strike(due["target"], self.AXE)
            self.say("A King Does It Himself. He says that he's sorry while he's doing it.")
            return True
        if self.phase >= 3 and self.every(3, 1) and not self.telegraphed("own"):
            t = min(self.people(), key=lambda a: a.current_health / max(1, a.health), default=None)
            if t is not None:
                self.telegraph("own", t, 1, f"A King Does It Himself for {t.name}: brace or shield them")
        if self.every(6, 1) and self.bearer is None:
            pool = self.people()
            if pool:
                fresh = max(pool, key=lambda a: a.current_health * (0.5 ** self.times.get(a, 0)))
                self.ask("Who's going to carry it?", "Eystein's holding out the end of the chain. Whoever takes it will be hurt every turn for 3 turns, and it's heavier for somebody who's had it before.", pool, self._carry, best=fresh)
                return True
        if self.every(7, 3) and len(up) < 2:
            self.summon("Kingsguard of the Feast", 2, role="guard", hp=self.GUARD, damage=0.7, row="front")
            self.effect_on(self.boss, "tn_guard", "Behind the Kingsguard", 99, kind="buff", stat_mods={"damage_taken_pct": -self.HALF})
            self.say("\"If you please,\" says Eystein, and two of The Kingsguard put down their cups.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("guard")
        own = self.telegraphed("own")
        if own:
            out["defend"].append(own["target"])
        if self.short is not None:
            out["mine"] = {a: self.boss for a in self.people() if a not in self.stood}


# ====================================================================== 4. Nidgrim, the House-Eater
@boss("Nidgrim, the House-Eater")
class Nidgrim(NightBoss):
    """He takes whole houses. Now and then there's somebody in, and it's you."""
    SCENES = {1: "tn_street", 2: "tn_street_above", 3: "tn_street_above"}
    OPEN = "There's a gap in the street where a house was. You look up, and there's a piece of the dark with teeth in it, and it's still chewing."
    PHASES = (0.65, 0.35)
    PHASE_LINES = ("Nidgrim goes straight up, and every lamp in the street blows out after him.", "He's gone again. You can hear him turning round, a long way up.")
    MECHS = [M("blow", "Take the Roof Off", every=4, first=2, at="tank", turns=2, power=1.25, answer="defensive cooldown"),
             M("row", "Breath With No Fire in It", every=5, first=4, turns=2, power=0.55, school="shadow"),
             M("stack", "Smoke in Your Lungs", every=4, first=1, at="other", cap=3, power=0.05, dispel="magic", school="shadow")]
    SHORT = {"name": "Up in the Dark", "turns": 4, "guard": 0.99, "reward": 0.35, "open": "Down in the Street", "job": "kill the whelps, and he'll have to come down himself"}
    HOUSE, CHEW, STAY, SPAT, WHELP, DIVE = 0.02, 0.15, 4, 0.45, 0.022, 0.8
    NORMAL = {"house": HOUSE, "chew": CHEW, "stay": STAY, "spat": SPAT, "whelp": WHELP, "dive": DIVE}
    ATLAS = (("Down in One", "Every 7 turns he swallows 1 person, and nobody can reach them but with heals and shields. Inside there's a Swallowed House with {hp:house} health. They take {dmg:chew} Shadow damage a turn. If they break it, he's "
                                 "sick: they're out, and he takes 25% more damage for 2 turns. After {v:stay} turns he spits them out, for {dmg:spat} damage."),
             ("Up in the Dark", "At 65% and 35% health he's out of reach for up to 4 turns, and 3 Cloud Whelps come down with {hp:whelp} health each, 4 the second time. Kill them and he takes 35% more damage for 2 turns. If any are left, "
                                "he comes down on top of you: {dmg:dive} damage to everyone."))

    def begin(self):
        self.inside, self.house, self.left = None, None, 0

    def on_phase(self, phase):
        self._out(None)
        self.start_short()

    def short_start(self):
        self.summon("Cloud Whelp", 3 if self.phase == 2 else 4, role="short", hp=self.WHELP, damage=0.8, row="front")
        self.say("He's Up in the Dark, and he's sent the little ones down to see if you're soft.")

    def short_won(self):
        self.scene("tn_street_down")
        self.say("It's gone very quiet. Then he comes down the street sideways, through three chimneys, looking for them.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.scene("tn_street_down")
        self.hit_all(self.DIVE, "physical", braced_halves=True)
        self.say("You hear the wind first. Nidgrim lands on the whole street.")

    def _out(self, how):
        a, self.inside = self.inside, None
        if a is None:
            return
        self.put(a, None)
        self._strip(a, "tn_inside")
        if self.house is not None:
            self.put(self.house, None)
            self.house.current_health = 0
            self.house = None
        unwarn(self.engine, "tn_inside")
        if how == "broke" and self.boss.is_alive():
            self.effect_on(self.boss, "tn_sick", "Sick as a Drake", 2, stat_mods={"damage_taken_pct": 0.25})
            self.say(f"There's a crack like a door going, and {a.name} comes out with half of a staircase. Nidgrim looks very unwell.")
        elif how == "spat" and a.is_alive():
            self.strike(a, self.SPAT)
            self.say(f"He's gone off the taste. He spits {a.name} out at the wall.")

    def tick(self, actor):
        super().tick(actor)
        if self.inside is not None:
            if self.house is None or not self.house.is_alive():
                self._out("broke")
            elif not self.inside.is_alive():
                self._out("dead")

    def sig(self):
        if self.inside is not None:
            self.left -= 1
            self.strike(self.inside, self.CHEW, "shadow")
            if self.left <= 0:
                self._out("spat")
            else:
                warn(self.engine, "tn_inside", f"Down in One: {self.inside.name} has to break the house", self.left, self.inside, quiet=True)
            return False
        if self.every(7, 3) and len(self.people()) > 2:
            t = self.pick(self.others())
            if t is None or t is tank_of(self.engine):
                return False
            self.inside, self.left = t, self.STAY
            made = self.summon("Swallowed House", 1, role="house", hp=self.HOUSE, damage=0.0, row="front")
            self.house = made[0] if made else None
            self.put(t, "maw")
            if self.house is not None:
                self.put(self.house, "maw")
            self.effect_on(t, "tn_inside", "Down in One", 99)
            warn(self.engine, "tn_inside", f"Down in One: {t.name} has to break the house", self.left, t)
            self.say(f"He has {t.name} Down in One. It's dark, and there's a house in here, and there's a table laid for tea.")
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "tn_inside")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.inside is not None and self.house is not None:
            out["mine"] = {self.inside: self.house}
            out["save"].append(self.inside)


# ====================================================================== 5. Aurvald, the Lantern King
@boss("Aurvald, the Lantern King")
class Aurvald(NightBoss):
    """He promised a light in every window. He's got four left, and he can't hold them and fight you too."""
    SCENES = {1: "tn_court", 2: "tn_court_out", 3: "tn_court_burn"}
    OPEN = "\"Who's that?\" says Aurvald. There isn't a face. There's only a light where it was, and it hurts to look at. \"I can't see you. Did you bring a lamp?\""
    PHASES = (0.5, 0.25)
    PHASE_LINES = ("All four of them go out at once. \"No,\" says Aurvald. \"No, no, no, I *promised.*\"", "\"Then I'll be the light,\" says Aurvald, and he starts to burn.")
    MECHS = [M("blow", "Lamp in the Face", every=4, first=2, at="tank", turns=2, power=1.15, school="holy", answer="defensive cooldown"),
             M("cast", "Put It Out", every=6, first=4, effect="aoe", power=0.55, school="shadow", window=2)]
    SHORT = {"name": "Not a Light Anywhere", "turns": 4, "guard": 0.95, "reward": 0.35, "open": "He Can See You", "job": "kill what's sitting on the lamps, and they'll light again"}
    LAMP, START, FADE, COLD, STRONGER, SITTER, BLACK, BURN, HOTTER = 0.05, 0.75, 0.13, 0.05, 12, 0.028, 0.7, 0.10, 0.02
    NORMAL = {"lamp": LAMP, "fade": FADE, "cold": COLD, "stronger": STRONGER, "sitter": SITTER, "black": BLACK, "burn": BURN, "hotter": HOTTER}
    ATLAS = (("A Light in Every Window", "There are 4 King's Lamps with {hp:lamp} health each, and each one loses {pct:fade} of it every turn. You can heal them. For every lamp that's out, everyone takes {dmg:cold} Shadow damage a turn and he deals "
                                         "{v:stronger}% more damage."),
             ("Not a Light Anywhere", "At 50% health every lamp goes out, and for up to 4 turns 3 Lamp-Sitters with {hp:sitter} health each hold them down. Kill them all, and all 4 lamps are lit again and he takes 35% more damage for 2 turns. "
                                      "If you can't, everyone takes {dmg:black} Shadow damage and only 2 come back."),
             ("I'll Be the Light", "Below 25% health he burns: {dmg:burn} Holy damage to everyone a turn, and {dmg:hotter} more each turn after."))

    def begin(self):
        self.lit, self.burned = [], 0
        self._light(4, self.START)

    def _light(self, n, full=1.0):
        for m in self.adds("lamp"):
            m.current_health = 0
        self.lit = self.summon("King's Lamp", n, role="lamp", hp=self.LAMP, damage=0.0, row="back")
        for m in self.lit:
            m.current_health = max(1, int(m.max_health * full))
        self._count()

    def _up(self):
        return [m for m in self.lit if m.is_alive()]

    def _count(self):
        dark = 4 - len(self._up())
        self._strip(self.boss, "tn_dark")
        if dark:
            self.effect_on(self.boss, "tn_dark", f"In the Dark x{dark}", 999, kind="buff", stat_mods={"damage_dealt_pct": self.STRONGER * dark})
        return dark

    def on_phase(self, phase):
        if phase == 2:
            for m in self._up():
                m.current_health = 0
            self.start_short()

    def short_start(self):
        self.summon("Lamp-Sitter", 3, role="short", hp=self.SITTER, damage=0.8, row="front")

    def short_won(self):
        self._light(4)
        self.scene("tn_court")
        self.say("The last of them comes off the glass, and all four of the lamps catch. \"Oh, there you are,\" says Aurvald.")

    def short_failed(self):
        self.clear_adds_of("short")
        self._light(2)
        self.scene("tn_court")
        self.hit_all(self.BLACK, "shadow", braced_halves=True)
        self.say("It's Not a Light Anywhere, and something in it has found you.")

    def sig(self):
        for m in self._up():
            m.current_health -= int(m.max_health * self.FADE)
            if m.current_health <= 0:
                m.current_health = 0
                self.say("There was A Light in Every Window, and that's another one gone.")
        dark = self._count()
        if dark:
            self.hit_all(self.COLD * dark, "shadow")
        if self.phase >= 3:
            self.burned += 1
            self.hit_all(self.BURN + self.HOTTER * (self.burned - 1), "holy")
            if self.burned == 1:
                self.say("\"I'll Be the Light,\" he says, over and over.")
            warn(self.engine, "tn_burn", f"I'll Be the Light: worse every turn ({self.burned})", None, quiet=True)
        return False

    def end(self, victory):
        unwarn(self.engine, "tn_burn")
        super().end(victory)
        if victory:
            self.say("It goes down slowly, the way that a lamp does when it's only run out of oil. There was a face, after all. He looks relieved. A long way over the roofs something enormous goes by, singing to itself, and it doesn't touch a single chimney.")

    def hint(self, out):
        super().hint(out)
        low = [m for m in self._up() if m.current_health < m.max_health * 0.6]
        out["leave"] = out.get("leave", []) + self._up()
        if low and self.short is None:
            out["mend_foe"] = min(low, key=lambda m: m.current_health)


# ====================================================================== 6. Morkvind, the Night Lord
@boss("Morkvind, the Night Lord")
class Morkvind(NightBoss):
    """What the lamps were for. He's got no use for anybody who isn't frightened, so he sees to it."""
    SCENES = {1: "tn_moor", 2: "tn_moor_four", 3: "tn_moor_four"}
    OPEN = "\"You put up lamps,\" says Morkvind. He's in no hurry. \"I did wonder what you were so frightened of. And then it was only me.\""
    PHASE_LINES = ("He steps back out of the last bit of light, and four of him step in.", "\"Which of me?\" says the Night Lord, from every side.")
    MECHS = [M("blow", "Reap What's Standing", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("row", "Scythe Through the Fence", every=5, first=3, turns=2, power=0.55, school="shadow"),
             M("spread", "The Dream With the Stairs", every=7, first=4, power=0.07, dispel="magic", school="shadow"),
             M("soak", "Moon Goes In", phase=3, every=5, first=2, turns=2, power=2.0, school="shadow")]
    SHORT = {"name": "Four of Him", "turns": 3, "guard": 0.99, "reward": 0.4, "open": "Found Him", "job": "hit the one that throws a shadow, and leave the rest alone"}
    TOP, RUN, REAL, WRONG, CUT = 4, 0.45, 0.05, 0.35, 0.9
    NORMAL = {"top": TOP, "run": RUN, "real": REAL, "wrong": WRONG, "cut": CUT}
    ATLAS = (("Afraid of the Dark", "Everyone gets a stack of Afraid of the Dark every turn. Being healed or shielded takes 2 away. At {v:top} stacks they run for it: they lose a turn, and take {dmg:run} Shadow damage."),
             ("Four of Him", "At 66% and 33% health there are 4 Shapes in the Dark for up to 3 turns. Only one of them Throws a Shadow, and it has {hp:real} health. Hit any other and it's {dmg:wrong} Shadow damage to whoever did it. Bring down the right "
                             "one and he takes 40% more damage for 2 turns. If you don't, the scythe goes through everyone for {dmg:cut} damage."))

    def begin(self):
        self.dread, self.last = {}, {}
        self.shapes, self.real = [], None

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.shapes = self.summon("Shape in the Dark", 4, role="short", hp=self.REAL, damage=0.0, row="front")
        self.real = random.choice(self.shapes) if self.shapes else None
        if self.real is not None:
            self.effect_on(self.real, "tn_shadow", "Throws a Shadow", 99, kind="buff")
        self.say("There are Four of Him, all alike. Only one of them has a shadow.")

    def short_done(self):
        return self.real is None or not self.real.is_alive()

    def _end_short(self, won):
        self.clear_adds_of("short")
        self.shapes, self.real = [], None
        self.scene("tn_moor" if self.phase == 2 else "tn_moor_black")
        super()._end_short(won)

    def short_won(self):
        self.say("That was him. The other three go out like matches.")

    def short_failed(self):
        self.hit_all(self.CUT, "shadow", braced_halves=True)
        self.say("\"Wrong,\" says Morkvind, and all four of the scythes come round.")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        t = target[0] if isinstance(target, (list, tuple)) and target else target
        if self.short is not None and ok and actor in self.allies() and is_offensive(ability) and t in self.shapes and t is not self.real and not isinstance(target, (list, tuple)):
            self.hit(actor, self.set_damage(self.WRONG), "shadow")
            self.say(f"There's nothing there. Something takes hold of {actor.name}'s wrist.")

    def tick(self, actor):
        super().tick(actor)
        for a in self.people():
            now = a.current_health
            if now > self.last.get(a, now) + a.health * 0.03 or braced(a):
                if self.dread.get(a, 0) and not self.__dict__.get("_eased", {}).get(a):
                    self.dread[a] = max(0, self.dread[a] - 2)
                    self.__dict__.setdefault("_eased", {})[a] = True             # once a round
                    self._show(a)
            self.last[a] = now

    def _show(self, a):
        n = self.dread.get(a, 0)
        self._strip(a, "tn_dread")
        if n:
            self.effect_on(a, "tn_dread", f"Afraid of the Dark x{n}", 99)

    def sig(self):
        self._eased = {}
        for a in self.people():
            self.dread[a] = self.dread.get(a, 0) + 1
            if self.dread[a] >= self.TOP:
                self.dread[a] = 0
                self.strike(a, self.RUN, "shadow")
                if a.is_alive() and a is not tank_of(self.engine):
                    self.effect_on(a, "tn_ran", "Ran for It", 1, is_stun=True)
                self.say(f"It's only the dark, but it gets to {a.name}, and they run for it.")
            self._show(a)
        return False

    def hint(self, out):
        super().hint(out)
        if self.short is not None and self.real is not None:
            out["focus"] = [self.real]
            out["leave"] = [m for m in self.shapes if m is not self.real]
            out["mine"] = {a: self.real for a in self.people()}
        else:
            worst = sorted((a for a in self.people() if self.dread.get(a, 0) >= self.TOP - 1), key=lambda a: a.current_health / max(1, a.health))
            out["defend"] += [a for a in worst if a.current_health >= a.health * 0.97][:2]
            out.setdefault("mend", []).extend(a for a in worst if a.current_health < a.health * 0.97)


# ====================================================================== 7. Vigmar, the Last Giant
@boss("Vigmar, the Last Giant")
class Vigmar(NightBoss):
    """An old soldier on the last bit of ground there is. Three times you'll think that you've beaten him."""
    SCENES = {1: "tn_step", 2: "tn_step_two", 3: "tn_step_three"}
    OPEN = "He's sitting on a step that doesn't go up to anything any more. He gets to his feet in sections. \"Don't you go blaming her,\" says Vigmar. \"We had her on that chain for longer than anybody can count. I'm just the one who's left.\""
    PHASES = ()
    MECHS = [M("blow", "The Axe With a Chip Out of It", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("row", "Shoulder of an Old Sergeant", every=5, first=4, turns=2, power=0.55),
             M("stack", "Cut That Won't Close", every=4, first=3, at="tank", cap=4, power=0.04, dispel=None)]
    #: the health he gets up with each time, and what he says
    RISES = ((0.60, "\"Not yet,\" says Vigmar. The shield's in two halves on the ground. He looks at it, and he takes the axe in both hands.", "Vigmar, Both Hands"),
             (0.42, "\"Not yet,\" says Vigmar. He's let the axe go. He doesn't seem to have noticed. He puts up his fists.", "Vigmar, Nothing but Fists"))
    TURN, WHIRL, LEAK, MADDER, FISTS = 0.32, 0.62, 0.035, 9, 0.50
    NORMAL = {"turn": TURN, "whirl": WHIRL, "leak": LEAK, "madder": MADDER, "fists": FISTS, "up1": 0.60, "up2": 0.42}
    ATLAS = (("Sixty Years of Shield", "While he's got his shield, the first attack on him each turn does nothing at all, and whoever made it takes {dmg:turn} damage. Let the tank go first."),
             ("Up Again", "He won't stay down. The first time he falls he gets up with {pct:up1} of his health and no shield, and the second time with {pct:up2} and no axe."),
             ("Both Hands on It", "Without the shield, every 3 turns he swings right round: {dmg:whirl} damage to everyone, halved if they're braced."),
             ("Nothing but Fists", "Without the axe he hits 2 people for {dmg:fists} damage every turn, and deals {v:madder}% more damage each turn after. He loses {pct:leak} of his health a turn himself."))

    def begin(self):
        self.stage, self.caught, self.mad = 1, False, 0
        self.before = self.boss.current_health
        self.effect_on(self.boss, "tn_shield", "Sixty Years of Shield", 999, kind="buff")

    def not_over(self):
        if self.stage > len(self.RISES):
            return False
        share, line, looks = self.RISES[self.stage - 1]
        self.stage += 1
        self.phase = self.stage
        self.boss.current_health = max(1, int(self.boss.max_health * share))
        self.boss.is_defeated = False
        self.before = self.boss.current_health
        self.boss._looks_like = looks
        self.scene(self.SCENES[self.stage])
        self.boss._windup = None
        for key in list(self.__dict__.get("_tele", {})):
            self.tele_cancel(key)
        self._strip(self.boss, "tn_shield")
        for e in list(getattr(self.boss, "active_effects", None) or []):
            if getattr(getattr(e, "effect_type", None), "value", "") == "dot":
                self._strip(self.boss, e.effect_id)
        self.say(line)
        return True

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.stage == 1 and not self.caught and self.attacker(actor, ability, target, ok) and self.boss.is_alive():
            self.caught = True
            self.boss.current_health = max(self.boss.current_health, self.before)
            dealt = self.hit(actor, self.set_damage(self.TURN))
            self.say(f"He's been catching things on that shield for longer than you've been alive. It comes back at {actor.name} ({dealt}).")

    def tick(self, actor):
        super().tick(actor)
        self.before = self.boss.current_health

    def sig(self):
        self.caught = False
        if self.stage == 2 and self.every(3, 1):
            self.hit_all(self.WHIRL, "physical", braced_halves=True)
            self.say_next("whirl", "Vigmar's got Both Hands on It, and he goes right round.", "He goes round again, and he takes a wall with him.", "The axe comes the whole way round.")
            return True
        if self.stage >= 3:
            self.mad += 1
            self.effect_on(self.boss, "tn_mad", f"Nothing but Fists x{self.mad}", 99, kind="buff", stat_mods={"damage_dealt_pct": self.MADDER * self.mad})
            for a in random.sample(self.people(), min(2, len(self.people()))):
                self.strike(a, self.FISTS * (1 + self.MADDER * self.mad / 100))
            if self.boss.current_health > self.boss.max_health * self.LEAK:
                self.boss.current_health -= int(self.boss.max_health * self.LEAK)
        return False

    def end(self, victory):
        super().end(victory)
        if victory:
            self.say("He sits down on his step again. \"There,\" says Vigmar. \"That's the last of it. Somebody ought to tell her that it's all right.\" He doesn't get up.")


# ====================================================================== 8. Himmelhval
@boss("Himmelhval, the Broken Chain")
class Himmelhval(NightBoss):
    """She doesn't talk (Kyle: "Never, only her song"). It's three notes, and she'd like somebody to answer."""
    SCENES = {1: "tn_her", 2: "tn_her_song", 3: "tn_her_white"}
    OPEN = "She comes up over the edge of the world, and she goes on coming up. There's a chain hanging off her with nothing on the end of it. She hasn't seen you. She opens her mouth, and it's a song, and all the ground there is starts to shake."
    PHASE_LINES = ("She rolls right over, and the last of the iron goes past you with a noise like a tower coming down. There's nothing on her now at all.", "All of the lights on her go white. She isn't singing to anybody any more.")
    MECHS = [M("blow", "Fall of Iron", every=4, first=2, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("row", "Turn of the Tail", every=5, first=4, turns=2, power=0.55)]
    BLUE, GREEN, GOLD = "blue", "green", "gold"
    WANTS = {BLUE: "two of you brace", GREEN: "somebody heals", GOLD: "three of you hit her"}
    MISSED, HEARD, SHOCK, ALL, WHITE, HOTTER, ENDS = 0.5, 0.10, 0.13, 0.25, 0.09, 0.015, 0.06
    NORMAL = {"missed": MISSED, "heard": HEARD, "shock": SHOCK, "all": ALL, "white": WHITE, "hotter": HOTTER, "ends": ENDS}
    ATLAS = (("Three Notes", "From 66% health she sings 3 notes, 1 a turn, and then rests for 2 turns. Blue wants 2 people braced or shielded. Green wants somebody healed. Gold wants 3 different people to hit her. Answer it before her next turn and everyone takes "
                             "{dmg:heard} Nature damage. Miss it and it's {dmg:missed}."),
             ("Sung Back to Her", "Answer all 3 notes and she stops to listen: she takes {pct:all} more damage for 2 turns."),
             ("Storm Round Her", "From 66% health, lightning hits 2 people every turn for {dmg:shock} Nature damage."),
             ("Gone White", "Below 33% health everyone takes {dmg:white} Nature damage a turn, and {dmg:hotter} more each turn after. She doesn't rest between songs."),
             ("Something in the North", "At {pct:ends} health there's a light a very long way off, and she stops."))

    def begin(self):
        self.boss._looks_like = "Himmelhval, First Night"
        self.song, self.n, self.good, self.rest, self.white = [], 0, 0, 2, 0
        self._clear()

    def _clear(self):
        self.hitters, self.healed = set(), False
        self.full = {a: a.current_health for a in self.people()}

    def on_phase(self, phase):
        self.boss._looks_like = "Himmelhval, Second Night" if phase == 2 else "Himmelhval, Third Night"

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.attacker(actor, ability, target, ok) and not getattr(actor, "is_pet", False):
            self.hitters.add(actor)
        if ok and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")):
            self.healed = True

    def tick(self, actor):
        super().tick(actor)
        for a in self.people():
            if a.current_health > self.full.get(a, a.current_health):
                self.healed = True
            self.full[a] = a.current_health
        if self.boss.is_alive() and self.hp() <= self.ENDS:
            self._hears()

    def _hears(self):
        self.boss.current_health = 0
        self.say("There's a light, a very long way off, right down at the bottom of the north. It goes blue. It goes gold, and then it goes green, and that isn't the right order at all. Himmelhval stops singing. There's Something in the North, and "
                 "it's very small, and it's trying. All of the white goes out of her. She turns round, and she forgets about you.")

    def _show(self):
        if self.song:
            self.track("Three Notes: " + self.WANTS[self.song[self.n]], self.song, at=self.n, bad=())
        else:
            self.track("Between songs", ["rest", "rest"], at=max(0, 2 - self.rest))

    def _answered(self, note):
        if note == self.BLUE:
            return sum(1 for a in self.people() if braced(a)) >= min(2, len(self.people()))
        if note == self.GREEN:
            return self.healed
        return len(self.hitters) >= min(3, len(self.people()))

    def sig(self):
        if self.phase >= 3:
            self.white += 1
            self.hit_all(self.WHITE + self.HOTTER * (self.white - 1), "nature")
            warn(self.engine, "tn_white", f"Gone White: worse every turn ({self.white})", None, quiet=True)
        if self.phase < 2:
            return False
        for a in random.sample(self.people(), min(2, len(self.people()))):
            self.strike(a, self.SHOCK, "nature")
        if self.song:
            note, ok = self.song[self.n], self._answered(self.song[self.n])
            self.good += ok
            self.hit_all(self.HEARD if ok else self.MISSED, "nature")
            if ok:
                self.say_next("heard", f"The {note} note comes back to her, near enough, and she hardly shakes the ground at all.", f"You've got the {note} one. She leans in to hear it.", f"The {note} note goes back up to her.")
            else:
                self.say_next("missed", f"Nobody answers the {note} one. She sings it again, and it goes right through you.", f"The {note} note goes by, and there's nobody singing it back. It hurts.")
            self.n += 1
            if self.n >= len(self.song):
                if self.good >= len(self.song):
                    self.effect_on(self.boss, "tn_listens", "Listening", 2, stat_mods={"damage_taken_pct": self.ALL})
                    self.say("All of it's been Sung Back to Her. She's holding quite still.")
                self.song, self.rest = [], 0 if self.phase >= 3 else 2
        elif self.rest > 0:
            self.rest -= 1
        if not self.song and self.rest <= 0:
            self.song = random.sample([self.BLUE, self.GREEN, self.GOLD], 3)
            self.n = self.good = 0
            self.say_next("song", "She sings Three Notes. They go down the whole length of her, " + ", ".join(self.song[:-1]) + " and " + self.song[-1] + ".", "She starts again: " + ", ".join(self.song[:-1]) + " and " + self.song[-1] + ".")
        self._clear()
        self._show()
        return False

    def end(self, victory):
        unwarn(self.engine, "tn_white")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.song and self.song[self.n] == self.BLUE:
            out["defend"] += sorted(self.people(), key=lambda a: a.current_health / max(1, a.health))[:3]
        if self.song and self.song[self.n] == self.GREEN and not self.healed:
            h = healer_of(self.engine, self.allies())
            if h is not None:
                out.setdefault("mend", []).append(min(self.people(), key=lambda a: a.current_health / max(1, a.health)))


# ====================================================================== the trash: the first night
@boss("Prentice of the First Link")
class Prentice(NightTrash):
    """He's got hold of the hot end. Brace, and it goes out."""
    HELLO = ("\"You can't come through here, it's *hot!*\" says a very small giant, with a very large pair of tongs.",)

    def boss_turn(self):
        hot = [a for a in self.allies() if self.effect(a, "tn_singe")]
        for a in hot:
            if braced(a):
                self._strip(a, "tn_singe")
        if self.every(4, 1):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "tn_singe", "Singed: brace", 4, kind="dot", potency=self.set_damage(0.035), school="fire")
                self.say(f"The tongs slip, and {t.name}'s Singed.")
                return True
        return super().boss_turn()


@boss("Oath-Night Hauler")
class Hauler(NightTrash):
    """They pull together. One on his own hasn't got the weight."""
    HELLO = ("\"And *heave!*\" There are four of them on the one rope, and they've all looked round at you at the same moment.",)

    def boss_turn(self):
        n = sum(1 for e in self.kin() if e.name == self.boss.name)
        self._strip(self.boss, "tn_heave")
        if n:
            self.effect_on(self.boss, "tn_heave", f"All Together x{n}", 99, kind="buff", stat_mods={"damage_dealt_pct": 15 * n})
        return super().boss_turn()


@boss("Guest at the Wrong Feast")
class WrongGuest(NightTrash):
    """He'd like somebody else to do it."""
    HELLO = ("\"Not *me,*\" says one of the guests, and he pushes the one next to him at you.",)

    def boss_turn(self):
        if self.every(5, 2):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "tn_told", "Volunteered", 3, stat_mods={"damage_taken_pct": 0.2})
                self.say(f"\"How about that one?\" somebody says, and every one of them points at {t.name}. {t.name}'s been Volunteered.")
                return True
        return super().boss_turn()


@boss("Second to the Champions")
class ChampionsSecond(NightTrash):
    """There's always another one in the wings."""
    ELITE = True
    HELLO = ("\"She's resting,\" says the second. \"You'll have me.\"",)
    MECHS = [M("blow", "On Her Behalf", every=4, first=2, at="tank", turns=2, power=0.6, answer="defensive cooldown"), M("wall", "Borrowed Shield", every=6, first=4, power=-0.5, turns=2, thorns=0.05)]


@boss("Kingsguard of the Feast")
class Kingsguard(NightTrash):
    """While he's up, whoever he's standing in front of is safe."""

    def boss_turn(self):
        kin = [e for e in self.kin() if not self.effect(e, "tn_covered")]
        if self.every(4, 1) and kin:
            e = max(kin, key=lambda x: x.max_health)
            self.effect_on(e, "tn_covered", "Covered", 2, kind="buff", stat_mods={"damage_taken_pct": -0.5})
            return True
        return super().boss_turn()


# ====================================================================== the trash: the second night
@boss("Gloom Hound")
class GloomHound(NightTrash):
    """It goes for whoever's by themselves."""
    HELLO = ("There's a noise like a lot of wet feet, and the street gets darker from the far end.",)

    def boss_turn(self):
        pool = self.allies()
        if pool and self.every(3, 1):
            backs = [a for a in pool if _row(a) == "back"] or pool
            self.engine._aggro[self.boss] = random.choice(backs)
        return super().boss_turn()

    def lost(self, other):
        if other.name == self.boss.name:
            self.grow("tn_howl", "Howling for It", 20)


@boss("Lamp-Sitter")
class LampSitter(NightTrash):
    """It sits on whatever's keeping you warm, and puts it out."""
    HELLO = ("Something's got its back to you, and it's hunched over the last lamp in the street. The light's getting smaller.",)
    MECHS = [M("steal", "Pinch the Wick", every=5, first=2, turns=2)]


@boss("Neighbor With the Lamp Out")
class DarkNeighbor(NightTrash):
    """He lived next door. Frightened people do frightening things."""
    HELLO = ("\"Shut the door,\" says somebody, in the dark. \"Shut the door, shut the door, *shut the door.*\"",)
    MECHS = [M("cast", "Scream for Help", every=5, first=2, effect="aoe", power=0.26, school="shadow", window=2)]

    def last_words(self):
        for e in self.engine.living_enemies():
            self.effect_on(e, "tn_heard", "Heard It Too", 3, kind="buff", stat_mods={"damage_dealt_pct": 20})


@boss("Cloud Whelp")
class CloudWhelp(NightTrash):
    """It practices swallowing."""

    def boss_turn(self):
        if self.every(5, 3):
            t = self.pick()
            if t is not None:
                self.effect_on(t, "tn_gummed", "Gummed", 1, is_stun=True)
                self.hit(t, self.set_damage(0.12), "shadow")
                self.say(f"The whelp gets {t.name}'s whole arm in, and it doesn't know what to do next.")
                return True
        return super().boss_turn()


@boss("Thing From Under the Stairs")
class UnderStairs(NightTrash):
    """The longer that you leave it, the bigger it was all along."""
    ELITE = True
    HELLO = ("There's a cupboard under the stairs, and it's open, and you're quite sure that it wasn't.",)
    MECHS = [M("ramp", "Bigger Than You Thought", per=9, cap=6), M("row", "Long Arm", every=4, first=2, turns=2, power=0.32, school="shadow")]


# ====================================================================== the trash: the third night
@boss("Giant With Nowhere to Stand")
class NowhereGiant(NightTrash):
    """He gets up once. He learned it from Vigmar."""
    ELITE = True
    HELLO = ("\"Is there any more of it?\" says the giant. He's asking about the ground.",)
    MECHS = [M("blow", "Broken Doorpost", every=4, first=2, at="tank", turns=2, power=0.6, answer="defensive cooldown")]

    def tick(self, actor):
        super().tick(actor)

    def not_over(self):
        return self._up() or super().not_over()

    def _up(self):
        if self.__dict__.get("_rose"):
            return False
        self._rose = True
        self.boss.current_health = int(self.boss.max_health * 0.3)
        self.boss.is_defeated = False
        self.__dict__["_gone"] = False
        self.grow("tn_again", "Once More", 40)
        self.say("He gets one knee under him, and then he gets the other. Once More.")
        return True

    def lost(self, other):
        super().lost(other)


@boss("Lightning Off Her Back")
class HerLightning(NightTrash):
    """It jumps. It's worse for anybody it's already been to."""
    HELLO = ("The lightning's come down off the clouds to have a look at you.",)

    def boss_turn(self):
        if self.every(3, 1):
            pool = self.allies()
            for a in random.sample(pool, min(2, len(pool))):
                had = self.effect(a, "tn_static")
                self.hit(a, self.set_damage(0.16 if had else 0.08), "nature")
                self.effect_on(a, "tn_static", "Static", 3)
            self.say("It goes from one of you to the next one, and it leaves Static behind.")
            return True
        return super().boss_turn()


@boss("Harpooner Who Can't Stop")
class LastHarpooner(NightTrash):
    """There's nothing on the end of the line, and he's still throwing."""
    HELLO = ("\"I've nearly got her,\" says the harpooner. There's nobody left on the wall but him. \"I've nearly *got* her.\"",)
    MECHS = [M("ramp", "Faster Now", per=8, cap=6), M("blow", "At Anything That Moves", every=4, first=3, at="other", turns=2, power=0.4)]


@boss("Echo of the Song")
class SongEcho(NightTrash):
    """One note, and it wants an answer. Green's a heal, and blue's a brace."""
    HELLO = ("There's a bit of the song left in the air here, and it's come round to face you.",)

    def boss_turn(self):
        self.track()
        want = self.__dict__.get("want")
        if want:
            ok = any(braced(a) for a in self.allies()) if want == "blue" else self.__dict__.get("mended")
            if not ok:
                self.hit_all(0.24, "nature")
                self.say(f"Nobody answers the {want} note, and it goes right through you.")
            self.want = None
            return True
        if self.every(4, 1):
            self.want, self.mended = random.choice(("blue", "green")), False
            self.track("One note: " + ("somebody brace" if self.want == "blue" else "somebody heal"), [self.want], at=0)
            self.say(f"The echo hums one note. It's {self.want}.")
            return True
        return super().boss_turn()

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")):
            self.mended = True

    def end(self, victory):
        super().end(victory)
        self.track()

    def hint(self, out):
        super().hint(out)
        if self.__dict__.get("want") == "blue":
            out["defend"] += self.allies()[:1]
        elif self.__dict__.get("want") == "green" and self.allies():
            out.setdefault("mend", []).append(min(self.allies(), key=lambda a: a.current_health / max(1, a.health)))


@boss("Rubble That Used to Be a Town")
class TownRubble(NightTrash):
    """It falls on you, and then there's less of it."""
    MECHS = [M("row", "Down Comes a Wall", every=4, first=2, turns=2, power=0.36)]

    def last_words(self):
        for a in list(self.allies()):
            if _row(a) == "front":
                self.hit(a, self.set_damage(0.16) // (2 if braced(a) else 1))
        self.say("The last of it comes down on the front of you.")
