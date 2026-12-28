# Storied things

Kyle, 24 Dec 2026: "they need to be linked to the area they're in", "Make exploration be rewarding for people! Like actually fun", "Not the same item over and over", "10-15% or so stronger than regulars. Nothing too crazy".

A Storied thing is a piece of gear lying somewhere in the world that belongs to that place. Nobody sells it and nothing drops it. You see a small white sparkle now and then, press space, and read what you've found.

## Rules
- **It belongs where it lies.** The name, the card line and the scene are about that place, its people or its props. The tool puts it beside the right kind of prop.
- **One of each.** No name, line or scene is used twice. No two do the same thing under the same name.
- **Strength.** Its stats are an ordinary piece's for its level and slot. What it does is worth about 12% of the piece on top (`SHARE` in `world/storied.py`). A trinket has 12% more of both, since every trinket does something. `tools/qa_storied.py` measures it.
- **Where it lies decides its colour.** Green lies near where people walk, blue off to one side, purple where hardly anybody goes or somewhere hard to get to.
- **The Storykeeper awakens them.** One man, in Orgrimmar, the Undercity and Aurelion and nowhere else, beside the same reading house (`world/reading_houses.py`, `tools/place_storykeeper.py`), with his own line in each. He is calm, exact and a little cold, is only ever called The Storykeeper, and says nothing that hints he knows the player or what happened to the world. Clicking a Storied thing in the Collection opens the same Story Book (`ui/story_book.py`) to read: every chapter, what unlocks it, what it costs, and the card as it will be.
- **Finding one opens the loot window** (`ui/loot_window.py`), as treasure chests do: the scene, the card, take it, wear it or leave it.
- **Chapters.** 1 is as found. 2 is item level 60 (reach level 60, 80 Waymarks), 3 is 66 (a heroic cleared, 40), 4 is 69 (a heroic on the Far Shores, which is the sea and the Unwound Hours together, 40), 5 is 75 (a raid cleared, 40). Several can be woken at once for the sum, 200 from first to last. A new raid tier is one new row in `CHAPTERS`, and everything already found can take it.
- **Colours grow.** From item level 66 it's at least blue, and from 69 it's purple.
- **It's one character's own.** The first tab of the Collection lists what that character has found. A thing that's been sold or lost can be bought back there for what it sold for, on the chapter it had reached. It can't go on the auction house, in the mail, in the guild bank or in a trade, and it can't be disenchanted or reworked, since it could be bought back afterwards.
- **Nobody is told where one is.** The tab says how many a place has and how many you've found. Never print a spot, on screen or to Kyle.

## The ones that aren't gear
Kyle: "they can be on use items. Like a storied potion that restores mana and HP but has 3 charges. Or a storied item that's a bag to help early level characters". `world/storied_uses.py`: flasks, horns, bombs, wards, cures and toys sit with the potions, can go on the action bar, and are never used up. A charge goes each time, and a rest at an inn fills it again. Each chapter is 10% stronger, with a charge more on chapters 3 and 5. A bag is two slots better than an ordinary one for its level, and none goes over 20. They borrow their icons. Their rows are in `tools/storied_rows/uses.rows`.

## Adding more
Write rows in `tools/storied_rows/*.txt` (the format is at the top of `tools/build_storied.py`), then run `PYTHONPATH=.:tools python3 tools/build_storied.py` and `tools/qa_storied.py`. Pieces already placed stay where they are. After a map is redrawn, run `tools/build_storied.py` again: anything that can't be reached any more is moved.

What it does is a when and a what, `swing:weaken`, `heal:ward`, `crit:stat=agility` (`entities/item_effects.py`).

**Past Chapter 5** (Kyle, 27 Dec 2026): 6, 7 and 8 are item level 78, 81 and 84, and each asks for a raid cleared on Uncharted, Untamed or Unbound. A card never says how many there are. Every five chapters have a color of their own.
