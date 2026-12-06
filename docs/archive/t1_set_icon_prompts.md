> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# T1 set gear icons: 180 icons in ten sheets of 18 (three sets per sheet)

Kyle, 5 Dec 2026: "So each token we only use identical looks. Hence why 30x6 do 180 icons and not like 468 icons" and
"We can do them in batches of 20 to ensure quality". Batches of **18**: three sets of six per sheet, so a set is never
split across two images and its six pieces always match. Every version of a piece shares its picture (no recolours).

Files: `tools/icon_sheets/t1_sets_sheet<N>.png`, sliced into `assets/icons/gear/t1_<class>_<slot>.png`, which
`world/gear_sets.icon_for()` already looks up. Until a sheet arrives its pieces show the ordinary slot icon.

**Try sheet 1 first** and send it back before the others, so any layout or style fix is one prompt, not ten.
Attach two or three T0 set icons (`assets/icons/gear/t0_*_chest.png`) as the style reference: T1 is the same
style, a tier grander.

---------------------------------------------------------------------
## SHEET 1 - Warrior, Paladin, Knight of Xoroth

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: massive gunmetal steel plate shaped like a fortress gatehouse, portcullis bars on the visor and chest, cracked stone details and deep crimson cloth; gunmetal and crimson.
Row 2: ivory-white plate with gold sunburst halos, a winged helm and sapphire gems set in every piece; ivory, gold and sapphire blue.
Row 3: jagged obsidian plate split by glowing molten brimstone seams, curled demon horns and hanging chains; obsidian black and molten yellow-orange.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Warrior | Bastion of the Broken Gate | t1_warrior_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Paladin | Oathsworn Radiance | t1_paladin_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Knight of Xoroth | Brimstone Dominion | t1_knight_of_xoroth_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 2 - Guardian, Cultist, Starcaller

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: towering bright steel plate with a lion crest, royal blue tabard trim and small battle-banner tassels; polished steel and royal blue.
Row 2: void-black plate with writhing tentacle filigree and staring violet eye gems; jet black and void purple.
Row 3: moonsilver plate etched with crescent moons and constellations that glow pale blue-white; silver and moonlight blue.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Guardian | Bulwark of the Last Stand | t1_guardian_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Cultist | Raiment of the Black Empire | t1_cultist_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Starcaller | Moonforged Aegis | t1_starcaller_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 3 - Sun Cleric, Primalist, Shaman

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: radiant gold plate with winged sun discs and flowing white cloth edged in pale flame; gold and white flame.
Row 2: heavy bronze and storm-grey stone plate with hoofprint motifs, lightning-carved runes and thick bison fur; bronze, storm grey and electric blue.
Row 3: heavy mail with stone pauldrons, carved totem faces, amber beads and crackling blue lightning; earth brown, amber and storm blue.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Sun Cleric | Zenith Regalia | t1_sun_cleric_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Primalist | Thunderhoof Warplate | t1_primalist_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Shaman | Earthfury's Mantle | t1_shaman_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 4 - Hunter, Witch Hunter, Tinker

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: forest-green mail with gold feather and arrow-fletching motifs (the head piece has an eagle crest); forest green and gold.
Row 2: ash-grey mail with silver holy sigils and smouldering ember edges (the head piece is a wide-brimmed hat with a silver band); ash grey, silver and ember orange.
Row 3: brass exosuit mail with glowing blue power cells, pistons and cogs (the head piece is a visored helmet with lenses); brass and electric blue.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Hunter | Trueflight Battlegear | t1_hunter_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Witch Hunter | Ashen Inquisitor's Mail | t1_witch_hunter_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Tinker | Overclocked Exo-Rig | t1_tinker_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 5 - Venomancer, Reaper, Rogue

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: black chitin-plated mail shaped like a giant spider, a many-eyed gem helm and dripping venom; black chitin and acid green.
Row 2: midnight mail wrapped in a ragged spectral shroud with skull clasps and wisps of ghostly souls; midnight black and spectral cyan.
Row 3: sleek midnight-blue leather with silver dagger-shaped buckles (the head piece is a hood with a half-mask); midnight blue and silver.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Venomancer | Broodmother's Embrace | t1_venomancer_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Reaper | Soulreaver's Shroud | t1_reaper_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Rogue | Nightstalker's Garb | t1_rogue_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 6 - Druid, Barbarian, Witch Doctor

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: living heartwood leather with blooming flowers and glowing golden sap (the head piece has antlers); warm wood, leaf green and golden sap.
Row 2: great furs and tanned hide with red ancestral war paint, carved bone and tusk trophies (the head piece has huge ram horns); hide brown, bone and red.
Row 3: painted leather hung with beads, feathers and small spirit charms (the head piece is a large carved tiki mask); jungle teal, bone and orange.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Druid | Heartwood Vestments | t1_druid_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Barbarian | Warchief's Ancestral Hide | t1_barbarian_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Witch Doctor | Loa-Blessed Regalia | t1_witch_doctor_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 7 - Felsworn, Templar, Bloodmage

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: dark leather harness bound with chains and fel-green tattooed runes (the head piece is horned); black leather and bright fel green.
Row 2: white and silver leather with argent sun symbols and blue sashes (the head piece is a hooded cowl); white, silver and blue.
Row 3: dark crimson leather with blood-red gems, high vampiric collars and bat-wing motifs; crimson, black and gold.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Felsworn | Felbound Harness | t1_felsworn_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Templar | Argent Vigil | t1_templar_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Bloodmage | Sanguine Covenant | t1_bloodmage_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 8 - Ranger, Runemaster, Priest

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: light grey-green leather with swirling wind motifs and quiver straps (the head piece is a hood); sage green and silver.
Row 2: rugged dark leather etched with glowing elemental runes, frost blue, fire orange and arcane violet together on every piece; dark leather and tri-colour rune glow.
Row 3: flowing white cloth robes with silver-blue choir embroidery and a feathered wing motif (the head piece is a halo crown); white and silver-blue.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Ranger | Windrunner's Pursuit | t1_ranger_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Runemaster | Runecarver's Battlegarb | t1_runemaster_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Priest | Vestments of the High Choir | t1_priest_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 9 - Mage, Warlock, Necromancer

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: royal violet cloth robes with small floating arcane crystals and gold runes; violet and arcane blue.
Row 2: black cloth robes with crimson lining, small skull motifs and licks of green felfire; black, crimson and green.
Row 3: bone-white and frost-blue cloth robes with phylactery gems and a skull crown; bone and frost blue.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Mage | Arcanist's Ascendancy | t1_mage_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Warlock | Doomcaller's Attire | t1_warlock_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Necromancer | Lichbound Shroud | t1_necromancer_head, _shoulder, _chest, _hands, _legs, _feet |

---------------------------------------------------------------------
## SHEET 10 - Pyromancer, Chronomancer, Stormbringer

PROMPT (paste this whole block):

```
Generate ONE sprite sheet image, 1152x768 (landscape), a grid of 6 columns x 3 rows = 18 separate item icons (each
cell 192 wide x 256 tall). Flat pure #FF00FF magenta background everywhere. Each icon is a SQUARE icon about 170x170,
centred in its own cell with a clear margin, not touching its neighbours or the image edge. Painterly semi-realistic
World of Warcraft Classic item-icon style, matching the attached icons: ONE piece of armour per icon, empty (nobody
wearing it), filling a square with slightly rounded corners, a thin dark bevelled border and a plain dark
neutral-grey background inside the square. These are EPIC raid tier sets: grander and more ornate than ordinary
armour, with richer detail, a little glow and a strong readable silhouette, soft lighting from the top-left. No text,
no letters, no numbers, no labels, no grid lines, no people, no faces. Avoid magenta or pink inside any icon.

The sheet is THREE armour sets, ONE ROW EACH. Within a row all six icons must clearly be the same set: same
materials, same colours, same motif. Each row uses its own colours and must look different from the other rows.

Every row is one set, in this order, left to right:
  1 head piece (front view), 2 shoulder pieces (a matched pair), 3 chest piece (front view),
  4 hand pieces (a matched pair of gloves or gauntlets), 5 leg piece (front view), 6 foot pieces (a matched pair of boots)

Row 1: scarlet and gold cloth robes patterned with phoenix feathers and burning edges; scarlet, gold and flame.
Row 2: bronze and deep teal cloth robes with clock faces, small hourglasses and swirling golden time-sand; bronze and teal.
Row 3: storm-blue cloth robes with crackling white lightning and whirlwind trims; storm blue and white lightning.
```

| Row | Class | Set | Files |
|---|---|---|---|
| 1 | Pyromancer | Phoenixfire Robes | t1_pyromancer_head, _shoulder, _chest, _hands, _legs, _feet |
| 2 | Chronomancer | Regalia of the Endless Hour | t1_chronomancer_head, _shoulder, _chest, _hands, _legs, _feet |
| 3 | Stormbringer | Tempestcaller's Raiment | t1_stormbringer_head, _shoulder, _chest, _hands, _legs, _feet |
