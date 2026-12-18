"""
The Caelora route's dungeons, scripted (17 Dec 2026): the Marrow Shaft (26-30), the Thunderwell (30-34), Vorgrun Hall's
two wings (35-39) and the Admiralty Yards' two wings (43-47). They were built 14-17 Dec with no scripts at all, so
their bosses fought from the generic boss kit alone, every one the same heavy hit, area hit, stun, lingering damage and
last stand. Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks... If the theme is
disease, every boss drops a disease", and "heroics continue mechanisms of regular dungeon but... old bosses have
stronger + new mechanics." The kits are lean now (tools/lean_boss_kits.py) and these scripts make the fights.

The bar (docs/encounter_rollout.md, "New dungeons, 17 Dec 2026"): inside a dungeon no two bosses share a signature or
an answer, none repeats the rule, and each boss gains something on heroic. 26-39: one mechanic a boss, phases for the
last. 40+: two mechanics a boss on normal (Kyle, 30 Nov 2026: "Can do that from 40+").

THE MARROW SHAFT    rule: the Heart Pulses (a warned burst window for both sides)
  Tunnelmaster Krrik       Into the Bore: someone dragged into a bore until the party bursts him (burst)
  The Grindstone           The Millrace: the whole room, braced together (a soak)        heroic: Grinding Plates
  Brood Matron Ssiv        Every Egg Hatches: broodlings (kill them)                      heroic: Acid Bath (poison)
  Warden-Captain Orrin Vale  Held: party members held, magic dispel frees them             heroic: He Remembers
  The Marrowmaw (last)     Swallow Whole (brace), Drink the Marrow (interrupt), Bite the Marrow (race); heroic: Crystal Spray
THE THUNDERWELL     rule: Lightning Rod (a warned bolt on the healthiest; shield them)
  Press-Captain Orrel Dask   Gang, to Me: his press-gangers go for the healer (taunt)      heroic: Run the Shackle Line
  The Bottled Tempest      Crystal Shell: spells come back (hold spells)                  heroic: Static Cling
  Chief Artificer Maren Coyle  Constructs, Forward: they shield her (kill them)            heroic: Short the Gallery
  Stormwright Ilsabeth Quist   Draw the Storm (interrupt)                                 heroic: Feed on the Charge
  The Thunderwell's Heart (last) Struck Senseless (brace), Throw Off Sparks (adds), Every Bolt (race); heroic: the Storm Breaks
VORGRUN HALL        rule: the Cold Deepens (a slowing chill a heal clears)
  Hallwarden Bjarnok       The Gate Holds (brace)                                         heroic: Stamp the Floor
  The Tomb-Choir           The Last Verse (interrupt)                                     heroic: The Wrong Song
  Keeper Saldrun           Chained to the Anvil (burst)                                   heroic: To the Forge
  Queen Asvra (wing last)  Crown of Shards (dispel), Honour Guard (adds), the Frozen Court (race); heroic: Kneel
  Skaldi the Unthawed      Bound in Song (magic dispel)                                   heroic: the Chains Sing Back
  Fenrok                   Both Heads Breathe (a shared soak)                             heroic: Both Jaws Close
  The Shiver-Wyrm          Frost Breath on a row (brace it)                               heroic: Coiled
  Ulvgrim the First Thrall Knights of the Winter (kill them)                              heroic: Fallen Through
  Hrimthal (wing last)     Calving Blow (brace), Colossus, Rise (adds), One More Chain (race); heroic: the Bound Winter
THE ADMIRALTY YARDS rule: Overtime (the deadline: the longer it runs, the harder everything lands)
  Yard Bosun Harrow Quaile   Back to Work (taunt) and Lash the Line (brace a row)          heroic: Whip Crack
  The Riveting Engine        Brace the Frame (hold burst) and Hammer Down (brace)          heroic: Full Shift
  Master Loftsman Severin Ash  Taking Your Measure (a jumping mark, dispel) and Draw Up a Construct (adds)  heroic: Lofted Lines
  Commodore Ilona Sarth (wing last) Order (brace), Quench (interrupt), Spatter (adds), Every Furnace (soak); heroic: Pour
  Gantry-Captain Sefton Morrow  Kicked Off the Gantry (burst) and his marines (kill them)  heroic: Swing the Boom
  Battery-Master Ysolde Vantry  Broadside (brace a row) and Fire as She Bears (interrupt)  heroic: Run Out the Guns
  Ensign Commander Vellan Shrike Marked for the Lancers (dispel) and Lancer's Riposte (brace)       heroic: For the Fleet
  The Anchor Heart         Throw Off Shards (adds) and Dragging Weight (curse)               heroic: Every Anchor
  Rear Admiral Corvina Sallow (wing last) Irons for the Lot (dispel), Clearance (brace), Marines (adds), Broadside (soak); heroic: Midsummer
HEROIC ONLY, one a wing (tools/build_route_heroic_bosses.py), each asking for what no normal boss in its wing does:
  Elder Skrrath, Half-Moulted (the Marrow Shaft)   Shed the Shell (brace a row), Hard New Shell (reflect)
  Railmaster Odo Pryce (the Thunderwell)            Lock the Couplings (hold burst), Overcharged (a tank stack, magic)
  The Coldhearth (the Upper Hall)                  Banked Embers (hold burst), The Hearth Goes Out (a race)
  The Titan's Breath (the Frozen Deep)             Mirror of Rime (reflect), Frostbite (a stack, magic)
  Shipwright Dorcas Fenn (the Slipways)            Pinned Under the Frame (burst), Launch the Hull (interrupt)
  Master-at-Arms Brannoc Teale (the Flagship)      Muster the Watch (taunt), Close Ranks (hold burst)
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, warn, unwarn
from combat.encounters.patterns import M, Patterned

THREE = (0.6, 0.25)


class RouteBoss(Patterned):
    """These bosses' kits are lean (a basic and one heavier hit): on normal they hit harder to carry the weight the
    generic kit spread over five abilities (measured with tools/sim_dungeon_bosses.py)."""
    KIT = (2.0, 1.0)


class Repeating(RouteBoss):
    """A pattern "summon" is one wave a fight. With repeat=True it re-arms once that wave is dead, and comes again on
    its own timer, up to `waves` waves (Brood Matron Ssiv's eggs keep hatching, but the clutch runs out)."""

    def tick(self, actor):
        super().tick(actor)
        for m in self.MECHS:
            if m.kind == "summon" and m.kw.get("repeat") and self.st.get(m.key) and not self.adds(m.key):
                self.waves = getattr(self, "waves", 1)
                if self.waves < self.p(m, "waves", 3):
                    self.waves += 1
                    self.st[m.key] = 0


# ============================================================================================ the rules
@rule("The Marrow Shaft")
class TheHeartPulses(BossRule):
    """Every few boss turns the crystal heart under the warren pulses, warned a turn ahead: for two turns everyone in
    the fight, both sides, deals more damage. Save the burst for the pulse, and the defensives too."""
    NORMAL = {"every": 5, "lasts": 2, "surge": 25}
    HEROIC = {"every": 4, "lasts": 2, "surge": 30}
    ATLAS_NAME = 'The Heart Pulses'
    ATLAS = (('The Heart Pulses', 'Every {v:every} boss turns, after a 1-turn warning, the crystal heart pulses: for '
                                  '{turns:lasts} everyone in the fight deals {pctp:surge} more damage.'),)

    def boss_turn(self):
        if self.due_next(self.v("every")):
            warn(self.engine, "pulse", "The heart is about to pulse: everyone hits harder next turn", 1)
        if self.every(self.v("every")):
            everyone = [c for c in list(self.engine.allies) + list(self.engine.enemies) if c.is_alive()]
            for c in everyone:
                self.effect_on(c, "enc_pulse", "The Heart Pulses", self.v("lasts") + 1, kind="buff",
                               stat_mods={"damage_dealt_pct": self.v("surge")})
            warn(self.engine, "pulse", "The heart pulses: everyone hits harder", self.v("lasts"))
            self.say("The crystal heart under the warren pulses, and every blow in the shaft lands harder.")
        return False


@rule("The Thunderwell")
class LightningRod(BossRule):
    """The well's charge looks for the tallest thing in the room: every few boss turns, warned a turn ahead, a bolt
    strikes whoever in the party has the most health. A shield or a defensive on them halves it."""
    NORMAL = {"every": 5, "bolt": 0.11}
    HEROIC = {"every": 4, "bolt": 0.45}
    ATLAS_NAME = 'Lightning Rod'
    ATLAS = (('Lightning Rod', 'Every {v:every} boss turns, after a 1-turn warning, a bolt strikes the party member with '
                               'the most health for {dmg:bolt} Nature damage, halved if they are braced or shielded.'),)

    def boss_turn(self):
        due = self.tele_due("rod")
        if due:
            t = due["target"]
            if t is not None and t.is_alive() and t in self.allies():
                from combat.encounters.base import braced
                amt = self.set_damage(self.v("bolt"))
                dealt = self.hit(t, amt // 2 if braced(t) else amt, "nature")
                self.say(f"The Thunderwell's charge finds {t.name}: a bolt straight down ({dealt}).")
        elif self.every(self.v("every"), 3):
            pool = self.allies()
            if pool:
                t = max(pool, key=lambda a: a.current_health)
                self.telegraph("rod", t, 1, f"Lightning Rod on {t.name}: shield them")
        return False

    def hint(self, out):
        t = self.telegraphed("rod")
        if t:
            out["defend"].append(t["target"])


@rule("Vorgrun Hall: The Upper Hall", "Vorgrun Hall: The Frozen Deep")
class TheColdDeepens(BossRule):
    """The titan's cold gets into everything: every few boss turns each party member takes another stack of Chill and
    slows. A heal or a shield on someone warms them and clears their chill."""
    NORMAL = {"every": 4, "slow": 5, "cap": 4}
    HEROIC = {"every": 3, "slow": 8, "cap": 5}
    ATLAS_NAME = 'The Cold Deepens'
    ATLAS = (('The Cold Deepens', 'Every {v:every} boss turns every party member takes a stack of Chill: {v:slow} less '
                                  'haste each, up to {v:cap}. A heal or a shield on them clears it.'),)

    def boss_turn(self):
        if self.every(self.v("every")):
            for a in self.allies():
                self.stack_on(a, "enc_chill", "Chill", self.v("cap"), 99, stat="haste", per_stat=-self.v("slow"))
            warn(self.engine, "chill", "The cold deepens: a heal or a shield clears someone's chill", quiet=True)
        return False

    def on_ability(self, actor, ability, target, ok):
        if not ok or target is None or isinstance(target, (list, tuple)):
            return
        et = getattr(ability, "effect_type", "")
        if et in ("heal", "hot", "group_heal", "absorb", "shield") and self.effect(target, "enc_chill"):
            self._strip(target, "enc_chill")


@rule("The Admiralty Yards: The Slipways", "The Admiralty Yards: The Flagship")
class Overtime(BossRule):
    """The Admiralty wants it finished by the deadline: after so many boss turns, every turn the fight goes on the
    party takes a little more from everything."""
    NORMAL = {"after": 14, "per": 0.04, "cap": 0.4}
    HEROIC = {"after": 12, "per": 0.05, "cap": 0.5}
    ATLAS_NAME = 'Overtime'
    ATLAS = (('Overtime', 'After {v:after} boss turns, every further turn the party takes {pct:per} more damage from '
                          'everything, up to {pct:cap}.'),)

    def boss_turn(self):
        if self.turns > self.v("after"):
            n = min(self.v("cap"), (self.turns - self.v("after")) * self.v("per"))
            for a in self.allies():
                self.effect_on(a, "enc_overtime", "Overtime", 99, stat_mods={"damage_taken_pct": n})
            warn(self.engine, "overtime", "Overtime: every turn from here costs more. Finish it.", quiet=True)
        return False


# ============================================================================================ the Marrow Shaft
@boss("Tunnelmaster Krrik")
class TunnelmasterKrrik(RouteBoss):
    """Into the Bore: someone dragged into a bore tunnel until the party hurts him enough to let go."""
    DANGERS = ("killing DoT",)
    KIT = (2.7, 3.2)     # heroic x1.6 on 18 Dec 2026 (richer kits)
    MECHS = [M("remove", "Into the Bore", every=(6, 4), first=3, turns=(3, 3), free=(0.1, 0.25), dot=(0.17, 1.3)),
             M("adds", "Drive the Borers", heroic=True, creatures=("Shaft Borer",), per=(0, 15))]


@boss("The Grindstone")
class TheGrindstone(RouteBoss):
    """The Millrace: the stone rolls through the whole room, warned, and everyone braced makes it smaller for everyone.
    Heroic: Grinding Plates close (hold your burst)."""
    KIT = (2.0, 2.2)
    MECHS = [M("soak", "The Millrace", every=(4, 4), first=2, turns=2, power=(1.9, 4.6)),
             M("wall", "Grinding Plates", heroic=True, every=(0, 5), power=(0.0, -0.6), turns=2)]


@boss("Brood Matron Ssiv")
class BroodMatronSsiv(Repeating):
    """Every Egg Hatches: broodlings, again and again. Kill them. Heroic: Acid Bath jumps (poison)."""
    KIT = (2.0, 1.4)
    MECHS = [M("summon", "Every Egg Hatches", every=(6, 5), first=2, creature="Broodling", count=(3, 4),
               hp=(0.025, 0.05), damage=(0.75, 0.6), repeat=True, waves=(4, 3)),
             M("spread", "Acid Bath", heroic=True, every=(0, 4), power=(0.0, 0.45), dispel="poison", school="nature")]


@boss("Warden-Captain Orrin Vale, Broodbound")
class OrrinVale(RouteBoss):
    """Held: the broodbound warden pins someone where they stand; a magic dispel frees them. Heroic: He Remembers."""
    DANGERS = ("party blast",)
    KIT = (2.4, 0.98)     # heroic x0.7 on 18 Dec 2026 (richer kits)
    MECHS = [M("hold", "Held", every=(5, 4), first=2, count=(1, 2), turns=(2, 2), power=(0.12, 0.3)),
             M("blow", "He Remembers", heroic=True, at="tank", every=(0, 5), turns=2, power=(0.0, 1.2))]


@boss("The Marrowmaw")
class TheMarrowmaw(RouteBoss):
    """Swallow Whole on the tank (brace), then Drink the Marrow (interrupt the heal), then Bite the Marrow (a race)."""
    PHASES = THREE
    PHASE_LINES = ("The Marrowmaw turns to the crystal and starts to drink.",
                   "The heart's last marrow runs into it, and it bites at everything.")
    KIT = (2.5, 2.34)     # heroic x1.3 on 18 Dec 2026 (richer kits)
    MECHS = [M("blow", "Swallow Whole", at="tank", every=(5, 4), first=2, turns=2, power=(0.65, 1.7)),
             M("cast", "Drink the Marrow", phase=2, every=(5, 4), window=2, power=(0.08, 0.12), effect="heal"),
             M("ramp", "Bite the Marrow", phase=3, cap=(6, 7), per=(10, 14)),
             M("soak", "Crystal Spray", heroic=True, every=(0, 5), turns=2, power=(0.0, 3.6))]


# ============================================================================================ the Thunderwell
@boss("Press-Captain Orrel Dask")
class PressCaptainDask(RouteBoss):
    """Gang, to Me: his press-gangers go for the healer until someone taunts them off. Heroic: Run the Shackle Line across
    a row (brace it)."""
    DANGERS = ("adds",)
    KIT = (2.4, 2.4)     # heroic x1.6 on 18 Dec 2026 (richer kits)
    MECHS = [M("fixate", "Gang, to Me", every=(5, 4), first=3, creatures=["Press-Ganger"]),
             M("row", "Run the Shackle Line", heroic=True, every=(0, 4), turns=2, power=(0.0, 1.0))]


@boss("The Bottled Tempest")
class TheBottledTempest(RouteBoss):
    """Crystal Shell: spells cast at it come straight back for two turns. Heroic: Static Cling jumps (magic)."""
    DANGERS = ("big hit",)
    KIT = (2.0, 1.5)
    MECHS = [M("reflect", "Crystal Shell", every=(5, 4), turns=(2, 2), power=(0.15, 0.5)),
             M("spread", "Static Cling", heroic=True, every=(0, 4), power=(0.0, 0.3), dispel="magic", school="nature")]


@boss("Chief Artificer Maren Coyle")
class ChiefArtificerCoyle(RouteBoss):
    """Constructs, Forward: every construct she builds shields her while it stands. Heroic: Short the Gallery."""
    KIT = (1.4, 1.0)
    MECHS = [M("adds", "Constructs, Forward", creatures=("Storm Construct",), guard=(-0.3, -0.2)),
             M("cast", "Short the Gallery", heroic=True, every=(0, 5), window=2, power=(0.0, 0.7), school="nature")]


@boss("Stormwright Ilsabeth Quist")
class StormwrightQuist(RouteBoss):
    """Draw the Storm: a long cast that brings the storm down on the party (interrupt). Heroic: Feed on the Charge."""
    DANGERS = ("party blast",)
    KIT = (0.8, 1.0)     # normal eased 18 Dec 2026: careless parties won 2 in 12 even before the richer kits
    MECHS = [M("cast", "Draw the Storm", every=(5, 4), first=2, window=2, power=(0.12, 0.8), school="nature"),
             M("drain", "Feed on the Charge", heroic=True, every=(0, 4), power=(0.0, 0.4), school="nature")]


@boss("The Thunderwell's Heart")
class TheThunderwellsHeart(RouteBoss):
    """Struck Senseless on the tank (brace), then sparks thrown off (kill them), then every bolt at once (a race)."""
    PHASES = THREE
    PHASE_LINES = ("The Heart throws off sparks of itself.", "Every bolt in the well comes down at once.")
    KIT = (1.6, 1.6)
    MECHS = [M("blow", "Struck Senseless", at="tank", every=(5, 4), first=2, turns=2, power=(0.5, 1.2), stun=True),
             M("summon", "Throw Off Sparks", phase=2, every=(6, 5), first=1, creature="Loose Spark", count=(3, 4),
               hp=(0.04, 0.05), damage=(0.75, 0.6)),
             M("ramp", "Every Bolt at Once", phase=3, cap=(6, 7), per=(10, 14)),
             M("soak", "The Storm Breaks", heroic=True, every=(0, 5), turns=2, power=(0.0, 2.4), school="nature")]


# ============================================================================================ Vorgrun Hall
@boss("Hallwarden Bjarnok")
class HallwardenBjarnok(RouteBoss):
    """The Gate Holds: a warned maul on the tank (brace). Heroic: Stamp the Floor on a row."""
    KIT = (2.0, 2.4)     # heroic x1.5 on 18 Dec 2026 (richer kits)
    MECHS = [M("blow", "The Gate Holds", at="tank", every=(5, 4), first=2, turns=2, power=(0.5, 1.5)),
             M("row", "Stamp the Floor", heroic=True, every=(0, 5), turns=2, power=(0.0, 0.85))]


@boss("The Tomb-Choir")
class TheTombChoir(RouteBoss):
    """The Last Verse: three voices raise a verse that freezes the party (interrupt). Heroic: the Wrong Song (magic)."""
    DANGERS = ("party blast",)
    KIT = (1.2, 1.0)     # normal eased 18 Dec 2026 with the richer kits
    MECHS = [M("cast", "The Last Verse", every=(5, 4), first=2, window=2, power=(0.17, 0.8), school="frost"),
             M("hold", "The Wrong Song", heroic=True, every=(0, 5), count=(0, 2), turns=(0, 2), power=(0.0, 0.25))]


@boss("Keeper Saldrun")
class KeeperSaldrun(RouteBoss):
    """Chained to the Anvil: someone out of the fight until the party bursts him. Heroic: To the Forge (adds)."""
    DANGERS = ("killing DoT",)
    KIT = (1.6, 1.0)     # normal eased 18 Dec 2026 with the richer kits
    MECHS = [M("remove", "Chained to the Anvil", every=(6, 5), first=3, turns=(3, 3), free=(0.1, 0.08),
               dot=(0.17, 0.22)),
             M("summon", "To the Forge", heroic=True, every=(0, 6), creature="Hall Shardling", count=(0, 3),
               hp=(0.0, 0.05), damage=(0.0, 0.6))]


@boss("Queen Asvra the Frostcrowned")
class QueenAsvra(RouteBoss):
    """Crown of Shards jumps (magic dispel), then her honour guard (kill them), then the Frozen Court (a race)."""
    PHASES = THREE
    PHASE_LINES = ("\"Honour Guard, to your queen.\"", "The throne room freezes solid round her.")
    KIT = (1.2, 0.3)     # heroic x0.6 on 18 Dec 2026 (richer kits)
    MECHS = [M("spread", "Crown of Shards", every=(4, 3), first=2, power=(0.11, 0.3), dispel="magic", school="frost"),
             M("summon", "Honour Guard, to Me", phase=2, every=(7, 6), first=1, creature="Vorgrun Honour Guard",
               count=(2, 3), hp=(0.05, 0.06), damage=(0.75, 0.6)),
             M("ramp", "The Frozen Court", phase=3, cap=(6, 6), per=(10, 7)),
             M("soak", "Kneel", heroic=True, every=(0, 5), turns=2, power=(0.0, 3.0), school="frost")]


@boss("Skaldi the Unthawed")
class SkaldiTheUnthawed(RouteBoss):
    """Bound in Song: a hymn that stacks on someone and hurts more with every verse (magic dispel). Heroic: the Chains
    Sing Back (interrupt)."""
    KIT = (1.1, 0.7)     # heroic x0.7 on 18 Dec 2026 (richer kits)
    MECHS = [M("stack", "Bound in Song", at="other", every=(3, 2), first=2, cap=(4, 4), lasts=(8, 8),
               power=(0.06, 0.15), dispel="magic", school="frost", answer="dispel it (magic)"),
             M("cast", "The Chains Sing Back", heroic=True, every=(0, 5), window=2, power=(0.0, 0.7), school="frost")]


@boss("Fenrok")
class Fenrok(RouteBoss):
    """Both Heads Breathe: one great breath the whole party shares; everyone braced shrinks it. Heroic: Both Jaws Close.
    His whole kit is frost, past the tank's armour, so it runs lighter than the rest."""
    KIT = (0.6, 1.0)
    MECHS = [M("soak", "Both Heads Breathe", every=(5, 4), first=2, turns=2, power=(1.1, 3.0), school="frost"),
             M("blow", "Both Jaws Close", heroic=True, at="tank", every=(0, 4), turns=2, power=(0.0, 1.2))]


@boss("The Shiver-Wyrm")
class TheShiverWyrm(RouteBoss):
    """Frost Breath on a row, warned (brace that row). Heroic: Coiled (hold your burst)."""
    KIT = (1.2, 1.0)
    MECHS = [M("row", "Frost Breath", every=(4, 3), first=2, turns=2, power=(0.22, 0.7), school="frost"),
             M("wall", "Coiled", heroic=True, every=(0, 5), power=(0.0, -0.6), turns=2)]


@boss("Ulvgrim the First Thrall")
class UlvgrimTheFirstThrall(RouteBoss):
    """Knights of the Winter: every knight he calls drives him harder (kill them). Heroic: Fallen Through (burst)."""
    KIT = (2.0, 2.8)     # heroic x1.4 on 18 Dec 2026 (richer kits)
    MECHS = [M("adds", "Knights of the Winter", creatures=("Shard-Knight",), per=(12, 32)),
             M("remove", "Fallen Through", heroic=True, every=(0, 5), turns=(0, 3), free=(0.0, 0.25),
               dot=(0.0, 0.36))]


@boss("Hrimthal, the Bound Winter")
class Hrimthal(RouteBoss):
    """Calving Blow on the tank (brace), then a colossus rises (kill it), then One More Chain breaks (a race)."""
    PHASES = THREE
    PHASE_LINES = ("\"Colossus, rise.\" The ice stands up.", "One more chain snaps, and Hrimthal stops holding back.")
    KIT = (1.3, 1.6)
    MECHS = [M("blow", "Calving Blow", at="tank", every=(5, 4), first=2, turns=2, power=(0.5, 1.3)),
             M("summon", "Colossus, Rise", phase=2, every=(8, 6), first=1, creature="Rime Colossus", count=(1, 2),
               hp=(0.08, 0.1), damage=(0.75, 0.7)),
             M("ramp", "One More Chain", phase=3, cap=(6, 7), per=(10, 14)),
             M("soak", "The Bound Winter", heroic=True, every=(0, 5), turns=2, power=(0.0, 2.4), school="frost")]


# ============================================================================================ the Admiralty Yards
@boss("Yard Bosun Harrow Quaile")
class YardBosunQuaile(RouteBoss):
    """Back to Work: his yardhands go for the healer (taunt); Lash the Line across a row (brace). Heroic: Whip Crack."""
    KIT = (2.0, 0.7)     # heroic x0.7 on 18 Dec 2026 (richer kits)
    MECHS = [M("fixate", "Back to Work", every=(5, 4), first=3, creatures=["Pressed Yardhand"]),
             M("row", "Lash the Line", every=(5, 4), first=2, turns=2, power=(0.22, 0.6)),
             M("hold", "Whip Crack", heroic=True, every=(0, 6), count=(0, 1), turns=(0, 2), power=(0.0, 0.25))]


@boss("The Riveting Engine")
class TheRivetingEngine(RouteBoss):
    """Brace the Frame (hold your burst) and Hammer Down on the tank, a stunning blow (brace). Heroic: Full Shift."""
    KIT = (2.0, 1.6)
    MECHS = [M("wall", "Brace the Frame", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("blow", "Hammer Down", at="tank", every=(5, 4), first=2, turns=2, power=(0.5, 1.6), stun=True),
             M("ramp", "Full Shift", heroic=True, cap=(0, 7), per=(0, 20))]


@boss("Master Loftsman Severin Ash")
class MasterLoftsmanAsh(RouteBoss):
    """Taking Your Measure, a mark that jumps until dispelled (magic), and Draw Up a Construct (it shields him). Heroic:
    Lofted Lines (reflect)."""
    KIT = (1.0, 0.6)     # heroic x0.6 on 18 Dec 2026 (richer kits)
    MECHS = [M("spread", "Taking Your Measure", every=(4, 3), first=2, power=(0.1, 0.3), dispel="magic", school="arcane"),
             M("adds", "Draw Up a Construct", creatures=("Yard Construct",), guard=(-0.3, -0.2)),
             M("reflect", "Lofted Lines", heroic=True, every=(0, 5), turns=(0, 2), power=(0.0, 0.5))]


@boss("Commodore Ilona Sarth")
class CommodoreSarth(RouteBoss):
    """Strike the Mould (brace) and Quench (interrupt the heal); the spatter (kill it); Every Furnace Open (a soak)."""
    PHASES = THREE
    PHASE_LINES = ("\"Spatter, up!\" The moulds boil over.", "\"Every furnace open!\"")
    KIT = (0.9, 0.75)     # heroic x0.75 on 18 Dec 2026 (richer kits)
    MECHS = [M("blow", "Strike the Mould", at="tank", every=(5, 4), first=2, turns=2, power=(0.5, 1.2)),
             M("cast", "Quench", every=(6, 5), first=4, window=2, power=(0.06, 0.1), effect="heal"),
             M("summon", "Spatter, Up", phase=2, every=(7, 6), first=1, creature="Foundry Scald", count=(3, 4),
               hp=(0.04, 0.05), damage=(0.75, 0.6)),
             M("soak", "Every Furnace Open", phase=3, every=(4, 4), turns=2, power=(1.6, 3.0), school="fire"),
             M("row", "Pour the Plate", heroic=True, every=(0, 5), turns=2, power=(0.0, 0.6), school="fire")]


@boss("Gantry-Captain Sefton Morrow")
class GantryCaptainMorrow(RouteBoss):
    """Kicked Off the Gantry (burst him to haul them back) and his marines drive him. Heroic: Swing the Boom (row)."""
    KIT = (1.9, 2.4)     # heroic x1.5 on 18 Dec 2026 (richer kits)
    MECHS = [M("remove", "Kicked Off the Gantry", every=(6, 5), first=3, turns=(3, 3), free=(0.06, 0.08),
               dot=(0.07, 0.34)),
             M("adds", "Marines, to the Cradle", creatures=("Rootcutter Marine",), per=(10, 15)),
             M("row", "Swing the Boom", heroic=True, every=(0, 5), turns=2, power=(0.0, 0.6))]


@boss("Battery-Master Ysolde Vantry")
class BatteryMasterVantry(RouteBoss):
    """Broadside on a row (brace) and Fire as She Bears (interrupt). Heroic: Run Out the Guns (adds)."""
    KIT = (0.9, 0.6)     # heroic x0.75 on 18 Dec 2026 (richer kits)
    MECHS = [M("row", "Broadside", every=(5, 4), first=2, turns=2, power=(0.16, 0.65), school="fire"),
             M("cast", "Fire as She Bears", every=(6, 5), first=4, window=2, power=(0.16, 0.7), school="fire"),
             M("summon", "Run Out the Guns", heroic=True, every=(0, 7), creature="Rootcutter Gunner", count=(0, 2),
               hp=(0.0, 0.05), damage=(0.0, 0.6))]


@boss("Ensign Commander Vellan Shrike")
class EnsignCommanderShrike(RouteBoss):
    """Marked for the Lancers (a magic mark that stacks) and Lancer's Riposte on the tank (brace). Heroic: For the Fleet."""
    MECHS = [M("stack", "Marked for the Lancers", at="other", every=(3, 2), first=2, cap=(4, 4), lasts=(8, 8),
               power=(0.06, 0.15), dispel="magic", answer="dispel it (magic)"),
             M("blow", "Lancer's Riposte", at="tank", every=(5, 4), first=3, turns=2, power=(0.5, 1.2)),
             M("timer", "For the Fleet", heroic=True, after=(0, 10), per=(0, 12), cap=(0, 8))]


@boss("The Anchor Heart")
class TheAnchorHeart(RouteBoss):
    """Throw Off Shards (they shield it) and Dragging Weight, a curse that jumps (remove curse). Heroic: Every Anchor."""
    KIT = (0.7, 1.0)     # normal eased 18 Dec 2026: careless parties won 7 in 12 before the richer kits, 4 after
    MECHS = [M("adds", "Throw Off Shards", creatures=("Anchor Shard",), guard=(-0.15, -0.2)),
             M("spread", "Dragging Weight", every=(4, 3), first=2, power=(0.07, 0.3), dispel="curse", school="arcane"),
             M("soak", "Every Anchor at Once", heroic=True, every=(0, 5), turns=2, power=(0.0, 2.4), school="arcane")]


@boss("Rear Admiral Corvina Sallow")
class RearAdmiralSallow(RouteBoss):
    """Irons for the Lot (magic) and Clearance Order on the tank (brace); marines board (kill them); Signal the Broadside
    (a soak). Heroic: Sail by Midsummer (interrupt)."""
    PHASES = THREE
    PHASE_LINES = ("\"Marines, board!\"", "\"Signal the broadside. We sail by midsummer.\"")
    KIT = (0.9, 0.27)     # heroic x0.6 on 18 Dec 2026 (richer kits)
    MECHS = [M("hold", "Irons for the Lot", every=(5, 4), first=2, count=(1, 2), turns=(2, 2), power=(0.12, 0.3)),
             M("blow", "Clearance Order", at="tank", every=(5, 4), first=3, turns=2, power=(0.5, 1.2)),
             M("summon", "Marines, Board", phase=2, every=(7, 6), first=1, creature="Rootcutter Marine", count=(2, 3),
               hp=(0.05, 0.06), damage=(0.75, 0.6)),
             M("soak", "Signal the Broadside", phase=3, every=(4, 4), turns=2, power=(1.6, 3.0), school="fire"),
             M("cast", "Sail by Midsummer", heroic=True, every=(0, 6), window=2, power=(0.0, 0.8), school="arcane")]


# ============================================================================================ heroic only, one a wing
# tools/build_route_heroic_bosses.py places them (each map's SPEC["heroic_bosses"]) and writes their kits, loot and
# lore. They only ever fight on heroic, so the normal halves of their numbers are placeholders the sim never sees.
@boss("Elder Skrrath, Half-Moulted")
class ElderSkrrath(RouteBoss):
    """Heroic only, in the Shed Hall. Shed the Shell: the old shell comes off in pieces across a row (brace it). Hard
    New Shell: while the new one sets, spells glance off it and come back (hold them)."""
    KIT = (1.0, 3.5)     # heroic x1.4 on 18 Dec 2026 (richer kits)
    MECHS = [M("row", "Shed the Shell", every=(5, 4), first=2, turns=2, power=(0.2, 1.1)),
             M("reflect", "Hard New Shell", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8))]


@boss("Railmaster Odo Pryce")
class RailmasterPryce(RouteBoss):
    """Heroic only, on the Charging Rail. Lock the Couplings: the rail takes his blows (hold your burst). Overcharged:
    the charge builds in whoever's holding him until a magic dispel clears it."""
    KIT = (1.0, 1.2)
    MECHS = [M("wall", "Lock the Couplings", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("stack", "Overcharged", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.2),
               dispel="magic", school="nature", answer="dispel it (magic)")]


@boss("The Coldhearth")
class TheColdhearth(RouteBoss):
    """Heroic only, in the Long Hall: the hall's great fire, gone blue and cold. Banked Embers: it banks itself down
    and blows glance off (hold your burst). The Hearth Goes Out: it's burning down, and harder every turn once it starts
    (a race)."""
    KIT = (1.0, 1.7)
    MECHS = [M("wall", "Banked Embers", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("timer", "The Hearth Goes Out", after=(14, 11), per=(10, 13), cap=(8, 8))]


@boss("The Titan's Breath")
class TheTitansBreath(RouteBoss):
    """Heroic only, in the Breath's Throat. Mirror of Rime: spells come back on their casters (hold them). Frostbite:
    a chill that deepens on someone until a magic dispel thaws it."""
    KIT = (1.0, 1.2)
    MECHS = [M("reflect", "Mirror of Rime", every=(5, 4), turns=(2, 2), power=(0.15, 0.8)),
             M("stack", "Frostbite", at="other", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.03, 0.18),
               dispel="magic", school="frost", answer="dispel it (magic)")]


@boss("Shipwright Dorcas Fenn")
class ShipwrightFenn(RouteBoss):
    """Heroic only, on the West Slip. Pinned Under the Frame: someone out of the fight until the party hurts her enough
    to let them up (burst). Launch the Hull: the whole slip comes down the ways unless she's stopped (interrupt)."""
    DANGERS = ("killing DoT", "party blast")
    KIT = (1.0, 0.55)
    MECHS = [M("remove", "Pinned Under the Frame", every=(6, 4), first=3, turns=(3, 3), free=(0.1, 0.25),
               dot=(0.17, 1.2)),
             M("cast", "Launch the Hull", every=(6, 5), first=4, window=2, power=(0.16, 0.7))]


@boss("Master-at-Arms Brannoc Teale")
class MasterAtArmsTeale(RouteBoss):
    """Heroic only, in the Waist. Muster the Watch: his marines go for the healer until someone taunts them off. Close
    Ranks: the shields go up round him (hold your burst)."""
    KIT = (1.0, 1.68)     # heroic x0.8 on 18 Dec 2026 (richer kits)
    MECHS = [M("fixate", "Muster the Watch", every=(5, 4), first=3, creatures=["Rootcutter Marine"]),
             M("wall", "Close Ranks", every=(6, 5), power=(-0.6, -0.7), turns=2)]
