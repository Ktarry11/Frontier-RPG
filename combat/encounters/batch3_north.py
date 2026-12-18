"""
Batch 3, the deep south and the coast (docs/encounter_rollout.md): the Lashings (46-49), the Mother Vein (50-51), the
Cistern (52-53), and the galleon (49-52: the Weather Deck, the Hold and the Captain's Cabin are floors of one dungeon,
one entrance, one rule).

THE LASHINGS (audited 18 Dec 2026; no normal answer repeats). The rule, rotten planks, runs in Grell's fight only:
every few boss turns a plank creaks under someone, a turn's warning; if they aren't braced or shielded when it gives,
they drop into the bilge and are out of the fight (a turn on normal, two on heroic). On normal it never picks the
healer.
  Bosun Grell Tarpot        The planks, and Everybody On Deck: every swabbie his kit calls drives him (kill them).
                            Heroic: Grell's Curse, a doom (decurse it).
  Sailmaker Oona Flay       Stitched to the Deck (a magic dispel frees them) and Boarding Net on one row (brace).
                            Heroic: Weighted Hem, a slow on the healer (magic dispel).
  Powder-Master Juss Wick   The Whole Hulk Goes Up, a long cast on everyone (interrupt it), and Linstock, stacks on the
                            tank (someone else covers them). Heroic: Live Powder, spells come back.
  Quartermaster Nadd Kell   Everything Is Logged (hold the burst while he's logging) and Held for Court, a healing
                            absorb (heal them free). Heroic: Short Measure, spiked rum slowing the healer (cure it).
  Captain Ardessa Rake      Three phases: Ardessa's Curse, a doom (decurse it); from 60%, Bilge Rot jumping between the
  (last)                    party (cure the disease); from 25%, Twenty Years at Anchor, harder every turn. Heroic:
                            Broadside (everyone braces).

THE MOTHER VEIN. The rule: firedamp. Every few boss turns the gas builds, announced; while it hangs in the tunnel any
fire spell sets it off on the whole party. Hold your fire until it clears.
  Pitboss Grebble Vask      Eleven Months of This: a hammer at the tank two turns out (the tank's defensive). Heroic:
                            THE WAGE BILL, the blow hits the tank's whole row.
  The Sump                  Silt and Standing Water: a cold silt on two of the party that stacks (a magic dispel takes
                            it). Heroic: What the Pumps Could Not Hold, gathered on everyone (interrupt it).
  Glassmaw (last)           Three phases: Cut on Every Edge, a stacking bleed on the tank (a tourniquet or heal
                            through it); from 60%, Swallow the Light, gathered on everyone (interrupt it), and lattice
                            hounds; from 25%, harder every turn.

THE CISTERN. The rule: the draw. Every few boss turns the water draws on the room, gathered at the boss; if it lands,
every caster loses a quarter of their mana (interrupt it).
  Resonance                 Standing Wave: alternating rows two turns out (brace). Heroic: Resonance's Hex on someone
                            (remove the curse).
  The Siphon                Running Dry: a long draw on the healer, gathered (interrupt it); if it lands their mana's
                            gone. Heroic: Siphon's Ward, a shield as it starts.
  The Standing Wave         Held Upright: someone held in the water, out of the fight until the party hurts it enough.
                            Heroic: Killing Chill on whoever's held.
  The Thirst (last)         Three phases: Thirst, a drink from whoever's lowest every few turns (keep them up); from
                            60%, The Table Tips, alternating rows (brace); from 25%, Three Years of Drinking, harder
                            every turn.

THE GALLEON. The rule: broadsides. Every few boss turns the guns run out, two turns' warning; everyone not braced or
shielded takes the broadside.
  Mastmaster Corbin Ake     Let Fall the Yard: a spar on a row a turn out (brace). Heroic: Tangled in the Sheets,
                            someone held fast for a turn (a magic dispel frees them).
  Powdermaster Juno Felk    The Whole Magazine: gathered on everyone (interrupt it). Heroic: every deckmaster his kit
                            calls makes him hit harder.
  Keelwarden Orso Brann     Against the Bulkhead: a slam at the tank two turns out; unbraced, they're stunned. Heroic:
                            Set Against the Door, someone pinned out of the fight until the party hurts him enough.
  Fleet-Captain Orin Dace   Run Him Through: a thrust at whoever's lowest a turn out (shield them). Heroic: Opened Up,
                            a bleed on whoever's run through.
  Admiral Hedessa Crane     Three phases: Still the Blood, someone frozen for a turn (a magic dispel frees them; never
  (last)                    the healer on normal); from 60%, The Cold Off the Water, a chill on everyone that deepens
                            each turn (up to five times); from 25%, The Fleet
                            Does Not Strike, a ward every few turns and much harder hits.
"""
import random

from combat.encounters import boss, rule
from combat.encounters.base import (BossRule, Encounter, braced, healer_of, is_spell, tank_of, warn, unwarn)
from combat.encounters.scarlet_monastery import _not_tank, _removal, _some
from combat.encounters.batch3_south import _lowest, _row_of
from combat.encounters.patterns import M, Patterned


def is_fire(ability):
    """Deals fire (or a mix that includes fire)."""
    s = getattr(ability, "damage_school", None)
    vals = s if isinstance(s, (list, tuple)) else [s]
    return any("fire" in str(getattr(x, "value", x) or "").lower() for x in vals)


def _casters(enc):
    return [a for a in enc.allies() if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3]


def _row_tele(enc, key, turns, what):
    row = random.choice(["front", "back"])
    enc.telegraph(key, None, turns, f"{what} on the {row} row: brace")
    enc.__dict__["_tele"][key]["row"] = row


def _row_land(enc, key, power, school="physical"):
    due = enc.tele_due(key)
    if due:
        enc.hit_all(power, school, braced_halves=True, pool=[a for a in enc.allies() if _row_of(a) == due["row"]])
    return due


# ====================================================================== THE LASHINGS
@rule("The Lashings")
class RottenPlanks(BossRule):
    ONLY = ("Bosun Grell Tarpot",)                # his gangway (18 Dec 2026 audit: one fight in five)
    NORMAL = {"every": 7, "turns": 1, "fall": 0.04}
    HEROIC = {"every": 5, "turns": 2, "fall": 0.07}
    ATLAS_NAME = 'Rotten Planks'
    ATLAS = (
        ('Rotten Planks', 'Every {v:every} boss turns a plank creaks under a party member. 1 turn later it gives: unless braced or shielded they drop into the bilge, out of the fight for {turns:turns}, taking {dmg:fall} Physical damage every turn.'),
    )

    def boss_turn(self):
        due = self.tele_due("plank")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                if braced(t):
                    self.say(f"The plank gives under {t.name}, but they keep their footing.")
                else:
                    self.remove(t, self.v("turns"), "In the Bilge", "enc_bilge", dot=self.set_damage(self.v("fall")),
                                freed=f"{t.name} hauls themselves out of the bilge.")
                    self.say(f"The plank gives way and {t.name} drops into the bilge!")
        elif self.every(self.v("every"), 3):
            t = (_some(self, 1) or [None])[0]
            if t:
                self.telegraph("plank", t, 1, f"The plank under {t.name} is going: brace or shield them")
        return False

    def hint(self, out):
        s = self.telegraphed("plank")
        if s:
            out["defend"].append(s["target"])


@boss("Bosun Grell Tarpot")
class BosunGrellTarpot(Patterned):
    """Holds the first gangway, where the planks are rotten (the Lashings' rule runs in his fight), and calls every hand
    on deck: each swabbie his kit calls makes him hit harder (kill them). Heroic: Grell's Curse, a doom (decurse it)."""
    KIT = (0.8, 0.65)
    MECHS = [M("adds", "Everybody On Deck", creatures=("Southsea Swabbie",), per=(10, 15)),
             M("doom", "Grell's Curse", heroic=True, every=(0, 6), first=3, turns=(0, 3), power=(0, 1.2),
               spill=(0, 0.5), dispel="curse", school="shadow", punish=(0, 15))]


@boss("Sailmaker Oona Flay")
class SailmakerOonaFlay(Patterned):
    """Stitches someone to the deck (a magic dispel frees them; never the healer on normal) and drops a weighted
    boarding net over one row (brace). Heroic: Weighted Hem, a net over the healer that slows them (magic dispel)."""
    KIT = (1.12, 0.65)
    MECHS = [M("hold", "Stitched to the Deck", every=(5, 5), first=2, count=(1, 1), turns=(1, 2)),
             M("row", "Boarding Net", every=(5, 4), first=4, turns=2, power=(0.45, 0.6), punish=(0, 15)),
             M("slow", "Weighted Hem", heroic=True, every=(0, 6), first=3, at="healer", power=(0, 70), turns=(0, 4),
               dispel="magic")]


@boss("Powder-Master Juss Wick")
class PowderMasterJussWick(Patterned):
    """The Whole Hulk Goes Up, a long, slow cast on everyone (interrupt it), and the linstock laid on the tank again
    and again until someone else covers them. Heroic: Live Powder, spells cast at him come back."""
    KIT = (0.8, 0.7)
    MECHS = [M("cast", "The Whole Hulk Goes Up", every=(5, 5), first=2, window=(3, 3), power=(0.2, 0.5),
               school="fire"),
             M("vuln", "Linstock", every=(2, 2), first=3, per=(0.1, 0.15), cap=(4, 4), power=(0.9, 1.6),
               spill=(0.4, 0.6), school="fire", punish=(8, 15)),
             M("reflect", "Live Powder", heroic=True, every=(0, 7), first=6, turns=(0, 2), power=(0, 0.2))]


@boss("Quartermaster Nadd Kell")
class QuartermasterNaddKell(Patterned):
    """Everything Is Logged: for three turns he writes down every hit he takes, then pays a share of it back across
    the party (hold the burst). Held for Court: someone impounded in a healing absorb (heal them free). Heroic: Short
    Measure, spiked rum that slows the healer (cure the poison)."""
    NORMAL = {"every": 6, "turns": 3, "share": 0.25}
    HEROIC = {"every": 6, "turns": 2, "share": 0.7}
    ATLAS = (
        ('Everything Is Logged', 'Every {v:every} turns he logs every hit he takes for {turns:turns}, then pays {pct:share} of it back, split evenly across the party.'),
    )
    MECHS = [M("absorb", "Held for Court", every=(6, 6), first=4, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="physical", punish=(8, 15)),
             M("slow", "Short Measure", heroic=True, every=(0, 6), first=3, at="healer", power=(0, 55), turns=(0, 4),
               dispel="poison")]

    def __init__(self, engine, boss):
        super().__init__(engine, boss)
        self.OWNS = self.OWNS + ("Everything Is Logged", "The Share-Out")

    def atlas_names(self):
        return ("Everything Is Logged",) + super().atlas_names()

    def start(self):
        super().start()
        self.logging, self.logged, self.last_hp = 0, 0, self.boss.current_health

    def boss_turn(self):
        if self.logging:
            self.logging -= 1
            if not self.logging:
                pool = self.allies()
                if pool and self.logged:
                    each = int(self.logged * self.v("share") / len(pool))
                    for a in pool:
                        self.hit(a, each)
                    self.say(f"The share-out: {self.boss.name} pays back what he logged, {each} to each of you.")
                unwarn(self.engine, "logged")
                return True
        elif self.every(self.v("every"), 2):
            self.logging, self.logged = self.v("turns"), 0
            self.last_hp = self.boss.current_health
            warn(self.engine, "logged", "Everything Is Logged: every hit comes back, hold the burst", self.logging)
            self.say(f"{self.boss.name} opens his ledger. Everything is logged.")
            return True
        return super().boss_turn()

    def tick(self, actor):
        if self.logging:
            self.logged += max(0, self.last_hp - self.boss.current_health)
        self.last_hp = self.boss.current_health
        super().tick(actor)

    def hint(self, out):
        if self.logging:
            out["hold"] = "attack"
        super().hint(out)


@boss("Captain Ardessa Rake")
class CaptainArdessaRake(Patterned):
    """Three phases. Ardessa's Curse, a countdown on someone (decurse it, or brace); from 60%, Bilge Rot, a sickness
    from the bilge that jumps from one of the party to the next (cure the disease); from 25%, Twenty Years at Anchor,
    harder every turn. Heroic: Broadside, one weight shared by everyone (all brace)."""
    KIT = (0.8, 0.75)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("She whistles, and something comes up out of the bilge with the rats.",
                   "\"Twenty years at anchor. I'm not giving her up now.\"")
    MECHS = [M("doom", "Ardessa's Curse", every=(6, 5), first=2, turns=(3, 3), power=(0.7, 1.2), spill=(0.4, 0.5),
               dispel="curse", school="shadow", punish=(8, 15)),
             M("spread", "Bilge Rot", phase=2, every=(4, 3), first=1, power=(0.05, 0.08), dispel="disease",
               school="nature"),
             M("ramp", "Twenty Years at Anchor", phase=3, per=(4, 7), cap=(6, 6)),
             M("soak", "Broadside", heroic=True, every=(0, 7), first=5, turns=(0, 2), power=(0, 2.4))]


# ====================================================================== THE MOTHER VEIN
@rule("The Mother Vein")
class Firedamp(BossRule):
    NORMAL = {"every": 5, "turns": 2, "boom": 0.15}
    HEROIC = {"every": 5, "turns": 2, "boom": 0.35}
    ATLAS_NAME = 'Firedamp'
    ATLAS = (
        ('Firedamp', 'Every {v:every} boss turns firedamp pools in the tunnel for {turns:turns}. Any fire spell cast while it hangs there sets it off: {dmg:boom} Fire damage to every party member.'),
    )

    def start(self):
        self.gas = 0

    def boss_turn(self):
        if self.gas:
            self.gas -= 1
            if not self.gas:
                unwarn(self.engine, "firedamp")
                self.say("The firedamp clears.")
        elif self.every(self.v("every"), 3):
            self.gas = self.v("turns")
            warn(self.engine, "firedamp", "Firedamp: no fire spells until it clears", self.gas)
            self.say("The lamps gutter blue. Firedamp is pooling in the tunnel.")
        return False

    def on_ability(self, actor, ability, target, ok):
        if self.gas and ok and actor in self.allies() and is_fire(ability):
            self.gas = 0
            unwarn(self.engine, "firedamp")
            self.hit_all(self.v("boom"), "fire")
            self.say(f"{actor.name}'s fire finds the firedamp. The whole tunnel goes up!")

    def hint(self, out):
        if self.gas:
            out["hold"] = out.get("hold") or "fire"


@boss("Pitboss Grebble Vask")
class PitbossGrebbleVask(Encounter):
    OWNS = ("Eleven Months of This", "THE WAGE BILL")
    NORMAL = {"every": 4, "blow": 0.4, "row": True}
    HEROIC = {"every": 4, "blow": 1.0, "row": True}
    ATLAS = (
        ('Eleven Months of This', 'Every {v:every} turns, marks the tank and brings the hammer down 2 turns later for {dmg:blow} Physical damage.'),
        ('THE WAGE BILL', "The rest of the tank's row takes 40% of the blow too.", {'when': 'row'}),
    )

    def boss_turn(self):
        due = self.tele_due("months")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                pool = [a for a in self.allies() if _row_of(a) == _row_of(t)] if self.v("row") else [t]
                for a in pool:
                    power = self.v("blow") if a is t else self.v("blow") * 0.4
                    self.hit(a, self.set_damage(power) // (2 if braced(a) else 1))
                self.say("\"Eleven months of this!\" The foreman's hammer comes down." +
                         (" THE WAGE BILL!" if self.v("row") else ""))
            return True
        if not self.telegraphed("months") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("months", t, 2, f"Eleven Months of This at {t.name}: defensive cooldown")
        return False

    def hint(self, out):
        s = self.telegraphed("months")
        if s:
            out["defend"].append(s["target"])


@boss("The Sump")
class TheSump(Encounter):
    OWNS = ("Silt and Standing Water", "What the Pumps Could Not Hold")
    NORMAL = {"every": 3, "silt": 0.025, "cap": 3, "count": 1, "pumps": 0.2, "pumps_every": 7}
    HEROIC = {"every": 3, "silt": 0.04, "cap": 3, "count": 2, "pumps": 0.4, "pumps_every": 6}
    ATLAS = (
        ('Silt and Standing Water', 'Magic. Every {v:every} turns, stacks on party members ({v:count} at a time): {dmg:silt} Frost damage every turn per stack, up to {v:cap} stacks. Lasts 8 turns.'),
        ('What the Pumps Could Not Hold', 'Every {v:pumps_every} turns, a 2-turn cast. Deals {dmg:pumps} Frost damage to every party member.', {'when': 'pumps'}),
    )

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("pumps"), "frost")
            self.say("What the pumps could not hold comes in all at once!")
            unwarn(self.engine, "pumps")
            return True
        if self.v("pumps") and not self.casting() and self.every(self.v("pumps_every"), 4):
            self.gather("What the Pumps Could Not Hold", window=2)
            warn(self.engine, "pumps", "What the Pumps Could Not Hold: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            pool = self.allies()
            for t in random.sample(pool, min(self.v("count"), len(pool))):
                self.stack_on(t, "enc_silt", "Silt", self.v("cap"), 8, power=self.v("silt"), school="frost",
                              dispel="magic")
            warn(self.engine, "silt", "Silt and Standing Water: a magic dispel takes it")
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "pumps")
        if not any(self.effect(a, "enc_silt") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "silt")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for a in self.allies():
            e = self.effect(a, "enc_silt")
            if e is not None and getattr(e, "_stacks", 1) >= 2:
                out["dispel"].append((a, "magic"))


@boss("Glassmaw")
class Glassmaw(Encounter):
    OWNS = ("Cut on Every Edge", "Swallow the Light")
    NORMAL = {"every": 3, "cut": 0.035, "cap": 5, "swallow": 0.25, "swallow_every": 4, "edge": 6}
    HEROIC = {"every": 3, "cut": 0.055, "cap": 5, "swallow": 0.55, "swallow_every": 3, "edge": 10}
    ATLAS = (
        ('Cut on Every Edge', 'Bleed. Every {v:every} turns, stacks on the tank: {dmg:cut} Physical damage every turn per stack, up to {v:cap} stacks. Lasts 8 turns.'),
        ('Swallow the Light', 'From 60% health: a 2-turn cast every {v:swallow_every} turns. Deals {dmg:swallow} Shadow damage to every party member. Two Lattice Hounds join the fight as the phase begins.'),
        ('Every Edge', 'From 25% health: deals {pctp:edge} more damage every turn, without limit.'),
    )

    def start(self):
        self.edges = 0

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("swallow"), "shadow")
            self.say(f"{self.boss.name} swallows the light. For a moment there's nothing in the vein but the cutting.")
            unwarn(self.engine, "swallow")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.summon("Lattice Hound", 2, role="hounds", hp=0.04, damage=0.4, row="front")
            self.say("Lattice hounds come skittering out of the glass.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
        if self.phase == 3:
            self.edges += 1
            self.effect_on(self.boss, "enc_edges", f"Every Edge x{self.edges}", 99,
                           stat_mods={"damage_dealt_pct": self.edges * self.v("edge")}, kind="buff")
            warn(self.engine, "edges", f"{self.boss.name} sharpens: harder every turn ({self.edges})")
        if self.phase >= 2 and not self.casting() and self.every(self.v("swallow_every"), 1):
            self.gather("Swallow the Light", window=2)
            warn(self.engine, "swallow", "Swallow the Light: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                n = self.stack_on(t, "enc_every_edge", "Cut on Every Edge", self.v("cap"), 8, power=self.v("cut"))
                warn(self.engine, "cut", f"Cut on Every Edge x{n} on {t.name}: a tourniquet stops it", None, t)
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "swallow")
        if not any(self.effect(a, "enc_every_edge") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "cut")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        out["focus"] += self.adds("hounds")
        t = tank_of(self.engine)
        e = self.effect(t, "enc_every_edge") if t else None
        if e is not None and getattr(e, "_stacks", 1) >= 3:
            out["dispel"].append((t, "bleed"))


# ====================================================================== THE CISTERN
@rule("The Cistern")
class TheDraw(BossRule):
    NORMAL = {"every": 6, "draw": 0.25}
    HEROIC = {"every": 5, "draw": 0.3}
    ATLAS_NAME = 'The Draw'
    ATLAS = (
        ('The Draw', 'Every {v:every} boss turns, a 2-turn cast at the boss. When it lands, every spellcaster in the party loses {pct:draw} of their mana.'),
    )

    def boss_turn(self):
        if self.gathered():
            for a in _casters(self):
                a.current_mana = max(0, a.current_mana - int(getattr(a, "mana", 0) * self.v("draw")))
            self.say("The water draws on the room, and every caster feels their mana go.")
            unwarn(self.engine, "draw")
            return True
        if not self.casting() and self.every(self.v("every"), 4):
            self.gather("The Draw", window=2)
            warn(self.engine, "draw", "The Draw: interrupt it or every caster loses mana", 2)
            return True
        return False

    def tick(self, actor):
        held = getattr(self.boss, "_windup", None)
        if not (held and held.get("name") == "The Draw"):
            unwarn(self.engine, "draw")

    def hint(self, out):
        held = getattr(self.boss, "_windup", None)
        if held and held.get("name") == "The Draw":
            out["interrupt"].append(self.boss)


@boss("Resonance")
class Resonance(Encounter):
    OWNS = ("Standing Wave", "Resonance's Hex")
    NORMAL = {"every": 4, "wave": 0.25, "hex": 0.025, "hex_every": 6}
    HEROIC = {"every": 4, "wave": 0.45, "hex": 0.04, "hex_every": 5, "kit_damage": 0.75}
    ATLAS = (
        ('Standing Wave', 'Every {v:every} turns, marks one row and breaks a wave over it 2 turns later for {dmg:wave} Arcane damage to each party member in it.'),
        ("Resonance's Hex", 'Curse. Every {v:hex_every} turns, hexes a party member: {dmg:hex} Arcane damage every turn for 5 turns.', {'when': 'hex'}),
    )

    def boss_turn(self):
        if _row_land(self, "wave", self.v("wave"), "arcane"):
            self.say("The standing wave breaks over the row.")
            return True
        if self.v("hex") and self.every(self.v("hex_every"), 3):
            pool = self.allies()
            for t in random.sample(pool, min(1, len(pool))):
                self.effect_on(t, "enc_res_hex", "Resonance's Hex", 5, kind="dot",
                               potency=self.set_damage(self.v("hex")), school="arcane", dispel="curse")
        if not self.telegraphed("wave") and self.every(self.v("every"), 2):
            _row_tele(self, "wave", 2, "A standing wave")
        return False

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_res_hex"):
                out["dispel"].append((a, "curse"))


@boss("The Siphon")
class TheSiphon(Encounter):
    OWNS = ("Running Dry", "Siphon's Ward")
    NORMAL = {"every": 5, "ward": 0.05}
    HEROIC = {"every": 4, "ward": 0.1}
    ATLAS = (
        ('Running Dry', 'Every {v:every} turns, a 2-turn cast at the healer. When it lands, their mana is gone.'),
        ("Siphon's Ward", 'As it starts, shields {boss} for {hp:ward} for 3 turns.', {'when': 'ward'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                t.current_mana = 0
                self.say(f"{self.boss.name} runs {t.name} dry.")
            unwarn(self.engine, "dry")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            t = healer_of(self.engine, self.allies()) or self.pick()
            if t:
                self.gather("Running Dry", window=2, who=t)
                if self.v("ward"):
                    self.effect_on(self.boss, "enc_siphon_ward", "Siphon's Ward", 3, kind="buff",
                                   absorb=int(self.boss.max_health * self.v("ward")))
                warn(self.engine, "dry", f"Running Dry at {t.name}: interrupt it", 2, t)
                return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "dry")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("The Standing Wave")
class TheStandingWave(Encounter):
    OWNS = ("Held Upright", "Killing Chill")
    NORMAL = {"every": 6, "turns": 2, "free": 0.05, "chill": 0.02}
    HEROIC = {"every": 5, "turns": 3, "free": 0.09, "chill": 0.1}
    ATLAS = (
        ('Held Upright', 'Every {v:every} turns, holds a party member other than the tank in the water: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage. Deals {dmg:chill} Frost damage to them every turn while held.'),
    )

    def boss_turn(self):
        if not self.removed and self.every(self.v("every"), 3):
            t = _not_tank(self)
            if t:
                _removal(self, t, self.v("turns"), "Held Upright", "upright", self.v("free"), "is held in the water",
                         dot=self.set_damage(self.v("chill")), school="frost")
                self.say(f"The water stands up around {t.name} and holds them.")
                return True
        return False


@boss("The Thirst")
class TheThirst(Encounter):
    OWNS = ("Thirst", "The Table Tips", "Three Years of Drinking")
    NORMAL = {"drink_every": 4, "drink": 0.3, "tips": 0.3, "tips_every": 3, "years": 6}
    HEROIC = {"drink_every": 3, "drink": 0.6, "tips": 0.65, "tips_every": 3, "years": 10}
    ATLAS = (
        ('Thirst', 'Every {v:drink_every} turns, drinks from the most wounded party member: {dmg:drink} Arcane damage, and heals {boss} for the damage dealt.'),
        ('The Table Tips', 'From 60% health, every {v:tips_every} turns: marks one row and tips the table 2 turns later for {dmg:tips} Physical damage to each party member in it.'),
        ('Three Years of Drinking', 'From 25% health: deals {pctp:years} more damage every turn, without limit.'),
    )

    def start(self):
        self.years = 0

    def boss_turn(self):
        if _row_land(self, "tips", self.v("tips")):
            self.say("The table tips, and the whole row goes with it.")
            return True
        if self.crossed(0.6, "p2"):
            self.phase = 2
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.say(f"Three years of drinking, and {self.boss.name} is still thirsty.")
        if self.phase == 3:
            self.years += 1
            self.effect_on(self.boss, "enc_years", f"Three Years of Drinking x{self.years}", 99,
                           stat_mods={"damage_dealt_pct": self.years * self.v("years")}, kind="buff")
            warn(self.engine, "years", f"Three Years of Drinking: harder every turn ({self.years})")
        if self.phase >= 2 and not self.telegraphed("tips") and self.every(self.v("tips_every"), 1):
            _row_tele(self, "tips", 2, "The table tips")
        if self.every(self.v("drink_every"), 2):
            t = _lowest(self)
            if t:
                dealt = self.hit(t, self.set_damage(self.v("drink")) // (2 if braced(t) else 1), "arcane")
                self.boss.heal(dealt)
                self.say(f"{self.boss.name} drinks from {t.name} ({dealt}).")
                return True
        return False

    def hint(self, out):
        t = _lowest(self)
        if t is not None and t.current_health < t.health * 0.5:
            out["defend"].append(t)


# ====================================================================== THE GALLEON
@rule("The Galleon's Weather Deck", "The Galleon's Hold", "The Captain's Cabin")
class Broadsides(BossRule):
    NORMAL = {"every": 6, "broadside": 0.15}
    HEROIC = {"every": 6, "broadside": 0.3}
    ATLAS_NAME = 'Broadsides'
    ATLAS = (
        ('Broadsides', 'Every {v:every} boss turns the guns run out. 2 turns later the broadside goes off: {dmg:broadside} Fire damage to every party member.'),
    )

    def boss_turn(self):
        if self.tele_due("broadside"):
            self.hit_all(self.v("broadside"), "fire", braced_halves=True)
            self.say("The broadside goes off! The whole ship shudders.")
            return False
        if not self.telegraphed("broadside") and self.every(self.v("every"), 3):
            self.telegraph("broadside", None, 2, "The guns are running out: brace for the broadside")
        return False

    def hint(self, out):
        s = self.telegraphed("broadside")
        if s and s["left"] <= 1:
            out["defend"] += self.allies()


@boss("Mastmaster Corbin Ake")
class MastmasterCorbinAke(Encounter):
    OWNS = ("Let Fall the Yard", "Tangled in the Sheets")
    NORMAL = {"every": 4, "yard": 0.3, "tangle": True, "tangle_every": 7}
    HEROIC = {"every": 4, "yard": 0.4, "tangle": True, "tangle_every": 6, "kit_damage": 0.75}
    ATLAS = (
        ('Let Fall the Yard', 'Every {v:every} turns, marks one row and drops a spar on it 1 turn later for {dmg:yard} Physical damage to each party member in it.'),
        ('Tangled in the Sheets', 'Magic. Every {v:tangle_every} turns, tangles a party member in the rigging for 1 turn.', {'when': 'tangle'}),
    )

    def boss_turn(self):
        if _row_land(self, "yard", self.v("yard")):
            self.say("The yard comes down!")
            return True
        if self.v("tangle") and self.every(self.v("tangle_every"), 3):
            for t in _some(self, 1):
                self.effect_on(t, "enc_tangled", "Tangled in the Sheets", 1, is_stun=True, dispel="magic")
            warn(self.engine, "tangled", "Tangled in the Sheets: a magic dispel frees them", 1)
        if not self.telegraphed("yard") and self.every(self.v("every"), 2):
            _row_tele(self, "yard", 1, "Let Fall the Yard")
        return False

    def hint(self, out):
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_tangled"):
                out["dispel"].append((a, "magic"))


@boss("Powdermaster Juno Felk")
class PowdermasterJunoFelk(Encounter):
    OWNS = ("The Whole Magazine",)
    NORMAL = {"every": 5, "mag": 0.22, "per": 8}
    HEROIC = {"every": 5, "mag": 0.4, "per": 12, "kit_damage": 0.85}
    ATLAS = (
        ('The Whole Magazine', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:mag} Fire damage to every party member.'),
        ('Deckmasters', 'Each Bloodsail Deckmaster alive increases the damage {boss} deals by {pctp:per}.', {'when': 'per'}),
    )

    def boss_turn(self):
        if self.gathered():
            self.hit_all(self.v("mag"), "fire")
            self.say("The whole magazine goes up!")
            unwarn(self.engine, "magazine")
            return True
        if not self.casting() and self.every(self.v("every"), 2):
            self.gather("The Whole Magazine", window=2)
            warn(self.engine, "magazine", "The Whole Magazine: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "magazine")
        n = len(self.kit_adds("Bloodsail Deckmaster")) if self.v("per") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_deckmasters", "Deckmasters", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per")}, kind="buff")
        elif self.effect(self.boss, "enc_deckmasters"):
            self._strip(self.boss, "enc_deckmasters")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.v("per"):
            out["focus"] += self.kit_adds("Bloodsail Deckmaster")


@boss("Keelwarden Orso Brann")
class KeelwardenOrsoBrann(Encounter):
    OWNS = ("Against the Bulkhead", "Set Against the Door")
    NORMAL = {"every": 4, "slam": 0.4, "pin": True, "pin_every": 7, "free": 0.05}
    HEROIC = {"every": 4, "slam": 0.85, "pin": True, "pin_every": 6, "free": 0.08}
    ATLAS = (
        ('Against the Bulkhead', 'Every {v:every} turns, marks the tank and slams them into the bulkhead 2 turns later for {dmg:slam} Physical damage, stunning them for 1 turn.'),
        ('Set Against the Door', 'Every {v:pin_every} turns, pins a party member other than the tank: out of the fight for 2 turns, or until {boss} takes {hp:free} damage.', {'when': 'pin'}),
    )

    def boss_turn(self):
        due = self.tele_due("bulkhead")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                b = braced(t)
                dealt = self.hit(t, self.set_damage(self.v("slam")) // (2 if b else 1))
                if not b:
                    self.effect_on(t, "enc_bulkhead", "Against the Bulkhead", 1, is_stun=True)
                self.say(f"{self.boss.name} drives {t.name} into the bulkhead ({dealt})" + ("." if b else ", stunning them."))
            return True
        if self.v("pin") and not self.removed and self.every(self.v("pin_every"), 5):
            t = _not_tank(self)
            if t:
                _removal(self, t, 2, "Set Against the Door", "door", self.v("free"), "is pinned against the door")
                return True
        if not self.telegraphed("bulkhead") and self.every(self.v("every"), 2):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("bulkhead", t, 2, f"Against the Bulkhead at {t.name}: defensive cooldown")
        return False

    def hint(self, out):
        s = self.telegraphed("bulkhead")
        if s:
            out["defend"].append(s["target"])


@boss("Fleet-Captain Orin Dace")
class FleetCaptainOrinDace(Encounter):
    OWNS = ("Run Him Through", "Opened Up")
    NORMAL = {"every": 4, "thrust": 0.35, "open": 0.04}
    HEROIC = {"every": 4, "thrust": 0.75, "open": 0.07}
    ATLAS = (
        ('Run Him Through', 'Every {v:every} turns, marks the most wounded party member and runs them through 1 turn later for {dmg:thrust} Physical damage.'),
        ('Opened Up', 'The thrust leaves them bleeding for {dmg:open} Physical damage every turn for 4 turns.', {'when': 'open'}),
    )

    def boss_turn(self):
        due = self.tele_due("thrust")
        if due:
            t = due["target"]
            if t.is_alive() and t in self.allies():
                b = braced(t)
                dealt = self.hit(t, self.set_damage(self.v("thrust")) // (2 if b else 1))
                if self.v("open") and not b:
                    self.effect_on(t, "enc_opened", "Opened Up", 4, kind="dot", potency=self.set_damage(self.v("open")))
                self.say(f"{self.boss.name} runs {t.name} through ({dealt}).")
            return True
        if not self.telegraphed("thrust") and self.every(self.v("every"), 2):
            t = _lowest(self)
            if t:
                self.telegraph("thrust", t, 1, f"Run Him Through at {t.name}: shield them")
        return False

    def hint(self, out):
        s = self.telegraphed("thrust")
        if s:
            out["defend"].append(s["target"])


@boss("Admiral Hedessa Crane")
class AdmiralHedessaCrane(Encounter):
    OWNS = ("Still the Blood", "The Cold Off the Water", "The Fleet Does Not Strike")
    NORMAL = {"every": 5, "freeze": 1, "count": 1, "cold": 0.012, "cold_cap": 5, "ward": 0.05, "ward_every": 4, "fleet": 25}
    HEROIC = {"every": 5, "freeze": 1, "count": 1, "cold": 0.022, "cold_cap": 5, "ward": 0.08, "ward_every": 4, "fleet": 35, "kit_damage": 0.9}
    ATLAS = (
        ('Still the Blood', 'Magic. Every {v:every} turns, freezes party members for {turns:freeze}, {v:count} at a time.'),
        ('The Cold Off the Water', 'From 60% health: deals Frost damage to every party member every boss turn, starting at {dmg:cold} and rising by that much each turn, up to {v:cold_cap} times as much.', {'seen': ('cold comes up off the water',)}),
        ('The Fleet Does Not Strike', 'From 25% health: deals {pctp:fleet} more damage for the rest of the fight, and every {v:ward_every} turns shields {boss} for {hp:ward}.'),
    )

    def start(self):
        self.cold = 0

    def boss_turn(self):
        if self.crossed(0.6, "p2"):
            self.phase = 2
            self.say("The cold comes up off the water and into the cabin.")
        if self.crossed(0.25, "p3"):
            self.phase = 3
            self.effect_on(self.boss, "enc_fleet", "The Fleet Does Not Strike", 99,
                           stat_mods={"damage_dealt_pct": self.v("fleet")}, kind="buff")
            self.say("\"The fleet does not strike its colours.\"")
            warn(self.engine, "fleet", "The Fleet Does Not Strike: much harder hits, break her wards", None)
        if self.phase >= 2:
            self.cold = min(self.v("cold_cap"), self.cold + 1)
            self.hit_all(self.v("cold") * self.cold, "frost")
            warn(self.engine, "cold", f"The Cold Off the Water: deeper every turn ({self.cold})")
        if self.phase == 3 and self.every(self.v("ward_every"), 1):
            self.effect_on(self.boss, "enc_crane_ward", "Hedessa's Ward", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("ward")))
        if self.every(self.v("every"), 2):
            for t in _some(self, self.v("count")):
                self.effect_on(t, "enc_still_blood", "Still the Blood", self.v("freeze"), is_stun=True, dispel="magic")
            warn(self.engine, "still", "Still the Blood: a magic dispel frees them", self.v("freeze"))
            self.say(f"{self.boss.name} stills the blood in your veins.")
            return True
        return False

    def tick(self, actor):
        if not any(self.effect(a, "enc_still_blood") for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, "still")

    def hint(self, out):
        for a in getattr(self.engine, "allies", []):
            if self.effect(a, "enc_still_blood"):
                out["dispel"].append((a, "magic"))
