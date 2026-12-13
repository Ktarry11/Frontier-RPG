"""THE UNMAPPED'S ORIGINALS (claude/unmapped_originals_art.md, UM1 and UM2; Kyle, 11 Dec 2026: "Have them very unique
bro"). Twenty bosses that live nowhere else. They end depths like any other boss (world/unmapped/bosses.py, a little
more often than any one world boss), scaled to the party and the depth.

Each one has a kit here (its plain rotation, written at level 60 and moved to the level it's fought at) and a script in
combat/encounters/unmapped_originals.py for the thing that makes it itself. tools/build_unmapped_originals.py writes the
creatures and kits into data/creatures; run it after changing this table.

The blurbs say what you see and never why. Nothing here hints at an archive, its keeper or a wish: the originals read
as plain strangeness until prestige (claude/unmapped_town_design.md section 9).
"""


def _k(name, amount, cd=0, school="physical", **kw):
    d = {"name": name, "kind": kw.pop("kind", "damage"), "amount": amount, "cooldown": cd, "mana_cost": 0,
         "school": school}
    d.update(kw)
    return d


def _rage(name, school, power=150):
    return _k(name, 0, 99, school, kind="buff", duration=30, self_only=True, hp_below=0.35,
              stat_mods={"attack_power": power})


#: (name, sprite id, template, blurb, kit)
ORIGINALS = [
    ("The Stitched Stag", "um_stitched_stag", "beast_large",
     "A colossal stag sewn together down its spine from two different animals. The halves don't agree about anything.",
     [_k("Gore", 360), _k("Violet Antlers", 320, 4, "arcane"), _k("Wild Kick", 470, 5),
      _rage("Two Hearts Racing", "physical")]),
    ("Mother Undertow", "um_mother_undertow", "elemental_caster",
     "A drowned giantess made of standing black water. Pale shapes drift inside her and never settle.",
     [_k("Cold Hand", 350, 0, "frost"), _k("Black Water", 300, 4, "frost"),
      _k("Brine Surge", 230, 5, "frost", is_aoe=True), _rage("The Tide Turns", "frost")]),
    ("The Many-Doored Man", "um_many_doored_man", "humanoid_caster",
     "A gaunt giant whose chest is a cluster of small doors. Each one opens somewhere else.",
     [_k("Hinge Strike", 350, 0, "physical"), _k("Draught", 310, 4, "arcane"), _k("Slam the Door", 460, 5),
      _rage("Every Door at Once", "arcane")]),
    ("Kettleback", "um_kettleback", "beast_large",
     "A vast old tortoise with a ruined village on its shell. The chimneys are still smoking.",
     [_k("Heavy Bite", 380), _k("Shell Bash", 330, 4), _k("Falling Tiles", 220, 5, is_aoe=True),
      _rage("Old and Angry", "physical", 130)]),
    ("The Open Seam", "um_open_seam", "elemental_caster",
     "A tall tear in the air with its edges stapled shut. Through it you can see a different sky.",
     [_k("Torn Edge", 350, 0, "arcane"), _k("Staple Claw", 320, 4), _k("Draft from Elsewhere", 230, 5, "arcane",
                                                                       is_aoe=True),
      _rage("Wider", "arcane")]),
    ("Nest of Wolves", "um_nest_of_wolves", "beast_fast",
     "Three wolves grown into one, each head bursting out of the last one's mouth.",
     [_k("Bite", 340), _k("Worrying Jaws", 140, 4, kind="dot", duration=4), _k("Pounce", 450, 5),
      _rage("All Three Hungry", "physical", 170)]),
    ("The Weeping Orrery", "um_weeping_orrery", "elemental_caster",
     "Rings of stone and brass carrying small worlds of molten glass. The worlds drip light like tears.",
     [_k("Ring Strike", 340, 0, "arcane"), _k("Molten Drop", 320, 4, "fire"), _k("Cold World", 300, 4, "frost"),
      _rage("Spinning Faster", "arcane")]),
    ("The Lantern Shepherd", "um_lantern_shepherd", "humanoid_caster",
     "A hunched shepherd whose head is a lantern, herding a flock of tiny lost lights with his crook.",
     [_k("Crook", 340), _k("Lantern Flare", 320, 4, "fire"), _k("Long Shadow", 130, 5, "shadow", kind="dot",
                                                                duration=4, dispel_type="magic"),
      _rage("The Flame Gutters", "fire")]),
    ("The Hanging Colossus", "um_hanging_colossus", "elemental_bruiser",
     "A broken titan statue hanging upside down from a ceiling of roots. Half of it is roots now.",
     [_k("Stone Fist", 390), _k("Root Lash", 320, 4, "nature"), _k("Falling Rubble", 230, 5, is_aoe=True),
      _rage("The Roots Tighten", "nature", 140)]),
    ("The Twice-Born Drake", "um_twice_born_drake", "beast_large",
     "A drake with a second drake growing out of its back, upside down. One is fire and one is frost.",
     [_k("Claw", 360), _k("Fire Bite", 320, 4, "fire"), _k("Frost Bite", 320, 4, "frost"),
      _rage("Both Awake", "fire")]),
    ("The Fault", "um_the_fault", "elemental_bruiser",
     "An earth elemental cut clean in two along a perfectly straight line. The halves don't line up any more.",
     [_k("Rock Fist", 380), _k("Magma Vein", 140, 4, "fire", kind="dot", duration=4), _k("Tremor", 220, 5,
                                                                                      is_aoe=True),
      _rage("Slipping", "physical", 140)]),
    ("The Sand-Held Knight", "um_sand_held_knight", "humanoid_warrior",
     "A knight whose missing half is falling sand. The sand still holds his shape.",
     [_k("Cleave", 370), _k("Shield of Sand", 300, 4), _k("Sandblast", 230, 5, is_aoe=True),
      _rage("Last of the Sand", "physical")]),
    ("Maw of the Deep Trench", "um_maw_of_the_deep_trench", "aquatic_basic",
     "A huge pale lure-fish dragging itself along on long, thin arms. Its eyes are milky and blind.",
     [_k("Snap", 360), _k("Grasping Arms", 320, 4), _k("Pressure", 220, 5, "frost", is_aoe=True),
      _rage("Starving", "physical", 160)]),
    ("The Mirror Twins", "um_mirror_twins", "humanoid_caster",
     "Two figures pressed palm to palm through a broken mirror. One moves a moment after the other.",
     [_k("Gilded Strike", 340, 0, "holy"), _k("Dark Strike", 340, 3, "shadow"), _k("Splinter", 230, 5, "arcane",
                                                                                 is_aoe=True),
      _rage("Out of Step", "shadow")]),
    ("The Tolling Bell", "um_tolling_bell", "elemental_bruiser",
     "A huge cracked bell walking on four long legs. Its clapper is a skull on a chain.",
     [_k("Stilt Kick", 360), _k("Iron Rim", 330, 4), _k("Echo", 220, 5, "shadow", is_aoe=True),
      _rage("Ringing", "shadow")]),
    ("The Salt Saint", "um_salt_saint", "elemental_caster",
     "A crumbling statue of a robed martyr made of salt. It weeps brine.",
     [_k("Salt Hand", 340, 0, "holy"), _k("Brine", 300, 4, "frost"), _k("Crystal Shards", 230, 5, is_aoe=True),
      _rage("Falling Apart", "holy")]),
    ("The Bottled Storm", "um_bottled_storm", "elemental_caster",
     "A giant cracked bottle with a living thunderstorm inside, walking on legs of broken glass.",
     [_k("Glass Kick", 340), _k("Spark", 330, 3, "nature"), _k("Thunderclap", 230, 5, "nature", is_aoe=True),
      _rage("Building", "nature")]),
    ("Old Mother Thistle", "um_old_mother_thistle", "humanoid_caster",
     "A towering hag of thistle and bramble. A garden of sleeping faces grows on her back.",
     [_k("Thorned Hand", 340, 0, "nature"), _k("Pollen", 140, 4, "nature", kind="dot", duration=4,
                                               dispel_type="poison"), _k("Lash", 450, 5, "nature"),
      _rage("The Garden Wakes", "nature")]),
    ("The Heron of Seven Necks", "um_heron_of_seven_necks", "beast_fast",
     "A towering grey heron with seven long necks. Every beak holds something it took.",
     [_k("Peck", 340), _k("Seven Strikes", 160, 4, is_aoe=True), _k("Wing Buffet", 420, 5),
      _rage("Every Neck at Once", "physical", 160)]),
    ("The Sun That Came Through", "um_sun_that_came_through", "elemental_caster",
     "A tall figure of black void whose head is a dying red sun. Its light is going out.",
     [_k("Ember Touch", 350, 0, "fire"), _k("Red Light", 330, 4, "fire"), _k("Flare", 230, 5, "fire",
                                                                            is_aoe=True),
      _rage("The Last Light", "fire", 170)]),
]

#: the Lantern Shepherd's flock: a creature of its own so it never walks the world
LOST_LIGHT = ("Lost Light", "wisp_2", "elemental_caster",
              "A tiny floating light, faintly shaped like a person.",
              [_k("Flicker", 120, 0, "holy")])

NAMES = [o[0] for o in ORIGINALS]
SPRITES = {o[0]: o[1] for o in ORIGINALS + [LOST_LIGHT]}
BLURBS = {o[0]: o[3] for o in ORIGINALS}
LEVEL = 60
MULTIPLIER = 2.4


def kit_id(name):
    return "um_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")
