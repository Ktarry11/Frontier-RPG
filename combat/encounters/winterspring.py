"""
Winterspring's two dungeons (tools/handbuilt_winterspring_dungeons.py): Mazthoril (58-60) with the Deep Lair, and
Darkwhisper Gorge (60) with the Rift. Built the way batch 5 is (Kyle, 30 Nov 2026: "At higher level Dungeons we don't
need a single trick either"): two mechanics a boss on normal, a third on heroic, three phases for each finale.

RULES
  Mazthoril           Hoarfrost: every few boss turns the floor frosts over under the row with the most of the party
                      on it, and they take cold damage for two turns (heroic: and they're slowed while it lasts). The
                      Shardmother's fight only since the 18 Dec 2026 audit.
  Darkwhisper Gorge   The Whispers: every few boss turns someone hears a voice that isn't there and deals less while it
                      lasts; a curse dispel lifts it (heroic: left on three turns, they freeze in fear and lose a turn).
                      The Whisperer's fight only since the 18 Dec 2026 audit.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, warn, unwarn
from combat.encounters.patterns import M, Patterned, _row


class WS(Patterned):
    """Batch 5's footing: the kits at 58-60 already carry the difficulty, so the kit gives a little back."""
    KIT = (0.7, 0.9)


# ====================================================================== RULES
@rule("Mazthoril", "Mazthoril: The Deep Lair")
class Hoarfrost(BossRule):
    ONLY = ("The Shardmother",)   # 18 Dec 2026 audit: one fight of five
    NORMAL = {"every": 5, "turns": 2, "frost": 0.04, "slow": 0}
    HEROIC = {"every": 5, "turns": 2, "frost": 0.06, "slow": -20}

    def start(self):
        self.left = 0

    def boss_turn(self):
        if self.left:
            self.left -= 1
            if not self.left:
                unwarn(self.engine, "hoarfrost")
        elif self.every(self.v("every"), 3):
            rows = {}
            for a in self.allies():
                rows.setdefault(_row(a), []).append(a)
            if rows:
                row, who = max(rows.items(), key=lambda kv: len(kv[1]))
                self.left = self.v("turns")
                for a in who:
                    self.effect_on(a, "enc_hoarfrost", "Hoarfrost", self.left + 1, kind="dot",
                                   potency=self.set_damage(self.v("frost")), school="frost",
                                   stat_mods=({"haste": self.v("slow")} if self.v("slow") else None))
                warn(self.engine, "hoarfrost", f"Hoarfrost under the {row} row: heal through it", self.left)
                self.say(f"The floor frosts over under the {row} row.")
        return False

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, "enc_hoarfrost") and a.current_health < a.health * 0.5:
                out["defend"].append(a)


@rule("Darkwhisper Gorge", "Darkwhisper Gorge: The Rift")
class TheWhispers(BossRule):
    ONLY = ("The Whisperer",)   # 18 Dec 2026 audit: one fight of five
    NORMAL = {"every": 5, "weak": -30, "fear": False}
    HEROIC = {"every": 4, "weak": -40, "fear": True}

    def start(self):
        self.heard, self.left = None, 0

    def boss_turn(self):
        if self.heard is not None:
            self.left -= 1
            if not self.effect(self.heard, "enc_whispers"):
                self.heard = None
                unwarn(self.engine, "whispers")
            elif self.left <= 0:
                t, self.heard = self.heard, None
                unwarn(self.engine, "whispers")
                if self.v("fear") and t.is_alive():
                    self._strip(t, "enc_whispers")
                    self.effect_on(t, "enc_whisper_fear", "Frozen by the Voice", 1, is_stun=True)
                    self.say(f"{t.name} listens too long and freezes where they stand.")
        elif self.every(self.v("every"), 3):
            t = self.pick()
            if t:
                self.heard, self.left = t, 3
                self.effect_on(t, "enc_whispers", "The Whispers", 4, dispel="curse",
                               stat_mods={"damage_dealt_pct": self.v("weak")})
                warn(self.engine, "whispers", f"{t.name} hears the whispers: remove the curse", 3, t)
                self.say(f"Something whispers to {t.name} in a voice they know.")
        return False

    def tick(self, actor):
        if self.heard is not None and not self.effect(self.heard, "enc_whispers"):
            self.heard = None
            unwarn(self.engine, "whispers")

    def hint(self, out):
        if self.heard is not None:
            out["dispel"].append((self.heard, "curse"))


# ====================================================================== MAZTHORIL
@boss("Frostwarden Ylthas")
class FrostwardenYlthas(WS):
    KIT = (0.8, 0.9)
    MECHS = [M("row", "Runes Underfoot", every=(4, 4), turns=2, power=(0.25, 0.5), school="frost"),
             M("adds", "Frostguard, to Me", creatures=("Mazthoril Frostguard",), per=(10, 15)),
             M("doom", "Rune of Binding", heroic=True, every=(0, 6), first=3, turns=(0, 3), power=(0, 0.6), dispel="curse",
               school="frost", punish=(0, 12))]


@boss("The Shardmother")
class TheShardmother(WS):
    KIT = (1.33, 0.9)
    MECHS = [M("vuln", "Shard Lodged", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3), spill=(0.3, 0.5),
               punish=(8, 15)),
             M("spread", "Splinters", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="magic"),
             M("reflect", "Crystal Facets", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("Arcanist Neltheria")
class ArcanistNeltheria(WS):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Enough of this shape.\" Her arm splits into a blue dragon's claw.",
                   "Wings of light open behind her, and the study goes cold.")
    KIT = (1.44, 0.9)
    MECHS = [M("cast", "Spell Shackle", every=(5, 4), effect="silence", turns=(1, 2), punish=(10, 15)),
             M("absorb", "Drink the Ley", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="arcane", punish=(8, 15)),
             M("blow", "Claw Under the Sleeve", phase=2, every=(4, 4), at="tank", turns=1, power=(0.4, 0.85)),
             M("row", "Dragon's Breath", phase=3, every=(4, 4), turns=2, power=(0.3, 0.55), school="frost"),
             M("timer", "She Stops Pretending", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("Hoardkeeper Rimescale")
class HoardkeeperRimescale(WS):
    KIT = (0.6, 0.75)
    MECHS = [M("blow", "Tail Sweep", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True, spill=(0.25, 0.4)),
             M("absorb", "Frozen into the Gold", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="frost", punish=(8, 15)),
             M("soak", "Coin Avalanche", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54))]


@boss("Azurmaw, Eldest of Mazthoril")
class Azurmaw(WS):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Wake, little ones.\" Whelps crack out of the ice round the clutch.",
                   "She curls tight round the eggs, and the whole cavern freezes.")
    KIT = (0.49, 0.9)
    MECHS = [M("row", "Frost Breath", every=(4, 4), turns=2, power=(0.3, 0.55), school="frost"),
             M("cast", "Frozen Solid", every=(5, 4), effect="sleep", count=(2, 3), turns=(1, 1)),
             M("adds", "Wake, Little Ones", phase=2, creatures=("Clutch Whelp",), per=(15, 25)),
             M("ramp", "For the Clutch", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Mountain's Breath", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="frost")]


# ====================================================================== DARKWHISPER GORGE
@boss("Gatewarden Zhaarok")
class GatewardenZhaarok(WS):
    KIT = (1.19, 0.9)
    MECHS = [M("vuln", "Seal-Stone Weight", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3), spill=(0.3, 0.5),
               punish=(8, 15)),
             M("blow", "Through the Seal", every=(5, 4), first=3, at="healer", turns=1, power=(0.45, 0.9),
               spill=(0.3, 0.5), punish=(6, 15)),
             M("timer", "The Gate Is Mine", heroic=True, after=(12, 12), per=(10, 8), cap=(8, 5))]


@boss("The Whisperer")
class TheWhisperer(WS):
    KIT = (1.55, 0.9)
    MECHS = [M("cast", "A Thousand Voices", every=(5, 4), effect="silence", turns=(1, 2), punish=(8, 15)),
             M("row", "Whispers in the Dark", every=(4, 4), turns=2, power=(0.3, 0.55), school="shadow"),
             M("absorb", "You Don't Trust Them", heroic=True, every=(0, 6), first=3, fill=(0, 0.3), turns=(0, 4),
               burst=(0, 0.8), school="shadow", punish=(0, 15))]


@boss("Grothak the Pit-Fed")
class GrothakThePitFed(WS):
    # kit_health on normal (5 Dec 2026, Kyle: "Boss fights should be everyone acts about 15-20 times max")
    NORMAL = {"kit_health": 0.74}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Grothak bellows, and the felhounds come up out of the pit to feed.",
                   "\"Still hungry.\" It starts eating anything it can reach.")
    MECHS = [M("blow", "Swallow Whole", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True),
             M("soak", "The Pit Erupts", every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="fire"),
             M("fixate", "Felhounds, Feed", phase=2, every=(5, 5), creatures=("Pit Felhound",)),
             M("ramp", "Still Hungry", phase=3, per=(6, 9), cap=(6, 6)),
             M("slow", "Fel Belch", heroic=True, every=(0, 5), first=2, at="healer", power=(0, 60), turns=(0, 4),
               dispel="poison")]


# ====================================================================== THE RIFT
@boss("The Bound Watcher")
class TheBoundWatcher(WS):
    MECHS = [M("absorb", "Bound by the Chain", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("stack", "Fel in the Wound", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="fire",
               cure="magic"),
             M("reflect", "Ten Thousand Years", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("Lord Ixarath, Breaker of Seals")
class LordIxarath(WS):
    # normal only (5 Dec 2026, the boss sweep): a party playing every mechanic lost 6-7 of 8 to attrition with him on
    # 7-58%; each mechanic is the game's standard size, there are just more of them (a buster, a row, adds, a spread,
    # a ramp) on top of the biggest kit at 60. Heroic is untouched.
    KIT = (0.6, 0.9)
    NORMAL = {"kit_health": 0.75}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Through the breach!\" Doomguard step out of the rift behind him.",
                   "He tears the last chain off his wrist, and the rift opens wider.")
    MECHS = [M("blow", "Brand of Ixarath", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), school="fire"),
             M("row", "Rain of Fire", every=(4, 4), turns=2, power=(0.25, 0.5), school="fire"),
             M("adds", "Through the Breach", phase=2, creatures=("Rift Doomguard",), per=(15, 25)),
             M("spread", "Mark of Ruin", phase=2, every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="magic"),
             M("ramp", "The Rift Opens Wider", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Breaker of Seals", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68), school="fire")]
