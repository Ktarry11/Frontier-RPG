"""
The sea's seven leviathans as raid-level world bosses (tools/build_leviathan_raids.py).

Kyle, 11 Dec 2026: "Make leviathan raid level perhaps". They were rare-roll elites at item level 68; now each is a
fight you go looking for, at its lair, once a week, harder than any heroic's last boss, with item level 75 loot (the
raid tier, T1's level). There's no heroic mode out in the open sea, so every number is a plain value at the top of
what the heroic dungeons use, and every boss has three phases and six or seven mechanics.

The answers are class tools, as in every dungeon (Kyle: "answers must be class tools, not a generic Defend"): defensives
for the blows, dispels for the holds, cleanses for the spreads, interrupts for the casts, burst for the removals, and
the whole party bracing for the soaks.
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class Leviathan(Patterned):
    """Level 60, out in the open, raid-level: the kit hits like a heroic last boss's."""
    KIT = (0.85, 0.85)
    PHASES = (0.66, 0.33)


@boss("Grandmother Coil")
class GrandmotherCoil(Leviathan):
    PHASE_LINES = ("The kelp round the Serpent's Coil starts to move on its own. Her brood has woken, and they've come "
                   "home to her.",
                   "Grandmother Coil stops thrashing and goes very still, and that's worse.")
    MECHS = [M("blow", "Thrash of the Ages", every=4, at="tank", turns=2, power=0.9, school="nature",
               answer="defensive cooldown"),
             M("hold", "The Coil Closes", every=6, count=2, turns=1, power=0.15),
             M("remove", "Swallowed Whole", every=7, first=4, turns=2, free=0.05, dot=0.05, school="nature"),
             M("spread", "Venom of Ages", phase=2, every=4, power=0.045, school="nature", dispel="poison"),
             M("summon", "Her Brood Wakes", phase=2, every=1, creature="Coilspawn", count=2, hp=0.05, damage=0.6),
             M("ramp", "Grandmother's Patience", phase=3, per=9, cap=6),
             M("soak", "The Kelp Goes Still", every=6, turns=2, power=1.6, school="nature")]


@boss("The Pale Shark")
class ThePaleShark(Leviathan):
    PHASE_LINES = ("The reef sharks that follow her come in off the Shark's Run, all at once and in silence.",
                   "Blood's in the water now, and the Pale Shark stops circling.")
    MECHS = [M("blow", "Pale Jaws", every=4, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("remove", "Dragged Into the Blue", every=6, first=3, turns=2, free=0.05, dot=0.05),
             M("row", "Tail Sweep", every=5, turns=2, power=0.5),
             M("spread", "Blood in the Water", every=4, power=0.045, school="physical", dispel="bleed"),
             M("summon", "The Run Follows Her", phase=2, every=1, creature="Reef Shark", count=2, hp=0.05,
               damage=0.6),
             M("timer", "No Sound at All", phase=3, after=4, per=8, cap=5),
             M("soak", "Out of the Blue", every=6, turns=2, power=1.6)]


@boss("The Lure")
class TheLure(Leviathan):
    PHASE_LINES = ("The light on the stalk splits into a dozen little lights, and they swim out to meet you.",
                   "The Lure's light goes out, and in the dark you can only hear the jaws.")
    MECHS = [M("blow", "The Mouth Closes", every=4, at="tank", turns=1, power=0.85, open=0.25,
               answer="defensive cooldown"),
             M("cast", "A Light Like Theirs", every=5, power=0.4, school="arcane"),
             M("hold", "Follow the Light", every=6, count=2, turns=1),
             M("reflect", "The Lure Turns", every=7, turns=2),
             M("summon", "Little Lights", phase=2, every=1, creature="Abyssal Lanternfish", count=2, hp=0.05,
               damage=0.6),
             M("drain", "Feeding in the Dark", phase=3, every=4, at="lowest", power=0.45, school="arcane"),
             M("soak", "The Plains Go Dark", every=6, turns=2, power=1.6, school="arcane")]


@boss("The Trench Ghost")
class TheTrenchGhost(Leviathan):
    PHASE_LINES = ("The motes go dark all round the Hollow, and the wisps come down the ledges toward the light you're "
                   "carrying.",
                   "The whisper under everything gets louder, and the Trench Ghost moves like it's listening to it.")
    MECHS = [M("blow", "Bone-White Jaw", every=4, at="tank", turns=2, power=0.9, school="frost",
               answer="defensive cooldown"),
             M("spread", "The Cold Under Everything", every=4, power=0.045, school="shadow", dispel="magic"),
             M("remove", "Taken From the Ledge", every=7, first=4, turns=2, free=0.05, dot=0.05, school="frost"),
             M("row", "Torn-Sail Fins", every=5, turns=2, power=0.5, school="frost"),
             M("summon", "The Motes Go Dark", phase=2, every=1, creature="Whisper Wisp", count=2, hp=0.05,
               damage=0.6),
             M("cast", "The Whisper Answers", phase=3, every=6, at="healer", effect="silence", turns=2),
             M("ramp", "The Trench Remembers", phase=3, per=9, cap=6),
             M("soak", "Passing Over", every=6, turns=2, power=1.6, school="frost")]


# ---- the three more (Kyle, 11 Dec 2026: "how about we add 3 new leviathans")

@boss("The Walking Hill")
class TheWalkingHill(Leviathan):
    """The slow one: it shuts itself in its shell (burst it open after), and the forest on its back wakes up."""
    PHASE_LINES = ("The forest on the Walking Hill's back shakes, and the crawlers living in it come down the shell "
                   "toward you.",
                   "The Walking Hill is wide awake now, for the first time in a hundred years, and it's angry about it.")
    MECHS = [M("blow", "The Shell Comes Down", every=4, at="tank", turns=2, power=0.9, answer="defensive cooldown"),
             M("wall", "Into the Shell", every=6, power=-0.6, turns=2),
             M("hold", "Pinned Under a Flipper", every=6, count=2, turns=1, power=0.15),
             M("remove", "Pulled Under the Silt", every=7, first=4, turns=2, free=0.05, dot=0.05, school="nature"),
             M("row", "Flipper Sweep", every=5, turns=2, power=0.5),
             M("stack", "Silt in the Lungs", every=3, at="other", cap=4, power=0.035, school="nature"),
             M("summon", "The Forest on Its Back", phase=2, every=1, creature="Holdfast Crawler", count=2, hp=0.05,
               damage=0.6),
             M("ramp", "A Hundred Years Awake", phase=3, per=9, cap=6),
             M("soak", "The Floor Tilts", every=6, turns=2, power=1.6, school="nature")]


@boss("The Bell Mother")
class TheBellMother(Leviathan):
    """The bright one: her threads poison and hold, and when she rings, the healer can't cast."""
    PHASE_LINES = ("The Bell Mother's light pulses faster, and the little jellies she's been carrying drift out from "
                   "under her bell.",
                   "Her bell rings without stopping now, and the light pulls upward at everything alive.")
    MECHS = [M("blow", "Bell-Weight", every=4, at="tank", turns=2, power=0.85, school="holy",
               answer="defensive cooldown"),
             M("spread", "Stinging Threads", every=4, power=0.045, school="nature", dispel="poison"),
             M("hold", "Tangled in Threads", every=6, count=2, turns=1),
             M("summon", "Her Budding Young", phase=2, every=1, creature="Bladder Jelly", count=2, hp=0.05,
               damage=0.6),
             M("cast", "The Bell Rings", phase=2, every=6, at="healer", effect="silence", turns=2),
             M("drain", "Light Drawn Upward", phase=3, every=4, at="lowest", power=0.45, school="holy"),
             M("soak", "Toll", every=6, turns=2, power=1.6, school="holy")]


@boss("The Boiling Fist")
class TheBoilingFist(Leviathan):
    """The fast one: every strike scalds the tank a little more, and once the water boils the clock is running."""
    PHASE_LINES = ("The Eelmasters come back down into the pen with their goads, shouting their beast on.",
                   "The water in the pen starts to boil, and the Boiling Fist strikes faster than you can see.")
    MECHS = [M("blow", "The Fist", every=4, at="tank", turns=1, power=1.05, open=0.25, answer="defensive cooldown"),
             M("hold", "Shackle Snap", every=6, count=2, turns=1, power=0.15),
             M("stack", "Scalded", every=3, at="tank", cap=5, power=0.05, school="fire"),
             M("spread", "Boiling Water", every=4, power=0.05, school="fire", dispel="magic"),
             M("row", "Cavitation", every=5, turns=2, power=0.65, school="fire"),
             M("remove", "Speared and Dragged", every=7, first=4, turns=2, free=0.05, dot=0.05),
             M("summon", "The Keepers Come", phase=2, every=1, creature="Brine Court Eelmaster", count=2, hp=0.05,
               damage=0.6),
             M("timer", "The Water Boils", phase=3, after=3, per=6, cap=6),
             M("soak", "Shell-Crack Shockwave", every=5, turns=2, power=1.9, school="fire")]
