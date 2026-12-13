"""
GALLERY ZERO, the Underdark raid (tools/build_gallery_zero.py, claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: raids "should feel a lot more epic than a dungeon", and "even trash mobs have abilities. Just like any
good rpg". So every boss here has three phases, seven or eight mechanics and one signature nobody else in the game has,
and the trash with a trick has a short script of its own on top of its kit.

  Overseer Sannoreth   SEALED IN CRYSTAL: she seals someone in a block of crystal. Break the crystal before it closes
                       all the way, or they're crushed inside it.
  The Counterpart      GROWN COPIES: it grows a crystal copy of one of you. A copy left standing hardens, hitting harder
                       and taking less, turn after turn.
  The Hinge            THE DOOR BREATHES: every few turns the inner door breathes, and each breath hits the whole party
                       harder than the last. The fight is a race.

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


class GalleryBoss(Patterned):
    """Level 60, raid strength: the kit hits like a leviathan's, three phases."""
    KIT = (0.85, 0.85)
    PHASES = (0.66, 0.33)
    OPEN = ""

    def start(self):
        super().start()
        if self.OPEN:
            self.say(self.OPEN)
        self.begin()

    def begin(self):
        pass

    def sig(self):
        return False

    def boss_turn(self):
        for i, line in enumerate(self.PHASES):
            if self.crossed(line, f"p{i + 2}"):
                self.phase = i + 2
                if i < len(self.PHASE_LINES):
                    self.say(self.PHASE_LINES[i])
        if self.sig():
            return True
        return super().boss_turn()


class GalleryTrash(Patterned):
    """A trash creature with a trick: its kit as written, and one or two shapes on top."""
    KIT = (1.0, 1.0)
    ELITE = False

    def start(self):
        super().start()
        if self.ELITE:
            steady(self)


def steady(enc):
    """The raid's elites can't be stunned, like its bosses (status_effects refuses a boss every stun): a stun-locked
    Colossus was a free fight in the sims."""
    enc.effect_on(enc.boss, "gz_steady", "Unshakeable", 999, kind="buff", stat_mods={"cc_immune": 1})


# ====================================================================== the bosses
@boss("Overseer Sannoreth")
class OverseerSannoreth(GalleryBoss):
    OPEN = ("Overseer Sannoreth turns from the wall she's half grown into. \"Survey's still open,\" she says. "
            "\"Everybody back to work.\"")
    PHASE_LINES = ("Sannoreth strikes the floor with her pick, and her old crew climb up out of the rubble.",
                   "The crystal closes over Sannoreth's face, and she stops talking.")
    MECHS = [M("blow", "Pick to the Chest", every=4, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("stack", "Crystal Creep", every=4, first=3, at="other", cap=4, power=0.035, school="arcane",
               dispel="magic"),
             M("row", "Wall Collapse", every=5, turns=2, power=0.5),
             M("summon", "Back to Work", phase=2, every=1, creature="Hollowed Digger", count=2, hp=0.05, damage=0.6),
             M("ramp", "The Wall Takes Her", phase=3, per=8, cap=6),
             M("soak", "The Seam Gives Way", every=6, turns=2, power=1.6, school="arcane")]
    SEAL_EVERY, SEAL_TURNS, SEAL_HP, SEAL_CRUSH = 6, 3, 0.04, 1.2

    def begin(self):
        self.sealed = None          # (ally, the seal add, turns left)

    def sig(self):
        if self.sealed:
            ally, seal, left = self.sealed
            if not seal.is_alive() or not ally.is_alive():
                self._strip(ally, "gz_sealed")
                unwarn(self.engine, "gz_seal")
                if ally.is_alive():
                    self.say(f"The crystal round {ally.name} shatters, and they stagger out.")
                self.sealed = None
            elif left <= 1:
                dealt = self.hit(ally, self.set_damage(self.SEAL_CRUSH), "arcane")
                self._strip(ally, "gz_sealed")
                seal.current_health = 0
                unwarn(self.engine, "gz_seal")
                self.say(f"The crystal closes all the way round {ally.name} and crushes them ({dealt}).")
                self.sealed = None
            else:
                self.sealed = (ally, seal, left - 1)
        if self.sealed is None and self.every(self.SEAL_EVERY, 3):
            tank = tank_of(self.engine)
            pool = [a for a in self.allies() if a is not tank] or self.allies()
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
    PHASE_LINES = ("The Counterpart splits down its middle and closes again. There's more of it than before.",
                   "Every facet of the Counterpart shows a different one of you.")
    MECHS = [M("blow", "Facet Edge", every=4, at="tank", turns=2, power=0.85, school="arcane",
               answer="defensive cooldown"),
             M("reflect", "Mirror Face", every=6, first=4, turns=2, power=0.15),
             M("spread", "Refraction", every=4, power=0.04, school="arcane", dispel="magic"),
             M("cast", "Symmetry", every=6, first=5, effect="aoe", power=0.55, school="arcane", window=2),
             M("timer", "Every Face at Once", phase=3, after=4, per=8, cap=6),
             M("soak", "All of You at Once", every=7, turns=2, power=1.5, school="arcane")]
    COPY_EVERY, HARDEN_AFTER, HARDEN_CAP = 7, 2, 5

    def begin(self):
        self.copies = []            # [(copy, who it copies, turns standing)]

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
        if self.every(self.COPY_EVERY, 3) or (self.phase >= 2 and not self.copies and self.every(4, 2)):
            pool = self.allies()
            if pool:
                who = random.choice(pool)
                made = self.summon("Grown Copy", 1, role="copy", hp=0.06, damage=0.8, row="front")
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
    PHASE_LINES = ("The mosaics on the walls wake, and two of their warriors step down out of the tiles.",
                   "The things the door has kept start pulling themselves out of the stone.")
    MECHS = [M("blow", "Bronze Knuckle", every=4, at="tank", turns=2, power=1.0, answer="defensive cooldown"),
             M("row", "Door-Slab Sweep", every=5, turns=2, power=0.5),
             M("hold", "Held at the Threshold", every=6, first=4, count=2, turns=1, power=0.15),
             M("wall", "Bronze Brace", every=7, first=5, power=-0.5, turns=2),
             M("summon", "The Mosaics Wake", phase=2, every=1, creature="Mosaic Sentinel", count=2, hp=0.05,
               damage=0.7),
             M("summon", "The Door Lets Go", phase=3, every=1, creature="Door-Kept", count=2, hp=0.04, damage=0.6),
             M("soak", "The Door Swings", every=6, turns=2, power=1.7)]
    BREATH_EVERY, BREATH_BASE, BREATH_GROWTH = 3, 0.12, 0.35

    def begin(self):
        self.breaths = 0

    def sig(self):
        if self.every(self.BREATH_EVERY, 3):
            self.breaths += 1
            power = self.BREATH_BASE * (1 + self.BREATH_GROWTH * (self.breaths - 1))
            self.hit_all(power, "arcane")
            warn(self.engine, "gz_breath", f"The Door Breathes: breath {self.breaths}, and every breath is harder")
            self.say(f"The inner door breathes ({self.breaths}), and the pull of it hits everyone.")
            return False
        return False


# ====================================================================== the Doorwatch Colossus
@boss("Doorwatch Colossus")
class DoorwatchColossus(Patterned):
    KIT = (0.9, 0.9)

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
