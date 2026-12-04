# Winterspring's dungeons: the bosses, and their sprite sheet (WD1)

**Status (4 Dec 2026): WD1 delivered and sliced to `assets/creatures/wd_*`; Icemaw and Snowmaw wear theirs now, the dungeon bosses get theirs when the dungeons go in.** For `docs/winterspring_brief.md`.

Kyle, 4 Dec 2026: "58-60 and 60 - both with heroics too", then "likely some sprites for the dungeon bosses". Both
dungeons are in Winterspring South. Each is two maps, like the Drowned Palace and the Exclusion Zone, and each map's
backdrop is already in (WS3: `mz_ice_halls`, `mz_lair`, `dw_gorge`, `dw_depths`). The threats are separate: the blue
dragonflight's trouble at Mazthoril has nothing to do with what's coming out of Darkwhisper Gorge.

## Mazthoril (58-60): the blue dragonflight's caves

Magister Coldspark's line in Everlook sets it up: the magic coming out of the caves has turned strange and much colder.
Her apprentice at the door says the blues are guarding the caves harder than they ever have, "afraid of something, or
hiding it". They're hiding a clutch of eggs that came through the Integration frozen solid, and the cold pouring out
of Mazthoril is the flight trying to keep them alive.

**The Ice Halls** (map 1): crystal halls cut into the mountain, frost runes on the floor.
1. **Frostwarden Ylthas**, a blue dragonspawn with a great glaive, holding the gate. Wards the floor in runes you
   mustn't stand on.
2. **The Shardmother**, a construct of blue crystal grown out of the walls. Shatters into shards and pulls them back.
3. **Arcanist Neltheria**, a blue dragon wearing the shape of a high elf mage. Halfway through she stops pretending.

**The Deep Lair** (map 2): the dragons' round chamber under the mountain, the frozen hoard, the sky through a crack.
4. **Hoardkeeper Rimescale**, an old, scarred drake coiled on the frozen hoard. Buries you in coins and ice.
5. **Azurmaw, Eldest of Mazthoril**, the great blue dragon, curled round the frozen clutch. She fights hardest when
   you get near the eggs.

## Darkwhisper Gorge (60): the broken seal

The Watchers sealed this gorge long ago. Since the Integration the seal has been cracking, and the demons are walking
out through the cracks. Warden Shaela Frostbrand in Everlook and Watcher Ise Nightfrost at the mouth hold the line.

**The Gorge** (map 1): the black gorge, fel fire in the cracks, the Watchers' toppled stones.
1. **Gatewarden Zhaarok**, a felguard captain who broke the first seal-stone. Carries a piece of it as a shield.
2. **The Whisperer**, a hooded eredar who gives the gorge its name: voices in your head, your allies turned on you.
3. **Grothak the Pit-Fed**, a huge pit-beast of fel and stone that climbed up out of the rift. Hungry.

**The Rift** (map 2): the gorge's end, fel light rising from a rift, black glass ice and spiked demon stonework.
4. **The Bound Watcher**, a night elf warden who held the seal from the inside for ten thousand years and was bound
   to it when it broke. Tragic, not evil: she begs you to finish it.
5. **Lord Ixarath, Breaker of Seals**, a doom lord with a burning brand in one hand and broken seal-chains round his
   wrists. The last thing between Winterspring and the rift.

Both get heroic modes: the same bosses at 66, a Frontier Mark drop on every boss, their drops on the quartermasters'
Heroic shelf. Everlook rep: every boss kill pays it, the road to exalted.

## The cave bosses (borrowing art today)

The nine cave bosses use the game's own sprites for now. Two of them would read much better with their own picture,
so they're on the same sheet as 11 and 12, if you want them: **High Chieftain Snowmaw** (the Winterfall Deeps' last
boss) and **Matriarch Icemaw** (the Ice Thistle Caves). Skip them and the sheet is 10, and they keep their borrowed art.

---

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| WD1 | 12 bosses: Mazthoril, Darkwhisper Gorge, two cave bosses | 2048x1536 | 4 x 3 (512) | magenta |

**References to attach (at most three):** `assets/creatures/az_blue_dragonspawn.png` (the blues' family look),
`assets/creatures/fw_boss_doom_lord.png` (the demon style), `assets/creatures/az_rot_furbolg.png` (the Winterfall).

Slicing: `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png winterspring_wd1 --stage`,
look at the contact sheet, then run it without `--stage`.

```
Generate ONE sprite sheet image, 2048x1536, a 4 columns x 3 rows grid = 12 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are DUNGEON BOSSES seen from a slight 3/4 top-down angle in a ready, aggressive, imposing stance, never calm portraits, all drawn at the SAME cell height whatever their real size. Each one must have a strong, unmistakable silhouette and one signature feature you'd remember. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. None of them is a known character from any game.

Setting: WINTERSPRING, a frozen mountain valley at the top of the world: deep snow, black peaks, blue glacier ice, the blue dragonflight's crystal caves, and a black gorge where demons are breaking out through an ancient seal.

Row 1, left to right:
1 FROSTWARDEN YLTHAS: a tall blue dragonspawn (dragon upper body on a powerful serpentine-legged lower body) in silver-and-blue warding armour, holding a huge crescent glaive with frost runes glowing along the blade, small swept-back horns, glowing pale blue eyes.
2 THE SHARDMOTHER: a towering construct made entirely of jagged blue crystal grown out of cave rock, roughly humanoid with long uneven arms, shards orbiting its shoulders, a cold white light burning in its hollow chest.
3 ARCANIST NELTHERIA: a high elf sorceress in flowing blue and silver robes with a tall collar, but her shape is slipping: one arm has become a scaled blue dragon's claw, faint wings of light behind her, slit pupils, arcane frost swirling round her raised hand.
4 HOARDKEEPER RIMESCALE: an old, battle-scarred blue drake (wings, four legs, long neck) with cracked and frosted scales and one milky blind eye, half buried in a pile of frozen gold coins and goblets, icicles hanging from its jaw.

Row 2, left to right:
5 AZURMAW, ELDEST OF MAZTHORIL: a great blue dragon, the biggest and grandest creature on the sheet, deep sapphire scales edged with frost, a crown of long ice-white horns, wings half spread, coiled protectively round three large pale blue eggs sealed in clear ice.
6 GATEWARDEN ZHAAROK: a hulking green-skinned felguard demon captain in spiked black armour, horned helm, a heavy fel-burning axe in one hand and, as a shield, a broken slab of a carved grey seal-stone strapped to his other arm.
7 THE WHISPERER: a tall, thin hooded eredar demon (grey-violet skin, small backswept horns, hooves) in tattered dark robes, its face mostly hidden in the hood except glowing green eyes and a too-wide smile, faint green wisps like whispering mouths curling round its long fingers.
8 GROTHAK THE PIT-FED: an enormous hunched pit-beast, half fel-burning flesh and half cracked black stone, four thick arms, a gaping jaw full of jagged teeth, green fire leaking from cracks along its back, chains broken off its wrists.

Row 3, left to right:
9 THE BOUND WATCHER: a night elf woman in old dark-silver Watcher armour and a long cloak, holding a moon-glaive, her purple skin cracked with green fel light where chains of broken seal-stone have fused into her arms; her face is sad and exhausted, not evil.
10 LORD IXARATH, BREAKER OF SEALS: a massive doom lord demon with great bat-like wings, huge curling horns, black and crimson armour, a burning fel brand-sword in one hand and broken seal-chains hanging from both wrists, green fire round his feet.
11 HIGH CHIEFTAIN SNOWMAW: a huge furbolg chieftain (bear-man, white winter fur) gone rotten: patches of fur fallen out over sickly green-black skin, a crown of bone and antler, a great club studded with ice, a ragged cloak of pelts.
12 MATRIARCH ICEMAW: a massive white-furred yeti matriarch, broader and older than any yeti, frost-blue horns curling from her brow, icicles in her shaggy fur, huge fists raised, a necklace of bones and old trophies.
```

Slice order: `wd_frostwarden_ylthas`, `wd_shardmother`, `wd_arcanist_neltheria`, `wd_hoardkeeper_rimescale`,
`wd_azurmaw`, `wd_gatewarden_zhaarok`, `wd_the_whisperer`, `wd_grothak`, `wd_bound_watcher`, `wd_lord_ixarath`,
`wd_high_chieftain_snowmaw`, `wd_matriarch_icemaw`
