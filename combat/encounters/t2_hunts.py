"""THE NINE OF THUNVALD: tier 2's hunts (tools/build_t2_hunts.py, docs/t2_hunts.md). Item level 86, one of them in each of nine countries, out in the open, and a quest a week for each.

Kyle, 29 Dec 2026: "Go for 9 bosses if you can" (the walking colossus, the thunderbird and the masked auctioneer are his), and "Not every raid is Norse." Every one of them is somebody, with a body and a weapon and one thing that the fight's about:

STEINGRUND   you can't reach the top of him. Break his legs
VALKRA       she's up, and then she's down, and there are three skiffs to stand on
AZHAR        he's selling one of you, and you can outbid him
KAGEMORI     watch what he's doing with the sword before you do anything with yours
AMBERIS      eggs, honey, and whoever's got the pollen on
CINDRAK      something's falling, and you can break it up on the way down
THE BROTHERS keep them level. If one dies then the other had better
MAHAGAN      an elephant with a warlord on. Then only the warlord
SKAGRATH     eight arms, one ship, and every arm that's on it is pulling a board off
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, unwarn, warn
from combat.encounters.himmelhval import HvalBoss
from combat.encounters.patterns import M, _row
from combat.rows import MELEE, reach_of


class Hunt(HvalBoss):
    THINGS = ("Leg of Steingrund", "Arm of Steingrund", "Piece of the Sky", "Arm of Skagrath", "Nest Egg", "Red Howdah")

    def aimed(self, ability, target, ok):
        return ok and self.boss in (target if isinstance(target, (list, tuple)) else [target])


# ====================================================================== 1. Steingrund, the Walking Mountain
@boss("Steingrund, the Walking Mountain")
class Steingrund(Hunt):
    """There's a pond on his shoulder. There's a heron in it. He doesn't know that you're there."""
    OPEN = "The horizon's got a knee in it. It comes up, and it's got a wood on it, and it goes by over your head, and it comes down on the next hill but one. He's going somewhere. He hasn't looked."
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("He's noticed. The whole of the front of him leans over, and there are two eyes in it, as gold as a pond. Two hands come down off the sky.", "There's nothing left to hold him up. He's lying across three fields with his chin on the fourth, and he's *very* cross.")
    SCENES = {1: "hu_mountain", 2: "hu_mountain_dust", 3: "hu_mountain_down"}
    MECHS = [M("row", "Rocks Off the Top", every=4, first=3, turns=2, power=0.5), M("doom", "Heel Comes Down", every=6, first=2, at="other", turns=2, power=0.95, spill=0.4)]
    HIGH, LIMB, DOWN, STOMP, SWEEP, MOUTH = 0.75, 0.05, 3, 0.34, 0.45, 0.24
    NORMAL = {"high": HIGH, "limb": LIMB, "down": DOWN, "stomp": STOMP, "sweep": SWEEP, "mouth": MOUTH}
    ATLAS = (("Too High Up", "While he's standing he takes {pct:high} less damage. Break both of his legs, with {hp:limb} health each, and he's down for {v:down} turns, and he takes all of it. Then he gets up on two more."),
             ("He's Only Walking", "Every 3 turns that he's on his feet, everyone takes {dmg:stomp} damage, halved if they're braced."),
             ("Two Hands", "Below 60% health it's his arms that hold him up. Every turn that either's still whole, 1 person's swept off their feet for {dmg:sweep} damage and into the other row."),
             ("Chin on the Fourth Field", "Below 25% health he doesn't get up again. He breathes on 2 people a turn for {dmg:mouth} Nature damage."))

    def begin(self):
        self.limbs, self.down = [], 0
        self._up()

    def _up(self):
        self.down = 0
        if self.phase >= 3:
            self._strip(self.boss, "hu_high")
            return
        kind = "Leg of Steingrund" if self.phase == 1 else "Arm of Steingrund"
        self.limbs = self.summon(kind, 2, role="limb", hp=self.LIMB, damage=0.0, row="front")
        self.effect_on(self.boss, "hu_high", "Too High Up", 999, kind="buff", stat_mods={"damage_taken_pct": -self.HIGH})

    def tick(self, actor):
        super().tick(actor)
        if self.limbs and self.boss.is_alive() and not any(m.is_alive() for m in self.limbs):
            self.limbs, self.down = [], self.DOWN
            self._strip(self.boss, "hu_high")
            self.say_next("down", "Down he comes. It takes a long time, and then all of the birds go up at once. Get on him!", "He's over again! Up you go!", "There goes the other one. Mind the wood.")

    def on_phase(self, phase):
        for m in self.limbs:
            m.current_health = 0
        self.limbs = []
        self._up()

    def sig(self):
        if self.phase >= 3:
            for a in random.sample(self.people(), min(2, len(self.people()))):
                self.strike(a, self.MOUTH, "nature")
            return False
        if self.down:
            self.down -= 1
            if not self.down:
                self._up()
                self.say_next("up", "He finds some more of himself, and he gets up on that.", "He's up again. The heron comes back.")
            return True
        if self.phase == 2 and any(m.is_alive() for m in self.limbs):
            t = self.pick(self.people())
            if t is not None:
                from combat.encounters.longfall import swap
                swap(self, t, 1, "Swept Off")
                self.strike(t, self.SWEEP)
        elif self.every(3, 1):
            self.hit_all(self.STOMP, "physical", braced_halves=True)
            self.say_next("walk", "He's Only Walking. The ground jumps as high as your waist.", "Another step.", "There's a very long shadow, and then there's a very loud foot.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.limbs if m.is_alive()]


# ====================================================================== 2. Valkra, the Thunderbird
@boss("Valkra, the Thunderbird")
class Valkra(Hunt):
    """You're chasing her in three skiffs, tied together, and she's just worked out that you're chasing her."""
    OPEN = "\"*Hold on!*\" The three skiffs go up off the edge of the stack together, and there she is, right in front, as wide as a street. She looks round at you over her shoulder. She turns over."
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("She goes straight up into the black of it, and all of the lightning in the sky goes up after her.", "All of her feathers are standing on end. You can smell your own hair.")
    SCENES = {1: "hu_storm", 2: "hu_storm_black", 3: "hu_storm_gold"}
    MECHS = [M("blow", "Both Feet, Claws Out", every=4, first=2, at="tank", turns=2, power=1.25, answer="defensive cooldown"), M("spread", "Static in Your Teeth", every=6, first=4, power=0.055, dispel="magic", school="nature")]
    UP, DOWN, HIGH, FEATHERS, BURN, OVER, FAST = 2, 3, 0.7, 0.28, 0.05, 0.9, 0.2
    NORMAL = {"up": UP, "down": DOWN, "high": HIGH, "feathers": FEATHERS, "burn": BURN, "over": OVER, "fast": FAST}
    ATLAS = (("Up, and Down", "She's down with you for {v:down} turns, and then up for {v:up}. While she's up, anything that has to touch her does {pct:high} less damage. Arrows and spells don't mind."),
             ("Storm of Feathers", "Each time that she goes up she starts a Storm of Feathers. Interrupt it, or everyone takes {dmg:feathers} Nature damage and one of your 3 skiffs catches fire."),
             ("The Skiffs", "Everyone takes {dmg:burn} Fire damage a turn for each one that's alight. Heal 2 different people in one turn and there's a hand free to put one out. If all 3 go, everyone takes {dmg:over} damage, and you start again with 1 alight."),
             ("Hair on End", "Below 30% health, lightning hits 1 person every turn for {dmg:fast} Nature damage, and jumps to whoever's next to them for half."))

    def begin(self):
        self.up, self.count, self.fire, self.mended = False, self.DOWN, 0, set()
        self._show()

    def _show(self):
        self.track("Skiffs", ["alight" if i < self.fire else "sound" for i in range(3)], at=-1, bad=range(self.fire))
        self._strip(self.boss, "hu_up")
        if self.up:
            self.effect_on(self.boss, "hu_up", "Up", 99, kind="buff")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if ok and actor in self.allies() and "heal" in str(getattr(ability, "effect_type", "")):
            self.mended.update(t for t in (target if isinstance(target, (list, tuple)) else [target]) if t in self.allies())

    def before_hit(self, actor, ability):
        return self.up and actor in self.allies() and reach_of(ability) == MELEE

    def tick(self, actor):
        lost, self.seen = self.__dict__.get("seen", self.boss.current_health) - self.boss.current_health, self.boss.current_health
        if self.up and lost > 0 and actor in self.people() and _row(actor) == "front" and self.boss.is_alive():
            back = int(lost * self.HIGH)                      # nearly all of a swing goes under her
            self.boss.current_health = self.seen = min(self.boss.max_health, self.boss.current_health + back)
        super().tick(actor)

    def sig(self):
        if self.fire and len(self.mended) >= 2:
            self.fire -= 1
            self.say_next("out", "Somebody's got a hand free, and a bucket.", "That's another one out.")
        self.mended = set()
        if self.gathered():
            self.hit_all(self.FEATHERS, "nature")
            self.fire += 1
            self.say_next("feathers", "The Storm of Feathers comes down like nails, and one of the skiffs goes up.", "Another one's caught!", "They're through the sail again.")
        if self.fire:
            self.hit_all(self.BURN * self.fire, "fire")
        if self.fire >= 3:
            self.fire = 1
            self.hit_all(self.OVER, "physical", braced_halves=True)
            self.say("All three of them are burning. You go over the side together, and something big and soft turns underneath you and throws you back. She isn't being kind. She hasn't finished.")
        self.count -= 1
        if self.count <= 0:
            self.up = not self.up
            self.count = self.UP if self.up else self.DOWN
            if self.up:
                self.gather("Storm of Feathers", window=2)
                self.say_next("up", "Up she goes.", "She's gone up again, right into the sun.")
        if self.phase >= 3:
            t = self.pick(self.people())
            if t is not None:
                self.strike(t, self.FAST, "nature")
                same = [a for a in self.people() if a is not t and _row(a) == _row(t)]
                if same:
                    self.strike(random.choice(same), self.FAST / 2, "nature")
        self._show()
        return False

    def hint(self, out):
        super().hint(out)
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.fire:
            out.setdefault("mend", []).extend(sorted((a for a in self.people() if a not in self.mended), key=lambda a: a.current_health / max(1, a.health))[:2])


# ====================================================================== 3. Azhar of the Golden Mask
@boss("Azhar of the Golden Mask")
class Azhar(Hunt):
    """It's an auction, and you're the lots."""
    OPEN = "There's a carpet on the sand, and there are forty empty chairs. \"Do sit,\" says the man in the gold mask. He taps the little hammer on his palm. \"We've some very fine pieces this evening. We've got, let me see. We've got *you.*\""
    PHASE_LINES = ("\"Lot nine,\" says Azhar. \"One set of armor, slightly used. I'll take it now, if I may.\"", "He takes off the mask. There's another one under it. \"The whole collection,\" says Azhar. \"As a single lot. What am I bid?\"")
    SCENES = {1: "hu_sale", 2: "hu_sale_torches", 3: "hu_sale_gold"}
    MECHS = [M("blow", "Crack of the Gavel", every=4, first=2, at="tank", turns=2, power=1.2, answer="defensive cooldown"), M("row", "Coins, Thrown Hard", every=5, first=3, turns=2, power=0.48)]
    BID, SOLD, BLADE, ARMOR, TOLL = 0.075, 1.1, 0.02, 25, 0.1
    NORMAL = {"bid": BID, "sold": SOLD, "blade": BLADE, "armor": ARMOR, "toll": TOLL}
    ATLAS = (("Up for Sale", "Every 5 turns he puts 1 person up. He says \"Going once,\" and \"Going twice,\" and on the third turn they're sold: {dmg:sold} damage, and 2 Hired Blades with {hp:blade} health each come to collect. Do {hp:bid} damage to him before "
                            "then, and you've bought them back."),
             ("Lot Nine", "Below 66% health, whoever's up for sale has {v:armor}% less armor and takes 15% more damage until it's settled."),
             ("The Whole Collection", "Below 33% health it's everybody at once. If you're outbid then everyone takes 60% of it."),
             ("Buyer's Premium", "Every bid that you win costs the whole party {dmg:toll} damage. \"There's always something,\" he says."))

    def begin(self):
        self.lot, self.said, self.start_at = [], 0, 0

    def _off(self):
        for a in self.lot:
            self._strip(a, "hu_lot")
        self.lot, self.said = [], 0
        unwarn(self.engine, "hu_lot")
        self.track()

    def sig(self):
        if self.lot:
            self.lot = [a for a in self.lot if a.is_alive()]
            paid = self.start_at - self.boss.current_health
            need = self.boss.max_health * self.BID * (1.4 if self.phase >= 3 else 1)
            if not self.lot:
                self._off()
            elif paid >= need:
                self.say_next("bought", "\"*Sold,*\" says Azhar, \"to the party in the front row.\" He looks quite pleased. \"There's a premium, naturally.\"", "\"Sold! To yourselves. How sentimental.\"", "\"You again,\" says Azhar, and he brings the hammer down.")
                self._off()
                self.hit_all(self.TOLL, "arcane")
            else:
                self.said += 1
                if self.said >= 3:
                    whole = len(self.lot) > 1
                    for a in self.lot:
                        self.strike(a, self.SOLD * (0.6 if whole else 1), "arcane")
                    self.say_next("sold", "\"*Sold!*\" The hammer comes down, and it comes down on somebody. \"Would you wrap that, please?\"", "\"Gone! And very reasonable, too.\"")
                    if not whole:
                        self.summon("Hired Blade", 2, role="blade", hp=self.BLADE, damage=0.8, row="front")
                    self._off()
                else:
                    self._cry(need, paid)
            return False
        if self.every(5, 1):
            pool = self.people()
            self.lot = list(pool) if self.phase >= 3 else [t for t in [self.pick(self.others(healer=True))] if t is not None]
            if self.lot:
                self.said, self.start_at = 1, self.boss.current_health
                for a in self.lot:
                    self.effect_on(a, "hu_lot", "Up for Sale", 9, stat_mods={"armor_pct": -self.ARMOR, "damage_taken_pct": 0.15} if self.phase >= 2 else None)
                self.say_next("lot", f"\"What am I bid for *this?*\" says Azhar, and he's pointing at {self.lot[0].name}." if len(self.lot) == 1 else "\"All of them,\" says Azhar. \"With the boots.\"", f"\"Next lot,\" says Azhar. {self.lot[0].name} finds that there's a ticket on them.")
                self._cry(self.boss.max_health * self.BID, 0)
        return False

    def _cry(self, need, paid):
        self.track("The hammer", ["going once", "going twice", "sold"], at=self.said - 1, bad=(2,))
        warn(self.engine, "hu_lot", f"Outbid him: {max(0, int(need - paid))} more damage", 3 - self.said, self.lot[0])

    def end(self, victory):
        unwarn(self.engine, "hu_lot")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.lot and self.said >= 2:
            out["defend"] += self.lot
        if not self.lot:
            out["focus"] += self.adds("blade")


# ====================================================================== 4. Kagemori, the Moonlit Blade
@boss("Kagemori, the Moonlit Blade")
class Kagemori(Hunt):
    """He tells you what he's about to do. He'd think it was rude not to."""
    OPEN = "He bows. He's got a straw hat on, and it's got a little rain on it, though it hasn't been raining. \"I've had four hundred of these,\" says Kagemori. \"I'd be so very grateful if you'd be the last.\""
    PHASES = (0.7, 0.4)
    PHASE_LINES = ("He takes off the hat, and he puts it down on the grass, with the inside up. \"You're good,\" he says. He sounds as if he's trying not to hope.", "The moon comes out. It's the wrong moon. It's right behind him, and his hair's gone white, and you can see it through him.")
    SCENES = {1: "hu_duel", 2: "hu_duel_wind", 3: "hu_duel_moon"}
    MECHS = [M("blow", "Falling Leaf", every=5, first=3, at="tank", turns=2, power=1.25, answer="defensive cooldown")]
    COUNTER, DRAW, CRESCENT, BLED, ONE = 0.42, 0.8, 0.34, 0.04, 0.85
    NORMAL = {"counter": COUNTER, "draw": DRAW, "crescent": CRESCENT, "bled": BLED, "one": ONE}
    ATLAS = (("Three Forms", "He shows you what's coming a turn ahead, and it's one of three."),
             ("Water Standing Still", "Don't attack him. Whoever does takes {dmg:counter} damage back, and it does nothing to him. Heal, or brace, or hit somebody else's nerves."),
             ("Drawn Before You Saw It", "He goes for whoever has the most health, for {dmg:draw} damage, halved if they're braced."),
             ("Crescent", "The front row and then the back row, for {dmg:crescent} damage, and they bleed for {dmg:bled} a turn for 3 turns."),
             ("By Moonlight", "Below 40% health it's two forms one after the other. Every 6 turns he puts everything into the one cut: {dmg:one} damage to everyone, halved if they're braced."))
    WATER, QUICK, MOON = "still water", "quick draw", "crescent"

    def begin(self):
        self.next, self.now, self.side = self.QUICK, None, "front"
        self.keep = self.boss.current_health
        self._show()

    def on_phase(self, phase):
        if phase >= 3:
            self.boss._looks_like = "Kagemori by Moonlight"

    def _show(self):
        self.track("His next form", [self.WATER, self.QUICK, self.MOON], at=[self.WATER, self.QUICK, self.MOON].index(self.next), bad=(0,) if self.now == self.WATER else ())

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if self.now == self.WATER and self.attacker(actor, ability, target, ok) and self.boss.is_alive():
            self.boss.current_health = max(self.boss.current_health, self.keep)
            self.hit(actor, self.set_damage(self.COUNTER))
            self.say_next("counter", f"He's gone as still as water. {actor.name}'s sword goes in, and it comes out again as his.", f"{actor.name} ought to have waited.", f"\"No,\" says Kagemori, and {actor.name} sits down.")

    def attacker(self, actor, ability, target, ok):
        from combat.encounters.base import is_offensive
        return self.aimed(ability, target, ok) and actor in self.allies() and is_offensive(ability)

    def tick(self, actor):
        super().tick(actor)
        if self.now != self.WATER:
            self.keep = self.boss.current_health

    def _do(self, form):
        if form == self.QUICK:
            t = max(self.people(), key=lambda a: a.current_health, default=None)
            if t is not None:
                self.strike(t, self.DRAW)
                self.say_next("draw", f"There's a click. That's him putting it away again. Then {t.name} feels it.", f"Click. {t.name} looks down.", f"He's behind {t.name}, and he's wiping the blade.")
        elif form == self.MOON:
            for a in [a for a in self.people() if _row(a) == self.side]:
                self.strike(a, self.CRESCENT)
                self.effect_on(a, "hu_bled", "Crescent", 3, kind="dot", potency=self.set_damage(self.BLED), school="physical", dispel="bleed")
            self.side = "back" if self.side == "front" else "front"
        else:
            self.keep = self.boss.current_health

    def sig(self):
        due = self.tele_due("one") if self.telegraphed("one") else None
        if due:
            self.now = None
            self.hit_all(self.ONE, "physical", braced_halves=True)
            self.say_next("one", "It's only the one cut. It goes across the whole of the island, and the grass falls over a moment after.", "One cut. Even the moon's got a line in it.")
            return True
        self.now = self.next
        self._do(self.now)
        if self.phase >= 3:
            self._do(random.choice((self.QUICK, self.MOON)))
            if self.every(6, 2):
                self.telegraph("one", None, 2, "He's put both of his hands on it: everybody brace")
        last = self.next
        self.next = random.choice([f for f in (self.WATER, self.QUICK, self.MOON) if f != last])
        self._show()
        if self.now == self.WATER:
            warn(self.engine, "hu_water", "Water Standing Still: don't attack him", 1)
        else:
            unwarn(self.engine, "hu_water")
        return self.now == self.WATER

    def end(self, victory):
        unwarn(self.engine, "hu_water")
        super().end(victory)
        if victory:
            self.say("\"Oh,\" says Kagemori. He looks at his own hands. He's smiling, he can't help it. \"So *that's* what it's like.\" The sword goes into the grass, and he goes down next to it, and he puts his hat back on.")

    def hint(self, out):
        super().hint(out)
        if self.now == self.WATER:
            out["hold"] = "attack"
        if self.next == self.QUICK:
            t = max(self.people(), key=lambda a: a.current_health, default=None)
            out["defend"] += [t] if t is not None else []


# ====================================================================== 5. Amberis, the Hive Queen
@boss("Amberis, the Hive Queen")
class Amberis(Hunt):
    """She's as gold as the barley, and she thinks that you're either a flower or a wasp."""
    OPEN = "The whole field hums. Then it stops, and something stands up out of the barley that's gold, and striped, and wearing a crown that she's grown herself. She looks you over. She's trying to work out where the petals are."
    PHASES = (0.66, 0.3)
    PHASE_LINES = ("She stamps. All along the furrow, things begin to knock on the insides of their eggs.", "\"*Mine,*\" says the whole field. It's the only word they've got. They've been saving it.")
    SCENES = {1: "hu_barley", 2: "hu_barley_swarm", 3: "hu_barley_royal"}
    MECHS = [M("blow", "Length of the Sting", every=4, first=2, at="tank", turns=2, power=1.1, school="nature", answer="defensive cooldown"), M("stack", "Venom, Honeyed", every=4, first=3, at="tank", cap=4, power=0.035, school="nature", dispel="poison")]
    EGG, HATCH, DRONE, STUCK, DRIP, POLLEN, RAGE = 0.018, 3, 0.02, 0.022, 0.06, 0.07, 8
    NORMAL = {"egg": EGG, "hatch": HATCH, "drone": DRONE, "stuck": STUCK, "drip": DRIP, "pollen": POLLEN, "rage": RAGE}
    ATLAS = (("Knocking From Inside", "Every 6 turns she lays 3 Nest Eggs with {hp:egg} health each. Any that are left after {v:hatch} turns hatch into Drones of Amberis, with {hp:drone} health each."),
             ("Stuck Fast in Honey", "Every 7 turns 1 person's stuck. They can't act, and they take {dmg:drip} Nature damage a turn, until the party's done {hp:stuck} damage to her or 3 turns have gone."),
             ("Covered in Pollen", "1 person's always got the pollen on, and every drone goes for them for {dmg:pollen} damage a turn. It moves on to somebody else every 4 turns."),
             ("Royal Rage", "Below 30% health she deals {v:rage}% more damage for every drone that's alive, and she lays every 4 turns."))

    def begin(self):
        self.eggs, self.pollen, self.stuck = {}, None, None
        self._dust()

    def _dust(self):
        if self.pollen is not None:
            self._strip(self.pollen, "hu_pollen")
        self.pollen = self.pick([a for a in self.people() if a is not self.pollen] or self.people())
        if self.pollen is not None:
            self.effect_on(self.pollen, "hu_pollen", "Covered in Pollen", 9)

    def _drones(self):
        return [m for m in self.adds("drone") if m.is_alive()]

    def sig(self):
        for m in list(self.eggs):
            if not m.is_alive():
                self.eggs.pop(m)
                continue
            self.eggs[m] -= 1
            if self.eggs[m] <= 0:
                self.eggs.pop(m)
                m.current_health = 0
                self.summon("Drone of Amberis", 1, role="drone", hp=self.DRONE, damage=0.3, row="front")
                self.say_next("hatch", "One of them's out. It shakes itself, and it looks for the pollen.", "Another one's hatched.")
        n = len(self._drones())
        if self.pollen is None or not self.pollen.is_alive() or self.turns % 4 == 0:
            self._dust()
        if n and self.pollen is not None:
            self.strike(self.pollen, self.POLLEN * n)
        self._strip(self.boss, "hu_rage")
        if self.phase >= 3 and n:
            self.effect_on(self.boss, "hu_rage", f"Royal Rage x{n}", 99, kind="buff", stat_mods={"damage_dealt_pct": self.RAGE * n})
        if self.stuck is not None:
            who, left, was = self.stuck
            if not who.is_alive() or left <= 1 or was - self.boss.current_health >= self.boss.max_health * self.STUCK:
                self._strip(who, "hu_stuck")
                self.stuck = None
                self.say_next("free", f"{who.name} comes loose with a noise like a boot out of a bog.", f"{who.name}'s out, and very sticky.")
            else:
                self.stuck = (who, left - 1, was)
                self.strike(who, self.DRIP, "nature")
        elif self.every(7, 3):
            t = self.pick(self.others())
            if t is not None:
                self.stuck = (t, 3, self.boss.current_health)
                self.effect_on(t, "hu_stuck", "Stuck Fast in Honey", 9, is_stun=True)
                self.say_next("stuck", f"{t.name}'s Stuck Fast in Honey, up to the elbows.", f"Down comes another comb, and {t.name}'s under it.")
        if self.every(4 if self.phase >= 3 else 6, 1):
            for m in self.summon("Nest Egg", 3, role="egg", hp=self.EGG, damage=0.0, row="back"):
                self.eggs[m] = self.HATCH
            self.say_next("lay", "She lays three, very neatly, in a row. Something's Knocking From Inside them already.", "Three more eggs.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.eggs if m.is_alive()] + self._drones()


# ====================================================================== 6. Cindrak, the Comet Drake
@boss("Cindrak, the Comet Drake")
class Cindrak(Hunt):
    """He's been round the sun so often that he's cold at one end."""
    OPEN = "One of the stars has been getting bigger all evening. It's got a tail. It's got *wings.* It comes in low over the Bare Point with a long tearing noise, and it lands, and all of the stone it's standing on goes white, and then red."
    PHASE_LINES = ("He rears up, and he sings one note at the sky, and something up there turns its head.", "Every star over Kongsfall's moving.")
    SCENES = {1: "hu_comet", 2: "hu_comet_falling", 3: "hu_comet_all"}
    MECHS = [M("blow", "Bite With a Long Run at It", every=4, first=2, at="tank", turns=2, power=1.2, answer="defensive cooldown"), M("spread", "Cinders That Won't Go Out", every=6, first=3, power=0.05, dispel="magic", school="fire")]
    HOT, COLD, STAR, LAND, PIECES, GROUND = 0.12, 0.12, 0.05, 0.95, 0.25, 0.035
    NORMAL = {"hot": HOT, "cold": COLD, "star": STAR, "land": LAND, "pieces": PIECES, "ground": GROUND}
    ATLAS = (("Hot at One End", "Every turn the row at his head takes {dmg:hot} Fire damage, and the row at his tail takes {dmg:cold} Frost damage. He turns round every 3 turns."),
             ("Something's Falling", "Every 6 turns a star starts to fall, with {hp:star} health, and it lands 3 turns later: {dmg:land} Fire damage to everyone, halved if they're braced. Break it up first and it's only pieces, for {dmg:pieces}."),
             ("Where It Landed", "Every star that lands whole leaves the ground alight: {dmg:ground} Fire damage to everyone a turn for the rest of the fight, and more for each one."),
             ("Every Star", "Below 66% health they fall every 5 turns, and below 33% it's 2 at a time."))

    def begin(self):
        self.head, self.stars, self.craters = "front", {}, 0
        self._show()

    def _show(self):
        self.track("The row at his head", ["front", "back"], at=0 if self.head == "front" else 1)

    def sig(self):
        for a in self.people():
            self.strike(a, self.HOT if _row(a) == self.head else self.COLD, "fire" if _row(a) == self.head else "frost")
        if self.craters:
            self.hit_all(self.GROUND * self.craters, "fire")
        for m in list(self.stars):
            if not m.is_alive():
                self.stars.pop(m)
                self.hit_all(self.PIECES, "fire", braced_halves=True)
                self.say_next("pieces", "It comes apart, and it comes down on you as gravel.", "That's another one in pieces.")
                continue
            self.stars[m] -= 1
            if self.stars[m] <= 0:
                self.stars.pop(m)
                m.current_health = 0
                self.craters += 1
                self.hit_all(self.LAND, "fire", braced_halves=True)
                self.say_next("land", "It lands. There isn't a noise. There's only everybody lying down.", "Another one's down, and the ground's on fire.")
        if self.stars:
            left = min(self.stars.values())
            warn(self.engine, "hu_star", "Something's Falling: break it up", left)
        else:
            unwarn(self.engine, "hu_star")
        if self.turns % 3 == 0:
            self.head = "back" if self.head == "front" else "front"
            self._show()
            self.say_next("turn", "He turns round, and all of you find out what's at the other end.", "Round he goes again.")
        if self.every(6 if self.phase == 1 else 5, 2):
            for m in self.summon("Piece of the Sky", 2 if self.phase >= 3 else 1, role="star", hp=self.STAR * (0.6 if self.phase >= 3 else 1), damage=0.0, row="back"):
                self.stars[m] = 3
            self.say_next("star", "One of them's let go. Something's Falling.", "Here comes another one.", "Look up!")
        return False

    def end(self, victory):
        unwarn(self.engine, "hu_star")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        out["focus"] += [m for m in self.stars if m.is_alive()]


# ====================================================================== 7. Brannok and Surtrek
@boss("Brannok of the Lava")
class Brothers(Hunt):
    """Brannok's the hot one, and Surtrek's what's left after. They haven't spoken for a thousand years, and they won't hear a word against each other."""
    OPEN = "The two chimneys go out. Then something climbs up out of the one, and something else climbs up out of the other, and they look at each other across the valley. \"*You,*\" says Brannok. \"After you,\" says Surtrek. They both turn round and look at you."
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"He hit you,\" says Brannok. \"I noticed,\" says Surtrek.", "\"Together?\" says Surtrek. \"Go on, then,\" says Brannok. It's the first thing that they've agreed about since the mountain.")
    SCENES = {1: "hu_ridge", 2: "hu_ridge_lava", 3: "hu_ridge_both"}
    MECHS = [M("blow", "Fist Full of Mountain", every=4, first=2, at="tank", turns=2, power=1.2, school="fire", answer="defensive cooldown")]
    APART, CROSS, LAVA, ASH, BOTH, GRACE, BACK = 0.12, 25, 0.1, 0.1, 0.42, 2, 0.3
    NORMAL = {"apart": APART, "cross": CROSS, "lava": LAVA, "ash": ASH, "both": BOTH, "grace": GRACE, "back": BACK}
    ATLAS = (("Keep Them Level", "There are two of them, and each has got his own health. If one's more than {pct:apart} behind the other then the other's furious, and deals {v:cross}% more damage until they're level again."),
             ("Hot Underfoot", "Brannok puts lava under the front row: {dmg:lava} Fire damage a turn."), ("Can't See Your Hand", "Surtrek puts ash over the back row: {dmg:ash} Shadow damage a turn, and 40 less Hit Rating."),
             ("Between the Two of Them", "Below 60% health, every 5 turns they clap hands with everybody in the middle: {dmg:both} Fire damage to everyone, halved if they're braced."),
             ("Not Without My Brother", "When one of them falls you've got {v:grace} turns to put the other one down. If you don't, he pulls his brother up again with {pct:back} of his health."))

    def begin(self):
        made = self.summon("Surtrek of the Ash", 1, role="twin", hp=1.0, damage=0.75, row="front")
        self.twin = made[0] if made else None
        for m in made:
            m._drawn_big = True
        self.alone, self.out = 0, False
        self._lvl()

    def _share(self, m):
        return max(0, m.current_health) / max(1, m.max_health) if m is not None else 0

    def _lvl(self):
        self.track("Health", [f"Brannok {self._share(self.boss):.0%}", f"Surtrek {self._share(self.twin):.0%}"], at=0 if self._share(self.boss) >= self._share(self.twin) else 1, bad=())

    def not_over(self):
        """Brannok's down. He isn't out until Surtrek is."""
        if self.twin is None or not self.twin.is_alive() or self.out:
            return False
        self.boss.current_health, self.boss.is_defeated = 1, False
        if not self.alone:
            self.alone = self.GRACE + 1
            self.effect_on(self.boss, "hu_fallen", "On His Knees", 9, kind="buff", stat_mods={"damage_taken_pct": -1.0})
            self.say("Brannok goes down on his knees, and he goes black. \"*Brother,*\" says Surtrek. Quick, before he gets to him!")
        return True

    def tick(self, actor):
        super().tick(actor)
        if self.twin is None:
            return
        if not self.twin.is_alive() and self.boss.is_alive():
            if self.alone and self.boss.current_health <= 1:
                self.out = True
                self.boss.current_health = 0
                self.say("They go down together, with their heads on each other's shoulders. It'll be a thousand years before either of them mentions it.")
            elif not self.alone:
                self.alone = self.GRACE + 1
                self.say("Surtrek blows away. \"I can still *hear* you,\" says Brannok, and he's scraping him up off the ground with both hands. Quick!")
        self._lvl()

    def sig(self):
        if self.alone:
            self.alone -= 1
            if self.alone <= 0:
                up, line = (self.boss, "Brannok") if self.boss.current_health <= 1 else (self.twin, "Surtrek")
                if up is self.boss:
                    self._strip(self.boss, "hu_fallen")
                elif not self.twin.is_alive():
                    made = self.summon("Surtrek of the Ash", 1, role="twin", hp=1.0, damage=0.75, row="front")
                    up = self.twin = made[0] if made else self.twin
                    up._drawn_big = True
                up.current_health = max(up.current_health, int(up.max_health * self.BACK))
                self.say(f"Not Without My Brother. {line}'s got a hand to hold on to, and he gets up.")
        if self.boss.current_health <= 1:
            return True
        a, b = self._share(self.boss), self._share(self.twin)
        for m, mine, his in ((self.boss, a, b), (self.twin, b, a)):
            self._strip(m, "hu_cross")
            if m.is_alive() and mine - his > self.APART and not self.alone:
                self.effect_on(m, "hu_cross", "Furious", 99, kind="buff", stat_mods={"damage_dealt_pct": self.CROSS})
        for p in self.people():
            if _row(p) == "front":
                self.strike(p, self.LAVA, "fire")
            elif self.twin is not None and self.twin.is_alive():
                self.strike(p, self.ASH, "shadow")
                self.effect_on(p, "hu_ash", "Can't See Your Hand", 2, stat_mods={"hit_rating": -40})
        if self.phase >= 2 and self.every(5, 2) and self.twin is not None and self.twin.is_alive():
            self.telegraph("clap", None, 2, "Between the Two of Them: everybody brace")
        due = self.tele_due("clap") if self.telegraphed("clap") else None
        if due:
            self.hit_all(self.BOTH, "fire", braced_halves=True)
            self.say_next("clap", "They clap hands, once, and you're Between the Two of Them.", "They do it again. They've got quite good at it.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        if self.twin is not None and self.twin.is_alive():
            if self.boss.current_health <= 1 or self._share(self.twin) > self._share(self.boss) + 0.02:
                out["focus"].append(self.twin)
            else:
                out["leave"] = out.get("leave", []) + [self.twin]


# ====================================================================== 8. Mahagan, and Kesara
@boss("Mahagan the War Elephant")
class Mahagan(Hunt):
    """He's forty years old and he's tired of it. She isn't."""
    OPEN = "It's an elephant. It's got a red castle on its back and gold on its tusks, and there's a woman standing up on top of it with a spear. \"*Forward!*\" says Kesara. The elephant sighs, and he comes forward."
    PHASES = (0.5, 0.2)
    PHASE_LINES = ("Mahagan stops. He folds his front legs, and then his back ones, and he lies down, and that's that. \"*Up!*\" says Kesara. He shuts his eyes. She jumps down off him with her spear in her hand, and she doesn't look at him.", "\"I took nine cities,\" says Kesara, \"and I'm not going to stop at a *field.*\"")
    SCENES = {1: "hu_steppe", 2: "hu_steppe_red", 3: "hu_steppe_dusk"}
    MECHS = [M("doom", "Tusk and Tusk", phase=1, every=5, first=2, at="other", turns=2, power=0.95, spill=0.3), M("blow", "Point of the Long Spear", phase=2, every=4, first=1, at="tank", turns=2, power=1.3, answer="defensive cooldown")]
    HOWDAH, TRAMPLE, VOLLEY, MARK, FLURRY = 0.07, 0.4, 0.3, 0.12, 0.3
    NORMAL = {"howdah": HOWDAH, "trample": TRAMPLE, "volley": VOLLEY, "mark": MARK, "flurry": FLURRY}
    ATLAS = (("Castle on His Back", "There's a Red Howdah with {hp:howdah} health. While it's up there are archers in it, and 2 people take {dmg:volley} damage every other turn."),
             ("Doesn't Stop for Rows", "Every 4 turns he winds up and runs down a whole row: {dmg:trample} damage, halved if they're braced. It's always the row that did him the most damage."),
             ("She Fights on Foot", "At 50% health he lies down, and it's Kesara. Every turn she marks 1 person with a spear, for {dmg:mark} damage a turn until somebody hits her harder than anybody else did."),
             ("Nine Cities", "Below 20% health she throws 3 times a turn, for {dmg:flurry} damage each, at whoever's nearest to falling."))

    def begin(self):
        self.summon("Red Howdah", 1, role="howdah", hp=self.HOWDAH, damage=0.0, row="back")
        self.done, self.last, self.mark = {"front": 0, "back": 0}, self.boss.current_health, None

    def on_phase(self, phase):
        if phase == 2:
            self.clear_adds_of("howdah")
            self.boss._looks_like = self.boss._called = "Kesara the Warlord"
            self.effect_on(self.boss, "hu_foot", "On Foot", 999, kind="buff", stat_mods={"haste": 15})

    def tick(self, actor):
        super().tick(actor)
        lost, self.last = max(0, self.last - self.boss.current_health), self.boss.current_health
        if actor in self.people():
            self.done[_row(actor)] = self.done.get(_row(actor), 0) + lost
            if self.mark is not None and lost >= self.boss.max_health * 0.02:
                self._strip(self.mark, "hu_mark")
                self.mark = None

    def sig(self):
        if self.phase == 1:
            due = self.tele_due("run") if self.telegraphed("run") else None
            if due:
                for a in [a for a in self.people() if _row(a) == self.way]:
                    self.strike(a, self.TRAMPLE)
                self.say_next("run", f"He goes Right Over the {self.way} row. He does pick his feet up a bit.", f"Over the {self.way} row he goes.")
                self.done = {"front": 0, "back": 0}
                return True
            if self.every(4, 2) and not self.telegraphed("run"):
                self.way = max(self.done, key=self.done.get)
                self.telegraph("run", None, 2, f"Doesn't Stop for Rows: the {self.way} row braces")
            if self.adds("howdah") and self.turns % 2:
                for a in random.sample(self.people(), min(2, len(self.people()))):
                    self.strike(a, self.VOLLEY)
            return False
        if self.mark is not None and self.mark.is_alive():
            self.strike(self.mark, self.MARK)
        else:
            self.mark = self.pick(self.others(healer=True))
            if self.mark is not None:
                self.effect_on(self.mark, "hu_mark", "Marked by Kesara", 9)
        if self.phase >= 3:
            for _ in range(3):
                t = min(self.people(), key=lambda a: a.current_health / max(1, a.health), default=None)
                if t is not None:
                    self.strike(t, self.FLURRY)
        return False

    def end(self, victory):
        super().end(victory)
        if victory:
            self.say("Kesara sits down in the grass, all at once. After a bit a trunk comes over her shoulder, and it takes the spear out of her hand, and it puts it down a good way off.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("howdah")


# ====================================================================== 9. Skagrath the Kraken
@boss("Skagrath the Kraken")
class Skagrath(Hunt):
    """He's got hold of the ship. He's only curious. He's never seen what's inside one."""
    OPEN = "The ship stops. There's nothing up here to stop on. Then an arm comes over the rail, as thick as a mast, and it feels along the deck, and it finds the galley, and it takes the lid off the soup."
    PHASES = (0.6, 0.28)
    PHASE_LINES = ("The ship tips, and an eye as big as a cartwheel comes up level with the deck, and has a proper look.", "He's lost his temper with it. He's going to have it open.")
    SCENES = {1: "hu_deck", 2: "hu_deck_ink", 3: "hu_deck_storm"}
    MECHS = [M("blow", "Arm Like a Mast", every=4, first=2, at="tank", turns=2, power=1.25, answer="defensive cooldown"), M("cast", "Faceful of Ink", every=6, first=4, effect="aoe", power=0.42, school="shadow", window=2)]
    ARMS, ARM, HULL, GOES, HOLD, SPIN = 2, 0.024, 8, 1.0, 0.09, 0.16
    NORMAL = {"arms": ARMS, "arm": ARM, "hull": HULL, "goes": GOES, "hold": HOLD, "spin": SPIN}
    ATLAS = (("Boards Off the Hull", "The ship's got {v:hull} boards. Every turn, each arm that's holding on to her pulls 1 off. When they're gone everyone takes {dmg:goes} damage, halved if they're braced, and the crew nails 5 back on."),
             ("One Arm After Another", "Every 4 turns {v:arms} more arms come over the side, with {hp:arm} health each. The first of them picks somebody up: they can't act, and they take {dmg:hold} damage a turn, until you've cut it off."),
             ("Turned Right Round", "Below 60% health the whole ship's turning: every 5 turns 2 people are thrown into the other row, and everyone takes {dmg:spin} damage."),
             ("Have It Open", "Below 28% health it's 3 arms at a time."))

    def begin(self):
        self.boards, self.held = self.HULL, {}
        self._more()
        self._show()

    def _show(self):
        self.track("Boards left", [str(i) for i in range(1, self.HULL + 1)], at=self.boards - 1, bad=range(0, 2))

    def _arms(self):
        return [m for m in self.adds("arm") if m.is_alive()]

    def _more(self):
        made = self.summon("Arm of Skagrath", self.ARMS + (self.phase >= 3), role="arm", hp=self.ARM, damage=0.0, row="front")
        t = self.pick([a for a in self.others() if a not in self.held.values()])
        if made and t is not None and self.turns:
            self.held[made[0]] = t
            self.effect_on(t, "hu_held", "Picked Up", 9, is_stun=True)
            self.say_next("arm", f"One Arm After Another. One of them's got {t.name}, and it's holding them up to the light.", f"Another arm's got {t.name}.", f"Up goes {t.name}.")

    def tick(self, actor):
        super().tick(actor)
        for m in [m for m in self.held if not m.is_alive()]:
            who = self.held.pop(m)
            self._strip(who, "hu_held")

    def sig(self):
        for m, a in list(self.held.items()):
            if a.is_alive():
                self.strike(a, self.HOLD)
            else:
                self.held.pop(m)
        self.boards -= len(self._arms())
        if self.boards <= 0:
            self.boards = 5
            self.hit_all(self.GOES, "physical", braced_halves=True)
            self.say_next("goes", "The side goes out of her. There's a great deal of sky where the wall was, and somebody's shouting for nails.", "She's open again! Get some boards on that!")
        self._show()
        if self.every(4, 0):
            self._more()
        if self.phase >= 2 and self.every(5, 2):
            from combat.encounters.longfall import swap
            for a in random.sample(self.people(), min(2, len(self.people()))):
                swap(self, a, 2, "Thrown Across")
            self.hit_all(self.SPIN, "physical", braced_halves=True)
            self.say_next("spin", "He turns her round, to see if there's anything on the other side.", "She's Turned Right Round again.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += list(self.held) + [m for m in self._arms() if m not in self.held]
