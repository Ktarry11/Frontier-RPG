"""
Topic content for the choosing conversations of the crafting specialisations (tools/specialisation_quests.py).

Same shape as world/quest_dialogue.py: {quest_id: {topic_id: {"label", "response"}}}, merged in by name. Every chain's
third quest asks three topics of its master (the path, the cost, the master's own story); every switch quest asks one.
tools/build_specialisation_quests.py checks every topic here against the quests, the voice rules and ASCII.
VOICE: whole sentences, contractions, no dashes, no one- or two-word sentences. Natives say newcomers; Joris, who's
Earthborn, says Earth.
"""


def _t(label, response):
    return {"label": label, "response": response}


def _chain(sid, path, cost, master):
    return {"the_path": _t(*path), "the_cost": _t(*cost), "the_master": _t(*master)}


_COST_TAIL = ("You'll keep everything else you know. If you ever change your mind, the way back costs gold, and the "
              "plans that belong to this path won't answer your hands until you return to it.")

QUEST_TOPICS = {
    # ------------------------------------------------------------------------------------- Durzak Embermaul, Orgrimmar
    "spq_armorsmith_choice": _chain(
        "armorsmith",
        ("What does an armorsmith really do?",
         "We make plate and shields, and we make them heavier where it matters and lighter where it doesn't. A "
         "warrior in good plate can stand in a doorway and let the whole fight break on him. That's what we sell, "
         "the doorway. Every piece of plate an armorsmith makes turns a little more than another smith's would, "
         "and over a long fight that's the difference between a tank who stands and one who's carried."),
        ("What would I be giving up?",
         "The swords, mostly, and the fancy runed work in the corner. You'll still make a blade if somebody asks, "
         "but the plans the weaponsmiths keep won't be yours. Most smiths who choose this miss the glory for about "
         "a season. After that, they start noticing who comes home. " + _COST_TAIL),
        ("Why did you choose it?",
         "My brother was a grunt in the old wars. He wore plate I made when I was young and careless, and the "
         "rivets on the left side let go at the worst moment. He lived, barely, and he never wore my plate again. "
         "Every buckle since has been an apology to him. He's an old orc now with a bad shoulder, and he still "
         "won't let me make him a breastplate. Someday he will.")),
    "spq_weaponsmith_choice": _chain(
        "weaponsmith",
        ("What does a weaponsmith really do?",
         "We make the edge. Swords, axes, maces, anything somebody swings, and every one of ours bites a little "
         "deeper than another smith's. It doesn't sound like much until you've watched a fight go on a heartbeat "
         "longer than it should have. A weaponsmith's whole craft is taking that heartbeat away from the enemy."),
        ("What would I be giving up?",
         "The plate and the runes. You'll still know how to make armour, but the armorsmiths' plans and the "
         "spellforgers' won't be yours to use. Some smiths find that hard, because the people who wear your "
         "plate thank you and the people on the wrong end of your sword never do. " + _COST_TAIL),
        ("Why did you choose it?",
         "A newcomer came through Orgrimmar in the first year, a soldier from your world, and she had a knife "
         "she'd carried across. It was the best steel I've ever held, folded by a machine to a fineness no hammer "
         "could match. She let me study it for a week. Since then, every blade I've made has been an argument "
         "with that knife, and I haven't won yet. That's reason enough to keep going.")),
    "spq_spellforger_choice": _chain(
        "spellforger",
        ("What does a spellforger really do?",
         "We make plate and mail for people who fight with spells as well as steel. Paladins, shaman, the healers "
         "who wear mail, the casters who stand in front instead of behind. The runes we work into the metal carry "
         "their power out instead of choking it. A spellforger's armour gives a little more back to the spell "
         "than anyone else's would."),
        ("What would I be giving up?",
         "The heavy work. The armorsmiths' plans and the weaponsmiths' won't answer you, and the warriors who come "
         "to this forge will walk past your corner. It's quieter work, and you'll spend more time with shaman "
         "than with soldiers. " + _COST_TAIL),
        ("Why did you choose it?",
         "Thrall's shaman came to this forge when the city was new and asked for mail that wouldn't fight the "
         "elements. Nobody here could make it. My old master sent me to the shaman for a year, and they taught "
         "me to listen to metal the way they listen to the earth. The forge laughed at me when I came back. "
         "Then the first shaman in my mail called lightning in a storm and didn't burn, and they stopped "
         "laughing.")),
    # ------------------------------------------------------------------------------------ Nahima Dawnmane, Freewind
    "spq_scaleworker_choice": _chain(
        "scaleworker",
        ("What does a scaleworker really do?",
         "We make mail, scale by scale on a leather back. Hunters live in it, and shaman, and anyone who needs to "
         "run and stand both. A scaleworker's mail turns a blow a little better than another crafter's, because "
         "we set every scale where it belongs and not where it's easiest. You'll spend a lot of your life "
         "listening to scales ring."),
        ("What would I be giving up?",
         "The old tribal knots and the weather-wards. Those patterns belong to the other paths, and they won't "
         "be yours while you work scale. Some people miss the charms. Most find that a good hauberk is charm "
         "enough. " + _COST_TAIL),
        ("Why did you choose it?",
         "The centaur raided the Needles every summer when I was young, and our hunters fought them in leather "
         "that tore like paper. My mother took the scales off a thunder lizard that died by the river and sewed "
         "a vest for my father. He came back from the next raid with an arrow still stuck in it and not a "
         "scratch underneath. My mother cried, and I picked up her needle the next morning.")),
    "spq_tribal_choice": _chain(
        "tribal",
        ("What does a tribal leatherworker really do?",
         "We make leather for druids and hunters and rogues, the people who live in it. Every piece carries "
         "charms in its seams, and the charms make the leather give a little more of itself than it would for "
         "anyone else. It's the oldest leatherwork there is. My grandmother said the first tauren to wear a hide "
         "was a tribal crafter whether she knew it or not."),
        ("What would I be giving up?",
         "The scale and the weather-wards. Those patterns belong to the other paths. You'll still be able to "
         "make mail and cloaks, but the best of them won't be yours. Some say tribal work is old-fashioned, and "
         "they're welcome to their opinion. " + _COST_TAIL),
        ("Why did you choose it?",
         "My grandmother taught it to me on the plains of Mulgore before the bluffs fell. She couldn't come "
         "with us when we fled, and the knots she taught me are most of what I've got left of her. Every charm I "
         "tie is one of hers. There's a newcomer apprentice here who asked me once why I don't use a machine for "
         "the stitching. She meant well. She didn't ask again after I showed her what the knots remember.")),
    "spq_elemental_choice": _chain(
        "elemental",
        ("What does an elemental leatherworker really do?",
         "We make armour that turns fire and frost and storm. Every piece we make carries a little more ward "
         "than another crafter's, and that's the difference in a dragon's breath or a frost giant's fist. The "
         "people who wear our work go where nobody else can. They don't always come back, but they come back "
         "more often than they would."),
        ("What would I be giving up?",
         "The scale and the knots. Those patterns belong to the other paths. You'll still make leather and mail, "
         "but your best work will always be against the weather and not against a blade. Some fighters won't "
         "understand why that matters until the day it does. " + _COST_TAIL),
        ("Why did you choose it?",
         "A storm came through the Needles when I was an apprentice, a real one, with lightning walking on the "
         "mesas. A crafter from the Bloodhoof was caught in the open in a cloak she'd warded herself. The "
         "lightning struck her and went around her into the rock. She walked into Freewind smoking and laughing. "
         "I asked her that night to teach me, and she did.")),
    # --------------------------------------------------------------------------------- Perrine Mortlake, Undercity
    "spq_moonweaver_choice": _chain(
        "moonweaver",
        ("What does a moonweaver really do?",
         "We make cloth. Not robes or hoods, though we can make those, but the bolts underneath them. A "
         "moonweaver's loom gives up more cloth from the same thread, and finer, so every tailor who buys from "
         "us makes better work. It's the craft beneath the craft. Nobody notices it until it's missing."),
        ("What would I be giving up?",
         "The robes, mostly. The shadow cloth and the spellfire cloth belong to the other paths, and those "
         "patterns won't answer you. Most tailors want to make the robe everyone admires. A moonweaver makes the "
         "cloth that robe is cut from, and has to be content with that. " + _COST_TAIL),
        ("Why did you choose it?",
         "Before I died I was a seamstress in Lordaeron, and I sewed shrouds because cloth was dear and the dead "
         "weren't fussy. When I woke in one, I found that somebody had skimped on the weave and it had rotted "
         "through in a year. That annoyed me more than being dead did. Now I make cloth that lasts, for the living "
         "and the dead alike, and nobody I dress ever wakes up in rags.")),
    "spq_shadowweaver_choice": _chain(
        "shadowweaver",
        ("What does a shadowweaver really do?",
         "We make robes for warlocks and shadow priests, cloth that drinks the dark and gives it back as power. "
         "Every piece a shadowweaver makes carries the shadow a little further than another tailor's would. "
         "It's careful work. The cloth listens to what you're thinking while you sew it, and it remembers."),
        ("What would I be giving up?",
         "The moonlit bolts and the spellfire robes. Those patterns belong to the other paths. You'll still be a "
         "tailor, but your best work will be for people who walk in the dark, and some folk will look at you "
         "differently for it. " + _COST_TAIL),
        ("Why did you choose it?",
         "When we woke in Lordaeron, the Dark Lady's people needed robes for the work that kept us all from being "
         "taken back. Nobody else would sew them. My hands were the only steady ones in the cellar, so I sewed "
         "until the cloth started answering. It's been answering ever since. There's a newcomer who comes in "
         "sometimes and calls my robes goth. She tells me it's a compliment where she's from.")),
    "spq_spellweaver_choice": _chain(
        "spellweaver",
        ("What does a spellweaver really do?",
         "We make robes for mages, cloth that carries fire and frost and arcane without burning or freezing or "
         "fraying. A spellweaver's robe gives a spell a little more room than another tailor's would. Mages "
         "rarely notice. They just find their fireballs land harder and never ask why."),
        ("What would I be giving up?",
         "The moonlit bolts and the shadow cloth. Those patterns belong to the other paths. You'll still be a "
         "tailor, but the mages will be your customers, and mages are a demanding lot. They want everything "
         "yesterday and blue. " + _COST_TAIL),
        ("Why did you choose it?",
         "There was a mage in Dalaran, before everything, who paid me to mend her robe after an experiment went "
         "wrong. It was the finest cloth I'd ever touched, and it had held a spell that would have killed her. "
         "I took it apart thread by thread to learn how, and she nearly killed me for it. She forgave me when I "
         "sewed it back better than it had been.")),
    # ---------------------------------------------------------------------------------- Alaric Wymond, Undercity
    "spq_elixir_master_choice": _chain(
        "elixir_master",
        ("What does an elixir master really do?",
         "We make the things people drink before a fight. Elixirs and flasks, the ones that sharpen the mind or "
         "harden the skin for an hour. An elixir master's stills give up a little more than another alchemist's, "
         "so there's always a spare flask. It sounds small. Ask a raid what one spare flask is worth at the last "
         "boss."),
        ("What would I be giving up?",
         "The healing draughts and the transmutations. Those recipes belong to the other paths. You'll still be "
         "an alchemist, but you'll spend your days on the before and leave the after to someone else. " +
         _COST_TAIL),
        ("Why did you choose it?",
         "The Royal Apothecary Society trained me to make plague. I was good at it, and I'm not proud of that. "
         "When the Dark Lady turned some of them out, I turned myself out with them and walked away from every "
         "recipe that ended in a grave. Elixirs are the opposite of plague. They make people stronger instead of "
         "dead. It isn't penance, exactly, but it's close.")),
    "spq_potion_master_choice": _chain(
        "potion_master",
        ("What does a potion master really do?",
         "We make the draughts people drink when everything's gone wrong. Healing, mana, the cures for poison "
         "and plague. A potion master's still gives up a little more of every potion, so there's one more in "
         "the bag when it matters. Nobody remembers your name afterward. They just remember they lived."),
        ("What would I be giving up?",
         "The elixirs and the transmutations. Those recipes belong to the other paths. You'll be an alchemist "
         "people need rather than people admire, and that's a strange thing to choose on purpose. " + _COST_TAIL),
        ("Why did you choose it?",
         "There's a newcomer in Orgrimmar who was a nurse in your world. She came here once to buy healing "
         "potions and told me what she used to carry in her bag back home. Bandages, a little bottle of iodine, "
         "salt water in a bag. She said our potions were miracles and asked why we didn't make more of them. I "
         "didn't have a good answer, so I started making more.")),
    "spq_transmuter_choice": _chain(
        "transmuter",
        ("What does a transmuter really do?",
         "We make one thing into another. Iron into gold, earth into water, a common metal into a rare one. A "
         "transmuter's flask gives up a little more than another alchemist's, so every crafter who buys from us "
         "gets more for their money. We're the reason half the city can afford its tools."),
        ("What would I be giving up?",
         "The elixirs and the healing draughts. Those recipes belong to the other paths. You'll make the things "
         "other crafters need, and very few of them will ever thank you for it. " + _COST_TAIL),
        ("Why did you choose it?",
         "A newcomer once told me about a science from your world they call chemistry. In it, she said, nobody "
         "can turn lead into gold, because the stuff of the world doesn't allow it. Then she watched me do it in "
         "front of her and sat down on the floor. That was the best afternoon I've had since I died. It's also "
         "the reason I still do it.")),
    # ------------------------------------------------------------------------- Pazzle Coilgrin, Steamwheedle Port
    "spq_goblin_choice": _chain(
        "goblin",
        ("What does a goblin engineer really do?",
         "We blow things up, and we do it better than anybody. Bombs, charges, sappers, anything that solves a "
         "problem in one second flat. A goblin engineer's bombs hit a little harder than anyone else's. That's "
         "all it is, really, and it's enough to clear a cave or a castle gate."),
        ("What would I be giving up?",
         "The gnomish gadgets. Those schematics belong to the other end of the workshop, and they won't answer "
         "you while you're on mine. You'll still be an engineer, but the gnomes will call you reckless and "
         "they'll mostly be right. " + _COST_TAIL),
        ("Why did you choose it?",
         "Kezan raised me, and in Kezan every problem has a bomb for an answer if you look hard enough. For a "
         "season I tried the gnomish way in Gadgetzan, back when it was still a city. Everything I built worked "
         "beautifully for an hour and then sat there being clever. A good bomb doesn't need to be clever. It "
         "just needs to work once, perfectly, and then it's done.")),
    "spq_gnomish_choice": _chain(
        "gnomish",
        ("What does a gnomish engineer really do?",
         "We build gadgets that keep working. Goggles, shields, things that tick on for a whole fight where a "
         "goblin's bomb lasts a second. Every gadget a gnomish engineer builds runs a little longer than anyone "
         "else's. It's the patient side of the workshop, and patience wins more fights than people think."),
        ("What would I be giving up?",
         "The goblin bombs. Those schematics belong to the other end of the workshop. You'll still be an engineer, "
         "but your work will be quieter, and the goblins will laugh at you for spending a week on something they "
         "could do with a fuse. " + _COST_TAIL),
        ("Why did you choose it?",
         "Truth be told, it chose me, and I'm a goblin engineer through and through. The gnomish way is here "
         "because the best gnome I ever knew taught it to me before Gadgetzan went dry. She made me promise to "
         "pass it on, and a goblin's word is worth exactly what she says it is. Mine's worth a lot. Every gyro on "
         "this bench is hers, more or less, and so is the patience it took to build them.")),
    # ------------------------------------------------------------------------- Aerendil Thornvale, Astranaar
    "spq_bowyer_choice": _chain(
        "bowyer",
        ("What does a bowyer really do?",
         "We make bows, crossbows and polearms, the weapons that reach. Every one a bowyer makes hits a little "
         "harder than another woodworker's would, because we choose the stave by the sound it makes. My people "
         "have trusted bowyers since before the Sundering. A good bow outlives its archer by centuries."),
        ("What would I be giving up?",
         "The staves and wands. Those schematics belong to the carvers. You'll still work wood, but casters will "
         "walk past your bench to someone else's. Most bowyers don't mind. Archers are better company anyway. " +
         _COST_TAIL),
        ("Why did you choose it?",
         "My sister was a Sentinel. She carried a bow I made when I was barely grown, a clumsy thing, and she "
         "carried it for four hundred years because she said it was the only one that ever felt like home. When "
         "she fell in the lumber war, they brought the bow back to me. I still have it. Every bow since has been "
         "an attempt to make one she'd have liked as much.")),
    "spq_carver_choice": _chain(
        "carver",
        ("What does a carver really do?",
         "We make staves, wands, tomes, idols and the shields that casters carry. Wood that holds a spell and "
         "carries it out. A carver's work gives a spell a little more strength than another woodworker's would. "
         "Mages and druids rarely know who made their staff, but they know when it's a good one."),
        ("What would I be giving up?",
         "You'd give up the bows, because those schematics belong to the bowyers. You'll still work wood, but archers will walk past "
         "your bench, and you'll spend more time talking with druids than hunters. " + _COST_TAIL),
        ("Why did you choose it?",
         "An archdruid came to Astranaar when I was young and asked for a staff carved from a fallen branch of "
         "Nordrassil. Nobody else would touch it, because they were afraid of ruining it. The carving took me a "
         "month, and most of that month went without sleep. When she held it, the leaves in the glade turned "
         "toward her. That moment's what every carver chases, and I'm still chasing it.")),
    # ---------------------------------------------------------------------------------- Joris Vermeulen, Booty Bay
    "spq_gem_cutter_choice": _chain(
        "gem_cutter",
        ("What does a gem cutter really do?",
         "We cut stones. Every facet at the right angle, so the light goes in and comes back out the way you want "
         "it to. A gem cutter's wheel gets more out of a stone than anyone else's, more cut gems from the same "
         "rough. In Antwerp that was the whole business. Here it's a little stranger, because the stones glow "
         "and some of them hum, but the principle hasn't changed."),
        ("What would I be giving up?",
         "You'd give up the settings, because the goldsmiths keep their own designs, and they won't answer you while you're at the "
         "wheel. You'll still make rings and chains, but your best work will be the stones in them, not the gold "
         "around them. " + _COST_TAIL),
        ("Why did you choose it?",
         "My father cut diamonds in Antwerp, and his father before him. I grew up in the diamond quarter with "
         "the smell of the wheels and the sound of men arguing in four languages over a single carat. When the "
         "Integration took me, I lost all of that in an afternoon. The first thing I did in Booty Bay was find a "
         "stone and a wheel. My hands didn't know where they were, but they knew what to do.")),
    "spq_goldsmith_choice": _chain(
        "goldsmith",
        ("What does a goldsmith really do?",
         "We make settings. Rings, chains, the trinkets people carry for luck and the necklaces they pass to "
         "their daughters. A goldsmith's work gives a little more to whoever wears it than anyone else's would. "
         "The stone gets the attention, but the gold is what holds it to a person."),
        ("What would I be giving up?",
         "You'd give up the wheel, because the gem cutters keep their own designs, and they won't answer you while you're at the "
         "anvil. You'll still cut stones, but your best work will be the gold around them. " + _COST_TAIL),
        ("Why did you choose it?",
         "There was a goldsmith beside my shop in Antwerp, an old man named Leo who made wedding rings. He'd "
         "made them for fifty years, for half the families in the quarter. When I came here, I realised that "
         "everyone who ever wore one of his rings was gone from me. So I make rings now, for people in this "
         "world. It's the closest I can get to going home.")),
}

# ---------------------------------------------------------------------------------- the way back (switch quests)
_RETURN = {
    "armorsmith": ("Why should I come back to the plate?",
                   "Because somebody's standing in a doorway in plate you didn't make, and it's not quite "
                   "good enough. The gold's for the guild's books, not for me. I'd take you back for "
                   "nothing, but the rule keeps smiths from flitting between paths every season."),
    "weaponsmith": ("Why should I come back to the edge?",
                    "Because your hands still know where the weight goes, and that's a waste in any other "
                    "corner of this forge. The gold's for the guild. It keeps people from changing their minds "
                    "on a whim, which is how smiths lose fingers."),
    "spellforger": ("Why should I come back to the runes?",
                    "Because the shaman still need mail that doesn't fight them, and you know how to make it. "
                    "The gold's the guild's rule, not mine. Runes don't care about gold, but they do care whether "
                    "you mean it."),
    "scaleworker": ("Why should I come back to the scales?",
                    "Because the hunters out there are wearing mail that rattles, and you know how to make it "
                    "sing. The gold's the guild's way of asking whether you're sure. Leather remembers a crafter "
                    "who keeps changing paths, and not fondly."),
    "tribal": ("Why should I come back to the old ways?",
               "Because the knots don't tie themselves, and there are fewer of us every year who know them. The "
               "gold's the guild's fee. My grandmother would have asked for a good meal instead, but times have "
               "changed."),
    "elemental": ("Why should I come back to the weather-work?",
                  "Because there's a storm coming somewhere, there always is, and somebody's going to need a cloak "
                  "that turns it. The gold's for the guild's books. Pay it, and the storms are yours to argue "
                  "with again."),
    "moonweaver": ("Why should I come back to the bolt?",
                   "Because every tailor in Undercity buys cloth, and most of it's worse than yours was. The gold's "
                   "the guild's rule. It keeps tailors from hopping between looms like fleas between dogs."),
    "shadowweaver": ("Why should I come back to the dark cloth?",
                     "Because the warlocks are wearing robes that leak, and you know how to stop them. The gold's "
                     "for the guild. The shadow doesn't care about gold, but it does care whether you came back "
                     "on purpose."),
    "spellweaver": ("Why should I come back to the mages' cloth?",
                    "Because the mages are complaining again, and you're the only one they ever stopped "
                    "complaining about. The gold's the guild's fee. Mages pay well enough that you'll earn it "
                    "back by spring."),
    "elixir_master": ("Why should I come back to the elixirs?",
                      "Because there's a raid somewhere about to run out of flasks, and that's a tragedy you can "
                      "prevent. The gold's for the guild's books. Pay it, and the stills will remember you."),
    "potion_master": ("Why should I come back to the healing draughts?",
                      "Because people are still getting hurt, and they always will be. The gold's the guild's "
                      "rule, not mine. Nobody ever regretted coming back to the potions, not once in all my "
                      "years."),
    "transmuter": ("Why should I come back to the transmutations?",
                   "Because the city's crafters are paying too much for their metals again. The gold's for the "
                   "guild, and you'll make it back on your first good batch of truesilver."),
    "goblin": ("Why should I come back to the bombs?",
               "Because things need blowing up, and you're good at it. The gold's the guild's fee. Pay it, and "
               "I'll let you near the red crate again."),
    "gnomish": ("Why should I come back to the gadgets?",
                "Because the gnomish side of the workshop has been quiet without you, and I never thought I'd "
                "miss quiet. The gold's the guild's rule. Pay it, and the gyros are yours again."),
    "bowyer": ("Why should I come back to the bows?",
               "Because the Sentinels are still out there, and their bows are getting old. The gold's the "
               "guild's fee. A good bow repays it a hundred times over."),
    "carver": ("Why should I come back to the staves?",
               "Because the druids keep asking after you. The gold's for the guild's books. Pay it, and the wood "
               "will carry your spells again."),
    "gem_cutter": ("Why should I come back to the wheel?",
                   "Because a good eye is rare, here or on Earth, and it's a shame to waste one. The gold's the "
                   "guild's rule. In Antwerp the diamond bourse charged more just to let you through the door."),
    "goldsmith": ("Why should I come back to the gold?",
                  "Because people are still getting married, even in this world, and somebody has to make the "
                  "rings. The gold's the guild's fee. You'll earn it back on your first good wedding band."),
}
for _sid, (_label, _resp) in _RETURN.items():
    QUEST_TOPICS[f"spq_{_sid}_switch"] = {"the_return": _t(_label, _resp)}
del _sid, _label, _resp
