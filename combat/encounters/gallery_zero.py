"""
GALLERY ZERO, the Underdark raid (tools/build_gallery_zero.py, claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: raids "should feel a lot more epic than a dungeon", and "even trash mobs have abilities. Just like any
good rpg". So every boss here is a proper fight with one signature
of its own, and at two thirds and one third of its health one short phase (combat/encounters/raid.py) with one job.

  Overseer Sannoreth   SEALED IN CRYSTAL: she seals someone in a block of crystal. Break it before it closes.
                       Short phase, BACK TO WORK: kill her crew before they bring the roof down.
  The Counterpart      GROWN COPIES: it grows a crystal copy of one of you, which hardens every turn it's left.
                       Short phase, TWO HALVES: bring both halves down close together.
  The Hinge            THE DOOR BREATHES: every few turns, and each breath is harder than the last.
                       Short phase, SHUT THE DOOR: which starts the breaths over.

The trash: the Foreman drives his diggers (he hits harder while they stand), the Lattice Warden throws spells back, an
Echo Shard rings with the last spell cast near it, Mosaic Sentinels come in pairs and the survivor of a pair rages, an
Unfinished Thing gets stronger every turn until it's finished, a Breach Hound goes for whoever's healing, an
Antechamber Keeper wards its friends, and the Doorwatch Colossus is a fight of its own.

Lines say what happens, plainly.
"""
import random

from combat.encounters import boss
from combat.encounters.base import healer_of, tank_of, warn, unwarn
from combat.encounters.patterns import M, Patterned
from combat.encounters.raid import RaidBoss, RaidTrash


class GalleryBoss(RaidBoss):
    """Gallery Zero's bosses."""


class GalleryTrash(RaidTrash):
    RAID = "gallery_zero"


def steady(enc):
    """The raid's elites can't be stunned, like its bosses (status_effects refuses a boss every stun): a stun-locked
    Colossus was a free fight in the sims."""
    enc.effect_on(enc.boss, "gz_steady", "Unshakeable", 999, kind="buff", stat_mods={"cc_immune": 1})


# ====================================================================== the bosses
@boss("Overseer Sannoreth")
class OverseerSannoreth(GalleryBoss):
    OPEN = ("Overseer Sannoreth turns from the wall she's half grown into. \"Survey's still open,\" she says. "
            "\"Everybody back to work.\"")
    PHASE_LINES = ("The wall takes Sannoreth back in up to the neck. Her old crew climb out of the rubble and start "
                   "on the roof props.",
                   "The crystal closes over Sannoreth's face, and she stops talking. Her crew don't need telling.")
    MECHS = [M("blow", "Pick to the Chest", every=4, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("stack", "Crystal Creep", every=4, first=3, at="other", cap=4, power=0.035, school="arcane",
               dispel="magic"),
             M("row", "Wall Collapse", every=5, turns=2, power=0.5),
             M("ramp", "The Wall Takes Her", phase=3, per=6, cap=6),
             M("soak", "The Seam Gives Way", every=6, turns=2, power=1.6, school="arcane")]
    SHORT = {"name": "Back to Work", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Cracked Open",
             "job": "kill the diggers before they bring the roof down"}
    DIGGERS, DIGGER_HP, ROOF = 4, 0.025, 0.2
    SEAL_EVERY, SEAL_TURNS, SEAL_HP, SEAL_CRUSH = 6, 3, 0.03, 1.0
    NORMAL = {"seal_every": SEAL_EVERY, "seal_turns": SEAL_TURNS, "seal_hp": SEAL_HP, "crush": SEAL_CRUSH,
              "diggers": DIGGERS, "roof": ROOF, "digger_hp": DIGGER_HP}
    ATLAS = (("Sealed in Crystal", "Every {v:seal_every} turns, grows a block of crystal round a party member who "
                                   "isn't the tank. They can't act. It has {hp:seal_hp} health. If it isn't broken in "
                                   "{turns:seal_turns}, it deals {dmg:crush} Arcane damage to them."),
             ("Back to Work", "At 66% and 33% health, for 3 turns, she does nothing and takes 80% less damage while "
                              "{v:diggers} Hollowed Diggers with {hp:digger_hp} health each work on the roof. Each "
                              "digger alive at the end deals {dmg:roof} damage to everyone. If they all die in time, "
                              "she takes 30% more damage for 2 turns."))

    def begin(self):
        self.sealed = None          # (ally, the seal add, turns left)

    def _free(self, note=None):
        ally, seal, _left = self.sealed
        self.sealed = None
        self._strip(ally, "gz_sealed")
        unwarn(self.engine, "gz_seal")
        if seal.is_alive():
            seal.current_health = 0
        if note and ally.is_alive():
            self.say(note)

    def on_phase(self, phase):
        if self.sealed:
            self._free(f"The crystal round {self.sealed[0].name} crumbles as she lets go of it.")
        self.start_short()

    def short_start(self):
        self.summon("Hollowed Digger", self.DIGGERS, role="crew", hp=self.DIGGER_HP, damage=0.6, row="front")

    def short_done(self):
        return not self.adds("crew")

    def short_won(self):
        self.say("The last digger drops, and the crystal round Sannoreth splits from top to bottom.")

    def short_failed(self):
        left = len(self.adds("crew"))
        self.hit_all(self.ROOF * left, "physical", braced_halves=True)
        self.clear_adds()
        self.say(f"Back to Work: {left} of the crew got their props out, and the roof comes down on everyone.")

    def tick(self, actor):
        super().tick(actor)
        if self.sealed and (not self.sealed[1].is_alive() or not self.sealed[0].is_alive()):
            self._free(f"The crystal round {self.sealed[0].name} shatters, and they stagger out.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("seal") + self.adds("crew")

    def sig(self):
        if self.sealed:
            ally, seal, left = self.sealed
            if left <= 1:
                self._free()
                dealt = self.hit(ally, self.set_damage(self.SEAL_CRUSH), "arcane")
                self.say(f"Sealed in Crystal closes all the way round {ally.name} and crushes them ({dealt}).")
            else:
                self.sealed = (ally, seal, left - 1)
        if self.sealed is None and self.every(self.SEAL_EVERY, 3):
            tank, healer = tank_of(self.engine), healer_of(self.engine)
            # never the tank, and never the healer: she can't shut down the two people keeping everyone alive
            pool = [a for a in self.allies() if a is not tank and a is not healer] or self.allies()
            if pool:
                ally = random.choice(pool)
                made = self.summon("Crystal Seal", 1, role="seal", hp=self.SEAL_HP, damage=0.0, row="front")
                if made:
                    seal = made[0]
                    seal.name = f"Crystal round {ally.name}"
                    self.effect_on(ally, "gz_sealed", "Sealed in Crystal", 99, is_stun=True)
                    self.sealed = (ally, seal, self.SEAL_TURNS)
                    warn(self.engine, "gz_seal", f"Sealed in Crystal: {ally.name} is crushed in "
                         f"{self.SEAL_TURNS} turns unless the crystal breaks", self.SEAL_TURNS, ally)
                    self.say(f"Sannoreth drives her pick into the floor at {ally.name}'s feet, and crystal grows up "
                             f"round them.")
                    return True
        return False


@boss("The Counterpart")
class TheCounterpart(GalleryBoss):
    OPEN = "The Counterpart turns its blank face toward you, and you see yourselves in it."
    PHASE_LINES = ("The Counterpart splits down its middle, and both halves stand up.",
                   "The Counterpart splits again. Every facet of it shows a different one of you.")
    MECHS = [M("blow", "Facet Edge", every=4, at="tank", turns=2, power=0.85, school="arcane",
               answer="defensive cooldown"),
             M("spread", "Refraction", every=4, power=0.04, school="arcane", dispel="magic"),
             M("cast", "Symmetry", every=5, first=5, effect="aoe", power=0.55, school="arcane", window=2),
             M("timer", "Every Face at Once", phase=3, after=4, per=8, cap=6),
             M("soak", "All of You at Once", every=7, turns=2, power=1.5, school="arcane")]
    SHORT = {"name": "Two Halves", "turns": 5, "guard": 0.9, "reward": 0.3, "open": "Missing a Piece",
             "job": "bring both halves down within 2 turns of each other"}
    HALF_HP, HALF_GRACE, HALF_MEND, HALF_BURST = 0.05, 2, 0.04, 0.6
    COPY_EVERY, COPY_HP, HARDEN_AFTER, HARDEN_CAP = 7, 0.045, 2, 5
    NORMAL = {"copy_every": COPY_EVERY, "copy_hp": COPY_HP, "half_hp": HALF_HP, "mend": HALF_MEND,
              "burst": HALF_BURST, "cap": HARDEN_CAP}
    ATLAS = (("Grown Copy", "Every {v:copy_every} turns, grows a crystal copy of a party member with {hp:copy_hp} "
                            "health. After 2 turns it hardens each turn, dealing 25% more damage and taking 10% less, "
                            "up to {v:cap} times."),
             ("Two Halves", "At 66% and 33% health, for up to 5 turns, it does nothing and takes 90% less damage "
                            "while its two halves fight you with {hp:half_hp} health each. If one half has been dead "
                            "for 2 turns, the other brings it back at half health. If both die, it takes 30% more "
                            "damage for 2 turns. If time runs out, each half left heals it for {pct:mend} of its "
                            "health and everyone takes {dmg:burst} Arcane damage."))

    def begin(self):
        self.copies = []            # [(copy, who it copies, turns standing)]
        self.alone = 0              # boss turns one half has stood without the other

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.alone = 0
        for side in ("Left", "Right"):
            for m in self.summon("Grown Copy", 1, role="half", hp=self.HALF_HP, damage=0.8, row="front"):
                m.name = f"{side} Half"

    def short_done(self):
        return not self.adds("half")

    def short_turn(self):
        up = self.adds("half")
        if len(up) != 1:
            self.alone = 0
            return
        self.alone += 1
        if self.alone >= self.HALF_GRACE:
            self.alone = 0
            other = "Right" if up[0].name.startswith("Left") else "Left"
            for m in self.summon("Grown Copy", 1, role="half", hp=self.HALF_HP, damage=0.8, row="front"):
                m.name = f"{other} Half"
                m.current_health = m.max_health // 2
            self.say(f"Two Halves: the {up[0].name} reaches into the dust and pulls the other one back up.")

    def short_won(self):
        self.say("Both halves are down. What closes up again has a hole through the middle.")

    def short_failed(self):
        left = len(self.adds("half"))
        self.boss.heal(int(self.boss.max_health * self.HALF_MEND * left))
        self.clear_adds()
        self.hit_all(self.HALF_BURST, "arcane", braced_halves=True)
        self.say("Two Halves become one again, and the slam of it goes through everyone.")

    def hint(self, out):
        super().hint(out)
        halves = self.adds("half")
        if halves:                                    # evenly: whichever has the most left
            out["focus"] += [max(halves, key=lambda e: e.current_health)]
        else:
            out["focus"] += self.adds("copy")

    def sig(self):
        alive = []
        for copy, who, age in self.copies:
            if not copy.is_alive():
                continue
            age += 1
            if age > self.HARDEN_AFTER:
                n = min(self.HARDEN_CAP, age - self.HARDEN_AFTER)
                self.effect_on(copy, "gz_hardened", f"Hardened x{n}", 99, kind="buff",
                               stat_mods={"damage_dealt_pct": 25 * n, "damage_taken_pct": -0.1 * n})
                self.say(f"The copy of {who} hardens ({n}).")
            alive.append((copy, who, age))
        self.copies = alive
        if not alive:
            unwarn(self.engine, "gz_copy")
        if self.every(self.COPY_EVERY, 3):
            pool = self.allies()
            if pool:
                who = random.choice(pool)
                made = self.summon("Grown Copy", 1, role="copy", hp=self.COPY_HP, damage=0.8, row="front")
                if made:
                    made[0].name = f"Copy of {who.name}"
                    self.copies.append((made[0], who.name, 0))
                    warn(self.engine, "gz_copy", f"Grown Copy of {who.name}: it hardens every turn it stands")
                    self.say(f"A crystal copy of {who.name} grows out of the Counterpart's back and steps down.")
                    return True
        return False


@boss("The Hinge")
class TheHinge(GalleryBoss):
    OPEN = "The Hinge straightens, and behind it the inner door shifts in its frame as if it's breathing."
    PHASE_LINES = ("The Hinge lets go of the door. It swings, and everything loose in the hall starts sliding "
                   "toward the gap.",
                   "The Hinge lets go again, and this time the door comes open wide enough to see past.")
    MECHS = [M("blow", "Bronze Knuckle", every=4, at="tank", turns=2, power=1.0, answer="defensive cooldown"),
             M("row", "Door-Slab Sweep", every=5, turns=2, power=0.5),
             M("hold", "Held at the Threshold", every=7, first=4, count=1, turns=1, power=0.15),
             M("summon", "The Mosaics Wake", phase=2, every=1, creature="Mosaic Sentinel", count=2, hp=0.035,
               damage=0.6),
             M("summon", "The Door Lets Go", phase=3, every=1, creature="Door-Kept", count=2, hp=0.03, damage=0.6),
             M("soak", "The Door Swings", every=6, turns=2, power=1.6)]
    SHORT = {"name": "Shut the Door", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Caught in the Frame",
             "job": "hit the open door until it swings shut"}
    DOOR_HP, DOOR_PULL, DOOR_BURST = 0.1, 0.14, 0.7
    BREATH_EVERY, BREATH_BASE, BREATH_GROWTH = 3, 0.12, 0.25
    NORMAL = {"breath_every": BREATH_EVERY, "breath": BREATH_BASE, "growth": BREATH_GROWTH, "door_hp": DOOR_HP,
              "pull": DOOR_PULL, "burst": DOOR_BURST}
    ATLAS = (("The Door Breathes", "Every {v:breath_every} turns, everyone takes {dmg:breath} Arcane damage. Each "
                                   "breath deals {pct:growth} more than the first did."),
             ("Shut the Door", "At 66% and 33% health, for 3 turns, it does nothing and takes 80% less damage while "
                               "the door stands open with {hp:door_hp} health. Everyone takes {dmg:pull} Arcane "
                               "damage each turn it's open. Shut it and The Door Breathes starts again from its first "
                               "breath, and the Hinge takes 30% more damage for 2 turns. If time runs out, everyone "
                               "takes {dmg:burst} Arcane damage and The Door Breathes gains 2 breaths."))

    def begin(self):
        self.breaths = 0

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.summon("The Open Door", 1, role="door", hp=self.DOOR_HP, damage=0.0, row="front")

    def short_done(self):
        return not self.adds("door")

    def short_turn(self):
        self.hit_all(self.DOOR_PULL, "arcane")
        self.say("The open door pulls at everyone.")

    def short_won(self):
        self.breaths = 0
        unwarn(self.engine, "gz_breath")
        self.say("The door slams with the Hinge's arm still in the frame, and the hall goes quiet.")

    def short_failed(self):
        self.clear_adds()
        self.breaths += 2
        self.hit_all(self.DOOR_BURST, "arcane", braced_halves=True)
        self.say("Nobody could shut the door. Something on the other side takes one long breath.")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("door")

    def sig(self):
        if self.every(self.BREATH_EVERY, 3):
            self.breaths += 1
            power = self.BREATH_BASE * (1 + self.BREATH_GROWTH * (self.breaths - 1))
            self.hit_all(power, "arcane")
            warn(self.engine, "gz_breath", f"The Door Breathes: breath {self.breaths}, and every breath is harder")
            self.say(f"The Door Breathes ({self.breaths}), and the pull of it hits everyone.")
        return False


# ====================================================================== the Doorwatch Colossus
@boss("Doorwatch Colossus")
class DoorwatchColossus(GalleryBoss):
    PHASES = ()

    def start(self):
        super().start()
        steady(self)

    MECHS = [M("blow", "Halberd Fall", every=4, at="tank", turns=2, power=0.8, answer="defensive cooldown"),
             M("row", "Halberd Sweep", every=5, turns=2, power=0.45),
             M("wall", "Door-Shield", every=6, first=4, power=-0.5, turns=2),
             M("soak", "The Door Comes Down", every=7, turns=2, power=1.3)]


# ====================================================================== the trash with a trick
@boss("Foreman Remnant")
class ForemanRemnant(GalleryTrash):
    ELITE = True
    MECHS = [M("adds", "Back to Work", creatures=("Hollowed Digger",), per=12)]


@boss("Lattice Warden")
class LatticeWarden(GalleryTrash):
    ELITE = True
    MECHS = [M("reflect", "The Lattice Answers", every=5, first=3, turns=2, power=0.12)]


@boss("Echo Shard")
class EchoShard(GalleryTrash):
    MECHS = [M("cast", "Echo of the Last Spell", every=4, first=2, effect="aoe", power=0.18, school="arcane",
               window=1)]


@boss("Unfinished Thing")
class UnfinishedThing(GalleryTrash):
    MECHS = [M("ramp", "Still Becoming", per=8, cap=8)]


@boss("Breach Hound")
class BreachHound(GalleryTrash):
    MECHS = [M("blow", "Breach Lunge", every=3, first=2, at="healer", turns=1, power=0.35, school="shadow",
               answer="it's going for the healer")]


@boss("Mosaic Sentinel")
class MosaicSentinel(GalleryTrash):
    """They come in pairs. The one left standing heals and rages."""
    MECHS = []
    ELITE = True

    def start(self):
        super().start()
        self.partners = [e for e in self.engine.enemies if e is not self.boss and e.name == self.boss.name]
        self.raged = False

    def tick(self, actor):
        super().tick(actor)
        if self.raged or not self.partners or not self.boss.is_alive():
            return
        if all(not p.is_alive() for p in self.partners):
            self.raged = True
            self.boss.heal(int(self.boss.max_health * 0.3))
            self.effect_on(self.boss, "gz_alone", "Last of the Pair", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": 40})
            self.say("The last Mosaic Sentinel's tiles knit back together, and it fights harder alone.")


@boss("Antechamber Keeper")
class AntechamberKeeper(GalleryTrash):
    """Wards whichever of its friends is hurt worst."""
    MECHS = []

    def boss_turn(self):
        if self.every(4, 2):
            friends = [e for e in self.engine.enemies if e.is_alive() and e is not self.boss]
            if friends:
                t = min(friends, key=lambda e: e.current_health / max(1, e.max_health))
                self.effect_on(t, "gz_keepers_ward", "Keeper's Ward", 3, kind="buff",
                               absorb=int(t.max_health * 0.12))
                self.say(f"The Antechamber Keeper raises its lantern, and a ward closes round {t.name}.")
                return True
        return super().boss_turn()
