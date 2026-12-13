"""THE UNMAPPED'S ORIGINALS (world/unmapped/originals.py): twenty boss scripts.

Kyle, 11 Dec 2026: "Have them very unique bro." Every original has one thing nobody else in the game does (its
signature, written by hand here) and two or three familiar shapes from patterns.py around it. They're fought at any
depth, scaled to the party, so the numbers sit at batch 5's normal level and the Unmapped's depth power does the rest.

The lines they say are plain: what happens, never why. Nothing here names an archive, its keeper or a wish.

  The Stitched Stag        its two halves take turns: one shrugs off spells, the other shrugs off weapons
  Mother Undertow          the water gets into everyone: healing on the whole party weakens, stack by stack
  The Many-Doored Man      every few turns a door opens, and whatever's behind it comes out
  Kettleback               pulls into its shell; the smoke from its chimneys spreads through the party
  The Open Seam            pulls someone through to the other sky; they come back hitting harder
  Nest of Wolves           a new head bursts out at 66% and 33%, and every head bites
  The Weeping Orrery       the rings line up one world at a time, and the party is weak to that world's school
  The Lantern Shepherd     lost lights drift in and make him stronger until they're put out
  The Hanging Colossus     hangs from above, so what falls lands on the back row
  The Twice-Born Drake     fire breath and frost breath in turn; anyone caught by both scalds
  The Fault                the ground shears, and the same people are hit again by the aftershock
  The Sand-Held Knight     once, near the end, the sand pulls him back together
  Maw of the Deep Trench   its lure draws in whoever's weakest
  The Mirror Twins         the dark twin answers weapons the way the glass answers spells
  The Tolling Bell         tolls you can stop; let it ring seven times and the last one is very loud
  The Salt Saint           crumbles as it's hurt, but its halo of salt grows sharper
  The Bottled Storm        lightning through the cracks, and when it's low enough, the cork goes
  Old Mother Thistle       every sleep she puts on someone feeds her garden
  The Heron of Seven Necks steals what protects you and keeps it
  The Sun That Came Through  dying: it hits harder every turn and takes more every turn
"""
import random

from combat.encounters import boss
from combat.encounters.base import braced, healer_of, is_offensive, is_spell, warn, unwarn
from combat.encounters.patterns import M, Patterned, _row


class Original(Patterned):
    """A Patterned boss with a signature of its own (sig), tried before the shapes each boss turn."""
    KIT = (0.8, 0.9)
    OPEN = ""                          # said as the fight starts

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

    def all_get(self, eid, name, turns, mods, kind="debuff", dispel=None):
        for a in self.allies():
            self.effect_on(a, eid, name, turns, stat_mods=mods, kind=kind, dispel=dispel)


# ====================================================================== UM1
@boss("The Stitched Stag")
class TheStitchedStag(Original):
    OPEN = "The two halves of the stag turn to look at you, a moment apart."
    MECHS = [M("blow", "Antler Charge", every=(4, 4), at="tank", turns=1, power=(0.4, 0.8)),
             M("stack", "Loose Thread", every=(4, 4), first=3, at="other", cap=(4, 4), power=(0.03, 0.04),
               cure="bleed", answer="stop the bleeding or heal through it")]

    def begin(self):
        self.half = "wild"

    def sig(self):
        self.half = "violet" if self.half == "wild" else "wild"
        self._strip(self.boss, "um_half")
        if self.half == "violet":
            self.effect_on(self.boss, "um_half", "Violet Half", 99, kind="buff",
                           stat_mods={"magic_damage_taken_pct": -40, "physical_damage_taken_pct": 20})
            warn(self.engine, "um_half", "The violet half: spells do less, weapons do more")
        else:
            self.effect_on(self.boss, "um_half", "Wild Half", 99, kind="buff",
                           stat_mods={"physical_damage_taken_pct": -40, "magic_damage_taken_pct": 20})
            warn(self.engine, "um_half", "The wild half: weapons do less, spells do more")
        return False


@boss("Mother Undertow")
class MotherUndertow(Original):
    OPEN = "Water pours off Mother Undertow's hands and doesn't stop."
    MECHS = [M("remove", "Pulled Under", every=(6, 6), first=4, at="other", turns=(2, 2), free=(0.06, 0.08),
               dot=(0.05, 0.08), school="frost"),
             M("cast", "Rising Water", every=(5, 4), first=3, power=(0.2, 0.35), school="frost")]

    def sig(self):
        if self.every(3, 2):
            for a in self.allies():
                self.stack_on(a, "um_waterlogged", "Waterlogged", 3, 6, stat="healing_taken_pct", per_stat=-10)
            self.say("The water gets into everyone. Healing on the party is weaker.")
            warn(self.engine, "um_waterlogged", "Waterlogged: healing on the whole party is weaker")
        return False


@boss("The Many-Doored Man")
class TheManyDooredMan(Original):
    OPEN = "The doors in the man's chest rattle in their frames."
    MECHS = [M("blow", "Long Fingers", every=(4, 4), at="lowest", turns=1, power=(0.35, 0.6))]
    DOORS = ("fire", "frost", "night", "ocean", "snow", "nothing")

    def sig(self):
        if not self.every(3, 2):
            return False
        door = random.choice(self.DOORS)
        if door == "fire":
            self.hit_all(0.15, "fire")
            self.say("A door opens on fire, and the fire comes out.")
        elif door == "frost":
            self.all_get("um_door_frost", "Cold from the Door", 2, {"haste": -20})
            self.say("A door opens on a frozen sea. The cold slows everyone down.")
        elif door == "night":
            for a in self.allies():
                if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3:
                    self.effect_on(a, "um_door_night", "The Quiet Night", 1, stat_mods={"silenced": 1})
            self.say("A door opens on a still night. Every caster's voice goes quiet.")
        elif door == "ocean":
            amt = int(self.boss.max_health * 0.04)
            self.boss.heal(amt)
            self.say(f"A door opens on a blue ocean, and the man drinks from it (+{amt}).")
        elif door == "snow":
            t = self.pick()
            if t is not None:
                self.effect_on(t, "um_door_snow", "Buried in Snow", 1, is_stun=True)
                self.say(f"A door opens on a blizzard and buries {t.name} in snow.")
        else:
            self.say("A door opens on nothing at all. Nothing comes out.")
        return True


@boss("Kettleback")
class Kettleback(Original):
    OPEN = "Smoke drifts from the chimneys on Kettleback's shell."
    MECHS = [M("wall", "Into the Shell", every=(6, 6), first=4, turns=(2, 2), power=(-0.6, -0.7),
               answer="it takes far less damage while it's in its shell"),
             M("spread", "Chimney Smoke", every=(5, 5), first=2, power=(0.035, 0.05), school="fire", dispel="magic"),
             M("row", "Shell Quake", every=(5, 4), first=3, turns=2, power=(0.25, 0.45))]


@boss("The Open Seam")
class TheOpenSeam(Original):
    OPEN = "Through the tear you can see a sky that isn't this one."
    MECHS = [M("reflect", "The Seam Closes", every=(6, 6), first=4, turns=(2, 2), power=(0.12, 0.2)),
             M("hold", "Stapled", every=(5, 5), first=3, count=(1, 2), turns=(1, 1))]

    def sig(self):
        if self.removed or not self.every(5, 2):
            return False
        t = self.pick()
        if t is None:
            return False

        def back(a):
            self.effect_on(a, "um_other_sky", "Seen the Other Sky", 3, kind="buff", stat_mods={"damage_dealt_pct": 25})
            self.say(f"{a.name} falls back through the seam, hitting harder for what they saw.")
        self.remove(t, 1, "Through the Seam", "um_through", on_return=back)
        self.say(f"The seam opens and {t.name} is pulled through to the other sky.")
        return True


@boss("Nest of Wolves")
class NestOfWolves(Original):
    OPEN = "One wolf growls. Somewhere inside it, another one answers."
    PHASES = (0.66, 0.33)
    PHASE_LINES = ("A second head forces its way out of the first one's mouth.",
                   "The third head comes out snarling.")
    MECHS = [M("stack", "Torn Flesh", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), cure="bleed",
               answer="stop the bleeding or heal through it"),
             M("ramp", "Pack Hunger", phase=3, per=(6, 8), cap=(6, 6))]

    def sig(self):
        if not self.every(2, 2):
            return False
        pool = self.allies()
        for t in random.sample(pool, min(self.phase, len(pool))):
            dealt = self.strike(t, 0.1)
            self.say(f"A head snaps at {t.name} ({dealt}).")
        return False


@boss("The Weeping Orrery")
class TheWeepingOrrery(Original):
    OPEN = "The rings begin to turn. Light drips from the little worlds."
    WORLDS = (("the amber world", "fire"), ("the blue world", "frost"), ("the red world", "shadow"),
              ("the pale world", "arcane"), ("the green world", "nature"))
    MECHS = [M("soak", "Tears of Light", every=(6, 6), first=5, turns=(2, 2), power=(1.1, 1.4), school="arcane"),
             M("ramp", "Spinning Faster", per=(3, 4), cap=(6, 6))]

    def sig(self):
        if not self.every(2, 1):
            return False
        name, school = random.choice(self.WORLDS)
        self.all_get("um_aligned", f"Under {name.title()}", 2, {"magic_damage_taken_pct": 15})
        self.hit_all(0.08, school)
        self.say(f"The rings line up under {name}. Its light falls on everyone.")
        return True


@boss("The Lantern Shepherd")
class TheLanternShepherd(Original):
    OPEN = "The shepherd raises his crook. Small lights gather at his feet."
    MECHS = [M("cast", "Dim the Lantern", every=(5, 4), first=3, effect="sleep", count=(2, 2), turns=(1, 1))]

    def sig(self):
        lights = self.adds("flock")
        n = len(lights)
        if n:
            self.effect_on(self.boss, "um_flock", f"The Flock x{n}", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": 8 * n, "damage_taken_pct": -0.05 * n})
            warn(self.engine, "um_flock", f"The Flock: {n} lost {'light makes' if n == 1 else 'lights make'} "
                                          "the shepherd stronger")
        elif self.effect(self.boss, "um_flock"):
            self._strip(self.boss, "um_flock")
            unwarn(self.engine, "um_flock")
        if self.every(4, 2) and n < 4:
            self.summon("Lost Light", 2, role="flock", hp=0.025, damage=0.3, row="front")
            self.say("Two more lost lights drift in to join the flock.")
            return True
        return False


@boss("The Hanging Colossus")
class TheHangingColossus(Original):
    OPEN = "Soil rains down from the roots above. The colossus hangs there, upside down, and reaches."
    MECHS = [M("blow", "Falling Arm", every=(5, 4), at="tank", turns=2, power=(0.5, 0.9), stun=True),
             M("hold", "Root Snare", every=(6, 5), first=4, count=(1, 2), turns=(1, 1)),
             M("drain", "The Roots Drink", every=(4, 4), first=3, at="lowest", power=(0.2, 0.35), school="nature")]

    def sig(self):
        if self.every(4, 2):
            back = [a for a in self.allies() if _row(a) == "back"]
            if back:
                for a in back:
                    self.strike(a, 0.15)
                self.say("Stone and soil fall from above onto the back row.")
        return False


@boss("The Twice-Born Drake")
class TheTwiceBornDrake(Original):
    OPEN = "The lower drake breathes smoke. The upper one breathes frost."

    MECHS = [M("blow", "Twin Bite", every=(4, 4), at="tank", turns=1, power=(0.4, 0.75))]

    def begin(self):
        self.next = "fire"
        self.burned = {}

    def sig(self):
        if not self.every(3, 2):
            return False
        row = random.choice(["front", "back"])
        pool = [a for a in self.allies() if _row(a) == row] or self.allies()
        school = self.next
        for a in pool:
            self.strike(a, 0.22, school)
            other = "frost" if school == "fire" else "fire"
            if self.burned.get(a) == other and self.turns - self.burned.get((a, "t"), -99) <= 4:
                self.effect_on(a, "um_steam", "Scalding Steam", 3, kind="dot",
                               potency=self.set_damage(0.05), school="fire", dispel="magic")
                self.say(f"Fire and frost meet on {a.name}. Scalding steam!")
            self.burned[a] = school
            self.burned[(a, "t")] = self.turns
        self.say(f"{'Fire' if school == 'fire' else 'Frost'} breath sweeps the {row} row.")
        self.next = "frost" if school == "fire" else "fire"
        return True


# ====================================================================== UM2
@boss("The Fault")
class TheFault(Original):
    OPEN = "The two halves of the Fault grind against each other. Neither will move back into line."
    MECHS = [M("blow", "Magma Fist", every=(4, 4), at="tank", turns=1, power=(0.4, 0.8), school="fire"),
             M("soak", "Shear", every=(7, 6), first=6, turns=(2, 2), power=(1.1, 1.4))]

    def begin(self):
        self.after = None

    def sig(self):
        if self.after is not None:
            pool = [a for a in self.after if a.is_alive() and a in self.allies()]
            for a in pool:
                self.strike(a, 0.15)
            if pool:
                self.say("The aftershock hits the same people again.")
            self.after = None
            unwarn(self.engine, "um_aftershock")
            return bool(pool)
        if self.every(5, 3):
            got = random.sample(self.allies(), min(2, len(self.allies())))
            for a in got:
                self.strike(a, 0.2)
            self.after = got
            names = " and ".join(a.name for a in got)
            self.say(f"The ground shears under {names}.")
            warn(self.engine, "um_aftershock", f"An aftershock is coming for {names}", 1)
            return True
        return False


@boss("The Sand-Held Knight")
class TheSandHeldKnight(Original):
    OPEN = "Sand pours from the knight's missing side, and the shape of him holds."
    MECHS = [M("blow", "Greatsword", every=(4, 4), at="tank", turns=1, power=(0.45, 0.85)),
             M("stack", "Sand in the Joints", every=(4, 4), first=3, at="other", cap=(3, 3), stat="haste",
               per=(-10, -12), dispel="magic", answer="a magic dispel clears it")]

    def begin(self):
        self.reformed = False

    def sig(self):
        if not self.reformed and self.hp() <= 0.2:
            self.reformed = True
            amt = int(self.boss.max_health * 0.25)
            self.boss.heal(amt)
            self.say(f"The sand rushes back into the knight's shape. He stands up again (+{amt}).")
            return True
        return False


@boss("Maw of the Deep Trench")
class MawOfTheDeepTrench(Original):
    OPEN = "A pale light bobs above the Maw. It's very hard to look away from."
    MECHS = [M("drain", "Needle Teeth", every=(4, 4), first=3, at="tank", power=(0.25, 0.45)),
             M("stack", "Cold of the Deep", every=(4, 4), first=2, at="other", cap=(4, 4), power=(0.03, 0.045),
               school="frost", dispel="magic", answer="a magic dispel clears it")]

    def sig(self):
        if not self.every(5, 4):
            return False
        pool = self.allies()
        if not pool:
            return False
        t = min(pool, key=lambda a: a.current_health / max(1, a.health))
        self.effect_on(t, "um_lure", "Drawn to the Light", 1, is_stun=True)
        self.effect_on(t, "um_lure_open", "Close to the Teeth", 2, stat_mods={"damage_taken_pct": 0.3})
        self.say(f"The lure sways, and {t.name} walks toward it.")
        return True


@boss("The Mirror Twins")
class TheMirrorTwins(Original):
    OPEN = "The pale twin moves. A moment later, the dark one does the same."
    MECHS = [M("reflect", "Silvered Glass", every=(7, 6), first=3, turns=(2, 2), power=(0.12, 0.2)),
             M("cast", "Shattering", every=(5, 4), first=4, power=(0.2, 0.35), school="arcane")]

    def begin(self):
        self.answer = 0

    def sig(self):
        if self.answer:
            self.answer -= 1
            if not self.answer:
                unwarn(self.engine, "um_answer")
        elif self.every(7, 6):
            self.answer = 2
            warn(self.engine, "um_answer", "The dark twin answers: weapons that hit the twins come back", 2)
            self.say("The dark twin turns to face you. Whatever hits it now will come back.")
        return False

    def on_ability(self, actor, ability, target, ok):
        super().on_ability(actor, ability, target, ok)
        if not ok or not self.answer or is_spell(ability) or not is_offensive(ability):
            return
        targets = target if isinstance(target, (list, tuple)) else [target]
        if self.boss in targets and actor in self.allies():
            dealt = self.hit(actor, self.set_damage(0.12), "shadow")
            self.say(f"The dark twin answers {actor.name}'s blow with the same blow ({dealt}).")


@boss("The Tolling Bell")
class TheTollingBell(Original):
    OPEN = "The skull inside the bell swings, and the first toll rings."
    MECHS = [M("blow", "Skull Clapper", every=(4, 4), first=3, at="tank", turns=1, power=(0.4, 0.8))]

    def begin(self):
        self.tolls = 1

    def sig(self):
        held = self.gathered()
        if held and held.get("toll"):
            self.tolls += 1
            unwarn(self.engine, "um_toll")
            if self.tolls >= 7:
                self.hit_all(0.45, "shadow")
                self.say("The seventh toll. The sound is enormous.")
                self.tolls = 0
            else:
                self.hit_all(0.05, "shadow")
                self.say(f"The bell tolls. That's {self.tolls}.")
            warn(self.engine, "um_tolls", f"Tolls: {self.tolls} of 7")
            return True
        if not self.casting() and self.every(3, 2):
            self.gather("Toll", window=1, toll=True)
            warn(self.engine, "um_toll", "The bell is about to toll", 1)
            return True
        return False

    def tick(self, actor):
        super().tick(actor)
        if not self.casting():
            unwarn(self.engine, "um_toll")


@boss("The Salt Saint")
class TheSaltSaint(Original):
    OPEN = "Brine runs from the saint's eyes. Salt crystals turn slowly around its head."
    MECHS = [M("stack", "Brine Tears", every=(4, 4), first=2, at="healer", cap=(3, 3), stat="healing_power_pct",
               per=(-10, -12), dispel="magic", answer="a magic dispel clears it")]

    def begin(self):
        self.crumbled = 0

    def sig(self):
        lost = int((1 - self.hp()) * 4)
        if lost > self.crumbled:
            self.crumbled = lost
            self.effect_on(self.boss, "um_crumble", "Crumbling", 99, kind="buff",
                           stat_mods={"damage_taken_pct": 0.08 * lost})
            self.say("Pieces of the saint fall away. It's coming apart.")
        if self.every(4, 3):
            power = 0.15 + 0.04 * self.crumbled
            row = random.choice(["front", "back"])
            for a in [a for a in self.allies() if _row(a) == row]:
                self.strike(a, power)
            self.say(f"The halo of salt sweeps the {row} row. It's sharper now.")
            return True
        return False


@boss("The Bottled Storm")
class TheBottledStorm(Original):
    OPEN = "Lightning crawls along the inside of the glass."
    MECHS = [M("ramp", "Pressure", per=(4, 6), cap=(6, 6))]

    def begin(self):
        self.popped = False

    def sig(self):
        if not self.popped and self.hp() <= 0.3:
            self.popped = True
            self.telegraph("um_cork", None, 2, "The cork is about to go")
            self.say("The cork shudders in the neck of the bottle.")
            return True
        if self.telegraphed("um_cork") and self.tele_due("um_cork"):
            self.hit_all(0.35, "nature", braced_halves=True)
            self._strip(self.boss, "enc_pressure")
            self.ramp = 0
            self.say("The cork pops, and the storm comes out all at once.")
            return True
        if self.every(2, 2):
            pool = self.allies()
            for _ in range(3):
                if pool:
                    t = random.choice(pool)
                    self.strike(t, 0.08, "nature")
            self.say("Lightning arcs out through the cracks.")
        return False


@boss("Old Mother Thistle")
class OldMotherThistle(Original):
    OPEN = "The faces on her back stir in their sleep."
    MECHS = [M("cast", "Lullaby of the Garden", every=(5, 4), first=3, effect="sleep", count=(2, 2), turns=(1, 1)),
             M("hold", "Bramble Grasp", every=(6, 5), first=5, count=(1, 1), turns=(1, 1)),
             M("stack", "Thorns", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.04), cure="bleed",
               answer="stop the bleeding or heal through it")]

    def _land_cast(self, m, held):
        super()._land_cast(m, held)
        if m.kw.get("effect") == "sleep":
            asleep = sum(1 for a in self.allies() if self.effect(a, f"enc_{m.key}"))
            if asleep:
                amt = int(self.boss.max_health * 0.03 * asleep)
                self.boss.heal(amt)
                self.say(f"New faces bloom in the garden on her back. She mends (+{amt}).")


@boss("The Heron of Seven Necks")
class TheHeronOfSevenNecks(Original):
    OPEN = "Seven necks rise. Seven beaks, each holding something that isn't the heron's."
    MECHS = [M("blow", "Spearing Beak", every=(4, 4), first=3, at="lowest", turns=1, power=(0.35, 0.65))]

    def begin(self):
        self.taken = 0

    def sig(self):
        if not self.every(4, 2):
            return False
        from combat.status_effects import EffectType
        for a in random.sample(self.allies(), len(self.allies())):
            buffs = [e for e in getattr(a, "active_effects", []) or []
                     if getattr(e, "effect_type", None) == EffectType.BUFF and not getattr(e, "real_time_seconds", None)]
            if buffs:
                e = max(buffs, key=lambda x: getattr(x, "duration", 0))
                self._strip(a, e.effect_id)
                self.taken = min(7, self.taken + 1)
                self.effect_on(self.boss, "um_stolen", f"Stolen Things x{self.taken}", 99, kind="buff",
                               stat_mods={"damage_dealt_pct": 6 * self.taken})
                self.say(f"A beak darts in and takes {e.name} from {a.name}.")
                return True
        dealt = self.strike(self.pick(), 0.2) if self.allies() else 0
        self.say(f"Nothing worth taking. A beak stabs instead ({dealt}).")
        return True


@boss("The Sun That Came Through")
class TheSunThatCameThrough(Original):
    OPEN = "The red sun on its shoulders gutters. Its light is going out."
    PHASES = (0.3,)
    PHASE_LINES = ("The sun cracks wide open.",)
    MECHS = [M("row", "Corona", every=(4, 4), first=2, turns=2, power=(0.28, 0.5), school="fire"),
             M("soak", "Collapse", phase=2, every=(5, 5), first=1, turns=(2, 2), power=(1.2, 1.5), school="fire")]

    def begin(self):
        self.dying = 0

    def sig(self):
        self.dying = min(10, self.dying + 1)
        self.effect_on(self.boss, "um_dying", f"Dying Light x{self.dying}", 99, kind="buff",
                       stat_mods={"damage_dealt_pct": 4 * self.dying, "damage_taken_pct": 0.02 * self.dying})
        warn(self.engine, "um_dying", f"Dying Light: it hits harder and takes more every turn ({self.dying})")
        return False
