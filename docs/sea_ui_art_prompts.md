# The sea's UI art: the currents' depth chart, the two factions' pages, the mounts' and tabards' icons

Kyle, 11 Dec 2026: "For the current keeper we can use some art, 1 prompt, that generates 4 images to show the different
tiers. We also need art for faction rep pages. Then to get art for summoning mounts."

| Sheet | What | Slices to |
|---|---|---|
| SC1 | the current-keeper's depth chart: four stacked strips, one per tier | `assets/ui/sea_chart/band_{shallows,kelp,coral,abyss}.png` (ui/flight_map.py SEA_BANDS) |
| FC7 | the Deepcallers' and the Oaren's rep pages | `assets/ui/factions/bg_deepcallers.png`, `bg_oaren.png` |
| SI1 | the eight sea mounts' reins (what you click to summon) and the two tabards | `assets/icons/collection/col_reins_<mount id>.png`, `assets/icons/gear/tabard_<faction>.png` |

## SHEET SC1: the depth chart (one image, four strips)

The chart is about 900x512 on screen, split into four bands, top to bottom. Each strip is one band.

```
Generate ONE image, 1792x1024, made of exactly 4 horizontal strips stacked from top to bottom, each strip exactly 1792x256, together forming one continuous cross-section of a tropical ocean from the surface down to the deepest trench. No gaps, no borders, no frames, no grid lines, no text, no letters, no labels, no numbers. Painterly semi-realistic fantasy art in the style of World of Warcraft loading screens, seen from the side like a cutaway diagram of the sea, soft painted edges.

Each strip is its own depth, darker than the one above, and the colours blend smoothly where one strip meets the next. Keep every strip calm in its middle band (from about a quarter to three quarters of its height), with no large shapes there, because map pins and labels are drawn over it. Put detail along the top and bottom edges of each strip instead.

Strip 1, top: THE SHALLOWS. Bright turquoise water lit by the sun, rippling light rays coming down from the surface along the top edge, white sand and giant clams along the bottom edge, a few small reef fish, a stilt-village's wooden posts just visible at the far left.

Strip 2: THE KELP. Green-gold water, giant kelp stalks rising from the bottom edge to the top edge with golden gas bladders, sunshafts fading, a dim far-off coil of a huge eel among the stalks, soft green haze.

Strip 3: THE CORAL. Deep blue water, a great reef wall of red, orange and violet coral along the bottom and one side, coral fans, glowing pale-gold lanterns of a gentle sea people set into the reef, a pale shark's silhouette far off.

Strip 4, bottom: THE ABYSS. Near-black blue water, bioluminescent cyan and pale-gold points of light, glowing anemones and black smoker chimneys along the bottom edge with a faint orange glow, the faint shape of a deep trench opening at the very bottom, an angler's lure of light in the dark.
```

## SHEET FC7: the Deepcallers and the Oaren

The same format as FC1-FC6 (docs/faction_art_prompts.md), with two panels instead of four.

```
Generate ONE image, 2048x768, laid out as a strict 2 columns x 1 row grid = 2 separate landscape paintings, each panel exactly 1024x768. COUNT THEM: exactly 2 across. Each panel is COMPLETELY FILLED by its painting, edge to edge, with no border, no frame, no gutter, no grid lines, no text, no letters, no logos, no banners with writing, no numbers. Painterly semi-realistic fantasy art in the style of World of Warcraft loading screens: rich, atmospheric, soft painted edges, a sense of place.

These are BACKGROUNDS for a game's faction card, so the composition matters: the place and its people fill the upper two-thirds of each panel; the lower third is calmer and darker (ground, shadow, mist or water) so white text can be read over it; a soft natural vignette toward the edges; no single face close to the viewer, figures small or seen from behind; nothing bright or busy in the lower third. Each panel is the faction's HOME and what it stands for, readable at a glance.

Panels, left to right:

1 THE DEEPCALLERS: Pearlwatch at golden hour, a tropical stilt village over a turquoise lagoon on a coral atoll: Bajau-style stilt houses on boardwalks, outrigger canoes, a goblin salvage dock of brass and rusted cranes at one end, troll totems and torches, a castaway shipwreck turned into houses on the far point. Pearl divers on a diving platform look down into the water, where a great bronze diving bell hangs on chains just under the surface with light glowing inside it. The lower third is the calm darkening lagoon water.

2 THE OAREN: Tidelight, an ancient underwater city of a gentle bioluminescent sea people, deep in a blue coral reef: rounded towers grown from pale coral and old carved stone, hundreds of soft pale-gold and cyan lights in pearl lanterns, tall slender figures with fin-like crests and glowing patterns under their skin drifting between terraces, coral gardens tended in rows, shafts of faint light from far above. The lower third is calm deep blue water and dark reef.
```

Slice order: `bg_deepcallers`, `bg_oaren`.

## SHEET SI1: the sea mounts' reins and the two tabards (10 icons)

Attach `col_reins_turtle.png` and `tabard_everlook.png` as style references.

```
Generate ONE image, 2560x1024, a grid of 5 columns x 2 rows = 10 separate square inventory icons, each about 512x512. Flat pure #FF00FF magenta background around each icon, with a wide margin, nothing touching the neighbours or the image edge. Each icon is ONE object, centred, filling about 75% of its cell, drawn as a classic WoW Classic inventory icon: painterly, rich colour, strong silhouette readable at 40 pixels, soft dark outline, lighting from the top-left. No frames, no borders, no text, no letters or numbers anywhere, no magenta or pink inside the icons.

Icons 1-8 are MOUNT ICONS: each is the head and shoulders of the mount, seen from a 3/4 front angle, with a glimpse of its bridle, harness or seat, and a faint underwater blue haze and a few bubbles around it inside the icon. Icons 9-10 are TABARDS: a sleeveless cloth tabard laid flat, a long rectangular front panel with the emblem large in the middle of the chest.

Row 1, left to right:
1 GREEN SEA TURTLE: an olive-and-amber sea turtle's head and the front of its patterned shell, a woven pandanus-leaf saddle pad, a string of white cowrie shells at the bridle.
2 BOTTLENOSE DOLPHIN: a grey dolphin's smiling head and dorsal fin, a turquoise and white woven sash, a rope bridle.
3 SALVAGE SKIFF: the bow of a goblin outrigger patched with riveted brass plates, a glass bubble canopy, a brass propeller just visible behind, green goblin paint and hazard stripes.
4 TAME REEF SHARK: a grey reef shark's head with black-tipped fins, a dark leather troll harness with teal and red beads and a tusk charm.
5 GREAT SEAHORSE: a teal seahorse's head and curled neck with gold-ringed plates, frills glowing faint cyan at the edges, a sea-silk seat behind its head.

Row 2, left to right:
6 LANTERN JELLYFISH: a great translucent jellyfish bell lit pale gold from inside, trailing ribbon tentacles, a sea-silk saddle netted on top with shell beads.
7 WHALE-CALF: a young blue-grey humpback's round head and white-edged fin, glowing cyan freckles, a shell-and-silk seat strap.
8 GLOWING MANTA: a great manta seen from the front, its wings spread wide, midnight blue written over with lines of glowing cyan and white script-like light.
9 TABARD OF THE DEEPCALLERS: turquoise cloth with pearl-white trim, the emblem a bronze diving bell with three wavy lines of water beneath it.
10 TABARD OF THE OAREN: deep midnight-blue cloth with glowing cyan trim, the emblem a pale pearl lantern giving off soft rays of light.
```

Slice order: `col_reins_deepcallers_green_sea_turtle`, `col_reins_deepcallers_bottlenose_dolphin`,
`col_reins_deepcallers_salvage_skiff`, `col_reins_deepcallers_tame_reef_shark`, `col_reins_oaren_great_seahorse`,
`col_reins_oaren_lantern_jellyfish`, `col_reins_oaren_whale_calf`, `col_reins_oaren_glowing_manta`,
`tabard_deepcallers`, `tabard_oaren`.
