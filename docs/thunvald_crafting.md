# Crafting from 325 to 350 (29 Dec 2026)

Kyle: "Expand out crafting from.325 to 350...I guess new.materials?", "open world in the entire continent should have crafting materials etc.", and then "Not every country. Too much. Treat it like a few new materials max."

Built by `tools/build_thunvald_crafting.py` (run it again after any change; it's safe to). Checked by `tools/qa_thunvald_crafting.py`, and `tools/qa_craft_walk.py` walks every trade from 325 to 350 as well.

**It's shut until Thunvald is.** Every recipe, the rank and the materials carry `needs_zone`, and `world/recipe_manager.shut` hides them: no trainer mentions Grandmaster, nothing's in the trades' lists, nothing's on the auction house, and no tooltip names a country up there.

## The four materials
The same four in every country, and all of their pictures are Kyle's own from the old sheets that nothing had used.

| | What | Where from |
|---|---|---|
| Ore | Stormveined Ore (skill 325), with a Stormglass in one swing out of ten | Veins in all nineteen countries |
| Herb | Starpetal Bloom (325) | Grows in all nineteen |
| Cloth | Stormweave | Off people there |
| Hide | Behemoth Leather | Off beasts there |

Each T2 raid's own material (`cooled_iron_band`, `unforged_link`, `drowned_iron`, `crown_gold`) goes into the best recipes, five to a piece. (Sixteen of the countries had been asking for a Mountain Silversage, and there's no such herb in the game, so those spots were coming up empty. That's fixed.)

## The rank
Grandmaster: 325 to 350, level 60, 300 gold, from the same trainers.

## What there is to make
59 recipes in ten trades. 36 of them are taught, and 23 are off a raid's boss, one each.

- **Gear at 328 (item level 80) and 338 (83)**: 16 rares, taught.
- **Gear at 350 (item level 86)**: 19 epics, one to a raid's boss, and 12 of them do something. Embers raise them the way they raise T1's, to 89, 92 and 95, but it takes a Grandmaster and twice as many (`world/raid_craft.py`).
- **Enchantments**: three taught (bracer, chest, ring), and three for weapons off raid bosses.
- **Brews and meals**: two potions, two elixirs, a flask (off a boss), and four meals.
- **Cuts**: Stormglass's four, which nobody had ever been able to mine a stone for.
- **Runes**: a fourth rank for Focus, Serenity, the Bulwark and Rupture, with twice the good and twice the cost, the way the T1 raids' go.
