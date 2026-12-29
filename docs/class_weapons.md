# Class weapons

Kyle, 29 Dec 2026: "Quests that give class specific gear or changing weapons", "Make them fun and unique to our game", "100% we want class weapons upgradable! So they don't fall off", "They're party quests, through and through... send you all over the world... have a true story. Even at the end", "these items must be hand crafted, not cheating with suffixes", "Give them cool names", "we need the option to get more than one class weapon".

## How it works (world/class_weapons.py)
- **Start:** at 60, the last boss of a heroic (1 in 5) or any raid boss (1 in 3) may leave an unfinished thing for your class, or for a recruit who's with you. It's never more than 6 such kills away.
- **The chain:** eight party quests: open world on several continents, two scripted party fights, a heroic, and a raid boss. The last fight has a rule about what the class is for (combat/encounters/trials.py), and everybody helps with it.
- **Forms:** one for every build of the class (world/builds.py is the list; tools/qa_builds.py fails if one's missing). Right-click the weapon to change it, any time out of combat. Each form keeps its own enchantment and gems.
- **Ranks:** 78, then 81 / 84 / 87 for clearing a raid on Uncharted / Untamed / Unbound and 6 / 9 / 12 raid materials of any kind. T2 adds rows to RANKS.
- **More than one:** a recruit's class opens its own chain, and once a weapon's been earned another can be forged for 8 raid materials.
- Bound: never on the auction house.

## Making the next one
One module in tools/class_weapon_chains/ (copy warrior.py), its name in MODULES in tools/build_class_weapons.py, then:

    PYTHONPATH=.:tools python3 tools/build_class_weapons.py
    PYTHONPATH=.:tools python3 tools/sim_trials.py --gear h66,h71       (add the builds to SPECS)
    PYTHONPATH=. python3 tools/qa_class_weapons.py; PYTHONPATH=. python3 tools/qa_builds.py

Stats and effects are written by hand in the module. No suffixes, no loot generator, and no effect that another weapon has. IDs start with `clw_` (quests, fights, people) and `clwq_` (items); `cw_` belongs to somebody else.

## Done
| Class | Weapon | Forms |
|---|---|---|
| Warrior | Karghul | the Worldsplitter (Arms), the Ironwall (Protection), the Red Storm (Fury) |
| Priest | Solenne and Nocturne | Staff of First Light (Holy), the Unbroken Vow (Discipline), Herald of the Long Dark (Shadow) |
| Hunter | Fenrath | Howl of the Pack (Beast Mastery), the Skypiercer (Marksmanship), the Stalking Thorn (Survival) |

## What Kyle's asked for in the others
- **Shaman:** four forms. Enhancement is a **two-hander**, with "Rau" worked into the Enhancement ones, and there's an **Enhancement Tank** form.
- **Mage:** four forms, with the **Cryotherapist** (healer).
- **Druid:** four forms, bear and cat both. The tank staff has something with **Gaiasmight**.
- **Icons:** they're tinted for now. When all 32 are built, Kyle makes one for each form, so send him the prompts then.
