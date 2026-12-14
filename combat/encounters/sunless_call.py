"""THE SUNLESS CALL, the Tempest raid (tools/build_sunless_call.py, claude/raid_sunless_call_creatures_prompts.md).

Kyle, 13 Dec 2026: "First a boat, you fight off the chorus of nine as they try to sink the boat. then we arrive at the
edge of the whirlpool and clear trash then the boss....then we go under", and the god at the bottom is Shadow of Tethys,
whom the naga have got wrong: "They don't know what the gods look like....so it comes out twisted and wrong", and
"even a shadow of his image strongly resists being twisted."

    THE CHORUS OF NINE    nine sirens round the boat, singing its hull apart. The hull is a bar of its own: the song
                          wears it down every round, the Broken Voices fastest, and if it gives way the boat goes down
                          with everyone on it. Kill the singers before the singing kills the boat.
    TIDEWARDEN SSARATH    the naga general holding the rim: a barbed trident, breakers down the rows, his lieutenants
                          called in, and a rogue wave everyone shares.
    THE DROWNING HAND     a water elemental whose lower half is the vortex. It drags whoever stands in the back row to
                          the front, and they drown a little more every turn they stay there.
    HIGH TIDECALLER       the summoning's priestess. Her Call From Below has to be broken: every one that lands feeds
    YSANDRA               the shadow and brings up a Spawn of the Shadow. She silences the casters with a hymn.
    SHADOW OF TETHYS      the naga's god, and not their god at all. The Weight presses on everyone and never lifts.
                          He seals someone away in the dark, and the party has to break them out. Each phase another
                          piece of the naga's mould tears off him, and every piece that goes lets more of him through.

The raid's elites can't be stunned (Gallery Zero's rule, combat/encounters/gallery_zero.steady). Lines say what
happens, plainly, and never name what he is.
"""
import random

from combat.encounters import boss
from combat.encounters.base import tank_of, warn, unwarn
from combat.encounters.gallery_zero import steady
from combat.encounters.patterns import M, Patterned

LOW, HIGH, BROKEN = "Chorus Siren, the Low Voice", "Chorus Siren, the High Voice", "Chorus Siren, the Broken Voice"


class SunlessBoss(Patterned):
    """Level 60, raid strength, three phases, like Gallery Zero's."""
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
                self.on_phase(self.phase)
        if self.sig():
            return True
        return super().boss_turn()

    def on_phase(self, phase):
        pass


class SunlessTrash(Patterned):
    KIT = (1.0, 1.0)
    ELITE = False

    def start(self):
        super().start()
        if self.ELITE:
            steady(self)


# ====================================================================== the boat
@boss("The Chorus of Nine")
class TheChorusOfNine(SunlessBoss):
    """The hull is the fight's clock. Every singer alive wears it down each round, a Broken Voice three times as
    fast, and at nothing the boat breaks up under the party."""
    OPEN = ("Nine voices rise out of the sea round the boat, and the planks start to groan in time with them. "
            "The hull won't take this for long.")
    PHASE_LINES = ("The Chorus sings louder, and the boat's ribs start to crack.",
                   "The last of the Chorus scream together, and the sea round the boat goes white.")
    MECHS = [M("cast", "Song of the Deep", every=5, first=3, effect="aoe", power=0.28, school="nature", window=2),
             M("stack", "Drowned Hearing", every=4, first=2, at="other", cap=4, power=0.03, school="nature",
               dispel="magic"),
             M("row", "Wave Over the Rail", every=5, turns=2, power=0.45, school="frost"),
             M("soak", "The Sea Comes Aboard", every=7, turns=2, power=1.4, school="frost")]
    VOICES = ((LOW, 2), (HIGH, 3), (BROKEN, 3))
    VOICE_HP = 0.10
    WEAR, BROKEN_WEAR = 0.4, 0.8            # hull lost a round, for each singer and again for each Broken Voice

    def begin(self):
        self.hull = 100.0
        for name, n in self.VOICES:
            self.summon(name, n, role="voice", hp=self.VOICE_HP, damage=0.7, row="back")
        self._hull_line()

    def _singers(self):
        alive = [e for e in self.engine.living_enemies() if e.name in (LOW, HIGH, BROKEN)]
        return alive, sum(1 for e in alive if e.name == BROKEN)

    def _hull_line(self):
        warn(self.engine, "sun_hull", f"The hull: {max(0, int(self.hull))}%. Kill the singers before it breaks, "
             "and the Broken Voices first")

    def sig(self):
        alive, broken = self._singers()
        wear = self.WEAR * (len(alive) + 1) + self.BROKEN_WEAR * broken
        self.hull -= wear
        if self.hull <= 0:
            self.hull = 0
            self.say("The hull gives way, and the sea closes over the boat.")
            for a in list(self.allies()):
                a.current_health = 0
            unwarn(self.engine, "sun_hull")
            return True
        self._hull_line()
        if self.hull < 35 and not getattr(self, "_low_said", False):
            self._low_said = True
            self.say("Water's coming up through the deck now.")
        return False

    def end(self, victory):
        unwarn(self.engine, "sun_hull")


# ====================================================================== the rim
@boss("Tidewarden Ssarath")
class TidewardenSsarath(SunlessBoss):
    OPEN = "Tidewarden Ssarath sets his trident against the rim. \"Nothing comes down to the Call,\" he says."
    PHASE_LINES = ("Ssarath strikes the rim with his shield, and his lieutenants come up out of the surf.",
                   "The vortex roars behind Ssarath, and he fights like there's nowhere left to go.")
    MECHS = [M("blow", "Barbed Trident", every=4, at="tank", turns=2, power=0.95, answer="defensive cooldown"),
             M("row", "Breaker", every=5, turns=2, power=0.5, school="frost"),
             M("stack", "Barb Wound", every=4, first=3, at="tank", cap=4, power=0.035, dispel="bleed"),
             M("summon", "Lieutenants of the Rim", phase=2, every=1, creature="Sunless Myrmidon", count=2, hp=0.05,
               damage=0.6),
             M("wall", "Turtle-Shell Guard", every=7, first=5, power=-0.5, turns=2),
             M("timer", "Nowhere Left to Go", phase=3, after=4, per=8, cap=6),
             M("soak", "Rogue Wave", every=6, turns=2, power=1.6, school="frost")]


# ====================================================================== the descent
@boss("The Drowning Hand")
class TheDrowningHand(SunlessBoss):
    """The Pull: whoever is in the back row is dragged to the front, and drowns a little more every turn they're kept
    there. A dispel or a defensive lets them go."""
    OPEN = "The Drowning Hand rises out of the vortex wall and reaches for the back of the party."
    PHASE_LINES = ("The current in the Drowning Hand turns faster, and the wreckage in it starts to fly.",
                   "The Drowning Hand pulls with everything it has.")
    MECHS = [M("blow", "Open Hand", every=4, at="tank", turns=2, power=0.95, school="frost",
               answer="defensive cooldown"),
             M("hold", "Held Under", every=6, first=4, count=1, turns=1, power=0.12, school="frost"),
             M("row", "Churn", every=5, turns=2, power=0.5, school="frost"),
             M("ramp", "Faster Current", phase=3, per=8, cap=6),
             M("soak", "The Undertow Takes Everything", every=7, turns=2, power=1.6, school="frost")]
    PULL_EVERY, DROWN = 4, 0.045

    def begin(self):
        self.pulled = None

    def sig(self):
        if self.pulled is not None:
            a = self.pulled
            if not a.is_alive() or not self.effect(a, "sun_pulled"):
                self.pulled = None
                unwarn(self.engine, "sun_pull")
        if self.pulled is None and self.every(self.PULL_EVERY, 3):
            from combat import rows
            back = [a for a in self.allies() if rows.row_of(a) == "back"]
            if back:
                a = random.choice(back)
                self.effect_on(a, "sun_pulled", "The Pull", 3, stat_mods={"forced_front": 1}, dispel="magic")
                self.effect_on(a, "sun_pulled_dot", "Drowning", 3, kind="dot",
                               potency=self.set_damage(self.DROWN), school="frost", dispel="magic")
                self.pulled = a
                warn(self.engine, "sun_pull", f"The Pull: {a.name} is dragged into the front row and drowning. "
                     "A magic dispel lets them go", 3, a)
                self.say(f"The Drowning Hand drags {a.name} out of the back row and holds them under.")
                return True
        return False


# ====================================================================== the floor
@boss("High Tidecaller Ysandra")
class HighTidecallerYsandra(SunlessBoss):
    """Call From Below is the cast to break: every one that lands heals her and brings up a Spawn of the Shadow."""
    OPEN = ("High Tidecaller Ysandra doesn't stop chanting. Behind her, something in the black water is listening, "
            "and it isn't pleased.")
    PHASE_LINES = ("Ysandra's acolytes take up the chant with her.",
                   "Ysandra's eyes go completely black, and the black water rises round her.")
    MECHS = [M("blow", "Black Water Bolt", every=4, at="tank", turns=2, power=0.9, school="shadow",
               answer="defensive cooldown"),
             M("cast", "Drowned Hymn", every=6, first=4, effect="silence", turns=2, window=2),
             M("spread", "Ink in the Veins", every=4, power=0.04, school="shadow", dispel="magic"),
             M("summon", "The Acolytes Sing", phase=2, every=1, creature="Sunless Acolyte", count=2, hp=0.05,
               damage=0.6),
             M("timer", "The Water Rises", phase=3, after=4, per=8, cap=6),
             M("soak", "Tide of Black Water", every=7, turns=2, power=1.5, school="shadow")]
    CALL_EVERY, CALL_HEAL = 5, 0.06

    def sig(self):
        held = self.gathered()
        if held and held.get("mech") == "sun_call":
            unwarn(self.engine, "sun_call")
            self.boss.heal(int(self.boss.max_health * self.CALL_HEAL))
            self.summon("Spawn of the Shadow", 1, role="spawn", hp=0.05, damage=0.7, row="front")
            self.say("The Call From Below lands. Ysandra drinks it in, and a piece of the dark climbs up out of the "
                     "water.")
            return True
        if not self.casting() and self.every(self.CALL_EVERY, 3):
            self.gather("Call From Below", window=2, mech="sun_call")
            warn(self.engine, "sun_call", "Call From Below: interrupt it, or it heals her and brings up a Spawn", 2)
            self.say("Ysandra lifts the black pearl and begins the Call From Below.")
            return True
        return False


@boss("Shadow of Tethys")
class ShadowOfTethys(SunlessBoss):
    """The Weight never lifts and grows every round. Sealed Away takes someone out of the fight until the party
    breaks them out. Each phase a piece of the naga's mould tears off, and he hits harder for it."""
    OPEN = ("The black water goes perfectly still, and a man stands up out of it. The naga's crown is cracked on his "
            "head. He looks at what they made of him, and then he looks at you.")
    PHASE_LINES = ("The naga's extra arms tear away from his ribs and dissolve into ink. What's left of him is "
                   "heavier for it.",
                   "The serpent's tail breaks apart at his feet, and the crown slides from his head. The room goes dark "
                   "and quiet.")
    MECHS = [M("blow", "A Man's Hand", every=4, at="tank", turns=2, power=1.0, school="frost",
               answer="defensive cooldown"),
             M("cast", "Sunless Silence", every=6, first=4, effect="silence", turns=2, window=2),
             M("remove", "Sealed Away", every=7, first=5, at="other", turns=3, free=0.05, dot=0.03, school="frost"),
             M("row", "The Deep Presses", every=5, turns=2, power=0.5, school="frost"),
             M("soak", "All the Weight of the Sea", every=7, turns=2, power=1.7, school="frost")]
    WEIGHT = 0.010               # The Weight on everyone, a share of a set hit, one more stack each round
    TORN = {2: 20, 3: 45}        # damage_dealt_pct once each piece of the mould has torn away

    def begin(self):
        self.weight = 0

    def on_phase(self, phase):
        if phase in self.TORN:
            self.effect_on(self.boss, "sun_torn", "Less of Their God, More of Him", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": self.TORN[phase]})

    def sig(self):
        self.weight += 1
        each = self.set_damage(self.WEIGHT * self.weight)
        for a in list(self.allies()):
            self.hit(a, each, "frost")
        warn(self.engine, "sun_weight", f"The Weight: {self.weight}, heavier every round. Finish it")
        return False

    def end(self, victory):
        unwarn(self.engine, "sun_weight")


# ====================================================================== the trash with a trick
@boss("Breakwater Golem")
class BreakwaterGolem(SunlessTrash):
    ELITE = True
    MECHS = [M("blow", "Anchor Fist", every=4, at="tank", turns=2, power=0.7, answer="defensive cooldown"),
             M("row", "Breakwater Stomp", every=5, turns=2, power=0.35)]


@boss("Wreck-Crab Matriarch")
class WreckCrabMatriarch(SunlessTrash):
    ELITE = True
    MECHS = [M("wall", "Into the Wreck", every=6, first=4, power=-0.5, turns=2),
             M("blow", "Crushing Claw", every=4, at="tank", turns=2, power=0.7, answer="defensive cooldown")]


@boss("Sunless Acolyte")
class SunlessAcolyte(SunlessTrash):
    ELITE = True
    MECHS = [M("cast", "Prayer to the Wrong God", every=5, first=3, effect="heal", power=0.15, window=2)]


@boss("Pearl-Warden")
class PearlWarden(SunlessTrash):
    ELITE = True
    MECHS = [M("reflect", "Black Pearl Shield", every=5, first=3, turns=2, power=0.12)]


@boss("Sunless Wavecaller")
class SunlessWavecaller(SunlessTrash):
    MECHS = [M("cast", "Wall of Dark Water", every=4, first=2, effect="aoe", power=0.18, school="frost", window=1)]


@boss("Tide Hound")
class TideHound(SunlessTrash):
    MECHS = [M("blow", "Pounce from the Surf", every=3, first=2, at="healer", turns=1, power=0.35,
               answer="it's going for the healer")]


@boss("Glassfin Shoal")
class GlassfinShoal(SunlessTrash):
    MECHS = [M("ramp", "The Shoal Tightens", per=8, cap=6)]


@boss("Crushed Wraith")
class CrushedWraith(SunlessTrash):
    MECHS = [M("spread", "The Weight Above", every=4, power=0.03, school="shadow", dispel="magic")]


@boss("Hushed Drowner")
class HushedDrowner(SunlessTrash):
    MECHS = [M("cast", "Swallowed Sound", every=5, first=2, effect="silence", turns=1, window=1)]


@boss("Sunless Angler")
class SunlessAngler(SunlessTrash):
    MECHS = [M("blow", "The Lure", every=4, first=2, at="back", turns=1, power=0.3, school="nature",
               answer="it's reaching for the back row")]
