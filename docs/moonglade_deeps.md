# Moonglade's three dungeons

Built 23 Dec 2026. Kyle, 18 Nov 2026: "One will be a corrupted druid one, the second will be emerald dream style, third will be under lake Elune'ara."

**What's waking is one thing seen from three sides: the Other Moon.** The elves once loved the moon in the water so well that it began to believe them, and it got up.
They were frightened of it. They caught it, drowned it under the lake and locked it in, and nobody spoke about it again. Now it's awake. Everybody asleep nearby is
dreaming of the door it wants to come out by. It isn't wicked, and the last quest says so.

| Dungeon | Level | Heroic | Bosses | What you'd tell a friend |
|---|---|---|---|---|
| The Barrow Dens | 58-60 | 69 | 7 | The sleepers got up in the night and built a door out of their own beds |
| The Empty Glade | 58-60 | 69 | 7 | It's Moonglade back to front with nobody in it, and the lake's in the sky |
| The Drowned Moon (two floors) | 60 only | 69 | 5 + 2 | Every hall's a phase of the moon, and at the bottom you're standing on it |

- **Maps:** `tools/handbuilt_moonglade_deeps.py` (its docstring has the rooms). The Dens are a fan with a drag mark in every ward, all going one way. The Glade's a ring round a hole
  full of stars, with an island in the middle. The Drowned Moon's first floor goes new, crescent, half, gibbous, and the second floor's the full moon itself.
- **Fights:** `combat/encounters/moonglade_deeps.py`. Two answers a boss on normal and a third on heroic.
- **Loot, kits, lore:** `tools/build_moonglade_deeps_content.py`. 84 boss pieces, 6 epics (`tools/epic_table.py`), 3 heroic-only pieces, 11 trinkets and relics that do something.
- **Art:** old art and tints (`tools/build_moonglade_deeps_art.py`). Sheet MD1 in `docs/caverns_art_prompts.md` replaces the 21 bosses' pictures: slice it over `assets/creatures/md_boss_*.png`.
- **Quests:** 13, in `tools/moonglade_quests.py`. They need no change to the valley, except that the Circle's boardwalk now runs out to the island.
- **Reputation:** 75 a boss. The Barrow Dens and the Drowned Moon pay the Cenarion Circle, and the Empty Glade pays the Wakened, so both go past Friendly now.
- **Rebuild everything in order:** `tools/build_moonglade_deeps_all.py`.

A careful party wins 70 to 100% of the fights on normal and most of them on heroic (`tools/sim_dungeon_bosses.py`).
