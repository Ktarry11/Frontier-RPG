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
339 recipes in eleven trades (Kyle, 30 Dec: "Have more of each crafting. Don't skimp out."). 258 are taught, 42 are off a boss (every one of the 42 raid and open-world bosses has a pattern of its own), and 39 turn up on anybody in Thunvald, and on nobody anywhere else (`entities/recipe_drops.py`). The second helping's rows are in `tools/thunvald_crafting_more.py`.

- **Gear**: 166 pieces. 128 rares (56 at item level 80 and 72 at 83), so every kind of armor has a piece for every job in it and every kind of weapon has one that's taught, and 38 epics at 86, one to a boss. 43 of them do something. Embers raise the epics the way they raise T1's, to 89, 92 and 95, but it takes a Grandmaster and twice as many (`world/raid_craft.py`).
- **Enchanting**: 39, with a scroll for each job on each slot, and six for a weapon that do something. The plain ones are sized by the trainers' own formula (`_scroll` in the builder, `tools/qa_enchanting.py`).
- **Jewelcrafting**: 52 cuts out of ten stones. Seven of those are Kyle's and nobody had ever been able to mine them: Astral Moonstone, Ebon Spinel, Wyrmheart Ruby, Dreamer's Jade, Hourglass Topaz, Cataclysm Opal and the Worldheart Crystal. The rest are rings, necklaces, trinkets and a Waking Stone.
- **Runes**: a fourth rank for 27 of them, so every family has got one except Patience, which only ever had the one.
- **Alchemy**: two potions, ten elixirs, five flasks, three oils, two brews for a bad moment and a cure.
- **Blacksmiths** make a whetstone and a weightstone as well (in place of an oil) and a battle brace; **engineers** make two bombs, two arrows, a shot and a better set of jumper cables; **woodworkers** make a charm for every resistance.
- **Cooking**: thirteen meals and four drinks.
