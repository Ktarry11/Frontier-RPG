"""What each class is, for the character creation preview.

Kyle, 11 Dec 2026: "it's a big box showing only HP and Mana. With 30 classes, a one-line role and fantasy summary
would help a lot... Otherwise new players will be picking blind", then "include potential specs for each class bro.
potential specs and what they are... some lore... no AI tics, full sentences".

Each class has its roles (what its specialisations can do), a summary of how it plays, a little lore, and its
specialisations in the order the talent trees list them (data/talents/<class>_*.json), each with a line on what it is.
"""

BLURBS = {
    "Warrior": {
        "roles": "Tank, Melee damage",
        "summary": "Plate and steel. You'll stand at the front and hit things until they stop moving.",
        "lore": "Every army that has ever marched across these lands has been built around its warriors. The orcs of "
                "Durotar still test their young in the Valley of Trials, and plenty of people who woke up here with "
                "nothing found out quickly that a shield was the most useful thing they could hold.",
        "specs": [("Arms", "A two-handed weapon and the patience to land one crushing blow at a time."),
                  ("Fury", "A weapon in each hand, fed by rage, swinging faster the angrier you get."),
                  ("Protection", "A shield wall that keeps every enemy's eyes on you and off your friends.")],
    },
    "Rogue": {
        "roles": "Melee damage",
        "summary": "Poisons, blades and shadows. You build up combo points and spend them on finishers that end "
                   "fights before they start.",
        "lore": "Rogues work for whoever pays, and in a world that's still being stitched together there's always "
                "somebody paying. The goblin ports of the south coast are full of them, and so are the halls of the "
                "Undercity.",
        "specs": [("Assassination", "Poisons and bleeds that pile up until a single finishing move kills."),
                  ("Combat", "Relentless weapon work, with more swings, more energy and no pauses."),
                  ("Subtlety", "Striking from the shadows for enormous damage before anyone sees you.")],
    },
    "Hunter": {
        "roles": "Ranged damage",
        "summary": "A bow or a gun and a loyal beast at your side, with traps waiting for anything that gets too "
                   "close.",
        "lore": "The Barrens and the forests of Ashenvale feed whole towns through their hunters. When the worlds "
                "came together the animals changed faster than the people did, and the hunters were the first to "
                "notice and the first to adapt.",
        "specs": [("Beast Mastery", "Your pet is the sharper half of the pair, and you make it stronger."),
                  ("Marksmanship", "Precise shots from long range, placed exactly where they'll do the most harm."),
                  ("Survival", "Traps, poisons and hard instincts that keep you alive when things go wrong.")],
    },
    "Mage": {
        "roles": "Ranged damage",
        "summary": "Arcane, fire and frost. You'll cast big spells from the back row and keep enemies off you with "
                   "control.",
        "lore": "Magic here can be studied like any other subject, and the mages who study it hardest have been "
                "doing so for centuries. A surprising number of newcomers took to it straight away, since it rewards "
                "the kind of careful reading most of them already knew how to do.",
        "specs": [("Arcane", "Raw magical power, turning your intellect into armour, mana and destruction."),
                  ("Fire", "Critical strikes that set the target burning and keep it burning."),
                  ("Frost", "Ice and control, slowing and freezing enemies while you take them apart.")],
    },
    "Warlock": {
        "roles": "Ranged damage",
        "summary": "Curses, demons and shadowflame. Your damage is slow and certain, and there's a demon fighting "
                   "at your side.",
        "lore": "Warlocks make bargains that other casters won't, and most of them would tell you the price was worth "
                "it. The Burning Legion taught this world to fear demons, and the warlocks decided to learn from them "
                "instead.",
        "specs": [("Affliction", "Curses and corruption that arrive slowly and never stop working."),
                  ("Demonology", "A stronger demon fights for you while you endure, paying for its power in flesh."),
                  ("Destruction", "Shadow and fire spent all at once, the fastest damage a warlock can throw.")],
    },
    "Priest": {
        "roles": "Healer, Ranged damage",
        "summary": "Shields and holy light keep the party standing, or the mind becomes a weapon in the shadows.",
        "lore": "Priests answer to the Light, and some of them have started answering to something darker. The "
                "Forsaken kept their priests when they lost almost everything else, which tells you how much faith "
                "matters to people who have nothing left.",
        "specs": [("Discipline", "Shields and prevention, stopping the damage before it ever lands."),
                  ("Holy", "The Light's own healer, with steady healing and spells that cover the whole group."),
                  ("Shadow", "Creeping damage over time, with the mind itself turned into a weapon.")],
    },
    "Druid": {
        "roles": "Healer, Ranged damage, Melee damage",
        "summary": "A shapeshifter. You'll fight with the sun and moon, with claws and hide, or with slow green "
                   "healing.",
        "lore": "The druids of Moonglade and Thunder Bluff have kept the balance of the wild for longer than anyone "
                "can remember. The joining of the worlds threw that balance badly out, and they've been working "
                "without rest to put it right ever since.",
        "specs": [("Balance", "Sun and moon magic turned on your enemies from a safe distance."),
                  ("Feral Combat", "Bear and cat forms, where you stop talking and start biting."),
                  ("Restoration", "Healing that grows over time and keeps everyone on their feet.")],
    },
    "Shaman": {
        "roles": "Healer, Ranged damage, Melee damage",
        "summary": "Totems and the elements. You'll throw lightning from range, fight with a weapon wreathed in "
                   "storm, or call up the healing tide.",
        "lore": "Shamans speak with earth, fire, water and air, and the spirits listen to them when they ask "
                "respectfully. Since the worlds joined the elements have been restless, and the shamans of Durotar "
                "and Mulgore are kept busier than they've ever been.",
        "specs": [("Elemental", "Lightning, lava and the totems that feed them, all thrown from range."),
                  ("Enhancement", "A weapon charged with the elements, swung by someone who fights like a warrior."),
                  ("Restoration", "The healing tide, with shields and totems that hold a whole party up.")],
    },
    "Paladin": {
        "roles": "Tank, Healer, Melee damage",
        "summary": "A holy warrior in plate. You'll shield the party, heal it, or bring the Light down at the end of "
                   "a hammer.",
        "lore": "Paladins swear themselves to the Light and carry it into battle in heavy armour. The Argent orders "
                "took in anyone willing to take the oath after the worlds joined, and more newcomers took it than "
                "anyone expected.",
        "specs": [("Holy", "Strong, steady healing poured into one ally at a time."),
                  ("Protection", "A shield of the Light that absorbs, blocks and holds the line."),
                  ("Retribution", "Holy damage delivered at the end of a weapon, with righteous fury behind it.")],
    },
    "Stormbringer": {
        "roles": "Ranged damage, Support",
        "summary": "A storm caller. You'll bank static and break it on one target, drown the field in frost and "
                   "flood, or carry the whole party on the wind.",
        "lore": "Stormbringers learned their craft on the open coasts, where the weather is the most dangerous thing "
                "in the world. They don't ask the storm for help the way a shaman would. They take hold of it and "
                "point it where they want it to go.",
        "specs": [("Lightning", "Static builds up with every spell and is released in one huge thunderclap."),
                  ("Maelstrom", "Frost and flood that drown the battlefield, turning your intellect into speed."),
                  ("Wind", "A support caster whose winds carry the party, with an air elemental at your side.")],
    },
    "Tinker": {
        "roles": "Ranged damage, Healer, Melee damage",
        "summary": "An engineer. You'll throw napalm from range, patch up the party in the field, or fight from "
                   "inside a powered Mechsuit.",
        "lore": "The goblins built the first tinker kits for profit, and the gnomes improved them out of spite. "
                "Newcomers who'd worked with machines back home took to tinkering faster than almost anyone, and some "
                "of their ideas have made the goblins very nervous.",
        "specs": [("Demolition", "Napalm stacked onto a target and then set alight all at once."),
                  ("Invention", "A field engineer who heals one ally and lets the overflow wash over the rest."),
                  ("Mechanics", "A powered Mechsuit with a construct fighting beside it in the thick of battle.")],
    },
    "Venomancer": {
        "roles": "Tank, Melee damage, Ranged damage, Healer",
        "summary": "Poison and chitin. You'll tank in beetle form, stalk in spider form, rot enemies from range, or "
                   "heal with Shadra's grace.",
        "lore": "Venomancers follow Shadra, the spider loa of the trolls, and they're not welcome in most polite "
                "company. They've never much cared about that. Their poisons heal as well as kill, and a party that "
                "travels with one rarely complains for long.",
        "specs": [("Fortitude", "Beetle form and hard chitin, turning every blow you take into rage and retaliation."),
                  ("Stalking", "Spider form and shadow venom, with finishers that rot a target from within."),
                  ("Venom", "A poison caster who turns intellect into both damage and speed."),
                  ("Vizier", "A healer blessed by Shadra, whose intellect becomes healing power.")],
    },
    "Primalist": {
        "roles": "Tank, Healer, Ranged damage, Melee damage",
        "summary": "Earth and the wild. You'll call stone from range, heal with every hammer blow, tank as a "
                   "stone-clad thane, or hunt with a beast at your heel.",
        "lore": "Primalists draw on the oldest powers of the land, older than the spirits the shamans speak to. The "
                "dwarves of the mountains and the tauren of the plains both claim to have taught the first of them, "
                "and neither side will let the argument go.",
        "specs": [("Geomancy", "The earth shaped into rising momentum and spent on a single target."),
                  ("Grovekeeper", "Hammer and grove together, where every blow you land heals somebody."),
                  ("Mountain King", "A stone-clad thane who turns every dodged blow into rage."),
                  ("Wildwalker", "A beast at your heel and wounds that keep bleeding long after you've moved on.")],
    },
    "Runemaster": {
        "roles": "Melee damage, Ranged damage",
        "summary": "A rune carver. You'll weave the elements into your weapon, chain glyphs into arcane bursts, or "
                   "swing an elemental runeblade with both hands.",
        "lore": "Runemasters carve power into stone, steel and skin, and the oldest runes are older than any of the "
                "kingdoms. Most of them learned from fragments and guesswork, because the people who once knew the "
                "craft properly have been gone a very long time.",
        "specs": [("Engravement", "Melee weaving, where your attacks set off bursts of elemental power."),
                  ("Glyphic", "An arcane caster who chains frost, fire and arcane glyphs into huge bursts."),
                  ("Riftblade", "A two-handed runeblade that weaves elemental strikes between swings.")],
    },
    "Cultist": {
        "roles": "Tank, Melee damage, Ranged damage, Healer",
        "summary": "Touched by the void. You'll build Insanity and spend it as a shadow tank, a void bruiser, a "
                   "ranged caster or a healer who heals by harming.",
        "lore": "Cultists listen to voices that come from very deep and very far away, and they've learned to use "
                "what they hear. Nobody trusts them, which suits them perfectly. They fight as hard as anyone when "
                "it counts, and the voices seem to approve.",
        "specs": [("Corruption", "A ranged shadow caster who builds Insanity and spends it on devastating spells."),
                  ("Dreadnought", "A sword and shield tank whose blocks and strikes feed the void."),
                  ("Godblade", "A shadow bruiser in melee, turning Insanity into heavy weapon strikes."),
                  ("Heretic", "A healer whose damage to enemies mends the allies around them.")],
    },
    "Starcaller": {
        "roles": "Tank, Healer, Ranged damage, Melee damage",
        "summary": "Blessed by the moon. You'll guard the party with starlight, heal with it, loose arcane arrows, "
                   "or cut through enemies up close.",
        "lore": "Starcallers are servants of the moon, most of them trained by the night elves of Ashenvale and "
                "Teldrassil. They watch the sky for omens, and lately the sky has been giving them a great deal to "
                "watch.",
        "specs": [("Moon Guard", "A tank who guards the party behind starlight and strikes back with it."),
                  ("Moon Priest", "A healer whose energy feeds both ranged attacks and healing light."),
                  ("Sentinel", "A ranged arcane hunter, loosing arrows of starlight until the stars scatter."),
                  ("Warden", "Fast melee with twin blades, draining your enemies' magic as you go.")],
    },
    "Sun Cleric": {
        "roles": "Healer, Ranged damage, Tank, Melee damage",
        "summary": "A bearer of the sun. You'll bless and heal your allies, sear enemies from range, hold the line "
                   "behind a shield, or fight with fists of light.",
        "lore": "Sun Clerics worship the sun itself, and their temples once stood in lands that are now mostly "
                "sand. Their faith survived the empires that built those temples. It has survived the joining of the "
                "worlds as well, and it's growing again.",
        "specs": [("Blessings", "A healer who blesses one ally and unlocks a second set of spells through them."),
                  ("Piety", "A ranged caster who moves between sunrise and sunset, searing enemies with both."),
                  ("Seraphim", "A shield tank sustained by holy light, blocking and healing through the fight."),
                  ("Valkyrie", "A melee fighter whose blows build solar power and pay it out in judgement.")],
    },
    "Guardian": {
        "roles": "Tank, Melee damage, Support",
        "summary": "Shield and song. You'll hold the line, duel with sword and spear, or lead the party with battle "
                   "ballads.",
        "lore": "Guardians come out of the old city watches and caravan companies, where keeping people alive was "
                "the whole job. They're as likely to sing as to fight, and their songs have carried more than one "
                "broken party home.",
        "specs": [("Gladiator", "A duellist with sword, shield and spear who turns blocking into attack power."),
                  ("Inspiration", "A battle bard whose songs and banners make the whole party stronger."),
                  ("Vanguard", "A shield in formation, turning every block into threat, armour and retaliation.")],
    },
    "Witch Hunter": {
        "roles": "Melee damage, Ranged damage",
        "summary": "A monster hunter. You'll brand foes with a greatsword, fight with two burning blades, fire one "
                   "perfect crossbow bolt, or hunt with a musket and a pack of hounds.",
        "lore": "Witch Hunters track down the things that hide among ordinary people, from cultists to the undead "
                "to stranger creatures still. Since the worlds joined there's been far more work than there are "
                "hunters, and they've stopped being fussy about who they take on.",
        "specs": [("Black Knight", "A two-handed weapon and a blood price, branding enemies and drinking back your health."),
                  ("Boltslinger", "A crossbow killer who spends everything on one shot and takes it back from the body."),
                  ("Houndmaster", "A musket and a pack of hounds, sending the dogs in and shooting whatever runs."),
                  ("Inquisition", "A burning blade in each hand, keeping the fire lit and feeding it everything.")],
    },
    "Templar": {
        "roles": "Tank, Melee damage",
        "summary": "Bound by oath. You'll strike with holy fervour, tank with a warstaff, or call holy fire down "
                   "with every blow.",
        "lore": "Templars swear an oath to a cause rather than a king, and they keep it whatever it costs them. Many "
                "of them serve with the Argent orders, though they'll tell you their oath came first and the order "
                "came second.",
        "specs": [("Crusader", "Strikes that echo in holy light, building into combinations of blows."),
                  ("Oathkeeper", "A two-handed warstaff tank who turns intellect into dodging."),
                  ("Zealot", "A melee templar whose strikes call down holy fire of their own accord.")],
    },
    "Reaper": {
        "roles": "Tank, Melee damage",
        "summary": "A harvester of souls. You'll tank by turning parries into souls, finish off the wounded with a "
                   "two-hander, or spend souls with a blade in each hand.",
        "lore": "Reapers walk the line between the living and the dead, gathering what's left behind when something "
                "dies. Most people find them unsettling. The Forsaken find them rather good company.",
        "specs": [("Domination", "A tank who turns every parried blow into a soul, and every soul into a fighter."),
                  ("Harvest", "A two-handed reaper who hits hardest on a target that's already dying."),
                  ("Soul", "Two blades and souls used as ammunition, spending the dead to kill the living.")],
    },
    "Witch Doctor": {
        "roles": "Healer, Ranged damage",
        "summary": "Voodoo and brews. You'll heal with thrown potions, hunt with bow and serpent, or hex enemies "
                   "with effigies.",
        "lore": "The witch doctors of the Darkspear trolls brew, hex and heal in equal measure, and they've kept "
                "their people alive through more disasters than anyone else on Kalimdor. They treat the joining of "
                "the worlds as one more storm to wait out.",
        "specs": [("Brewing", "A healer who throws potions and turns spirit into healing power."),
                  ("Shadowhunting", "A ranged hunter with bow, glaive and serpent, spending gathered spirits."),
                  ("Voodoo", "Hexes and effigies that leave their threads in everything you touch.")],
    },
    "Ranger": {
        "roles": "Ranged damage, Melee damage, Support",
        "summary": "A wilderness fighter. You'll take long shots with a bow, do dirty work up close with blades, or "
                   "blow horns and send falcons to make the whole party hit harder.",
        "lore": "Rangers guard the edges of the map, the long roads and the forests where the patrols stop. The "
                "elves trained the first of them, and these days the rangers train anyone who can walk quietly and "
                "shoot straight.",
        "specs": [("Archery", "Long shots and open wounds, with a finisher that only works on the dying."),
                  ("Brigand", "Close work with dirty blades and bleeds, and a counter for anything that misses you."),
                  ("Farstrider", "Horns, falcons and poisoned arrows that make the whole party hit harder.")],
    },
    "Pyromancer": {
        "roles": "Ranged damage, Healer",
        "summary": "Burns everything. You'll stack fire and detonate it, cast spells that echo like a dragon's, or "
                   "heal with phoenix flame.",
        "lore": "Pyromancers think the mages are too careful with fire, and the mages think the pyromancers are "
                "going to burn down a city one day. Both of them are probably right. The dragon aspects are said to "
                "have taught the first of them.",
        "specs": [("Draconic", "Fire magic of the dragon aspects, where your biggest spells echo themselves."),
                  ("Flameweaving", "A phoenix keeper who turns spirit into critical healing fire."),
                  ("Incineration", "Burns stacked on burns until you detonate the whole pile.")],
    },
    "Necromancer": {
        "roles": "Ranged damage",
        "summary": "A master of the dead. You'll raise an army to do the work, spread plague, or kill with cold "
                   "that feeds on itself.",
        "lore": "Necromancy is outlawed almost everywhere, and practised almost everywhere anyway. Since the Scourge "
                "fell, the necromancers who stayed behind have been trying to prove the craft can be used for "
                "something other than conquest. They haven't convinced many people yet.",
        "specs": [("Animation", "An undead army that grows stronger, cheaper and faster to raise."),
                  ("Death", "Plagues that run long and hit harder the closer the target is to dying."),
                  ("Rime", "Killing cold that feeds on itself and pays you back for every critical strike.")],
    },
    "Knight of Xoroth": {
        "roles": "Tank, Melee damage",
        "summary": "A demon knight. You'll tank behind a swarm of imps, butcher with brimstone, or fight with "
                   "shadowflame drawn from your own mind.",
        "lore": "The Knights of Xoroth ride dreadsteeds bound from the fires of Xoroth, and they've taken the "
                "warlock's bargain into plate armour. They're feared on every battlefield they ride onto, and most "
                "of them like it that way.",
        "specs": [("Defiance", "A tank who holds the line behind a wall of summoned imps and hellfire."),
                  ("Hellfire", "Shadowflame and imps, where your intellect becomes your attack power."),
                  ("War", "Gore and brimstone, building deathfire and spending it on butchery.")],
    },
    "Felsworn": {
        "roles": "Ranged damage, Melee damage, Tank",
        "summary": "Sworn to fel. You'll rain down shadowflame, cut with two glaives, or tank as a demon that grows "
                   "stronger every time it's hit.",
        "lore": "The Felsworn took fel magic into their own bodies, and it changed them in ways they can't undo. "
                "They hunt demons with the power they stole from them, and they don't apologise for the price.",
        "specs": [("Infernal", "Shadowflame that banks its own fury and calls down infernals when it crits."),
                  ("Slayer", "Two glaives and no patience, with crits that feed themselves."),
                  ("Tyrant", "A demon that gets paid for being hit, turning avoidance into felfury.")],
    },
    "Chronomancer": {
        "roles": "Ranged damage, Healer",
        "summary": "A bender of time. You'll fire a wand empowered by strange devices, rot a target across a dozen "
                   "turns, or heal by undoing the wound.",
        "lore": "Chronomancers learned their art from the bronze dragons of the Caverns of Time, or claim they did. "
                "They talk about the past as if it were somewhere they'd recently visited. Some of them are probably "
                "telling the truth.",
        "specs": [("Artificer", "A wand and a workshop, with ranged attacks charged by Continuum devices."),
                  ("Infinite", "Decay that rots a target over a dozen turns and does the work for you."),
                  ("Time", "A healer who undoes wounds rather than closing them, with mending that runs long.")],
    },
    "Bloodmage": {
        "roles": "Melee damage, Tank, Healer, Ranged damage",
        "summary": "Blood magic. You'll bleed enemies up close, refuse to die as a tank, heal by hurting, or cast "
                   "spells paid for from your own veins.",
        "lore": "Bloodmages pay for their power in their own blood, and they've learned to take it back from their "
                "enemies with interest. The practice began among the blood elves of Quel'Thalas and has spread "
                "further than its founders ever meant it to.",
        "specs": [("Accursed", "A cursed fighter in melee who opens a vein and keeps everything bleeding."),
                  ("Eternal", "A tank that won't die, where every blow landed makes the next one hurt less."),
                  ("Fleshweaver", "A healer who opens the enemy's veins so the party can drink."),
                  ("Sanguine", "A caster who pays for every spell in blood and takes it back with interest.")],
    },
    "Barbarian": {
        "roles": "Melee damage, Support, Ranged damage",
        "summary": "Big weapons and a bigger temper. You'll crush with critical strikes, rally the warband, or "
                   "throw spears and axes from range.",
        "lore": "The barbarian clans of the north fight the way their ancestors did, loudly and all at once. They "
                "drink to the dead before every battle and after it as well, and they've never seen a reason to "
                "change either habit.",
        "specs": [("Ancestry", "Ale, ancestors and frost, making the whole warband hit harder."),
                  ("Brutality", "Big weapons and short tempers, with crits that pay for themselves."),
                  ("Headhunting", "Spears and axes thrown from range, with bleeds that stack and keep coming back.")],
    },
}


def info(class_name):
    return BLURBS.get(class_name) or {"roles": "", "summary": "", "lore": "", "specs": []}


def blurb(class_name):
    """(roles, summary), for anything that only wants the short version."""
    i = info(class_name)
    return i["roles"], i["summary"]
