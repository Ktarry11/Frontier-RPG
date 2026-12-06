> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The Coffer Ring: art prompts (CS20 and CB4)

Kyle, 28 Nov 2026, on the island off the Lenswold: "Ascendancy depot", "Lighthouse post", all four enemy kinds, "Ring /
atoll". Same sheet limits as `caelora_start_art_prompts.md`: **never more than 36 creatures in a sheet; combat
backgrounds eight a sheet.** Both sheets here are full.

What it covers, and why:

- **CS20, 24 creatures.** Everything on the Coffer Ring that wears borrowed art today
  (`tools/build_coffer_ring_content.py`): the sky beasts of the Wrack Shore and the landing, the walking chewed rock,
  the depot's lifters, the loose artifacts in the Bonded Stores and the Vaults, the Underhang's two new kinds, the four
  rares and the two cave bosses. Every one is written against the id below, so it takes its art the moment it's sliced.
- **CB4, eight combat backgrounds** for the ring and its two caves. Today they borrow the Reaches' and the Cistern's.

**What we don't draw again:** the Gnawers (CS13's family look, which the Rim's Mouth and the Rim-Eater follow), the
Ascendancy's legionaries, inquisitors, binders, sentinels, wardens and officers (already drawn), the loose lens and the
page golem (CS10 and CS18).

**References to attach (at most three):** `assets/creatures/cs_storm_roc.png`, `assets/creatures/cs_gnawer_climber.png`
and `assets/creatures/ae_legionary.png`.

Slicing: creatures with `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs20 --stage`,
backgrounds into `assets/backgrounds/caelora/` under the names listed, in the order listed. After slicing creatures,
rerun `tools/build_coffer_ring_content.py` so the sprite rules pick up the new art.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS20 | 24 creatures: the Coffer Ring and its caves | 2048x1365 | 6 x 4 (341) | magenta |
| CB4 | 8 combat backgrounds: the Coffer Ring | 2816x768 | 4 x 2 (704x384) | none |

---------------------------------------------------------------------
## SHEET CS20: 24 CREATURES, THE COFFER RING (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1365, a 6 columns x 4 rows grid = 24 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: THE COFFER RING, on CAELORA, the AETHERIANS' floating continent above the clouds: a storm-swept atoll of white rock round a lagoon of open sky, with a lighthouse on its north point and an imperial depot in the south where the Ascendancy stores everything it has taken from the old academies. Storm greys, white rock, heather, sea-green and gold, and the Ascendancy's white and gold with a sunburst. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

THE GNAWERS (numbers 20 and 23) share one family look: pale grey-violet chitin like old bone, no eyes at all, a round mouth ringed with rows of crystal-grinding teeth glowing faint blue, segmented bodies, hooked legs for clinging, blue crystal dust caked in the joints.

Creatures, row by row, left to right:
Row 1, THE SKY BEASTS: 1 a STORMCREST GULL, a big grey-and-white sea gull with a crest of storm-blue feathers and a hooked beak, diving. 2 a CLOUDSKATE, a flat gliding ray-like creature with pale translucent wings and a long stinging tail. 3 a BRIDGE-WIND SPRITE, a small swirling figure of wind and cloud with a mischievous face, wisps trailing. 4 a WRACK ROC, a huge storm-grey bird of prey with ragged wings and talons, rain streaming off it. 5 a WRACK HARPY, a wild storm harpy with grey-green feathers, sharp talons and a shrieking open mouth. 6 a SQUALL WRAITH, a shape of freezing rain and dark cloud with icy eyes, sleet whirling round it.
Row 2, THE RING AND THE DEPOT: 7 a NESTING THUNDERBEAK, a young roc with crackling blue static in its feathers and a heavy beak. 8 a CHEWED ROCK ELEMENTAL, a hulking figure of white rock riddled with small round tunnels, blue dust leaking from the holes. 9 a CARGO LIFTER CONSTRUCT, a squat white-and-gold Ascendancy loading construct with two long lifting arms and a sunburst on its chest. 10 a WOKEN INSTRUMENT, a floating brass-and-crystal measuring instrument in rings, a beam of light firing from its lens. 11 a WANDERING ORRERY, a walking brass orrery on spindly legs, planets swinging on its arms. 12 a CRATED SPECIMEN, a hunched beast of muscle and crystal bursting out of a splintered packing crate stamped with a sunburst.
Row 3, THE STORES AND THE UNDERHANG: 13 an ANIMATED LEDGER, a walking figure built of bound ledgers and loose pages, an ink-stamp for a fist. 14 a DROP SHADE, a faint grey ghost of someone who fell from the island, stretched thin and pulled downward. 15 an UNDERHANG CRAWLER, a long flat crawler with pale chitin and clinging legs, hanging upside down from rock. 16 a STRONGROOM SENTINEL, a heavy silver vault construct with a lock-plate face and a great key-shaped weapon. 17 a TALLIED SPECIMEN, a misshapen beast with a torn paper tag on a wire through its ear, leaking fluid from a jar it broke out of. 18 a WOKEN LENS, a large floating lens in a brass ring, its beam pointing straight down.
Row 4, RARES AND BOSSES: 19 THE SQUALLMOTHER, a colossal storm roc with lightning in her wings and a crown of storm-blue feathers. 20 THE RIM'S MOUTH, a huge Gnawer hanging half over a cliff edge, its round grinding mouth wide open, crystal dust pouring out. 21 TALLYMASTER BENEDEK PENHALLOW, a plump Aetherian Ascendancy official in white-and-gold robes with a ledger chained to his wrist and a great brass stamp in his hand. 22 ITEM FOUR HUNDRED AND SIX, a strange floating crystal-and-brass artifact half out of its packing crate, packing straw stuck to it, a burning lens-eye at its centre. 23 THE RIM-EATER, a colossal Gnawer, its body wide as a skiff, rows of crystal-grinding mouths, rock crumbling round its hooked legs. 24 DEPOT-MARSHAL HADRIA VENCE, a stern Aetherian woman in ornate white-and-gold Ascendancy armour with a sunburst cloak, a long sword in one hand and a glowing seal held up in the other.
```

Slices (creature ids, `caelora_cs20`): `cs_stormcrest_gull`, `cs_cloudskate`, `cs_bridge_wind_sprite`, `cs_wrack_roc`,
`cs_wrack_harpy`, `cs_squall_wraith`; `cs_nesting_thunderbeak`, `cs_chewed_rock_elemental`, `cs_cargo_lifter`,
`cs_woken_instrument`, `cs_wandering_orrery`, `cs_crated_specimen`; `cs_animated_ledger`, `cs_drop_shade`,
`cs_underhang_crawler`, `cs_strongroom_sentinel`, `cs_tallied_specimen`, `cs_woken_lens`; `cs_rare_squallmother`,
`cs_rare_rims_mouth`, `cs_rare_tallymaster`, `cs_rare_item_406`, `cs_boss_rim_eater`, `cs_boss_hadria_vence`.

---------------------------------------------------------------------
### SHEET CB4: THE COFFER RING AND ITS CAVES (paste this whole block)

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: THE COFFER RING, on CAELORA, the Aetherians' floating continent above the clouds: a storm-swept atoll of white rock and heather round a lagoon of open sky, a tall lighthouse on its north point, and an imperial depot of white and gold in the south.

Backdrops, row by row, left to right:
Row 1: 1 A RING OF WHITE ROCK IN THE SKY: storm-flattened heather and grass, the curve of the atoll sweeping away on either side round a vast hole of open sky and cloud, a tall lighthouse far off on the point, wind-bent pines. 2 A STORM-TORN SHORE: wet black-and-white rock, tall stone stacks with ragged roc nests, rain sheeting sideways, a wrecked skiff on the rocks, lightning in dark cloud. 3 A CHEWED RIM: the island's edge eaten into round holes and tunnels, blue crystal dust over the ground, a crumbling lip over open sky below, sickly trees. 4 AN IMPERIAL SUPPLY DEPOT: white-and-gold cranes and chain hoists, stacks of crates stamped with a gold sunburst, a long pier out over the clouds, banners, a barracks behind.
Row 2: 5 STORE-HOUSES ON A WINDY ISLAND: heavy stone storehouses with barred doors, burst packing crates and straw, a broken brass instrument on the ground, a strange glow from one doorway. 6 A NARROW CAUSEWAY INTO THE CLOUD: a long stone spit with lantern pillars running off into bright cloud, an old milestone, a city's spires very faint and far away on the horizon. 7 A HOLLOW UNDER AN ISLAND: ledges of rock clinging round a great chewed hole with open sky and cloud far below, hanging roots, blue crystal glinting in the walls. 8 AN IMPERIAL BONDED VAULT: a long stone storage aisle with bays of tagged crates and covered instruments, white-and-gold banners, a great round vault door glowing at the far end.
```

Slices (`assets/backgrounds/caelora/`): `cb_coffer_ring`, `cb_wrack_shore`, `cb_gnawed_rim`, `cb_tithe_yards`;
`cb_bonded_stores`, `cb_sunward_causeway`, `cb_underhang`, `cb_bonded_vaults`.

Wiring after slicing (`world/combat_backgrounds.py`): the Coffer Ring and its two caves swap from their borrowed
backdrops to these; the Wrack Shore, the Gnawed Rim, the Tithe Yards, the Bonded Stores and the Sunward Causeway go in
as subzone backdrops.
