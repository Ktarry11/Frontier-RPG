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
     "Hammerfall's wall faces the Arathi Highlands and everything in them, and Forge Durnak says the grunts on top of "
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
     "Kelza says the riders want leather, not plate, because plate tires a raptor in an hour. She needs a Heavy Vest "
     "made at your own bench, heavy enough to turn an ogre's club and light enough that a raptor doesn't notice. A "
     "newcomer on the wall once called it body armour and asked where the ceramic plates went. Kelza still doesn't "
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
     "Reinforce the palms. A rope eats cloth faster than a moth, and you won't hear it chewing.",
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
    # ================================================================================================ FIRST AID
    ("pq_first_aid_1", "pt_taurajo_herbs", "first_aid", 12, ("fa_heavy_linen_bandage", 4, "Heavy Linen Bandage"),
     "Bandages for the Night Watch",
     "Camp Taurajo's night watch walks the thorn fences in the dark, and the quillboar leave broken spines in the grass "
     "for them to find. Apothecary Runetotem picked eleven out of one young brave's foot last week. He's got the herbs "
     "for it and no clean cloth at all, because the braves have been wrapping everything in old saddle blankets. Four "
     "Heavy Linen Bandages would see the watch through to the next caravan. Roll them yourself and bring them to him "
     "at the camp.",
     "Boil the linen before you cut it. The last batch wasn't boiled, and the braves smelled of kodo for days.",
     "White, and tight at the edges. The watch goes out at dusk, and this time they'll carry something better than a "
     "blanket. Take this with you, my mother worked it out and no trainer has it."),
    ("pq_first_aid_2", "pt_sepulcher_herbs", "first_aid", 20, ("fa_travelers_kit", 2, "Traveler's Field Kit"),
     "The Road Out of the Sepulcher",
     "The Forsaken don't bleed much, but the people who travel with them do. Apothecary Grimsby has watched three "
     "caravans of living merchants leave the Sepulcher without so much as a bandage between them, and the worgen in "
     "Silverpine heard every one of them coming. Burying strangers is dull work, he says, and the ground's hard. He "
     "wants two Traveler's Field Kits to hang by the gate, where anybody with a pulse can take what they need. Make "
     "them up and bring them to him.",
     "Pack for the living. They'll need a great deal more looking after than we do.",
     "Cloth, straps, and everything where a shaking hand can find it. They'll hang by the gate from tonight. Here's "
     "something I wrote down when I still had a use for it."),
    ("pq_first_aid_3", "pt_uc_herbs", "first_aid", 28, ("fa_fever_dressing", 3, "Fever Dressing"),
     "A Fever in the Undercity",
     "A newcomer family has taken a room above the canals in the Undercity, because it was cheap and nobody had told "
     "them why. Now the father has a fever, and Apothecary Aldous is the only one down there who's gone to look at "
     "him. She hasn't treated a warm patient in years, and her old dressings have turned to dust in their drawer. She "
     "needs three Fever Dressings, made fresh by somebody with warm hands. Bring them to her in the Apothecarium.",
     "Fresh liferoot, not dried. I can't smell the difference any more, so I'm trusting you.",
     "He asked me whether my hands were always this cold. They are, and he laughed, so I think he'll live. Take this "
     "page, it was no good to me in a drawer."),
    ("pq_first_aid_4", "pt_ev_herbs", "first_aid", 42, ("fa_mageweave_bandage", 5, "Mageweave Bandage"),
     "What the Ice Does to Hands",
     "Everlook's haulers pull sleds over the ice all day, and the ropes take the skin off their palms by noon. "
     "Herbalist Fennra Mossgrip sells them a salve, but the salve freezes before it dries, and then the bandage "
     "freezes to the salve. She's found that mageweave stays soft however cold it gets, and nobody in town will sell "
     "her any at a price she'd call decent. Five Mageweave Bandages would keep a whole sled team pulling. Roll them "
     "and bring them to her at Everlook.",
     "Wrap one round your own hand first and pull on something. If it slips, it's no good to anybody.",
     "Soft as a kitten, and it's been in the snow all morning. The haulers can pay me by the hand, so that's two each. "
     "This pattern's yours, and I'm only charging you a favor for it."),
    ("pq_first_aid_5", "pt_au_herbs", "first_aid", 58, ("fa_plague_dressing", 3, "Plague Dressing"),
     "Three for the Plaguelands",
     "Three healers from Aurelion are going down to the Plaguelands, and none of them has ever been anywhere that "
     "smelled bad. Herbalist Lioren Paske taught all three, and she'd stop them if she could. She can't, so she's "
     "packing their bags instead. Every bag needs a Plague Dressing right at the top, for the day when one of them "
     "forgets their gloves. Make three and bring them to her in Aurelion before the healers go down.",
     "Put more dreamfoil in than you think is sensible. I've read what that air does to a scratch.",
     "One for each of them, and each of them will say they don't need it. I said the same to my own teacher once. This "
     "was hers, and I'd like somebody to go on using it."),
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


# ====================================================================================== the second pass (2 Dec 2026)
# Kyle: "Sure we can keep adding more quests". A level 35 rung between 28 and 42, a level 52 rung for the late game,
# and runecrafting's fourth.
QUESTS += [
    # --------------------------------------------------------------------------------------------- level 35
    ("pq_alchemy_5", "pt_hammerfall_herbs", "alchemy", 35,
     ("alch_x16r_shadow_protection_40", 3, "Shadow Protection Potion"),
     "Against the Witherbark Hexes",
     "The Witherbark trolls in the Arathi hills curse anything that walks past their totems, and Hammerfall's "
     "scouts walk past them every day. Apothecary Mirsha has watched too many come home grey in the face and "
     "shaking. A Shadow Protection Potion won't stop a hex, she says, but it'll keep one from settling in the "
     "bones. She's out of them, and the next patrol leaves at dusk. Brew a batch at your own still and bring it to "
     "her at the wall.",
     "Brew it dark and drink it cold. If it glows, you've done something wrong and I don't want to know what.",
     "Dark as a cave and cold as one too. The scouts will carry these past the totems tonight. Here's a recipe "
     "that won't be in any trainer's book."),
    ("pq_blacksmithing_5", "pt_freewind_forge", "blacksmithing", 35,
     ("bs300_felslag_shoulder", 1, "Felslag Pauldrons"),
     "Pauldrons for the Harpy Hunters",
     "Harpies dive at the shoulders, Forge Kaga says, and the hunters of Freewind Post have the scars to prove it. "
     "He wants a set of Felslag Pauldrons from your anvil, broad enough to turn a talon and shaped so a diving "
     "harpy slides off instead of catching hold. Felslag's a stubborn metal, and he's curious whether a stranger's "
     "hammer can tame it. If it can, the pauldrons go to the hunter who was carried back up the lift last week.",
     "Curve the top outward. A harpy that can't get a grip can't lift you off the mesa.",
     "Curved right, and a talon would skate off it. The hunter's going to be very glad of these. Here's a "
     "pattern from my own book."),
    ("pq_jewelcrafting_5", "pt_hammerfall_forge", "jewelcrafting", 35,
     ("jc_ring_mithril_str_physical", 1, "Star Ruby Signet"),
     "A Signet for the Wall Captain",
     "Hammerfall's wall captain has held the post through every ogre siege of the last few years, and the garrison wants to give her "
     "something for it. Forge Durnak has been asked to make it, and he's honest enough to say his rings come out "
     "looking like bolts. He wants a Star Ruby Signet from your bench instead. A newcomer in the garrison told "
     "him that soldiers on their world get medals for this sort of thing. Durnak thinks a ring is better, because "
     "you can punch an ogre with it.",
     "Make the setting strong. She'll wear it in a fight, and that's where rings get tested.",
     "Strong enough to punch an ogre, and pretty enough that she won't want to. The garrison will be proud. Take "
     "this design for your trouble."),
    ("pq_leatherworking_5", "pt_freewind_hide", "leatherworking", 35, ("p300_le_fiendish_head", 1, "Fiendish Helm"),
     "A Helm for the Rope Climbers",
     "The rope climbers of Freewind Post scale the mesas to fix the lift lines, and Tanner Moonfeather says rocks "
     "fall on them all day long. A Fiendish Helm is heavy leather, hardened until it rings. She wants one made at "
     "your own bench, because her own climbers have stopped trusting hers since one split on a falling stone. "
     "Make it and bring it to her. She'll drop a rock on it herself before she hands it over.",
     "Harden it twice. The first time makes it stiff, and the second time makes it honest, so don't skip it.",
     "I dropped the rock, and it rang like a bell. The climbers will fight over this one. Here's a pattern of "
     "mine to say thank you."),
    ("pq_tailoring_5", "pt_hammerfall_hide", "tailoring", 35, ("p300_ta_emberweave_head", 1, "Emberweave Hood"),
     "A Hood for the Wall Shaman",
     "Hammerfall's shaman stand on the wall calling fire down on the ogres, and the wind off the hills blows the "
     "sparks straight back into their faces. Tanner Kelza says she's tired of patching singed eyebrows. An "
     "Emberweave Hood shrugs off sparks and keeps the heat where it belongs. She wants one sewn at your own needle "
     "for the senior shaman, who's lost both eyebrows twice this season.",
     "Make the brim wide. Sparks come in sideways on the wall, and they don't care whose face they land on.",
     "Wide brim, tight weave. The shaman can keep her eyebrows this time. Here's a pattern, and don't tell her I "
     "laughed."),
    ("pq_cooking_5", "pt_sun_rock_hide", "cooking", 35, ("cookx_stockade_hotpot", 3, "Stockade Hotpot"),
     "Hotpot for the Night Watch",
     "Sun Rock Retreat's night watch stands at the top of the switchback all night, where the wind off the peaks "
     "cuts through fur and hide. Tanner Ohanzee feeds them, and he says they've stopped thanking him for his "
     "skewers. They want something hot. A Stockade Hotpot stays warm in the pot for hours, and it fills a tauren "
     "right to the horns. Make a batch at your own fire and bring it to him before the watch climbs up.",
     "Plenty of root vegetables. A hotpot without them's just soup with ideas.",
     "Steaming, and there's enough root in it to plant a field. The watch will stop complaining for at least a "
     "night. Here's a recipe of mine for you."),
    ("pq_engineering_5", "pt_hammerfall_essence", "engineering", 35,
     ("eng_x16_gun_40_strength_crit", 1, "Dwarven Handcannon"),
     "A Cannon for the Wall",
     "The ogres of the Arathi Highlands are too big for crossbows, Tinker Ruggar says, and the grunts on "
     "Hammerfall's wall have started asking for something louder. A Dwarven Handcannon is exactly that. He'd "
     "rather not ask a dwarf how to build one, so he wants one from your bench instead. A newcomer on the wall "
     "said it reminded him of something called a shotgun, and asked whether it had a safety. Ruggar said the "
     "safety was pointing it the other way.",
     "Reinforce the barrel. A handcannon that bursts makes for a very short conversation, and it's usually the last.",
     "The barrel's sound, and it kicks like a kodo. The grunts are going to love this. Take this schematic, "
     "you've earned it."),
    ("pq_woodworking_5", "pt_hammerfall_wood", "woodworking", 35,
     ("p300_wo_thornveil_bow", 1, "Thornveil Longbow"),
     "A Longbow for the Highland Scouts",
     "Hammerfall's scouts range out into the Arathi Highlands, and Woodwright Zharuk says they want bows that "
     "reach further than the ogres can throw. A Thornveil Longbow does that, if the wood's seasoned right and the "
     "string's set true. He wants one from your bench, so he can see whether a stranger's hands are as good as "
     "his. He's not expecting much. Prove him wrong, and bring it to him at the wall.",
     "Season the stave a full day. Thornveil fights you if it's green, and it usually wins.",
     "Seasoned and true. I'm not often wrong, but I'm glad to be this time. Here's a schematic for you."),
    ("pq_enchanting_5", "uc_enchanter", "enchanting", 35, ("ench_cloak_greater_warding", 2, "Enchant Cloak: Greater Warding"),
     "Wards for the Deathguard's Cloaks",
     "The Deathguard ride out of Undercity into lands where the Scourge's casters throw shadow at anything that "
     "moves. Enchantress Maeve Dunmoor wards their cloaks, and she's got a stack of cloaks and no time. She wants "
     "a pair of Greater Warding enchantments made at your own bench. The dead don't fear much, she says, but "
     "they do fear being unmade twice. Bring the enchantments to her in the Magic Quarter.",
     "Make them strong. A ward that fails halfway through a fight's worse than no ward at all.",
     "Strong as old stone. The Deathguard will ride out warded tonight. Take this formula, I won't need it."),
    ("pq_runecrafting_4", "org_enchanter", "runecrafting", 42, ("rune_x29r_hexbreaker_45", 2, "Fine Hexbreaker Rune"),
     "Runes Against the Hexes",
     "Voren Glimmerhand says the hexes coming out of the troll ruins have grown stronger since the Integration, "
     "and Orgrimmar's healers can't keep up. A Fine Hexbreaker Rune drawn on a warrior's armour shrugs off the "
     "worst of them. He wants a pair from your bench, drawn clean. Runecrafting at this level is a different art, "
     "he says, and he wants to see whether you've grown into it or only grown older.",
     "Draw slowly and don't breathe on the ink. Hexbreaker ink is fussy about breath.",
     "Clean lines, and the ink took. You've grown into it after all. Here's a formula I don't give to many."),
    # --------------------------------------------------------------------------------------------- level 52
    ("pq_alchemy_6", "pt_cinderwharf_herbs", "alchemy", 52, ("alch_x16r_mending_55", 3, "Mighty Draught of Mending"),
     "Burns From the Vents",
     "The vents of Khaz Varun breathe fire without warning, and Herbalist Zinnia Sporewick says Cinderwharf's "
     "miners come back burned more days than not. A Mighty Draught of Mending closes a burn before it scars. She "
     "brews them as fast as she can, and the vents are winning. She wants a batch from your own still to keep the "
     "infirmary stocked through the next shift. Bring it to her on the wharf.",
     "Cool it before you bottle it. Hot mending on a burn's a cruel joke.",
     "Cool and clear. The infirmary will get through the shift now. Here's a recipe from the island, and it's a "
     "good one."),
    ("pq_blacksmithing_6", "pt_cinderwharf_forge", "blacksmithing", 52,
     ("bs300_ashen_steel_chest", 1, "Ashen Steel Hauberk"),
     "A Hauberk for the Vent Wardens",
     "The vent wardens of Cinderwharf walk into places where the ground's on fire, and Forgemaster Ulfa Hammerdeep "
     "armours them. Ashen steel takes heat better than anything else she's worked. She wants an Ashen Steel "
     "Hauberk from your anvil, because the island's ore is better than anything on the mainland and she wants to "
     "see what a mainlander makes of it. Forge it and bring it to her.",
     "Quench it in the island's own water. Mainland water makes ashen steel brittle, and nobody knows why.",
     "Quenched right, and it'll turn a vent's breath. You've got a feel for the island's ore. Take this pattern, "
     "it's an old dwarven one."),
    ("pq_jewelcrafting_6", "pt_th_forge", "jewelcrafting", 52,
     ("jc_neck_thorium_str_physical", 1, "Heartsblood Garnet Pendant"),
     "A Pendant for the Hold's Champion",
     "Timbermaw Hold chooses a champion every few seasons, and the furbolgs mark the choice with a pendant. "
     "Forgekeeper Dunn Ironpelt has been asked to make this one, and he says his paws are better at hammers than "
     "settings. He wants a Heartsblood Garnet Pendant made at your own bench. The champion is a very large furbolg "
     "with very large opinions, so it had better be good.",
     "Make the chain heavy. Our champion breaks light things without meaning to, and he's sorry every time.",
     "Heavy chain, deep red stone. The champion will wear it proudly and break something else instead. Here's a "
     "design of ours."),
    ("pq_leatherworking_6", "pt_th_hide", "leatherworking", 52, ("p300_le_rugged_chest", 1, "Rugged Vest"),
     "A Vest for the Tunnel Runners",
     "The Timbermaw's tunnel runners carry messages through the Hold's passages at a dead run, and Hidewright Tess "
     "Softpaw says they wear through leather faster than she can cure it. A Rugged Vest is heavy hide, rough on the "
     "outside and soft on the inside. She wants one made at your own bench for the fastest runner in the Hold, "
     "who's been running in rags for a month.",
     "Leave the outside rough. A smooth vest slides on the tunnel walls, and that's how runners fall.",
     "Rough where it should be and soft where it counts. The runner will be faster in this than out of it. "
     "Here's a pattern of mine."),
    ("pq_tailoring_6", "pt_cinderwharf_hide", "tailoring", 52,
     ("p300_ta_soulcloth_legs", 1, "Soulcloth Leggings"),
     "Leggings for the Wharf's Priest",
     "Cinderwharf's priest walks the vents every morning to bless the miners before their shift. Tanner Brog "
     "Ashpelt says her robes catch fire about once a week, and she's run out of patience and leggings at the same "
     "time. Soulcloth doesn't burn, and it holds a healer's power well. He wants a pair of Soulcloth Leggings sewn "
     "at your own needle, and he wants them before she sets fire to anything else.",
     "Double the hem. The vents lick at the ankles first, and the hem's where the fire starts.",
     "Double hem, tight weave. She'll walk the vents in these and come back unsinged. Take this pattern for your "
     "trouble."),
    ("pq_cooking_6", "pt_au_cook", "cooking", 52, ("fishx_lobster_stew", 3, "Lobster Stew"),
     "Stew From the Gardens' Pool",
     "The Gardens' pool in Aurelion holds lobsters that were brought up from the islands six hundred years ago, and "
     "Cook Hamar Quill says they've been very well fed since. The Aetherians eat them once a year at the Gardens' "
     "feast. He wants Lobster Stew made at your own fire, because his own has become a tradition and he's tired "
     "of tradition. Make it and bring it to him.",
     "Don't overcook the claws. A tough lobster at the feast is remembered for a generation.",
     "Tender all the way through. The feast will talk about this for years, and I'll take the credit. Here's a "
     "recipe for you."),
    ("pq_engineering_6", "pt_cinderwharf_essence", "engineering", 52,
     ("eng300_thorium_gyro_visor", 1, "Thorium Gyro-Visor"),
     "A Visor for the Pump Crew",
     "Tinker Fezzik Coilspring keeps Cinderwharf's pumps running, and he says the vents on this island try to eat "
     "everything he builds. His pump crew work in steam so thick they can't see their own hands. A Thorium "
     "Gyro-Visor cuts through it. He wants one from your bench, because his own last one melted. A newcomer on the "
     "crew asked if it had a heads-up display. Fezzik said it had a head inside it, and that was enough.",
     "Seal it against the steam. A fogged visor's worse than no visor at all.",
     "Sealed and clear. The crew will see the pumps for the first time in a month. Here's a schematic, and keep "
     "it away from the vents."),
    ("pq_woodworking_6", "pt_th_wood", "woodworking", 52, ("wwx_ebonthorn_staff", 1, "Ebonthorn Staff"),
     "A Staff for the Shaman's Circle",
     "Woodwright Brann Oakpaw says the carvers take the best wood for the totems, so he learned on what was left. "
     "Timbermaw's shaman want an Ebonthorn Staff for the circle, and the carvers are too busy with totems to make "
     "one. He wants it from your bench. Ebonthorn holds the spirits well, if the grain's followed and the knots "
     "are left alone. Make it and bring it to him in the Hold.",
     "Leave the knots. The spirits live in the knots, and they don't like being carved out.",
     "You left the knots, and the spirits are pleased. The circle will use this for years. Here's a schematic of "
     "the Hold's."),
    ("pq_enchanting_6", "pt_gs_cloth", "enchanting", 52, ("ench_lesser_eternal_wand", 1, "Lesser Eternal Wand"),
     "A Wand That Doesn't Fade",
     "Weaver Mazala enchants cloth by day and wands by night, and the Great Settlement's casters want a wand that "
     "doesn't fade. A Lesser Eternal Wand holds its charge for years. She wants one from your bench, because hers "
     "keep coming out a little crooked and she suspects the canopy's wind. Make it and bring it to her.",
     "Keep the shaft straight. The canopy wind bends everything, and it doesn't ask first.",
     "Straight as a needle. The casters will be very pleased, and I'll stop blaming the wind. Here's a formula "
     "for you."),
]


# --------------------------------------------------------------------------------------------------- level 58
# Kyle: "Yup keep going". The cap's rung: trainer jobs for crafters at the top of their trade.
QUESTS += [
    ("pq_alchemy_7", "pt_emerald_sanctuary_herbs", "alchemy", 58, ("alch_x16r_flask_x16_wilds", 1, "Flask of the Wilds"),
     "A Flask for the Cleansers",
     "Felwood's poison runs through the soil, the water and the creatures that drink it, and Druid Talenwe "
     "Rootsong says the druids cleansing it are running out of strength before they run out of forest. A Flask of "
     "the Wilds keeps a druid on their feet through a whole day of cleansing. She can brew one a week, and she "
     "needs one a day. Brew a flask at your own still and bring it to her at Emerald Sanctuary. She'll take it "
     "straight to the druid who's been cleansing the same grove for a month.",
     "Use clean water, and I mean clean. Felwood's water will spoil the flask before you've corked it.",
     "Clean and strong, and it smells of the forest the way it used to. The druid will drink it tonight and keep "
     "going. Here's a recipe from the sanctuary's own book."),
    ("pq_blacksmithing_7", "pt_au_forge", "blacksmithing", 58, ("bs300_elementium_head", 1, "Elementium Helm"),
     "A Helm for the Terrace Guard",
     "Aurelion's terrace guard stand at the edges of the city's floating terraces, where the wind tries to throw "
     "them off and the things below try to climb up. Forgewright Brannoc Dray says their helms are older than most "
     "of the guards. He wants an Elementium Helm from your anvil, the finest metal he knows how to work. If it's "
     "good enough, it'll go to the captain of the terrace guard, who's been wearing her grandmother's helm for "
     "twenty years.",
     "Elementium doesn't forgive a cold hammer. Keep the forge roaring and don't stop once you've started.",
     "Hot work, and it shows. The captain will wear this one for the rest of her career. Take this pattern, it's "
     "one the city doesn't give out."),
    ("pq_jewelcrafting_7", "pt_cinderwharf_forge", "jewelcrafting", 58,
     ("jc_ring_thorium_spi_healer", 1, "Skyglass Diamond Circle"),
     "A Ring for the Healer of the Vents",
     "Cinderwharf's healer has pulled more miners out of the vents than anybody can count, and Forgemaster Ulfa "
     "Hammerdeep wants to give her something for it. A Skyglass Diamond Circle carries a healer's strength back "
     "to her when she's spent. Ulfa's hands are better with hammers than settings, she admits. She wants the ring "
     "made at your own bench, and she wants it to be the best thing on the island.",
     "Set the diamond high. A healer's ring should catch the light, so the wounded see it coming.",
     "High and bright. The healer will try to refuse it, and the whole wharf will make her take it. Here's a "
     "design from the old dwarven books."),
    ("pq_leatherworking_7", "pt_au_hide", "leatherworking", 58, ("p300_le_netherdrake_back", 1, "Netherdrake Cloak"),
     "A Cloak for the Sky Scouts",
     "Aurelion's sky scouts glide between the floating islands on cloaks of drake hide, and Tanner Rusk Odell "
     "makes them. He says a scout's cloak is the only thing between them and a very long fall. He wants a "
     "Netherdrake Cloak from your bench, for a scout whose last cloak tore in a storm. A newcomer who saw them "
     "glide called it a wingsuit and asked where the parachute was. Rusk didn't know the word, and the scout "
     "didn't want to.",
     "Stitch the edges twice and stretch the hide tight. A loose cloak flaps, and a flapping cloak's a falling one.",
     "Tight as a drum and twice stitched. The scout will glide on this tomorrow. Here's a pattern from the "
     "city's own book."),
    ("pq_tailoring_7", "pt_au_cloth", "tailoring", 58, ("p300_ta_imperial_silk_hands", 1, "Imperial Silk Gloves"),
     "Gloves for the Lens Keepers",
     "The lens keepers of Aurelion tend the great crystals that hold the city in the sky, and Weaver Sennet Clay "
     "dresses them. Their hands touch the crystals all day, and ordinary cloth scorches. Imperial Silk Gloves "
     "don't. She wants a pair sewn at your own needle, so she can see whether a stranger's work is fine enough "
     "for the crystals. The keepers are very particular, she says, and so are the crystals.",
     "Sew it fine and keep your thread clean. A speck of dust in the seam and the crystal'll know.",
     "Fine and clean. The keepers will wear these to the lens tomorrow, and the crystal won't object. Here's a "
     "pattern of the city's for you."),
    ("pq_cooking_7", "pt_cinderwharf_hide", "cooking", 58, ("cook_x16_pie_59", 3, "Grand Fisher's Pie"),
     "Pies for the Long Shift",
     "Cinderwharf's miners work a long shift in the deep tunnels, and Tanner Brog Ashpelt packs their meals. He "
     "says they want pie, because a pie survives a fall down a shaft better than anything else. A Grand Fisher's "
     "Pie fills a dwarf until supper. He wants a batch from your own fire for the deep crew, who start their "
     "shift at the next bell.",
     "Make the crust thick. A pie that breaks in a miner's pack is a pie that's wasted.",
     "Thick crust and plenty of fish. The deep crew will eat well tonight. Take this recipe, it's the wharf's own."),
    ("pq_engineering_7", "pt_au_gems", "engineering", 58,
     ("eng_x16_goggles_cloth_58", 1, "Arcanite-Lensed Spectacles"),
     "Spectacles for the Crystal Readers",
     "Aurelion's crystal readers watch the lens that holds the city up, and Crystalwright Amma Fesk says their eyes "
     "are going faster than the crystal is. Arcanite-Lensed Spectacles let a reader see the faults in a crystal "
     "before they spread. She wants a pair from your bench, because her own grinder's been retuned for lift "
     "crystals. A newcomer reader told her they looked like something an optician would make. Amma has no idea "
     "what an optician is, but she's willing to be one.",
     "Grind both lenses the same. A reader who sees double will miss a fault, and that's a fall.",
     "Matched and clear. The readers will see every fault in the lens now. Here's a schematic of the city's."),
    ("pq_woodworking_7", "pt_au_wood", "woodworking", 58, ("p300_wo_stormoak_wand", 1, "Stormoak Wand"),
     "A Wand of Stormoak",
     "Stormoak grows only on the islands that drift through Aurelion's storms, and Woodwright Garan Hesk says it "
     "remembers every lightning strike it's ever taken. The city's mages want wands of it. He wants a Stormoak "
     "Wand from your bench, carved without splitting the grain. Most carvers split it, he says, and the split "
     "wands crackle when they're held.",
     "Carve with the storm grain, never across it. Stormoak cut across the grain doesn't forgive you.",
     "No crackle, and the grain's whole. The mages will fight over it. Take this schematic, you've earned it."),
    ("pq_enchanting_7", "pt_au_cloth", "enchanting", 58, ("ench_chest_major_stats", 1, "Enchant Chest: Major Stats"),
     "An Enchantment for the Terrace Captain",
     "The captain of Aurelion's terrace guard has a new helm coming, and Weaver Sennet Clay wants the rest of her "
     "armour to match it. She's asked for an Enchant Chest: Major Stats made at your own bench. It's the strongest "
     "general enchantment Sennet knows, and she wants to see a stranger manage it. The captain has stood at the "
     "terrace's edge longer than anyone, she says, and she deserves the best.",
     "Pour it slow. Major enchantments don't like to be hurried, and they'll sulk if you rush them.",
     "Slow and steady, and the enchantment took. The captain will be the best-dressed guard in the sky. Here's a "
     "formula for you."),
    ("pq_runecrafting_5", "org_enchanter", "runecrafting", 58, ("rc_rune_fortune_3", 1, "Greater Rune of Fortune"),
     "The Greater Rune of Fortune",
     "Voren Glimmerhand keeps one rune behind his bench that he's never managed to draw right, and it's the "
     "Greater Rune of Fortune. He says it's a rune that wants to be drawn by somebody lucky, and he's never been "
     "lucky. He wants you to draw one at your own bench. If you can, he'll hang it on his wall and stop trying. "
     "If you can't, he'll be secretly pleased.",
     "Don't try too hard. Fortune runes come out crooked if you're trying.",
     "It came out straight, and I hate you a little. It's going on the wall. Here's a formula I've been keeping "
     "for somebody luckier than me."),
]


# ======================================================================================= jobs with an errand in them
# A trainer's job that sends you out first: a component off the creatures of a nearby zone, then the craft.
# Each: (quest id, giver, trade, level, test, (item id, item name, item description, zone, [creatures], count),
#        title, description, accept, turn-in)
ERRANDS = [
    # ------------------------------------------------------------------------------------------- around level 31
    ("pq_alchemy_e1", "pt_sun_rock_herbs", "alchemy", 31, ("alch_x16r_mending_35", 3, "Strong Draught of Mending"),
     ("pqi_clear_sap", "Clear Ooze Sap", "A jar of sap wrung out of a Stonetalon ooze, clear as spring water once "
      "the bark's settled out of it.", "Stonetalon West", ["Sap Ooze"], 6),
     "Sap for the Menders",
     "The oozes of western Stonetalon soak up the sap of the old redwoods until they're more sap than ooze. "
     "Herbalist Nawa Greenmane says that sap, wrung clear, is the best base for a mending draught she's found in "
     "these peaks. Sun Rock's healers want draughts that close a wound clean. Collect Clear Ooze Sap from the Sap "
     "Oozes in Stonetalon's west, then brew Strong Draughts of Mending at your own still. Bring both to her, and "
     "she'll show you why the sap matters.",
     "Wring the sap through cloth before you jar it. Bark in a draught makes a wounded orc gag, and they've suffered enough.",
     "The sap's clear, and the draughts are clean. Taste the difference, but only a drop. Here's a recipe that "
     "starts with sap like this."),
    ("pq_blacksmithing_e1", "pt_hammerfall_forge", "blacksmithing", 31, ("bs_iron_plate_helm", 1, "Iron Plate Helm"),
     ("pqi_ogre_band", "Boulderfist Iron Band", "A thick iron band an ogre wore around its arm, hammered out of "
      "something better. The metal's old and very hard.", "Arathi West", ["Boulderfist Brute", "Boulderfist Ogre"],
      6),
     "Iron Off an Ogre's Arm",
     "The Boulderfist ogres of western Arathi wear iron bands around their arms, and Forge Durnak swears the iron's "
     "better than anything Hammerfall's mines turn up. He thinks they took it from a dwarven ruin and hammered it "
     "flat. He wants it back in the forge. Take Boulderfist Iron Bands from the ogres in the western highlands, and "
     "forge an Iron Plate Helm at your own anvil to show him what you can do with good metal. Bring both to him at "
     "the wall.",
     "Ogres don't take their bands off willingly. You'll have to convince them, and they're large.",
     "Dwarven iron, I was right. The helm's sound, and the bands will make a dozen more. Take this pattern, it's "
     "the wall's own."),
    ("pq_jewelcrafting_e1", "pt_freewind_forge", "jewelcrafting", 31,
     ("jc_ring_gold_spi_healer", 1, "Rime Opal Circle"),
     ("pqi_saltspite_crystal", "Saltspite Crystal", "A clear salt crystal grown inside an elemental of the salt "
      "flats. It catches light like a cut stone without ever being cut.", "Southern Thousand Needles",
      ["Saltspite Elemental"], 5),
     "Crystals From the Salt Flats",
     "The salt flats south of Freewind Post grow elementals out of salt and heat, and their hearts are crystals "
     "clear enough to set in a ring. Forge Kaga has never managed to cut one without shattering it. He wants to see "
     "whether they can be set whole. Break the Saltspite Elementals of the southern Needles for their crystals, "
     "and make a Rime Opal Circle at your own bench while you're at it. He'll set one of the crystals himself, if "
     "you'll let him watch how you do the rest.",
     "Don't drop them on stone. Salt crystal shatters if you look at it unkindly.",
     "Whole, every one of them. The ring's good, and now I know how to set these. Here's a design for you, and "
     "thank you."),
    ("pq_leatherworking_e1", "pt_freewind_hide", "leatherworking", 31,
     ("p300_le_dredged_legs", 1, "Dredged Pants"),
     ("pqi_saltpan_hide", "Saltpan Kodo Hide", "A kodo hide cured by the salt it lay on, stiff and pale and "
      "nearly waterproof.", "Southern Thousand Needles", ["Saltpan Kodo"], 6),
     "Salt-Cured Hide",
     "The kodo of the southern Needles roll in the salt pans to keep the flies off, and their hides come out "
     "cured before anybody's touched them. Tanner Moonfeather says salt-cured hide is the toughest leather in "
     "Kalimdor, and it's free if you're willing to argue with a kodo. Take Saltpan Kodo Hides from the herds, and "
     "make a pair of Dredged Pants at your own bench to show you know what to do with good leather. Bring both to "
     "her at the post.",
     "Kodo don't charge often, but they don't stop when they do. Pick your moment.",
     "Stiff as a board and pale as the flats. The pants are good, and the hides will make a dozen more. Here's a "
     "pattern of mine."),
    ("pq_tailoring_e1", "pt_hammerfall_hide", "tailoring", 31, ("p300_ta_frostweave_legs", 1, "Frostweave Leggings"),
     ("pqi_hex_cloth", "Witherbark Hex-Cloth", "A strip of cloth the Witherbark shadowcasters wind around their "
      "wrists, stitched with tiny bones. It's colder than it should be.", "Arathi West",
      ["Witherbark Shadowcaster"], 6),
     "Cloth That Carries Hexes",
     "The Witherbark shadowcasters wrap their wrists in cloth that carries their hexes, and Tanner Kelza wants to "
     "know how they weave it. If she can work out the weave, she says, she can make cloth that turns a hex instead "
     "of carrying one. Take Witherbark Hex-Cloth from the shadowcasters in western Arathi, and sew a pair of "
     "Frostweave Leggings at your own needle while you're about it. Bring both back to her at the wall.",
     "Don't wear the hex-cloth, whatever you do. Carry it in a bag and keep the bag closed.",
     "Cold as a grave, and it's woven backwards by some very clever trolls. The leggings are fine work. Here's a pattern for "
     "you."),
    ("pq_cooking_e1", "pt_hammerfall_hide", "cooking", 31, ("cook_x29_fire_35", 3, "Smoldering Chili"),
     ("pqi_highland_venison", "Highland Venison", "A haunch of lean highland venison, dark and rich. It's the "
      "best meat in Arathi, and the ogres know it too.", "Arathi West", ["Highland Stag"], 6),
     "Chili for the Wall",
     "Hammerfall's grunts eat whatever comes over the wall, and Tanner Kelza says they've started eating each "
     "other's rations. She wants Smoldering Chili for the night watch, and she wants it made with highland "
     "venison, because that's what chili's supposed to be made with. Hunt the Highland Stags of western Arathi "
     "for their meat, then cook the chili at your own fire. Bring both to her at the wall.",
     "Hot enough to make a grunt cry. If they don't cry, it isn't chili, it's stew.",
     "The watch cried, and then they asked for more, which is how you know it's chili. Here's a recipe, and keep the venison coming."),
    ("pq_engineering_e1", "pt_freewind_essence", "engineering", 31,
     ("eng_x16_gun_34_hunter_precise", 1, "Steelbore Longrifle"),
     ("pqi_shredder_gear", "Shredder Drive Gear", "A heavy toothed gear from a Venture Co. shredder's drive, still "
      "slick with oil. Whoever built it knew their business.", "Stonetalon West", ["Venture Co. Shredder"], 5),
     "Gears From the Shredders",
     "The Venture Co. shredders tearing up western Stonetalon run on drive gears better than anything Tinker Nara "
     "can cast. He'd like some, and he'd like the shredders to stop working at the same time. Break the Venture "
     "Co. Shredders for their Shredder Drive Gears, then build a Steelbore Longrifle at your own bench to show him "
     "your hands are steady. A newcomer told him the shredders looked like logging machines from their world. "
     "Nara said they looked like scrap waiting to happen.",
     "Hit the legs first. A shredder that can't walk can't saw you in half.",
     "Good gears, and the rifle's true. The forest's a little quieter, too. Here's a schematic for you."),
    ("pq_woodworking_e1", "pt_freewind_wood", "woodworking", 31, ("wwx_sapglow_wand", 1, "Sapglow Wand"),
     ("pqi_bored_redwood", "Beetle-Bored Redwood", "A plug of redwood the bark beetles have hollowed into a "
      "perfect tube, polished inside by their chewing.", "Stonetalon West", ["Bark Beetle"], 6),
     "Redwood the Beetles Bore",
     "The bark beetles of western Stonetalon chew through redwood in perfect straight tunnels, and Woodwright "
     "Bloodhoof says a wand carved around one of those tunnels carries a spell twice as clean. He never cuts a "
     "living tree, but the beetles have no such rule. Take Beetle-Bored Redwood from the Bark Beetles in "
     "Stonetalon's west, and carve a Sapglow Wand at your own bench while you're at it. Bring both to him at the "
     "post.",
     "Shake the beetles out before you pack the wood. They keep chewing, and they're not fussy what.",
     "Straight tunnels, every one. The wand's good, and the next one will be better. Here's a schematic of mine."),
    ("pq_enchanting_e1", "kb_enchanter", "enchanting", 31, ("ench_bracer_wildheart", 1, "Enchant Bracer: Wildheart"),
     ("pqi_ring_wisp", "Ring Wisp Essence", "A faint glow caught in a stoppered vial, all that's left of a wisp "
      "from the Arathi stone rings. It hums at a pitch you feel in your teeth.", "Arathi Central", ["Ring Wisp"],
      6),
     "Essence of the Stone Rings",
     "The old stone rings of central Arathi draw wisps the way a candle draws moths, and Enchanter Vaelios wants "
     "what they leave behind. Ring Wisp Essence holds an enchantment longer than any dust he knows of. He suspects "
     "the stones are older than anybody thinks. Catch the Ring Wisps in central Arathi and stopper what's left of "
     "them, then make an Enchant Bracer: Wildheart at your own bench to prove your hands are steady enough for "
     "the essence.",
     "Stopper the vials quickly. Wisp essence wanders off if it's given half a chance.",
     "Every vial's still humming. The enchantment's good, too. Here's a formula that uses essence like this."),
    ("pq_runecrafting_e1", "uc_enchanter", "runecrafting", 31, ("rc_rune_atonement_2", 1, "Rune of Atonement"),
     ("pqi_venom_fetish", "Venomweaver Fetish", "A small fetish of bone and dried snake, painted with runes the "
      "Witherbark draw for their poisons.", "Arathi Central", ["Witherbark Venomweaver"], 5),
     "Runes the Trolls Draw",
     "The Witherbark venomweavers of central Arathi paint runes on their fetishes that Enchantress Maeve Dunmoor "
     "has never seen anywhere else. She wants to read them. Runecrafting borrows from everybody, she says, and "
     "the trolls have been drawing runes since before there were Forsaken to steal them. Take Venomweaver "
     "Fetishes from the trolls, and draw a Rune of Atonement at your own bench while you're at it. Bring both to "
     "her in the Magic Quarter.",
     "Don't lick your fingers after you've handled them. The paint's half venom.",
     "These are older than I thought, and the rune's good. I'll be reading these for weeks. Take this formula "
     "for your trouble."),
    # ------------------------------------------------------------------------------------------- around level 50
    ("pq_alchemy_e2", "pt_th_herbs", "alchemy", 50, ("alch_major_mana", 3, "Major Mana Potion"),
     ("pqi_moonlit_essence", "Moonlit Wisp Essence", "A stoppered vial of pale light from a Felwood wisp that "
      "hasn't been touched by the corruption. It smells faintly of rain.", "South Felwood", ["Moonlit Wisp"], 6),
     "The Clean Light of Felwood",
     "Not every wisp in Felwood has been corrupted, and Herbwarden Fenna Mossbrow says the clean ones are the most "
     "precious thing in the forest. Their essence purifies a potion the way nothing else can. The Timbermaw's "
     "shaman need mana potions that don't carry Felwood's taint with them. Gather Moonlit Wisp Essence from the "
     "wisps of southern Felwood, then brew Major Mana Potions at your own still. Bring both to her in the Hold.",
     "Be gentle with the wisps. They've survived the corruption this long, and they don't deserve your boots.",
     "Clean as rain. The shaman will drink these and feel nothing of Felwood. Here's a recipe that needs essence "
     "like this."),
    ("pq_blacksmithing_e2", "pt_th_forge", "blacksmithing", 52, ("blac_x29r_brace_55", 1, "Thorium Battle Brace"),
     ("pqi_fel_plate", "Fel-Forged Plate Shard", "A jagged shard of a felguard's armour, still warm and faintly "
      "green. The metal underneath the fel is very good.", "South Felwood", ["Felguard Sentry"], 5),
     "Plate Off the Felguard",
     "The felguard sentries in southern Felwood wear plate forged in fires no smith on this world could light. "
     "Forgekeeper Dunn Ironpelt wants to know what's under the fel. If the metal's as good as he thinks, he can "
     "burn the corruption out and work what's left. Take Fel-Forged Plate Shards from the Felguard Sentries, and "
     "make a Thorium Battle Brace at your own anvil while you're at it. Bring both to him in the Hold.",
     "Wear gloves when you carry them. Fel burns, and it doesn't stop burning just because the felguard's dead.",
     "Good metal under the green, just as I thought. The brace is fine work. Here's a pattern from the Hold's "
     "forge."),
    ("pq_jewelcrafting_e2", "pt_au_gems", "jewelcrafting", 50,
     ("jc_cut_luminous_cinder_agate", 2, "Luminous Cinder Agate"),
     ("pqi_crab_crystal", "Crab-Grown Crystal", "A crystal grown on the shell of a crab of the Celestial Expanse, "
      "clear and faintly blue. The crabs grow them the way other crabs grow barnacles.", "The Celestial Expanse",
      ["Crystal Crab"], 6),
     "Crystal Off a Crab's Back",
     "The crabs of the Celestial Expanse grow crystal on their shells, and Crystalwright Amma Fesk says it's the "
     "purest crystal in the sky. Aurelion's lifts could run on it for years if anybody bothered to collect it. "
     "She's decided you'll bother. Take Crab-Grown Crystal from the Crystal Crabs, and cut a pair of Luminous "
     "Cinder Agates at your own wheel while you're about it. Bring both to her in the city.",
     "Twist the crystal off, don't pry it. Prised crystal cracks, and the crab gets very upset.",
     "Clean breaks, every one, and the agates are well cut. The lifts will be very grateful. Here's a design of "
     "the city's."),
    ("pq_leatherworking_e2", "pt_gs_hide", "leatherworking", 52,
     ("p300_le_netherdrake_legs", 1, "Netherdrake Pants"),
     ("pqi_mistcoil_skin", "Mistcoil Python Skin", "A long shed skin from a python of the Middle Boughs, damp "
      "with mist and supple as silk.", "The Middle Boughs", ["Mistcoil Python"], 6),
     "Skins From the Mist",
     "The pythons of the Middle Boughs live in the mist that clings to the World Tree, and their skins stay "
     "supple long after they're shed. Hidewright Sen'jo says a lining of mistcoil skin turns ordinary leather "
     "into something a ranger can sleep in. Take Mistcoil Python Skin from the pythons in the Middle Boughs, and "
     "make a pair of Netherdrake Pants at your own bench while you're at it. Bring both to him at the "
     "settlement.",
     "Mistcoils drop from above. Look up before you step, and don't stop looking up after.",
     "Supple and still damp, just right. The pants are good, too. Here's a pattern from my own book."),
    ("pq_tailoring_e2", "pt_gs_cloth", "tailoring", 52, ("p300_ta_soulcloth_back", 1, "Soulcloth Cloak"),
     ("pqi_lichenwing_silk", "Lichenwing Silk", "A twist of silk spun by a lichenwing moth's caterpillar, green "
      "and soft and faintly luminous.", "The Middle Boughs", ["Lichenwing Moth"], 6),
     "Silk From the Lichenwings",
     "The lichenwing moths of the Middle Boughs spin a silk that glows faintly green, and Weaver Mazala says it "
     "takes an enchantment better than anything except the Silkwood's own. The Great Settlement's casters want "
     "cloaks lined with it. Take Lichenwing Silk from the moths, and sew a Soulcloth Cloak at your own needle "
     "while you're about it. Bring both to her at the settlement.",
     "Catch them gently. A crushed moth's silk is a ruined silk.",
     "Soft and still glowing. The cloak's fine work, and I'll line the next one with this. Here's a pattern for "
     "you."),
    ("pq_cooking_e2", "pt_au_cook", "cooking", 53, ("fishx_charred_lightning_eel", 3, "Charred Lightning Eel"),
     ("pqi_falls_eel", "Falls Eel Fillet", "A long fillet of eel from the falls of the Sunward Crown. It still "
      "tingles faintly when you touch it.", "The Sunward Crown", ["Falls Eel"], 6),
     "Eels From the Falls",
     "The eels of the Sunward Crown's falls carry a charge, and Cook Hamar Quill says that charge is what makes "
     "them worth eating. Charred Lightning Eel is a dish the Aetherians serve once a season, and the season's "
     "coming. Take Falls Eel Fillets from the eels in the Sunward Crown's pools, then cook the dish at your own "
     "fire. Bring both to him in Aurelion.",
     "Gloves, and rubber ones if you've got them. Falls eels bite with more than their teeth.",
     "Still tingling, and the char's perfect. The season's feast is saved. Here's a recipe of the city's for you."),
    ("pq_engineering_e2", "pt_gs_gems", "engineering", 53,
     ("eng_x16_gun_56_hunter_crit", 1, "Thorium Deadeye"),
     ("pqi_drone_spring", "Gear-Drone Mainspring", "A tightly wound mainspring from a scuttling gear-drone, still "
      "humming with stored tension. Nobody's sure who built the drones.", "The Middle Boughs",
      ["Scuttling Gear-Drone"], 5),
     "Springs From the Drones",
     "Gear-drones scuttle along the Middle Boughs doing nobody knows what, and Tinkerer Sprazzle says their "
     "mainsprings are the finest she's ever handled. The sky keeps dropping parts on the Great Settlement, and "
     "some of those parts walk. Break the Scuttling Gear-Drones for their mainsprings, and build a Thorium Deadeye "
     "at your own bench while you're at it. Bring both to her at the settlement.",
     "Don't unwind them. A loose mainspring takes fingers with it.",
     "Still wound, and the rifle's true. I'll take these apart tonight and find out who made them. Here's a "
     "schematic for you."),
    ("pq_woodworking_e2", "pt_gs_wood", "woodworking", 50, ("wwx_frostheart_bow", 1, "Frostheart Longbow"),
     ("pqi_rotheart_wood", "Rotheart Deadwood", "A length of hard dead wood from a treant the blight finally "
      "killed. The rot's gone, and what's left is iron hard.", "The Middle Boughs", ["Rotheart Treant"], 5),
     "A Bow From a Dead Treant",
     "The Rotheart Treants of the Middle Boughs are dying of the blight, and Carver Hekta says it's a mercy to "
     "finish them. What's left once the rot's burned out is deadwood as hard as iron, and Hekta never cuts the "
     "living tree, only what it drops. Take Rotheart Deadwood from the treants, and carve a Frostheart Longbow at "
     "your own bench while you're at it. Bring both to him at the settlement.",
     "Burn the rot off before you carry it. Blight spreads, and it doesn't care that it's in a pack.",
     "Clean deadwood, hard as stone. The bow's good, and the next one will be made of this. Here's a schematic of "
     "mine."),
    ("pq_enchanting_e2", "pt_au_cloth", "enchanting", 50,
     ("ench_weapon_superior_battlemage", 1, "Enchant Weapon: Superior Battlemage"),
     ("pqi_gold_mote", "Gold Wisp Mote", "A mote of golden light from a wisp of the Sunward Crown, warm as "
      "sunshine and nearly as hard to hold.", "The Sunward Crown", ["Gold Wisp"], 6),
     "Motes of the Sunward Crown",
     "The gold wisps of the Sunward Crown drift through the sunlight and gather it, and Weaver Sennet Clay says "
     "their motes take an enchantment like nothing else in the sky. Aetherian cloth needs a steady hand, and so do "
     "wisps. Catch the Gold Wisps for their motes, and make an Enchant Weapon: Superior Battlemage at your own "
     "bench while you're at it. Bring both to her in Aurelion.",
     "Hold the motes in a closed fist. They'll drift back toward the sun if you let them.",
     "Warm as noon, and the enchantment's well made. The looms will glow with this. Here's a formula of the "
     "city's."),
]


# ------------------------------------------------------------------------------------- runecrafting catches up
# Kyle: "Yeah we can let runecrafting catch up." Its three old teachers were full, so these come from the two new ones
# (tools/build_runecrafting_trainers.py).
QUESTS += [
    ("pq_runecrafting_6", "pt_freewind_runes", "runecrafting", 35, ("rc_rune_lingering_2", 1, "Rune of Lingering"),
     "Runes for the Lift Posts",
     "The posts that hold Freewind's lift ropes are carved with runes that keep the wood from splitting in the "
     "heat, and Runecarver Sakima Stonehollow recarves them every season. He's fallen behind, because the sun on "
     "the mesas has been fiercer than anyone remembers. A Rune of Lingering keeps a carving's strength in the wood "
     "long after the carver's gone. He wants one drawn at your own bench, so he can see whether your hand is "
     "steady enough to help. If it is, he'll stop working through his meals.",
     "Draw it slowly and let each line dry. A lingering rune that's rushed doesn't linger long.",
     "Every line's dry and clean. The posts will hold another season with this on them. Here's a formula I "
     "carved myself."),
    ("pq_runecrafting_7", "pt_au_runes", "runecrafting", 52, ("rc_rune_overload_3", 1, "Greater Rune of Overload"),
     "A Ward That Holds the Surge",
     "When a storm rolls through Aurelion, the city's crystals drink the lightning, and sometimes they drink too "
     "much. Runewright Teodra Halvane draws the wards that bleed off the surge before a crystal cracks. A Greater "
     "Rune of Overload is the heart of those wards. She wants one drawn at your own bench, because the next storm "
     "is coming and she can't draw them fast enough. A newcomer told her it sounded like a fuse box, and she's "
     "been trying to work out what a fuse is ever since.",
     "Close the rune before you lift your hand. An open overload rune's an invitation to the lightning.",
     "Closed and clean. The next storm will bleed off into this instead of a crystal. Take this formula, it's one "
     "of the city's."),
]
ERRANDS += [
    ("pq_runecrafting_e2", "pt_au_runes", "runecrafting", 50, ("rc_rune_ink_illusion", 3, "Illusion Rune Ink"),
     ("pqi_ward_cinder", "Ward-Spark Cinder", "A cinder of blue light left behind by a ward-spark, still flickering "
      "in the shape of a rune nobody's drawn in centuries.", "The Celestial Expanse", ["Ward-Spark"], 6),
     "Sparks of the Old Wards",
     "The ward-sparks of the Celestial Expanse are what's left of wards drawn long before Aurelion rose, and "
     "Runewright Teodra Halvane says they still remember the shapes they were drawn in. Their cinders flicker in "
     "runes she's never seen. She wants to read them, and she wants ink good enough to copy them with. Collect "
     "Ward-Spark Cinders from the sparks in the Expanse, then mix Illusion Rune Ink at your own bench. Bring both "
     "to her in the city.",
     "Catch them in the dark of a cloud if you can. In full sun the runes are too faint, and you'll miss them.",
     "Look at that one, it's a ward I've only read about. The ink's good too. Here's a formula from the city's "
     "oldest book."),
]


#: a last line for the descriptions that run short of Kyle's five sentences
CODA = {
    "pq_blacksmithing_4": "He's left a space on his rack for them, just in case.",
    "pq_leatherworking_4": "He swears the silverback's never woken yet, which is either a good sign or a bad one.",
    "pq_tailoring_1": "The watch changes at dusk, and he'd like to have something to hand them when it does.",
    "pq_tailoring_2": "The next new moon isn't far off, and the priestesses have noticed.",
    "pq_cooking_1": "The braves have already started eyeing the pot.",
    "pq_cooking_2": "The boats come in at sundown, and the fishers won't wait their turn.",
    "pq_cooking_4": "He's already cracked one to show you, and it filled a whole pan.",
    "pq_engineering_3": "The next flight leaves when the wind drops, and nobody wants to ride it squinting.",
    "pq_engineering_4": "So far the climbers have only poked it with a stick, and it hummed louder.",
    "pq_woodworking_1": "He's tested the last one by throwing it in the trough, and it floated, so he's satisfied.",
    "pq_woodworking_2": "Her own lances hang on the wall behind her, each one with a Sentinel's name burned into it.",
    "pq_enchanting_2": "The next patrol leaves at midnight, which is when the dead prefer to work.",
    "pq_enchanting_3": "He looks at the air around him as if it might answer. So far it never has, and he's not sure "
                       "whether that's a relief.",
    "pq_enchanting_1": "The class meets at dusk, and he's promised them a demonstration.",
    "pq_blacksmithing_5": "He's already promised the hunter, so he'd rather not be made a liar.",
    "pq_tailoring_5": "The ogres come at dawn as often as not, and the shaman will want it by then.",
    "pq_runecrafting_4": "He's set a fresh pot of ink beside the bench, and he isn't touching it himself.",
    "pq_blacksmithing_6": "Her own hauberks hang along the forge wall, every one of them scorched and still whole.",
    "pq_jewelcrafting_6": "The choosing's at the next full moon, and the Hold's already arguing about who'll win.",
    "pq_leatherworking_6": "The runner's waiting by her bench, hopping from foot to foot. Every so often he looks "
                           "at the tunnel mouth as if a message might come out of it without him.",
    "pq_tailoring_6": "He keeps a bucket of water by his bench whenever she visits, just in case.",
    "pq_cooking_6": "The feast is close, and the lobsters seem to know it.",
    "pq_blacksmithing_7": "He's kept the forge hot all morning, waiting to see whether you'll turn up.",
    "pq_jewelcrafting_7": "The healer's shift ends at the next bell, and Ulfa wants the ring waiting when it does.",
    "pq_cooking_7": "The bell's not far off, and the deep crew don't wait for stragglers.",
    "pq_woodworking_7": "He's got a stack of cracked ones in the corner to prove it.",
    "pq_enchanting_7": "The helm's due any day, and she'd like the enchantment ready before it arrives.",
    "pq_leatherworking_e1": "She's already cleared a rack for the hides.",
    "pq_tailoring_e1": "She's kept a bag lined with lead for the purpose, and she'd like it back.",
    "pq_cooking_e1": "The watch has been promised chili tonight, and they won't take a promise kindly broken.",
    "pq_woodworking_e1": "He's got a piece of it on his bench already, and it whistles when the wind blows through.",
    "pq_enchanting_e1": "He's asked three apprentices already, and all three came back with empty vials.",
    "pq_leatherworking_e2": "He's got a scrap of it on his bench, and it hasn't dried out in a month.",
    "pq_tailoring_e2": "She's already got a cloak on the table waiting for its lining.",
    "pq_cooking_e2": "He's been sharpening his knives all week in anticipation.",
    "pq_woodworking_e2": "He says the tree would want them finished, and he's never been wrong about the tree.",
    "pq_enchanting_e2": "She keeps a jar of them by her loom, and it's nearly empty.",
    "pq_engineering_e2": "She's got one in a jar on her bench, and it's still trying to walk.",
    "pq_enchanting_6": "She's tried the last one on a passing bird, and the bird wasn't impressed.",
    "pq_enchanting_4": "Without it the looms sit idle, and an idle loom in Aurelion is something the city notices.",
}
