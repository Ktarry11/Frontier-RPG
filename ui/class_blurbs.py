"""What each class is, for the character creation panel.

Kyle, 11 Dec 2026: "it's a big box showing only HP and Mana. With 30 classes, a one-line role and fantasy summary
would help a lot... include potential specs for each class bro. potential specs and what they are... some lore... no
AI tics, full sentences", then of the Witch Hunter sample, "Can we say what style theyll use? Like physical, shadow,
holy, nature", and "dont forget enhancement can tank, and also frost mage can be a healer too".

Each class has its roles, the kinds of damage it deals, a paragraph on how it plays, a paragraph of lore, and its
specialisations in talent tree order (data/talents/<class>_*.json). Each specialisation has its name, what it does in
a party, the kinds of damage it deals (from the ability tags in data/abilities and the trees themselves), and a short
paragraph on how it plays.
"""

#: colour for each kind of damage, as the panel draws its tags
SCHOOL_COLOURS = {
    "Physical": (205, 195, 180), "Shadow": (176, 130, 230), "Holy": (240, 215, 120), "Fire": (245, 140, 70),
    "Frost": (130, 200, 245), "Nature": (130, 210, 110), "Arcane": (225, 140, 230),
}

BLURBS = {
    "Warrior": {
        "roles": "Tank or melee damage", "schools": ["Physical"],
        "summary": "Warriors are the heavily armoured fighters at the front of every party. They build up rage by "
                   "hitting things and being hit, and they spend it on powerful strikes, shouts that strengthen the "
                   "party, and defensive stances that keep them alive. They wear plate and can use almost any weapon.",
        "lore": "Every army that has ever marched across these lands has been built around its warriors. The orcs of "
                "Durotar still test their young in the Valley of Trials, and plenty of people who woke up here with "
                "nothing found out quickly that a shield was the most useful thing they could hold.",
        "specs": [
            ("Arms", "Melee damage", ["Physical"],
             "You fight with a two-handed weapon and land a small number of very heavy blows. Your strikes open "
             "wounds and weaken the target, and your best moves come when the enemy is already badly hurt."),
            ("Fury", "Melee damage", ["Physical"],
             "You carry a weapon in each hand and attack quickly and constantly. The angrier you get, the faster "
             "you swing, and your damage keeps climbing for as long as you can stay on the target."),
            ("Protection", "Tank", ["Physical"],
             "You fight with a one-handed weapon and a shield, and your job is to keep every enemy attacking you "
             "instead of your friends. You block, absorb and shrug off punishment, and you have a taunt for anything "
             "that wanders off."),
        ],
    },
    "Rogue": {
        "roles": "Melee damage", "schools": ["Physical", "Nature"],
        "summary": "Rogues are quick, lightly armoured fighters who rely on energy rather than mana. Their attacks "
                   "build combo points on a target, and they spend those points on finishing moves that deal heavy "
                   "damage or cripple the enemy. They coat their blades in poison and can slip into stealth to choose "
                   "how a fight begins.",
        "lore": "Rogues work for whoever pays, and in a world that's still being stitched together there's always "
                "somebody paying. The goblin ports of the south coast are full of them, and so are the halls of the "
                "Undercity.",
        "specs": [
            ("Assassination", "Melee damage", ["Physical", "Nature"],
             "You lean on poisons and bleeds that pile up on a target over time. Your finishing moves get stronger "
             "the more of your poison is already working, so a patient Assassination rogue kills very efficiently."),
            ("Combat", "Melee damage", ["Physical"],
             "You fight in the open with fast, relentless weapon work. You gain energy more quickly than the other "
             "rogues and spend it on a steady stream of attacks, so your damage stays high in long fights."),
            ("Subtlety", "Melee damage", ["Physical"],
             "You work from the shadows, opening fights from stealth with enormous hits. Your talents reward "
             "slipping back into hiding and striking again, which gives you the biggest bursts of any rogue."),
        ],
    },
    "Hunter": {
        "roles": "Ranged damage", "schools": ["Physical", "Arcane", "Nature", "Fire"],
        "summary": "Hunters fight from range with a bow, a crossbow or a gun, and they never go anywhere without "
                   "their pet. The pet holds enemies in place or protects you while you shoot, and you can lay traps "
                   "on the ground for anything that gets too close. Hunters wear mail and use mana for their shots "
                   "and stings.",
        "lore": "The Barrens and the forests of Ashenvale feed whole towns through their hunters. When the worlds "
                "came together the animals changed faster than the people did, and the hunters were the first to "
                "notice and the first to adapt.",
        "specs": [
            ("Beast Mastery", "Ranged damage", ["Physical"],
             "Your pet is the sharper half of the partnership, and most of your talents make it stronger, faster "
             "and harder to kill. You still shoot, but much of your damage comes from the animal at your side."),
            ("Marksmanship", "Ranged damage", ["Physical", "Arcane"],
             "You're a precise shot who does the most damage from long range. Your talents improve your aimed "
             "shots and your arcane shots, and you're at your best against a single target that can't reach you."),
            ("Survival", "Ranged damage", ["Physical", "Nature", "Fire"],
             "You rely on traps, stings and instinct to stay alive and keep enemies where you want them. Fire and "
             "frost traps, poisons and quick reactions make you the hardest hunter to pin down."),
        ],
    },
    "Mage": {
        "roles": "Ranged damage or healer", "schools": ["Arcane", "Fire", "Frost"],
        "summary": "Mages are cloth-wearing spellcasters who deal huge damage from the back row. They command arcane "
                   "magic, fire and frost, and they have plenty of ways to slow, freeze or move enemies so that "
                   "nothing reaches them. Their spells use a lot of mana, so a mage has to manage it carefully in a "
                   "long fight.",
        "lore": "Magic here can be studied like any other subject, and the mages who study it hardest have been "
                "doing so for centuries. A surprising number of newcomers took to it straight away, since it rewards "
                "the kind of careful reading most of them already knew how to do.",
        "specs": [
            ("Arcane", "Ranged damage", ["Arcane"],
             "You draw on raw magical power, turning your intellect into armour, a deeper pool of mana and "
             "devastating arcane spells. It's the most mana-hungry style of mage and the hardest hitting when it's "
             "managed well."),
            ("Fire", "Ranged damage", ["Fire"],
             "You set things alight and keep them burning. Your critical strikes leave lasting fire on the target "
             "and power up your next spells, so a good run of luck turns into a very large explosion."),
            ("Frost", "Ranged damage or healer", ["Frost", "Holy"],
             "Most frost mages slow and freeze their enemies and break them apart while they can't move. Some learn "
             "to hold the Light in frozen form instead, and those mages can heal the party with it."),
        ],
    },
    "Warlock": {
        "roles": "Ranged damage", "schools": ["Shadow", "Fire"],
        "summary": "Warlocks are cloth-wearing casters who deal damage with curses, shadow magic and fire. They "
                   "always have a summoned demon fighting beside them, and they can trade their own health for mana "
                   "when they run low. Their damage tends to build slowly and then never stop.",
        "lore": "Warlocks make bargains that other casters won't, and most of them would tell you the price was worth "
                "it. The Burning Legion taught this world to fear demons, and the warlocks decided to learn from them "
                "instead.",
        "specs": [
            ("Affliction", "Ranged damage", ["Shadow"],
             "You cover your enemies in curses and corruption that deal damage over a long time. Once your spells "
             "are working you can move between targets and let them all suffer at once."),
            ("Demonology", "Ranged damage", ["Shadow", "Fire"],
             "Your demon is stronger and you're tougher for having it. You borrow its power and pay for it in "
             "flesh, which makes you the hardest warlock to kill and lets the demon do a great deal of the work."),
            ("Destruction", "Ranged damage", ["Shadow", "Fire"],
             "You throw shadow and fire as fast as you can and spend everything at once. It's the quickest damage "
             "a warlock can deal, though it leaves you with little in reserve when the burst is over."),
        ],
    },
    "Priest": {
        "roles": "Healer or ranged damage", "schools": ["Holy", "Shadow"],
        "summary": "Priests are cloth-wearing casters who serve the Light, and most parties want one along. Two of "
                   "their specialisations heal, one by preventing damage and one by restoring it, while the third "
                   "turns away from the Light and fights with shadow magic.",
        "lore": "Priests answer to the Light, and some of them have started answering to something darker. The "
                "Forsaken kept their priests when they lost almost everything else, which tells you how much faith "
                "matters to people who have nothing left.",
        "specs": [
            ("Discipline", "Healer", ["Holy"],
             "You stop damage before it lands by wrapping your allies in shields. You heal as well, but your "
             "strength is preventing harm, so the party takes less in the first place."),
            ("Holy", "Healer", ["Holy"],
             "You're the Light's own healer, with powerful direct heals, healing over time and spells that restore "
             "the whole group at once. No other priest heals as much when things go badly."),
            ("Shadow", "Ranged damage", ["Shadow"],
             "You leave the Light behind and attack with creeping shadow magic. Your spells deal damage over time "
             "and wear down the mind, and you heal yourself a little with every hit."),
        ],
    },
    "Druid": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Arcane", "Physical"],
        "summary": "Druids are shapeshifters who can fill almost any role in a party. They take the form of a bear to "
                   "tank, a cat to fight up close, or a moonkin to cast spells, and in their own form they heal with "
                   "slow, steady nature magic. They wear leather and use mana, rage or energy depending on their form.",
        "lore": "The druids of Moonglade and Thunder Bluff have kept the balance of the wild for longer than anyone "
                "can remember. The joining of the worlds threw that balance badly out, and they've been working "
                "without rest to put it right ever since.",
        "specs": [
            ("Balance", "Ranged damage", ["Arcane", "Nature"],
             "You fight from range with the light of the sun and the moon. Your spells move between nature and "
             "arcane, and each one makes the next stronger, so your damage builds in waves."),
            ("Feral Combat", "Tank or melee damage", ["Physical"],
             "You change into a bear to tank or a cat to deal damage, and you stop talking and start biting. The "
             "same talents serve both forms, so a feral druid can switch roles from one fight to the next."),
            ("Restoration", "Healer", ["Nature"],
             "You heal with nature magic that grows over time. Your heals keep working long after you've cast them, "
             "so you keep the whole party standing by staying ahead of the damage."),
        ],
    },
    "Shaman": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Fire", "Frost", "Physical"],
        "summary": "Shamans call on earth, fire, water and air, and they set totems on the ground that strengthen the "
                   "party or harm their enemies. They can throw lightning from range, imbue their weapons with the "
                   "elements and fight up close, or heal with the tide. They wear mail and carry a shield when they "
                   "need one.",
        "lore": "Shamans speak with the elements, and the spirits listen to them when they ask respectfully. Since "
                "the worlds joined the elements have been restless, and the shamans of Durotar and Mulgore are kept "
                "busier than they've ever been.",
        "specs": [
            ("Elemental", "Ranged damage", ["Nature", "Fire", "Frost"],
             "You fight from range with lightning, lava and frost, and your totems feed your spells. Your shocks hit "
             "instantly and your lightning bolts hit hard, which makes you a strong caster in any party."),
            ("Enhancement", "Melee damage or tank", ["Physical", "Nature", "Fire", "Frost"],
             "You fight with your weapons charged by the elements, striking like a warrior with fire and frost "
             "behind every blow. Take up the Earthen Guardian and you can stand as the earth itself and tank, "
             "holding enemies on you while your shocks keep their attention."),
            ("Restoration", "Healer", ["Nature"],
             "You heal with the tide, using chains of healing that leap between allies and totems that keep the "
             "party topped up. You're also good at shielding allies before the damage comes."),
        ],
    },
    "Paladin": {
        "roles": "Tank, healer or melee damage", "schools": ["Holy", "Physical"],
        "summary": "Paladins are holy warriors in plate who can tank, heal or fight with equal skill. They place "
                   "blessings on their allies, wear protective auras, and bring the Light down on their enemies with "
                   "heavy weapons. Every paladin uses mana, even the ones at the front of the fight.",
        "lore": "Paladins swear themselves to the Light and carry it into battle in heavy armour. The Argent orders "
                "took in anyone willing to take the oath after the worlds joined, and more newcomers took it than "
                "anyone expected.",
        "specs": [
            ("Holy", "Healer", ["Holy"],
             "You pour strong, steady healing into one ally at a time. You're at your best keeping a tank alive "
             "through heavy damage, and your plate lets you survive mistakes that would drop a cloth healer."),
            ("Protection", "Tank", ["Holy", "Physical"],
             "You fight with a shield of the Light, absorbing and blocking blows while holy damage keeps enemies "
             "fixed on you. You're especially good at holding many enemies at once."),
            ("Retribution", "Melee damage", ["Holy", "Physical"],
             "You fight with a two-handed weapon and deliver holy damage at the end of it. Your seals and "
             "judgements turn each swing into a burst of the Light."),
        ],
    },
    "Stormbringer": {
        "roles": "Ranged damage or support", "schools": ["Nature", "Frost"],
        "summary": "Stormbringers are casters who take hold of the weather and point it at their enemies. Instead of "
                   "spending mana freely, many of their spells build up a charge that they release all at once, and "
                   "they have to judge how far to push it before it bursts. Like shamans, they wear mail.",
        "lore": "Stormbringers learned their craft on the open coasts, where the weather is the most dangerous thing "
                "in the world. They don't ask the storm for help the way a shaman would. They take hold of it and "
                "point it where they want it to go.",
        "specs": [
            ("Lightning", "Ranged damage", ["Nature"],
             "You build static with every spell and release it in one huge thunderclap. It's a style of big, "
             "carefully timed hits, where knowing when to discharge is the whole skill."),
            ("Maelstrom", "Ranged damage", ["Frost", "Nature"],
             "You drown the battlefield in frost and flood, hitting many enemies at once. Your intellect makes you "
             "faster, so the more you invest in it the more often you get to cast."),
            ("Wind", "Support", ["Nature"],
             "You're a support caster whose winds carry the whole party. An air elemental fights beside you, and "
             "your spells speed up and strengthen your allies as well as harming your enemies."),
        ],
    },
    "Tinker": {
        "roles": "Healer, ranged or melee damage", "schools": ["Fire", "Physical"],
        "summary": "Tinkers are engineers who fight with the machines they build. They throw bombs and napalm, patch "
                   "up their friends with field repairs, or climb into a powered suit and wade in. They wear mail and "
                   "run their devices on mana.",
        "lore": "The goblins built the first tinker kits for profit, and the gnomes improved them out of spite. "
                "Newcomers who'd worked with machines back home took to tinkering faster than almost anyone, and some "
                "of their ideas have made the goblins very nervous.",
        "specs": [
            ("Demolition", "Ranged damage", ["Fire"],
             "You stack napalm on a target and then set the whole pile alight at once. The more you've built up "
             "before the detonation, the bigger the bang."),
            ("Invention", "Healer", ["Fire"],
             "You're a field engineer who repairs one ally at a time, and anything you over-heal washes across the "
             "rest of the party. You heal well and you're hard to catch without something clever in your bag."),
            ("Mechanics", "Melee damage", ["Physical", "Fire"],
             "You fight from inside a powered Mechsuit with a construct at your side. You're a bruiser in the thick "
             "of the fight, hitting hard and taking a beating that would flatten most engineers."),
        ],
    },
    "Venomancer": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Shadow", "Physical"],
        "summary": "Venomancers follow the spider loa and fight with poison and chitin. They take the shape of a "
                   "beetle to tank or a spider to hunt, poison enemies from a distance, or heal with the loa's "
                   "blessing. Their poisons work slowly, and a venomancer wins long fights.",
        "lore": "Venomancers follow Shadra, the spider loa of the trolls, and they're not welcome in most polite "
                "company. They've never much cared about that. Their poisons heal as well as kill, and a party that "
                "travels with one rarely complains for long.",
        "specs": [
            ("Fortitude", "Tank", ["Nature", "Physical"],
             "You take beetle form and turn every blow you take into rage. Your hard chitin soaks up damage, and "
             "the rage you build pays for strikes that punish anything attacking you."),
            ("Stalking", "Melee damage", ["Shadow", "Nature"],
             "You take spider form and hunt up close with shadow venom. Your finishing moves leave poison that rots "
             "a target from within long after you've moved on."),
            ("Venom", "Ranged damage", ["Nature", "Shadow"],
             "You're a poison caster who attacks from range with rot and spores. Your intellect becomes both damage "
             "and speed, so the poisons spread faster the stronger you get."),
            ("Vizier", "Healer", ["Nature"],
             "You heal with Shadra's grace, and your intellect makes your heals both stronger and more likely to "
             "land as critical heals. You're an unusual healer, and a very effective one."),
        ],
    },
    "Primalist": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Nature", "Physical", "Fire"],
        "summary": "Primalists draw on the oldest powers of the land, the stone, the beasts and the deep green "
                   "places. They wear plate and can fill any role, calling up the earth from range, healing with "
                   "hammer blows, standing as a living mountain, or hunting with a beast beside them.",
        "lore": "Primalists draw on powers older than the spirits the shamans speak to. The dwarves of the mountains "
                "and the tauren of the plains both claim to have taught the first of them, and neither side will let "
                "the argument go.",
        "specs": [
            ("Geomancy", "Ranged damage", ["Nature", "Fire"],
             "You shape the earth from range, building up momentum with every spell and spending it on one target "
             "in a single crushing blow. You're a caster in plate, which makes you very hard to stop."),
            ("Grovekeeper", "Healer", ["Nature", "Physical"],
             "You fight with a hammer and heal with every blow you land. Your heals in turn make your next hits "
             "stronger, so a grovekeeper stays in the fight instead of hanging back."),
            ("Mountain King", "Tank", ["Physical", "Nature"],
             "You're a stone-clad thane who turns every dodged blow into rage. You grow faster the longer a fight "
             "goes on, and you hold enemies on you with sheer stubbornness."),
            ("Wildwalker", "Melee damage", ["Physical", "Nature"],
             "You hunt in the thick of the fight with a beast at your heel. Together you open wounds that keep "
             "bleeding, and you turn those bleeds into even more damage."),
        ],
    },
    "Runemaster": {
        "roles": "Ranged or melee damage", "schools": ["Frost", "Fire", "Nature", "Arcane", "Physical"],
        "summary": "Runemasters carve power into their weapons and into the air around them. Their attacks build "
                   "runes of frost, fire and air, and they spend those runes on powerful strikes that take on the "
                   "element of the runes they used. Runemasters wear mail and carry their runes on their weapons.",
        "lore": "Runemasters carve power into stone, steel and skin, and the oldest runes are older than any of the "
                "kingdoms. Most of them learned from fragments and guesswork, because the people who once knew the "
                "craft properly have been gone a very long time.",
        "specs": [
            ("Engravement", "Melee damage", ["Frost", "Fire", "Nature", "Physical"],
             "You fight up close, weaving ordinary attacks with rune strikes that set off bursts of elemental power. "
             "Your weapon carries an engraving that decides which element it favours."),
            ("Glyphic", "Ranged damage", ["Arcane", "Frost", "Fire"],
             "You're a caster who chains frost, fire and arcane glyphs together, and the chain ends in a huge burst "
             "of damage. Getting the order of your glyphs right is the heart of the spec."),
            ("Riftblade", "Melee damage", ["Frost", "Fire", "Nature", "Physical"],
             "You swing a two-handed runeblade and weave elemental strikes between your swings. It's a heavy, "
             "rhythmic style that hits hard once the runes are flowing."),
        ],
    },
    "Cultist": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Shadow", "Physical"],
        "summary": "Cultists draw power from the void and build up Insanity as they fight. The more Insanity they "
                   "carry, the harder they hit, but pushing it too far is dangerous, and a cultist has to know when "
                   "to spend it. They can fill any role in a party.",
        "lore": "Cultists listen to voices that come from very deep and very far away, and they've learned to use "
                "what they hear. Nobody trusts them, which suits them perfectly. They fight as hard as anyone when it "
                "counts, and the voices seem to approve.",
        "specs": [
            ("Corruption", "Ranged damage", ["Shadow"],
             "You're a ranged caster who builds Insanity with shadow spells and spends it on devastating ones. Your "
             "damage climbs as your Insanity does, and timing the spend is what separates a good corruptor from a "
             "dead one."),
            ("Dreadnought", "Tank", ["Shadow", "Physical"],
             "You tank with a sword and shield, and your blocks and strikes feed the void. You spend your Insanity "
             "on strikes that hold enemies on you and keep you standing."),
            ("Godblade", "Melee damage", ["Shadow", "Physical"],
             "You're a shadow bruiser with a heavy weapon, turning Insanity into crushing strikes. You can take a "
             "beating and give one back."),
            ("Heretic", "Healer", ["Shadow"],
             "You heal by harming. The shadow you turn on your enemies mends the allies around them, so you're "
             "always attacking while you keep the party alive."),
        ],
    },
    "Starcaller": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Arcane", "Physical", "Frost"],
        "summary": "Starcallers serve the moon and fight with starlight. Many of their abilities run on energy and "
                   "build up stars that power their stronger moves, and they can fill any role, from a moonlit "
                   "guardian at the front to an archer at the back.",
        "lore": "Starcallers are servants of the moon, most of them trained by the night elves of Ashenvale and "
                "Teldrassil. They watch the sky for omens, and lately the sky has been giving them a great deal to "
                "watch.",
        "specs": [
            ("Moon Guard", "Tank", ["Arcane", "Physical"],
             "You guard the party behind starlight and strike back with it. You build up and spend stars on two "
             "separate tracks, one for holding enemies and one for protecting yourself."),
            ("Moon Priest", "Healer", ["Arcane"],
             "You heal with moonlight, and your energy feeds both healing spells and ranged attacks that help your "
             "allies. You're a healer who's never quite out of the fight."),
            ("Sentinel", "Ranged damage", ["Arcane", "Physical"],
             "You're a ranged hunter who looses arrows of starlight. Your shots build up scattered stars and mana, "
             "and you spend both on your strongest attacks."),
            ("Warden", "Melee damage", ["Arcane", "Physical"],
             "You fight fast and close with twin blades, draining your enemies' magic as you go. It's a quick, "
             "aggressive style that rewards keeping up the pressure."),
        ],
    },
    "Sun Cleric": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Holy", "Fire"],
        "summary": "Sun Clerics worship the sun and fight with its light and heat. They can bless and heal their "
                   "allies, sear their enemies from range, hold the line behind a shield, or fight up close with "
                   "fists of light. Their faith is old and it's growing again.",
        "lore": "Sun Clerics worship the sun itself, and their temples once stood in lands that are now mostly sand. "
                "Their faith survived the empires that built those temples. It has survived the joining of the "
                "worlds as well.",
        "specs": [
            ("Blessings", "Healer", ["Holy"],
             "You bless one ally, and through that blessing you unlock a second set of healing spells. You're a "
             "focused healer who keeps one person, usually the tank, alive through almost anything."),
            ("Piety", "Ranged damage", ["Holy", "Fire"],
             "You're a caster who moves between sunrise and sunset. Your spells lock you into one or the other, "
             "searing enemies with holy light or burning them with solar fire."),
            ("Seraphim", "Tank", ["Holy", "Physical"],
             "You tank with a one-handed weapon and a shield, blocking blows and sustaining yourself with holy "
             "light. You heal yourself through damage rather than simply avoiding it."),
            ("Valkyrie", "Melee damage", ["Holy", "Fire"],
             "You fight up close, and your strikes build solar power that you pay out in judgement. It's a "
             "hard-hitting style with a lot of holy fire behind it."),
        ],
    },
    "Guardian": {
        "roles": "Tank, melee damage or support", "schools": ["Physical"],
        "summary": "Guardians come from the old city watches and caravan companies, and their whole job is keeping "
                   "people alive. They fight in mail with a sword, a shield or a spear, and some of them fight with "
                   "songs that carry the whole party.",
        "lore": "Guardians are as likely to sing as to fight, and their songs have carried more than one broken party "
                "home. Most of them started out guarding something ordinary, a wall or a wagon, and found out they "
                "were good at it.",
        "specs": [
            ("Gladiator", "Melee damage", ["Physical"],
             "You're a duellist with a sword, a shield and a spear, and you turn your blocking into attack power. "
             "You deal good damage while staying much harder to kill than most damage dealers."),
            ("Inspiration", "Support", ["Physical"],
             "You're a battle bard whose songs and banners make the whole party stronger. You still fight, but your "
             "real value is in how much better everyone around you becomes."),
            ("Vanguard", "Tank", ["Physical"],
             "You hold a formation with your shield and turn every block into threat, armour and retaliation. "
             "You're a steady, dependable tank who gets stronger the more you're hit."),
        ],
    },
    "Witch Hunter": {
        "roles": "Ranged or melee damage", "schools": ["Physical", "Shadow", "Fire", "Holy"],
        "summary": "Witch Hunters are monster hunters who fight with whatever the job calls for. Depending on your "
                   "specialisation, you'll carry a two-handed greatsword, a burning blade in each hand, a heavy "
                   "crossbow, or a musket with a pack of hounds at your heels. All four are at their best against a "
                   "single dangerous target.",
        "lore": "Witch Hunters track down the things that hide among ordinary people, from cultists and the risen "
                "dead to creatures nobody has a name for yet. The order was small before the worlds joined, and it was "
                "used to working quietly. Since then there's been far more work than there are hunters to do it, so "
                "they've stopped being fussy about who they take on.",
        "specs": [
            ("Black Knight", "Melee damage", ["Physical", "Shadow"],
             "You fight with a two-handed weapon and mark your enemies with a shadow brand that weakens them as you "
             "work. Your power costs you health, and much of the spec is about drinking that health back from the "
             "people you hit."),
            ("Boltslinger", "Ranged damage", ["Physical"],
             "You carry a heavy crossbow and build everything toward one enormous shot. When that bolt kills, you "
             "take a large part of what you spent back from the body, so a good Boltslinger chains kill after kill."),
            ("Houndmaster", "Ranged damage", ["Physical", "Shadow"],
             "You fight with a musket and a pack of hunting hounds bred in shadow. The hounds go in first and harry "
             "your enemies, and you shoot whatever they drive out into the open."),
            ("Inquisition", "Melee damage", ["Fire", "Holy"],
             "You fight with a blade in each hand, both of them burning with holy fire. Your strikes keep that fire "
             "burning on your targets, and you spend the fight feeding it and keeping it going."),
        ],
    },
    "Templar": {
        "roles": "Tank or melee damage", "schools": ["Holy", "Physical"],
        "summary": "Templars are oathbound warriors who fight with holy power. Their attacks chain together, with "
                   "an opener leading into a follow-up and then a finishing blow, so a templar thinks a few moves "
                   "ahead. They wear plate and can tank or deal damage.",
        "lore": "Templars swear an oath to a cause rather than a king, and they keep it whatever it costs them. Many "
                "of them serve with the Argent orders, though they'll tell you their oath came first and the order "
                "came second.",
        "specs": [
            ("Crusader", "Melee damage", ["Holy", "Physical"],
             "Your strikes echo in holy light, and you build them into long combinations of blows. You're a steady, "
             "hard-hitting fighter who rewards getting the order of your attacks right."),
            ("Oathkeeper", "Tank", ["Holy", "Physical"],
             "You tank with a two-handed warstaff and turn your intellect into dodging. You avoid blows rather than "
             "blocking them, which makes you an unusual and very slippery tank."),
            ("Zealot", "Melee damage", ["Holy"],
             "Your strikes call holy fire down of their own accord. The more you attack, the more often the sky "
             "joins in, so a zealot does best by never letting up."),
        ],
    },
    "Reaper": {
        "roles": "Tank or melee damage", "schools": ["Shadow", "Physical", "Frost"],
        "summary": "Reapers walk the line between the living and the dead, gathering the souls that are left behind "
                   "when something dies. They spend those souls on their strongest attacks, and they wear plate and "
                   "fight with scythes, two-handers or a blade in each hand.",
        "lore": "Most people find reapers unsettling. The Forsaken find them rather good company, and it was in the "
                "Undercity that the first of them learned to gather souls without being taken by them.",
        "specs": [
            ("Domination", "Tank", ["Shadow", "Physical"],
             "You turn every parried blow into a soul, and every soul into something that fights for you. You're a "
             "tank who gets stronger and more crowded the longer the fight goes on."),
            ("Harvest", "Melee damage", ["Physical", "Shadow"],
             "You fight with a two-handed weapon and hit hardest on a target that's already wounded. You're the "
             "reaper who finishes things."),
            ("Soul", "Melee damage", ["Shadow", "Frost"],
             "You fight with a blade in each hand and use souls as ammunition. You spend the dead to kill the "
             "living, and your damage depends on keeping a steady supply."),
        ],
    },
    "Witch Doctor": {
        "roles": "Healer or ranged damage", "schools": ["Shadow", "Nature", "Physical", "Fire"],
        "summary": "Witch doctors brew, hex and heal, and their magic draws on spirits, potions and effigies. They "
                   "can keep a party alive with thrown concoctions, hunt from range with a bow and a serpent, or curse "
                   "their enemies with voodoo.",
        "lore": "The witch doctors of the Darkspear trolls have kept their people alive through more disasters than "
                "anyone else on Kalimdor. They treat the joining of the worlds as one more storm to wait out.",
        "specs": [
            ("Brewing", "Healer", ["Nature"],
             "You heal by throwing potions, and your spirit becomes healing power. Your brews splash across groups "
             "of allies, which makes you excellent when the whole party is taking damage."),
            ("Shadowhunting", "Ranged damage", ["Physical", "Shadow"],
             "You hunt from range with a bow, a glaive and a serpent, turning your intellect into attack power. You "
             "gather spirits as you fight and spend them on your strongest shots."),
            ("Voodoo", "Ranged damage", ["Shadow", "Nature"],
             "You hex your enemies and work through effigies, turning spirit into spell damage. Your magic leaves "
             "threads in everything it touches, and you pull on those threads to finish the job."),
        ],
    },
    "Ranger": {
        "roles": "Ranged damage, melee damage or support", "schools": ["Physical", "Nature"],
        "summary": "Rangers are wilderness fighters who guard the long roads and the edges of the map. They're "
                   "skilled with a bow and with blades, and some of them fight with horns and trained falcons that "
                   "help the whole party. They wear leather and fight with focus and patience.",
        "lore": "The elves trained the first rangers, and these days the rangers train anyone who can walk quietly and "
                "shoot straight. They go where the patrols stop, and they're usually the first to know when "
                "something's wrong out there.",
        "specs": [
            ("Archery", "Ranged damage", ["Physical"],
             "You take long shots with a bow and open wounds that keep bleeding. Your finishing shot only works on "
             "a target that's nearly dead, so you plan each fight around landing it."),
            ("Brigand", "Melee damage", ["Physical"],
             "You fight up close with dirty blades and bleeds, and you have a counterpunch for anything that misses "
             "you. You're a scrappy, hard-to-kill skirmisher."),
            ("Farstrider", "Ranged damage or support", ["Physical", "Nature"],
             "You fight with horns, falcons and poisoned arrows, and much of what you do makes the whole party hit "
             "harder. You deal solid damage yourself while lifting everyone around you."),
        ],
    },
    "Pyromancer": {
        "roles": "Healer or ranged damage", "schools": ["Fire"],
        "summary": "Pyromancers think the mages are too careful with fire. They stack burns on their enemies and "
                   "detonate them, cast spells that echo like a dragon's, or heal with the flame of the phoenix. Every "
                   "pyromancer fights with fire, whatever else they do with it.",
        "lore": "The mages think the pyromancers are going to burn down a city one day, and the pyromancers think the "
                "mages lack ambition. Both are probably right. The dragon aspects are said to have taught the first of "
                "them.",
        "specs": [
            ("Draconic", "Ranged damage", ["Fire"],
             "You cast the fire of the dragon aspects, and your biggest spells echo themselves. Landing a large spell "
             "often means landing it twice."),
            ("Flameweaving", "Healer", ["Fire"],
             "You're a phoenix keeper who heals with fire, turning your spirit into critical heals. Your healing "
             "comes in bright, sudden bursts."),
            ("Incineration", "Ranged damage", ["Fire"],
             "You stack lasting burns on a target and then detonate the whole lot at once. The longer you build "
             "before you set it off, the bigger the finish, and very little survives a full stack."),
        ],
    },
    "Necromancer": {
        "roles": "Ranged damage", "schools": ["Shadow", "Frost", "Physical"],
        "summary": "Necromancers command the dead. They raise minions to fight for them, spread disease, and kill "
                   "with a cold that feeds on itself, and they draw on a pool of life force to keep their servants "
                   "standing. They wear cloth and stay behind their army.",
        "lore": "Necromancy is outlawed almost everywhere and practised almost everywhere anyway. Since the Scourge "
                "fell, the necromancers who stayed behind have been trying to prove the craft can be used for "
                "something other than conquest. They haven't convinced many people yet.",
        "specs": [
            ("Animation", "Ranged damage", ["Shadow", "Physical"],
             "Your army does the work. Your talents make your raised minions stronger, cheaper to keep and faster to "
             "call, and you direct them while staying out of reach."),
            ("Death", "Ranged damage", ["Shadow"],
             "You use plague as a weapon. Your diseases last a long time and hit harder the closer the target is to "
             "dying, so your damage builds toward the end of a fight."),
            ("Rime", "Ranged damage", ["Frost"],
             "You kill with a cold that feeds on itself, and every critical strike pays you back in life force. "
             "It's a fast, punishing style of necromancy."),
        ],
    },
    "Knight of Xoroth": {
        "roles": "Tank or melee damage", "schools": ["Fire", "Shadow", "Physical"],
        "summary": "Knights of Xoroth are demon knights who took the warlock's bargain into plate armour. They fight "
                   "with shadowflame and brimstone, summon swarms of imps, and ride dreadsteeds bound from the fires "
                   "of Xoroth. They can tank or deal damage in melee.",
        "lore": "The Knights of Xoroth are feared on every battlefield they ride onto, and most of them like it that "
                "way. They claim they control the fire they carry, and so far most of them have been right.",
        "specs": [
            ("Defiance", "Tank", ["Fire", "Shadow"],
             "You tank behind a wall of summoned imps and hellfire. Your demons share the punishment with you, and "
             "the fire around you holds enemies close."),
            ("Hellfire", "Melee damage", ["Fire", "Shadow"],
             "You fight with shadowflame and imps, and your intellect becomes your attack power. You're a demon "
             "knight who hits like a caster."),
            ("War", "Melee damage", ["Physical", "Fire"],
             "You fight with gore and brimstone, building up deathfire and spending it on butchery. It's the most "
             "brutal of the three, all heavy blows and burning."),
        ],
    },
    "Felsworn": {
        "roles": "Tank, ranged or melee damage", "schools": ["Fire", "Shadow", "Physical"],
        "summary": "The Felsworn took fel magic into their own bodies and hunt demons with the power they stole. They "
                   "fight with shadowflame, twin glaives or demonic strength, and they build up fury as they fight. "
                   "They wear leather and can tank or deal damage.",
        "lore": "The fel changed the Felsworn in ways they can't undo, and they don't apologise for the price. They "
                "go where the demons are, which since the worlds joined has meant almost everywhere.",
        "specs": [
            ("Infernal", "Ranged damage", ["Fire", "Shadow"],
             "You cast shadowflame that banks its own fury, and your critical strikes call down infernals. You're a "
             "caster who grows more dangerous as the fight heats up."),
            ("Slayer", "Melee damage", ["Physical", "Fire"],
             "You fight with two glaives and no patience. Your critical strikes feed themselves, and your best "
             "cooldown resets when you keep landing them."),
            ("Tyrant", "Tank", ["Physical", "Shadow"],
             "You're a demon that gets paid for being hit. Every attack you avoid turns into felfury, and you spend "
             "that fury on everything else."),
        ],
    },
    "Chronomancer": {
        "roles": "Healer or ranged damage", "schools": ["Arcane"],
        "summary": "Chronomancers bend time to their will. They fight with strange devices and wands, let decay do "
                   "their work over many turns, or heal by undoing wounds rather than closing them. They wear cloth "
                   "and fight with arcane power.",
        "lore": "Chronomancers learned their art from the bronze dragons of the Caverns of Time, or claim they did. "
                "They talk about the past as if it were somewhere they'd recently visited, and some of them are "
                "probably telling the truth.",
        "specs": [
            ("Artificer", "Ranged damage", ["Arcane"],
             "You fight with a wand and a workshop, empowering your ranged attacks with Continuum devices one at a "
             "time. You choose which device to run, and that choice shapes your whole fight."),
            ("Infinite", "Ranged damage", ["Arcane"],
             "You rot a target over a dozen turns and let the decay do the work. It's a patient style that pays off "
             "handsomely in long fights."),
            ("Time", "Healer", ["Arcane"],
             "You heal by undoing wounds instead of closing them, and your mending runs long. You're a healer who "
             "stays ahead of the damage rather than chasing it."),
        ],
    },
    "Bloodmage": {
        "roles": "Tank, healer, ranged or melee damage", "schools": ["Shadow", "Physical"],
        "summary": "Bloodmages pay for their power with their own blood and take it back from their enemies. They "
                   "can bleed enemies up close, refuse to die as a tank, heal by hurting, or cast spells paid for from "
                   "their own veins. Health is a resource for them, and they spend it freely.",
        "lore": "Blood magic began among the blood elves of Quel'Thalas and has spread further than its founders ever "
                "meant it to. Most bloodmages will tell you it's no more dangerous than any other magic, and most of "
                "them have the scars to argue otherwise.",
        "specs": [
            ("Accursed", "Melee damage", ["Shadow", "Physical"],
             "You fight up close as a cursed thing, opening veins and keeping everything bleeding, yourself "
             "included. Your damage depends on how much blood is in the air."),
            ("Eternal", "Tank", ["Shadow", "Physical"],
             "You're the thing that won't die. Every blow that lands on you makes the next one hurt less, so you "
             "grow harder to kill as the fight goes on."),
            ("Fleshweaver", "Healer", ["Shadow"],
             "You heal by hurting. You open a vein in an enemy and the party drinks from it, so your healing comes "
             "from the damage you deal."),
            ("Sanguine", "Ranged damage", ["Shadow"],
             "You're a caster who pays for every spell from your own veins and takes the blood back with interest. "
             "It's a risky style that hits very hard when it's managed well."),
        ],
    },
    "Barbarian": {
        "roles": "Ranged damage, melee damage or support", "schools": ["Physical", "Frost"],
        "summary": "Barbarians fight with big weapons and bigger tempers. They're at home in the cold north and in "
                   "the middle of a brawl, and they can crush enemies with critical strikes, rally a whole warband, or "
                   "throw spears and axes from range. They wear mail and fight with rage.",
        "lore": "The barbarian clans of the north fight the way their ancestors did, loudly and all at once. They drink "
                "to the dead before every battle and after it as well, and they've never seen a reason to change "
                "either habit.",
        "specs": [
            ("Ancestry", "Melee damage or support", ["Physical", "Frost"],
             "You call on ale, your ancestors and the frost of the north to make the whole warband hit harder. "
             "You're a strong fighter and an even better person to have beside you."),
            ("Brutality", "Melee damage", ["Physical"],
             "You fight with big weapons and a short temper. Your critical strikes pay for themselves, and you have "
             "a finisher for anything that's badly wounded."),
            ("Headhunting", "Ranged damage", ["Physical"],
             "You throw spears and axes from range, and your bleeds stack on the target. Your favourite throw keeps "
             "coming back to your hand, so you never run out of things to hurl."),
        ],
    },
}


def info(class_name):
    return BLURBS.get(class_name) or {"roles": "", "schools": [], "summary": "", "lore": "", "specs": []}


def blurb(class_name):
    """(roles, summary), for anything that only wants the short version."""
    i = info(class_name)
    return i["roles"], i["summary"]
