# Crafting from 325 to 350 (30 Dec 2026)

Kyle, 29 Dec: "Expand out crafting from.325 to 350...I guess new.materials?", "open world in the entire continent should have crafting materials etc.", and then "Not every country. Too much. Treat it like a few new materials max." On 30 Dec, once he'd seen it: "Add 2 more crafting materials for 325 to 350 then expand our crafting more. 1 new material is too little". That's read as two more of each kind.

Built by `tools/build_thunvald_crafting.py` (run it again after any change; it's safe to). Checked by `tools/qa_thunvald_crafting.py`, and `tools/qa_craft_walk.py` walks every trade from 325 to 350 as well.

**It's shut until Thunvald is.** Every recipe, the rank and the materials carry `needs_zone`, and `world/recipe_manager.shut` hides them: no trainer mentions Grandmaster, nothing's in the trades' lists, nothing's on the auction house, and no tooltip names a country up there.

## The thirteen materials
All of their pictures are Kyle's own, from the old sheets that nothing had used. The first of each kind is everywhere, and the others depend on the country, so it matters where you go.

| | Everywhere | In about half the countries each |
|---|---|---|
| Ore | Stormveined Ore (skill 325), with Stormglass in it | Starforged Iron, with a Starfall Diamond in it, and Sunforged Gold, with a Sunstone in it (10 countries each) |
| Herb | Starpetal Bloom (325) | Frostveil Bloom where it's cold (10) and Sunfire Lily where it's warm (9) |
| Wood | | Sylvanheart (9) |
| Cloth | Stormweave, Titanweave and Ghostgauze, off people | |
| Hide | Behemoth, Frostwyrm and Thunderlizard, off beasts | |

Every country has at least two ores and two herbs (`GROWS` in the builder). Each T2 raid's own material (`cooled_iron_band`, `unforged_link`, `drowned_iron`, `crown_gold`) goes into the best recipes, five to a piece.

## The rank
Grandmaster: 325 to 350, level 60, 300 gold, from the same trainers.

## What there is to make
150 recipes in eleven trades. 108 of them are taught, and 42 are off a boss: every one of the 42 raid and open-world bosses has a pattern of its own.

- **Gear**: 94 pieces. 56 rares, taught (25 at item level 80 and 31 at 83, with five trinkets and three relics among them that do something), and 38 epics at 86, one to a boss, 31 of which do something. Embers raise the epics the way they raise T1's, to 89, 92 and 95, but it takes a Grandmaster and twice as many (`world/raid_craft.py`).
- **Enchantments**: twelve. Nine are taught (bracer, chest, ring, gloves, boots, cloak, shield, two-hander and off-hand), and three for weapons are off raid bosses. The plain ones keep to the trainers' own formula (`tools/qa_enchanting.py`).
- **Brews**: a health and a mana potion, four elixirs, and four flasks (one of them off a boss), so there's a flask for each kind of player.
- **Weapon oils**: three, for attack power, spell power and healing.
- **Meals**: seven.
- **Cuts**: twelve. Stormglass has four, Sunstone seven and the Starfall Diamond one.
- **Runes**: a fourth rank for eight of them, with twice the good and twice the cost, the way the T1 raids' go.
