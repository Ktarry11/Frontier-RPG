# Names and descriptions: would a soft fleshy human say this?

Kyle, 31 Dec 2026: "Just ask yourself "would a soft fleshy human say this"". "Sometimes simple is fine bro. Don't reinvent the wheel or try to get excessively clever." `tools/qa_human_names.py` checks what a machine can check. The rest is reading it out loud.

| What | Do | Don't |
|---|---|---|
| Gear | Say what it is. It can have some personality: *Gravedigger's Spade* | *What the Mud Gave Back*; *Boot, Nearly Dry* |
| Quest titles | Something a person would say, or a plain description: *Stolen Silver*, *Stop the Attacks*, *They Got All the Ripe Ones* | *Figs 60 Years Ripe at Dawn* |
| Creatures | What it is, or a name and what it's known for: *The Bilge Beast*, *Ganger Brakk* | *The Turnip That Got Up*; *Ganger Brakk, Paid by the Ton* |
| Attacks | A thing (*Crushing Blow*), something it does (*Takes Your Helmet*) or something it shouts (*Nobody Gets In*) | *Peck, Again*; *It Hasn't Got a Front* |
| Skills and talents | What it does and how much: "Increases your damage by 20% for 3 turns." | "Your spells hit harder for a few turns." |
| Food, drink, potions, bombs | The number first, then a line of flavor if it's worth one | "A hearty meal." |

How the fight log says an attack is in `combat/enemy_words.py`: *Takes Your Helmet* reads "Old Tusk takes Kyle's helmet and hits..." and *Nobody Gets In* reads `The Doorman says "Nobody Gets In" and hits Kyle`.

**When something's renamed**, a save still has the old name. Gear goes in `data/items/renamed.json`, creatures and attacks in `data/creatures/renamed.json`, and places in `world/zone_renames.py`. `creature_sprites.py` finds a picture by the creature's name, with the spaces escaped, so it has to be changed as well.
