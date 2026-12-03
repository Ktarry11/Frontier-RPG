"""
The crafting specialisations' masters and quest chains (stage 3). Text only; tools/build_specialisation_quests.py checks
and writes it, and world/quest_dialogue_specialisations.py holds the choosing conversations.

Kyle, 2 Dec 2026: "Do 3 quests per chain. Woodworking can be in Astranaar. open world only". One master per trade, a new
named NPC, each standing beside that trade's trainer:
  blacksmithing  Orgrimmar, by the forge         Master Smith Durzak Embermaul
  leatherworking Freewind Post                   Hidewright Nahima Dawnmane
  tailoring      Undercity, the market weavers   Weavemistress Perrine Mortlake
  alchemy        Undercity, the apothecaries     Distiller Alaric Wymond
  engineering    Steamwheedle Port               Chief Engineer Pazzle Coilgrin
  woodworking    Astranaar                       Master Woodwright Aerendil Thornvale
  jewelcrafting  Booty Bay                       Joris Vermeulen, a jeweller from Antwerp (Earthborn)
Each specialisation's chain, levels 40 to 43:
  1. the master's test: craft a piece of the trade (requires the trade at 225, level 40, no specialisation yet; the
     trade's first quests exclude each other, so taking one closes the others);
  2. the specialist's errand: a 40-45 zone in the open world, a drop off its ordinary creatures;
  3. the choosing: a conversation; turning it in makes you that specialist and the master hands over the first plans.
Plus one repeatable switch quest per specialisation (level 45): one errand and one conversation, paid for in gold.
Natives call transplants newcomers; the Earthborn say Earth. No dashes, no one- or two-word sentences, contractions.
"""

# ------------------------------------------------------------------------------------------------------------------
# the masters: npc_id -> (trade, name, zone name, x, y, race, gender, variant, greeting)
# ------------------------------------------------------------------------------------------------------------------
BS, LW, TL, AL, EN, WW, JC = ("spm_smith", "spm_hide", "spm_weave", "spm_distil", "spm_engineer", "spm_wood",
                              "spm_jewel")
MASTERS = {
    BS: ("blacksmithing", "Master Smith Durzak Embermaul", "Orgrimmar", 25, 97, "orc", "male", 20,
         "Every smith in this city can make a sword. I'm here for the ones who want to make the same sword better "
         "than anybody alive, every time."),
    LW: ("leatherworking", "Hidewright Nahima Dawnmane", "Freewind Post", 87, 93, "tauren", "female", 14,
         "The Needles hang everything out to dry, hides and people both. Sit if you like. A crafter who's in a "
         "hurry ruins good leather."),
    TL: ("tailoring", "Weavemistress Perrine Mortlake", "Undercity", 112, 69, "forsaken", "female", 22,
         "I sewed shrouds for a living once, before I needed one. These days I teach the living to do better work "
         "than the dead, and they rarely manage it."),
    AL: ("alchemy", "Distiller Alaric Wymond", "Undercity", 176, 133, "forsaken", "male", 26,
         "Mind the copper still, it bites. If you've come about the masters' work, you'll find me more patient "
         "than the Society, and a good deal less interested in plague."),
    EN: ("engineering", "Chief Engineer Pazzle Coilgrin", "Steamwheedle Port", 32, 17, "goblin", "female", 11,
         "Two schools, one workshop, and a fire bucket by every bench. Pick a side when you're ready, and not a "
         "minute before."),
    WW: ("woodworking", "Master Woodwright Aerendil Thornvale", "Astranaar", 76, 74, "night_elf", "male", 6,
         "The forest gives us wood whether we deserve it or not. A master's job is to make sure we deserve it."),
    JC: ("jewelcrafting", "Joris Vermeulen", "Booty Bay", 24, 26, "human", "male", 23,
         "Twenty years cutting diamonds in Antwerp, and now I cut stones that glow. Come in, and don't lean on the "
         "glass."),
}

#: the 40-45 errand zones (all open world, none hidden)
TANARIS, ABYSSAL, HIGHWILD, ROOTWATER, BOUGHS, STV_S = ("Northern Tanaris", "The Abyssal Sands",
                                                       "The High Wilderness", "Rootwater Isle", "The Lower Boughs",
                                                       "Southern Stranglethorn")

LV_TEST, LV_ERRAND, LV_CHOICE, LV_SWITCH = 40, 42, 43, 45

# ------------------------------------------------------------------------------------------------------------------
# One entry per specialisation. Keys:
#   test    (recipe id, count, label)               the master's test, a CRAFT objective
#   errand  (item id, item name, item description, zone, [creatures], count)
#   reward  the first exclusive, handed over as plans when the choosing is turned in
#   quests  the three titles and texts, then the switch quest's
# ------------------------------------------------------------------------------------------------------------------
SPECS = {}


def spec(sid, master, test, errand, reward, chain, switch):
    SPECS[sid] = dict(master=master, test=test, errand=errand, reward=reward, chain=chain, switch=switch)


# ================================================================================================== BLACKSMITHING
spec("armorsmith", BS,
     ("bs300_bloodiron_waist", 1, "Bloodiron Girdle"),
     ("spq_ogre_plate", "Dented Ogre Plate",
      "A slab of salvaged plate hammered flat by an ogre and bent back into a breastplate. The dents tell you "
      "exactly where it failed.", HIGHWILD, ["Gordunni Brute", "Gordunni Mauler"], 6),
     "spx_armorsmith_chest_45_0",
     [("The Girdle Test",
       "Master Smith Durzak Embermaul doesn't take students who can't close a buckle. He wants a Bloodiron Girdle "
       "from your own anvil, and he'll judge it by whether it bends when a grown orc sits down in it. A girdle "
       "looks like a small piece, but it carries the weight of everything bolted above it. Armour that sags at "
       "the waist lets a blade in under the ribs, and he's buried warriors who learned that the slow way. The "
       "forge here is hot enough for bloodiron if you keep the bellows going. Make it, then bring it to him.",
       "Bloodiron first, then armour. A girdle shows me your rivets, and rivets don't lie about who made them.",
       "Good rivets, and the plates overlap the right way. You'd be surprised how many smiths put them on "
       "backwards and wonder why their customers bleed. Now let's see if you can learn from somebody else's "
       "mistakes."),
      ("What the Ogres Wear",
       "The Gordunni ogres in the High Wilderness strip plate off the dead and hammer it onto themselves, and "
       "they hit hard enough to test every seam. Durzak wants that plate. Every dent in it's a lesson somebody "
       "paid for, and an armorsmith reads a broken breastplate the way a scout reads tracks. Brutes and maulers "
       "wear the heaviest of it around the Gordunni Outpost. Pull Dented Ogre Plate off them and carry it back "
       "to Orgrimmar. The master will lay it out on the floor by the forge and walk you through every place it "
       "gave way.",
       "Don't bring me the clean pieces. I want the ones that look like a kodo stood on them.",
       "Look at this one. The blow came in from the side, and the rivet line opened like a seam on a sack. Every "
       "piece of plate you ever make, you'll think about where it opens."),
      ("The Armorsmith's Oath",
       "The plate is laid out in rows on the forge floor, and Durzak has sat down beside it. He isn't going to "
       "hand you the trade's secrets without talking first. An armorsmith gives up the swords and the clever "
       "work, he says, and spends a life making sure other people come home. Ask him what that costs and what it "
       "gives back. When you're done, he'll ask whether you'll take it up.",
       "Take a seat. Nobody becomes an armorsmith standing up, and you're going to have questions.",
       "Then it's done. You're an armorsmith, and these are the first plans I give every one of mine. Make it "
       "heavier than you think it needs to be, then make it lighter until it fits.")],
     ("The Armorsmith's Way Back",
      "You've worked another path at the anvil, and now you want the shield wall back. Durzak will take you, but "
      "only if you bring him fresh plate off the Gordunni in the High Wilderness and prove you still read a dent "
      "properly. Coming back costs gold, the same as leaving did. He doesn't pretend that's fair. It just keeps "
      "smiths from changing their minds every season.",
      "Back for the plate, are you? Bring me ogre steel and we'll talk about whether you meant it.",
      "Welcome back to the wall. Your old plans are good again, and so are your rivets."))

spec("weaponsmith", BS,
     ("bs_iron_2h_sword", 1, "Iron Claymore"),
     ("spq_sandfury_axehead", "Sandfury Axe Head",
      "A thrown axe head of hammered bronze, balanced so far forward it wants to spin. The edge has been "
      "sharpened so often the metal's gone thin.", TANARIS, ["Sandfury Axethrower"], 6),
     "spx_weaponsmith_main_hand_45_0",
     [("A Plain Blade",
       "Durzak hands every would-be weaponsmith the same first job, and it's an insult on purpose. He wants an "
       "Iron Claymore, the sword apprentices make in their second season. There's nothing to hide behind in a "
       "plain blade, he says. If the edge wanders or the tang's too thin, he'll know it from across the room. "
       "Make it straight, make it true, and carry it to him by the Orgrimmar forge. He'll swing it once before "
       "he says anything at all.",
       "You heard me right, a claymore. Yes, the beginner's sword. Make me a beginner's sword with no beginner in it.",
       "It's dead straight. The balance sits a hand above the guard, which is where it belongs. Most smiths your age can't "
       "make something this plain without making it bad."),
      ("The Thrower's Balance",
       "The Sandfury trolls of Northern Tanaris throw axes that come back around if they miss, and nobody in "
       "Orgrimmar has worked out how. Durzak wants to know. A weaponsmith learns as much from an enemy's weapon "
       "as from his own, and the Sandfury have been perfecting this one for longer than the city has stood. "
       "Their axethrowers carry the heads loose in their belts around Zul'Farrak's ruins. Bring back Sandfury Axe "
       "Heads and he'll cut one open to see where the weight hides.",
       "Watch their hands when they throw. If you've seen the trick before you take the axe, tell me that too.",
       "Lead, poured into a hollow behind the beard of the blade. It's clever, and it's cruel too, because it makes the edge "
       "brittle after a season. That's the trade in one axe head."),
      ("The Weaponsmith's Oath",
       "Durzak has the Sandfury axe heads cut open on the bench beside a claymore he made when he was young. A "
       "weaponsmith, he says, makes the thing that ends the argument, and that's never a small thing to make. "
       "He'll talk you through what the path gives up and what it asks. Then he'll ask whether you want to spend "
       "your life on the edge.",
       "Pull up a stool. Before I teach you to make killing easier, you'll hear why I still do it.",
       "Then you're a weaponsmith. These plans are your first sword of the trade, and every edge you put on it "
       "will bite a little deeper than anybody else's.")],
     ("The Weaponsmith's Way Back",
      "Another path took you from the edge, and now you want it back. Durzak's price is the same as ever: Sandfury "
      "axe heads from Northern Tanaris, and gold for the guild's books. A weaponsmith who forgets how a blade "
      "balances shouldn't be making them, so he checks before he lets you near his plans again. The trip's short "
      "if you still know how the trolls throw.",
      "Back to swords? Bring me Sandfury steel, and show me you haven't forgotten where the weight goes.",
      "There's the hand I remember. Your edges are yours again."))

spec("spellforger", BS,
     ("bs_runed_truesilver_rod", 1, "Runed Truesilver Rod"),
     ("spq_sunstone_core", "Sunstone Core",
      "A fist-sized stone that's still warm long after the elemental around it has gone. Light pools in its "
      "facets and doesn't leave.", TANARIS, ["Sunstone Elemental"], 5),
     "spx_spellforger_chest_45_0",
     [("Silver That Listens",
       "Durzak keeps one corner of the forge for a smaller fire, and that's where spellforgers learn. Their work "
       "is plate and mail for casters, warded and runed so it carries a spell instead of fighting it. The first "
       "test is a Runed Truesilver Rod, the same rod enchanters use, because a smith who can't make silver hold a "
       "rune won't make armour that does. A newcomer from your world once told him it was like wiring a house. "
       "He didn't understand a word of it, but he liked her rods. Make one and bring it to him.",
       "Truesilver's soft and proud. Push it too hard and the runes slide right off.",
       "The runes sit flat and they've taken the heat without wandering. That's good work. Plate's harder, but this is where "
       "it starts."),
      ("Light That Stays",
       "The Sunstone elementals that walk the Bonefields of Northern Tanaris are made of stone that drinks "
       "sunlight and keeps it. Spellforgers want the cores. Ground into the flux, a Sunstone Core lets a rune "
       "hold its shape in steel that would otherwise reject it. Durzak has used the last of his, and the caravans "
       "won't bring more while the road's this dangerous. Break a few elementals open and bring him their cores, "
       "still warm.",
       "Don't drop them in water. One of my apprentices did, and we were finding glass in the forge for a month.",
       "Still warm, all of them. You can feel the light trying to get out. That's what a spellforger works with: "
       "things that want to be something else."),
      ("The Spellforger's Oath",
       "Durzak has set the Sunstone cores in a ring around the small fire, and their light makes the corner look "
       "like a temple. A spellforger, he says, works for the casters who hold the line behind the warriors, the "
       "shaman and the paladins and the ones in mail who heal. He'll tell you what that asks of a smith, and why "
       "most of them turn it down. Then he'll ask whether you're one of the few.",
       "Sit where the light's good. You'll want to see my face when I tell you why I chose this.",
       "It's done now. You're a spellforger. These plans are your first warded plate, and the light in it will carry "
       "better for you than for anyone else.")],
     ("The Spellforger's Way Back",
      "You left the small fire for other work, and now you want the runes back. Durzak asks for fresh Sunstone "
      "cores from Northern Tanaris and the guild's fee in gold. Runes are jealous of the hands that make them, he "
      "says, and the cores remind them of you. It's a short trip if you remember where the elementals walk.",
      "Missed the light, did you? Fetch me cores and we'll see if the runes still know you.",
      "They know you. The small fire's yours again."))

# ================================================================================================= LEATHERWORKING
spec("scaleworker", LW,
     ("p300_le_hydra_feet", 1, "Hydra Boots"),
     ("spq_basilisk_scale", "Sun-Hardened Scale",
      "A basilisk scale baked by years of desert sun until it rings like a bell when you tap it. It's lighter "
      "than it has any right to be.", TANARIS, ["Sunbleached Basilisk"], 8),
     "spx_scaleworker_chest_45_0",
     [("Boots That Bend",
       "Hidewright Nahima Dawnmane teaches mail the old tauren way, scale by scale on a leather backing. She "
       "wants to see Hydra Boots from your own needle first. Mail boots are the hardest piece to get right, she "
       "says, because the ankle has to bend a thousand times a day and the scales mustn't gap when it does. Make "
       "a pair that walks. Bring them to her at Freewind Post and she'll put them on and climb the lift ropes to "
       "see.",
       "Overlap your scales like roof shingles. Rain runs off a roof, and arrows don't do much better.",
       "They walk, and the ankle doesn't gap. That's what I wanted. I climbed the whole rope in them, and my feet didn't argue "
       "once."),
      ("Scales the Sun Made",
       "The basilisks of Northern Tanaris lie in the sun so long their scales harden like fired clay. Nahima "
       "calls them the best mail the desert gives away free. A Sun-Hardened Scale rings when you tap it, and it "
       "turns a blade without the weight of iron. Hunt the Sunbleached Basilisks along the Caravan Road and the "
       "Bonefields and bring back their scales. Don't look them in the eye for long, she adds, and she isn't "
       "joking.",
       "Their stare slows you. Keep moving and keep your eyes on their feet, and don't look at their faces.",
       "Listen to that ring. A scaleworker can hear a good scale before she sees it, and every one of these "
       "sings."),
      ("The Scaleworker's Way",
       "Nahima has the basilisk scales laid out on a hide in the sun, sorted by the note they ring. A "
       "scaleworker, she says, makes the armour that hunters and shaman live in, light enough to run and hard "
       "enough to stand. She'll talk through what the path asks and what it gives back. Then she'll ask whether "
       "you want to spend your days listening to scales.",
       "Sit on the hide, it's warm. Mail's a quiet craft, and we should start this quietly.",
       "Then you're a scaleworker. Here's the first pattern I give anyone who chooses it, and every scale you set "
       "will hold a little harder than another crafter's would.")],
     ("The Scaleworker's Way Back",
      "You put the scales down for other leather, and now you're back at Freewind Post asking for them. Nahima "
      "wants fresh Sun-Hardened Scales from the basilisks of Northern Tanaris, and the gold the guild asks of "
      "anyone who changes paths. She says a scaleworker's ear goes dull without practice. The basilisks will "
      "sharpen it.",
      "Your ear's gone dull. Go and listen to some basilisks and come back when it rings.",
      "That's the ear I remember. The scales are yours again."))

spec("tribal", LW,
     ("lw_stonebound_vest", 1, "Stonebound Vest"),
     ("spq_ironfur_mane", "Ironfur Mane",
      "A thick hank of mane off an ironfur bear, coarse as wire and dark with the forest's oils. It holds a knot "
      "better than any thread.", HIGHWILD, ["Ironfur Bear"], 6),
     "spx_tribal_chest_45_0",
     [("The Stonebound Vest",
       "Tribal leatherwork is older than Thunder Bluff, Nahima says, older than the tauren themselves. It's "
       "leather made for druids and hunters who live in it, worked with charms and knots that remember the "
       "animal it came from. She wants to see a Stonebound Vest from your own hands before she teaches you any of "
       "that. A tribal crafter needs to know plain leather first. Make one, and bring it to her at Freewind "
       "Post.",
       "Work the hide with the grain, never against it. The animal knew which way it bent, and you don't yet.",
       "You worked with the grain all the way through. That's rarer than you'd think. Some crafters fight the "
       "leather their whole lives."),
      ("The Ironfur's Mane",
       "The great bears of the High Wilderness grow a mane so coarse the Woodpaw gnolls use it for bowstring. "
       "Nahima wants it for knots. A tribal crafter stitches charms into the seams of every piece, and the "
       "charms only hold if the knot does. Hunt the Ironfur Bears in the Aspen Descent and the Lower Wilds and "
       "cut away their manes. She'll teach you the first knot when you're back, the one her grandmother taught "
       "her on the plains of Mulgore.",
       "Thank the bear when it's done. It sounds foolish until you've worked leather from a bear you didn't "
       "thank.",
       "Coarse and dark, just as it should be. Hold it like this, and loop it twice. That's the first knot. Your "
       "hands will remember it before your head does."),
      ("The Tribal Way",
       "Nahima has knotted a strand of ironfur mane into a charm and hung it on the post above her. Tribal work, "
       "she says, is a promise between the crafter, the animal and the person who'll wear it. She'll explain "
       "what it asks of you and why the old ways still matter in a world that keeps changing under everyone's "
       "feet. Then she'll ask whether you'll carry them.",
       "Sit under the charm. My grandmother said a promise made under a knot doesn't slip.",
       "It's done, and the knot held. You're a tribal leatherworker. Here's your first pattern, and the leather "
       "will give you a little more of itself than it gives anyone else.")],
     ("The Tribal Way Back",
      "You left the old ways for other work, and now you want them back. Nahima will take you, but she wants "
      "fresh ironfur mane from the High Wilderness, and the guild's fee in gold. A knot you haven't tied in a "
      "season comes undone, she says. Retie it before you ask the leather to remember you.",
      "Your knots have gone loose. Bring me mane and we'll tie them tight again.",
      "Tight as ever. The old ways are yours again."))

spec("elemental", LW,
     ("p300_le_hydra_back", 1, "Hydra Cloak"),
     ("spq_salt_hide", "Salt-Cured Kodo Hide",
      "A kodo hide cured stiff by the salt of the sinkholes it fell into. It barely warms when you hold it to a "
      "flame.", ABYSSAL, ["Pitfall Kodo"], 6),
     "spx_elemental_chest_45_0",
     [("A Cloak Against the Weather",
       "Elemental leatherworkers make armour that turns fire, frost and storm. Nahima says it starts with a "
       "cloak, because a cloak is what everyone reaches for when the weather turns. She wants a Hydra Cloak from "
       "your needle, cut wide enough to wrap and tight enough to keep the wind out. A newcomer once showed her a "
       "rain jacket from your world, made of something like glass spun into thread. She's still annoyed she "
       "can't make one. Bring the cloak to her at Freewind Post.",
       "Wide at the hem and tight at the throat. Weather comes in from the bottom and the top, and it doesn't knock.",
       "Tight at the throat, wide at the hem. If I stood in a storm in this, I'd stay dry from the shoulders "
       "down. That's all a cloak owes anybody."),
      ("Salt From the Sinks",
       "The kodo that wander the Abyssal Sands fall into the sinkholes more often than they should, and the salt "
       "at the bottom cures their hides where they lie. Nahima says salt-cured hide is the best base an "
       "elemental crafter can ask for, because it barely takes heat and it shrugs off cold. Hunt the Pitfall "
       "Kodo across the Sands and bring back their Salt-Cured Kodo Hides. Watch your feet out there. The ground "
       "falls in without warning.",
       "Test every step before you trust it. The Sands eat the careless, and they're not fussy about kodo or people.",
       "Hold your torch to it. See how it barely warms? That's salt and sun and a long fall. Put a ward on "
       "leather like this and fire just gives up."),
      ("The Elemental Way",
       "Nahima has stretched one of the salt-cured hides on a frame over the fire, and it isn't scorching. An "
       "elemental crafter, she says, makes the armour people wear into places that should kill them. She'll "
       "talk through what that asks and why it's lonely work. Then she'll ask whether you want to spend your "
       "life arguing with the weather.",
       "Sit by the frame. Watch the hide while we talk, and you'll see why I chose this.",
       "Then you're an elemental leatherworker. Here's your first pattern, and every piece you make will turn "
       "the weather a little harder than it should.")],
     ("The Elemental Way Back",
      "You put down the weather-work for other leather, and you're back at Freewind Post wanting it again. "
      "Nahima asks for fresh salt-cured hides from the kodo of the Abyssal Sands and the guild's fee in gold. A "
      "crafter who's lost the feel for wards should get it back on leather that forgives mistakes.",
      "Missed the storms, did you? Bring me hides from the Sands and we'll see.",
      "Your wards are as good as they were. The weather's yours to argue with again."))

# ===================================================================================================== TAILORING
spec("moonweaver", TL,
     ("tail_bolt_runecloth", 2, "Bolt of Runecloth"),
     ("spq_silkwood_thread", "Silkwood Thread",
      "A skein of spider silk from the Silkwood, pale as moonlight and stronger than wire. It glows faintly in "
      "the dark.", BOUGHS, ["Silkwood Weaver"], 8),
     "spx_moonweaver_chest_45_0",
     [("Cloth Before Craft",
       "Weavemistress Perrine Mortlake says a moonweaver is a tailor who respects the bolt more than the garment. "
       "Their gift is cloth itself, more of it and finer, from the same thread. She wants two Bolts of Runecloth "
       "woven by your own hand before she'll teach you anything. A bolt shows every lazy pass of the shuttle, "
       "she says, and she means to see yours. Bring them to her among the market weavers of Undercity.",
       "Keep your tension even from edge to edge. A bolt that puckers is a bolt that's lying to you.",
       "Even tension, and the edges run true. The dead taught me patience, but I didn't expect it from somebody "
       "still breathing."),
      ("Silk Under the Canopy",
       "The spiders of the Silkwood on the World Tree's lower boughs spin a thread that catches what little "
       "moonlight reaches them and keeps it. Perrine has wanted that silk for years, and the Undercity's "
       "merchants won't climb for it. Hunt the Silkwood Weavers in the Lower Boughs and bring back skeins of "
       "Silkwood Thread. Moonweavers start with thread like this, she says, because it shows you what cloth "
       "could be if it tried.",
       "The webs are sticky and the drops are long. Mind both, or you'll be the one wrapped in silk.",
       "In the dark it's like holding a candle. Imagine a robe of this. That's what a moonweaver dreams about, "
       "and some of us live to make one."),
      ("The Moonweaver's Choice",
       "Perrine has hung a skein of the silk over a lamp she's blown out, and it glows on its own. A moonweaver, "
       "she says, gives up the dramatic robes and spends a life on the cloth underneath them. She'll tell you "
       "what that's worth and why so few tailors want it. Then she'll ask whether you'll take it.",
       "Sit by the silk. It's the only light I need, and I'd rather talk by it.",
       "It's done now. You're a moonweaver. Here's your first pattern, and every bolt you weave will stretch a little "
       "further than anyone else's.")],
     ("The Moonweaver's Way Back",
      "You left the bolt for other tailoring, and now you want the moonlight back. Perrine asks for fresh "
      "Silkwood thread from the Lower Boughs and the guild's fee in gold. She doesn't trust a moonweaver who "
      "hasn't touched good silk in a season. The spiders will remind your hands.",
      "Your fingers have forgotten. Climb back into the Silkwood and let the spiders teach them what they've lost.",
      "There it is. The bolt's yours again."))

spec("shadowweaver", TL,
     ("p300_ta_shadowsilk_head", 1, "Shadowsilk Hood"),
     ("spq_grave_salt_shroud", "Grave-Salt Shroud",
      "A scrap of burial cloth from a revenant that walked out of the salt, stiff with crystals. It's colder "
      "than the air around it.", ABYSSAL, ["Saltbone Revenant"], 6),
     "spx_shadowweaver_chest_45_0",
     [("A Hood for the Dark",
       "Shadowweavers make cloth for warlocks and priests of the shadow, and Perrine Mortlake is the best of "
       "them in Undercity. Her first test is a Shadowsilk Hood. A hood frames a caster's face, she says, and a "
       "caster who works in shadow needs one that hides as much as it shows. Make it, and make the hem fall "
       "right. Then bring it to her at the market weavers.",
       "Cut the cowl deep. Nobody who works with shadow wants their eyes seen while they're doing it.",
       "Deep enough that I couldn't see your eyes when you held it up. That's the first thing a "
       "shadowweaver learns."),
      ("Shrouds From the Salt",
       "Something in the Abyssal Sands wakes the dead who fell into its sinkholes, and they walk back out in "
       "their shrouds, crusted with salt. Perrine wants those shrouds. Cloth that's been worn by the dead, she "
       "says, holds shadow the way a sponge holds water. Hunt the Saltbone Revenants across the Sands and bring "
       "back their Grave-Salt Shrouds. She's not sentimental about it. They were cloth before they were "
       "shrouds, and they'll be cloth again.",
       "They won't thank you for it, but they won't need it either. Bring me every scrap you can.",
       "Cold as a crypt, all of them. I was buried in something like this once, so I know good grave-cloth when "
       "I touch it."),
      ("The Shadowweaver's Choice",
       "Perrine has laid the shrouds out on her table, and the lamps on either side of it burn a little lower "
       "than they should. A shadowweaver, she says, makes the cloth that lets people walk into the dark and come "
       "back. She'll tell you what that asks and what it does to a tailor over time. Then she'll ask whether you "
       "want it.",
       "Sit, and don't mind the lamps. They always dim when the good cloth's out.",
       "Then you're a shadowweaver. Here's your first pattern, and the shadow in every piece you make will "
       "answer a little faster than it should.")],
     ("The Shadowweaver's Way Back",
      "You left the dark cloth for other tailoring, and now you want it back. Perrine asks for fresh shrouds from "
      "the revenants of the Abyssal Sands and the guild's fee in gold. Shadow forgets a tailor who walks away, "
      "she says, and grave-cloth is the quickest way to remind it.",
      "The dark's forgotten you. Go and bring me something that was buried, and it'll remember.",
      "The dark remembers you. The shadow's yours again."))

spec("spellweaver", TL,
     ("p300_ta_starweave_chest", 1, "Starweave Robe"),
     ("spq_glimmerwing_dust", "Glimmerwing Dust",
      "A pinch of the shimmering dust off a glimmerwing moth's wings. It drifts upward when you open your hand.",
      BOUGHS, ["Glimmerwing Moth"], 8),
     "spx_spellweaver_chest_45_0",
     [("The Starweave Robe",
       "Spellweavers make robes for mages, cloth that carries fire, frost and arcane without burning, freezing or "
       "fraying. Perrine wants a Starweave Robe to start, the robe every apprentice mage dreams of owning. A "
       "robe is all seams, she says, and every seam is somewhere a spell can leak. Sew it tight, and bring it to "
       "her at the market weavers of Undercity.",
       "Double every seam that crosses the heart. That's where a caster's power runs hottest.",
       "Doubled across the heart. You listened, which is more than the last three did. This would hold a "
       "fireball's backwash without a scorch."),
      ("Dust That Rises",
       "The glimmerwing moths of the Lower Boughs carry a dust on their wings that floats upward instead of "
       "falling. Perrine says it's arcane in its purest form, and spellweavers work it into their thread so the "
       "cloth carries spells instead of fighting them. Catch the Glimmerwing Moths along the boughs and shake "
       "the dust from their wings into a jar. Keep the lid on tight, she adds. It escapes if you let it.",
       "Hold the jar upside down when you catch it. You'll understand when you see the dust move.",
       "It's pressing on the lid, can you feel it? That's what a spell feels like to the cloth, and a spellweaver's "
       "job is to make the cloth welcome it."),
      ("The Spellweaver's Choice",
       "Perrine has opened the jar a crack, and a thread of shimmering dust is rising toward the ceiling. A "
       "spellweaver, she says, makes the cloth that mages trust with their lives. She'll tell you what that "
       "asks, and why the best spellweavers rarely cast a spell of their own. Then she'll ask whether you'll "
       "take it up.",
       "Watch the dust while we talk. It's the most honest thing in this room.",
       "It's done now. You're a spellweaver. Here's your first pattern, and every robe you make will carry a spell a "
       "little further than anyone else's.")],
     ("The Spellweaver's Way Back",
      "You left the mages' cloth for other work, and now you want it back. Perrine asks for fresh glimmerwing "
      "dust from the Lower Boughs and the guild's fee in gold. She says a spellweaver who's been away needs to "
      "feel arcane pressing on the lid again before she lets them near her patterns.",
      "Bring me a jar of dust. If it pushes on the lid, you're still a spellweaver.",
      "It's pushing on the lid. The robes are yours again."))

# ======================================================================================================= ALCHEMY
spec("elixir_master", AL,
     ("alch_elixir_purple_lotus", 3, "Elixir of the Purple Lotus"),
     ("spq_amber_sap", "Amberdrip Sap",
      "A thick amber sap drawn from an ooze that's drunk too deep of the World Tree. It smells of honey and "
      "lightning.", BOUGHS, ["Amberdrip Ooze"], 6),
     "spc_elixir_striking_serpent",
     [("Purple Lotus, Three Times",
       "Distiller Alaric Wymond says an elixir master is an alchemist who can make the same thing perfectly, "
       "over and over, until it becomes something more. He wants three Elixirs of the Purple Lotus from your "
       "own still. One good elixir is luck, he says, and three is craft. Bring them to him in the apothecaries' "
       "quarter of Undercity, and he'll hold them up to the green light to see whether they match.",
       "Three, and they should be the same colour. If one's darker, you rushed it.",
       "Same colour, all three. You'd be amazed how rare that is. The Society's apprentices can't manage two."),
      ("Sap of the World Tree",
       "The oozes of the World Tree's Lower Boughs drink its sap until they're more sap than ooze. Alaric says "
       "Amberdrip Sap is the finest base for an elixir he's ever tasted, and he's tasted a great many things he "
       "shouldn't have. It holds an effect for hours instead of minutes. Hunt the Amberdrip Oozes along the "
       "boughs and bring back their sap, sealed. Don't eat it, he adds, however good it smells.",
       "It'll smell like honey, but it isn't honey. Seal the jars before the smell gets into your head.",
       "Honey and lightning. A drop of this in an elixir and the effect clings to the blood like a tick. That's "
       "the whole art of the elixir master, in a jar."),
      ("The Elixir Master's Choice",
       "Alaric has a single drop of the sap suspended in a flask of clear water, and it hasn't spread at all. An "
       "elixir master, he says, makes the things people drink before a fight, not after. He'll explain what the "
       "path asks and why he gave up plague-work for it. Then he'll ask whether you'll take it.",
       "Sit, and don't touch the flask. It's been perfectly still for an hour and I'd like it to stay that way.",
       "Then you're an elixir master. Here's your first recipe, and your stills will give up a little more than "
       "anyone else's.")],
     ("The Elixir Master's Way Back",
      "You left the elixirs for other alchemy, and now you want them back. Alaric asks for fresh Amberdrip Sap "
      "from the Lower Boughs and the guild's fee in gold. An elixir master's hand needs to remember patience, "
      "he says, and the oozes are patient things.",
      "Patience goes first when you're away. The oozes will teach it back to you.",
      "Still as the flask. The elixirs are yours again."))

spec("potion_master", AL,
     ("alch_x16r_mending_45", 3, "Greater Draught of Mending"),
     ("spq_scorpid_venom", "Thornback Venom Sac",
      "A swollen venom sac from a thornback scorpid, still taut. It's the bitterest thing in Tanaris and the "
      "start of every good cure.", TANARIS, ["Thornback Scorpid"], 6),
     "spc_potion_concentrated_healing",
     [("A Draught for the Wounded",
       "Alaric Wymond says a potion master is the alchemist people thank afterward. Potions are for the moment "
       "after the blade lands, when there's no time for anything but drinking. He wants three Greater Draughts "
       "of Mending from your still. A newcomer from your world told him once about bags of salt water they hang "
       "beside the wounded there. He thought it was the most sensible thing he'd ever heard. Bring him the "
       "draughts in Undercity.",
       "Mending first, because it's the one people need most and thank least.",
       "Clear and strong. Somebody will drink one of these on the worst day of their life and never know your "
       "name. That's the trade."),
      ("Bitter Before Better",
       "Every cure starts with the poison, Alaric says, and the thornback scorpids of Northern Tanaris carry the "
       "bitterest one he knows. A Thornback Venom Sac boiled down and turned is the base of the strongest healing "
       "draught a potion master can make. Hunt the Thornback Scorpids along the Caravan Road and bring back their "
       "venom sacs, unbroken. Carry antivenom, he adds. He's lost two apprentices to sacs that weren't as "
       "unbroken as they looked.",
       "Cut wide around the sac. If it bursts on your hands, drink the antivenom before you've finished swearing.",
       "Taut, every one, and you can smell how bitter they are. That bitterness turns into the sweetest healing draught you'll ever brew. "
       "A potion master's whole life is turning bad into good."),
      ("The Potion Master's Choice",
       "Alaric has a venom sac in one flask and a finished healing draught in the other, and he's set them side "
       "by side. A potion master, he says, makes the thing that keeps people alive when everything else has "
       "failed. He'll tell you what that asks and why it never gets easier. Then he'll ask whether you'll take "
       "it.",
       "Look at both flasks while we talk. The one became the other, and that's what you'll be choosing.",
       "It's done now. You're a potion master. Here's your first recipe, and your stills will give you a little "
       "more of every potion than they give anyone else.")],
     ("The Potion Master's Way Back",
      "You left the healing draughts for other alchemy, and now you want them back. Alaric asks for fresh "
      "thornback venom from Northern Tanaris and the guild's fee in gold. A potion master who's been away needs "
      "to remember how bitter the start is, he says, before the sweet end means anything.",
      "Go and get bitten, figuratively. Bring me venom and we'll make it sweet again.",
      "Bitter to sweet, as always. The potions are yours again."))

spec("transmuter", AL,
     ("alch_x29r_antivenom_45", 3, "Strong Anti-Venom"),
     ("spq_glasswall_shard", "Glasswall Shard",
      "A sliver of the glass an elemental's body is made of, turned from sand by its own heat. It's still "
      "changing colour as you watch.", ABYSSAL, ["Glasswall Elemental"], 5),
     "spc_transmute_truesilver",
     [("Poison Into Nothing",
       "Transmuters make one thing into another, and Alaric says the smallest transmutation is an antivenom: "
       "poison into nothing at all. He wants three Strong Anti-Venoms from your still. If you can turn a "
       "venom harmless, he says, you've already done the hardest part of transmutation without knowing it. "
       "Bring them to him in the apothecaries' quarter, and he'll explain what you've really been doing all "
       "this time.",
       "You've made these before. This time, watch what happens in the flask instead of the clock.",
       "Did you see the moment the colour went? That was a transmutation. You've been doing it for years and "
       "calling it something smaller."),
      ("Sand Into Glass",
       "The elementals of the Glasswall in the Abyssal Sands are made of sand their own heat has turned to "
       "glass, and they keep turning as they walk. Alaric wants their shards. A Glasswall Shard is a "
       "transmutation that hasn't finished, he says, and studying one shows you where the change happens. Break "
       "the Glasswall Elementals and bring back their shards. Wrap them well, because they're sharp and they "
       "don't stay the same shape.",
       "Wrap them in cloth and don't look away for long. They move when you're not watching.",
       "Look, this one was green when you came in. Now it's amber. That's what a transmuter watches for, the "
       "edge where one thing becomes another."),
      ("The Transmuter's Choice",
       "Alaric has set a Glasswall shard in a dish, and it's turned three colours since you sat down. A "
       "transmuter, he says, makes the materials every other crafter needs and gets thanked by none of them. "
       "He'll talk through what that asks and why it's the strangest corner of alchemy. Then he'll ask whether "
       "you'll take it up.",
       "Watch the shard. If you choose this, you'll spend your life watching things like it.",
       "Then you're a transmuter. Here's your first recipe, and the things you make will come out of the flask "
       "a little more generously than anyone else's.")],
     ("The Transmuter's Way Back",
      "You left the transmutations for other alchemy, and now you want them back. Alaric asks for fresh "
      "Glasswall shards from the Abyssal Sands and the guild's fee in gold. A transmuter who's been away needs "
      "to see the change happen again, he says, before he trusts their flasks.",
      "Bring me shards that are still turning. If you see it happen, you're still a transmuter.",
      "You saw it. The flasks are yours again."))

# =================================================================================================== ENGINEERING
spec("goblin", EN,
     ("eng_bomb_mithril", 3, "Mithril Frag Bomb"),
     ("spq_drownbell_powder", "Drownbell Blasting Powder",
      "A waxed pouch of coarse black powder, stolen from somebody's warehouse and packed for a ship's cannon. "
      "It smells of sulphur and bad decisions.", TANARIS, ["Drownbell Powdermonkey", "Drownbell Deckhand"], 8),
     "spc_bomb_goblin_sapper",
     [("Things That Go Boom",
       "Chief Engineer Pazzle Coilgrin runs both schools of engineering out of one workshop, and she says the "
       "goblin school starts with a bomb. She wants three Mithril Frag Bombs from your bench, made to go off "
       "when they should and not a second before. Goblin engineering is the art of controlled disaster, she "
       "says, and the important word is controlled. Bring them to her at Steamwheedle Port, carefully.",
       "Don't run with them. Don't drop them. Don't let anyone with a pipe near the bench.",
       "Three bombs, three good fuses, and nobody lost an eyebrow. That's a better start than I had, and I had "
       "two eyebrows less by the end of my first week."),
      ("Somebody Else's Powder",
       "The Drownbell pirates along the Northern Tanaris coast have been stealing blasting powder from every "
       "warehouse in Steamwheedle Port, and Pazzle wants it back. Not because it's stolen, she adds, but because "
       "it's the best powder in Kalimdor and she paid for it. Their powdermonkeys and deckhands carry it in waxed "
       "pouches along the Drownbell Shore. Bring back the Drownbell Blasting Powder, and try not to get shot by "
       "a cannon full of it.",
       "If they light a fuse, run. If they light two, run faster, and don't run the same way twice.",
       "It's still dry. Those pirates kept it better than my own warehouse did. A goblin engineer doesn't care whose "
       "powder it was, only whether it goes bang."),
      ("The Goblin Choice",
       "Pazzle has a pouch of the recovered powder on the bench, and she's measuring it into a sapper charge "
       "while she talks. Goblin engineering, she says, is for people who'd rather solve a problem in one loud "
       "second than in a quiet week. She'll explain what that gives up and why the gnomes think she's mad. Then "
       "she'll ask whether you'll pick her side of the workshop.",
       "Sit on that crate, not the red one. The red one's full of something I haven't named yet.",
       "Then you're a goblin engineer. Here's your first schematic, and every bomb you build will hit a little "
       "harder than it has any right to.")],
     ("The Goblin Way Back",
      "You crossed the workshop to the gnomes, and now you want to come back. Pazzle asks for fresh blasting "
      "powder off the Drownbell pirates in Northern Tanaris, and the guild's fee in gold. She says a goblin "
      "engineer who's spent a season being careful needs to remember what a big bang feels like.",
      "Been tinkering quietly, have you? Go and steal some powder back and we'll see.",
      "That grin's the right one. The bombs are yours again."))

spec("gnomish", EN,
     ("eng_x16_goggles_cloth_42", 1, "Gyroscopic Spectacles"),
     ("spq_gyro_assembly", "Gadgetzan Gyro Assembly",
      "A palm-sized gyroscope pulled out of the ruins of Gadgetzan, still spinning faintly. Somebody built it "
      "to last, and it has.", TANARIS, ["Gadgetzan Scrapjaw"], 6),
     "spc_gadget_battle_goggles",
     [("Spectacles That Spin",
       "Pazzle teaches gnomish engineering at the other end of her workshop, and she admits it's the cleverer "
       "school. Gnomish work is gadgets that keep working, she says, things that tick on for minutes where a "
       "goblin's bomb lasts a second. She wants Gyroscopic Spectacles from your bench to start. A newcomer from "
       "your world called them smart glasses and then laughed at a joke nobody else understood. Bring the "
       "spectacles to her at Steamwheedle Port.",
       "Balance the gyros before you seal the case. Unbalanced, they'll spin your eyes right out of your head.",
       "Balanced and quiet. Put them on and turn your head. See how the world stays still? That's gnomish work."),
      ("What Gadgetzan Left",
       "Gadgetzan's been a dead city since the spring the wells failed, and the scrapjaws that nest in its "
       "counting houses have been chewing on the best gnomish machinery in Kalimdor ever since. Pazzle wants the gyros. A Gadgetzan Gyro "
       "Assembly is built to a standard nobody's matched since, and she wants her students to take one apart. "
       "Hunt the Gadgetzan Scrapjaws in the ruins and bring back what they've been chewing on.",
       "Shake out the teeth before you bring them in. Scrapjaws don't let go of anything, even after they're "
       "dead.",
       "It's still spinning. Somebody built this to outlast the town, and it did. Gnomish engineering isn't about the "
       "moment. It's about the long run."),
      ("The Gnomish Choice",
       "Pazzle has one of the Gadgetzan gyros spinning on the bench in front of her, and it hasn't slowed since "
       "you sat down. Gnomish engineering, she says, is for people who'd rather build a thing once and have it "
       "work forever. She'll tell you what that gives up and why the goblins laugh at it. Then she'll ask "
       "whether you'll pick that end of the workshop.",
       "Watch the gyro while we talk. If it stops, I've been talking too long.",
       "It's done now. You're a gnomish engineer. Here's your first schematic, and everything you build will tick on "
       "a little longer than it should.")],
     ("The Gnomish Way Back",
      "You crossed the workshop to the goblins, and now you want the gadgets back. Pazzle asks for fresh gyro "
      "assemblies from the ruins of Gadgetzan and the guild's fee in gold. A gnomish engineer who's been blowing "
      "things up needs to remember what patience feels like, she says.",
      "Too many bangs. Go and find something in Gadgetzan that's still ticking.",
      "Still ticking, and so are you. The gadgets are yours again."))

# =================================================================================================== WOODWORKING
spec("bowyer", WW,
     ("p300_wo_bloodroot_crossbow", 1, "Bloodroot Crossbow"),
     ("spq_python_sinew", "Bough Python Sinew",
      "A long cord of sinew from a bough python's spine, springy enough to sing when you pluck it. It makes the "
      "best bowstring in the canopy.", BOUGHS, ["Bough Python"], 6),
     "spx_bowyer_ranged_45_0",
     [("The Bloodroot Crossbow",
       "Master Woodwright Aerendil Thornvale says a bowyer makes things that reach, and the first thing they "
       "learn to reach with is a crossbow. He wants a Bloodroot Crossbow from your own bench. A crossbow forgives "
       "a weak arm but never a weak stock, he says, and bloodroot shows every flaw. Make it, and bring it to him "
       "in Astranaar. He'll shoot it once across the lake before he says a word.",
       "Follow the grain of the stock all the way to the lath. Wood that's cut across its grain splits.",
       "Across the lake and into the post. The stock didn't flex at all. Good wood, and you didn't waste it."),
      ("A String That Sings",
       "The pythons that hang from the World Tree's Lower Boughs grow a spine sinew that night elf bowyers have "
       "prized since before the Sundering. Aerendil wants it for strings. A bow is only as good as what pulls "
       "it, he says, and nothing pulls like Bough Python Sinew. Hunt the Bough Pythons along the boughs and bring "
       "back their sinew. Watch above you as well as ahead. They drop rather than strike.",
       "Look up before you step. A python on a branch overhead is the last thing a lot of hunters didn't see.",
       "Listen when I pluck it. That note is a bowyer's whole craft. Every bow you string with this will send an "
       "arrow further than its wood deserves."),
      ("The Bowyer's Choice",
       "Aerendil has strung a bare stave with the python sinew and hung it on the wall, and it hums when the "
       "wind comes off the lake. A bowyer, he says, makes the weapons that end a fight before it starts. He'll "
       "tell you what that asks and why his people have trusted it for ten thousand years. Then he'll ask "
       "whether you'll take it up.",
       "Sit where you can hear the stave. It'll say more than I do, if you let it.",
       "Then you're a bowyer. Here's your first schematic, and every bow you make will reach a little further "
       "than anyone else's.")],
     ("The Bowyer's Way Back",
      "You left the bows for other woodwork, and now you want them back. Aerendil asks for fresh python sinew "
      "from the Lower Boughs and the guild's fee in gold. A bowyer who's been away has forgotten the note a good "
      "string makes, he says, and the pythons will play it for you again.",
      "Bring me sinew, and pluck it for me. If you hear the note, you're still a bowyer.",
      "You heard it. The bows are yours again."))

spec("carver", WW,
     ("p300_wo_bloodwood_wand", 1, "Bloodwood Wand"),
     ("spq_borer_heartwood", "Borer-Cut Heartwood",
      "A plug of dark heartwood chewed loose by a bark-borer beetle, glossy with the tree's oils. Spells run "
      "along its grain like water.", ROOTWATER, ["Bark-Borer Beetle"], 6),
     "spx_carver_main_hand_45_0",
     [("A Wand of Bloodwood",
       "Carvers make the staves, wands and focuses that casters hold, and Aerendil Thornvale says a carver's "
       "first lesson is the wand. A wand is a stave with nowhere to hide, he says, so every flaw in the carving "
       "shows in the spell. He wants a Bloodwood Wand from your own knife. Make it, and bring it to him in "
       "Astranaar.",
       "Carve with the grain and never across it. Magic follows the grain, the way water won't leave its river bed.",
       "With the grain all the way through. A spell would run down this like rain down a gutter. You've got "
       "steady hands."),
      ("Heartwood the Beetles Find",
       "The bark-borer beetles of Rootwater Isle chew straight through the outer wood of the island's great "
       "roots to get at the heartwood, and they always find the best of it. Aerendil wants what they've cut "
       "loose. Borer-Cut Heartwood carries a spell along its grain better than any wood he's ever carved, and the "
       "beetles do the hard work of finding it. Hunt the Bark-Borer Beetles across the isle and bring back the "
       "heartwood they're carrying.",
       "The beetles bite. It's a small bite, but there are a great many beetles.",
       "Feel how smooth it is? The beetles polish it as they chew. A staff of this would hum in a caster's "
       "hand."),
      ("The Carver's Choice",
       "Aerendil has carved a small rune into a plug of the heartwood, and it's glowing faintly on his bench. A "
       "carver, he says, makes the things casters trust with their power. He'll tell you what that asks and why "
       "so few woodworkers take it. Then he'll ask whether you will.",
       "Watch the rune while we talk. A carver's work is a conversation between the wood and the spell.",
       "It's done now. You're a carver. Here's your first schematic, and every stave you make will carry a spell a "
       "little better than anyone else's.")],
     ("The Carver's Way Back",
      "You left the staves for other woodwork, and now you want them back. Aerendil asks for fresh heartwood "
      "from the beetles of Rootwater Isle and the guild's fee in gold. A carver who's been away needs to feel "
      "a spell run along the grain again, he says.",
      "Bring me heartwood. If you feel it hum, you're still a carver.",
      "It hums for you. The staves are yours again."))

# ================================================================================================= JEWELCRAFTING
spec("gem_cutter", JC,
     ("jc_cut_luminous_fire_opal", 2, "Luminous Fire Opal"),
     ("spq_kundaraz_inlay", "Kundaraz Inlay Stone",
      "A small cut stone prised out of a troll's armour, faceted by hand in a style nobody's used in a thousand "
      "years. It still throws light like new.", STV_S, ["Kundaraz Terrace-Watch", "Kundaraz Stoneshaper"], 6),
     "spc_cut_spc_flawless_potent_cinder_agate",
     [("Two Opals",
       "Joris Vermeulen cut diamonds in Antwerp for twenty years before the Integration dropped him in Booty "
       "Bay. He says a gem cutter is the only jeweller who matters, and the rest are just people who glue stones "
       "onto rings. He wants two Luminous Fire Opals cut by your own hand. In Antwerp, he says, an apprentice "
       "cut a thousand practice stones before they touched a real one. He'll settle for two good opals here. "
       "Bring them to his shop by the vault.",
       "Two, and I'll be looking at the facets with a loupe. On Earth that was a little glass. Here it's a "
       "lens that glows.",
       "The facets are even. On Earth I'd have charged a man a month's wages for an opal cut like this. You've got the "
       "eye, and you can't teach the eye."),
      ("A Thousand Years of Cutting",
       "The trolls of Zul'Kundaraz in Southern Stranglethorn wear stones set into their armour, cut in a style "
       "Joris swears is better than anything Antwerp ever produced. He's desperate to study them. The Kundaraz "
       "Terrace-Watch and Stoneshapers carry the best of them. Prise Kundaraz Inlay Stones out of their armour "
       "and bring them back to Booty Bay. He wants to know how a people with no diamond wheel cut a stone this "
       "well.",
       "Don't scratch them when you prise them out. I want to see the facets exactly as the trolls left them.",
       "Look at this pavilion. No wheel, no machine, just patience and a harder stone. My old master in Antwerp "
       "would have wept. I nearly am."),
      ("The Gem Cutter's Choice",
       "Joris has one of the troll stones under his lens, and he hasn't looked up from it since you came in. A "
       "gem cutter, he says, spends a life getting more out of a stone than anybody thought was in it. He'll "
       "talk through what that asks and what he left behind on Earth to keep doing it. Then he'll ask whether "
       "you'll take it up.",
       "Sit down there. I'll look at you in a minute. This stone deserves my eyes more than you do right now.",
       "Then you're a gem cutter. Here's your first design, and every stone you cut will give up a little more "
       "than it gives anyone else.")],
     ("The Gem Cutter's Way Back",
      "You left the wheel for other jewelcraft, and now you want it back. Joris asks for fresh inlay stones from "
      "the Kundaraz trolls in Southern Stranglethorn and the guild's fee in gold. He says the eye goes first "
      "when you stop cutting, and those troll stones are the best way he knows to train it back.",
      "Your eye's gone lazy. Go and look at some troll stones and remember what good looks like.",
      "There's the eye. The wheel's yours again."))

spec("goldsmith", JC,
     ("jc_ring_mithril_agi_physical", 1, "Star Ruby Band"),
     ("spq_naga_gold", "Salvaged Gold Fitting",
      "A gold fitting torn off a sunken ship's fixtures, worked into a naga's armour with no thought for the "
      "craftsmanship. The gold itself is old and very fine.", STV_S, ["Saltscale Salvager"], 8),
     "spx_goldsmith_ring_45_0",
     [("The Star Ruby Band",
       "Joris says a goldsmith is the jeweller who makes the setting, and the setting is what turns a stone into "
       "something you can wear. He wants a Star Ruby Band from your own bench. On Earth he worked beside "
       "goldsmiths for twenty years and never once saw one rush a ring. He doesn't intend to see it here either. "
       "Bring the band to his shop by the vault in Booty Bay.",
       "The band's the hard part, not the ruby. A ring that doesn't sit round is a ring nobody wears twice.",
       "Perfectly round, and the claws hold the ruby without hiding it. In Antwerp they'd have hired you. Here "
       "I'm going to work you half to death instead."),
      ("Gold From the Wrecks",
       "The Saltscale naga off Southern Stranglethorn's coast pull gold fittings off the ships that sink there "
       "and hammer them into their armour. Joris says the gold is centuries old and finer than anything mined "
       "today, and the naga are ruining it. He wants it back before it's hammered flat. Hunt the Saltscale "
       "Salvagers along the Drowned Coast and bring back their Salvaged Gold Fittings.",
       "Old gold's soft. Carry it in cloth so it doesn't scratch, or I'll be polishing for a week.",
       "Look at the colour. That's gold from before anybody here was born, and probably before anybody on Earth "
       "was either. A goldsmith's job is to give it a second life."),
      ("The Goldsmith's Choice",
       "Joris has melted one of the old gold fittings down and poured it into a ring mould, and it's cooling on "
       "the bench. A goldsmith, he says, makes the rings and chains and trinkets that people pass to their "
       "children. He'll talk through what that asks and what it meant to him in a world where nobody he made "
       "anything for is still alive. Then he'll ask whether you'll take it up.",
       "Sit and watch it cool. Gold tells you when it's ready, if you're patient enough to listen.",
       "It's done now. You're a goldsmith. Here's your first design, and every ring you make will carry a little "
       "more than its gold should.")],
     ("The Goldsmith's Way Back",
      "You left the gold for other jewelcraft, and now you want it back. Joris asks for fresh gold fittings from "
      "the Saltscale naga in Southern Stranglethorn and the guild's fee in gold. A goldsmith who's been away "
      "needs to feel old gold under their hands again, he says, before he trusts them with new.",
      "Bring me some old gold and let me watch you hold it. I'll know if you're ready.",
      "You hold it the right way. The gold's yours again."))


#: the choosing conversation's three topic ids, the same for every chain (the text is per quest)
TOPICS = ("the_path", "the_cost", "the_master")
SWITCH_TOPIC = ("the_return",)

#: a last line for the descriptions that run short of Kyle's five sentences, kept here so the chains above read cleanly
CODA = {
    "spq_weaponsmith_choice": "He's sharpened a knife while he waits, and he hasn't looked at it once.",
    "spq_spellforger_choice": "The cores hum faintly when the fire flares, as if they're listening too.",
    "spq_scaleworker_choice": "Some of the scales still ring when the wind moves the hide.",
    "spq_tribal_choice": "A pot of tea is steeping on the coals beside her, and she's poured two cups.",
    "spq_elemental_choice": "The wind's picking up over the mesas, which she seems to think is a good sign.",
    "spq_moonweaver_errand": "The webs there catch the light long after the sun's gone from the canopy.",
    "spq_moonweaver_choice": "The market's noise has died away behind the stall's curtain, and the silk is the only "
                             "light in it.",
    "spq_shadowweaver_choice": "Whatever was buried in those shrouds, it isn't anything she fears.",
    "spq_spellweaver_test": "Starweave's fine enough to see through when it's held to a lamp, so every stitch will "
                            "show.",
    "spq_spellweaver_choice": "She's kept the robe you sewed hanging behind her, and you notice she's mended "
                              "nothing on it.",
    "spq_elixir_master_test": "He's set three empty vials on the bench beside the green lamp, waiting for yours.",
    "spq_elixir_master_choice": "Somewhere behind him a still is ticking as it cools.",
    "spq_potion_master_choice": "The bitter smell of the venom hangs over the quarter, and nobody passing seems to "
                                "notice it any more.",
    "spq_transmuter_test": "He says most alchemists never notice they're doing it, and that's why most never "
                           "become transmuters.",
    "spq_transmuter_choice": "He doesn't seem to blink while he watches it.",
    "spq_goblin_test": "The fire bucket by her bench has been used recently, and nobody's refilled it.",
    "spq_goblin_errand": "She's offered a bonus for every pouch that comes back without a hole in it.",
    "spq_goblin_choice": "Every so often she glances at the fire bucket, as if checking it's still there.",
    "spq_gnomish_errand": "She'd go herself, she says, if the scrapjaws didn't remember her.",
    "spq_gnomish_choice": "The bench on the gnomish side is tidier than the goblin one, and she admits it's on "
                          "purpose.",
    "spq_bowyer_choice": "Out on the lake a heron lifts off the water, and the stave hums again.",
    "spq_carver_test": "Bloodwood's the colour of old blood and nearly as stubborn, so take your time.",
    "spq_carver_errand": "Aerendil would go himself, but the isle's trolls have never welcomed his people.",
    "spq_carver_choice": "The glow brightens when he speaks and fades when he stops.",
    "spq_gem_cutter_choice": "The shop's shutters are half closed against the harbour glare, and the lens throws a "
                             "small bright spot on the wall.",
    "spq_goldsmith_errand": "Bring it before the naga melt it down for something worse.",
    "spq_goldsmith_choice": "Outside, the harbour's bells are ringing for a ship coming in.",
}
SWITCH_CODA = ("Nothing you learned on the other path is lost, though its plans will wait until you return to it. "
               "The master will hear you out once the errand's done, and then the choice is yours again.")
