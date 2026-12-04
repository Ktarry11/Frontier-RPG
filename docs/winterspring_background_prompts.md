# Winterspring: combat backgrounds and the Everlook faction image

**Status (4 Dec 2026): all three sheets and the faction image delivered and sliced** (`tools/slice_bg_grid.py`; flat folders `assets/backgrounds/<name>/`, registered in `world/combat_backgrounds.py`). The unbuilt zones, caves and dungeon rooms get their subzone entries as their maps go in. For `docs/winterspring_brief.md`.

Kyle, 4 Dec 2026: "Also need backgrounds, and a faction image too. And likely some sprites for the dungeon bosses."

Today all of Winterspring borrows `frozen_ruins` (the two aurora pictures). These give each part of the region its
own, the way Stonetalon got its set. Dungeon boss sprites come with the dungeon designs (Mazthoril and Darkwhisper
Gorge), so they get their own sheet once the bosses are decided.

The Earth hook is the Yukon and Alaska, **land only**: spruce, braided rivers, muskeg, kettle lakes, black peaks,
glaciers and the aurora. Nothing built by people on Earth appears in any of these.

---

## Part 1: combat backgrounds

Kyle, 4 Dec 2026: "For backgrounds, mix them into groups of 8. so one prompt covers 8, 8, then 4." So three sheets: WS1 and WS2 are 2 columns x 4 rows (8 each), WS3 is 2 x 2 (the four dungeon backdrops, which can wait until the dungeons are built). `tools/slice_background_sheets.py` gets a 2x4 geometry when the sheets land.

### SHEET WS1: Winterspring West and East

```
Generate ONE image, 2048x2304, laid out as a strict 2 columns x 4 rows grid = 8 separate wide landscape paintings, each panel exactly 1024x576 (16:9). COUNT THEM: exactly 2 across and 4 down. Each panel is COMPLETELY FILLED by its painting, edge to edge, with no border, no frame, no gutter, no grid lines, no captions, no text, no letters, no logos, no numbers. Painterly semi-realistic fantasy art, World of Warcraft Classic style: rich colour, visible brushwork, no photorealism. Every panel is a painted BATTLE BACKDROP for a turn-based RPG: a ground-level view of a place where a fight happens. The lower third of each panel is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters in any panel. Nothing built by people on Earth appears anywhere. Each panel is a DIFFERENT place and must look clearly different from its neighbours.

Panels, left to right, top to bottom:

1 A BOREAL SPRUCE FOREST IN DEEP SNOW: Narrow dark spruce trees heavy with snow, a few pale bare aspens between them, soft drifts in blue shadow, a low winter sun turning the snow tops gold. Far behind, jagged black peaks streaked with snow. Cold, clean and quiet; 2 A SMALL NIGHT ELF DRUID VILLAGE IN THE SNOW: Curved wooden lodges with violet roofs and carved owl posts, half buried in drifts, a stone moonwell with soft silver light, lanterns in the trees, old purple-leafed trees dusted with snow. Peaceful and a little lonely; 3 THE SHORE OF A WIDE FROZEN LAKE: Smooth blue-white lake ice with dark cracks, crumbling white and teal highborne elven ruins on the far shore, broken columns and arches half sunk in the ice, spruce on the hills behind, a pale sky. Beautiful and abandoned; 4 HOT SPRINGS IN THE MIDDLE OF A SNOWFIELD: Terraced pools of steaming turquoise water edged with orange and cream mineral crust, white steam drifting across the frame, bare dark rock and green moss round the warm pools, snowbanks and frosted spruce just beyond; 5 A WARM STEAM CAVE UNDER THE HOT SPRINGS: Dripping rock walls stained orange and cream with minerals, shallow steaming pools on the floor with a faint turquoise glow, icicles only near the entrance light behind, warm wet air and drifting steam; 6 A FURBOLG VILLAGE GOING WRONG: Big round hide-and-log huts and carved bear totems in the snow, but the snow round them is stained a sickly dark green-black, the totems split and oozing, dead spruce, a heavy grey sky. Unsettling, not gory; 7 HIGH, WIND-SCOURED SNOW HILLS: Rolling white ridges with snow blowing off the crests, frost-blasted thistles and dead shrubs poking through, old bones half buried in a drift, black rock outcrops, a hard bright sky. Exposed and freezing; 8 AN OLD, DARK SPRUCE THICKET: Huge ancient spruce close together, trunks grey with lichen, deep blue shade under the branches, owl feathers caught in the bark, a carpet of needles where the snow can't reach, thin shafts of light. Still and watchful.
```

| Panel | Slice to `assets/backgrounds/` | Used for |
|---|---|---|
| 1 | `winterspring/ws_spruce_snowfield.png` | Winterspring West's open ground, the Timbermaw approach |
| 2 | `winterspring/ws_starfall.png` | Starfall Village |
| 3 | `winterspring/ws_kel_theril.png` | Lake Kel'Theril |
| 4 | `winterspring/ws_hot_springs.png` | Frostfire Hot Springs |
| 5 | `winterspring/ws_frostfire_grotto.png` | the Frostfire Grotto (West's cave) |
| 6 | `winterspring/ws_winterfall_village.png` | Winterfall Village, Winterspring East |
| 7 | `winterspring/ws_ice_thistle.png` | the Ice Thistle Hills |
| 8 | `winterspring/ws_owl_wing.png` | Owl Wing Thicket |

### SHEET WS2: East's cave, North, South and Everlook

```
Generate ONE image, 2048x2304, laid out as a strict 2 columns x 4 rows grid = 8 separate wide landscape paintings, each panel exactly 1024x576 (16:9). COUNT THEM: exactly 2 across and 4 down. Each panel is COMPLETELY FILLED by its painting, edge to edge, with no border, no frame, no gutter, no grid lines, no captions, no text, no letters, no logos, no numbers. Painterly semi-realistic fantasy art, World of Warcraft Classic style: rich colour, visible brushwork, no photorealism. Every panel is a painted BATTLE BACKDROP for a turn-based RPG: a ground-level view of a place where a fight happens. The lower third of each panel is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters in any panel. Nothing built by people on Earth appears anywhere. Each panel is a DIFFERENT place and must look clearly different from its neighbours.

Panels, left to right, top to bottom:

1 A YETI CAVE IN THE HILLS: A rough tunnel of blue ice and grey rock, frozen waterfalls on the walls, bones and torn hides piled in a corner, a crude nest of dry grass and fur, cold blue light from the ice; 2 THE EDGE OF A HUGE GLACIER UNDER BLACK PEAKS: A wall of cracked blue glacier ice, seracs and crevasses, black rock spires around it, a wind-packed snow shelf in front, a deep blue sky. Enormous scale; 3 OPEN TUNDRA BESIDE A BRAIDED GLACIAL RIVER: Many shallow milky-grey river channels weaving across a wide gravel bed, early snow on the tundra, patches of red and gold dwarf birch, scattered thin black spruce leaning in the muskeg, a long low mountain range far off. The Yukon, painted; 4 FURBOLG DENS DUG DEEP INTO FROZEN EARTH: Rough earthen tunnels braced with logs and bones, frost on the roots in the ceiling, abandoned fur bedding, dim light from a crack above. Further in, the earth gives way to ice; 5 A HUGE CAVERN INSIDE A GLACIER: Walls and ceiling of deep blue ice with trapped air bubbles and dark bands of old rock, a frozen floor, columns where ice meets ice, light filtering blue through the ceiling. Silent and vast; 6 THE FOOT OF A GLACIER WHERE IT MEETS THE LAND: A tumbling icefall of blue blocks behind, a moraine of grey rubble and boulders in front, a small milky meltwater lake, a few hardy spruce on the slopes. Raw and loud with cold; 7 WHERE WINTER ENDS AT A SEALED FOREST: Snow and spruce in front, then a line of towering ancient trees, much greener and larger, rising behind a faint shimmering wall of pale light that blocks the way. Mystery, not menace; 8 A GOBLIN BOOMTOWN STREET IN THE SNOW: Crooked timber and iron buildings with tin roofs, smokestacks puffing, strings of lanterns across the street, crates and barrels stacked in the slush, a zeppelin tower in the distance against an evening sky with a faint aurora. Busy, warm windows, cold air.
```

| Panel | Slice to `assets/backgrounds/` | Used for |
|---|---|---|
| 1 | `winterspring/ws_ice_thistle_caves.png` | the Ice Thistle caves (East's cave) |
| 2 | `winterspring/ws_high_glacier.png` | Winterspring North, Frostsaber Rock and the high glacier |
| 3 | `winterspring/ws_tundra_river.png` | Winterspring North's low country |
| 4 | `winterspring/ws_deep_dens.png` | the North cave system, the den end |
| 5 | `winterspring/ws_ice_cavern.png` | the North cave system, the glacier end |
| 6 | `winterspring/ws_glacier_foot.png` | Winterspring South, the glacier foot |
| 7 | `winterspring/ws_hyjal_border.png` | Winterspring South, the Hyjal border |
| 8 | `winterspring/ev_streets.png` | Everlook |

### SHEET WS3: Mazthoril and Darkwhisper Gorge

```
Generate ONE image, 2048x1152, laid out as a strict 2 columns x 2 rows grid = 4 separate wide landscape paintings, each panel exactly 1024x576 (16:9). COUNT THEM: exactly 2 across and 2 down. Each panel is COMPLETELY FILLED by its painting, edge to edge, with no border, no frame, no gutter, no grid lines, no captions, no text, no letters, no logos, no numbers. Painterly semi-realistic fantasy art, World of Warcraft Classic style: rich colour, visible brushwork, no photorealism. Every panel is a painted BATTLE BACKDROP for a turn-based RPG: a ground-level view of a place where a fight happens. The lower third of each panel is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters in any panel. Nothing built by people on Earth appears anywhere. Each panel is a DIFFERENT place and must look clearly different from its neighbours.

Panels, left to right, top to bottom:

1 ICY CAVES KEPT BY BLUE DRAGONS: Tall halls of ice and dark rock, huge blue crystals growing from the walls with arcane light inside them, frost runes faintly glowing on the floor, a cold mist. Magical and dangerous; 2 A BLUE DRAGON'S LAIR DEEP UNDER THE MOUNTAIN: A vast round chamber of ice, a frozen hoard of coins and relics under clear ice, giant claw marks on the walls, a crack in the ceiling showing the sky, swirling blue arcane light; 3 A NARROW GORGE WHERE DEMONS HAVE BROKEN THROUGH: Steep black rock walls, snow on the ledges melted and scorched, green fel fire burning in cracks on the floor, broken stone wards and toppled carved standing stones, a dark sky streaked green. Dread, not gore; 4 THE DEEPEST END OF A DEMON-HELD GORGE: The walls close in overhead, fel-green light rising from a jagged rift in the ground, ice turned black and glassy, spiked demonic stonework growing out of the rock. The worst place in Winterspring.
```

| Panel | Slice to `assets/backgrounds/` | Used for |
|---|---|---|
| 1 | `mazthoril/mz_ice_halls.png` | Mazthoril, the outer caves (normal and heroic) |
| 2 | `mazthoril/mz_lair.png` | Mazthoril, the deep lair (the last bosses) |
| 3 | `darkwhisper/dw_gorge.png` | Darkwhisper Gorge, the gorge (normal and heroic) |
| 4 | `darkwhisper/dw_depths.png` | Darkwhisper Gorge, the end of the gorge (the last bosses) |

New folders (`winterspring`, `mazthoril`, `darkwhisper`) go into `world/combat_backgrounds.py` when the art lands.

---

## Part 2: the Everlook faction image

One painting, 1024x768, sliced to `assets/ui/factions/bg_everlook.png`. Same rules as the other faction cards
(`docs/faction_art_prompts.md`).

```
Generate ONE landscape painting, 1024x768, filling the frame edge to edge, with no border, no frame, no text, no
letters, no logos, no banners with writing, no numbers. Painterly semi-realistic fantasy art in the style of World of
Warcraft loading screens: rich, atmospheric, soft painted edges, a sense of place.

This is a BACKGROUND for a game's faction card, so the composition matters: the place and its people fill the upper
two-thirds; the lower third is calmer and darker (snow, shadow or mist) so white text can be read over it; a soft
natural vignette toward the edges; no single face close to the viewer, figures small or seen from behind; nothing
bright or busy in the lower third.

EVERLOOK: a booming goblin trading town high in a snowy mountain valley at dusk. Crooked timber, brick and riveted iron
buildings with tin roofs crowd the slopes, warm light in every window, smokestacks and steam rising, a tall zeppelin
tower with a small goblin zeppelin moored at the top, strings of lanterns over the streets. Tiny goblins hurry about
with crates; a few people in heavy fur parkas lead a dog sled down the main street. Dark snow-laden spruce forests and
jagged black peaks all around, and a green and violet aurora across the evening sky. Rich, busy, warm against the
cold.
```

Slice to: `bg_everlook`
