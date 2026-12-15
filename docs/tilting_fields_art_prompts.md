# The Tilting Fields: art prompt (TF1)

Kyle, 15 Dec 2026: "Yes, write the sheet". Every Tilting Fields creature, rare and cave boss stands in on borrowed art
today (`tools/build_tilting_fields_content.py`, the "meant art" column). This sheet draws them all in one go. The
moment the slices land, the content builder picks them up on its next run.

- **TF1, 30 creatures**: the flower farm's pests and the scarecrow the leaking crystal woke, the fair's escaped stock,
  the orchard on its slope, the crown's survey, the frozen flock, the salvage crews, the Seedvault's things grown in
  the dark, the six rares and the three cave bosses.
- **Not drawn again:** the Gnawers (CS13), the measuring and sluice constructs, the sawblade construct, the dust devil,
  the rime wisp and the yard vulture already have art that fits.

**References to attach (at most three):** `assets/creatures/cs_canopy_lynx.png`, `assets/creatures/ae_legionary.png`
and `assets/creatures/scarecrow_golem.png`.

Slicing: add `'tilting_fields_tf1'` to `creature_sprites.SHEETS` with the slice list at the bottom (not before: the
sprite QA refuses sheet entries nothing can select yet), then `PYTHONPATH=. python3
tools/asset_pipeline/slice_creature_sheet.py SHEET.png tilting_fields_tf1 --stage`, look at the contact sheet, run it
without `--stage`, and rerun `tools/build_tilting_fields_content.py`.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| TF1 | 30 creatures: the Tilting Fields and its three caves | 2048x1707 | 6 x 5 (341) | magenta |

---------------------------------------------------------------------
## SHEET TF1: 30 CREATURES, THE TILTING FIELDS (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art (any pig is golden-tan, any flower is red, yellow, orange or deep purple, never pink or magenta). Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: THE TILTING FIELDS on CAELORA, the Aetherians' floating continent above the clouds: the capital's farmland, grain islands and flower farms that have started to tip toward the cloud. Some islands are freezing as they sink; one has been stripped to a dust bowl. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths. The Ascendancy, their imperial army, wears white enamel and gold. Anchor crystal is pale glowing blue. Palette: wheat gold, tulip red and yellow, green pasture, lavender purple, frost blue, dust orange.

Creatures, row by row, left to right:
Row 1, THE GATEFIELD AND THE LONG FURROWS: 1 a BULB-ROBBING HARE, a plump golden sky-farm hare mid-bolt, its cheeks stuffed round with red tulip bulbs. 2 a GATEFIELD KESTREL, a rust-and-cream falcon hovering with wings spread wide and talons out. 3 a BOLTED SCARECROW, a farm scarecrow that has climbed down off its pole: a straw body in an old blue farm coat and a wide straw hat, a stitched burlap face, faint blue crystal light leaking from its seams and glowing blue crystal dust spilling out of its straw, lurching forward with a pitchfork for one arm. 4 a TULIP WASP, a big wasp whose body is striped red and yellow like tulip petals, weaving drunkenly with its sting out. 5 a FURROW BOAR, a fat boar with golden bristles full of chaff and grain, tusks lowered. 6 a GRAIN WEEVIL, a weevil beetle the size of a dog with a long curved snout and a golden-brown shell dusted white with flour.
Row 2, THE FAIR, THE LEANING ACRE AND THE SURVEY: 7 a FAIRGROUND GOAT, a white goat wearing a torn blue prize ribbon round its neck and half a chewed straw hat, rearing for a headbutt. 8 an ORCHARD MANTIS, a tall amber-and-green mantis with scything forearms, gold leaves growing along its back so it looks like a branch. 9 a PEARBORE BEETLE, a round shiny bronze beetle with drilling mandibles and a golden pear skewered on its horn. 10 a SLIPPED ROOT, a crawling mass of torn golden tree roots walking on root-legs, clods of earth still hanging off it, no face. 11 an ASCENDANCY SURVEY-ENGINEER, an Aetherian in the Ascendancy's white enamel and gold with a blue survey sash and brass measuring instruments on a belt, casting a spell through a long plumb-line rod. 12 a MILLRACE WISP, a spirit of churning mill water with a small turning water-wheel inside its body.
Row 3, THE MILLWATER ISLES, THE SINKING PASTURE, THE ANCHOR YARDS: 13 a LAVENDER DRONE, a fat purple-and-black bumble drone caked in lavender pollen, angry. 14 a RIME-MATTED RAM, a ram whose wool has frozen into hanging icicles, frosted curling horns, steaming breath. 15 a CLOUDWOOL RAM, a ram whose wool is a fluffy white cloud with little tufts drifting off it, golden horns, charging. 16 a YARD SAPPER, an Aetherian sapper in a heavy leather apron over Ascendancy white and gold, goggles, covered in orange dust, a heavy mattock in both hands and a lamp on his belt. 17 an ANCHOR CUTTER, an Aetherian cutter in a scorched leather apron and a visor mask of dark crystal, holding a crystal cutting torch that spits blue fire. 18 a SEEDGRUB, a fat pale translucent grub the size of a dog with seeds visible inside its body and rows of tiny legs.
Row 4, THE SEEDVAULT AND SLIP HOLLOW, AND THE FIRST RARES: 19 a SPROUTED SEEDLING, a ghostly white sprout creature grown in the dark, walking on pale root-legs, two pale leaves for arms, a split seed husk for a head. 20 a COLD-STORE WISP, a wisp of frozen pale-blue air with frost crystals and frost-rimed little seed packets swirling inside it. 21 an UPTURNED ROOT, a root creature hanging upside down from above on long tendrils, clawing downward. 22 OLD BULBNOSE, a rare: an enormous grizzled old hare with a grey muzzle and one torn ear, cheeks bulging with tulip bulbs, a red tulip tucked behind the good ear. 23 CHAMPION HOGSWORTH, a rare: a gigantic golden-tan prize pig as big as a cart, covered in blue prize ribbons and rosettes, a broken pen rail still hooked on one shoulder. 24 THE ORCHARD MOTHER, a rare: a huge amber mantis queen with golden pear blossom growing along her back and egg cases shaped like pears.
Row 5, THE LAST RARES AND THE CAVE BOSSES: 25 CHIEF SURVEYOR ILVO HASK, a rare: a senior Aetherian surveyor in a long blue-and-gold coat with a crystal monocle, a chained survey ledger at his hip, a staff topped with a floating plumb crystal. 26 THE RIMEFLEECE, a rare: a giant ram, leader of the lost flock, its wool a mountain of frost and snow, an icicle beard, huge ice-crusted horns. 27 THE WHIRLING TITHE, a rare: a towering dust devil of orange sand carrying farm wreckage in its spin, a fence post, a cart wheel, a scarecrow's hat. 28 THE PALE SHOOT, a cave boss: a colossal pale white plant monster grown in total darkness, a tangle of bleached shoots and roots with a huge split seed-pod for a head full of glowing pale seeds, drooping colourless leaves, no eyes. The biggest and most frightening plant on the sheet. 29 SAPPER-SERGEANT ROOK HALLAM, a cave boss: a big burly Aetherian sapper sergeant, a leather apron over Ascendancy plate, a sergeant's sash, a huge sapper's pick, a lamp strapped to his chest, chips of blue crystal stuck in his apron. 30 MASTER SAPPER VENNA CRALE, a cave boss: an Aetherian woman, a master sapper in the Admiralty's navy blue and gold with an anchor badge, goggles pushed up on her forehead, a harness of tools, swinging a great two-handed anchor-saw whose crystal teeth glow blue.
```

Slices (creature ids, `tilting_fields_tf1`): `tf_bulb_hare`, `tf_kestrel`, `tf_bolted_scarecrow`, `tf_tulip_wasp`,
`tf_furrow_boar`, `tf_grain_weevil`; `tf_fair_goat`, `tf_orchard_mantis`, `tf_pearbore_beetle`, `tf_slipped_root`,
`tf_survey_engineer`, `tf_millrace_wisp`; `tf_lavender_drone`, `tf_rime_ram`, `tf_cloudwool_ram`, `tf_yard_sapper`,
`tf_anchor_cutter`, `tf_seedgrub`; `tf_sprouted_seedling`, `tf_cold_store_wisp`, `tf_upturned_root`,
`tf_rare_bulbnose`, `tf_rare_hogsworth`, `tf_rare_orchard_mother`; `tf_rare_hask`, `tf_rare_rimefleece`,
`tf_rare_whirling_tithe`, `tf_boss_pale_shoot`, `tf_boss_rook_hallam`, `tf_boss_venna_crale`.
