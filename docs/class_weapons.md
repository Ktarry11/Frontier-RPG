# Class weapons

Kyle, 29 Dec 2026: "Quests that give class specific gear or changing weapons", "Make them fun and unique to our game", "100% we want class weapons upgradable! So they don't fall off", "They're party quests, through and through... send you all over the world... have a true story. Even at the end", "these items must be hand crafted, not cheating with suffixes", "Give them cool names", "we need the option to get more than one class weapon".

## How it works (world/class_weapons.py)
- **Start:** at 60, the last boss of a heroic (1 in 5) or any raid boss (1 in 3) may leave an unfinished thing for your class, or for a recruit who's with you. It's never more than 6 such kills away.
- **The chain:** six to eight party quests: open world on several continents, a scripted party fight at the end, a heroic's boss, and a raid boss. The last fight has a rule about what the class is for (combat/encounters/trials.py), and everybody helps with it.
- **Forms:** one for every build of the class (world/builds.py is the list; tools/qa_builds.py fails if one's missing). Right-click the weapon to change it, any time out of combat. Each form keeps its own enchantment and gems.
- **Ranks:** 78, then 81 / 84 / 87 for clearing a raid on Uncharted / Untamed / Unbound and 6 / 9 / 12 raid materials of any kind. T2's four ranks are 90 / 93 / 96 / 99, for clearing one of its raids on each difficulty, and 12 / 15 / 18 / 21 raid materials. They don't show until Thunvald's open.
- **More than one:** a recruit's class opens its own chain, and once a weapon's been earned another can be forged for 8 raid materials.
- Bound: never on the auction house.

## Making the next one
One module in tools/class_weapon_chains/ (copy warrior.py), its name in MODULES in tools/build_class_weapons.py, then:

    PYTHONPATH=.:tools python3 tools/build_class_weapons.py
    PYTHONPATH=.:tools python3 tools/fit_trials.py        (sizes any fight that isn't in fit.json yet; then run the first line again)
    PYTHONPATH=. python3 tools/qa_class_weapons.py; PYTHONPATH=. python3 tools/qa_builds.py

Stats and effects are written by hand in the module. No suffixes, no loot generator, and no effect that another weapon has. IDs start with `clw_` (quests, fights, people) and `clwq_` (items); `cw_` belongs to somebody else.

## All of them: 32 classes, 107 forms, 201 quests
| Class | Weapon | Forms |
|---|---|---|
| Priest | Solenne and Nocturne | Staff of First Light (Holy), the Unbroken Vow (Discipline), Herald of the Long Dark (Shadow) |
| Warrior | Karghul | the Worldsplitter (Arms), the Ironwall (Protection), the Red Storm (Fury) |
| Hunter | Fenrath | Howl of the Pack (Beast Mastery), the Skypiercer (Marksmanship), the Stalking Thorn (Survival) |
| Shaman | Raugrim | the Stormbreaker (Enhancement), the Mountain's Oath (Enhancement Tank), Dugor's Fury (Elemental), the Deep Tide (Restoration) |
| Mage | Aethrys and Hrimveil | the Unwritten Star (Arcane), the Last Ember (Fire), the Endless Winter (Frost), the Merciful Frost (Cryotherapist) |
| Druid | Verdanor | the Elder Bear (Feral (Bear)), the Moonlit Fang (Feral (Cat)), the Falling Star (Balance), the First Bloom (Restoration) |
| Paladin | Valdorien | Mercy's Light (Holy), the Sunlit Bastion (Protection), the Final Judgment (Retribution) |
| Rogue | Nyxathil | the Silent Kiss (Assassination), the Widow's Edge (Combat), the Vanishing Hour (Subtlety) |
| Warlock | Zhul'gorath | the Withering Word (Affliction), the Chained Throne (Demonology), the Burning Sky (Destruction) |
| Barbarian | Hrothmaw | the Ancestors' Howl (Ancestry), the Bloodwake (Brutality), the Winter Hawk (Headhunting) |
| Necromancer | Morthaniel | the Grave Choir (Animation), the Quiet Scythe (Death), the First Frost (Rime) |
| Chronomancer | Aeonvar | the Artificer's Hour (Artificer), the Second Ending (Infinite), the Borrowed Dawn (Time) |
| Bloodmage | Sanguithar | the Moon's Debt (Accursed), the House That Stands (Eternal), the Open Vein (Sanguine), the Given Cup (Fleshweaver) |
| Cultist | Xul'aroth | the Ruinous Whisper (Corruption), the Unlit Wall (Dreadnought), the Answered Prayer (Godblade), the Kinder Dark (Heretic) |
| Felsworn | Azkarath | the Open Furnace (Infernal), the Second Heartbeat (Slayer), the Crowned Brute (Tyrant) |
| Guardian | Bastivar | the Sand and the Roar (Gladiator), the Raised Standard (Inspiration), the Eleventh Shield (Vanguard) |
| Knight of Xoroth | Xorgrath | the King's Charge (War), the Deathfire Brand (Hellfire), the Black Gate (Defiance) |
| Legionnaire | Ferrumar | the Last Word (Requital), the Long Road (Ravager), the Wrecking Crew (Cataclysm) |
| Primalist | Terrakhan | the Fault Line (Geomancy), the Green Hill (Grovekeeper), the Old Mountain (Mountain King), the Long Stride (Wildwalker) |
| Pyromancer | Cindraleth | the Dragon's Breath (Draconic), the Great Burning (Incineration), the Kitchen Fire (Flameweaving) |
| Ranger | Sylvarris | the Far Shot (Archery), the Long Ride (Farstrider), the Short Way Home (Brigand) |
| Reaper | Vael'thur | the Closed Door (Domination), the Harvest Moon (Harvest), the Quiet Hour (Soul) |
| Runemaster | Eldrunir | the First Line (Engravement), the Whole Alphabet (Glyphic), the Torn Page (Riftblade) |
| Starcaller | Lunareth | the Full Moon (Moon Guard), the New Moon (Moon Priest), the Falling Sky (Sentinel), the Crescent (Warden) |
| Stormbringer | Voltharion | the Eye of It (Wind), the White Fork (Lightning), a Week of Bad Weather (Maelstrom) |
| Sun Cleric | Solmirath | Warm Hands (Blessings), the Noonday Word (Piety), Daybreak (Seraphim), the Sunlance (Valkyrie) |
| Templar | Auremond | the Kept Word (Crusader), the Bare Blade (Zealot), the Ground He Stood On (Oathkeeper) |
| Tideweaver | Thal'maris | the Trench (Abyss), the Great Wave (Tempest), the Old Leviathan (Leviathan), Slack Water (Wellspring) |
| Tinker | Brasswyrm | the Biggest Bang (Demolition), the Spare Heart (Invention), the Long Spanner (Mechanics) |
| Venomancer | Vipraxis | the Old Thick Skin (Fortitude), in the Long Grass (Stalking), the Single Fang (Venom), the Tuesday Dose (Vizier) |
| Witch Doctor | Jin'thala | Who Made the Soup (Brewing), Who Went Ahead (Shadowhunting), Who Kept the Pins (Voodoo) |
| Witch Hunter | Hexenbane | the Black Vow (Black Knight), the Quiet Word (Boltslinger), and the Dog (Houndmaster), the Right Question (Inquisition) |

## Icons
Kyle's own, one for every form, in the game on 29 Dec 2026. `tools/cut_class_weapon_icons.py` cuts them from his four sheets (prompts in docs/class_weapon_icon_prompts.md). A form that hasn't been drawn gets a tinted stand-in from its `icon` line.

## Rules Kyle set for some of them
- **Shaman:** Enhancement is a two-hand mace. Elemental, Restoration and the Enhancement Tank hold a one-hand mace and a shield, and so do the recruits of those specs. Dugor's Fury sends out more Lightning Bolts on a crit, and each one is 15% weaker than the last.
- **Druid:** every form is Verdanor. The bear's staff has more Agility than Stamina, its special ability is Gaia's Might, and the healer's is Rarien's Reprieve. Gaia (a bear) and Rarien (a Tree of Life) stay alive.
- **Mage:** the Cryotherapist's own staff is Hrimveil.
