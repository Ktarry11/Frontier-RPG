"""
Profession quests: the trainers' own small jobs, one per trade at four points on the road (text only;
tools/build_profession_quests.py checks and writes them).

Kyle, 2 Dec 2026: "sure keep going with recipies and maybe profession quests for more". Each quest is a trainer asking
for something made at their bench for somebody in their town, and each one pays in a pattern you can't learn from any
trainer (the builder picks a world pattern of the trade a little above the test). Offered to anyone with the trade at
the test's skill and the band's level, specialised or not. Trainers who already give quests give at most one more.
Natives call transplants newcomers. Voice: contractions, no dashes, no one- or two-word sentences.

Each entry: (quest id, giver, trade, level, (recipe id, count, label), title, description, accept, turn-in)
"""

QUESTS = [
    # ================================================================================================== ALCHEMY
    ("pq_alchemy_1", "pt_crossroads_herbs", "alchemy", 12, ("alch_healing_standard", 4, "Healing Potion"),
     "Potions for the Caravan Guards",
     "Apothecary Vashka supplies the guards who ride with the Crossroads caravans, and the last run came back with "
     "empty belts. Quillboar along the Gold Road have taken to ambushing the wagons at dusk. The guards drank every "
     "potion they had, and two of them still came home on stretchers. Vashka can't brew fast enough on her own. Make "
     "her a batch of Healing Potions at your own still and bring them to her before the next caravan leaves.",
     "Red and clear, that's what I want. If it's cloudy, you've boiled the peacebloom too long, so pour it out.",
     "Clear as a mountain stream. The caravan leaves at dawn, and every guard on it will have one of yours on their "
     "belt. Take this pattern, it's one the trainers don't teach."),
    ("pq_alchemy_2", "pt_splintertree_herbs", "alchemy", 20,
     ("alch_x16r_healing_potion_x16_22", 4, "Potent Healing Potion"),
     "The Splintertree Wounded",
     "The war for Ashenvale's timber doesn't stop for the injured, and Splintertree Post is full of them. Apothecary "
     "Garrek has run through every potion in the outpost and half of the herbs in the forest around it. The night "
     "elves fight at night, and the wounded come in before dawn with arrows in places that don't bear thinking "
     "about. Garrek needs Potent Healing Potions, strong enough to keep a grunt standing until the shaman reach "
     "them. Brew a batch and bring it to her at the post.",
     "Hurry, but don't rush the still. A potion that's rushed is a potion that doesn't work when it matters.",
     "Strong enough to wake the dead, and I've seen that tried. These will be gone by tomorrow night. I'll give you "
     "something worth more than coin for them."),
    ("pq_alchemy_3", "pt_freewind_herbs", "alchemy", 28, ("alch_x16r_vigor_35", 3, "Strong Draught of Vigor"),
     "Hands on the Lift Ropes",
     "Every crate, kodo and visitor that reaches Freewind Post comes up the lift ropes, hauled by hand. Apothecary "
     "Greyhoof says the haulers are wearing out faster than the ropes are. A Strong Draught of Vigor lets a hauler "
     "work a long shift without their back giving out by sundown. A newcomer once told her that on their world, "
     "machines do all the lifting and nobody hauls anything. She thought that sounded lonely. Brew the draughts and "
     "bring them to her at the post.",
     "The haulers drink it cold, so let it cool before you cork it. Hot vigor makes a tauren sneeze, and that's not pretty.",
     "Cool and corked. The haulers will drink these tonight and argue about whose turn it'll be tomorrow. That's how "
     "I know it's working."),
    ("pq_alchemy_4", "pt_gs_herbs", "alchemy", 42, ("alch_x16r_grace_45", 3, "Greater Tonic of Grace"),
     "A Tonic for the Climbers",
     "The Great Settlement's climbers go up and down the World Tree's trunk every day, and Brewer Ya'tali says a "
     "slip at that height is the last slip anybody makes. A Greater Tonic of Grace steadies the hands and the feet "
     "for an hour. She brews it for the climbers' crew, and the crew has doubled since the boughs opened up. Make "
     "her a batch at your own still. She'll pay in a recipe that grows nowhere else but in her head.",
     "Steady hands make steady tonic. If yours shake, drink one of mine first and try again, it won't hurt.",
     "Steady as the trunk itself. The climbers will thank you, mostly by not falling. Here's that recipe, and keep "
     "it to yourself."),
    # ============================================================================================ BLACKSMITHING
    ("pq_blacksmithing_1", "pt_ratchet_forge", "blacksmithing", 12,
     ("bs_copper_chain_leggings", 1, "Copper Chain Leggings"),
     "Legs for the Dock Bruisers",
     "Forge Fizzbolt keeps the Ratchet dock bruisers in armour, and the bruisers keep Ratchet's cargo from walking "
     "off on its own. One of them caught a pirate's cutlass across the knee last week. He's fine, she says, but his "
     "leggings aren't, and the Venture Co. agents on the docks have noticed he's limping. She wants a set of Copper "
     "Chain Leggings made by somebody who isn't her, so she can see how the next generation does it. Forge them and "
     "bring them to her.",
     "Make the knee joint loose. Bruisers kick people, and a stiff knee's no good for kicking.",
     "Loose at the knee, tight at the hip. He'll be back on the docks tomorrow, kicking pirates into the harbour. "
     "Here's a pattern the trainer's book doesn't have."),
    ("pq_blacksmithing_2", "pt_astranaar_forge", "blacksmithing", 20,
     ("bs_bronze_plate_boots", 1, "Bronze Plate Boots"),
     "Boots for the Sentinel Roads",
     "The Sentinels of Astranaar walk the roads of Ashenvale day and night, and Forge Ilyenna says the roads have "
     "been walking them back. Their boots are wearing through faster than she can forge them, because the war keeps "
     "them moving. She wants a pair of Bronze Plate Boots from your anvil to give to the next Sentinel who comes in "
     "barefoot. A good boot is the quietest thing a smith can make, she says. Nobody notices it until it fails.",
     "Line them well. A Sentinel who can't feel her feet can't hear what's walking behind her.",
     "Well lined and sound. The next Sentinel who comes in limping gets these, and she'll never know your name. "
     "Take this pattern for your trouble."),
    ("pq_blacksmithing_3", "pt_hammerfall_forge", "blacksmithing", 28, ("bs_iron_shield", 1, "Iron Tower Shield"),
     "A Shield for the Wall",
     "Hammerfall's wall faces the Arathi Highlands and everything in them, and Forge Grokk says the grunts on top of "
     "it go through shields faster than bread. The ogres throw boulders, and the boulders win. He wants an Iron "
     "Tower Shield from your anvil, tall enough to hide a grunt and strong enough to stop a rock. A shield's the "
     "simplest piece a smith makes, he says, and that's why a bad one is unforgivable. Forge it and bring it to "
     "him at the post.",
     "Make it heavy at the bottom. A shield that tips over in the wind's no use to anybody.",
     "Heavy where it should be. It'll be on the wall before nightfall, and some ogre's going to break his rock on "
     "it. Here, this pattern's yours."),
    ("pq_blacksmithing_4", "pt_gs_forge", "blacksmithing", 42,
     ("bs300_deepearth_shoulder", 1, "Deepearth Spaulders"),
     "Spaulders From the Stones",
     "Forgehand Bok'ra works ore that comes up from the stones caught in the World Tree's boughs, and he says it's "
     "the strangest metal he's ever hammered. The Great Settlement's shaman want armour that holds both steel and "
     "spirit. He wants a set of Deepearth Spaulders made at your own anvil, to see whether a stranger's hands can "
     "do what his do. If they can, he says, he'll stop being the only smith in the canopy who knows how.",
     "Deepearth's a heavy metal to work. Heat it longer than you think, then longer than that.",
     "Heated right through, and the runes took. Now there's two of us, and I can take a day off. Take this pattern "
     "and don't tell the trainers where you got it."),
    # =========================================================================================== JEWELCRAFTING
    ("pq_jewelcrafting_1", "pt_taurajo_forge", "jewelcrafting", 12,
     ("jc_neck_copper_spi_healer", 1, "Azurite Locket"),
     "A Locket for the Healer",
     "Camp Taurajo's healer has worn the same cracked locket for twenty years, and Forge Baine has decided it's "
     "time for a new one. The healer won't hear of it, she says, so it has to be a gift and it has to be good. An "
     "Azurite Locket carries a little of the wearer's spirit back to them when they're worn out, and the healer is "
     "always worn out. Make one at your own bench and bring it to Baine. She'll find a way to make the healer take "
     "it.",
     "Set the stone deep. Healers bend over the wounded all day, and a loose stone's soon lost in the bandages.",
     "Deep and secure. The healer will pretend to be annoyed and wear it every day. Here's a design I've been "
     "saving for somebody who'd use it."),
    ("pq_jewelcrafting_2", "pt_zoram_forge", "jewelcrafting", 20, ("jc_jade_owl", 1, "Jade Owl"),
     "The Jade Owl",
     "Zoram Strand's night elves keep an old custom: a jade owl over the door of anyone who's lost family to the "
     "sea. Forge Maiev says there have been too many lately, with the naga raiding the coast. She can't cut owls "
     "fast enough to keep up with the grief. Make her a Jade Owl at your own bench. It'll go over the door of a "
     "family who lost a daughter last week, and Maiev wants it to be beautiful.",
     "Take care with the face. A grieving family looks at it every time they're walking through their door.",
     "The eyes are kind. That's the hardest part to cut, and you managed it. Thank you, and take this design. It's "
     "one of mine."),
    ("pq_jewelcrafting_3", "pt_freewind_forge", "jewelcrafting", 28, ("jc_ring_gold_agi_physical", 1, "Carnelian Band"),
     "A Ring for the Wind Rider",
     "One of Freewind Post's wind riders is getting married, and Forge Kaga has been asked to make the ring. He "
     "says he's a smith first and a jeweller second, and he'd rather the ring came from somebody who's the other "
     "way round. A Carnelian Band is a rider's ring, light enough not to slip off at speed. A newcomer once told "
     "Kaga that on their world, people married with plain gold rings and nothing else. He thought that was a waste "
     "of good stones. Make the band and bring it to him.",
     "Make it snug. Wind riders lose things over the Needles, and they don't get them back.",
     "Snug and bright. The rider will wear it in the sky for the rest of their life. Here's a design for you, and "
     "come to the wedding if you're around."),
    ("pq_jewelcrafting_4", "pt_au_gems", "jewelcrafting", 42, ("jc_cut_royal_amethyst", 2, "Royal Amethyst"),
     "Crystal That Moves",
     "Everything in Aurelion that moves, moves on crystal, and Crystalwright Amma Fesk says the city's lifts are "
     "running short of cut amethyst. The Aetherians cut their own, but the cutters can't keep up with how fast the "
     "city's growing. She wants a pair of Royal Amethysts from your own wheel. If they're good enough, they'll go "
     "into a lift that carries people between the terraces. If they aren't, she'll tell you exactly why.",
     "Cut them to the same depth. A lift with mismatched crystals goes up crooked, and it doesn't come down kindly.",
     "They're matched perfectly. They'll be lifting people by tomorrow, and nobody will ever know a stranger cut them. Take "
     "this design, it's the city's own."),
    # ========================================================================================== LEATHERWORKING
    ("pq_leatherworking_1", "pt_crossroads_hide", "leatherworking", 12,
     ("lw_light_leather_vest", 1, "Light Leather Vest"),
     "A Vest for the Scout",
     "The Crossroads sends scouts out into the Barrens every morning, and Tanner Rokan dresses them. A young scout "
     "came back yesterday with her vest torn half off by a raptor. She's not hurt, Rokan says, but she's going back "
     "out tomorrow, and she needs leather between her and the next set of claws. Make a Light Leather Vest at your "
     "own bench and bring it to Rokan. It'll be on the scout's back by dawn.",
     "Stitch the seams double under the arms. Raptors go for the sides, and they don't miss often.",
     "Double under the arms, good. She'll come back in this, and that's all I ask of a vest. Here's a pattern the "
     "trainers don't have."),
    ("pq_leatherworking_2", "pt_splintertree_hide", "leatherworking", 20,
     ("lw_medium_leather_helm", 1, "Medium Leather Helm"),
     "Heads Under the Canopy",
     "Ashenvale's canopy drops things on Splintertree's grunts, branches and pinecones and the odd night elf arrow. "
     "Tanner Skarn says she's tired of patching scalps. A Medium Leather Helm won't stop a sword, but it'll stop "
     "the rest. She wants one made at your own bench, so she can see if you're worth trading patterns with. Bring it "
     "to her at the post.",
     "Line it with something soft. The grunts complain enough without a helm that's rubbing them raw.",
     "Lined and snug. Some grunt is going to grumble about it for a week and wear it for a year. That's a good "
     "trade, so here's a pattern for you."),
    ("pq_leatherworking_3", "pt_hammerfall_hide", "leatherworking", 28, ("p300_le_heavy_chest", 1, "Heavy Vest"),
     "Leather for the Raptor Riders",
     "Hammerfall's raptor riders range out into the Arathi Highlands to warn the wall when the ogres move. Tanner "
     "Rokan says the riders want leather, not plate, because plate tires a raptor in an hour. She needs a Heavy Vest "
     "made at your own bench, heavy enough to turn an ogre's club and light enough that a raptor doesn't notice. A "
     "newcomer on the wall once called it body armour and asked where the ceramic plates went. Rokan still doesn't "
     "know what that means.",
     "Heavy but not stiff. A rider has to twist in the saddle, and the vest's got to twist with them.",
     "It twists, and it'll turn a club. The riders will fight over who gets it. Take this pattern before I change "
     "my mind about giving it away."),
    ("pq_leatherworking_4", "pt_gs_hide", "leatherworking", 42, ("p300_le_pristine_wrist", 1, "Pristine Bracers"),
     "Bracers for the Bough Rangers",
     "Hidewright Sen'jo works python skin, ape hide and the odd spider's carapace, and he says the Great "
     "Settlement's rangers want something that isn't any of those. They want Pristine Bracers, leather so fine it "
     "doesn't creak when they're climbing past something asleep. Make a pair at your own bench. He'll judge them by "
     "putting them on and climbing past a sleeping silverback.",
     "Don't oil them too much. Oiled leather slips on bark, and that's a long fall.",
     "Not a creak, and the silverback never woke. You're better than I hoped. Take this pattern, it's from my own book."),
    # ================================================================================================ TAILORING
    ("pq_tailoring_1", "pt_ratchet_hide", "tailoring", 12, ("tail_wool_cloak", 2, "Wool Cloak"),
     "Cloaks for the Night Watch",
     "Ratchet's harbour watch stands out on the piers all night, and the wind off the sea cuts right through them. "
     "Tanner Snicker has promised them new cloaks, and he's promised them faster than he can sew. He needs a pair of "
     "Wool Cloaks from your own needle. They don't have to be pretty, he says, but they have to be warm and they "
     "have to be cheap, and he's already decided you're doing it at cost.",
     "Make the hoods deep. The rain on these piers comes in sideways, and it doesn't stop.",
     "Deep hoods and good wool. The watch will be warm tonight, and I'll take the credit. Here's a pattern so you "
     "don't feel cheated."),
    ("pq_tailoring_2", "pt_astranaar_hide", "tailoring", 20, ("p300_bolt_netherweave", 3, "Bolt of Netherweave"),
     "Cloth for the Moonwell Robes",
     "Astranaar's priestesses wear robes woven from netherweave, and Tanner Valen sews them. He's run out of cloth, "
     "and the priestesses are starting to look ragged at the moonwell. A tailor's first duty is the cloth, he says, "
     "and anybody who skips it never makes anything worth wearing. Weave some Bolts of Netherweave at your own loom "
     "and bring them to him.",
     "Weave it tight. The priestesses kneel at the well for hours, and loose cloth's through at the knee in a month.",
     "Tight and even. The priestesses will have new robes by the next new moon. Take this pattern, they'd want you "
     "to have something for it."),
    ("pq_tailoring_3", "pt_freewind_hide", "tailoring", 28, ("p300_ta_frostweave_hands", 1, "Frostweave Gloves"),
     "Gloves for the Lift Rope",
     "The haulers on Freewind Post's lift ropes go through gloves faster than anything else, and Tanner Moonfeather "
     "says leather won't do. Leather blisters in the heat, and the haulers' hands are raw. She wants a pair of "
     "Frostweave Gloves, which stay cool even with the sun on the mesas. Make them at your own needle and bring "
     "them to her. If they last a week on the ropes, she'll order a dozen.",
     "Reinforce the palms. A rope eats cloth faster than a moth, and it's far less polite about it.",
     "Cool to the touch and strong at the palm. If these last the week, you'll be sewing for me all summer. Here's "
     "a pattern to start you off."),
    ("pq_tailoring_4", "pt_gs_cloth", "tailoring", 42, ("p300_ta_starweave_hands", 1, "Starweave Gloves"),
     "Starweave for the Canopy",
     "Weaver Mazala says the silk of the Silkwood takes an enchantment better than any cloth she's ever worked, and "
     "the Great Settlement's casters want gloves of it. Starweave Gloves let a caster's hands move freely while the "
     "power runs through them. She wants a pair sewn at your own needle, so she can see how a stranger works her "
     "pattern. A newcomer who passed through said the gloves looked like something from a film. She didn't ask "
     "what a film was, and he didn't explain.",
     "Sew the fingertips thin. A caster has to feel the spell leave their hand, or they'll fumble it.",
     "Thin at the tips and strong at the wrist. A caster will cry when they put these on. Here's a pattern of mine "
     "for you."),
    # ================================================================================================== COOKING
    ("pq_cooking_1", "pt_taurajo_hide", "cooking", 12, ("cook_x16_stew_12", 4, "Roadside Brawler's Stew"),
     "Stew for the Braves",
     "Camp Taurajo's braves come off watch hungry enough to eat a kodo whole, and Tanner Ahnu has been cooking for "
     "them since the cook left. He's a tanner, not a cook, and the braves have started saying so out loud. He wants a "
     "pot of Roadside Brawler's Stew made at a proper fire by somebody who knows what they're doing. Make the stew "
     "and bring it to him before the next watch changes.",
     "Plenty of salt. A brave who's been standing in the wind all night wants to taste something.",
     "That smells like home. The braves will stop complaining for at least a day. Here's a recipe that isn't in "
     "anybody's book but mine."),
    ("pq_cooking_2", "pt_zoram_hide", "cooking", 20, ("cook_x16_chowder_26", 4, "Riverbank Scholar's Chowder"),
     "Chowder for the Fishers",
     "The fishers of Zoram Strand come in cold and wet every evening, and Tanner Ilyenna feeds them because nobody "
     "else will. They want chowder, he says, thick enough to stand a spoon in and hot enough to burn. He's tired of "
     "making it, and they're tired of his. Make a pot of Riverbank Scholar's Chowder at your own fire and bring it "
     "to him at the strand.",
     "Don't skimp on the fish. The fishers can tell, and they'll say so.",
     "Thick and hot, and there's actual fish in it. The fishers will think I've learned to cook. Here's a recipe "
     "for keeping my secret."),
    ("pq_cooking_3", "pt_sun_rock_hide", "cooking", 28, ("cook_x16_skewers_33", 4, "Frontier Hunter's Skewers"),
     "Skewers for the Long Hunt",
     "Sun Rock Retreat's hunters go out for days at a time in the Stonetalon peaks, and Tanner Ohanzee packs their "
     "food. Frontier Hunter's Skewers keep for a week and taste better on the third day than the first. He wants a "
     "batch made at your own fire, so the hunters leaving tomorrow eat something better than jerky. A newcomer told "
     "him once about a food from your world called a kebab. He says it sounded exactly like a skewer, only with "
     "worse manners.",
     "Smoke them slowly. A skewer that's rushed goes off in two days.",
     "Slow-smoked and still tender. The hunters will eat these on the third day and think of you. Here's a recipe "
     "for your own pack."),
    ("pq_cooking_4", "pt_gs_cook", "cooking", 42, ("cook_x16_omelette_47", 4, "Old Country Omelette"),
     "Eggs From the High Nests",
     "The birds that nest in the World Tree's boughs lay eggs as big as a troll's fist, and Cook Tum'bo has decided "
     "the Great Settlement should eat them. He wants Old Country Omelettes made at your own fire, so he can see "
     "whether a stranger's hand turns them out better than his. The settlement's climbers bring the eggs down every "
     "morning. They're not sure whether they're feeding the town or stealing from something large.",
     "Low heat and patience. An egg this big cooks from the outside in, and it won't be hurried.",
     "Golden all the way through. The climbers can keep bringing eggs, and I'll keep pretending I made these. "
     "Here's a recipe for your trouble."),
    # =============================================================================================== ENGINEERING
    ("pq_engineering_1", "pt_ratchet_essence", "engineering", 12, ("eng_bomb_iron", 3, "Iron Grenade"),
     "Grenades for the Harbour",
     "Ratchet's harbour has a crocolisk problem, Tinker Sprocket says, and the crocolisks have a harbour problem. "
     "They've started climbing onto the piers at night and eating whatever's lying about, including one of her "
     "apprentices' boots, with the foot still in it. She wants Iron Grenades for the watch. Not to kill the crocs, "
     "she adds, just to convince them the piers are a bad idea. Make them at your own bench and bring them to her.",
     "Keep the fuses short. The watch isn't patient enough for long ones.",
     "Short fuses and good casings. The crocs are going to have a very confusing night. Here's a schematic you "
     "won't get from a trainer."),
    ("pq_engineering_2", "pt_splintertree_essence", "engineering", 20, ("eng_scope_precision", 1, "Precision Scope"),
     "A Scope for the Watchtower",
     "Splintertree's watchtower looks out over the Ashenvale forest, and Tinker Mogor says the watchers can't see "
     "past the first row of trees. The night elves move through the canopy, and by the time the watch spots them "
     "it's too late. He wants a Precision Scope from your bench, to mount on the tower's crossbow. A newcomer who "
     "passed through called it a sniper's scope and asked if it had night vision. Mogor said it had a goblin "
     "lens and a prayer.",
     "Grind the lens slowly. A scratch in the glass is a hole in the watch, and that's how people die.",
     "Clear all the way to the far ridge. The watch will see them coming now. Take this schematic, you've earned "
     "it."),
    ("pq_engineering_3", "pt_freewind_essence", "engineering", 28,
     ("eng_x16_goggles_leather_33", 1, "Clockwork Goggles"),
     "Goggles for the Wind Riders",
     "Freewind Post's wind riders fly through dust storms over the Needles, and Tinker Nara says half of them come "
     "back half blind. Clockwork Goggles keep the grit out and the horizon steady. He wants a pair from your own "
     "bench, because the riders don't trust his work since the last pair fogged up mid-flight. Make them and bring "
     "them to him.",
     "Seal the edges tight. Dust gets in anywhere a hair can, and it's never alone.",
     "Sealed tight and the lenses don't fog. The riders will trust these, and maybe me again. Here's a schematic "
     "for you."),
    ("pq_engineering_4", "pt_gs_gems", "engineering", 42, ("eng_bomb_truesilver", 2, "Truesilver Shock Charge"),
     "Clearing the Fallen Parts",
     "The sky keeps dropping parts on the Great Settlement, Tinkerer Sprazzle says, and some of them land where "
     "they shouldn't. A chunk of something metal and humming has wedged itself across a bough the climbers need. "
     "She wants Truesilver Shock Charges to break it loose without breaking the bough. Make them at your own bench, "
     "and bring them to her before somebody tries to move it by hand.",
     "Keep the charges small. I want the metal to fall off the bough, and I don't want the bough to fall off the tree.",
     "Small and tidy. That bough's going to be clear by sundown, and I'm going to take a piece of that metal home. "
     "Here's a schematic for you."),
    # =============================================================================================== WOODWORKING
    ("pq_woodworking_1", "pt_crossroads_wood", "woodworking", 12, ("ww_driftwood_targe", 1, "Driftwood Targe"),
     "A Targe for the Caravan",
     "The Crossroads caravans carry shields for the guards, and Woodwright Naruk makes them from whatever wood the "
     "Barrens gives up. A Driftwood Targe is light, and it floats if a guard's knocked into the river. He wants one "
     "from your bench, because the next caravan's short a shield. Make it and bring it to him before the wagons "
     "leave.",
     "Bind the rim with leather. Driftwood splits at the edge if you don't.",
     "Bound tight at the rim. It'll ride the caravan tomorrow and maybe come back. Here's a schematic for your "
     "trouble."),
    ("pq_woodworking_2", "pt_astranaar_wood", "woodworking", 20, ("ww_polearm_agi_medium", 1, "Ironwood Lance"),
     "A Lance for the Sentinels",
     "Astranaar's Sentinels ride nightsabers into battle, and Woodwright Shandris makes their lances. A lance has "
     "to be stiff enough to strike and supple enough not to shatter, she says, and most woodworkers can only manage "
     "one or the other. She wants an Ironwood Lance from your own bench. If it passes, it'll go to a Sentinel who "
     "rides out tonight.",
     "Season the shaft before you shape it. Green wood bends when it shouldn't.",
     "Stiff and supple both. The Sentinel who carries it will never know who made it, and that's woodworking. Take "
     "this schematic."),
    ("pq_woodworking_3", "pt_freewind_wood", "woodworking", 28,
     ("p300_wo_nightshade_crossbow", 1, "Nightshade Crossbow"),
     "A Crossbow for the Mesa Watch",
     "Freewind Post's watch shoots at things that climb the mesas, and Woodwright Bloodhoof says the watch's "
     "crossbows are older than he is. He wants a Nightshade Crossbow from your bench. A newcomer once watched him "
     "string one and said it looked like something from a medieval film. Bloodhoof said it looked like something "
     "that would kill a harpy, and that was all that mattered. Make it and bring it to him.",
     "The stock's the hard part. Make it fit a tauren's shoulder, and that's a big shoulder.",
     "Fits a tauren, and it'll fit anybody smaller. The watch will be glad of it. Here's a schematic for you."),
    ("pq_woodworking_4", "pt_gs_wood", "woodworking", 42, ("wwx_felbark_bow", 1, "Felbark Longbow"),
     "A Bow From What the Tree Drops",
     "Carver Hekta never cuts the living tree, only what it drops, and he says the World Tree drops a great deal. "
     "Felbark is the wood of a branch that fell and kept growing on the ground. The Great Settlement's hunters want "
     "longbows of it, and Hekta can't carve fast enough. He wants a Felbark Longbow from your bench. If it's good, "
     "it'll go to a hunter who's been using a borrowed bow for a month.",
     "Felbark wants to keep growing. Carve it quickly, before it's changed its mind.",
     "Carved before it moved. That's a good bow, and the hunter will cry when they get it. Here's a schematic of "
     "mine."),
    # ================================================================================================ ENCHANTING
    ("pq_enchanting_1", "org_enchanter", "enchanting", 12, ("ench_minor_wizard_oil", 2, "Minor Wizard Oil"),
     "Oil for the Apprentice Mages",
     "Voren Glimmerhand teaches the apprentice mages of Orgrimmar how to keep their wands working, and most of "
     "them are terrible at it. He wants Minor Wizard Oil from somebody who isn't an apprentice, so the apprentices "
     "can see what it's supposed to look like. Make a pair of flasks at your own bench and bring them to him. He'll "
     "hold them up in front of the class and say nothing for a long time.",
     "It should shimmer when you swirl it. If it doesn't shimmer, it's just oil.",
     "It shimmers just as it should. I'll show it to the apprentices and watch them despair. Here's a formula they'll never learn "
     "from me."),
    ("pq_enchanting_2", "uc_enchanter", "enchanting", 20, ("ench_lesser_wizard_oil", 2, "Lesser Wizard Oil"),
     "Oil for the Deathguard",
     "The Deathguard's mages patrol the roads out of Undercity, and Enchantress Maeve Dunmoor keeps their weapons "
     "oiled. She's run short, and the patrols have started coming back with wands that fizzle. She wants Lesser "
     "Wizard Oil made at your own bench. The dead don't care how they look, she says, but they care very much "
     "whether their spells land.",
     "Stir it counterclockwise. I don't know why it matters, but it does.",
     "Counterclockwise, and it shows. The patrols will be happy, or as happy as the Deathguard gets. Take this "
     "formula, I won't miss it."),
    ("pq_enchanting_3", "kb_enchanter", "enchanting", 28, ("ench_lesser_mana_oil", 2, "Lesser Mana Oil"),
     "Oil for the Bastion's Casters",
     "Enchanter Vaelios says the ambient arcane in Kael's Bastion does half his work for him, and he doesn't know "
     "what it wants in return. The bastion's casters burn through mana faster here than anywhere else, and they "
     "want Lesser Mana Oil to keep up. He wants a batch made at your own bench, to see whether the arcane helps a "
     "stranger's hands the way it helps his.",
     "Work it slowly. The arcane here likes to help, and it doesn't always help in the right direction.",
     "Steady, and the arcane behaved. It helped you as much as it helps me, which is interesting. Take this "
     "formula, and tell me if anything strange happens."),
    ("pq_enchanting_4", "pt_au_cloth", "enchanting", 42, ("ench_x29r_unbinding_45", 3, "Radiant Unbinding Dust"),
     "Dust for the Aetherian Looms",
     "Weaver Sennet Clay says Aetherian cloth takes an enchantment the way still water takes light, and it lets "
     "one go just as easily. Aurelion's looms use Radiant Unbinding Dust to strip old enchantments off cloth before "
     "it's rewoven. She's run out, and the looms have stopped. Make a batch at your own bench and bring it to her "
     "before the weavers start complaining.",
     "Grind it fine. Coarse dust leaves a shadow of the old enchantment behind, and the weavers won't forgive that.",
     "Fine as flour, and not a shadow left. The looms will be running by tonight. Here's a formula of the city's "
     "for you."),
    # ============================================================================================== RUNECRAFTING
    ("pq_runecrafting_1", "org_enchanter", "runecrafting", 12, ("rc_rune_ink_soul", 3, "Soul Rune Ink"),
     "Ink for the Rune Wall",
     "Voren Glimmerhand keeps a wall of runes behind his bench, and he's been redrawing them since the Integration "
     "shook half of them loose. He's run out of Soul Rune Ink. Runecrafting is enchanting's stubborn cousin, he says, "
     "and it needs its own ink or it sulks. Mix a batch at your own bench and bring it to him. He'll let you watch "
     "him draw the first rune, which he claims is a privilege.",
     "Mix it until it stops smelling of iron. Then mix it a little more, it won't hurt.",
     "No iron left in it. The wall will be whole again by morning. Here's a formula from my own book."),
    ("pq_runecrafting_2", "uc_enchanter", "runecrafting", 20, ("rc_rune_ink_vision", 3, "Vision Rune Ink"),
     "Ink That Sees",
     "Enchantress Maeve Dunmoor uses Vision Rune Ink to draw the wards on Undercity's gates, the ones that warn the "
     "Deathguard when something's coming. The ink fades, and the wards fade with it. She needs more, and she's "
     "too busy with the oils to make it. Mix a batch at your own bench and bring it to her. If it's good, it'll be "
     "on the gates by nightfall.",
     "Vision ink is shy. Mix it in the dark, or it won't settle.",
     "Mixed in the dark, I can tell. The gates will see clearly again. Take this formula, it's an old one."),
    ("pq_runecrafting_3", "kb_enchanter", "runecrafting", 28, ("rc_rune_triage_2", 1, "Rune of Triage"),
     "A Rune for the Bastion's Healers",
     "Kael's Bastion's healers carry Runes of Triage, which tell them which of the wounded to reach first. "
     "Enchanter Vaelios says the ambient arcane here makes the runes stronger and stranger at once. He wants one "
     "made at your own bench, to see whether it comes out right in a stranger's hands. A newcomer healer told him "
     "her world sorted the wounded with coloured tags. He said that sounded far more reliable, and he wishes he "
     "had some.",
     "Draw the rune in one stroke. If you've lifted the pen, start again.",
     "One stroke, clean. The healers will carry it into the next fight. Here's a formula for you, and thank you."),
]


#: a last line for the descriptions that run short of Kyle's five sentences
CODA = {
    "pq_blacksmithing_4": "He's left a space on his rack for them, just in case.",
    "pq_leatherworking_4": "He swears the silverback's never woken yet, which is either a good sign or a bad one.",
    "pq_tailoring_1": "The watch changes at dusk, and he'd like to have something to hand them when it does.",
    "pq_tailoring_2": "The next new moon isn't far off, and the priestesses have noticed.",
    "pq_cooking_1": "The braves have already started eyeing the pot.",
    "pq_cooking_2": "The boats come in at sundown, and the fishers won't wait politely.",
    "pq_cooking_4": "He's already cracked one to show you, and it filled a whole pan.",
    "pq_engineering_3": "The next flight leaves when the wind drops, and nobody wants to ride it squinting.",
    "pq_engineering_4": "So far the climbers have only poked it with a stick, and it hummed louder.",
    "pq_woodworking_1": "He's tested the last one by throwing it in the trough, and it floated, so he's satisfied.",
    "pq_woodworking_2": "Her own lances hang on the wall behind her, each one with a Sentinel's name burned into it.",
    "pq_enchanting_2": "The next patrol leaves at midnight, which is when the dead prefer to work.",
    "pq_enchanting_3": "He looks at the air around him as if it might answer. So far it never has, and he's not sure "
                       "whether that's a relief.",
    "pq_enchanting_1": "The class meets at dusk, and he's promised them a demonstration.",
    "pq_enchanting_4": "Without it the looms sit idle, and an idle loom in Aurelion is something the city notices.",
}
