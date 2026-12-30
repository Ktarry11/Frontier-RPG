"""What each class is, for the character creation panel.

Kyle, 11 Dec 2026: "it's a big box showing only HP and Mana. With 30 classes, a one-line role and fantasy summary
would help a lot... include potential specs for each class bro. potential specs and what they are... some lore... no
AI tics, full sentences", then "Can we say what style theyll use? Like physical, shadow, holy, nature", "dont forget
enhancement can tank, and also frost mage can be a healer too", "make sure everything is proper bro... Put some
quality into it", and "take them in small sections to avoid stupid sounding stuff".

SOURCES, so this stays true to the game: armour from data/items/armor_types.json, weapons and dual wielding from
data/items/weapon_types.json, resources from combat/abilities.py, and each specialisation from its own talent tree
(data/talents/<class>_<spec>.json: the abilities it teaches and its top talents). Ability names in the text are real
abilities the spec learns. Damage types come from the ability tags in data/abilities where they exist, and otherwise
from what the spec's abilities deal.

Written in batches (classic classes, then the rest a few at a time) and checked against the trees batch by batch.
"""

#: colour for each kind of damage, as the panel draws its tags
SCHOOL_COLOURS = {
    "Physical": (205, 195, 180), "Shadow": (176, 130, 230), "Holy": (240, 215, 120), "Fire": (245, 140, 70),
    "Frost": (130, 200, 245), "Nature": (130, 210, 110), "Arcane": (225, 140, 230),
}

BLURBS = {}

# ---------------------------------------------------------------------------------------------- batch 1: classic
BLURBS.update({
    "Warrior": {
        "roles": "Tank or melee damage", "schools": ["Physical"],
        "summary": "Warriors fight in plate at the front of the party and can use almost any weapon. They build rage "
                   "by dealing and taking damage, then spend it on heavy strikes, shouts and defensive moves. A "
                   "warrior is easy to pick up, and there's a lot of depth in learning when to spend rage and when "
                   "to hold it.",
        "lore": "Every army that has ever marched across these lands has been built around its warriors. The orcs of "
                "Durotar still test their young in the Valley of Trials, and plenty of people who woke up here with "
                "nothing found out quickly that a shield was the most useful thing they could hold.",
        "specs": [
            ("Arms", "Melee damage", ["Physical"],
             "Arms warriors use a two-handed weapon. Mortal Strike hits hard and cuts the healing the target "
             "receives, Sweeping Strikes carries your next blows into a second enemy, and Bladestorm spins you "
             "through everything nearby. Sudden Death sometimes lets you Execute a target that isn't low yet."),
            ("Fury", "Melee damage", ["Physical"],
             "Fury warriors learn to wield a weapon in each hand at level 20. Bloodthirst is the strike you'll use "
             "most, and Death Wish raises your damage for a few turns while you take a little more yourself. It's a "
             "fast, aggressive spec that wants to stay on one target and keep swinging."),
            ("Protection", "Tank", ["Physical"],
             "Protection warriors carry a shield and keep enemies attacking them instead of the party. Devastate "
             "builds threat by tearing through armour, Shockwave and Concussion Blow stun enemies, and Last Stand "
             "raises your maximum health when a fight starts going wrong."),
        ],
    },
    "Rogue": {
        "roles": "Melee damage", "schools": ["Physical", "Nature"],
        "summary": "Rogues wear leather and fight with energy, which refills quickly but runs out if you spend it "
                   "carelessly. Their attacks build combo points on the target, and finishing moves spend those points "
                   "for big damage. Every rogue can wield a weapon in each hand from level 20, and stealth lets them "
                   "choose how a fight starts.",
        "lore": "Rogues work for whoever pays, and in a world that's still being stitched together there's always "
                "somebody paying. The goblin ports of the south coast are full of them, and so are the halls of the "
                "Undercity.",
        "specs": [
            ("Assassination", "Melee damage", ["Physical", "Nature"],
             "Assassination rogues fight with poisons and daggers. Mutilate strikes with both weapons at once, Cold "
             "Blood makes your next attack a certain critical strike, and Hunger For Blood raises your damage for a "
             "few turns."),
            ("Combat", "Melee damage", ["Physical"],
             "Combat rogues fight in the open with a steady stream of attacks. Blade Flurry lets your swings hit a "
             "second enemy, Adrenaline Rush floods you with energy, and Killing Spree is a run of rapid strikes. "
             "Riposte strikes back and weakens whoever attacked you."),
            ("Subtlety", "Melee damage", ["Physical"],
             "Subtlety rogues fight from the shadows. Premeditation gives you combo points before the first blow, "
             "Shadow Dance lets you strike as if from stealth in the middle of a fight, and Preparation brings back "
             "Vanish, Evasion and Sprint so you can disappear again."),
        ],
    },
    "Hunter": {
        "roles": "Ranged damage", "schools": ["Physical", "Arcane", "Nature", "Fire"],
        "summary": "Hunters wear mail and fight from range with a bow, crossbow or gun, spending mana on their shots and "
                   "stings. Every hunter has a tamed pet fighting beside them, and traps on the ground deal with "
                   "anything that gets close. Hunters can also wield a weapon in each hand from level 20.",
        "lore": "The Barrens and the forests of Ashenvale feed whole towns through their hunters. When the worlds "
                "came together the animals changed faster than the people did, and the hunters were the first to "
                "notice and the first to adapt.",
        "specs": [
            ("Beast Mastery", "Ranged damage", ["Physical"],
             "Beast Mastery hunters build everything around their pet. Bestial Wrath makes your pet deal half again "
             "as much damage for a few turns, and Intimidation has it stun the target. Your shots still matter, but "
             "the animal is the bigger threat."),
            ("Marksmanship", "Ranged damage", ["Physical", "Arcane"],
             "Marksmanship hunters rely on careful shots. Aimed Shot is slow and heavy, Chimera Shot refreshes your "
             "sting as it hits, and Silencing Shot and Scatter Shot stop an enemy from acting. Trueshot Aura raises "
             "the attack power of the whole party."),
            ("Survival", "Ranged damage", ["Physical", "Fire", "Nature"],
             "Survival hunters fight with traps, stings and quick reactions. Explosive Shot detonates inside the "
             "target, Black Arrow weakens it, Wyvern Sting puts an enemy to sleep, and Counterattack lets you strike "
             "back and pin anything that reaches you."),
        ],
    },
    "Mage": {
        "roles": "Ranged damage or healer", "schools": ["Arcane", "Fire", "Frost"],
        "summary": "Mages wear cloth and cast arcane, fire and frost spells from the back of the party. They deal some "
                   "of the highest damage in the game but go through mana quickly, so a long fight tests how well you "
                   "pace yourself. They have plenty of ways to slow and freeze enemies before they get close.",
        "lore": "Magic here can be studied like any other subject, and the mages who study it hardest have been "
                "doing so for centuries. A surprising number of newcomers took to it straight away, since it rewards "
                "the kind of careful reading most of them already knew how to do.",
        "specs": [
            ("Arcane", "Ranged damage", ["Arcane"],
             "Arcane mages build charges with Arcane Blast and spend them all at once on Arcane Barrage. Arcane Power "
             "raises your spell damage for a few turns at a steep mana cost, and Presence of Mind makes your next "
             "spell instant. Slow makes an enemy act far more slowly."),
            ("Fire", "Ranged damage", ["Fire"],
             "Fire mages chase critical strikes. Hot Streak makes your spells hit harder after a critical, Pyroblast "
             "hurls an enormous fireball, Living Bomb burns over several turns, and Combustion turns a good run of "
             "criticals into a huge burst. Dragon's Breath and Blast Wave deal with groups."),
            ("Frost", "Ranged damage or healer", ["Frost", "Holy"],
             "Most frost mages slow and freeze their enemies with Deep Freeze, Blizzard, Icy Veins and a summoned "
             "Water Elemental. A frost mage can also learn to heal with frozen Light. Cryotherapy makes your "
             "Frostbolt heal your most wounded ally, Icy Penance strikes an enemy while healing, and Frostfall "
             "damages every enemy and heals the whole party at once."),
        ],
    },
    "Warlock": {
        "roles": "Ranged damage", "schools": ["Shadow", "Fire"],
        "summary": "Warlocks wear cloth and fight with curses, shadow magic and fire. Every warlock has a summoned demon "
                   "at their side, and they can trade their own health for mana when they run low. Their damage tends "
                   "to start slowly and keep climbing.",
        "lore": "Warlocks make bargains that other casters won't, and most of them would tell you the price was worth "
                "it. The Burning Legion taught this world to fear demons, and the warlocks decided to learn from them "
                "instead.",
        "specs": [
            ("Affliction", "Ranged damage", ["Shadow"],
             "Affliction warlocks cover enemies in curses and lasting shadow magic. Unstable Affliction burns slowly "
             "through the target, Haunt makes it take more damage, and Curse of Exhaustion slows it down. Once your "
             "spells are working you can spread them across several enemies."),
            ("Demonology", "Ranged damage", ["Shadow", "Fire"],
             "Demonology warlocks lean on their demon. Summon Felguard brings an axe-wielding demon into the fight, "
             "Demonic Empowerment makes it stronger, and Soul Link cuts the damage you take. Metamorphosis turns you "
             "into a demon yourself for a few turns."),
            ("Destruction", "Ranged damage", ["Shadow", "Fire"],
             "Destruction warlocks deal their damage up front. Conflagrate consumes your Immolate for a burst of "
             "fire, Chaos Bolt can't be resisted, Shadowburn finishes off a wounded enemy, and Shadowfury stuns "
             "everything near the target."),
        ],
    },
    "Priest": {
        "roles": "Healer or ranged damage", "schools": ["Holy", "Shadow"],
        "summary": "Priests wear cloth and serve the Light. Two of their specialisations heal, one by stopping damage "
                   "with shields and the other by restoring health, and the third turns to shadow magic and deals "
                   "damage instead. Most parties are glad to have one.",
        "lore": "Priests answer to the Light, and some of them have started answering to something darker. The "
                "Forsaken kept their priests when they lost almost everything else, which tells you how much faith "
                "matters to people who have nothing left.",
        "specs": [
            ("Discipline", "Healer", ["Holy"],
             "Discipline priests stop damage before it lands. Your critical heals leave a protective shield behind, "
             "Penance can heal an ally or strike an enemy, and Pain Suppression cuts the damage one ally takes by "
             "almost half for two turns. Power Infusion speeds up an ally's spells."),
            ("Holy", "Healer", ["Holy"],
             "Holy priests are the strongest straight healers among priests. Circle of Healing mends everyone around "
             "your target, Renew heals over time, and Guardian Spirit makes one ally receive much more healing for a "
             "few turns. Desperate Prayer heals you instantly when you're the one in trouble."),
            ("Shadow", "Ranged damage", ["Shadow"],
             "Shadow priests leave the Light behind. Shadowform strengthens your shadow spells, Vampiric Touch and "
             "Mind Flay wear down the target, and Mind Sear hits everything around it. Vampiric Embrace turns your "
             "damage into healing for your allies, and Dispersion protects you while restoring mana."),
        ],
    },
    "Druid": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Arcane", "Physical"],
        "summary": "Druids wear leather and change shape to suit the fight. Bear form tanks, cat form fights up close, "
                   "moonkin form casts spells, and in their own shape they heal. Few classes can switch roles as "
                   "easily, though each form takes some learning.",
        "lore": "The druids of Moonglade and Thunder Bluff have kept the balance of the wild for longer than anyone "
                "can remember. The joining of the worlds threw that balance badly out, and they've been working "
                "without rest to put it right ever since.",
        "specs": [
            ("Balance", "Ranged damage", ["Arcane", "Nature"],
             "Balance druids cast from range in Moonkin Form. Starfire and Wrath do most of the work, Insect Swarm "
             "wears the target down, and critical strikes with Starfire raise your damage through Eclipse. Starfall "
             "brings the stars down on every enemy nearby, and Force of Nature calls three treants to fight for you."),
            ("Feral Combat", "Tank or melee damage", ["Physical"],
             "Feral druids fight in animal form, as a bear to tank or as a cat to deal damage. Dire Bear Form makes "
             "you much tougher, Mangle opens a wound that won't close, and Berserk is a short burst of total "
             "abandon. Feral Charge closes the distance and pins an enemy in place."),
            ("Restoration", "Healer", ["Nature"],
             "Restoration druids heal with spells that keep working over time. Wild Growth heals the whole party at "
             "once, Swiftmend spends a heal over time for an instant burst, and Tree of Life form roots you in place "
             "so you can heal more. Nature's Swiftness makes one heal instant when it can't wait."),
        ],
    },
    "Shaman": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Fire", "Frost", "Physical"],
        "summary": "Shamans wear mail and call on earth, fire, water and air. They place totems that strengthen the "
                   "party or harm enemies, imbue their weapons with the elements, and can carry a shield. A shaman can "
                   "cast from range, fight up close, tank or heal.",
        "lore": "Shamans speak with the elements, and the spirits listen to them when they ask respectfully. Since "
                "the worlds joined the elements have been restless, and the shamans of Durotar and Mulgore are kept "
                "busier than they've ever been.",
        "specs": [
            ("Elemental", "Ranged damage", ["Nature", "Fire", "Frost"],
             "Elemental shamans cast lightning, lava and frost from range. Totem of Wrath raises the spell power of "
             "the whole party, Elemental Mastery makes your next spell stronger, and Thunderstorm calls down "
             "lightning around you and refills your mana."),
            ("Enhancement", "Melee damage or tank", ["Physical", "Nature", "Fire", "Frost"],
             "Enhancement shamans fight with weapons imbued with the elements and can wield one in each hand from "
             "level 20. Stormstrike hits with both weapons, Lava Lash adds fire, and Feral Spirit calls two spirit "
             "wolves to your side. The same spec can tank by taking up Earthen Guardian, which holds enemies on you "
             "while Earth Shock strikes several of them at once."),
            ("Restoration", "Healer", ["Nature"],
             "Restoration shamans heal with water and the spirits. Riptide heals at once and keeps healing, Earth "
             "Shield protects one ally and heals them when they're hit, and Chain Heal jumps between allies. Mana "
             "Tide Totem restores mana to the whole party."),
        ],
    },
    "Paladin": {
        "roles": "Tank, healer or melee damage", "schools": ["Holy", "Physical"],
        "summary": "Paladins are holy warriors in plate who can tank, heal or fight. They bless their allies one at a "
                   "time, wear protective auras and bring the Light down on their enemies through heavy weapons. Every "
                   "paladin uses mana, including the ones fighting at the front.",
        "lore": "Paladins swear themselves to the Light and carry it into battle in heavy armour. The Argent orders "
                "took in anyone willing to take the oath after the worlds joined, and more newcomers took it than "
                "anyone expected.",
        "specs": [
            ("Holy", "Healer", ["Holy"],
             "Holy paladins heal one ally at a time, and they do it very well. Beacon of Light makes every heal you "
             "cast on someone else heal your Beacon too, Holy Shock can mend an ally or strike an enemy, and Divine "
             "Illumination halves the cost of your spells for a few turns."),
            ("Protection", "Tank", ["Holy", "Physical"],
             "Protection paladins tank with a shield and holy magic. Holy Shield raises your block and burns anyone "
             "who strikes you, Avenger's Shield leaps between enemies, and Hammer of the Righteous hits three at "
             "once. Blessing of Kings, the strongest blessing, belongs to this spec."),
            ("Retribution", "Melee damage", ["Holy", "Physical"],
             "Retribution paladins fight with a two-handed weapon. Seal of Command adds holy damage to every strike, "
             "Divine Storm hits everything nearby and heals your allies as it does, and Repentance takes an enemy out "
             "of the fight for a while."),
        ],
    },
})

# ------------------------------------------------------- batch 2: Stormbringer, Tinker, Venomancer, Primalist,
# ------------------------------------------------------- Runemaster, Cultist, Starcaller
BLURBS.update({
    "Stormbringer": {
        "roles": "Ranged damage or support", "schools": ["Nature", "Frost"],
        "summary": "Stormbringers wear cloth and command the weather. As well as using mana, their spells build Static, "
                   "and their strongest storm magic spends it. If Static builds all the way up it can discharge on its "
                   "own, so a stormbringer has to judge how long to hold it before letting go.",
        "lore": "Stormbringers learned their craft on the open coasts, where the weather is the most dangerous thing "
                "in the world. They don't ask the storm for help the way a shaman would. They take hold of it and "
                "point it where they want it to go.",
        "specs": [
            ("Lightning", "Ranged damage", ["Nature"],
             "Lightning stormbringers fight with pure electricity. Forked Lightning jumps between enemies and builds "
             "Static, Charge gives you a sudden surge of it, and Ride the Lightning spends it on a blast through "
             "every enemy in your path. Lightning Cage makes your spells hit harder for a few turns."),
            ("Maelstrom", "Ranged damage", ["Frost", "Nature"],
             "Maelstrom stormbringers fight with water and storm together. Torrential Wrath is your main spell, and "
             "Stormcloud makes the target take more spell damage after it lands. Drown cuts the healing an enemy "
             "receives and calls a creature up from the depths, and Megawatt Missile is a slow, crushing bolt that "
             "builds Static."),
            ("Wind", "Support", ["Nature"],
             "Wind stormbringers fight alongside an air elemental and spend their Static on the party. Tailwind "
             "speeds everyone up, Kiss of the Clouds shields the whole party, Aerodynamics raises their attack and "
             "spell power, and Clear Skies helps them land their hits. Aeroblast and Freewind do your own damage."),
        ],
    },
    "Tinker": {
        "roles": "Healer, ranged or melee damage", "schools": ["Fire", "Physical"],
        "summary": "Tinkers wear mail and fight with the machines they build, from guns and bombs to drones and powered "
                   "suits, all running on mana. A tinker can bombard enemies from range, keep the party alive with "
                   "field repairs, or climb into a Mechsuit and fight up close.",
        "lore": "The goblins built the first tinker kits for profit, and the gnomes improved them out of spite. "
                "Newcomers who'd worked with machines back home took to tinkering faster than almost anyone, and some "
                "of their ideas have made the goblins very nervous.",
        "specs": [
            ("Demolition", "Ranged damage", ["Fire"],
             "Demolition tinkers bombard their enemies. Bomb Toss burns the target over several turns, Rocket "
             "Launcher fires a heavy rocket, and a Spider Bomb walks into a group before it goes off. Hyperblast "
             "Barrage empties everything you have into a crowd at once."),
            ("Invention", "Healer", ["Fire"],
             "Invention tinkers heal with gadgets. The ZIGGI-6K drone heals your allies until you dismiss it, "
             "Nanobot Reconstruction repairs an ally over several turns, and Healing Radiator spreads that repair to "
             "the rest of the party. My Greatest Invention heals everyone over several turns."),
            ("Mechanics", "Melee damage", ["Physical", "Fire"],
             "Mechanics tinkers fight from inside a Mechsuit, and your abilities change while you're in it. The suit "
             "fires a Laser Beam and can vent its whole reactor with Combustion, while your construct fights beside "
             "you. Shield Beacon raises the armour of the whole party."),
        ],
    },
    "Venomancer": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Shadow", "Physical"],
        "summary": "Venomancers wear mail and follow Shadra, the spider loa of the trolls. They fight with poison and "
                   "rot, and each specialisation has a form of its own, from a beetle that tanks to a spider that "
                   "hunts. Their poisons work slowly, so they're at their best in long fights.",
        "lore": "Venomancers aren't welcome in most polite company, and they've never much cared about that. Their "
                "poisons heal as well as kill, and a party that travels with one rarely complains for long.",
        "specs": [
            ("Fortitude", "Tank", ["Nature", "Physical"],
             "Fortitude venomancers tank in Beetle Form, where taking hits builds rage. Harden toughens your "
             "carapace, Carapace Crash damages everything around you, and Toxic Sludge poisons the whole enemy line. "
             "Barbed Stinger hooks into an enemy and can be ripped back out."),
            ("Stalking", "Melee damage", ["Shadow", "Nature"],
             "Stalking venomancers hunt up close in spider form. Nerubian Sting stacks a shadow poison on the target, "
             "Rotfang rots it from the inside, and your finishing moves leave you enraged and faster for a few turns. "
             "When your rots run their course they burst onto nearby enemies."),
            ("Venom", "Ranged damage", ["Nature", "Shadow"],
             "Venom venomancers cast from range in Weaver Form. Spore poisons an enemy and drops a mushroom that "
             "explodes later, Web Wrap binds a target in poisoned webbing, and Venoxis Fang blasts it with toxic "
             "venom. Sporelord makes your spores spread to nearby enemies."),
            ("Vizier", "Healer", ["Nature"],
             "Vizier venomancers heal in Vizier Form with Shadra's blessing. Unity heals the whole party, and your "
             "poisons keep working on enemies while you heal. Mycosis halves the healing an enemy can receive, which "
             "makes the vizier useful against anything that heals itself."),
        ],
    },
    "Primalist": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Physical", "Fire"],
        "summary": "Primalists wear plate and draw on the oldest powers of the land, the stone, the beasts and the "
                   "growing things. Every primalist can wield a weapon in each hand. They can call up the earth from "
                   "range, heal with every hammer blow, stand as a living mountain, or hunt with a beast at their side.",
        "lore": "Primalists draw on powers older than the spirits the shamans speak to. The dwarves of the mountains "
                "and the tauren of the plains both claim to have taught the first of them, and neither side will let "
                "the argument go.",
        "specs": [
            ("Geomancy", "Ranged damage", ["Nature", "Physical", "Fire"],
             "Geomancers shape the earth from range and build it up before spending it. Terrasurge spends everything "
             "you've built on one target, Magma Fissure sends molten stone through the enemy line, and Quake shakes "
             "the ground under a whole group. Golem Form turns you to stone for a few turns."),
            ("Grovekeeper", "Healer", ["Nature", "Physical"],
             "Grovekeepers heal while they fight, so every blow you land mends the party and every heal strikes your "
             "enemies. Sacred Grove heals everyone standing in it, Primal Pulse heals up to five allies, and "
             "Earthmother's Binding keeps one ally mending for several turns."),
            ("Mountain King", "Tank", ["Physical", "Nature"],
             "Mountain Kings tank behind stone. Dodging blows builds Earth's Rage, Rock Barrier and Stoneguard soak up "
             "damage, and Mountain Hammer leaves the target reeling. At full Earth's Rage you become the mountain, "
             "and every blow you block sheds stone onto the enemies around you."),
            ("Wildwalker", "Melee damage", ["Physical", "Nature"],
             "Wildwalkers fight beside a beast. Primal Shred has your pet tear into several enemies at once, Rylak's "
             "Bite has the two of you maul one together, and Totemic Smash strikes a target and everything near it. "
             "Nature's Call lets you taunt enemies when the party needs a hand."),
        ],
    },
    "Runemaster": {
        "roles": "Ranged or melee damage", "schools": ["Frost", "Fire", "Nature", "Arcane", "Physical"],
        "summary": "Runemasters wear leather and carve elemental runes into their weapons and the air around them. "
                   "Their attacks build runes of frost, fire or air, and their strongest attacks spend those runes "
                   "and take on their element. A Weapon Engraving decides which element your weapon favours.",
        "lore": "Runemasters carve power into stone, steel and skin, and the oldest runes are older than any of the "
                "kingdoms. Most of them learned from fragments and guesswork, because the people who once knew the "
                "craft properly have been gone a very long time.",
        "specs": [
            ("Engravement", "Melee damage", ["Frost", "Fire", "Nature", "Physical"],
             "Engravement runemasters can wield a weapon in each hand from level 20. Fist of the Ancients strikes two "
             "enemies and sets off your engravings, Runic Brand marks a target for your Runeblade to detonate, and "
             "Zenith makes your engravings go off far more often for a few turns."),
            ("Glyphic", "Ranged damage", ["Arcane", "Frost", "Fire"],
             "Glyphic runemasters are casters who build up frost, fire and arcane glyphs and then unleash them. "
             "Glyphic Ruin releases your active glyph in a burst of damage, Frigid Blast stores up damage before it "
             "detonates, and Runic Obliteration fires a barrage where every missile grants another glyph."),
            ("Riftblade", "Melee damage", ["Frost", "Fire", "Nature", "Physical"],
             "Riftblades swing a two-handed runeblade and weave elemental strikes between their swings. Smolder "
             "burns, Fracture is a certain critical against a frozen target, Hoarfrost cleaves and freezes, and "
             "Hurricane strikes again and again with the wind. Primordial Fury is your big cooldown."),
        ],
    },
    "Cultist": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Shadow", "Physical"],
        "summary": "Cultists wear plate and draw on the Void. As they fight they build Insanity, and their spending "
                   "abilities grow stronger the higher it climbs. They can tank, heal, cast or fight in melee, and "
                   "nobody quite trusts them in any of those roles.",
        "lore": "Cultists listen to voices that come from very deep and very far away, and they've learned to use "
                "what they hear. Nobody trusts them, which suits them perfectly. They fight as hard as anyone when it "
                "counts, and the voices seem to approve.",
        "specs": [
            ("Corruption", "Ranged damage", ["Shadow"],
             "Corruption cultists cast shadow magic from range. Darkwither and Ancient Curse wear the target down "
             "while you build Insanity, Obliteration Beam hits harder above 60 Insanity, and Eldritch Devastation "
             "chains through a group. Summon: Faceless Servant raises the critical strike chance of the party."),
            ("Dreadnought", "Tank", ["Shadow", "Physical"],
             "Dreadnoughts tank with a sword and shield. Blocking and striking build Insanity, which you spend on "
             "Void Strikes. Dreadfall charges through enemies, Test of Pride taunts one, Horrifying Presence taunts "
             "everything nearby, and Strength of the Black Empire turns you into a Void Monstrosity."),
            ("Godblade", "Melee damage", ["Shadow", "Physical"],
             "Godblades fight with a heavy weapon wreathed in the Void. Voidforged Edge makes your ordinary attacks "
             "deal shadow damage and build Insanity, Empire's Grasp pulls an enemy to you, and Summon: Faceless "
             "Destroyer brings an ally to fight beside you."),
            ("Heretic", "Healer", ["Shadow"],
             "Heretics heal by harming. Malevolence damages an enemy and heals the allies around it, Void Shield "
             "protects one ally, and Forbidden Ritual shields the whole party. Ritual of Awakening can raise a fallen "
             "ally once the fighting is over."),
        ],
    },
    "Starcaller": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Arcane", "Physical", "Frost"],
        "summary": "Starcallers wear plate and serve the moon. They fight with mana and energy together, and many of "
                   "their attacks scatter stars that power their stronger abilities. A starcaller can guard the party, "
                   "heal it, shoot from range or fight up close with a glaive.",
        "lore": "Starcallers are servants of the moon, most of them trained by the night elves of Ashenvale and "
                "Teldrassil. They watch the sky for omens, and lately the sky has been giving them a great deal to "
                "watch.",
        "specs": [
            ("Moon Guard", "Tank", ["Arcane", "Physical"],
             "Moon Guards tank with a shield and starlight. Starburst smashes up to eight enemies and slows their "
             "attacks, Moonlit Bulwark shields you for as much as your mana, and Chosen of the Moon taunts everything "
             "nearby. Vengeance of Elune can only be used after you parry, and it can't be avoided."),
            ("Moon Priest", "Healer", ["Arcane", "Frost"],
             "Moon Priests heal with moonwater. Prayer of Elune heals several allies and removes harmful magic, Pond "
             "creates a pool that heals the party every turn, and Aegis of Neptulon wraps an ally in a bubble of "
             "water. You also make energy-fuelled attacks between heals, and they win back the mana you spend."),
            ("Sentinel", "Ranged damage", ["Arcane", "Physical"],
             "Sentinels fight from range with a bow. Huntress Shot and Moon Arrow build scattered stars and mana, "
             "and your bigger shots spend them. Starlight fires a beam that slows enemies, Rain of Comets bombards an area, and "
             "Moonflow heals the whole party when they need it."),
            ("Warden", "Melee damage", ["Arcane", "Physical"],
             "Wardens fight up close with a glaive. Astral Blade and Sentinel Glaive grow stronger the more mana you "
             "carry, Halt interrupts a spell, and Vigil of the Moon reveals hidden enemies. Avatar of Vengeance "
             "transforms you and lets Astral Blade carry you straight to your target."),
        ],
    },
})

# ------------------------------------------------------- batch 3: Sun Cleric, Guardian, Witch Hunter, Templar,
# ------------------------------------------------------- Reaper, Witch Doctor, Ranger
BLURBS.update({
    "Sun Cleric": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Holy", "Fire"],
        "summary": "Sun Clerics wear plate and worship the sun, fighting with its light and its heat. They can bless "
                   "and heal their allies, burn enemies from range, hold the line behind a shield, or fight up close "
                   "with the strength of the dawn behind them.",
        "lore": "Sun Clerics worship the sun itself, and their temples once stood in lands that are now mostly sand. "
                "Their faith survived the empires that built those temples. It has survived the joining of the "
                "worlds as well.",
        "specs": [
            ("Blessings", "Healer", ["Holy"],
             "Blessings clerics bless one ally, and that blessing unlocks a second set of spells cast through them. "
             "Daybreak and Sunshine heal, Radiant Cascade bounces between allies, and Solar Embrace heals the whole "
             "party. Blessing of Retribution turns aside the next harmful spell aimed at your blessed ally."),
            ("Piety", "Ranged damage", ["Holy", "Fire"],
             "Piety clerics cast from range and move between sunrise and sunset. Dawnsear sets which one you're in, "
             "so your spells lean towards holy light or solar fire. Radiant Flame burns over several turns, and "
             "Rapture pierces every immunity and hits the enemies around your target as well."),
            ("Seraphim", "Tank", ["Holy", "Physical"],
             "Seraphim clerics tank with a weapon and shield. Justicar's Wrath builds a lot of threat, Gavel of Light "
             "heals you as it strikes, and Hammer of Kings burns every enemy near you. Injunction taunts a single "
             "enemy, and Solar Prayer heals you for a large amount in an emergency."),
            ("Valkyrie", "Melee damage", ["Holy", "Fire"],
             "Valkyries fight up close and can wield a weapon in each hand from level 20. Your attacks build Solar "
             "Power towards the Dawn, and once Dawn comes you can use Sunslam, which stuns with every hit. Valkyr's "
             "Calling leaps you onto a target and bursts with holy light when you land."),
        ],
    },
    "Guardian": {
        "roles": "Tank, melee damage or support", "schools": ["Physical", "Arcane"],
        "summary": "Guardians wear plate and come out of the old city watches and caravan companies, where keeping "
                   "people alive was the whole job. They fight with energy rather than rage. A guardian can hold the "
                   "line, duel with a weapon and shield, or lead the party with songs and banners.",
        "lore": "Guardians are as likely to sing as to fight, and their songs have carried more than one broken party "
                "home. Most of them started out guarding something ordinary, a wall or a wagon, and found out they "
                "were good at it.",
        "specs": [
            ("Gladiator", "Melee damage", ["Physical"],
             "Gladiators fight with a one-handed weapon and a shield, and they train with swords, axes, maces and "
             "polearms. Centurion Strike and Press the Attack deal heavy blows, Broad Sweep hits three enemies, and "
             "Spear Throw reaches anything that runs. Final Verdict is ready again after every kill."),
            ("Inspiration", "Support", ["Physical", "Arcane"],
             "Inspiration guardians are battle bards. Your songs, presences and banners strengthen the whole party, "
             "and Soldier's Decree and Spellcaster's Decree help fighters and casters alike. Ballad of the "
             "Dragonslayer strikes every enemy with arcane force, and Voice of an Angel resets your cooldowns."),
            ("Vanguard", "Tank", ["Physical"],
             "Vanguards tank with a shield and turn every block into threat and retaliation. Bastion and Fortified "
             "Bulwark cut the damage you take, Bastion Slam hits three enemies with your shield, and Lionheart heals "
             "you. Final Verdict hits hard and heals you, but only when you're below a quarter of your health."),
        ],
    },
    "Witch Hunter": {
        "roles": "Ranged or melee damage", "schools": ["Physical", "Shadow", "Fire", "Holy"],
        "summary": "Witch Hunters wear mail and fight with Focus. Depending on the specialisation, you'll carry a "
                   "two-handed weapon, a burning blade in each hand, a heavy crossbow, or a musket with a pack of hounds at "
                   "your heels. All four are at their best against a single dangerous target.",
        "lore": "Witch Hunters track down the things that hide among ordinary people, from cultists and the risen "
                "dead to creatures nobody has a name for yet. The order was small before the worlds joined, and it was "
                "used to working quietly. Since then there's been far more work than there are hunters to do it, so "
                "they've stopped being fussy about who they take on.",
        "specs": [
            ("Black Knight", "Melee damage", ["Physical", "Shadow"],
             "Black Knights fight with a two-handed weapon. Shadow Brand burns an enemy with shadow over several "
             "turns, Noctis Blade strikes and heals you, and Gaze of the Black Knight shields you when the fight "
             "turns against you. Much of the spec is about drinking back the health your power costs you."),
            ("Boltslinger", "Ranged damage", ["Physical"],
             "Boltslingers fight with a heavy crossbow. Heartseeking Bolt, "
             "Collect Bounty and Grimshade Arbalest are heavy shots, and the spec builds towards landing them one "
             "after another. Killing a target gives you back much of what you spent on it."),
            ("Houndmaster", "Ranged damage", ["Physical", "Shadow"],
             "Houndmasters fight with a musket and a pack of shadow-bred hounds. Unleash the Hounds sends the pack "
             "in, Houndmaster's Call strikes with shadow, Quickdraw builds Focus, and Witchblaster is a heavy blast "
             "from your gun. Darkfeast lets you heal yourself between kills."),
            ("Inquisition", "Melee damage", ["Fire", "Holy"],
             "Inquisitors fight with a burning blade in each hand from level 20. Purifier's Edge burns a single "
             "enemy, Fiery Judgement burns up to four, and Smite Evil strikes up to three with holy light. The spec "
             "rewards keeping the fire going for the whole fight."),
        ],
    },
    "Templar": {
        "roles": "Tank or melee damage", "schools": ["Holy", "Physical"],
        "summary": "Templars wear leather and fight with holy power. Their attacks chain together, with an opener "
                   "leading into a follow-up and then a finishing blow, so a templar is always thinking a few moves "
                   "ahead. They can tank or deal damage.",
        "lore": "Templars swear an oath to a cause rather than a king, and they keep it whatever it costs them. Many "
                "of them serve with the Argent orders, though they'll tell you their oath came first and the order "
                "came second.",
        "specs": [
            ("Crusader", "Melee damage", ["Holy", "Physical"],
             "Crusaders build their combinations around holy strikes. Argent Blade builds your chain and heals you, "
             "Crusader's Brand makes an enemy's own attacks burn it, and Titanstrike finishes off wounded enemies. "
             "Testament of Strength lets Titanstrike hit any target for a few turns."),
            ("Oathkeeper", "Tank", ["Holy", "Physical"],
             "Oathkeepers tank with a two-handed warstaff, parrying and dodging blows rather than blocking them. "
             "Sacred Swing builds threat and raises a guard that absorbs damage, each parry makes the next one more "
             "likely, and Tome of Light cuts all the damage you take."),
            ("Zealot", "Melee damage", ["Holy"],
             "Zealots call down holy fire with their strikes. Vindication builds your chain, Divine Fury strikes "
             "every enemy at once, and Norgannon's Wrath doubles the power of the holy fire your attacks bring down."),
        ],
    },
    "Reaper": {
        "roles": "Tank or melee damage", "schools": ["Shadow", "Physical", "Frost"],
        "summary": "Reapers wear mail and walk the line between the living and the dead. They gather souls from the "
                   "fight, and their strongest attacks spend those souls. A reaper can tank with an army of spirits "
                   "behind them or deal heavy damage up close.",
        "lore": "Most people find reapers unsettling. The Forsaken find them rather good company, and it was in the "
                "Undercity that the first of them learned to gather souls without being taken by them.",
        "specs": [
            ("Domination", "Tank", ["Shadow", "Physical"],
             "Domination reapers tank, and every blow they parry becomes a soul. Dominion claims every soul on the "
             "field and triples your threat, Spectral Warden summons a guardian from the souls you've taken, and "
             "Soulshroud and Jailer's Bargain protect you when things get bad."),
            ("Harvest", "Melee damage", ["Physical", "Shadow"],
             "Harvest reapers finish what's already dying, and they can wield a weapon in each hand from level 20. Slaughter can only be used on wounded enemies and builds "
             "a lot of souls, Cull leaps in with a spinning scythe that hits every enemy, and Harvest Time and Blood "
             "Frenzy are your big cooldowns."),
            ("Soul", "Melee damage", ["Shadow", "Frost"],
             "Soul reapers wield a weapon in each hand from level 20 and spend souls as fast as they gather them. Deathchaser and Corporeal Flay deal lasting "
             "shadow and frost damage, Soulspear hurls a spear of souls at one enemy, and Death's Presence sharpens "
             "the whole party."),
        ],
    },
    "Witch Doctor": {
        "roles": "Healer or ranged damage", "schools": ["Shadow", "Nature", "Physical"],
        "summary": "Witch doctors wear leather and draw on the loa, the spirits the trolls pray to. They brew potions, "
                   "hex their enemies and call on spirits for help. A witch doctor can keep a party alive with thrown "
                   "brews, hunt with a bow and spirit glaives, or curse enemies with voodoo.",
        "lore": "The witch doctors of the Darkspear trolls have kept their people alive through more disasters than "
                "anyone else on Kalimdor. They treat the joining of the worlds as one more storm to wait out.",
        "specs": [
            ("Brewing", "Healer", ["Nature"],
             "Brewers heal by throwing potions. Soothing Juju heals the whole party, Revitalize and Mojo Beam keep "
             "healing over several turns, and ingredients like Frog Bones and Bloodthistle add protection to your "
             "brews. Master Mixologist makes your healing far stronger for a few turns."),
            ("Shadowhunting", "Ranged damage", ["Shadow", "Physical"],
             "Shadowhunters fight with a bow, spirit glaives and the help of the loa. Spirit Glaive and Spirit Eclipse hit "
             "several enemies with shadow, Rage of Bethekk and Hexing Strike call on the loa for heavy weapon blows, "
             "and Strike a Deal pays Bwonsamdi in blood for mana."),
            ("Voodoo", "Ranged damage", ["Shadow", "Nature"],
             "Voodoo witch doctors hex their enemies. Bad Juju and Hexfire are your main curses, Shadowflare is the "
             "heavy hit, and Shadow Puppets keeps shadow damage running on a target. Dark Effigy spreads Bad Juju "
             "and Hexfire to more enemies, and War Golem protects you from magic."),
        ],
    },
    "Ranger": {
        "roles": "Ranged damage, melee damage or support", "schools": ["Physical", "Nature"],
        "summary": "Rangers wear leather and guard the long roads and the edges of the map. They fight with Archery "
                   "Points, which they build with quick attacks and spend on bigger ones. Every ranger can wield a "
                   "weapon in each hand from level 20, and they're as comfortable with a bow as with a blade.",
        "lore": "The elves trained the first rangers, and these days the rangers train anyone who can walk quietly and "
                "shoot straight. They go where the patrols stop, and they're usually the first to know when "
                "something's wrong out there.",
        "specs": [
            ("Archery", "Ranged damage", ["Physical"],
             "Archers fight with a bow. Hunting Shot hits three enemies and builds Archery Points, Serrated Shot "
             "leaves a lasting wound, and Power Shot is a heavy draw. Deadshot only works on a dying enemy, so the "
             "spec is about bringing a target low and then finishing it."),
            ("Brigand", "Melee damage", ["Physical"],
             "Brigands fight up close and dirty. Viper's Bite builds points, Venom Blade strikes with a poisoned "
             "edge, and Knockout stuns an enemy and stops whatever it was casting. Cannon Blast fires a cannonball "
             "at point-blank range."),
            ("Farstrider", "Support", ["Physical", "Nature"],
             "Farstriders fight with falcons, horns and poisoned arrows. Battle Screech raises the attack and spell "
             "power of the whole party, Horn of Perseverance cuts the damage they take, and Falconstrike sends your "
             "bird after a target."),
        ],
    },
})

# ------------------------------------------------------- batch 4: Pyromancer, Necromancer, Knight of Xoroth,
# ------------------------------------------------------- Felsworn, Chronomancer, Bloodmage, Barbarian
BLURBS.update({
    "Pyromancer": {
        "roles": "Healer or ranged damage", "schools": ["Fire"],
        "summary": "Pyromancers wear cloth and fight with fire, far more recklessly than any mage would. They can "
                   "stack burns on their enemies and detonate them, cast the fire of the dragon aspects, or heal with "
                   "the flame of the phoenix. Every pyromancer spell is fire of one kind or another.",
        "lore": "The mages think the pyromancers are going to burn down a city one day, and the pyromancers think the "
                "mages lack ambition. Both are probably right. The dragon aspects are said to have taught the first of "
                "them.",
        "specs": [
            ("Draconic", "Ranged damage", ["Fire"],
             "Draconic pyromancers cast the fire of the dragon aspects. Echo of Nozdormu strikes and shortens your "
             "cooldowns, Dragonfire and Dragon's Wrath deal heavy fire damage, and Burning Brand makes an enemy "
             "explode into the ones around it. Inner Flame blesses the whole party."),
            ("Flameweaving", "Healer", ["Fire"],
             "Flameweavers heal with phoenix fire. Cinderheart heals an ally, Kael's Command sends your Phoenix "
             "dormant to radiate healing across the party, and Sunstrider Array gives you a short window of much "
             "stronger healing. Your heals also leave a shield on whoever you heal."),
            ("Incineration", "Ranged damage", ["Fire"],
             "Incinerators stack burns and then set them off. Scalding Brand and Pillar of Flame keep fire burning on "
             "your targets, Explode detonates them, and Firefall and Firebomb hit whole groups. Flames of the "
             "Firelord makes all your damage much stronger for a few turns."),
        ],
    },
    "Necromancer": {
        "roles": "Ranged damage", "schools": ["Shadow", "Frost", "Physical"],
        "summary": "Necromancers wear cloth and command the dead. They draw on Life Force to raise and keep their "
                   "minions, spread plague and kill with a deathly cold. A necromancer stays behind their servants and "
                   "lets the dead take the blows.",
        "lore": "Necromancy is outlawed almost everywhere and practised almost everywhere anyway. Since the Scourge "
                "fell, the necromancers who stayed behind have been trying to prove the craft can be used for "
                "something other than conquest. They haven't convinced many people yet.",
        "specs": [
            ("Animation", "Ranged damage", ["Shadow", "Physical"],
             "Animators build an army. Raise: Abomination, Animate: Bone Wraith and Animate: Tomb King each call a "
             "different servant, and your talents make them stronger and cheaper to raise. Bone Tithe drains your "
             "minions into a shield for you, and Foul Invocation turns you into a monstrosity for a few turns."),
            ("Death", "Ranged damage", ["Shadow"],
             "Death necromancers spread plague. Noxious Corpserot and Virulency are lasting diseases, Lichplague "
             "makes them worse, and Plaguebomb spreads sickness across every enemy. Lich Bolt is your heavy single "
             "hit, and your diseases do more as the target weakens."),
            ("Rime", "Ranged damage", ["Frost"],
             "Rime necromancers kill with frost. Glacial Impact hits hard, Soulfreeze spreads frost through a target "
             "when you land a critical, and Animate: Frost Wyrm breathes on a whole group. Lich Form strengthens your "
             "frost spells, and Frigid Ward shields an ally."),
        ],
    },
    "Knight of Xoroth": {
        "roles": "Tank or melee damage", "schools": ["Fire", "Shadow", "Physical"],
        "summary": "Knights of Xoroth wear plate and took the warlock's bargain onto the battlefield. They fight with "
                   "rage and build Deathfire, which they spend on their strongest attacks. They summon imps and "
                   "demons, burn their enemies with shadowflame, and can tank or deal damage.",
        "lore": "The Knights of Xoroth are feared on every battlefield they ride onto, and most of them like it that "
                "way. They claim they control the fire they carry, and so far most of them have been right.",
        "specs": [
            ("Defiance", "Tank", ["Fire", "Shadow"],
             "Defiance knights tank behind a shield and a swarm of imps. Shieldgore builds a lot of threat, Call: "
             "Hellfire Abyssal brings a demon to fight beside you, and Suffuse and Sacrificial Circle heal you. "
             "Legion's Presence raises the damage of the whole party."),
            ("Hellfire", "Melee damage", ["Fire", "Shadow"],
             "Hellfire knights fight with shadowflame. Hellmaw strikes and keeps burning, Flamewrath swings a weapon "
             "wreathed in fire, and Unseal tears open a rift of shadow on an enemy. Demon Heart restores rage and "
             "builds Deathfire."),
            ("War", "Melee damage", ["Physical", "Fire"],
             "War knights are butchers. Gore is a quick strike that banks Deathfire, and Brimstone Bludgeon and "
             "Skulltaker spend it on heavy blows. Fury of Xoroth sometimes makes your strikes hit a second time "
             "with fire."),
        ],
    },
    "Felsworn": {
        "roles": "Tank, ranged or melee damage", "schools": ["Fire", "Shadow", "Physical"],
        "summary": "The Felsworn wear leather and took fel magic into their own bodies so they could hunt demons with "
                   "it. They fight with Felfury, which builds as they fight and pays for their strongest moves. They "
                   "can cast shadowflame, fight with glaives, or tank as a demon.",
        "lore": "The fel changed the Felsworn in ways they can't undo, and they don't apologise for the price. They "
                "go where the demons are, which since the worlds joined has meant almost everywhere.",
        "specs": [
            ("Infernal", "Ranged damage", ["Fire", "Shadow"],
             "Infernal felsworn cast shadowflame. Immolation Aura burns everything around you, Bane of Chaos ruins a "
             "target slowly, and Annihilation sharply raises your chance of a critical strike for a short time. Your "
             "critical strikes can call down infernals."),
            ("Slayer", "Melee damage", ["Physical", "Fire"],
             "Slayers fight with a glaive in each hand from level 20. Fury of the Illidari and Felhoof Charge build "
             "Felfury, Annihilan Strike lands one huge blow, and Chaos Storm spins through every enemy. Oblivion "
             "keeps raising your damage for as long as your critical strikes keep landing."),
            ("Tyrant", "Tank", ["Physical", "Shadow"],
             "Tyrants tank as a demon that gets stronger every time it's attacked. Avoiding blows builds Felfury and "
             "heals you, Tyrannical Resolve builds threat, and Hateforged Barrier shields you. Whispers of the Pit "
             "stuns and interrupts up to five enemies."),
        ],
    },
    "Chronomancer": {
        "roles": "Healer or ranged damage", "schools": ["Arcane"],
        "summary": "Chronomancers wear cloth and bend time with arcane magic. They can fight with a wand and strange "
                   "devices, let decay work on a target across many turns, or heal by undoing wounds rather than "
                   "closing them.",
        "lore": "Chronomancers learned their art from the bronze dragons of the Unwound Hours, or claim they did. "
                "They talk about the past as if it were somewhere they'd recently visited, and some of them are "
                "probably telling the truth.",
        "specs": [
            ("Artificer", "Ranged damage", ["Arcane"],
             "Artificers fight with a wand and the Continuum devices they build, running one device at a time. "
             "Singularity Core empowers your wand, Flux Emitter spreads its attacks wide, and Paradox Cannon restores "
             "your mana. Crystal Cannon and Shatter Echo add extra wand strikes."),
            ("Infinite", "Ranged damage", ["Arcane"],
             "Infinite chronomancers rot their targets through time. Melt Reality and Timerend deal damage over many "
             "turns, Clasp of Infinity slows enemies to a crawl, and Gravity Bomb hits a group. Incarnation of Chaos "
             "turns you into chaos itself for a short time."),
            ("Time", "Healer", ["Arcane"],
             "Time chronomancers heal by undoing wounds. Epoch is your main heal, and your Aeons change how it "
             "works, turning it into a shield, into healing that keeps arriving, or into one hard burst. Fabric of "
             "Time reaches back to reverse an ally's damage, and Fortify Timeline heals the whole party."),
        ],
    },
    "Bloodmage": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Shadow", "Physical"],
        "summary": "Bloodmages wear leather and pay for their power in blood. They fight with rage and draw on their "
                   "own vitality, then take blood back from their enemies to keep going. A bloodmage can fight up "
                   "close, tank, heal or cast.",
        "lore": "Blood magic began among the blood elves of Quel'Thalas and has spread further than its founders ever "
                "meant it to. Most bloodmages will tell you it's no more dangerous than any other magic, and most of "
                "them have the scars to argue otherwise.",
        "specs": [
            ("Accursed", "Melee damage", ["Shadow", "Physical"],
             "Accursed bloodmages fight up close in cursed forms. Veinburst builds rage, Aortic Assault strikes "
             "everything around you, Reave finishes off wounded enemies, and Finger of Death deals heavy shadow "
             "damage. Your strikes heal you as they land."),
            ("Eternal", "Tank", ["Shadow", "Physical"],
             "Eternal bloodmages tank by refusing to die. Being struck shields you, Bloodfang Bite returns rage and "
             "heals you, and Blood Howl sharply raises your threat. Apotheosis cuts the damage you take and raises "
             "the healing you receive."),
            ("Fleshweaver", "Healer", ["Shadow"],
             "Fleshweavers heal by hurting. The damage you deal spills onto your allies as healing, Crimson Tide "
             "bleeds a group of enemies while making your next spells stronger, and Bloodthorns hardens an ally's "
             "armour."),
            ("Sanguine", "Ranged damage", ["Shadow"],
             "Sanguine bloodmages cast blood magic from range. Malediction makes a target take more spell damage, "
             "Atherann's Anguish hits up to five enemies over time, and Vampiric Fang drains a target to heal you."),
        ],
    },
    "Barbarian": {
        "roles": "Ranged damage, melee damage or support", "schools": ["Physical", "Frost"],
        "summary": "Barbarians wear leather and fight with energy and a short temper. They can use almost any weapon, "
                   "thrown ones included. A barbarian can crush enemies up close, rally the whole warband with ale and "
                   "the cold of the north, or throw spears and axes from range.",
        "lore": "The barbarian clans of the north fight the way their ancestors did, loudly and all at once. They drink "
                "to the dead before every battle and after it as well, and they've never seen a reason to change "
                "either habit.",
        "specs": [
            ("Ancestry", "Melee damage or support", ["Physical", "Frost"],
             "Ancestry barbarians make the whole warband stronger. Splash Zone and Clanlord's Totem raise the party's "
             "damage, Hodir's Wrath and Breath of the North hit groups with frost, and Ancestor's Call summons a "
             "spirit to fight beside you."),
            ("Brutality", "Melee damage", ["Physical"],
             "Brutality barbarians can wield a weapon in each hand from level 20. Savage Strike and Hullbreaker hit "
             "hard, Brutal Swing hits three enemies, and Decapitate finishes off the wounded. Outrage makes you "
             "faster and deadlier for a few turns, but you take more damage while it lasts."),
            ("Headhunting", "Ranged damage", ["Physical"],
             "Headhunters throw spears and axes. Gutspiller and Berserker Axe deal lasting damage, your throws "
             "sometimes send a second weapon flying, and Ancestral Keg sets down a keg the whole party drinks from "
             "to heal."),
        ],
    },
})

# ---------------------------------------------------------------------------------------------- class 31 (20 Dec 2026)
BLURBS.update({
    "Tideweaver": {
        "roles": "Tank, healer or ranged damage", "schools": ["Frost", "Shadow", "Nature"],
        "summary": "Tideweavers wear cloth and fight with Mana and the Tide. Spirit is everything to them: it's their "
                   "spell power, their healing and, for the tank, the health they win back every turn. The Tide rises "
                   "to five and falls back to nothing, and each specialisation plays it a different way.",
        "lore": "When the worlds joined, raw magic sank into the sea and woke the leviathans sleeping at the bottom. "
                "Some of them bled, and the blood spread along every coast. A fisherman cut on a net, a swimmer "
                "who came through in open water, a dockhand who fell off a pier: months later they could feel the "
                "tide turning a hundred miles away. Nobody trains them in a hall. They find each other on docks and "
                "beaches, and the older ones teach the newer ones how not to drown in it.",
        "specs": [
            ("Leviathan", "Tank", ["Frost"],
             "Leviathans take Leviathan Form, a hulking sea giant whose armour and regeneration hold the line. Every "
             "blow that lands on you rises the tide. At the crest you can swell up for a big hit, break into "
             "Barnacle Skin, or Bleed the Tide to heal. Bellow of the Deep taunts and Fluke Sweep cleaves."),
            ("Wellspring", "Healer", ["Frost"],
             "Wellsprings keep currents flowing on the party, and with three of them running the tide rises by "
             "itself. Spring Tide is the great wave at the crest; Over the Banks spills the tide out as fresh "
             "currents. Current washes poison and disease away as it heals."),
            ("Abyss", "Ranged damage", ["Shadow", "Frost"],
             "Abyss casters push enemies back down the turn order with Pressure, then crush them. Holding the crest "
             "is The Crush; breaking it is Hadal Collapse; Surface lets the tide go for Mana and a quicker turn. "
             "Black Brine, Leech of the Deep and Silt Plume keep the cold working between the big hits."),
            ("Tempest", "Ranged damage", ["Nature", "Frost"],
             "Tempest casters ride a tide that floods and ebbs on its own: single-target spells hit harder on the "
             "way up, row spells on the way down. Groundswell grows every wave cast in a row, and Rogue Wave crashes "
             "at the top of the flood."),
        ],
    },
})


def info(class_name):
    return BLURBS.get(class_name) or {"roles": "", "schools": [], "summary": "", "lore": "", "specs": []}


def blurb(class_name):
    """(roles, summary), for anything that only wants the short version."""
    i = info(class_name)
    return i["roles"], i["summary"]

# ---------------------------------------------------------------------------------------------- class 32 (28 Dec 2026)
BLURBS.update({
    "Legionnaire": {
        "roles": "Tank, melee or ranged damage", "schools": ["Physical", "Fire", "Frost", "Nature"],
        "summary": "Legionnaires wear plate and fight with Force, one bar that every specialization fills its own way: by being hit, by hitting, or by winding up. They run on Strength, Attack Power "
                   "and the weapon in their hand, whatever the blow turns into.",
        "lore": "When the two worlds met, the shock of it went through everybody. It knocked most of them down. In a few of them it never came out again. The first ones met by accident, on the one road, "
                "in the same bad week, and they stood in it together because nobody else could. They called themselves a legion as a joke, since there were nine of them. There are a good many more now. "
                "They'll tell you that you don't learn it. You get hit very hard, once, and you find out if you've kept it.",
        "specs": [
            ("Requital", "Tank", ["Physical", "Fire", "Frost", "Nature"],
             "Everything you do to him, you get back. In Payback Stance you retaliate against every enemy that hits you, and your temper decides what it turns into: Fire burns a crowd, Frost weakens "
             "a big hitter, Storm jumps to the others and Stone breaks armor. Everything You Gave Me lets it all go."),
            ("Ravager", "Melee damage", ["Physical"],
             "Ravagers build Force with every swing and put all of it into one blow. A finisher leaves a follow-through: for the next two turns your swings carry into a second enemy and cost nothing. "
             "Use a two-hander for the heavy hits, or a weapon in each hand to keep it going longer."),
            ("Cataclysm", "Ranged damage", ["Physical", "Fire", "Nature"],
             "Cataclysms stand in the back row with a shield and a weapon, and throw what comes off them. Draw back once to hit a whole row, and twice to hit everybody. Each throw changes the ground, and the ground changes the next "
             "one: stone, then fire, then storm."),
        ],
    },
})
