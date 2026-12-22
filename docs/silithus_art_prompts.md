# Silithus: the art (sheets SI1, SI2 and SI3)

Old art first (Kyle, 21 Dec 2026). The ground, the hive floors, the rocks, Cenarion Hold's buildings and the plain desert
animals are already in the game. What's missing is creatures (every silithid in the game shares nine pictures) and anything
Tuareg. The hive is ink-black and the Unjoined are chalk-white with rags of blue cloth, so a player can tell them apart.

**Slicing:** all three are 6 x 4 on magenta.

**SI1 ids, in order:** 1 si_scuttler, 2 si_digger, 3 si_spitter, 4 si_wasp, 5 si_shieldhead, 6 si_longleg, 7 si_listener,
8 si_caller, 9 si_unjoined_small, 10 si_unjoined_worker, 11 si_unjoined_speaker, 12 si_unjoined_guard, 13 si_borrowed_man,
14 si_borrowed_guard, 15 si_camel, 16 si_viper, 17 si_addax, 18 si_haboob, 19 si_boss_throat, 20 si_boss_teacher,
21 si_boss_crystal, 22 si_boss_mayor, 23 si_boss_well, 24 si_boss_dune_worm.

**SI2 ids, in order:** 1 si_tent_large, 2 si_tent_small, 3 si_tent_market, 4 si_mud_house, 5 si_mud_house_tall,
6 si_mud_tower, 7 si_buried_roof, 8 si_buried_tower, 9 si_desert_well, 10 si_salt_stack, 11 si_salt_sledge, 12 si_camel_saddle,
13 si_camel_resting, 14 si_water_skins, 15 si_tea_fire, 16 si_rug_cushions, 17 si_date_palm, 18 si_acacia, 19 si_hive_crystal,
20 si_hive_crystal_large, 21 si_hive_chimney, 22 si_word_wall, 23 si_unjoined_mound, 24 si_shut_gate.

**SI3 ids, in order:** `si_npc_01` to `si_npc_24`.

## SI1: creatures
References: `fe_silithid_warrior`, `fe_boss_deep_mother`, `ug_boss_hivebreaker`.

```
Generate ONE sprite sheet image, as large as you can make it (ideally 2048x2048 or bigger), a strict 6 columns x 4 rows grid = 24 separate creature sprites. Flat pure #FF00FF magenta background everywhere. Each creature is ONE single full-body figure, centred in its own cell with a wide empty margin, nothing touching a neighbour or the image edge, nothing detached floating beside it. Painterly semi-realistic World of Warcraft Classic style matching the attached reference sprites: seen from a slight 3/4 view from above, facing down-left toward the viewer, strong readable silhouette, soft dark outline, soft lighting from the top-left. No ground, no cast shadow, no text, no letters, no labels, no grid lines, no frames. Never use magenta or pink anywhere inside a creature (purples are deep ink violet, never pink).

Setting: a desert where giant insects called silithids have started learning to speak. There are two kinds. THE HIVE is INK-BLACK: glossy blue-black shells, dull bronze edges, amber eyes, a thin amber glow in the joints. THE UNJOINED have left the hive and are CHALK-WHITE: pale sand-worn shells, soft blue eyes, no glow, with small rags of indigo cloth tied round their limbs on purpose. Every insect must have a clearly different body plan and silhouette from the others, not the same bug at a different size.

Row 1, THE HIVE: 1 a small low scuttler like a flattened cockroach with far too many short legs. 2 a digger with two huge spade-shaped forelimbs and a wedge head. 3 a round-bodied spitter with a swollen amber sac under its throat. 4 a thin sand wasp with four narrow smoky wings and a long needle tail. 5 a heavy guard whose whole head is one broad flat shield. 6 a tall stilt-legged stalker with a tiny body held high on six very long legs.
Row 2, THE ONES THAT TALK: 7 a listener, hunched and still, with two enormous dish-shaped plates like ears. 8 a caller, upright, with a fan of hollow tubes along its back like organ pipes. 9 a small Unjoined, round and shy, holding a pebble in its front feet. 10 an Unjoined worker carrying a clay pot on its back, held on with blue cloth. 11 the Unjoined's speaker, standing nearly upright, thin, one front limb raised as if it is about to say something, a long indigo scarf round its neck. 12 an Unjoined guard, broad and scarred, one front blade broken off and bound in blue cloth.
Row 3, THE DESERT: 13 a black silithid standing on its back legs INSIDE a human's long indigo desert robe and wrapped turban, trying to pass for a man, amber eyes in the shadow of the cloth, claws showing at the cuffs. 14 the same idea but bigger, a black silithid wearing a town guard's leather coat and holding a spear the wrong way up. 15 a dromedary camel with one hump and a plain woven saddle blanket. 16 a giant horned desert viper, coiled. 17 an addax antelope with long twisted horns and a white coat. 18 a sandstorm given a body: a towering hunched shape of whirling ochre sand round a dark crystal heart.
Row 4, THE BOSSES, larger and more detailed: 19 THE THROAT, a vast bloated black silithid queen whose whole front is a ring of many small moving mouths, amber light deep inside. 20 THE TEACHER, a tall thin ancient black silithid with a cracked shell, chalk marks scratched all over its own body, one long pointing claw. 21 a black silithid grown right through with jagged amber crystal, half insect and half stone. 22 THE MAYOR, a fat black silithid squeezed into a rich embroidered robe with a heavy silver chain of office and a crooked turban. 23 THE THING IN THE WELL, a pale eyeless many-armed creature pulling itself up over a broken ring of well stones. 24 a colossal desert worm rearing up, ribbed sand-coloured hide, a round mouth with rings of teeth.
```

## SI2: buildings and props
References: `tb_home_adobe_1`, `tb_first_tent`.

```
Generate ONE sprite sheet image, as large as you can make it (ideally 2048x2048 or bigger), a strict 6 columns x 4 rows grid = 24 separate buildings and props. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object (or one tidy group where described), centred in its own cell with a wide margin, not touching a neighbour or the image edge. No ground, no sand patch under it except where described, no cast shadow, no text, no letters, no numbers, no labels, no grid lines, no frames, no people. Never use magenta or pink anywhere on the objects.

Painterly semi-realistic World of Warcraft Classic style matching the attached references: strong readable silhouette, soft dark outline, chunky slightly exaggerated shapes legible at small size, rich hand-painted texture, soft lighting from the top-left. Camera: isometric three-quarter view elevated about 45 degrees, every building with its door toward the lower-right. Objects keep their relative scale: a water skin is far smaller than a house.

Setting: a desert where a piece of Earth's Sahara has landed. The caravan people are Tuareg: indigo cloth, silver, red and ochre leatherwork with geometric tooling, goat-hide tents. Their towns are Saharan mud-brick: smooth rounded ochre walls, wooden beams sticking out in rows, small dark windows with pale painted borders. The insects' things are ink-black resin and amber crystal.

Row 1, THE CARAVAN: 1 a large low Tuareg tent of red-brown goat hide on carved poles, the front open, woven mats along the sides. 2 a small round-backed Tuareg tent. 3 an open trading tent with an indigo awning, silver, cloth and leather bags laid out. 4 a one-storey mud-brick house with rows of beam ends. 5 a two-storey mud-brick house with a flat roof and an outside stair. 6 a tall tapering mud-brick tower with many rows of wooden beams sticking out.
Row 2, THE BURIED TOWN AND THE WELL: 7 only the flat roof and top edge of a mud-brick house, the rest drowned in a smooth drift of pale sand. 8 the top third of a mud-brick tower leaning out of a sand drift. 9 a desert well: a low ring of worn stone with a wooden A-frame, a pulley and a leather bucket. 10 a neat stack of large grey-white slabs of rock salt bound with rope. 11 a wooden sledge loaded with salt slabs. 12 a decorated camel saddle with a tall three-pronged pommel, resting on a stand.
Row 3, LIFE IN THE SAND: 13 a dromedary camel kneeling at rest, loaded with bags and salt. 14 a wooden tripod hung with three goat-skin water bags. 15 a small fire in a sand hollow with a blue enamel teapot and three small glasses on a brass tray. 16 a patterned leather rug with embroidered cushions. 17 a tall date palm with hanging clusters of dates. 18 a flat-topped desert acacia tree.
Row 4, THE HIVES: 19 a small cluster of jagged amber crystals growing out of black resin. 20 a huge leaning amber crystal as tall as a house, veined with black. 21 a tall ink-black hive chimney, ribbed and twisted, with round holes giving off a dim amber glow. 22 a curved wall of black resin covered in hundreds of small scratched marks, like someone practising. 23 a low, round, chalk-white mound with one neat doorway and strips of indigo cloth tied above it. 24 an enormous sealed stone gate of dark sandstone, its two doors shut tight and overgrown with a crust of black resin and amber crystal. Fill the whole cell with this one.
```

## SI3: people
References: `person_1`, `person_2`.

```
Generate ONE sprite sheet image, as large as you can make it (ideally 2048x2048 or bigger), a grid of 6 columns x 4 rows = 24 separate full-body character sprites. Flat pure #FF00FF magenta background everywhere. Each character stands fully inside its own cell with a wide margin and does NOT touch or overlap neighbours or the image edge. Every character is a single standing figure, FULL BODY head to feet, facing straight toward the viewer (front view, "facing down" on a top-down game map), relaxed idle pose, slight 3/4 top-down camera angle. Each figure has the same sturdy proportion as the attached references, roughly 1 : 1.5 (width : height), and all 24 are the SAME height in the cell. No ground shadow, no ground plane, no text, no letters, no logos, no labels, no grid lines. Match the attached references EXACTLY in style: crisp detailed art with a clean dark outline, the same head size, the same rich colours, consistent lighting from the top-left. No magenta or pink anywhere in the characters. Nothing large held in the hands except where it says so.

THE PEOPLE OF A DESERT ZONE. The first sixteen are Tuareg and other Saharan people from Earth who came through with their caravan three years ago: real, dignified, working people, a natural range of brown and dark brown skin tones, all adults of different ages. Tuareg men wear long loose robes and the wrapped indigo or white turban and veil that covers the lower face; Tuareg women do not cover their faces, and wear layered indigo or black cloth with a loose head shawl and silver jewellery. Fine leatherwork, silver amulets, leather sandals. The last eight belong to the druids' hold that guards the desert. Every one is a different person, and you could tell any two apart at a glance.

Row 1, THE CARAVAN: 1 the caravan's leader, a tall woman of about sixty in deep indigo with heavy silver at her neck. 2 an old salt trader in a white turban with a grey beard showing under his loosened veil. 3 a camel driver in a dusty blue robe with a coiled rope. 4 a young woman silversmith with small tools on her belt. 5 a leatherworker with dyed red hands. 6 a guide in a dark indigo veil, only his eyes showing, a plain staff in one hand.
Row 2, THE CAMP: 7 a woman carrying a clay water jar on one hip. 8 a cheerful man with a brass tea tray and a teapot. 9 a woman musician holding a small round one-stringed fiddle. 10 a guard in a pale robe with a sheathed straight sword on his back. 11 an old woman storyteller wrapped in black with a cane. 12 a young man in a modern faded football shirt with no writing on it under an open robe, and a turban.
Row 3, THE TOWN IN THE SAND: 13 a mason with mud to the elbows. 14 a schoolteacher in round glasses and a long cream robe. 15 a well digger in rolled trousers with a rope over his shoulder. 16 a woman doctor in a white coat over desert clothes. 17 a night elf druid man with long green hair, antler headpiece and leaf-patterned robes. 18 a night elf woman sentinel in light silver and violet armour, helmet off.
Row 4, THE HOLD: 19 a tauren druid elder with braided mane and feathered staff. 20 a tauren woman herbalist with bundles of dried plants. 21 a scarred orc woman veteran in desert wraps. 22 a dwarf man prospector with goggles pushed up and a sunburned nose. 23 a goblin woman quartermaster in a wide straw hat. 24 a blood elf man scholar in sand-stained red robes with a notebook full of drawings of insects.
```
