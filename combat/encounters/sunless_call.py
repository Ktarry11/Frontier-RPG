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

The raid's elites can't be stunned (Gallery Zero's rule, combat/encounters/raid.RaidTrash). Lines say what
happens, plainly, and never name what he is.
"""
import random

from combat.encounters import boss
from combat.encounters.base import healer_of, tank_of, warn, unwarn
from combat.encounters.patterns import M, Patterned
from combat.encounters.raid import RaidBoss, RaidTrash

LOW, HIGH, BROKEN = "Chorus Siren, the Low Voice", "Chorus Siren, the High Voice", "Chorus Siren, the Broken Voice"


class SunlessBoss(RaidBoss):
    """The Sunless Call's bosses."""


class SunlessTrash(RaidTrash):
    RAID = "sunless_call"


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
    SHORT = {"name": "The Ninth Note", "turns": 3, "guard": 0.0, "shield": 0.07, "reward": 0.3, "open": "Out of Breath",
             "job": "break the shield of sound round the Chorus before the note ends"}
    NOTE_HULL, NOTE_HIT = 15, 0.6
    NORMAL = {"shield": 0.07, "note": NOTE_HIT, "hull": NOTE_HULL, "voice_hp": 0.05}
    ATLAS = (("The Hull", "Starts at 100%. Each round it loses 0.4% for the Chorus and for every singer alive, and "
                          "0.8% more for every Broken Voice. At 0% the boat sinks and everyone dies. The eight singers "
                          "have {hp:voice_hp} health each."),
             ("The Ninth Note", "At 66% and 33% health, holds one note for 3 turns inside a shield that absorbs "
                                "{hp:shield} damage. Break it and the Chorus takes 30% more damage for 2 turns. If the "
                                "note ends first, everyone takes {dmg:note} Nature damage and the hull loses "
                                "{v:hull}%."))
    VOICES = ((LOW, 2), (HIGH, 3), (BROKEN, 3))
    VOICE_HP = 0.05
    WEAR, BROKEN_WEAR = 0.4, 0.8            # hull lost a round, for each singer and again for each Broken Voice

    def begin(self):
        self.hull = 100.0
        for name, n in self.VOICES:
            self.summon(name, n, role="voice", hp=self.VOICE_HP, damage=0.7, row="back")
        self._hull_line()

    def on_phase(self, phase):
        self.start_short()

    def short_done(self):
        e = self.effect(self.boss, "raid_short")
        return e is None or getattr(e, "absorb", 0) <= 0

    def short_won(self):
        self.say("The Ninth Note cracks in the middle, and the Chorus chokes on it.")

    def short_failed(self):
        self.hull = max(1, self.hull - self.NOTE_HULL)
        self.hit_all(self.NOTE_HIT, "nature", braced_halves=True)
        self._hull_line()
        self.say("The Ninth Note ends, and every nail in the boat jumps.")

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

    def hint(self, out):
        super().hint(out)
        if self.short is None:
            out["focus"] += sorted(self.adds("voice"), key=lambda e: e.name != BROKEN)
        else:
            out["focus"] += [self.boss]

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
             M("wall", "Turtle-Shell Guard", every=7, first=5, power=-0.5, turns=2),
             M("timer", "Nowhere Left to Go", phase=3, after=4, per=8, cap=6),
             M("soak", "Rogue Wave", every=6, turns=2, power=1.6, school="frost")]
    SHORT = {"name": "Lieutenants of the Rim", "turns": 4, "guard": 0.9, "reward": 0.3, "open": "Shell Cracked",
             "job": "kill his lieutenants, who heal him every turn they stand"}
    LT_HP, LT_HEAL = 0.05, 0.02
    NORMAL = {"lt_hp": LT_HP, "lt_heal": LT_HEAL}
    ATLAS = (("Lieutenants of the Rim", "At 66% and 33% health, for up to 4 turns, he does nothing and takes 90% less "
                                        "damage while two Sunless Myrmidons with {hp:lt_hp} health fight in front of "
                                        "him. Each one alive heals him for {pct:lt_heal} of his health every turn. If "
                                        "both die, he takes 30% more damage for 2 turns. If time runs out, they keep "
                                        "fighting beside him."),)

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.summon("Sunless Myrmidon", 2, role="short", hp=self.LT_HP, damage=0.7, row="front")

    def short_turn(self):
        n = len(self.adds("short"))
        if n:
            self.boss.heal(int(self.boss.max_health * self.LT_HEAL * n))
            self.say("The lieutenants close up round Ssarath and pour the sea over his wounds.")

    def short_won(self):
        self.say("The Lieutenants of the Rim are down, and there's a crack right across Ssarath's shell.")

    def short_failed(self):
        self.say("Ssarath steps out from behind his lieutenants, and now you've got all three of them.")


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
    SHORT = {"name": "The Fist Closes", "turns": 3, "guard": 0.8, "reward": 0.3, "open": "Broken Fingers",
             "job": "break the fingers or heal your friends free of the water"}
    PULL_EVERY, DROWN = 4, 0.045
    FINGER_HP, FILL, SQUEEZE = 0.045, 0.5, 0.8
    NORMAL = {"every": PULL_EVERY, "drown": DROWN, "finger_hp": FINGER_HP, "fill": FILL, "squeeze": SQUEEZE}
    ATLAS = (("The Pull", "Magic. Every {v:every} turns, drags a party member from the back row to the front for 3 "
                          "turns and deals {dmg:drown} Frost damage to them each turn. Dispelling it lets them go."),
             ("The Fist Closes", "At 66% and 33% health, for up to 3 turns, it does nothing and takes 80% less damage "
                                 "while it holds 2 party members, who can't act. Each is held by a finger with "
                                 "{hp:finger_hp} health. Killing the finger frees them, and so does healing them for "
                                 "{pct:fill} of their health. Free both and it takes 30% more damage for 2 turns. "
                                 "Anyone still held at the end takes {dmg:squeeze} Frost damage."))

    def begin(self):
        self.pulled = None
        self.held = []                  # the short phase: (ally, the finger round them)

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        tank, healer = tank_of(self.engine), healer_of(self.engine)
        pool = [a for a in self.allies() if a is not tank and a is not healer]
        self.held = []
        for a in random.sample(pool, min(2, len(pool))):
            made = self.summon("Finger of the Deep", 1, role="short", hp=self.FINGER_HP, damage=0.0, row="front")
            if not made:
                continue
            made[0].name = f"Finger round {a.name}"
            e = self.effect_on(a, "sun_fist", "Held in the Fist", 99, is_stun=True)
            if e is not None:
                e.heal_absorb = int(a.health * self.FILL)
            self.held.append((a, made[0]))

    def _let_go(self, a, finger):
        self._strip(a, "sun_fist")
        finger.current_health = 0
        self.held = [h for h in self.held if h[0] is not a]

    def short_done(self):
        for a, finger in list(self.held):
            e = self.effect(a, "sun_fist")
            if not finger.is_alive() or not a.is_alive() or e is None or getattr(e, "heal_absorb", 0) <= 0:
                self._let_go(a, finger)
                if a.is_alive():
                    self.say(f"{a.name} is out of the Drowning Hand's fist.")
        return not self.held

    def short_won(self):
        self.say("The Fist Closes on nothing, and two of its fingers hang loose.")

    def short_failed(self):
        for a, finger in list(self.held):
            self._let_go(a, finger)
            dealt = self.hit(a, self.set_damage(self.SQUEEZE), "frost")
            self.say(f"The Fist Closes on {a.name} ({dealt}).")

    def hint(self, out):
        super().hint(out)
        out.setdefault("mend", []).extend(a for a, _f in self.held)
        if self.pulled is not None:
            out["dispel"].append((self.pulled, "magic"))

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
    CALL_EVERY, CALL_HEAL = 5, 0.04
    SHORT = {"name": "Three Black Pearls", "turns": 5, "guard": 0.9, "reward": 0.3, "open": "The Pearls Are Broken",
             "job": "hit the lit pearl, the dark ones hardly feel it"}
    PEARL_HP, PEARL_BURN, PEARL_BURST = 0.045, 0.12, 0.3
    NORMAL = {"call_every": CALL_EVERY, "call_heal": CALL_HEAL, "pearl_hp": PEARL_HP, "burn": PEARL_BURN,
              "burst": PEARL_BURST, "spawn_hp": 0.04}
    ATLAS = (("Call From Below", "Every {v:call_every} turns, casts for 2 turns. If it isn't interrupted, she heals "
                                 "for {pct:call_heal} of her health and a Spawn of the Shadow with {hp:spawn_hp} "
                                 "health joins the fight."),
             ("Three Black Pearls", "At 66% and 33% health, for up to 5 turns, she does nothing and takes 90% less "
                                    "damage while three pearls with {hp:pearl_hp} health hang round her. One is lit at "
                                    "a time, and it changes every 2 turns. Dark pearls take 90% less damage. Everyone "
                                    "takes {dmg:burn} Shadow damage each turn. Break all three and she takes 30% more "
                                    "damage for 2 turns. If time runs out, each pearl left deals {dmg:burst} Shadow "
                                    "damage to everyone."))

    def on_phase(self, phase):
        self.start_short()

    def short_start(self):
        self.lit = None
        for i, m in enumerate(self.summon("Black Pearl", 3, role="short", hp=self.PEARL_HP, damage=0.0, row="front")):
            m.name = ("Left Pearl", "Middle Pearl", "Right Pearl")[i]
        self._light()

    def _light(self):
        up = self.adds("short")
        if not up:
            return
        others = [m for m in up if m is not self.lit] or up
        self.lit = random.choice(others)
        for m in up:
            self._strip(m, "sun_dark")
            self._strip(m, "sun_lit")
            if m is self.lit:
                self.effect_on(m, "sun_lit", "Lit", 99, kind="buff")
            else:
                self.effect_on(m, "sun_dark", "Dark", 99, kind="buff", stat_mods={"damage_taken_pct": -0.9})
        warn(self.engine, "sun_pearl", f"The {self.lit.name} is lit", None, None)
        self.say(f"Light comes up inside the {self.lit.name}.")

    def short_turn(self):
        self.hit_all(self.PEARL_BURN, "shadow")
        if self.short % 2 == 0:
            self._light()

    def tick(self, actor):
        super().tick(actor)
        if self.short is not None and self.lit is not None and not self.lit.is_alive():
            self._light()

    def short_won(self):
        unwarn(self.engine, "sun_pearl")
        self.say("The last of the Three Black Pearls goes to dust, and Ysandra loses her place in the chant.")

    def short_failed(self):
        unwarn(self.engine, "sun_pearl")
        left = len(self.adds("short"))
        self.clear_adds()
        self.hit_all(self.PEARL_BURST * left, "shadow", braced_halves=True)
        self.say("What's left of the Three Black Pearls bursts, and black water goes over everyone.")

    def hint(self, out):
        if self.short is not None and self.lit is not None and self.lit.is_alive():
            out["focus"].append(self.lit)
        super().hint(out)
        out["focus"] += self.adds("spawn")

    def sig(self):
        held = self.gathered()
        if held and held.get("mech") == "sun_call":
            unwarn(self.engine, "sun_call")
            self.boss.heal(int(self.boss.max_health * self.CALL_HEAL))
            self.summon("Spawn of the Shadow", 1, role="spawn", hp=0.04, damage=0.7, row="front")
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
             M("remove", "Sealed Away", every=7, first=5, at="other", turns=2, free=0.03, dot=0.03, school="frost"),
             M("row", "The Deep Presses", every=5, turns=2, power=0.5, school="frost"),
             M("soak", "All the Weight of the Sea", every=7, turns=2, power=1.7, school="frost")]
    WEIGHT = 0.010               # The Weight on everyone, a share of a set hit, one more stack each round
    TORN = {2: 10, 3: 25}        # damage_dealt_pct once each piece of the mould has torn away
    SHORT = {"name": "The Crown Slips", "turns": 3, "guard": -0.4, "reward": 0.0,
             "job": "break the crown to lift The Weight, or hit him while he's open"}
    CROWN_HP = 0.11
    NORMAL = {"weight": WEIGHT, "crown_hp": CROWN_HP}
    ATLAS = (("The Weight", "Everyone takes {dmg:weight} Frost damage every turn, and {dmg:weight} more each turn "
                            "after that."),
             ("Less of Their God, More of Him", "Deals 10% more damage below 66% health, and 25% more below 33%."),
             ("The Crown Slips", "At 66% and 33% health, he kneels for 3 turns, does nothing and takes 40% more "
                                 "damage. The crown beside him has {hp:crown_hp} health. Break it in time and The "
                                 "Weight starts again from nothing. Leave it and The Weight keeps growing."))

    def begin(self):
        self.weight = 0

    def on_phase(self, phase):
        if phase in self.TORN:
            self.effect_on(self.boss, "sun_torn", "Less of Their God, More of Him", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": self.TORN[phase]})
        self.start_short()

    def short_start(self):
        self.summon("The Cracked Crown", 1, role="short", hp=self.CROWN_HP, damage=0.0, row="front")

    def short_turn(self):
        self._press()

    def short_won(self):
        self.weight = 0
        unwarn(self.engine, "sun_weight")
        self.say("The crown splits, and for a moment nothing in the room weighs anything at all.")

    def short_failed(self):
        self.clear_adds()
        self.say("He sets the crown back on his head and gets up.")

    def _press(self):
        self.weight += 1
        each = self.set_damage(self.WEIGHT * self.weight)
        for a in list(self.allies()):
            self.hit(a, each, "frost")
        warn(self.engine, "sun_weight", f"The Weight: {self.weight}, heavier every round. Finish it")

    def sig(self):
        self._press()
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
