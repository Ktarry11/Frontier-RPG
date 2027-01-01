"""The heroic-only bosses of the other thirty-nine dungeons (31 Dec 2026). Kyle: "All Dungeons need heroic boss and extra 2 + wing for mythic".

Read by tools/build_old_heroic_bosses.py, which writes their kits, loot, lore, spots and art, and by combat/encounters/heroic_only_2.py for what they do.
Plain animals, soldiers and ghosts that belong where they stand. Each asks for things its dungeon's other bosses don't, where there's anything left to ask.

  name: dict(dungeon, at, level, template, art=(sprite it's cut from, hue, saturation, brightness), school, basic, heavy, loot, lore)
  loot: "Name | slot | type or - | template", four of them
"""
S, A, I, H, AI, SI = "str_physical", "agi_physical", "int_caster", "spi_healer", "agi_int_hybrid", "str_int_hybrid"

BOSSES = {
    "Old Bellwether": dict(
        dungeon="The Hanging Deep", at=(169, 118), level=12, template="beast_large", art=("kw_white_ram", 0, .7, .82), school="physical",
        basic="Ram Horns", heavy="Flattening Charge",
        loot=["Bellwether's Horned Helm | head | mail | " + S, "Bellwether's Brass Bell | neck | - | " + H, "Thick Wool Robe | chest | cloth | " + I, "Sheepskin Boots | feet | leather | " + A],
        lore="Bellwether led every flock on Veyl, and when the island fell he was the only thing on it that was too stubborn to fall off. He's been alone up there for a month and "
             "he's forgotten that he used to like people. On a heroic run he's at the end of the east road. He backs up before he charges the one who's holding him, and then he "
             "runs down a whole row."),
    "Nettlefang": dict(
        dungeon="Widow's Lair", at=(107, 29), level=19, template="beast_large", art=("dw_widow", 176, 1.1, 1.05), school="nature",
        basic="Nettling Bite", heavy="Leg Stab",
        loot=["Nettlefang's Stinger | main_hand | dagger | " + A, "Spider-Hair Leggings | legs | leather | " + AI, "Webspun Healer's Gloves | hands | cloth | " + H, "Carapace Shield | off_hand | shield | " + S],
        lore="Nettlefang isn't one of the Matriarch's. She came in from the woods, ate a nursery's worth of hatchlings, and the brood have kept out of her way since. On a heroic run "
             "she's in the east of the nest. Her bite festers and passes from one of the party to the next, and she drops on whoever's holding her with all eight legs."),
    "Housekeeper Adeline Crake": dict(
        dungeon="The Meridian Athenaeum", at=(158, 125), level=22, template="undead_caster", art=("dw_spectral_servant", 110, .9, 1.0), school="fire",
        basic="Hot Teapot", heavy="Swinging Tray",
        loot=["Mrs. Crake's Apron | chest | cloth | " + H, "Silver Serving Tray | off_hand | shield | " + S, "Athenaeum Master Key | neck | - | " + I, "Feather Duster Wand | ranged | wand | " + I],
        lore="Adeline Crake kept house for the scholars of the Athenaeum, and nobody told her when they shut the doors. She's brought the tea round every afternoon for four hundred "
             "years. On a heroic run she's in the south-east pantry, and she doesn't care for strangers. She'll throw a whole urn of scalding tea if nobody stops her, and "
             "what she slips into the healer's cup is poison."),
    "Elder Corwin Blackpine": dict(
        dungeon="Shadowpine Altar", at=(137, 106), level=23, template="humanoid_caster", art=("cultist_robed_3", 120, .9, 1.0), school="shadow",
        basic="Blackpine Shadowbolt", heavy="Moonless Curse",
        loot=["Elder Corwin's Staff | two_hand | staff | " + I, "Shadowpine Elder's Hood | head | cloth | " + I, "Cult Warden's Chainmail | chest | mail | " + SI, "Blackpine Signet | ring | - | " + H],
        lore="Corwin Blackpine is the oldest of the Shadowpine Circle, and he's the only one left who says he knows what the curse was for. He won't tell you. On a heroic run he's in the "
             "east chapel. He drinks the life out of whoever's weakest, and when he wraps himself in moonlight, spells go straight back to whoever cast them."),
    "Old Sawtooth": dict(
        dungeon="Ambermill Tower", at=(116, 108), level=22, template="elemental_bruiser", art=("sc_saw_construct", 215, .9, 1.0), school="physical",
        basic="Lumber Saw", heavy="Log Splitter",
        loot=["Sawtooth's Spare Blade | main_hand | axe_1h | " + S, "Sawmill Worker's Gloves | hands | leather | " + A, "Ambermill Foreman's Belt | waist | mail | " + A, "Glowing Power Crystal | off_hand | tome | " + I],
        lore="Before the plague, Ambermill cut lumber, and the mages built Old Sawtooth to do it for them. Nobody ever switched it off. On a heroic run it's by the east stair of the "
             "ground floor, still looking for trees. It cuts straight down a row, and it saws a little deeper into the armor of whoever's holding it every time."),
    "Gorrum the Pit Ogre": dict(
        dungeon="Durnholde Keep", at=(132, 21), level=29, template="humanoid_warrior", art=("ogre_2", 0, 1.25, .85), school="physical",
        basic="Pit Club Swing", heavy="Two-Handed Smash",
        loot=["Gorrum's Tree Club | two_hand | mace_2h | " + S, "Pit Fighter's Harness | chest | leather | " + A, "Ogre-Sized Ring | ring | - | " + S, "Keep Physician's Robe | chest | cloth | " + H],
        lore="The Syndicate bought Gorrum for the fighting pit, and he won so often that nobody would bet against him. Now he sits in the north-east tower and eats. On a heroic run he's "
             "bored. He picks people up and shakes them, and when he jumps, the whole floor comes up, so the party had better be braced for it together."),
    "Gorefang": dict(
        dungeon="Grom's Rest", at=(231, 115), level=31, template="beast_large", art=("mar_grotto_felhound", 95, .8, .85), school="fire",
        basic="Fel-Hot Bite", heavy="Savage Maul",
        loot=["Gorefang's Collar | neck | - | " + A, "Felhound Hide Shoulders | shoulder | leather | " + A, "Scorched Plate Greaves | legs | plate | " + S, "Fel-Burned Scepter | main_hand | mace_1h | " + H],
        lore="Gorefang is the biggest hound the demons brought to the canyon, and its handlers keep it on the far side of the eastern hollow because it ate the last two of them. On a heroic run "
             "it's off the chain. It goes for the throat of whoever's holding it, and its spit keeps burning into the back row until somebody dispels it."),
    "Marrowjaw": dict(
        dungeon="Scarlet Monastery: Graveyard", at=(122, 58), level=32, template="undead_warrior", art=("pl_frenzied_ghoul", 60, .8, .9), school="physical",
        basic="Muddy Claws", heavy="Shinbone Bite",
        loot=["Tomb Yard Spade | two_hand | polearm | " + S, "Marrowjaw's Finger Bones | neck | - | " + I, "Burial Shroud Cloak | back | - | " + H, "Mud-Caked Boots | feet | mail | " + A],
        lore="The Crusade buries a lot of people, and Marrowjaw has never gone hungry. On a heroic run it's at the bottom of the tomb yard with its supper. It pulls someone down into an "
             "open grave and sits on the lid until the party hurts it enough to move, and the rot on its claws jumps from one of you to the next until it's cured."),
    "Old Barkback": dict(
        dungeon="The Eldest Sequoia", at=(70, 17), level=33, template="beast_large", art=("th_root_bear", 340, 1.1, .92), school="physical",
        basic="Sap-Sticky Paw", heavy="Falling Trunk",
        loot=["Barkback's Claw | main_hand | fist_weapon | " + A, "Mossy Bear Cloak | back | - | " + AI, "Sap-Hardened Breastplate | chest | plate | " + S, "Honeycomb Charm | neck | - | " + H],
        lore="Old Barkback has wintered in the Eldest for so long that the tree's started to grow on him. The Venture Co. woke him up with a drill. On a heroic run he's at the top of the "
             "trunk, and he's still cross about it. He squeezes someone until the party makes him let go, and his claws take more off the armor of whoever's holding him with every swipe."),
    "Brother Anselm, the Book-Burner": dict(
        dungeon="Scarlet Monastery: Library", at=(130, 22), level=36, template="humanoid_caster", art=("sc_inquisitor", 0, .95, .9), school="fire",
        basic="Lit Torch", heavy="Burning Sermon",
        loot=["Brother Anselm's Torch | main_hand | mace_1h | " + I, "Ash-Gray Habit | chest | cloth | " + H, "Banned Book of Fire | off_hand | tome | " + I, "Librarian's Chain Gloves | hands | mail | " + SI],
        lore="The Crusade keeps its library, and it also keeps Brother Anselm, who decides what shouldn't be in it. On a heroic run he's in the corner of the athenaeum with a cart of books and "
             "a torch. He sets the back row's robes smoldering, a little more each time until it's dispelled, and he condemns someone to burn a few moments later unless the curse is lifted."),
    "Marksman Jory Hart": dict(
        dungeon="Scarlet Monastery: Armory", at=(134, 54), level=39, template="humanoid_ranged", art=("sc_tp_sniper", 0, .9, .95), school="physical",
        basic="Hart's Crossbow Bolt", heavy="Armor-Piercing Bolt",
        loot=["Jory Hart's Crossbow | ranged | crossbow | " + A, "Marksman's Chain Hood | head | mail | " + A, "Range Officer's Belt | waist | plate | " + S, "Field Dressing Satchel | off_hand | tome | " + H],
        lore="Jory Hart teaches the Crusade's recruits to shoot, and he's never missed a target or learned one of their names. On a heroic run he's set up in the corner of the Hall of "
             "Champions. He puts a volley straight down a row, and he keeps one poisoned bolt for whoever's doing the healing."),
    "Kazumba": dict(
        dungeon="Gurbashi Arena", at=(76, 93), level=38, template="beast_large", art=("cw_menagerie_ape", 195, .55, .8), school="physical",
        basic="Ape Fist", heavy="Overhead Slam",
        loot=["Kazumba's Broken Chain | waist | mail | " + A, "Silverback Shoulders | shoulder | leather | " + A, "Arena Champion's Greatsword | two_hand | sword_2h | " + S, "Crowd Favorite's Mask | head | cloth | " + I],
        lore="The Gurbashi caught Kazumba in the hills above the arena, and it took eleven of them. He's the act they save for when the crowd's getting bored. On a heroic run his cage by the "
             "south vents is open. He pounds the sand so hard that everyone had better be braced, and he throws people into the seats and won't let them back until he's been hurt for it."),
    "Morley the Axe": dict(
        dungeon="The Raider's Hold", at=(59, 43), level=41, template="humanoid_warrior", art=("pirate_cutthroat_1", 0, .9, .9), school="physical",
        basic="Rail-Hopper's Axe", heavy="Mast-Chopper",
        loot=["Morley's Boarding Axe | main_hand | axe_1h | " + S, "Striped Sailor's Shirt | chest | leather | " + A, "Smuggled Silk Sash | waist | cloth | " + I, "Ship's Medicine Flask | neck | - | " + H],
        lore="Morley's the one who goes over the rail first when the raider lashes on, and he's the reason nobody who's been boarded argues for long. On a heroic run he's waiting amidships in "
             "the hold. He pitches someone down the bilge hatch until the party makes him open it, and the cuts he leaves go bad until somebody cures them."),
    "Foreman Zik Copperbolt": dict(
        dungeon="The Mother Vein", at=(82, 83), level=52, template="elemental_bruiser", art=("st_venture_shredder", 165, .8, 1.0), school="physical",
        basic="Shredder Claw", heavy="Full-Throttle Saw",
        loot=["Copperbolt's Drill Bit | main_hand | mace_1h | " + S, "Shredder Pilot's Goggles | head | leather | " + A, "Waterproof Mining Boots | feet | mail | " + A, "Brass Pressure Gauge | off_hand | tome | " + I],
        lore="When the water came up, everybody in the mine ran except Zik Copperbolt, who'd only just finished paying for his shredder. On a heroic run he's still in it, by the pumps, and he "
             "thinks you've come to take it back. He clamps someone in the claw until the party knocks it loose, and the shrapnel he throws works into the back row until it's dispelled."),
    "Headsman Dirk Crowe": dict(
        dungeon="The Galleon's Weather Deck", at=(115, 47), level=51, template="humanoid_warrior", art=("executioner_hooded", 200, .6, .9), school="physical",
        basic="Headsman's Axe", heavy="Falling Axe",
        loot=["Crowe's Execution Axe | two_hand | axe_2h | " + S, "Headsman's Hood | head | leather | " + A, "Prisoner's Silver Locket | neck | - | " + H, "Sea-Stained Grimoire | off_hand | tome | " + I],
        lore="The Bloodsail keep their own law on the galleon, and Dirk Crowe carries it out at the bow every Sunday. On a heroic run he's there on a weekday. He claps someone in irons that only "
             "magic will open, and when he swings that axe right round, the whole party had better be braced to share it."),
    "Hive-Champion Krizzik": dict(
        dungeon="The Royal Hive", at=(130, 52), level=56, template="beast_large", art=("fe_silithid_ravager", 250, 1.0, .95), school="physical",
        basic="Champion's Scythe", heavy="Double Scythe",
        loot=["Krizzik's Scythe Claw | two_hand | polearm | " + A, "Hive-Champion's Carapace | chest | plate | " + S, "Resin-Coated Wraps | wrist | cloth | " + H, "Silithid Wing Cloak | back | - | " + I],
        lore="A hive only needs one champion, and Krizzik got the job by eating the others. On a heroic run he's guarding the east tunnel. His acid jumps from one of the party to the next until "
             "it's cured, and he drags someone under the sand and keeps them there until he's been hurt enough to lose his grip."),
    "Chieftain Grumblepaw": dict(
        dungeon="The Rotroot Deeps", at=(193, 148), level=58, template="humanoid_warrior", art=("fw_deadwood_alpha", 330, .8, .95), school="nature",
        basic="Rotten Log", heavy="Uprooted Tree",
        loot=["Grumblepaw's Log | two_hand | mace_2h | " + S, "Timbermaw Chief's Mantle | shoulder | leather | " + AI, "Burial Hall Beads | neck | - | " + H, "Furbolg-Hide Leggings | legs | mail | " + A],
        lore="Grumblepaw was chief at Timbermaw Hold before Grothar was born, and his people buried him with his favorite log. The rot gave him both of them back. On a heroic run he's in the "
             "furthest hall. He takes a long windup with that log, so whoever's holding him should be ready, and his breath spreads a sickness that has to be cured."),
    "Overseer Garrick Rourke": dict(
        dungeon="The Gravity Foundry", at=(153, 117), level=57, template="humanoid_caster", art=("sb_yard_overseer", 20, .8, .9), school="nature",
        basic="Shock Prod", heavy="Foundry Arc",
        loot=["Rourke's Shock Prod | main_hand | mace_1h | " + I, "Overseer's Long Coat | chest | cloth | " + I, "Conscript's Broken Collar | neck | - | " + S, "Foundry Medic's Belt | waist | cloth | " + H],
        lore="Garrick Rourke counts the conscripts into the foundry in the morning and out again at night, and he's never once been bothered that the numbers don't match. On a heroic run he's on "
             "the floor by the east quench hall. He brings the lightning down off the gantry unless someone interrupts him, and his shock collars bite harder until they're dispelled."),
    "Fourfang": dict(
        dungeon="The Exclusion Zone", at=(172, 76), level=59, template="beast_large", art=("dw_three_age_wolf", 60, .8, .95), school="physical",
        basic="Two Mouths Biting", heavy="Four-Headed Bite",
        loot=["Fourfang's Canine | main_hand | dagger | " + A, "Patchwork Wolf Cloak | back | - | " + S, "Liquidator's Lead Apron | chest | plate | " + S, "Geiger Counter Charm | neck | - | " + I],
        lore="There were four wolves in the crater on the night it opened, and there's one now. All four heads get hungry at different times. On a heroic run Fourfang's in the ring east of the "
             "archive. Every time it bites it leaves the armor of whoever's holding it in worse shape, and it'll carry someone off in the fourth mouth until the party makes it drop them."),
    "Cavalier Rowan Thatcher": dict(
        dungeon="Hearthglen", at=(131, 104), level=60, template="humanoid_warrior", art=("sc_cavalier", 0, .9, .92), school="holy",
        basic="Cavalry Lance", heavy="Mounted Charge",
        loot=["Thatcher's Cavalry Lance | two_hand | polearm | " + S, "Scarlet Riding Boots | feet | mail | " + SI, "Cavalier's Half Cape | back | - | " + A, "Hearthglen Prayer Beads | neck | - | " + H],
        lore="Rowan Thatcher rides down anyone who makes it over Hearthglen's wall, and he keeps a count of them in chalk on the stable door. On a heroic run he's saddled up in the south-east "
             "corner of the town. He rides someone down and pins them there until the party unhorses him, and the light on his lance burns into the back row until it's dispelled."),
    "Scale-Captain Velkor": dict(
        dungeon="Mazthoril", at=(145, 73), level=60, template="humanoid_warrior", art=("az_blue_dragonspawn", 350, 1.1, 1.0), school="frost",
        basic="Ice Spear", heavy="Frozen Sweep",
        loot=["Velkor's Ice Spear | two_hand | polearm | " + A, "Blue Dragonscale Shield | off_hand | shield | " + S, "Frostwoven Mantle | shoulder | cloth | " + I, "Dragonspawn Scale Belt | waist | mail | " + SI],
        lore="Velkor commands the dragonspawn who walk the long gallery, and in three hundred years he's let one person past him, and she had a letter. On a heroic run he's at the east end of it. "
             "His spear leaves frostbite that gets worse until it's dispelled, and when he cases himself in ice, whoever keeps hitting him gets cut by it."),
    "Edda Moll, the Corpse-Stitcher": dict(
        dungeon="Stratholme: Service Entrance", at=(181, 75), level=60, template="undead_caster", art=("rl_old_stitchwife", 60, .8, .9), school="shadow",
        basic="Sewing Needle Jab", heavy="Scissor Snip",
        loot=["Edda Moll's Shears | main_hand | dagger | " + A, "Seamstress's Spectacles | head | cloth | " + I, "Carefully Mended Robe | chest | cloth | " + H, "Stitched Flesh Girdle | waist | plate | " + S],
        lore="Edda Moll was the best seamstress in Stratholme, and the Scourge saw no reason to waste her. She does the fine work on the abominations. On a heroic run she's in the cart yard with her "
             "sewing. She sews someone to the floor until the party puts her off her stitch, and there's poison on the needle she saves for the healer."),
    "Greytalon": dict(
        dungeon="The Barrow Dens", at=(191, 152), level=60, template="beast_fast", art=("cs_canopy_owl", 190, .35, 1.1), school="nature",
        basic="Mouser's Talons", heavy="Drops From the Rafters",
        loot=["Greytalon's Claw | main_hand | fist_weapon | " + A, "Silent Feather Cloak | back | - | " + AI, "Night Owl's Hood | head | leather | " + H, "Owl-Eye Ring | ring | - | " + I],
        lore="There's always been an owl in the Barrow Dens to keep the mice off the sleepers. Nobody's fed Greytalon since the sleepers got up, and he's moved on from mice. On a heroic run he's "
             "in the nook past the eastern beds. He goes for whoever's weakest, and the mites in his feathers jump from one of the party to the next until they're cured."),
    "Silverhorn": dict(
        dungeon="The Empty Glade", at=(192, 61), level=60, template="beast_large", art=("md_dreamt_stag", 150, .35, 1.15), school="arcane",
        basic="Silver Antlers", heavy="Moonlit Gore",
        loot=["Silverhorn's Antler Staff | two_hand | staff | " + H, "Moonhide Vest | chest | leather | " + AI, "Silver Hoof Pendant | neck | - | " + S, "Moonlit Chain Leggings | legs | mail | " + A],
        lore="Silverhorn is the only thing in the glade that isn't asleep or dreamed. He walked in through the stones one evening and liked how quiet it was. On a heroic run he's up in the "
             "north-east clearing and you've spoiled it. He looks at someone and they can't move until it's dispelled, and he heals himself off whoever's weakest."),
    "Szorath, the Palace Hydra": dict(
        dungeon="The Drowned Palace", at=(113, 129), level=60, template="beast_large", art=("fe_coast_hydra", 250, 1.0, .95), school="nature",
        basic="Nearest Head Bites", heavy="Three-Necked Lunge",
        loot=["Szorath's Third Fang | main_hand | dagger | " + A, "Hydra-Scale Breastplate | chest | plate | " + S, "Palace Healer's Circlet | head | cloth | " + H, "Drowned Court Spellblade | main_hand | sword_1h | " + I],
        lore="The old queen's household kept Szorath in the fountain court, and it outlived all of them. The naga feed it, from a long way back. On a heroic run it's by the east fountain. All three "
             "heads go for the same bit of armor, and the one in the middle spits venom at the healer."),
    "Cindermaul": dict(
        dungeon="Darkwhisper Gorge", at=(148, 59), level=60, template="elemental_bruiser", art=("taf_pit_infernal", 285, 1.1, 1.0), school="fire",
        basic="Cindermaul's Fist", heavy="Meteor Slam",
        loot=["Cindermaul's Burning Core | off_hand | tome | " + I, "Infernal Stone Gauntlets | hands | plate | " + S, "Smoldering Shoulderguards | shoulder | mail | " + SI, "Fel-Cinder Band | ring | - | " + A],
        lore="Cindermaul was the first thing that came through when the seal broke, and it landed so hard that there's still a crater. On a heroic run it's sitting in it, at the east end of the gorge. "
             "It brands someone and the brand goes off a few moments later unless it's dispelled, and while its armor's molten, hitting it only burns you."),
    "Sky-Captain Oriel Dane": dict(
        dungeon="The Ascendant Spire", at=(160, 102), level=60, template="humanoid_warrior", art=("ae_lancer_mounted", 190, .8, .95), school="nature",
        basic="Sky Lance", heavy="Low Pass",
        loot=["Oriel Dane's Sky Lance | two_hand | polearm | " + S, "Sky-Captain's Flight Coat | chest | mail | " + A, "Windproof Riding Gloves | hands | leather | " + A, "Ascendancy Medal of Mercy | neck | - | " + H],
        lore="Oriel Dane leads the lancers that hunt the free skiffs. She's brought down nineteen of them, and she's had the number stitched on her saddle. On a heroic run she's in the east gallery "
             "and there's room in there to fly. She snatches someone off the floor until the party brings her down, and the shock off her lance slows the healer until it's dispelled."),
    "Old Scaldback": dict(
        dungeon="The Black Chimneys", at=(182, 38), level=60, template="beast_large", art=("wt_reef_crab", 335, 1.1, .85), school="fire",
        basic="Boiling Pincer", heavy="Shell Crash",
        loot=["Scaldback's Pincer | main_hand | fist_weapon | " + S, "Vent-Baked Shell | off_hand | shield | " + S, "Steam-Softened Boots | feet | leather | " + AI, "Deepcaller's Diving Hood | head | cloth | " + I],
        lore="Old Scaldback has sat against the hottest chimney in the field for so long that his shell's gone red. The expedition's notes say he was asleep, and that's the last note. On a heroic run "
             "he's awake, by the eastern vent. He holds someone in a pincer until the party makes him drop them, and he traps people in boiling bubbles that only magic will burst."),
    "Razorfin": dict(
        dungeon="The Coral Throne", at=(164, 171), level=60, template="beast_fast", art=("coral_reef_shark", 130, .9, .9), school="physical",
        basic="Ripping Teeth", heavy="Breaching Bite",
        loot=["Razorfin's Jawbone | main_hand | sword_1h | " + A, "Red Sharkskin Leggings | legs | leather | " + A, "Queen's Coral Crown | head | cloth | " + H, "Shark-Tooth Gauntlets | hands | plate | " + S],
        lore="Queen Sythara raised Razorfin from a pup, and prisoners who've disappointed her are sent to the pen by the gate to feed him. On a heroic run nobody's shut the pen. He swims off with "
             "someone and won't let go until he's hurt, and when he smells blood he's so quick that the one he's after loses their turn unless they're braced."),
    "Widow Mercy Coffin": dict(
        dungeon="The Drowned Fleet", at=(139, 123), level=60, template="undead_caster", art=("scholo_ghost_servant", 325, .8, .95), school="frost",
        basic="Reef-Cold Hands", heavy="Widow's Wail",
        loot=["Mercy Coffin's Wedding Ring | ring | - | " + H, "Widow's Black Shawl | back | - | " + I, "Whaler's Oilskin Coat | chest | leather | " + A, "Nantucket Harpoon | two_hand | polearm | " + S],
        lore="Mercy Coffin's husband went out of Nantucket on a whaler, and when it was two years late she took passage on another to find him. Her ship's here on the reef, and so's his. On a heroic run "
             "she's going through the crew in the eastern hull, looking at faces. She takes hold of someone and it needs a dispel to get loose, and she pulls others below deck until the party stops her."),
    "Gulpjaw": dict(
        dungeon="The Drowned Lantern", at=(181, 130), level=60, template="beast_large", art=("lev_abyssal_angler", 175, .9, 1.0), school="physical",
        basic="Trench Teeth", heavy="Wide-Open Jaws",
        loot=["Gulpjaw's Lure Lantern | off_hand | tome | " + I, "Gulpjaw's Tooth | main_hand | dagger | " + A, "Deep-Trench Pauldrons | shoulder | plate | " + S, "Lamplit Healer's Sash | waist | cloth | " + H],
        lore="When the lights in the sealed city went wrong, something outside mistook them for its own kind and squeezed in through a drain. It's grown since. On a heroic run Gulpjaw's in the eastern "
             "ring. Anyone who looks at its light can't look away until it's dispelled, and it gulps people down whole and keeps them until it's hurt enough to cough."),
    "Watch-Captain Ithrienne": dict(
        dungeon="The Drowned Moon", at=(207, 101), level=60, template="undead_warrior", art=("taf_moon_sentinel", 325, .8, 1.0), school="arcane",
        basic="Ghostly Glaive", heavy="Moonsteel Cleave",
        loot=["Ithrienne's Moonsteel Glaive | two_hand | polearm | " + A, "Watch-Captain's Breastplate | chest | mail | " + SI, "Drowned Watchfire Pendant | neck | - | " + I, "Lakebed Healing Wraps | wrist | cloth | " + H],
        lore="Ithrienne had the watch on the night they shut the doors down here, and she was on the wrong side of them. She stayed at her post, because it was her post. On a heroic run she's at the "
             "end of the eastern passage and she still wants the password. She binds someone in moonlight until it's dispelled, and she sends her glaive down a whole row."),
    "Count Valere, the Duelist": dict(
        dungeon="The Festival House", at=(151, 100), level=60, template="humanoid_rogue", art=("cv_courtier", 250, .9, .9), school="physical",
        basic="Dress Sword Cut", heavy="Practiced Lunge",
        loot=["Count Valere's Dress Sword | main_hand | sword_1h | " + A, "Duelist's Kid Gloves | hands | leather | " + A, "Festival Silk Breeches | legs | cloth | " + I, "Borrowed House Signet | ring | - | " + S],
        lore="Count Valere has fought eleven duels at other people's parties, and he's started every one of them himself. On a heroic run he's in the gallery by the card room, looking for a twelfth. He "
             "salutes whoever's holding him before he lunges, so they've a moment to brace, and he cuts down a whole row when he's showing off."),
    "Warlord Jhorak": dict(
        dungeon="The Hollow Below: The Ancient Burial Grounds", at=(125, 43), level=60, template="undead_warrior", art=("un_centaur", 300, .7, 1.0), school="frost",
        basic="Skull-Topped Staff", heavy="Trampling Hooves",
        loot=["Jhorak's Skull Staff | two_hand | staff | " + I, "Centaur Warlord's Harness | chest | mail | " + A, "Barrow-Cold Gauntlets | hands | plate | " + S, "Bone Kodo Pipe | neck | - | " + H],
        lore="Jhorak led the centaur who dug these barrows, and he had the biggest one dug for himself. It took the clans four days to agree that he was really dead, and they were wrong. On a heroic run he's "
             "in the north-east gallery. His cold grips someone until it's dispelled, and there's a fever in the barrow dust that spreads through the party until it's cured."),
    "Old Nipper": dict(
        dungeon="The Hour That Stuck", at=(128, 139), level=60, template="beast_large", art=("fe_makrura", 200, 1.0, 1.0), school="physical",
        basic="Smaller Claw", heavy="Cracking Claw",
        loot=["Old Nipper's Left Claw | main_hand | fist_weapon | " + A, "Lobster-Shell Helm | head | plate | " + S, "Lighthouse Keeper's Sweater | chest | cloth | " + H, "Salted Rope Belt | waist | mail | " + SI],
        lore="The keeper caught a lobster for supper, and then it was the same supper every night, and the lobster's had a long time to think about that. On a heroic run Old Nipper's down the cellar steps, "
             "and he's a good deal bigger than the pot. He holds someone in his claw until the party makes him drop them, and he cracks the armor of whoever's in front of him."),
    "The Clay Bull": dict(
        dungeon="The Makers' Yard", at=(191, 82), level=60, template="elemental_bruiser", art=("tw_field_bull", 350, 1.1, .8), school="physical",
        basic="Clay Horns", heavy="Head-Down Charge",
        loot=["Clay Bull's Horn | main_hand | dagger | " + I, "Kiln-Fired Breastplate | chest | plate | " + S, "Potter's Leather Gloves | hands | leather | " + A, "Glazed Clay Bead | neck | - | " + H],
        lore="Somebody in the yard spent a long time on the bull, and you can still see the thumbprints on his shoulders. They never got round to making a field for him. On a heroic run he's on the path to "
             "the east bench. He paws the ground before he goes for whoever's holding him, and he knocks people into the wet clay, where they're stuck until they've been healed out."),
    "Coach Brakk": dict(
        dungeon="The Ninth Generation", at=(197, 119), level=60, template="demon_caster", art=("demon_brute_2", 260, .9, .95), school="fire",
        basic="Coach's Backhand", heavy="Full-Body Tackle",
        loot=["Coach Brakk's Whistle | neck | - | " + A, "School Team Jersey | chest | leather | " + A, "Gym Hall Weight | main_hand | mace_1h | " + S, "Nurse's Office Gloves | hands | cloth | " + H],
        lore="Coach Brakk has the ninth class twice a week, and he doesn't think they're trying. On a heroic run he's in the equipment store on the east side, and he says you can do it in your "
             "underclothes if you've forgotten your kit. He runs straight over a whole row, and the burns off his hands spread through the party until they're dispelled."),
    "Butcher Gorza": dict(
        dungeon="The Old Drag", at=(183, 143), level=60, template="undead_warrior", art=("orc_deserter", 100, .6, .95), school="physical",
        basic="Gorza's Cleaver Chop", heavy="Chopping Block",
        loot=["Gorza's Meat Cleaver | main_hand | axe_1h | " + S, "Blood-Stained Apron | chest | leather | " + A, "Smokehouse Mittens | hands | cloth | " + I, "Butcher's Hook Earring | neck | - | " + H],
        lore="Gorza had the best meat on the Drag, and his shop was full on the day the river came through. He's kept it open. On a heroic run he's in the cold room off the eastern stalls and there's been "
             "nothing on the hooks for years. He tenderizes the armor of whoever's holding him, and the spoiled meat he throws makes the whole party sick, one after another, until it's cured."),
    "Brakkar the Sea Giant": dict(
        dungeon="The Tide-Spire", at=(159, 73), level=60, template="elemental_bruiser", art=("fe_sea_giant", 170, .9, .95), school="physical",
        basic="Barnacle Knuckles", heavy="Thrown Boulder",
        loot=["Brakkar's Anchor | two_hand | mace_2h | " + S, "Sea Giant's Toe Ring | ring | - | " + A, "Kelp-Lined Mantle | shoulder | cloth | " + H, "Giant-Hide Chain Vest | chest | mail | " + A],
        lore="Brakkar rents himself out to the naga to lift things, and Lady Iskarra pays him in whales. On a heroic run he's on his break, in the ring by the south-east hall. He picks someone up and holds "
             "them over his head until the party hurts him enough to put them down, and he takes a good long swing at whoever's in front of him, so they'd better be braced."),
}
