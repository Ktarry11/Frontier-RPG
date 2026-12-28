#!/usr/bin/env python3
"""The class books of Dire Maul, and what Lorekeeper Lydros gives for one. Writes data/items/class_books.json.

    PYTHONPATH=. python3 tools/build_class_books.py

Kyle, 21 Dec 2026, on what brings people back to Dire Maul: "class books in the Highborne library". One book a class.
Any boss in the city can drop one (world/class_books.py), mostly for a class that's in the party, and Lydros in the
Capital Gardens' library trades it for that class's own trinket: one for damage, one for healing, one for tanking, as
the class has them. The player picks.

IT TAKES MORE THAN THE BOOK (Kyle, the same day: "Make the class trinket ilvl 69 but a bit of a task to get. Like you need
to bring something else to complete the quest too?"). Ten thousand years haven't been kind to the books, so Lydros needs
ten loose pages from round the city and four pieces to rebind one with: the last boss of each wing and of the evening
drops one on a heroic run, every time.

Every trinket answers to its class's own abilities (the proc's ability_filter), so a Mage's does nothing for a
Warlock. No two share a line of stats, and none is a stat stick. Item level 69, epic, worn at 60, bound.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import build_item_effects as E  # noqa: E402

OUT = ROOT / "data/items/class_books.json"
ILVL, POWER = 69, E.RARITY["epic"]

#: class -> (the book, its icon, what's written about it)
BOOKS = {
    "Barbarian": ("Hitting Things: The Complete Edition", "gear_wow_tome_book_01", "Every page is the same page. Somebody has underlined it."),
    "Bloodmage": ("A Vein Pursuit", "gear_wow_tome_book_02", "The ink never dried, and the librarians stopped asking what it was."),
    "Chronomancer": ("The Book You Haven't Written Yet", "gear_wow_tome_book_03", "It's in your handwriting. There's a coffee ring on page nine that isn't there yet."),
    "Cultist": ("Whispers and How to Ignore Them", "gear_wow_tome_book_04", "The last chapter is blank, and it hums."),
    "Druid": ("The Emerald Dream: Field Notes", "gear_wow_book_green", "Half of it was written by a bear, and the handwriting is better in that half."),
    "Felsworn": ("Bargains I Regret, Volume One", "gear_wow_tome_book_06", "There's no volume two. There's a scorch mark where volume two would go."),
    "Guardian": ("Standing Your Ground", "gear_wow_tome_book_08", "It's bound in iron. Several people have used it as a shield, and it shows."),
    "Hunter": ("The Greatest Race of Hunters", "gear_wow_tome_book_09", "The author doesn't say which race. The margins are full of people arguing about it."),
    "Knight of Xoroth": ("The Care and Feeding of Burning Horses", "gear_wow_tome_book_10", "Chapter one is about gloves."),
    "Legionnaire": ("Left, Right, and Other Instructions", "gear_wow_tome_book_08", "It's a marching manual. The last forty pages are about what to do when somebody won't move."),
    "Mage": ("The Arcanist's Cookbook", "gear_wow_tome_book_11", "It really does have recipes in it. Don't make the souffle."),
    "Necromancer": ("Raising a Family", "gear_wow_tome_book_12", "It was shelved with the parenting books for about nine hundred years."),
    "Paladin": ("The Light and How to Swing It", "gear_wow_tome_book_13", "The diagrams are mostly of hammers."),
    "Priest": ("What the Light Won't Tell You", "gear_wow_book_prayers", "Somebody has torn out the page with the answer on it."),
    "Primalist": ("Conversations with Rocks", "gear_wow_tome_book_14", "The rocks get most of the good lines."),
    "Pyromancer": ("Indoor Fires for Every Occasion", "gear_wow_tome_book_15", "It's the only copy. There used to be four."),
    "Ranger": ("Walking Quietly, and Other Lost Arts", "gear_inv_tome_1", "Nobody has ever seen it being returned."),
    "Reaper": ("Overdue", "gear_inv_tome_2", "The lending card has one name on it, over and over, in the same careful hand."),
    "Rogue": ("A Study in Stealth and Treachery", "gear_inv_tome_3", "It wasn't on the shelf. Check your pockets."),
    "Runemaster": ("Runes for the Impatient", "gear_inv_tome_4", "The short version of a nine-volume work. The author apologises on every page."),
    "Shaman": ("Frost Shock and You", "gear_inv_tome_5", "It's a slim volume, and there's a surprising amount in it about manners."),
    "Starcaller": ("Naming the Dark Between Stars", "gear_inv_tome_6", "The charts are of a sky that hasn't been overhead for ten thousand years."),
    "Stormbringer": ("Please Do Not Read Outdoors", "gear_inv_tome_7", "The title is a warning. The scorched edges are why."),
    "Sun Cleric": ("Mornings, a Defence", "gear_inv_tome_8", "It's a cheerful book, and you'd be surprised how much of it is about hitting people."),
    "Templar": ("Oaths and Their Loopholes", "gear_wow_tome_scarlet_hours", "The loopholes section says there aren't any, for sixty pages."),
    "Tideweaver": ("On the Weight of Water", "gear_wow_tome_hyjal_d_01", "It's damp. It has been damp since before the city fell."),
    "Tinker": ("Some Assembly Required", "templar_oathkeeper_holy_books", "There are three screws taped inside the back cover, and no word about where they go."),
    "Venomancer": ("Delicious Things You Must Not Eat", "book_of_shadra", "The author's notes stop halfway through a sentence about mushrooms."),
    "Warlock": ("Harnessing Shadows", "book_of_n_zoth", "It's chained shut. The chain is on the inside."),
    "Warrior": ("Codex of Defense", "gear_epic_tome_1", "It has stopped at least three swords, going by the cover."),
    "Witch Doctor": ("Big Voodoo, Little Voodoo", "leeching_tome", "A small doll falls out when you open it. It looks a bit like you."),
    "Witch Hunter": ("Is Your Neighbour a Witch?", "gore_tome", "There's a checklist. Your neighbour is a witch."),
}

#: what it takes to rebind one: id -> (name, icon, how many, the boss who has it, what's written about it)
PIECES = {
    "dm_living_thread": ("Living Thread", "LIVING", 1, "Alzzin the Wildshaper",
                         "Vine, spun as fine as silk, and still growing. Highborne binders swore by it, because a book "
                         "sewn with it mends itself."),
    "dm_pylonglass_clasp": ("Pylonglass Clasp", "PYLON", 1, "Prince Tortheldrin",
                            "A silver book clasp set with a splinter of the prince's last pylon. It's made to hold things "
                            "shut."),
    "dm_kings_boot_leather": ("King's Boot-Leather", "LEATHER", 1, "King Gordok",
                              "It's the toughest hide in the city, and it's been on the king's foot. Air it first."),
    "dm_still_evening": ("An Hour of Still Evening", "EVENING", 1, "Prince Tortheldrin, the Evening Before",
                         "One hour of the last good evening, stoppered. Ink dries properly in it."),
    "dm_loose_page": ("Loose Page", "PAGE", 10, None,
                      "Ten thousand years of draughts have spread the library over the whole city. Lorekeeper Lydros "
                      "knows where every one of them goes."),
}
#: which specs each option suits, where the class has two for damage: (the first, the second)
STYLES = {
    "Bloodmage": ("Sanguine", "Accursed"), "Cultist": ("Corruption", "Godblade"),
    "Druid": ("Balance", "Feral, as a cat"), "Felsworn": ("Infernal", "Slayer"),
    "Legionnaire": ("Ravager", "Cataclysm"), "Primalist": ("Geomancy", "Wildwalker"), "Ranger": ("Archery and Farstrider", "Brigand"),
    "Runemaster": ("Engravement and Glyphic", "Riftblade"), "Shaman": ("Elemental", "Enhancement"),
    "Starcaller": ("Sentinel", "Warden"), "Sun Cleric": ("Piety", "Valkyrie"),
    "Tinker": ("Demolition", "Mechanics"), "Venomancer": ("Venom", "Stalking"),
    "Witch Hunter": ("Inquisition and Houndmaster", "Boltslinger"),
}
PIECE_STAND_INS = ["druid_regrowth", "gear_inv_jewelry_talisman_14", "gear_inv_belt_16", "mage_arcane_missiles",
                   "gear_wow_tome_book_06"]
PIECE_ICONS = {"LIVING": "cb_living_thread", "PYLON": "cb_pylonglass_clasp", "LEATHER": "cb_kings_boot_leather",
               "EVENING": "cb_an_hour_of_still_evening", "PAGE": "cb_loose_pages"}

# a stat line: its lead, then what else it carries
INT, SPI, STR, AGI = "intellect", "spirit", "strength", "agility"
SP, HP, AP, STA = "spell_power", "healing_power", "attack_power", "stamina"
SC, PC, HA, HI, SH, PEN, MP = ("crit_chance_spell", "crit_chance_physical", "haste", "hit_rating", "spell_hit_rating",
                               "spell_penetration", "mp5")
DEF, DOD, PAR = "defense_rating", "dodge_rating", "parry_rating"

#: (class, job, trinket, stats, kind, the buff's name, abilities it answers to, kind's extra, flavour)
#: kinds: buff (a stat for three turns), dmg, reset (finish a cooldown), mana, splash, selfheal, guard (armour)
D, H, T = "damage", "healing", "tanking"
D2 = "damage2"      # a class's second way of dealing damage (Kyle: "a druid ... gets to pick between resto, tank, moonkin, or cat")
ROWS = [
    ("Barbarian", D, "Page Nine, Folded Small", {AP: .45, STR: .25, PC: .3}, "buff", "Page Nine", ["ancestral_strike", "savage_strike", "brutal_swing", "smash", "gutspiller"], "attack_power", "It says to hit them again."),
    ("Bloodmage", D, "Stoppered Heartsblood", {AP: .4, AGI: .3, HA: .3}, "dmg", "Heartsblood", ["bloodbolt", "bloodmoon_blast", "reave", "claw_sweep"], None, "It keeps time, faintly, with yours."),
    ("Bloodmage", T, "The Second Pulse", {STA: .5, DOD: .3, AGI: .2}, "selfheal", "Second Pulse", ["bloodfang_bite", "reave", "claw_sweep", "vampyrs_kiss"], None, "A spare, in case."),
    ("Bloodmage", H, "Physician's Red Lancet", {HP: .5, SPI: .2, SC: .3}, "splash", "Shared Vein", ["sanguine_mend", "dark_liturgy", "hemoglobe"], None, "The blade's never been sharpened and never needed it."),
    ("Chronomancer", D, "Tomorrow's Bookmark", {SP: .45, INT: .25, HA: .3}, "reset", "Already Happened", ["decomposition", "chromatic_shard", "anomaly_spike", "shatter_echo", "wand_of_time"], ["melt_reality", "timerend"], "It marks a page you'll reach on Thursday."),
    ("Chronomancer", H, "The Unbroken Hourglass", {HP: .5, INT: .3, HA: .2}, "buff", "Borrowed Minutes", ["reverse_wound", "accelerated_recovery", "epoch"], "healing_power", "The sand falls up when nobody's hurt."),
    ("Cultist", D, "An Eye That Closed Politely", {AP: .4, STR: .25, INT: .35}, "dmg", "It Looked Back", ["horrorbolt", "netherstrike", "darkwither", "eldritch_shock", "abyssal_decay"], None, "It opens again if you're rude to it."),
    ("Cultist", T, "Barnacled Prayer-Stone", {STA: .5, DEF: .3, STR: .2}, "guard", "Barnacled", ["twilight_shieldtoss", "entropic_strike", "entropic_slam", "dreadfall_tank"], None, "Something is still growing on it, and it seems happy."),
    ("Cultist", H, "The Kindest Whisper", {HP: .55, SPI: .3, MP: .15}, "mana", None, ["eldritch_mending", "devour_curse", "void_embrace"], None, "It only ever says nice things. That's what's wrong with it."),
    ("Druid", D, "Pressed Moonflower", {SP: .45, INT: .25, SH: .3}, "buff", "Moonflower", ["wrath", "starfire", "moonfire"], "spell_power", "It was pressed between two pages about the moon, and it still opens at night."),
    ("Druid", T, "Bear's Own Margin Note", {STA: .45, AGI: .25, DOD: .3}, "guard", "Thick Skin", ["maul", "mangle", "swipe_bear"], None, "It's a claw mark. Scholars agree that it's a very good point."),
    ("Druid", H, "Acorn from a Dream", {HP: .5, SPI: .3, HA: .2}, "reset", "Dreamt Awake", ["rejuvenation", "regrowth", "healing_touch"], ["swiftmend"], "Plant it anywhere, and it comes up somewhere else."),
    ("Felsworn", D, "Unsigned Contract", {AP: .4, AGI: .3, INT: .3}, "reset", "Fine Print", ["twin_slice", "fel_fireball", "chaos_rush", "felwrath"], ["annihilan_strike", "felglare"], "It's waiting very patiently for a name."),
    ("Felsworn", T, "Warden's Broken Glaive-Tip", {STA: .5, DOD: .25, PAR: .25}, "selfheal", "Paid in Full", ["sunder", "immolation_aura", "felrend", "carve"], None, "Whoever broke it is still in one piece, which is more than you can say for the glaive."),
    ("Guardian", D, "Drum-Major's Mouthpiece", {AP: .45, STR: .35, STA: .2}, "buff", "The Old Marching Tune", ["heavy_blow", "ram", "pulverize", "sound_of_war"], "attack_power", "Blow through it and everybody within a mile stands up straight."),
    ("Guardian", T, "Rivet from the Last Gate", {STA: .45, "block_value": .25, DEF: .3}, "guard", "The Gate Held", ["bastion_slam", "reprisal", "broad_sweep", "advance"], None, "The gate fell in the end, and this rivet didn't."),
    ("Hunter", D, "The Disputed Feather", {AP: .45, AGI: .25, HI: .3}, "reset", "One More Arrow", ["steady_shot", "arcane_shot", "multi_shot"], ["aimed_shot", "chimera_shot", "black_arrow"], "Four races say it's from their bird."),
    ("Knight of Xoroth", D, "Horseshoe, Still Warm", {AP: .4, STR: .3, HA: .3}, "dmg", "Kicked", ["infernal_strike", "sever", "gore", "skulltaker", "flamewrath"], None, "It's been warm for as long as anybody's been brave enough to check."),
    ("Knight of Xoroth", T, "Dreadsteed's Bridle-Ring", {STA: .5, DEF: .25, PAR: .25}, "guard", "Rein It In", ["shieldgore", "searing_blade", "chainwhip", "hellmaw"], None, "The horse let go of it. Nobody took it off the horse."),
    ("Legionnaire", D, "Axe-Head That Kept Going", {AP: .45, STR: .3, HI: .25}, "dmg", "Kept Going", ["stave_in", "swing_through", "one_after_the_other", "headfirst"], None, "The handle's still where he let go of it."),
    ("Legionnaire", T, "Arrowhead, Returned to Sender", {STA: .5, DEF: .3, "block_value": .2}, "guard", "Return Address", ["borrowed_blow", "edge_of_the_shield", "wide_of_the_shield", "settle_up"], None, "Somebody scratched a name on it, and somebody else has scratched a different one on the back."),
    ("Mage", D, "Cook's Tasting Spoon", {SP: .45, INT: .25, SC: .3}, "buff", "A Pinch More", ["fireball", "fire_blast", "frostbolt", "ice_lance", "arcane_blast", "arcane_missiles"], "spell_power", "Fire on one side, frost on the other. Mind which side you lick."),
    ("Necromancer", D, "Baby's First Femur", {SP: .5, INT: .25, PEN: .25}, "reset", "Up You Get", ["crypt_swarm", "lichfrost", "corpse_explosion", "plague_of_undeath"], ["lichplague", "lich_bolt", "ice_barrage", "animate_skeletal_archers"], "It's been gnawed, lovingly."),
    ("Paladin", D, "Well-Swung Hinge", {AP: .4, STR: .3, PC: .3}, "dmg", "Swung", ["crusader_strike", "judgement", "exorcism"], None, "It came off a chapel door, and the door went first."),
    ("Paladin", T, "The Stubborn Candle", {STA: .5, DEF: .3, INT: .2}, "guard", "Stubborn Light", ["avengers_shield", "hammer_of_the_righteous", "consecration"], None, "You can't blow it out. Several people have tried, and one of them was a dragon."),
    ("Paladin", H, "Thumbed-Down Psalter Ribbon", {HP: .55, INT: .3, SC: .15}, "buff", "Found the Page", ["holy_light", "flash_of_light", "holy_shock"], "healing_power", "It always falls at the verse you needed."),
    ("Priest", D, "The Torn-Out Page", {SP: .45, SPI: .3, SH: .25}, "dmg", "The Answer", ["mind_flay", "shadow_word_pain", "vampiric_touch", "smite"], None, "Reading it once is a mistake that everybody makes."),
    ("Priest", H, "Pillow-Book Rosary", {HP: .5, SPI: .35, INT: .15}, "splash", "And You, and You", ["heal", "flash_heal", "greater_heal", "penance"], None, "The beads are worn smooth from being held for other people."),
    ("Primalist", D, "A Rock with Opinions", {AP: .4, STR: .3, INT: .3}, "dmg", "It Has a Point", ["seismic_wave", "stoneshard", "geode_barrage", "primal_rush"], None, "It thinks you should have gone left."),
    ("Primalist", T, "Mountain's Little Brother", {STA: .5, STR: .25, "block_value": .25}, "guard", "Sit Down", ["seismic_crash", "terrasurge", "mountain_fury", "rock_shower"], None, "It's small for a mountain, and it's sensitive about it."),
    ("Primalist", H, "Mossy Paperweight", {HP: .45, SPI: .3, INT: .25}, "splash", "Moss Spreads", ["hand_of_the_earthmother", "grove_tender", "primal_pulse"], None, "It's kept the same page open since the city fell, and the page is about patience."),
    ("Pyromancer", D, "The Fourth Copy's Ashes", {SP: .5, INT: .2, STA: .3}, "reset", "Relit", ["dragonfire", "explode", "ignite", "scalding_brand", "flare_bolt"], ["meteor", "destroyers_maw", "pyroclasm", "echo_of_nozdormu"], "They're still reading, in their way."),
    ("Pyromancer", H, "Hearthkeeper's Poker", {HP: .5, INT: .2, HA: .3}, "buff", "Banked Coals", ["ember_touch", "kindle", "cinderheart"], "healing_power", "It's for keeping a fire in, which is harder than starting one."),
    ("Ranger", D, "Sole of a Silent Boot", {AP: .4, AGI: .25, PC: .2, HI: .15}, "buff", "Not a Sound", ["quick_shot", "power_shot", "toxic_dart", "javelin_toss", "wild_strike"], "attack_power", "Drop it. Go on, you won't hear it land."),
    ("Reaper", D, "Library Fine, Unpaid", {AP: .45, AGI: .35, STA: .2}, "dmg", "Collected", ["soul_strike", "soulrend", "wraithblade", "reliquary_of_the_lost", "reap"], None, "It comes to nine thousand years at two coppers a day."),
    ("Reaper", T, "Mourner's Black Button", {STA: .45, DOD: .3, DEF: .25}, "selfheal", "Not Yet", ["soulslam", "dreadwake", "corporeal_flay", "reap"], None, "It came off a coat that somebody expected to be buried in."),
    ("Rogue", D, "Somebody Else's Library Card", {AP: .4, AGI: .3, HI: .15, HA: .15}, "reset", "Never Here", ["sinister_strike", "backstab", "mutilate", "eviscerate", "envenom", "shiv"], ["ambush", "riposte", "ghostly_strike"], "The name's been scratched out, and then somebody else's name has been scratched out."),
    ("Runemaster", D, "Rune for Hurry", {SP: .4, STA: .3, SC: .3}, "buff", "Skipped to the End", ["runeblade", "frost_blade", "fire_blade", "primordial_blast", "runic_obliteration", "elemental_burst"], "spell_power", "It's missing two strokes, because the carver was in one."),
    ("Shaman", D, "Polite Icicle", {SP: .45, INT: .3, HA: .15, SC: .1}, "reset", "Beg Your Pardon", ["lightning_bolt", "earth_shock", "flame_shock", "frost_shock"], ["lava_burst", "chain_lightning"], "It says sorry just before, and that's the frightening part."),
    ("Shaman", H, "Jar of the Last Good Rain", {HP: .55, INT: .2, MP: .25}, "splash", "Good Rain", ["healing_wave", "lesser_healing_wave", "riptide"], None, "The label says which Tuesday."),
    ("Starcaller", D, "Lens Ground for a Dead Star", {AP: .25, SP: .3, INT: .2, STR: .25}, "dmg", "Old Light", ["lunar_lance", "celestial_strike", "moon_arrow", "starfire_shot", "astral_flare"], None, "The light's still on its way."),
    ("Starcaller", T, "Moonward Door-Knocker", {STA: .5, PAR: .3, STR: .2}, "guard", "Nobody's Home", ["starsunder", "starsweep", "celestial_cleave", "vengeance_of_elune"], None, "It's shaped like the moon, and it's been knocked on by worse than you."),
    ("Starcaller", H, "Dew off the Moonwell Steps", {HP: .5, SPI: .25, SC: .25}, "mana", None, ["moonwell_splash", "hand_of_elune"], None, "It was gathered on the last clear night, and it hasn't noticed that the night ended."),
    ("Stormbringer", D, "Lightning's Forwarding Address", {SP: .4, INT: .3, HA: .3}, "dmg", "Delivered", ["shock", "electrocute", "volt", "gale", "drown", "megawatt_missile", "updraft"], None, "It never strikes the same place twice, unless you leave this there."),
    ("Sun Cleric", D, "First Light, Bottled", {AP: .35, STR: .25, INT: .25, PC: .15}, "buff", "Up Already", ["sunflare", "justice", "dawnsear", "gavel_of_light", "flash"], "attack_power", "Open it before breakfast, and stand back."),
    ("Sun Cleric", T, "Sundial That Won't Budge", {STA: .5, INT: .2, DEF: .15, DOD: .15}, "guard", "High Noon", ["sunslam", "justicars_wrath", "radiant_flame", "gavel_of_light"], None, "It's been noon on it for ten thousand years."),
    ("Sun Cleric", H, "Somebody's Warm Windowsill", {HP: .55, SPI: .2, HA: .25}, "reset", "Good Morning", ["illumination", "shine", "radiant_cascade"], ["daybreak"], "A cat slept on it once, and it never quite got over that."),
    ("Templar", D, "The Sixty-First Page", {AP: .45, AGI: .25, HA: .15, PC: .15}, "reset", "Found One", ["righteous_lunge", "chastise", "condemn", "vindication", "sacred_swing"], ["righteous_upheaval", "blade_of_faith", "scarlet_hammer"], "It's the loophole."),
    ("Templar", T, "Knuckle-Worn Oathstone", {STA: .5, DOD: .2, PAR: .3}, "selfheal", "Still Sworn", ["holy_cleave", "vindication", "reckoning", "righteous_lunge"], None, "Everybody who ever swore on it is dead, and not one of them broke it."),
    ("Tideweaver", D, "Pebble from the Deepest Place", {SP: .5, SPI: .3, SC: .2}, "dmg", "All That Weight", ["saltlash", "blackwater_lance", "fathom_spike", "crosscurrent", "sleet_squall", "salt_spray", "undertow"], None, "It's far too heavy, and it's wet."),
    ("Tideweaver", T, "Leviathan's Milk Tooth", {STA: .5, SPI: .2, DOD: .3}, "guard", "Something Big Is Near", ["leviathans_grip", "brine_tremor", "rime_lash", "fathom_pressure"], None, "It's as long as your arm. The grown-up ones are longer than your boat."),
    ("Tideweaver", H, "Harbourmaster's Tide Table", {HP: .5, SPI: .2, INT: .2, MP: .1}, "splash", "Turn of the Tide", ["mending_current", "spring_rain", "high_water"], None, "It's accurate for a harbour that's under the sea now."),
    ("Tinker", D, "The Three Spare Screws", {AP: .45, AGI: .2, INT: .35}, "dmg", "So That's Where They Go", ["scrap_shot", "spanner_smash", "blasting_charge", "bomb_toss"], None, "It works fine without them, mostly."),
    ("Tinker", H, "Self-Winding Stethoscope", {HP: .5, INT: .35, HA: .15}, "reset", "Tick Tock", ["repair_shot", "emergency_heal", "zap"], ["my_greatest_invention", "med_pack"], "It listens to you, and then it gives you a look."),
    ("Venomancer", D, "The Unfinished Sentence", {AP: .4, AGI: .35, HI: .25}, "dmg", "About Mushrooms", ["serpents_fang", "venom_bolt", "wilt", "mycosis", "spore"], None, "Whatever the author ate, it's on the page."),
    ("Venomancer", T, "Shed Carapace Clasp", {STA: .45, AGI: .3, DEF: .25}, "guard", "A Size Too Big", ["hivebreak", "chitin_rush", "carapace_crash", "widowmaker"], None, "The spider that grew out of it is somewhere in the stacks."),
    ("Venomancer", H, "Antidote of Last Resort", {HP: .4, SPI: .35, SC: .25}, "mana", None, ["emerald_veil", "green_salve", "shadras_prayer", "shadras_balm"], None, "The instructions are one word long, and the word's 'quickly'."),
    ("Warlock", D, "The Inside Link of the Chain", {SP: .55, STA: .3, SH: .15}, "buff", "Let Me Out", ["shadow_bolt", "corruption", "immolate", "curse_of_agony", "searing_pain"], "spell_power", "It's been pulling since you picked it up."),
    ("Warrior", D, "Third Sword's Splinter", {AP: .4, STR: .2, PC: .25, HI: .15}, "reset", "Again", ["heroic_strike", "bloodthirst", "cleave", "rend", "execute"], ["mortal_strike", "whirlwind", "overpower"], "The book won, but it was close."),
    ("Warrior", T, "Dent from the Codex", {STA: .45, DEF: .25, "block_value": .15, STR: .15}, "guard", "By the Book", ["devastate", "shockwave", "thunder_clap", "concussion_blow"], None, "It's only the dent. The rest of the cover wouldn't come off."),
    ("Witch Doctor", D, "A Doll That Looks a Bit Like You", {AP: .35, AGI: .3, INT: .2, PC: .15}, "dmg", "Ouch", ["malefic_wrath", "hex_of_malice", "bad_juju", "hexing_strike", "hexfire"], None, "It's got your nose."),
    ("Witch Doctor", H, "Bottom of the Good Pot", {HP: .5, INT: .15, SPI: .25, SC: .1}, "splash", "Seconds, Anyone?", ["loas_brew", "revitalize", "potion_toss", "mojo_beam"], None, "All the flavour's down here."),
    ("Witch Hunter", D, "The Checklist, Completed", {AP: .45, AGI: .2, PC: .35}, "dmg", "She Weighs the Same", ["dawn_blade", "shadowblast", "shadow_brand", "torchlight", "smite_evil", "tormentor"], None, "Every box is ticked, and there's a drawing of a duck."),
    ("Witch Hunter", T, "Neighbour's Garden Gate-Latch", {STA: .5, PAR: .2, AGI: .3}, "guard", "Good Fences", ["guard_strike", "pommel_smash", "desecrate", "repulse"], None, "They'll want that back."),
    # ---- the second way of dealing damage, for the classes that have two (sheet CB4)
    ("Bloodmage", D2, "Cursed Thimble", {AP: .45, AGI: .25, HI: .15, PC: .15}, "buff", "Pricked", ["bloodfang_bite", "lunge", "aortic_assault", "crimson_maw"], "attack_power", "It's drawn blood from everybody who ever wore it, and that's rather the point of a thimble."),
    ("Cultist", D2, "Whetstone That Hums Along", {AP: .45, STR: .3, PC: .25}, "dmg", "Second Verse", ["blade_of_the_empire", "hammer_of_twilight", "entropic_strike"], None, "It knows the tune before you do."),
    ("Druid", D2, "Ball of Very Good Yarn", {AP: .4, AGI: .3, PC: .3}, "dmg", "Pounce", ["claw", "rake", "shred", "ferocious_bite"], None, "Ten thousand years old, and still impossible to leave alone."),
    ("Felsworn", D2, "Blindfold with Two Holes In", {AP: .45, AGI: .2, INT: .15, PC: .2}, "dmg", "Saw That", ["twin_slice", "sargeron_smite", "azzinoths_assault", "glaiving"], None, "Somebody had second thoughts about the whole arrangement."),
    ("Legionnaire", D2, "Cobble from a Cracked Road", {AP: .5, STR: .2, PC: .3}, "buff", "The Road Remembers", ["force_bolt", "faultline", "cinderfall", "chain_discharge"], "attack_power", "Hold it to your ear, and you can hear carts."),
    ("Primalist", D2, "Lynx's Favourite Stick", {AP: .45, STR: .25, INT: .15, HA: .15}, "reset", "Fetch", ["wildclaw", "rylaks_bite"], ["primal_shred", "raptor_talons", "wildaxe"], "It brought you this. You should be honoured."),
    ("Ranger", D2, "Highwayman's Polite Note", {AP: .45, AGI: .3, HA: .25}, "reset", "Your Money, Please", ["ravage", "wild_strike", "flank"], ["assault", "venom_blade", "vipers_bite"], "It says please twice, and it's signed with love."),
    ("Runemaster", D2, "Folding Rune-Razor", {SP: .45, INT: .35, HI: .2}, "dmg", "Close Shave", ["runeblade", "smolder", "prismatic_blade", "primordial_blast"], None, "It cuts paper, stone and conversations short."),
    ("Shaman", D2, "Thunderer's Left Glove", {AP: .45, AGI: .35, HA: .2}, "dmg", "Handshake", ["stormstrike", "lava_lash", "earth_shock"], None, "The right one's still out there somewhere, and the weather follows it about."),
    ("Starcaller", D2, "Warden's Loose Shadow", {AP: .45, STR: .25, HA: .3}, "reset", "Caught Up", ["starsunder", "celestial_strike", "lunar_lance"], ["umbral_blade", "wardens_blade", "astral_blade", "moonblade"], "It came unstitched, and it's been following people home."),
    ("Sun Cleric", D2, "Feather off a Falling Valkyr", {AP: .45, STR: .3, HA: .15, HI: .1}, "dmg", "From a Great Height", ["sunslam", "justice", "glorious_execution", "justicars_wrath"], None, "She wasn't falling, she says. She was arriving."),
    ("Tinker", D2, "Knuckle of the First Mechsuit", {AP: .45, AGI: .35, PC: .2}, "reset", "Wind-Up Punch", ["spanner_smash", "scrap_shot"], ["curb_stomp", "mechsuit_combustion", "mechsuit_laser_beam"], "The second mechsuit had better brakes."),
    ("Venomancer", D2, "Eight-Fingered Glove", {AP: .45, AGI: .3, HA: .15, HI: .1}, "buff", "All Eight", ["venom_fang", "nerubian_sting", "widowmaker", "hivebreak"], "attack_power", "It fits, if you don't think about it."),
    ("Mage", H, "Snow Globe of a Kinder Winter", {SP: .45, INT: .3, HA: .25}, "reset", "Shaken Gently", ["frostbolt", "ice_lance"], ["icy_penance"], "There's a tiny hospital in it, and the lights are on."),
    ("Shaman", T, "Pet Boulder on a String", {STA: .5, AGI: .25, DEF: .25}, "guard", "Good Boulder", ["earth_shock", "stormstrike", "frost_shock", "stone_summons"], None, "It doesn't come when it's called, and it doesn't leave when it's told to either."),
    ("Witch Hunter", D2, "Last Silver Bolt", {AP: .45, AGI: .3, HI: .25}, "reset", "Loaded Again", ["shadowblast", "tormentor", "torchlight", "dawn_blade"], ["witchblaster", "burrow_bolt", "collect_bounty"], "It's been the last one for about six hundred years."),
]

#: a job a class does with a tree that's named for another (Kyle: "mage gets healer option and shaman gets tank too")
OFF_ROLE = {("Mage", H): "Frost, as a Cryotherapist", ("Shaman", T): "Enhancement, as an Earthen Guardian"}
#: drawn on sheet CB4, not CB2 or CB3
LATER = {r[2] for r in ROWS if r[1] == D2} | {"Snow Globe of a Kinder Winter", "Pet Boulder on a String"}


def stand_in(icon, source):
    """The item's own picture, tools/slice_dire_maul_icons.py's from Kyle's sheets CB1 to CB3. Until a sheet is in, a
    warmed copy of a picture that suits it, so nothing is ever a blank box."""
    from PIL import Image, ImageEnhance
    out = ROOT / "assets/icons/gear" / f"{icon}.png"
    if out.exists():
        return
    src = next((p for d in ("gear", "abilities") for p in [ROOT / f"assets/icons/{d}/{source}.png"] if p.exists()),
               None) or next(iter(sorted((ROOT / "assets/icons").rglob(f"{source}.png"))), None)
    assert src, f"no picture called {source} for {icon}"
    im = Image.open(src).convert("RGBA").resize((96, 96), Image.LANCZOS)
    r, g, b, a = ImageEnhance.Color(im).enhance(0.75).split()
    Image.merge("RGBA", (r.point(lambda v: min(255, int(v * 1.12))), g, b.point(lambda v: int(v * 0.8)), a)).save(out)


def on_the_line(d):
    """Bring a piece to what its item level is worth (tools/curve_pass.py), keeping its own mix of stats."""
    import curve_pass as CP
    for _ in range(12):
        off = CP.target_for(d) / CP.budget_ratio(d)
        if 0.97 <= off <= 1.03:
            break
        for part in ("primary_stats", "secondary_stats"):
            d[part] = {k: max(3 if k == "mp5" else 5, round(v * off)) for k, v in d[part].items()}


#: what a trinket's own hit is made of, and whose power it grows with
SCHOOL = {("Cultist", D): ("shadow", "best"), ("Priest", D): ("shadow", "spell"), ("Starcaller", D): ("arcane", "best"),
          ("Stormbringer", D): ("nature", "spell"), ("Primalist", D): ("nature", "best"), ("Tideweaver", D): ("frost", "spell"),
          ("Tinker", D): ("fire", "best"), ("Venomancer", D): ("nature", "best"), ("Witch Doctor", D): ("shadow", "best"),
          ("Witch Hunter", D): ("holy", "best"), ("Runemaster", D2): ("arcane", "spell"), ("Bloodmage", D): ("shadow", "attack"),
          ("Knight of Xoroth", D): ("fire", "attack"), ("Paladin", D): ("holy", "attack"), ("Reaper", D): ("shadow", "attack"),
          ("Cultist", D2): ("shadow", "attack"), ("Felsworn", D2): ("fire", "attack"), ("Shaman", D2): ("nature", "attack"),
          ("Sun Cleric", D2): ("holy", "attack")}


def suits(cls, job, specs):
    """"Restoration", "Feral, as a bear", "Balance": who this option is for."""
    if cls == "Druid" and job == T:
        return "Feral, as a bear"
    if job in (D, D2) and cls in STYLES:
        return STYLES[cls][job == D2]
    if (cls, job) in OFF_ROLE:
        return OFF_ROLE[cls, job]
    got = [n for n, j in specs[cls] if j == job]
    return got[0] if len(got) == 1 else ", ".join(got[:-1]) + " and " + got[-1]


def words(ids, names):
    got = [names[i] for i in ids]
    return got[0] if len(got) == 1 else ", ".join(got[:-1]) + " and " + got[-1]


def main():
    import build_crafted_gear as C
    from build_faction_rewards import author_unique
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    names, cooldowns = {}, {}
    for cls in BOOKS:
        data = json.loads((ROOT / f"data/abilities/{cls.lower().replace(' ', '_')}.json").read_text(encoding="utf-8"))
        abilities = data.get("abilities", data)
        for a in (abilities if isinstance(abilities, list) else abilities.values()):
            if isinstance(a, dict) and a.get("ability_id"):
                names[a["ability_id"]] = a["name"]
                cooldowns[a["ability_id"]] = a.get("cooldown") or 0
    sg = json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8"))
    specs = {}
    for k, v in sg.items():
        if isinstance(v, dict) and v.get("class"):
            spec = k[len(v["class"].lower().replace(" ", "_")) + 1:].replace("_", " ").title()
            specs.setdefault(v["class"], []).append((spec, {"tank": T, "healer": H}.get(v.get("role"), D)))
    books, items, bad = {}, {}, []
    for cls, (title, icon, about) in BOOKS.items():
        key = cls.lower().replace(" ", "_")
        books[f"class_book_{key}"] = {
            "class": cls, "name": title, "icon_id": f"cb_book_{key}",
            "description": f"{about} It belongs in the Highborne library in the Capital Gardens, and Lorekeeper Lydros "
                           f"has something for a {cls} who helps him rebind it."}
        stand_in(f"cb_book_{key}", icon)
    for cls, job, name, line, kind, nm, on, extra, flavour in ROWS:
        key = cls.lower().replace(" ", "_")
        ids = [f"{key}_{a}" for a in on]
        missing = [a for a in ids if a not in names]
        if missing:
            bad.append(f"{name}: no such ability {missing}")
            continue
        iid = f"classbook_{key}_{job}"
        ident = f"cb_{iid}"
        lead = "spi_healer" if job == H else "str_physical" if STR in line or job == T else "agi_physical" if AGI in line else "int_caster"
        C.IDENTITIES[ident] = (line, lead)
        d, b = author_unique(iid, name, "trinket", "armor", "accessory", ident, ILVL, "epic", flavour, 0)
        bad += b
        d.pop("price", None)
        on_the_line(d)
        E.GROUPS["_"], E.SPELLS["_"] = ids, words(ids, names)
        e = {
            "buff": lambda: E.effect("relic_buff", ILVL, POWER, nm, ("_", extra)),
            "guard": lambda: E.effect("relic_buff", ILVL, POWER, nm, ("_", "armor")),
            "dmg": lambda: E.effect("relic_dmg", ILVL, POWER, nm, ("_",)),
            "mana": lambda: E.effect("relic_mana", ILVL, POWER, "mana", ("_",)),
            "splash": lambda: E.effect("relic_splash", ILVL, POWER, nm, ("_",)),
            "selfheal": lambda: E.effect("relic_heal_self", ILVL, POWER, nm, ("_",)),
            "reset": lambda: E.effect("relic_reset", ILVL, POWER, nm,
                                      ("_", [f"{key}_{a}" for a in extra], words([f"{key}_{a}" for a in extra], names))),
        }[kind]()
        if kind == "dmg" and (cls, job) in SCHOOL:
            school, power = SCHOOL[cls, job]
            e["proc"].update(school=school, power=power)
            e["proc"]["describe"] = e["proc"]["describe"].replace("extra damage", f"extra {school} damage")
        if kind == "reset":
            for a in extra:
                if cooldowns.get(f"{key}_{a}", 0) < 2:
                    bad.append(f"{name}: {a} has no cooldown to finish")
        d["icon_id"] = "gear_epic_cb_" + E.slug(name)
        stand_in(d["icon_id"], ids[0])
        d.update(e)
        d.update(bound=True, never_drops=True, class_book=cls, job=job, suits=suits(cls, job, specs))
        items[iid] = d
    pieces = {}
    for (pid, (name, pic, count, boss, about)), source in zip(PIECES.items(), PIECE_STAND_INS):
        pieces[pid] = {"name": name, "icon_id": PIECE_ICONS[pic], "count": count, "boss": boss, "description": about}
        stand_in(PIECE_ICONS[pic], source)
    jobs = {}
    for r in ROWS:
        jobs.setdefault(r[0], []).append(r[1])
    for v in sg.values():
        if isinstance(v, dict) and v.get("class"):
            job = {"tank": T, "healer": H}.get(v.get("role"), D)
            if job not in jobs.get(v["class"], []):
                bad.append(f"{v['class']} has a {job} spec and no {job} trinket")
    lines = {}
    for i in items.values():
        k = json.dumps([i["primary_stats"], i["secondary_stats"]], sort_keys=True)
        lines.setdefault(k, []).append(i["name"])
    bad += [f"the same stats: {v}" for v in lines.values() if len(v) > 1]
    if bad:
        print("\n".join(bad))
        return 1
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    city = set()

    def walk(o):
        if isinstance(o, dict):
            if str(o.get("name", "")).startswith("Dire Maul") and isinstance(o.get("creatures"), dict):
                city.update(o["creatures"])
            for v in o.values():
                walk(v)
    walk(enc)
    bosses = sorted(c for c in city if (cre.get(c) or {}).get("is_boss"))
    others = sorted(city - set(bosses))
    OUT.write_text(json.dumps({"_about": "Built by tools/build_class_books.py: edit that, not this.",
                               "books": books, "pieces": pieces, "items": items, "bosses": bosses,
                               "creatures": others}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(books)} class books, {len(items)} trinkets, {len(bosses)} bosses and {len(others)} others carry them")
    return 0


if __name__ == "__main__":
    sys.exit(main())
