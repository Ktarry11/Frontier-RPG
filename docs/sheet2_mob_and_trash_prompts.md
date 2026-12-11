# Creature materials sheet 2 (MM2) and 50+ vendor trash (VT4): two icon sheets, 36 each (11 Dec 2026)

Kyle, 11 Dec 2026: "expand crafting out a bit for drops to integrate into crafting... the un'goro guardian stone
idea... another single prompt of 36 icons", then "We haven't had new vendor trash in a while... 36 more vendor
trash icons... for 50+".

- **MM2** is built: tools/build_mob_materials.py `M2`, one material for every land zone 30-61 that had none. Until
  this sheet is sliced into assets/gathering_nodes/mob_reagents/ (file name = material id), each borrows a
  vendor-trash placeholder (the `.placeholder_<id>` markers).
- **VT4** is designed but not built: the 36 premium entries go into data/items/vendor_trash.json (min_level 50,
  no_adjective) once the art exists, because qa_vendor_trash_curve fails any entry without its icon.

Slice order is row by row, left to right, matching the numbered lists.

## MM2: creature materials (9 x 4)

```
Generate ONE sprite sheet image, 1536x1024, a 9 columns x 4 rows grid = 36 separate game icons (each cell about 170x256). Flat pure #FF00FF magenta background everywhere. Each icon is ONE single object, centred in its own cell with a WIDE empty margin on every side: nothing touches a neighbour or the image edge. Painterly semi-realistic WoW Classic inventory-icon style for crafting reagents: strong readable silhouette, soft dark outline, chunky simple shapes, soft lighting from the top-left, a slight 3/4 view. These are raw parts taken off monsters, so they look natural and a little rough, not crafted or polished. No hands, no text, no labels, no grid lines, no frames, no borders, no containers unless named. No magenta or pink inside any icon. Row by row, left to right:

Row 1:
1. DRAGONMAW CHAIN-LINK: one heavy oval link of black iron, scorched, with a broken edge
2. RED WHELP SCALE: one small glossy red dragon scale, warm orange glow at its edge
3. OGRE KNUCKLEBONE: one big yellowed knucklebone with a hole drilled through it and a scrap of cord
4. TITAN RUNE-CHIP: a chip of grey carved stone with half a glowing pale-blue rune on its face
5. SCAR DRAKE SCALE: one sooty black dragon scale, cracked, with ember-red light in the cracks
6. SILKWOOD THREAD: a loose skein of green-gold spider thread with a sticky shine
7. BLOODSCALP JUJU: a small knot of red feathers, two teeth and a bead, bound with dark twine
8. ZUKK'ASH CARAPACE: one curved plate of sandy-brown insect shell with ridged edges
9. MELTWATER CORE: a fist-sized orb of clear pale-blue water ice, droplets falling off it

Row 2:
10. DARK IRON RIVET: one fat dull-black iron rivet with a hammered head, a fleck of red heat inside
11. ROTSPORE POD: one soft grey-green fungal pod with a small puff of grey spores rising
12. HATECREST CORAL SHARD: one jagged branch of deep red coral, sharp at the tip
13. HYDRA BILE: a lumpy glob of thick acid-green bile, glistening, a drop falling off it
14. THUNDERHAWK QUILL: one long blue-grey feather with tiny white sparks along the edge
15. WALKER'S HEARTWOOD: a heavy chunk of dark wood showing many tight growth rings on its cut face
16. ASCENDANCY GEAR-SPRING: one tight coil of brass spring with a small gilded gear on one end
17. CRYSTALBACK SHARD: one tall jagged spike of translucent blue crystal with a rough rocky base
18. CLOUD-JELLY MEMBRANE: a floating sheet of clear, faintly pink-white jelly skin, folded loosely

Row 3:
19. CAULDRON SLAG-GLASS: a lump of shiny black volcanic glass with a glowing orange core
20. BLACK WHELP EMBER-SCALE: one black dragon scale with a bright orange glowing rim
21. KURGAN GRAVE-GOLD: a thin dented gold plaque stamped with a running horse, crusted with earth
22. AETHER-CELL: a small glass cylinder with brass caps at both ends, violet light swirling inside
23. SCARLET INSIGNIA: one red cloth badge stitched with a gold flame, frayed and bloodstained at one edge
24. PUTRID ICHOR: a sagging glob of black-green ooze with a sick green glow and bubbles
25. LEGASH FEL-BLOOD: a thick puddle-shaped glob of bright fel-green blood, fizzing
26. LEYLINE ESSENCE: a coiled ribbon of bright arcane purple-blue light, like a small curled snake
27. COURT PEARL-COMB: one curved naga hair-comb of pale shell, set with a row of small pearls

Row 4:
28. AZURE DRAGONSCALE: one icy blue dragon scale with frost crystals on its edge
29. GLOWSAC VENOM: one pale translucent venom sac glowing soft green from inside
30. SPECTRAL INK: a floating drip of thin black ink trailing ghostly blue-white wisps
31. WINTERFALL SPIRIT BEAD: one large carved bone bead with a bear paw cut into it, on a leather thong
32. FROST GIANT'S RIME: a thick crust of jagged blue-white ice, like a broken plate
33. SCORCHGLASS SCALE: one dragon scale half turned to clear amber glass, heat shimmer above it
34. FADING STARGLASS: a sliver of crystal glowing white at one end and going dark grey at the other
35. HOOKWRIGHT SEAMWIRE: a coil of rusty black wire with a small curved hook on the end
36. BRAMBLE-BARB: one long hooked dark-brown thorn, dagger-sized, with a bit of bark at the base
```

## VT4: vendor trash, level 50+ (9 x 4)

| # | Family | Name | Notes |
|---|---|---|---|
| 1-6 | beast | Thunderhoof Horn, Matriarch's Mane-Lock, Gleaming Talon, Mammoth Ivory Chip, Yeti Paw-Pad, Chimaera Horn-Tip | |
| 7-13 | junk (humanoid) | Ascendancy Brass Medal, Shattered Spyglass, Stopped Pocketwatch, Cracked Crystal Monocle, Silver Snuff Box, Officer's Dispatch Case, Jewelled Hilt | |
| 14-18 | undead | Plague-Sealed Urn, Cracked Soul Lantern, Bone Reliquary, Frostbitten Wedding Band, Grave-Silver Candlestick | |
| 19-23 | elemental | Storm-Locked Prism, Molten Glass Bead, Frozen Lightning, Living Stone Eye, Ashen Crystal Spire | no per-element copies |
| 24-27 | demon | Broken Binding Shackle, Eredar Rune-Plate, Doomguard Claw, Felglass Vial | |
| 28-30 | insect | Iridescent Wing-Case, Hive Queen's Mandible, Petrified Larva | |
| 31-33 | aquatic | Kraken Beak, Pearl-Studded Conch, Abyssal Sea Glass | |
| 34-36 | plant | Elder Bloom, Petrified Heartseed, Weeping Bark Resin | |

```
Generate ONE sprite sheet image, 1536x1024, a 9 columns x 4 rows grid = 36 separate game icons (each cell about 170x256). Flat pure #FF00FF magenta background everywhere. Each icon is ONE single object, centred in its own cell with a WIDE empty margin on every side: nothing touches a neighbour or the image edge. Painterly semi-realistic WoW Classic inventory-icon style for high-level vendor loot: strong readable silhouette, soft dark outline, chunky simple shapes, soft lighting from the top-left, a slight 3/4 view. These are valuable leftovers from dangerous late-game monsters and enemies: rich materials, fine but worn or broken, clearly worth gold to a merchant. No hands, no text, no labels, no grid lines, no frames, no borders. No magenta or pink inside any icon. Row by row, left to right:

Row 1:
1. THUNDERHOOF HORN: one huge curved grey-white horn with blue-black bands, sawn flat at the base
2. MATRIARCH'S MANE-LOCK: a thick braided hank of tawny mane bound with a gold ring
3. GLEAMING TALON: one great curved black talon with a polished gold sheen along its edge
4. MAMMOTH IVORY CHIP: a heavy curved slab of creamy ivory, cracked along the grain
5. YETI PAW-PAD: one big padded white-furred paw with dark leathery pads and blunt claws
6. CHIMAERA HORN-TIP: a twisting blue-grey horn tip with a faint frost glow at the point
7. ASCENDANCY BRASS MEDAL: a round polished brass medal with a winged sun, on a torn blue ribbon
8. SHATTERED SPYGLASS: a long brass spyglass with its end lens cracked and a dent in the barrel
9. STOPPED POCKETWATCH: an open gilded pocketwatch, face cracked, chain dangling

Row 2:
10. CRACKED CRYSTAL MONOCLE: a gold-rimmed monocle with a violet crystal lens split down the middle
11. SILVER SNUFF BOX: a small engraved silver box with its lid slightly open
12. OFFICER'S DISPATCH CASE: a short tooled-leather scroll tube with a broken wax seal
13. JEWELLED HILT: a sword hilt with a red jewel in the pommel, the blade snapped off just above the guard
14. PLAGUE-SEALED URN: a small squat clay urn sealed with green wax, sickly green fumes leaking
15. CRACKED SOUL LANTERN: a small iron lantern with cracked green glass, a pale ghostly flame inside
16. BONE RELIQUARY: a little box made of carved bone with a tiny silver lock
17. FROSTBITTEN WEDDING BAND: a gold ring crusted in white frost, a pale blue gem in it
18. GRAVE-SILVER CANDLESTICK: a tarnished silver candlestick with a stub of black candle, cobweb on it

Row 3:
19. STORM-LOCKED PRISM: a clear six-sided crystal prism with a tiny lightning storm trapped inside
20. MOLTEN GLASS BEAD: one big round bead of orange glass, still glowing hot inside
21. FROZEN LIGHTNING: a jagged bolt of lightning frozen solid as pale blue-white crystal
22. LIVING STONE EYE: a round grey stone with a glowing amber iris carved in it, looking up
23. ASHEN CRYSTAL SPIRE: a small cluster of grey crystal spires with ember-orange tips
24. BROKEN BINDING SHACKLE: an open black-iron manacle covered in green fel runes, its chain snapped
25. EREDAR RUNE-PLATE: a small curved plate of purple-black metal etched with glowing fel-green runes
26. DOOMGUARD CLAW: one huge hooked demon claw, dark red, with a fel-green glint at the tip
27. FELGLASS VIAL: a slim twisted glass vial of swirling bright fel-green liquid, stoppered with bone

Row 4:
28. IRIDESCENT WING-CASE: one curved beetle wing-case shimmering green, gold and purple
29. HIVE QUEEN'S MANDIBLE: one huge curved amber-brown insect mandible with serrated inner edge
30. PETRIFIED LARVA: a curled grub turned to grey-gold stone, like a fossil
31. KRAKEN BEAK: a large hooked black beak, glossy, with a ragged edge where it was cut out
32. PEARL-STUDDED CONCH: a big spiral conch shell with pearls grown into its lip
33. ABYSSAL SEA GLASS: a smooth lump of deep blue-green sea glass glowing faintly from inside
34. ELDER BLOOM: one huge dried flower with pale gold petals, its stem bound with twine
35. PETRIFIED HEARTSEED: a large seed turned to polished green-brown stone with a faint inner glow
36. WEEPING BARK RESIN: a heavy teardrop of clear red-amber resin with a bit of bark caught inside
```
