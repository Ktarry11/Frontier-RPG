"""HIMMELHVAL, the first raid of tier 2 (docs/himmelhval_raid.md, tools/build_himmelhval.py). Item level 86.

Kyle, 29 Dec 2026: "Just make proper bosses and not just concepts or weird shit", then "these are raids. So phases, abilities, differences between them. Also they're T2 raids. So we also need complex
trash", "Make the raids memorable right". So every boss is somebody, with a weapon and a kit you can learn, three phases that change how the fight goes, and one thing that no other boss in the raid asks for:

HER BACK          HRAFNIR IRONHOOK       pulls you out of your row. He fights from the rigging in the middle, and comes back with the hooks
THE CUTTING DECK  HARVESTMASTER ULFGRIM  rolls barrels. Whatever breaks one gets what's in it, him included
THE RED HALLS     SLIGRA                 latches on to people, and eats her own brood if you let it reach her
                  JARNKETT               is wearing five links of armor. Hard hits break them, and he forges them back
                  BLODVARR               brings the tide in. Hurt it enough each round and the water goes down
THE HEART         PERLIND                changes shield: one throws spells back, the other throws weapons back
                  VARGRIND               runs hotter every turn, until it's too hot for the both of you
                  THE HEART              beats, and everything in the fight happens on the beat

THE TRASH TEACHES: each kind does a small version of what the boss at the end of its map does.
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, healer_of, is_offensive, is_spell, tank_of, unwarn, warn
from combat.encounters.patterns import M, _row
from combat.encounters.raid import RaidBoss, RaidTrash

RAID = "himmelhval"


class HvalBoss(RaidBoss):
    """What her raid's bosses share: who's who in the party, a clean end, and rows that a boss can move you between."""

    #: what a fight puts up that can't do anything: it doesn't get a turn
    THINGS = ("Rigging Line", "Powder Barrel", "Tar Barrel", "Blood Barrel", "Winch Cable", "Iron Rivet", "Iron Clamp", "Iron Band")

    def monster_turn(self, monster):
        if monster is not self.boss and monster.name in self.THINGS:
            return True
        if monster is self.boss and not self.allies():
            return False
        return super().monster_turn(monster)

    def short_turn(self):
        if self.SHORT.get("fights"):
            self.swing()

    def others(self, healer=False):
        """The party without its tank, and without its healer unless there's nobody else."""
        t, h = tank_of(self.engine), healer_of(self.engine, self.allies())
        out = [a for a in self.allies() if a is not t and (healer or a is not h) and not getattr(a, "is_pet", False)]
        return out or [a for a in self.allies() if a is not t] or self.allies()

    def people(self):
        return [a for a in self.allies() if not getattr(a, "is_pet", False)]

    def lost_since(self, key):
        """How much health the boss has lost since this was last asked."""
        was = self.__dict__.setdefault("_marks", {}).get(key, self.boss.current_health)
        self._marks[key] = self.boss.current_health
        return max(0, was - self.boss.current_health)

    def end(self, victory):
        super().end(victory)
        for a in self.engine.allies:
            a._enc_place = None
        self.engine._places = False
        self.engine.encounter_choice = None
        self.track()


class HvalTrash(RaidTrash):
    """The raid's ordinary creatures. Each kind does one thing that the others don't, and it's a small one of what the next boss does."""
    RAID = RAID
    HELLO = ()

    def start(self):
        super().start()
        self._down = set()
        if self.HELLO and not self.engine.__dict__.get("_hval_hello"):
            self.engine._hval_hello = True                    # one voice a pull
            self.say(random.choice(self.HELLO))

    def kin(self):
        return [e for e in self.engine.living_enemies() if e is not self.boss]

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

    def not_over(self):
        """The last one down can still have something left to do."""
        if not self.__dict__.get("_gone"):
            self._gone = True
            self.last_words()
            return bool(self.engine.living_enemies())
        return False

    def lost(self, other):
        """One of the ones it came with has gone down."""

    def last_words(self):
        """It's gone down itself."""

    def grow(self, eid, name, pct, turns=999, on=None):
        self.effect_on(on or self.boss, eid, name, turns, kind="buff", stat_mods={"damage_dealt_pct": pct})


# ====================================================================== 1. Hrafnir Ironhook
@boss("Hrafnir Ironhook")
class Hrafnir(HvalBoss):
    """P1 on the deck with a harpoon. At 66% he's up in the rigging and you cut his lines. P2 with the hooks flying. At 33% two harpoons at a time, and the broadside."""
    SCENES = {2: "hv_ship_wind", 3: "hv_ship_storm"}
    OPEN = "\"Down from there!\" shouts Hrafnir Ironhook, and he's already thrown. \"That's a working ship you're standing on!\""
    PHASE_LINES = ("Hrafnir puts a boot in the ropes, and he's twenty feet up the mast before you've turned round.",
                   "He kicks the brake off the big harpoon guns, all down the rail. \"Load them all!\" shouts Hrafnir.")
    MECHS = [M("row", "Sweeping Haft", every=4, first=1, turns=2, power=0.62, row="front"),
             M("hold", "Barbed Net", every=6, first=4, count=2, turns=1),
             M("soak", "All Guns Down", phase=3, every=4, first=1, turns=2, power=2.1, school="fire")]
    SHORT = {"name": "Up in the Rigging", "turns": 3, "guard": 0.95, "reward": 0.35, "open": "Flat on His Back", "job": "cut all three lines"}
    BARB, LINE, SHOT, FLOCK, DROP = 0.05, 0.022, 0.42, 0.035, 0.5
    NORMAL = {"barb": BARB, "line": LINE, "shot": SHOT, "flock": FLOCK, "drop": DROP}
    ATLAS = (("Harpoon", "Every 4 turns he pulls 1 person out of the back row for 2 turns and leaves a barb in them, for {dmg:barb} damage a turn until it's dispelled (Magic). Below 33% health he throws 2."),
             ("Up in the Rigging", "At 66% health he climbs out of reach for up to 3 turns, takes 95% less damage and shoots 1 person a turn for {dmg:shot} damage. Cut the 3 Rigging Lines, {hp:line} health "
                                   "each, and he falls and takes 35% more damage for 2 turns. If he isn't down in time he jumps, for {dmg:drop} damage to everyone."),
             ("Call the Hooks", "From 66% health, every 6 turns 2 Loose Hooks join in, with {hp:flock} health each."))

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.summon("Rigging Line", 3, role="short", hp=self.LINE, damage=0.0, row="front")
        self.say("He's Up in the Rigging, and there are three lines holding him there.")

    def short_turn(self):
        t = self.pick(self.others(healer=True))
        if t is not None:
            dealt = self.strike(t, self.SHOT)
            self.say(f"A harpoon comes straight down out of the ropes at {t.name} ({dealt}).")

    def short_won(self):
        self.say("The last line parts, and Hrafnir comes down through his own rigging and lands on his back.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.DROP, "physical", braced_halves=True)
        self.say("Hrafnir lets go, and drops twenty feet on to the deck in the middle of you.")

    def _harpoon(self, n):
        pool = [a for a in self.people() if _row(a) == "back" and not self.effect(a, "hv_barb")]
        for t in random.sample(pool, min(n, len(pool))):
            self.effect_on(t, "hv_pulled", "Harpoon", 2, stat_mods={"forced_front": 1})
            self.effect_on(t, "hv_barb", "Harpoon Barb", 99, kind="dot", potency=self.set_damage(self.BARB), dispel="magic")
            self.say(f"The Harpoon takes {t.name} off their feet, and drags them up to the front.")
        return bool(pool)

    def sig(self):
        if self.every(4, 2) and self._harpoon(2 if self.phase >= 3 else 1):
            return True
        if self.phase >= 2 and self.every(6, 1) and len(self.adds("flock")) < 4:
            self.summon("Loose Hook", 2, role="flock", hp=self.FLOCK, damage=0.55, row="front")
            self.say("He whistles through his teeth. Call the Hooks! Two of them lift off the rack.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("flock")
        out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, "hv_barb")]


# ====================================================================== 2. Harvestmaster Ulfgrim
@boss("Harvestmaster Ulfgrim")
class Ulfgrim(HvalBoss):
    """Barrels. Each one's got a fuse, and it goes off on whoever has it. Break it first, and it goes off on him."""
    SCENES = {2: "hv_cut_smoke", 3: "hv_cut_fire"}
    OPEN = "\"You've come about the noise,\" says Ulfgrim. He wipes both his knives. \"Everybody does, once.\""
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"Two at a time!\" Ulfgrim shouts up at the winch, and the whole deck starts to tip.",
                   "He's run out of patience, and he's got a knife in each hand. \"I'll do it myself,\" says Ulfgrim.")
    MECHS = [M("vuln", "Flense", every=3, first=2, per=0.08, cap=5, power=1.15, spill=0.35),
             M("cast", "Bitter Draft", every=7, first=5, effect="heal", power=0.05, window=2, punish=4)]
    SHORT = {"name": "The Deck Tips", "turns": 3, "guard": 0.5, "reward": 0.3, "open": "Under the Winch", "fights": True, "job": "break both Winch Cables before the deck goes over"}
    KINDS = {"Powder Barrel": "powder", "Tar Barrel": "tar", "Blood Barrel": "red"}
    BARREL, FUSE, BLAST, BACK, SLOW, MENDS, CABLE, SLIDE, KNIFE = 0.016, 3, 0.52, 0.035, 35, 0.06, 0.03, 0.7, 5
    NORMAL = {"barrel": BARREL, "blast": BLAST, "back": BACK, "slow": SLOW, "mends": MENDS, "cable": CABLE, "slide": SLIDE, "fuse": FUSE, "knife": KNIFE}
    ATLAS = (("Roll Out the Barrels", "Every 4 turns he rolls out a barrel with {hp:barrel} health, and 2 at a time below 65%. It opens after {v:fuse} turns. Powder deals {dmg:blast} Fire damage to everyone, Tar slows "
                                      "everyone by {v:slow}% for 3 turns, and Blood heals him for {pct:mends} of his health. Break a barrel first and he gets it instead: Powder costs him {pct:back} of his health, Tar "
                                      "makes him miss a turn, and Blood makes him take 20% more damage for 2 turns."),
             ("The Deck Tips", "At 65% health, for up to 3 turns, 2 Winch Cables with {hp:cable} health each. Break both and he takes 30% more damage for 2 turns. If the deck goes over, everyone takes {dmg:slide} damage."),
             ("A Knife in Each Hand", "Below 30% health he attacks twice a turn, and deals {v:knife}% more damage each turn."))

    def begin(self):
        self.fuses, self.tarred, self.mad = {}, 0, 0
        self.order = []

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.summon("Winch Cable", 2, role="short", hp=self.CABLE, damage=0.0, row="front")

    def short_won(self):
        self.say("Both of the cables go, and the winch comes down on top of him.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.SLIDE, "physical", braced_halves=True)
        self.say("The Deck Tips all the way over, and everybody goes down it into the rail.")

    def _roll(self, n):
        for _ in range(n):
            if not self.order:
                self.order = list(self.KINDS)
                random.shuffle(self.order)
            name = self.order.pop()
            for m in self.summon(name, 1, role="barrel", hp=self.BARREL, damage=0.0, row="back"):
                self.fuses[m] = self.FUSE
        self.say("\"Roll Out the Barrels!\" shouts Ulfgrim, and somebody up the ramp lets go.")

    def _burn(self):
        for m in list(self.fuses):
            if not m.is_alive():
                continue
            self.fuses[m] -= 1
            if self.fuses[m] > 0:
                self.effect_on(m, "hv_fuse", f"Opens in {self.fuses[m]}", 99, kind="buff")
                continue
            kind = self.KINDS[m.name]
            self.fuses.pop(m)
            m.current_health = 0
            if kind == "powder":
                self.hit_all(self.BLAST, "fire", braced_halves=True)
                self.say("The Powder Barrel goes up in the middle of you!")
            elif kind == "tar":
                for a in self.allies():
                    self.effect_on(a, "hv_tar", "Tarred", 3, stat_mods={"haste": -self.SLOW}, dispel="magic")
                self.say("The Tar Barrel bursts, and nobody can lift their feet.")
            else:
                self.boss.heal(int(self.boss.max_health * self.MENDS))
                self.say("Ulfgrim picks up the Blood Barrel, and he drinks it dry.")

    def tick(self, actor):
        super().tick(actor)
        for m in list(self.fuses):
            if m.is_alive():
                continue
            self.fuses.pop(m)
            kind = self.KINDS[m.name]
            if kind == "powder":
                self.boss.current_health = max(1, int(self.boss.current_health - self.boss.max_health * self.BACK))
                self.say("You put a hole in the Powder Barrel, and it goes off at Ulfgrim's end!")
            elif kind == "tar":
                self.tarred = 1
                self.say("The Tar Barrel splits, and it runs back down the deck. Ulfgrim's stuck to the boards.")
            else:
                self.effect_on(self.boss, "hv_dry", "Gone Dry", 2, stat_mods={"damage_taken_pct": 0.2})
                self.say("The Blood Barrel's running out between the planks, and Ulfgrim's hands have started to shake.")

    def sig(self):
        self._burn()
        if self.tarred:
            self.tarred = 0
            return True
        if self.phase >= 3:
            self.mad = min(12, self.mad + 1)
            self.effect_on(self.boss, "hv_mad", f"A Knife in Each Hand x{self.mad}", 99, kind="buff", stat_mods={"damage_dealt_pct": self.KNIFE * self.mad})
            self.swing()
        if self.every(4, 1) and len(self.adds("barrel")) < 3:
            self._roll(2 if self.phase >= 2 else 1)
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] += sorted(self.adds("barrel"), key=lambda m: self.fuses.get(m, 9))
        if any(v <= 1 and self.KINDS[m.name] == "powder" for m, v in self.fuses.items() if m.is_alive()):
            out["defend"] += self.allies()


# ====================================================================== 3. Sligra, the Lamprey Queen
@boss("Sligra, the Lamprey Queen")
class Sligra(HvalBoss):
    """She feeds. On you, and on her own brood. Twice she goes down into the wall and leaves them to it."""
    SCENES = {2: "hv_mouth_tight", 3: "hv_mouth_dark"}
    OPEN = "The end of the hall is all teeth, ring inside ring of them. They turn, one ring at a time, and Sligra lets go of the wall."
    PHASES = (0.6, 0.3)
    PHASE_LINES = ("Sligra folds up and goes backward into the wall, and the wall starts to move.", "She's gone again, and this time there are more of them.")
    MECHS = [M("row", "Spit of Acid", every=5, first=2, turns=2, power=0.55, row="back", school="nature"),
             M("blow", "Sweep of the Tail", every=4, first=3, at="tank", turns=2, power=1.15, answer="defensive cooldown")]
    SHORT = {"name": "All Her Young", "turns": 4, "guard": 0.98, "reward": 0.35, "open": "Dragged Out", "job": "kill the brood before she comes back for them"}
    LATCH, DRAIN, FREE, YOUNG, WALK, FED, SWELL = 3, 0.13, 0.028, 0.02, 3, 0.022, 7
    NORMAL = {"drain": DRAIN, "free": FREE, "young": YOUNG, "walk": WALK, "fed": FED, "swell": SWELL}
    ATLAS = (("Ring of Hooks", "Every 6 turns she takes hold of 1 person for up to 3 turns. They can't act, and she drains {dmg:drain} from them a turn and heals for four times that. Deal {hp:free} damage to her to make her let go."),
             ("Young", "Every 5 turns 2 of her young come out of the walls with {hp:young} health each. Any still alive after {v:walk} turns are eaten. Each one heals her for {pct:fed} of her health and makes her deal "
                       "{v:swell}% more damage for the rest of the fight."),
             ("All Her Young", "At 60% and 30% health she goes into the wall for up to 4 turns and takes 98% less damage. 4 of her young come out, and 5 the second time. Kill them all and she's dragged out, and "
                                   "takes 35% more damage for 2 turns. She eats whatever's left."))

    def begin(self):
        self.held, self.need, self.age, self.fat = None, 0, {}, 0

    def on_phase(self, phase):
        self._let_go(False)
        self.start_short()

    def short_start(self):
        n = 4 if self.phase == 2 else 5
        self.summon("Sligra's Young", n, role="short", hp=self.YOUNG, damage=0.6, row="front")
        self.say("All Her Young come out, all down both sides of the hall.")

    def short_won(self):
        self.say("There's nothing left for her to come back to. She comes out of the wall mouth first, and you're ready for her.")

    def short_failed(self):
        self._eat(self.adds("short"))

    def _eat(self, them):
        for m in list(them):
            m.current_health = 0
            self.age.pop(m, None)
            self.fat += 1
            self.boss.heal(int(self.boss.max_health * self.FED))
        if them:
            self.effect_on(self.boss, "hv_fat", f"Well Fed x{self.fat}", 999, kind="buff", stat_mods={"damage_dealt_pct": self.SWELL * self.fat})
            self.say(f"Sligra eats {'one' if len(them) == 1 else len(them)} of her own Young, and she's bigger for it.")

    def _let_go(self, freed):
        t, self.held = self.held, None
        if t is None:
            return
        self._strip(t, "hv_latch")
        unwarn(self.engine, "hv_latch")
        if freed:
            self.say(f"Sligra lets go of {t.name}.")

    def tick(self, actor):
        super().tick(actor)
        t = self.held
        if t is not None:
            self.need -= self.lost_since("latch")
            if self.need <= 0 or not t.is_alive() or not self.effect(t, "hv_latch"):
                self._let_go(True)

    def sig(self):
        for m in list(self.age):
            if not m.is_alive():
                self.age.pop(m)
                continue
            self.age[m] -= 1
        self._eat([m for m, n in self.age.items() if n <= 0])
        if self.held is not None:
            t = self.held
            dealt = self.strike(t, self.DRAIN, "nature")
            self.boss.heal(dealt * 4)
            self.need += min(self.need, dealt * 4)                   # what she's drunk doesn't count against what it takes to shift her
            self.lost_since("latch")
            self.left -= 1
            warn(self.engine, "hv_latch", f"Ring of Hooks: hurt her until she lets go of {t.name}", self.left, t)
            if self.left <= 0:
                self._let_go(True)
            return False
        if self.every(6, 3):
            self.held, self.left = self.pick(self.others(healer=True)), self.LATCH
            if self.held is not None:
                self.need = int(self.boss.max_health * self.FREE)
                self.lost_since("latch")
                self.effect_on(self.held, "hv_latch", "Ring of Hooks", 99, is_stun=True)
                warn(self.engine, "hv_latch", f"Ring of Hooks: hurt her until she lets go of {self.held.name}", self.left, self.held)
                self.say(f"Sligra shuts a Ring of Hooks on {self.held.name}.")
                return True
        if self.every(5, 1):
            for m in self.summon("Sligra's Young", 2, role="young", hp=self.YOUNG, damage=0.6, row="front"):
                self.age[m] = self.WALK
            self.say("Two of Sligra's Young drop off the ceiling, and they start crawling to her.")
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] = ([] if self.held is not None else sorted(self.adds("young"), key=lambda m: self.age.get(m, 9))) + out["focus"]


# ====================================================================== 4. Jarnkett, the Chain Colossus
@boss("Jarnkett, the Chain Colossus")
class Jarnkett(HvalBoss):
    """Armor you can count. Halfway through he comes apart into three, and they have to go down together."""
    SCENES = {2: "hv_iron_warm", 3: "hv_iron_red"}
    OPEN = "The chain that runs through the wall goes tight, and it pulls itself out by the roots and stands up. Every step Jarnkett takes is a ton of iron being dropped."
    PHASES = (0.55, 0.25)
    PHASE_LINES = ("Jarnkett throws his arms out, and all of the links let go of each other at once.", "He's got hold of both ends of himself, and he starts to spin.")
    MECHS = [M("blow", "Iron Slam", every=4, first=1, at="tank", turns=2, power=1.3, answer="defensive cooldown"),
             M("stack", "Ball and Chain", every=4, first=3, at="other", cap=3, power=0.07, stat="haste", per=-12, dispel="magic")]
    SHORT = {"name": "Unlinked", "turns": 5, "guard": 0.99, "reward": 0.35, "open": "In Pieces", "job": "bring all three serpents down within a turn of each other"}
    LINKS, EACH, BREAK, LASH, BACK, SNAKE, REST, SPIN, MORE = 5, 0.11, 0.026, 0.48, 2, 0.045, 0.06, 0.24, 0.04
    NORMAL = {"links": LINKS, "each": EACH, "brk": BREAK, "lash": LASH, "back": BACK, "snake": SNAKE, "rest": REST, "spin": SPIN, "more": MORE}
    ATLAS = (("Five Links", "He wears {v:links} links of armor, and each one makes him take {pct:each} less damage. Every {hp:brk} damage you deal breaks a link. It flies off and hits 1 person for {dmg:lash} damage."),
             ("Forged Back On", "Every 6 turns he starts to put {v:back} links back on. Interrupt it."),
             ("Unlinked", "At 55% health he comes apart into 3 Chain Serpents with {hp:snake} health each. Once 1 is down you've 2 turns to finish the others, or they all get up. Kill all 3 and he takes 35% more damage for "
                          "2 turns with no links on. After 5 turns he pulls himself together and heals for {pct:rest} of his health."),
             ("Chain Storm", "Below 25% health he hits everyone for {dmg:spin} damage every turn, and {dmg:more} more each turn after."))

    def begin(self):
        self.links, self.dent, self.spun, self.first = self.LINKS, 0, 0, None
        self._wear()

    def _wear(self):
        self._strip(self.boss, "hv_links")
        if self.links > 0:
            self.effect_on(self.boss, "hv_links", f"Five Links ({self.links} left)", 999, kind="buff", stat_mods={"damage_taken_pct": -self.EACH * self.links})
        self.track("Links on him", [str(i) for i in range(1, self.LINKS + 1)], at=self.links - 1)

    def tick(self, actor):
        super().tick(actor)
        if self.short is not None:
            self._serpents(actor)
            return
        self.dent += self.lost_since("links")
        while self.links > 0 and self.boss.is_alive() and self.dent >= self.boss.max_health * self.BREAK:
            self.dent -= self.boss.max_health * self.BREAK
            self.links -= 1
            self._wear()
            t = self.pick(self.others(healer=True))
            if t is not None:
                self.strike(t, self.LASH)
                self.say(f"One of his Five Links snaps, and it goes past everybody and hits {t.name}.")
        if self.links <= 0:
            self.dent = 0

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    # the three of him
    def short_start(self):
        self.links = 0
        self._wear()
        self.first = None
        self.snakes = self.summon("Chain Serpent", 3, role="short", hp=self.SNAKE, damage=1.0, row="front")
        self.say("Unlinked, he's three long serpents of chain, and they all go in different directions.")

    def _serpents(self, actor):
        up = [m for m in self.snakes if m.is_alive()]
        if not up or len(up) == len(self.snakes):
            self.first = None if up else self.first
            return
        if self.first is None:
            self.first = 2 * max(1, len(self.allies()))
            warn(self.engine, "hv_snakes", "Unlinked: finish the others", 2)
        if actor in self.allies():
            self.first -= 1
        if self.first <= 0:
            self.first = None
            for m in self.snakes:
                if not m.is_alive():
                    m.is_defeated = False
                m.current_health = m.max_health
            self.say("The one on the floor hooks itself back on to the others, and all three of them get up.")

    def short_done(self):
        return not any(m.is_alive() for m in self.snakes)

    def _end_short(self, won):
        unwarn(self.engine, "hv_snakes")
        super()._end_short(won)
        self.lost_since("links")

    def short_won(self):
        self.say("All three of them are down, and Jarnkett's trying to find his own hands.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.boss.heal(int(self.boss.max_health * self.REST))
        self.links = self.LINKS
        self._wear()
        self.say("The serpents wind back together, and Jarnkett stands up with every link on him.")

    def sig(self):
        if self.gathered():
            self.links = min(self.LINKS, self.links + self.BACK)
            self._wear()
            self.say("The links glow, and he fits them back on, one after another. They're Forged Back On.")
            return True
        if self.phase >= 3:
            self.spun += 1
            self.hit_all(self.SPIN + self.MORE * (self.spun - 1), "physical")
            warn(self.engine, "hv_spin", f"Chain Storm: worse every turn ({self.spun})", None, quiet=True)
        if self.every(6, 4) and self.links < self.LINKS and not self.casting():
            self.gather("Forged Back On", window=2)
            return True
        return False

    def end(self, victory):
        unwarn(self.engine, "hv_spin")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.short is not None:                             # evenly: whichever's the healthiest
            up = [m for m in self.snakes if m.is_alive()]
            if up:
                best = up if len(up) < 3 else [max(up, key=lambda m: m.current_health)]
                out["focus"] = best + [e for e in out["focus"] if e not in up]


# ====================================================================== 5. Blodvarr
@boss("Blodvarr, the Red Tide")
class Blodvarr(HvalBoss):
    """The hall fills. How deep it is decides how hard everything hits, and only damage lets it out."""
    SCENES = {2: "hv_flood_boil", 3: "hv_flood_ice"}
    OPEN = "It's been running past your ankles since you came in. Now all of it runs the other way, up the hall, and it stands up. It's got a face, and it's furious."
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("Blodvarr comes down like a wall, and there are two of him when he gets up.", "The hall shuts behind you. There's nowhere for it to go now but up.")
    MECHS = [M("blow", "Tide Fist", every=4, first=2, at="tank", turns=2, power=1.1, school="frost", answer="defensive cooldown"),
             M("spread", "Boiling Blood", every=6, first=3, power=0.05, dispel="magic", school="fire")]
    SHORT = {"name": "Two Currents", "turns": 4, "guard": 0.98, "reward": 0.3, "open": "Spilled", "job": "one's fire and one's frost: put them both out"}
    TOP, DROP, COLD, WAVE, HALF, BURN, CHILL, SPOUT = 6, 0.045, 0.035, 0.34, 0.055, 0.12, 30, 0.45
    NORMAL = {"top": TOP, "drop": DROP, "cold": COLD, "wave": WAVE, "half": HALF, "burn": BURN, "chill": CHILL, "spout": SPOUT}
    ATLAS = (("The Tide Comes Up", "The tide comes up a step every turn, to {v:top}, and everyone takes {dmg:cold} Frost damage a turn for each step. Deal {hp:drop} damage to him inside 1 turn and it goes down 2. Below 33% health it "
                          "comes up 2 steps a turn."),
             ("Crimson Wave", "When the tide's at the top, everyone takes {dmg:wave} Frost damage, and it falls back to 2."),
             ("Two Currents", "At 66% health he splits for up to 4 turns, and each half has {hp:half} health. The hot one deals {dmg:burn} Fire damage to everyone a turn, and the cold one slows everyone by {v:chill}%. Kill both "
                              "and he takes 30% more damage for 2 turns. If either's left, the tide comes in to the top."),
             ("Waterspout", "Below 33% health, every 3 turns it throws 2 people up in the air: {dmg:spout} damage, or half if they're braced."))

    def begin(self):
        self.tide = 0
        self.lost_since("tide")
        self._gauge()

    def _gauge(self):
        self.track("How deep it is", [str(i) for i in range(1, self.TOP + 1)], at=self.tide - 1, bad=range(4, self.TOP))

    def on_phase(self, phase):
        if phase == 2:
            self.start_short()

    def short_start(self):
        self.summon("Boiling Current", 1, role="short", hp=self.HALF, damage=0.5, row="front")
        self.summon("Frozen Current", 1, role="short", hp=self.HALF, damage=0.5, row="front")

    def short_turn(self):
        up = {m.name for m in self.adds("short")}
        if "Boiling Current" in up:
            self.hit_all(self.BURN, "fire")
        for a in self.allies() if "Frozen Current" in up else ():
            self.effect_on(a, "hv_chill", "Frozen Current", 2, stat_mods={"haste": -self.CHILL})

    def _end_short(self, won):
        super()._end_short(won)
        self.lost_since("tide")

    def short_won(self):
        self.tide = 0
        self._gauge()
        self.say("The hot half and the cold half run into each other, and there's a great deal of steam, and for a moment the floor's dry.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.tide = self.TOP
        self._gauge()
        self.say("The Two Currents close over the pair of you in the middle, and The Tide Comes Up as far as the roof.")

    def sig(self):
        hurt = self.lost_since("tide")
        if hurt >= self.boss.max_health * self.DROP:
            self.tide = max(0, self.tide - 2)
            self.say("You've knocked the wind out of him, and it starts to go down.")
        else:
            self.tide = min(self.TOP, self.tide + (2 if self.phase >= 3 else 1))
            if self.turns % 4 == 1:
                self.say("The Tide Comes Up another step.")
        self._gauge()
        if self.tide:
            self.hit_all(self.COLD * self.tide, "frost")
        due = self.tele_due("spout") if self.telegraphed("spout") else None
        if due:
            for a in [a for a in self.spouts if a.is_alive() and a in self.allies()]:
                self.strike(a, self.SPOUT, "frost")
            self.say("The Waterspout lets go of them, at the top.")
        if self.tide >= self.TOP:
            self.hit_all(self.WAVE, "frost", braced_halves=True)
            self.tide = 2
            self._gauge()
            self.say("Crimson Wave! It breaks from one end of the hall to the other.")
            return True
        if self.phase >= 3 and self.every(3, 1) and not self.telegraphed("spout"):
            pool = self.others(healer=True)
            self.spouts = random.sample(pool, min(2, len(pool)))
            self.telegraph("spout", self.spouts[0] if self.spouts else None, 2, "Waterspout under " + " and ".join(a.name for a in self.spouts) + ": brace")
        return False

    def hint(self, out):
        super().hint(out)
        if self.tide >= self.TOP - 1:
            out["defend"] += self.allies()
        if self.telegraphed("spout"):
            out["defend"] += [a for a in self.spouts if a.is_alive()]


# ====================================================================== 6. Perlind, the Pearl Warden
@boss("Perlind, the Pearl Warden")
class Perlind(HvalBoss):
    """Two shields. One sends spells back and the other sends steel back, so half of you stops while the other half goes. She doesn't die: she lets you by."""
    SCENES = {1: "hv_door_moon", 3: "hv_door_shut"}
    OPEN = "She's been on this door since before there were giants. \"No further,\" says Perlind, and she lifts a shield as big as the moon."
    PHASES = (0.7, 0.4)
    PHASE_LINES = ("\"You fight as if you mean it,\" says Perlind. She puts down the spear, and there's light in both her hands.", "Both of the shields come up together, one inside the other.")
    MECHS = [M("blow", "Moonlight Lance", every=4, first=2, at="tank", turns=2, power=1.1, school="holy", answer="defensive cooldown"),
             M("hold", "Shield as Big as a Door", every=7, first=5, count=1, turns=1, power=0.3)]
    SHORT = {"name": "The Oath of the Door", "turns": 3, "guard": 0.99, "reward": 0.3, "open": "Lowered Shield", "job": "heal each other all the way up. She's watching how you do it"}
    MOON, SUN, TURN, BACK, JUDGE, FULL, SHOW, RAY, YIELD = "Moon Shield", "Sun Shield", 3, 0.17, 0.62, 0.9, 0.4, 0.5, 0.12
    NORMAL = {"turn": TURN, "back": BACK, "judge": JUDGE, "full": FULL, "show": SHOW, "ray": RAY, "yield": YIELD}
    ATLAS = (("Moon Shield", "For {v:turn} turns, every spell cast at her comes back for {dmg:back} Arcane damage. Weapons work as usual."),
             ("Sun Shield", "For {v:turn} turns, every weapon attack on her comes back for {dmg:back} Holy damage. Spells work as usual. She changes from one shield to the other all through the fight."),
             ("Judgment", "Every 5 turns she judges whoever's done the most damage to her: {dmg:judge} Holy damage 2 turns later, halved if they're braced or shielded. Below 40% health she judges 2 people."),
             ("The Oath of the Door", "At 70% health she deals {dmg:show} Holy damage to everyone. Then, for up to 3 turns, she takes 99% less damage and waits. Get everybody over {pct:full} health and she lowers her shield, and takes 30% more damage for 2 turns. If you can't, a "
                                      "ray of light deals {dmg:ray} Holy damage to everyone."),
             ("She Lets You By", "At {pct:yield} health she kneels, and the fight's over."))

    def begin(self):
        self.shield, self.left, self.done, self.seen_at, self.judged = None, 0, {}, self.boss.current_health, []

    def on_phase(self, phase):
        if phase == 2:
            self._drop()
            self.start_short()

    # ---------------------------------------------------------------- the shields
    def _raise(self):
        self.shield = self.SUN if self.last_shield == self.MOON else self.MOON
        self.last_shield = self.shield
        self.left = self.TURN
        self.effect_on(self.boss, "hv_shield", self.shield, 99, kind="buff")
        who = "casters hold, everybody else hits her" if self.shield == self.MOON else "weapons hold, casters go"
        warn(self.engine, "hv_shield", f"{self.shield}: {who}", self.left)
        self.say(f"Perlind turns her arm, and it's the {self.shield}.")

    last_shield = SUN

    def _drop(self):
        self.shield, self.left = None, 0
        self._strip(self.boss, "hv_shield")
        unwarn(self.engine, "hv_shield")

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        now = self.boss.current_health
        if actor in self.engine.allies and now < self.seen_at:
            self.done[actor] = self.done.get(actor, 0) + self.seen_at - now
        self.seen_at = now
        targets = target if isinstance(target, (list, tuple)) else [target]
        if not ok or self.shield is None or self.boss not in targets or actor not in self.allies() or not is_offensive(ability):
            return
        if is_spell(ability) == (self.shield == self.MOON):
            dealt = self.hit(actor, self.set_damage(self.BACK), "arcane" if self.shield == self.MOON else "holy")
            self.say(f"It rings off the {self.shield}, and comes straight back at {actor.name} ({dealt}).")

    def tick(self, actor):
        super().tick(actor)
        self.seen_at = self.boss.current_health
        if self.boss.is_alive() and self.short is None and self.hp() <= self.YIELD:
            self.boss.current_health = 0
            self.say("Perlind goes down on one knee, and she puts the shield flat on the floor. \"You aren't with them,\" she says. \"Go on, then. Be quick, and be gentle.\" She Lets You By.")

    # ---------------------------------------------------------------- the oath
    def short_start(self):
        self.hit_all(self.SHOW, "holy")
        self.say("\"Show me,\" says Perlind, and she doesn't move. The Oath of the Door.")

    def short_done(self):
        up = self.people()
        return bool(up) and all(a.current_health >= a.health * self.FULL for a in up) and self.short < self.SHORT["turns"]

    def short_won(self):
        self.say("Nobody's hurt anymore, and nobody's been left out. She looks at that for quite a while.")

    def short_failed(self):
        self.hit_all(self.RAY, "holy", braced_halves=True)
        self.say("\"I thought not,\" says Perlind, and the whole room goes white.")

    def sig(self):
        if self.shield is not None:
            self.left -= 1
            if self.left <= 0:
                self._drop()
        elif self.every(1, 2):
            self._raise()
        due = self.tele_due("judge") if self.telegraphed("judge") else None
        if due:
            for a in [a for a in self.judged if a.is_alive() and a in self.allies()]:
                self.strike(a, self.JUDGE, "holy")
            self.say("Judgment comes down.")
            self.done = {}
            return True
        if self.every(5, 3) and not self.telegraphed("judge"):
            pool = sorted(self.others(healer=True), key=lambda a: -self.done.get(a, 0))
            self.judged = pool[:2 if self.phase >= 3 else 1]
            if self.judged:
                self.telegraph("judge", self.judged[0], 2, "Judgment on " + " and ".join(a.name for a in self.judged) + ": brace")
        return False

    def end(self, victory):
        unwarn(self.engine, "hv_shield")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        if self.telegraphed("judge"):
            out["defend"] += [a for a in self.judged if a.is_alive()]
        if self.shield is not None:
            spell = lambda a: sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3
            out["hold_for"] = [a for a in self.allies() if spell(a) == (self.shield == self.MOON)]
        if self.short is not None:
            out["hold"] = "burst"
            out.setdefault("mend", []).extend(sorted((a for a in self.people() if a.current_health < a.health * self.FULL), key=lambda a: a.current_health / max(1, a.health)))


# ====================================================================== 7. Vargrind, the Iron Warden
@boss("Vargrind, the Iron Warden")
class Vargrind(HvalBoss):
    """An engine. The hotter it runs the harder it hits, and the softer it gets. Twice it bolts itself shut."""
    SCENES = {1: "hv_lock_hot", 3: "hv_lock_white"}
    OPEN = "There's a door behind it, and there's a lock on the door, and Vargrind's the lock. Four legs come up out of the floor, and somewhere inside a fire's lit."
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("Plates slam down all over it. Vargrind's bolting itself shut.", "It bolts itself shut again, and this time the rivets are glowing.")
    MECHS = [M("blow", "Jaws of the Lock", every=4, first=1, at="tank", turns=2, power=1.5, answer="defensive cooldown"),
             M("row", "Steam Vent", every=5, first=3, turns=2, power=0.55, school="fire")]
    SHORT = {"name": "Bolted Shut", "turns": 3, "guard": 0.95, "reward": 0.4, "open": "Wide Open", "fights": True, "job": "knock out all four rivets"}
    HOT, EACH, SOFT, BOIL, RIVET, CLAMP, SQUEEZE, PRESS = 6, 7, 0.05, 0.75, 0.017, 0.022, 0.15, 0.85
    NORMAL = {"hot": HOT, "each": EACH, "soft": SOFT, "boil": BOIL, "rivet": RIVET, "clamp": CLAMP, "squeeze": SQUEEZE, "press": PRESS}
    ATLAS = (("Fire in the Works", "It gets hotter every turn, to {v:hot}. Each step makes it deal {v:each}% more damage and take {pct:soft} more. At the top it boils over: {dmg:boil} Fire damage to everyone, and it starts again from 0."),
             ("Clamped Shut", "Every 7 turns a Clamp with {hp:clamp} health shuts on 1 person. They can't act, and they take {dmg:squeeze} damage a turn until it's broken. Below 33% health it uses 2."),
             ("Bolted Shut", "At 66% and 33% health it takes 95% less damage for up to 3 turns. Knock out 4 rivets, {hp:rivet} health each, and it takes 40% more damage for 2 turns. If any are left, everyone takes {dmg:press} damage."))

    def begin(self):
        self.heat, self.held = 0, []

    def _gauge(self):
        self.track("How hot it's running", [str(i) for i in range(1, self.HOT + 1)], at=self.heat - 1, bad=range(4, self.HOT))
        self._strip(self.boss, "hv_heat")
        if self.heat:
            self.effect_on(self.boss, "hv_heat", f"Fire in the Works x{self.heat}", 99, kind="buff", stat_mods={"damage_dealt_pct": self.EACH * self.heat, "damage_taken_pct": self.SOFT * self.heat})

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.summon("Iron Rivet", 4, role="short", hp=self.RIVET, damage=0.0, row="front")

    def short_won(self):
        self.say("The fourth rivet goes, and the whole front of it falls off.")

    def short_failed(self):
        self.clear_adds_of("short")
        self.hit_all(self.PRESS, "physical", braced_halves=True)
        self.say("It comes open all by itself, and every plate on it flies off at you.")

    def tick(self, actor):
        super().tick(actor)
        for a, m in list(self.held):
            if not m.is_alive() or not a.is_alive():
                if m.is_alive():
                    m.current_health = 0
                self._strip(a, "hv_clamp")
                self.held.remove((a, m))

    def sig(self):
        self.heat += 1
        if self.heat >= self.HOT:
            self.heat = 0
            self._gauge()
            self.hit_all(self.BOIL, "fire", braced_halves=True)
            self.say("There's too much Fire in the Works, and Vargrind boils over!")
            return True
        self._gauge()
        if self.every(7, 5):
            pool = [a for a in self.others() if not any(a is h for h, _m in self.held)]
            for a in random.sample(pool, min(2 if self.phase >= 3 else 1, len(pool))):
                for m in self.summon("Iron Clamp", 1, role="clamp", hp=self.CLAMP, damage=0.0, row="front"):
                    self.effect_on(m, "hv_on", f"Holding {a.name}", 99, kind="buff")
                    self.effect_on(a, "hv_clamp", "Clamped Shut", 99, is_stun=True, kind="dot", potency=self.set_damage(self.SQUEEZE))
                    self.held.append((a, m))
                self.say(f"Clamped Shut! It's got {a.name}.")
            return True
        return False

    def hint(self, out):
        super().hint(out)
        out["focus"] = self.adds("clamp") + out["focus"]
        if self.heat >= self.HOT - 1:
            out["defend"] += self.allies()


# ====================================================================== 8. the Heart of Himmelhval
@boss("The Heart of Himmelhval")
class Heart(HvalBoss):
    """Bound, then awake. It beats every third turn and the whole fight's built round that. You're breaking the iron, not her."""
    OPEN = "It's as big as a church, and it's lit from inside. There are four black iron bands round it, and four smiths with hammers, and one of them lifts his. The Heart beats."
    PHASES = ()
    MECHS = [M("doom", "Thunder in the Blood", every=7, first=4, at="other", turns=3, power=0.6, spill=0.4, dispel="magic", school="nature")]
    BOUND, AWAKE = "The Heart, Bound", "The Heart, Awake"
    BANDS, BAND, GUARD, BEAT, GAP, SMITH, MENDS, SURGE, JUMP, WAKE_AT, WAKE, STORM, RACE_AT, RACE, FASTER, QUIET, HUSH = \
        4, 0.055, 0.16, 0.36, 3, 0.03, 0.012, 0.42, 0.24, 0.55, 0.45, 0.05, 0.2, 0.17, 0.02, 0.35, 2
    NORMAL = {"bands": BANDS, "band": BAND, "guard": GUARD, "beat": BEAT, "gap": GAP, "smith": SMITH, "mends": MENDS, "surge": SURGE, "jump": JUMP, "at": WAKE_AT, "wake": WAKE, "storm": STORM, "race_at": RACE_AT,
              "race": RACE, "faster": FASTER, "quiet": QUIET, "hush": HUSH}
    ATLAS = (("The Great Beat", "Every {v:gap} turns the Heart beats, and everyone takes {dmg:beat} Nature damage. Anyone who's braced or shielded takes half."),
             ("Iron Bands", "4 bands with {hp:band} health each. Each one makes the Heart take {pct:guard} less damage. When one breaks, a Surge hits 1 person for {dmg:surge} Nature damage and jumps to 2 more for {dmg:jump}."),
             ("Drum-Smiths", "Every 6 turns a smith comes with {hp:smith} health, and puts {pct:mends} of the Heart's health back into a band every turn until he's stopped."),
             ("The Heart Awake", "At {pct:at} health, or when the last band breaks, whichever's first, the bands burst and everyone takes {dmg:wake} damage. After that lightning walks through the room, for {dmg:storm} Nature damage a "
                          "turn to 3 people."),
             ("The Beat Stops", "Awake, every fourth beat it stops for {v:hush} turns. Nobody can be healed until it starts again, and it starts again with {dmg:quiet} Nature damage to everyone."),
             ("It Won't Slow Down", "Below {pct:race_at} health it beats every turn for {dmg:race} Nature damage, and {dmg:faster} more each time."))

    def begin(self):
        self.boss._looks_like = self.BOUND
        self.awake, self.beats, self.quiet, self.raced = False, 0, 0, 0
        self.bands = self.summon("Iron Band", self.BANDS, role="band", hp=self.BAND, damage=0.0, row="front")
        self._hold()
        self._count()

    def _up(self):
        return [m for m in self.bands if m.is_alive()]

    def _hold(self):
        self._strip(self.boss, "hv_bands")
        n = len(self._up())
        if n:
            self.effect_on(self.boss, "hv_bands", f"Iron Bands x{n}", 999, kind="buff", stat_mods={"damage_taken_pct": -self.GUARD * n})
        self.n_up = n

    def _count(self):
        """Where we are in the beat."""
        if self.quiet:
            self.track("The Beat Stops", ["quiet"] * self.HUSH + ["beat"], at=self.HUSH - self.quiet, bad=(self.HUSH,))
        elif self.raced:
            self.track("It Won't Slow Down", ["beat", "beat", "beat"], at=self.turns % 3, bad=(0, 1, 2))
        else:
            self.track("Until it beats", ["rest"] * (self.GAP - 1) + ["beat"], at=(self.turns - 1) % self.GAP if self.turns else 0, bad=(self.GAP - 1,))

    def _surge(self):
        pool = self.others(healer=True)
        random.shuffle(pool)
        for i, a in enumerate(pool[:3]):
            self.strike(a, self.SURGE if i == 0 else self.JUMP, "nature")
        self.say("A band breaks, and all of the light that was behind it comes out at once: a Surge.")

    def tick(self, actor):
        super().tick(actor)
        if not self.boss.is_alive():
            return
        if not self.awake:
            if len(self._up()) < self.n_up:
                self._hold()
                self._surge()
            if not self._up() or self.hp() <= self.WAKE_AT:
                self._wake()

    def not_over(self):
        """However hard it's hit, it wakes up first."""
        if self.awake:
            return False
        self.boss.current_health = max(1, int(self.boss.max_health * self.WAKE_AT))
        self.boss.is_defeated = False
        self._wake()
        return True

    def _wake(self):
        self.awake = True
        self.phase = 2
        for m in self.adds():
            m.current_health = 0
        self._hold()
        self.boss._looks_like = self.AWAKE
        self.scene("hv_heart_free")
        self.hit_all(self.WAKE, "nature", braced_halves=True)
        self.say("The Heart Awake. All of the iron goes at the same moment, and what was red is gold. Two great wings of blue light open out from the sides of it, and the smiths have dropped their hammers.")

    def _beat(self):
        self.beats += 1
        self.hit_all(self.BEAT, "nature", braced_halves=True)
        self.say("The Great Beat. The whole room jumps.")

    def sig(self):
        self._count()
        if self.quiet:
            self.quiet -= 1
            if self.quiet:
                return True
            for a in self.allies():
                self._strip(a, "hv_quiet")
            self.hit_all(self.QUIET, "nature", braced_halves=True)
            unwarn(self.engine, "hv_quiet")
            self.say("It starts again by itself.")
            self.beats = 0
            return True
        if self.awake and self.hp() <= self.RACE_AT:
            self.phase = 3
            self.raced += 1
            if self.raced == 1:
                self.say("It's going faster and faster, and It Won't Slow Down.")
            self.hit_all(self.RACE + self.FASTER * (self.raced - 1), "nature", braced_halves=True)
            warn(self.engine, "hv_race", f"It Won't Slow Down: worse every turn ({self.raced}). Finish it", None, quiet=True)
            return False
        if self.awake:
            pool = self.people()
            for a in random.sample(pool, min(3, len(pool))):
                self.strike(a, self.STORM, "nature")
            if self.beats >= 3:
                self.quiet = self.HUSH
                for a in self.engine.living_allies():
                    self.effect_on(a, "hv_quiet", "The Beat Stops", 99, stat_mods={"healing_taken_pct": -100})
                warn(self.engine, "hv_quiet", "The Beat Stops: no healing until it starts again. Brace for it", self.HUSH)
                self.say("The Beat Stops. There isn't a sound anywhere, and nothing that you do for each other takes.")
                self._count()
                return True
        else:
            for m in self.adds("smith"):
                up = self._up()
                if up:
                    b = min(up, key=lambda x: x.current_health / x.max_health)
                    b.current_health = min(b.max_health, b.current_health + int(self.boss.max_health * self.MENDS))
            if self.every(6, 2) and len(self.adds("smith")) < 2:
                self.summon("Drum-Smith", 1, role="smith", hp=self.SMITH, damage=0.6, row="back")
                self.say("One of the Drum-Smiths runs in, and he starts hammering a band shut.")
        if self.turns % self.GAP == 0:
            self._beat()
            return True
        return False

    def end(self, victory):
        for k in ("hv_race", "hv_quiet"):
            unwarn(self.engine, k)
        for a in self.engine.allies:
            self._strip(a, "hv_quiet")
        if victory:
            self.say("You lower your hands. The bands are on the floor in pieces, and nobody's touching the drum. It's gone quiet, and you wait. And then it beats, slowly, all on its own.")
        super().end(victory)

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("smith") + sorted(self._up(), key=lambda m: m.current_health)[:1]
        if self.quiet == 1 or (not self.quiet and (self.turns + 1) % self.GAP == 0) or self.raced:
            out["defend"] += self.allies()


# ====================================================================== the trash: her back
@boss("Ironhook Harpooner")
class IronhookHarpooner(HvalTrash):
    """Hrafnir's throw, on a thinner line."""
    HELLO = ("\"Man on the rail!\" somebody shouts, and he means you.",)

    def boss_turn(self):
        if self.every(5, 2):
            pool = [a for a in self.allies() if _row(a) == "back" and not self.effect(a, "hv_reeled")]
            if pool:
                t = random.choice(pool)
                self.effect_on(t, "hv_reeled", "Reeled In", 1, stat_mods={"forced_front": 1})
                self.hit(t, self.set_damage(0.16))
                self.say(f"The harpooner's line goes round {t.name}, and they're Reeled In.")
                return True
        return super().boss_turn()


@boss("Loose Hook")
class LooseHook(HvalTrash):
    """They fly as one bird. Every one that goes down makes the rest quicker."""

    def lost(self, other):
        if other.name == self.boss.name:
            n = self.__dict__["_n"] = self.__dict__.get("_n", 0) + 1
            self.effect_on(self.boss, "hv_fast", f"Closing Up x{n}", 999, kind="buff", stat_mods={"haste": 25 * n})


@boss("Ironhook Winchman")
class IronhookWinchman(HvalTrash):
    """He winds. Stop him, or the front row goes with it."""
    ELITE = True
    HELLO = ("The winchman's got his back to you. He takes one look over his shoulder, and he starts winding a good deal faster.",)
    MECHS = [M("cast", "Haul Them In", every=5, first=1, effect="aoe", power=0.3, school="physical", window=2),
             M("blow", "Handspike", every=5, first=3, at="tank", turns=2, power=0.6, answer="defensive cooldown")]


@boss("Carrion Gull")
class CarrionGull(HvalTrash):
    """It goes for whoever's worst hurt."""

    def boss_turn(self):
        pool = self.allies()
        if pool and self.every(3, 1):
            t = min(pool, key=lambda a: a.current_health / max(1, a.health))
            self.engine._aggro[self.boss] = t
            self.effect_on(t, "hv_peck", "Pecked At", 3, kind="dot", potency=self.set_damage(0.03))
        return super().boss_turn()


# ====================================================================== the trash: the cutting deck
@boss("Deck Flenser")
class DeckFlenser(HvalTrash):
    """Ulfgrim taught him the cut."""
    HELLO = ("\"Mind the paint,\" says one of the flensers. There isn't any paint. It's all like that.",)
    MECHS = [M("stack", "Copying the Cut", every=2, first=1, at="tank", cap=5, power=0.02, dispel="bleed")]


@boss("Barrel Runner")
class BarrelRunner(HvalTrash):
    """There's powder in it. Kill him last, or stand well back."""
    HELLO = ("He's running flat out with a barrel on his shoulder, and he's got the look of somebody who's only just seen that it's lit.",)
    BLAST = 0.22

    def last_words(self):
        near = [e for e in self.engine.living_enemies()]
        for e in near:
            e.current_health = max(1, int(e.current_health - e.max_health * 0.3))
        for a in list(self.allies()):
            self.hit(a, self.set_damage(self.BLAST) // (2 if braced(a) else 1), "fire")
        self.say("The runner drops the barrel, and it goes off on everybody, his own side as well.")


@boss("Deck Foreman")
class DeckForeman(HvalTrash):
    """Everything he shouts at works harder. Get him first."""
    ELITE = True
    HELLO = ("\"Nobody's stopped for lunch!\" the foreman shouts. \"Why's everybody stopped?\"",)
    MECHS = [M("row", "Long Whip", every=5, first=3, turns=2, power=0.34, row="front")]

    def boss_turn(self):
        if self.every(3, 1) and self.kin():
            for e in self.kin():
                self.effect_on(e, "hv_driven", "Driven On", 3, kind="buff", stat_mods={"damage_dealt_pct": 25})
            self.say("The foreman cracks the whip over all of them. They're Driven On.")
            return True
        return super().boss_turn()

    def hint(self, out):
        super().hint(out)
        out["focus"].append(self.boss)


@boss("Deck Chainguard")
class DeckChainguard(HvalTrash):
    """He stands in front of whoever needs it."""

    def boss_turn(self):
        kin = [e for e in self.kin() if not self.effect(e, "hv_behind")]
        if self.every(4, 2) and kin:
            e = min(kin, key=lambda x: x.current_health / max(1, x.max_health))
            self.effect_on(e, "hv_behind", "Behind the Chain", 2, kind="buff", stat_mods={"damage_taken_pct": -0.6})
            self.say(f"The chainguard steps in front of the {e.name}.")
            return True
        return super().boss_turn()


# ====================================================================== the trash: the red halls
@boss("Wound Lamprey")
class WoundLamprey(HvalTrash):
    """It drinks, and it gives half of it to the one that's hungriest."""
    MECHS = [M("drain", "Rasping Tongue", every=4, first=2, at="lowest", power=0.13, school="nature")]


@boss("Sligra's Young")
class SligrasYoung(HvalTrash):
    """Small, soft, and there's always another one."""


@boss("Red Droplet")
class RedDroplet(HvalTrash):
    """Two of them run together and make one big one. Don't let them sit."""
    HELLO = ("The puddles are all moving, very slowly, toward each other.",)

    def boss_turn(self):
        twin = [e for e in self.kin() if e.name == self.boss.name]
        if self.turns >= 4 and twin and not self.__dict__.get("_ran"):
            self._ran = True
            o = min(twin, key=lambda e: e.current_health)
            self.boss.max_health += int(o.current_health)
            self.boss.current_health += int(o.current_health)
            o.current_health = 0
            self.grow("hv_ran", "Run Together", 60)
            self.say("Two of the droplets have Run Together, and what gets up is a good deal bigger.")
            return True
        return super().boss_turn()


@boss("Red Current")
class RedCurrent(HvalTrash):
    """It boils while it's left alone."""
    ELITE = True
    HELLO = ("The floor of the hall gets up, and it's hot.",)
    MECHS = [M("ramp", "Coming to the Boil", per=8, cap=6), M("row", "Boiling Over", every=4, first=2, turns=2, power=0.34, school="fire")]


@boss("Broken Link")
class BrokenLink(HvalTrash):
    """Jarnkett's leavings. It mends the others with itself."""

    def last_words(self):
        for e in self.engine.living_enemies():
            if e is not self.boss:
                e.heal(int(e.max_health * 0.2))
                self.effect_on(e, "hv_patched", "Patched", 999, kind="buff", stat_mods={"damage_taken_pct": -0.15})
        if self.engine.living_enemies():
            self.say("The link comes to bits, and the others pick up the bits. They're Patched.")


# ====================================================================== the trash: the heart
@boss("Pearl Sentinel")
class PearlSentinel(HvalTrash):
    """One of Perlind's shields."""
    HELLO = ("\"No further,\" say the sentinels, all together, and they've got her voice.",)
    MECHS = [M("reflect", "Small Moon", every=5, first=2, turns=2, power=0.07)]


@boss("Mother-of-Pearl Ray")
class PearlRay(HvalTrash):
    """It mends whatever's under it."""
    MECHS = [M("cast", "Coat of Pearl", every=4, first=2, effect="heal", power=0.3, window=2)]

    def _land_cast(self, m, held):
        super()._land_cast(m, held)
        for e in self.kin():
            e.heal(int(e.max_health * 0.18))


@boss("Iron Crawler")
class IronCrawler(HvalTrash):
    """It heats up like Vargrind does, and it doesn't last as long."""

    def boss_turn(self):
        self.heat = self.__dict__.get("heat", 0) + 1
        if self.heat >= 6:
            self.hit_all(0.3, "fire", braced_halves=True)
            self.boss.current_health = 0
            self.say("The crawler goes white hot, and it bursts.")
            return True
        self.effect_on(self.boss, "hv_hot", f"Heating Up x{self.heat}", 99, kind="buff", stat_mods={"damage_dealt_pct": 10 * self.heat, "damage_taken_pct": 0.08 * self.heat})
        return super().boss_turn()


@boss("Drum-Sworn")
class DrumSworn(HvalTrash):
    """He's still keeping the count. Every third turn, he hits the floor."""
    ELITE = True
    HELLO = ("\"One,\" says the Drum-Sworn. \"Two.\"",)
    MECHS = [M("blow", "Down Comes the Hammer", every=5, first=2, at="tank", turns=2, power=0.6, answer="defensive cooldown")]

    def boss_turn(self):
        left = 3 - self.turns % 3
        self.track("The Drum-Sworn's count", ["one", "two", "three"], at=(self.turns - 1) % 3, bad=(2,))
        if left == 3:
            self.hit_all(0.2, "nature", braced_halves=True)
            self.say("\"Three,\" says the Drum-Sworn, and the floor jumps.")
            return True
        return super().boss_turn()

    def end(self, victory):
        super().end(victory)
        self.track()

    def hint(self, out):
        super().hint(out)
        if (self.turns + 1) % 3 == 0:
            out["defend"] += self.allies()


@boss("Drum-Smith")
class DrumSmith(HvalTrash):
    """He mends iron. That's all he's ever done."""
    MECHS = [M("cast", "Mend the Iron", every=4, first=2, effect="heal", power=0.25, window=2)]
