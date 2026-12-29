# Class weapon icons: four sheets, one picture for every form

Kyle, 29 Dec 2026: "Once all items are built I'll get icon art for each weapon." There are 32 class weapons and 107 forms, and until these come in each form wears a tinted icon that the game already had.

**How they go in:** send the sheets. They're cut in the order below into `assets/icons/gear/gear_epic_clw_<class>_<form>.png`, each one's looked at by eye, and `tools/build_class_weapons.py` points the forms at them.

**Attach these to every sheet:** `gear_epic_staff_2.png`, `gear_epic_mace_2h_2.png`, `gear_epic_sword_2h_1.png`.

## Set 1 of 4

```
Generate ONE sprite sheet image, landscape, a strict 7 columns x 4 rows grid = 28 equal square cells. Flat pure #FF00FF magenta background everywhere. Each icon is ONE single weapon, centered in its own cell and filling about 80% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Every weapon lies on the same diagonal, its head or blade tip at the UPPER RIGHT and its grip at the LOWER LEFT. For staves, polearms and other long weapons draw a CLOSE-UP of the top half only, so that the head is big and detailed, with the shaft cut off cleanly at the lower left. Painterly semi-realistic WoW Classic inventory-icon style matching the attached reference icons exactly: these are LEGENDARY-LOOKING EPIC class weapons, each one hand-made with its own history, rich materials, ornate metalwork, a glow of its own element, a strong silhouette that reads at 40 pixels, a soft dark outline and lighting from the top left. Weapons that share a name are the same weapon in different forms: they share its materials and its one signature detail, but every one of them has a clearly DIFFERENT shape and color of glow. Serious fantasy, nothing cartoony. No hands, no people, no bodies. No text, no readable letters, no numbers, no labels, no grid lines, no frames, no borders, no scenery. No magenta or hot pink inside any icon (use deep violet-blue where purple is asked for). Row by row, left to right:

Row 1:
1. SOLENNE, STAFF OF FIRST LIGHT: a white ashwood staff with a gold lantern-shaped head, warm sunrise light shining out through its panes
2. SOLENNE, THE UNBROKEN VOW: the same white staff bound with silver bands like joined rings, a steady pale gold halo around a closed silver head
3. NOCTURNE, HERALD OF THE LONG DARK: the same staff gone black, its lantern broken open, black smoke and one cold violet-blue eye of light inside
4. KARGHUL, THE WORLDSPLITTER: a huge two-handed axe, one massive crescent blade of dark iron with a glowing orange crack running through it, fur and red leather on the haft
5. KARGHUL, THE IRONWALL: a short one-handed axe of the same dark iron, its blade broad and square like a small shield, riveted steel bands folded into the edge
6. KARGHUL, THE RED STORM: a lean one-handed axe of the same dark iron with a hooked, swept-back blade, red wind streaming off the edge
7. FENRATH, HOWL OF THE PACK: a bow of pale wolf bone, a howling wolf's head carved at the upper tip, gray fur wrapped at the grip, a soft amber glow

Row 2:
8. FENRATH, THE SKYPIERCER: the same bone bow, taller and slimmer, with silver crescent-moon tips and a string of white moonlight
9. FENRATH, THE STALKING THORN: the same bone bow overgrown with living green thorn vines, a fresh shoot curling from the tip
10. RAUGRIM, THE STORMBREAKER: a gigantic two-handed mace, a square block of storm-gray stone bound in copper, carved with spirals, big forks of white-blue lightning leaping off it
11. RAUGRIM, THE MOUNTAIN'S OATH: a one-handed mace with a blunt head shaped like a small craggy mountain peak in the same gray stone and copper, moss and a warm brown glow in the cracks
12. RAUGRIM, DUGOR'S FURY: a one-handed mace with a caged ball of furious lightning for a head between copper prongs, a dozen small lightning bolts firing off it at once in every direction
13. RAUGRIM, THE DEEP TIDE: a one-handed mace of the same gray stone and copper, its head a smooth river stone wrapped in a curling ribbon of clear blue-green water
14. AETHRYS, THE UNWRITTEN STAR: a slender silver staff with an open book of silver pages for a head, a single violet-blue star floating above the blank page

Row 3:
15. AETHRYS, THE LAST EMBER: the same silver staff with its book burning, pages curling to ember and gold flame, one bright coal at the heart
16. AETHRYS, THE ENDLESS WINTER: the same silver staff with its book frozen in jagged clear ice, snowflakes drifting from the pages
17. HRIMVEIL, THE MERCIFUL FROST: a gentle staff of pale blue glass-ice and white wood, a drooping snowdrop flower of ice at the head, soft healing frost-light in it
18. VERDANOR, THE ELDER BEAR: a thick staff of living oak with a roaring bear's head carved from the root at the top, real bark, moss and two amber eyes
19. VERDANOR, THE MOONLIT FANG: a sleek staff of dark living wood that ends in a snarling panther's head with long white fangs, pale moonlight along its edge
20. VERDANOR, THE FALLING STAR: a living wood staff with a crown of silver leaves, one single leaf lit up bright, a small falling star caught in the branches
21. VERDANOR, THE FIRST BLOOM: a living wood staff whose head is a young tree in full white and green blossom, warm green light, petals drifting off

Row 4:
22. VALDORIEN, MERCY'S LIGHT: a one-handed silver and gold mace with a rounded head like an opening lily, soft golden light held inside
23. VALDORIEN, THE SUNLIT BASTION: a one-handed silver and gold mace with a head shaped like a small square tower with battlements, sunlight in its windows
24. VALDORIEN, THE FINAL JUDGMENT: a massive two-handed silver and gold hammer with a pair of small balanced scales worked into its face, blazing white-gold light on the striking side
25. NYXATHIL, THE SILENT KISS: a needle-thin black dagger with a single drop of green poison at its point, a pair of closed silver lips worked into the guard
26. NYXATHIL, THE WIDOW'S EDGE: a slim black one-handed sword, three different gold wedding rings threaded onto the hilt, a fine red edge
27. NYXATHIL, THE VANISHING HOUR: a black dagger with a small stopped clock face set in the guard, half of the blade fading away into smoke
28. leave this cell empty, plain magenta
```

## Set 2 of 4

```
Generate ONE sprite sheet image, landscape, a strict 7 columns x 4 rows grid = 28 equal square cells. Flat pure #FF00FF magenta background everywhere. Each icon is ONE single weapon, centered in its own cell and filling about 80% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Every weapon lies on the same diagonal, its head or blade tip at the UPPER RIGHT and its grip at the LOWER LEFT. For staves, polearms and other long weapons draw a CLOSE-UP of the top half only, so that the head is big and detailed, with the shaft cut off cleanly at the lower left. Painterly semi-realistic WoW Classic inventory-icon style matching the attached reference icons exactly: these are LEGENDARY-LOOKING EPIC class weapons, each one hand-made with its own history, rich materials, ornate metalwork, a glow of its own element, a strong silhouette that reads at 40 pixels, a soft dark outline and lighting from the top left. Weapons that share a name are the same weapon in different forms: they share its materials and its one signature detail, but every one of them has a clearly DIFFERENT shape and color of glow. Serious fantasy, nothing cartoony. No hands, no people, no bodies. No text, no readable letters, no numbers, no labels, no grid lines, no frames, no borders, no scenery. No magenta or hot pink inside any icon (use deep violet-blue where purple is asked for). Row by row, left to right:

Row 1:
1. ZHUL'GORATH, THE WITHERING WORD: a demon-horn staff with a gagged screaming demon skull at the head, thin sickly green script-like wisps leaking from its jaw
2. ZHUL'GORATH, THE CHAINED THRONE: a demon-horn staff with a tiny iron throne for a head, wrapped in heavy chains, two red eyes burning in the seat
3. ZHUL'GORATH, THE BURNING SKY: a demon-horn staff with a round barred window for a head, a red and orange burning sunset blazing out through it
4. HROTHMAW, THE ANCESTORS' HOWL: a brutal two-handed axe of old iron and mammoth bone, many small carved faces along the blade with pale blue ghost-breath pouring out of their mouths
5. HROTHMAW, THE BLOODWAKE: a one-handed bearded boat-builder's axe, worn oak haft wrapped in rope, a dark red wet sheen running back from the edge like a ship's wake
6. HROTHMAW, THE WINTER HAWK: a light throwing axe whose blade is shaped like the spread wing of a hawk, white feathers tied at the grip, a trail of frost
7. MORTHANIEL, THE GRAVE CHOIR: a tall black iron and bone staff with a ring of small singing skulls at the head, cold green light in their open mouths

Row 2:
8. MORTHANIEL, THE QUIET SCYTHE: a black iron and bone staff that ends in a thin dark scythe blade, dull and beautiful, with a faint gray mist falling from it
9. MORTHANIEL, THE FIRST FROST: a black iron and bone staff with an arched window-frame head covered in delicate white frost ferns, pale blue light behind them
10. AEONVAR, THE ARTIFICER'S HOUR: a bronze staff with a head of open interlocking clockwork gears, one tooth on the biggest gear glowing gold
11. AEONVAR, THE SECOND ENDING: a bronze staff with an hourglass head whose glass is cracked, dark sand running UPWARD, a second ghostly copy of the hourglass beside it
12. AEONVAR, THE BORROWED DAWN: a one-handed bronze mace with a head like a round pocket sundial, a small golden sunrise caught between its rings
13. SANGUITHAR, THE MOON'S DEBT: a one-handed sword of dark silver with a blood-red channel down the blade, a full silver moon set in the guard, wolf-claw notches along the edge
14. SANGUITHAR, THE HOUSE THAT STANDS: a broad one-handed sword of dark silver with seven small red garnets in a row down the blade and a guard shaped like a noble house's iron gate

Row 3:
15. SANGUITHAR, THE OPEN VEIN: a slim curved one-handed sword of dark silver, a bright ribbon of blood flowing off the blade like silk
16. SANGUITHAR, THE GIVEN CUP: a one-handed dark silver mace whose head is an ornate goblet, warm red light brimming over the lip
17. XUL'AROTH, THE RUINOUS WHISPER: a one-handed mace with a big black spiral seashell for a head, faint green whispers of mist curling from its mouth
18. XUL'AROTH, THE UNLIT WALL: a one-handed mace with a square block of perfectly black stone for a head that swallows the light around it, thin gray iron bands
19. XUL'AROTH, THE ANSWERED PRAYER: a huge two-handed mace, a clenched giant fist of black shell and coral with one deep violet-blue eye opening in the back of it
20. XUL'AROTH, THE KINDER DARK: a one-handed mace with a black shell head cracked open to show a soft night sky and a few small stars inside
21. AZKARATH, THE OPEN FURNACE: a demonic fist weapon, an armored gauntlet-claw of black horn with a little open furnace door in the back of it, orange fire inside, EMPTY, no hand

Row 4:
22. AZKARATH, THE SECOND HEARTBEAT: a demonic fist weapon with three long curved black horn claws and a glowing red demon heart set in the back plate, EMPTY, no hand
23. AZKARATH, THE CROWNED BRUTE: an enormous two-handed sword, a jagged slab of black horn and iron with a broken iron crown for a guard, fel-green heat along the edge
24. BASTIVAR, THE SAND AND THE ROAR: a two-handed bronze arena mace with a roaring lion's head, sand spilling off it, red leather wrapped grip
25. BASTIVAR, THE RAISED STANDARD: a two-handed bronze mace with a long blue and gold war banner tied below its head and streaming out behind it
26. BASTIVAR, THE ELEVENTH SHIELD: a one-handed bronze mace whose head is made of small round shields overlapped in a ring, a calm blue-white glow
27. leave this cell empty, plain magenta
28. leave this cell empty, plain magenta
```

## Set 3 of 4

```
Generate ONE sprite sheet image, landscape, a strict 7 columns x 4 rows grid = 28 equal square cells. Flat pure #FF00FF magenta background everywhere. Each icon is ONE single weapon, centered in its own cell and filling about 80% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Every weapon lies on the same diagonal, its head or blade tip at the UPPER RIGHT and its grip at the LOWER LEFT. For staves, polearms and other long weapons draw a CLOSE-UP of the top half only, so that the head is big and detailed, with the shaft cut off cleanly at the lower left. Painterly semi-realistic WoW Classic inventory-icon style matching the attached reference icons exactly: these are LEGENDARY-LOOKING EPIC class weapons, each one hand-made with its own history, rich materials, ornate metalwork, a glow of its own element, a strong silhouette that reads at 40 pixels, a soft dark outline and lighting from the top left. Weapons that share a name are the same weapon in different forms: they share its materials and its one signature detail, but every one of them has a clearly DIFFERENT shape and color of glow. Serious fantasy, nothing cartoony. No hands, no people, no bodies. No text, no readable letters, no numbers, no labels, no grid lines, no frames, no borders, no scenery. No magenta or hot pink inside any icon (use deep violet-blue where purple is asked for). Row by row, left to right:

Row 1:
1. XORGRATH, THE KING'S CHARGE: a long two-handed sword of black iron with a rearing demon horse worked into the guard, a dark red horsehair tassel, blade straight as a lance
2. XORGRATH, THE DEATHFIRE BRAND: a two-handed sword of black iron with a wavy flamberge blade burning with green-white hellfire
3. XORGRATH, THE BLACK GATE: a broad one-handed sword of black iron, its blade shaped like a barred portcullis gate with a point, embers glowing between the bars
4. FERRUMAR, THE LAST WORD: a plain legion one-handed short sword of gray steel with a square brass guard, badly notched and beautifully mended, a cool white edge
5. FERRUMAR, THE LONG ROAD: a two-handed legion axe of gray steel and brass, a big bearded blade worn from felling trees, a coil of marching rope on the haft
6. FERRUMAR, THE WRECKING CREW: a one-handed gray steel and brass sledge with a small keg of black powder strapped behind the head, its fuse sparking
7. TERRAKHAN, THE FAULT LINE: a one-handed mace, a head of brown layered rock split down the middle by a jagged fault with molten amber light in it

Row 2:
8. TERRAKHAN, THE GREEN HILL: a one-handed mace whose head is a small round grassy hill, soft green turf with one white daisy growing on top
9. TERRAKHAN, THE OLD MOUNTAIN: a one-handed mace with a heavy gray granite head like an old stern mountain, snow on its peak, thick iron bands
10. TERRAKHAN, THE LONG STRIDE: a one-handed mace of rough red rock leaning forward as if it was running, dust and small stones streaming behind it
11. CINDRALETH, THE DRAGON'S BREATH: a charred driftwood staff with a small dragon made only of living flame coiled around the head, breathing fire forward
12. CINDRALETH, THE GREAT BURNING: a charred driftwood staff with an iron lighthouse brazier for a head, a tremendous tall orange and white blaze
13. CINDRALETH, THE KITCHEN FIRE: a one-handed driftwood mace with a round copper kettle-like head, a cozy golden flame glowing through its grille
14. SYLVARRIS, THE FAR SHOT: a very long elegant recurved bow of honey-colored yew, green leather grip, a round glass sight set in brass, a taut silver string

Row 3:
15. SYLVARRIS, THE LONG RIDE: a short, strongly curved horse-bow of honey-colored yew with galloping-horse tips, a small brass post horn hanging from the grip
16. SYLVARRIS, THE SHORT WAY HOME: a slim letter-opener dagger with a honey-colored yew hilt, a galloping horse on the guard and a broken red wax seal hanging on a cord
17. VAEL'THUR, THE CLOSED DOOR: a two-handed black mace, its heavy head a small iron-bound black door shut tight with a thin line of pale light under it
18. VAEL'THUR, THE HARVEST MOON: a one-handed black mace with a short curved sickle blade on one side and a big low orange harvest moon set in the middle
19. VAEL'THUR, THE QUIET HOUR: a long two-handed black mace with a silent black iron bell for a head, wisps of pale blue soul-light rising off it
20. ELDRUNIR, THE FIRST LINE: a gray runestone staff with one single deep bright blue line cut down the front of its head, stone chips floating around it
21. ELDRUNIR, THE WHOLE ALPHABET: a gray runestone staff ringed by a circle of small floating rune-carved stones, all glowing gold-blue, abstract marks only

Row 4:
22. ELDRUNIR, THE TORN PAGE: a one-handed sword with a gray stone hilt and a blade like a long torn strip of glowing blue parchment, its edge ragged
23. LUNARETH, THE FULL MOON: a one-handed silver mace whose head is a big round full moon like a small shield, soft white light
24. LUNARETH, THE NEW MOON: a one-handed silver mace whose head is a dark new moon, a perfect black disc with a thin bright silver rim
25. LUNARETH, THE FALLING SKY: a silver staff with a two-sided round mirror for a head, small stars falling out of it with bright tails
26. LUNARETH, THE CRESCENT: a great two-handed silver mace whose head is a sharp crescent moon with an axe-keen inner edge, cold blue light
27. leave this cell empty, plain magenta
28. leave this cell empty, plain magenta
```

## Set 4 of 4

```
Generate ONE sprite sheet image, landscape, a strict 7 columns x 4 rows grid = 28 equal square cells. Flat pure #FF00FF magenta background everywhere. Each icon is ONE single weapon, centered in its own cell and filling about 80% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Every weapon lies on the same diagonal, its head or blade tip at the UPPER RIGHT and its grip at the LOWER LEFT. For staves, polearms and other long weapons draw a CLOSE-UP of the top half only, so that the head is big and detailed, with the shaft cut off cleanly at the lower left. Painterly semi-realistic WoW Classic inventory-icon style matching the attached reference icons exactly: these are LEGENDARY-LOOKING EPIC class weapons, each one hand-made with its own history, rich materials, ornate metalwork, a glow of its own element, a strong silhouette that reads at 40 pixels, a soft dark outline and lighting from the top left. Weapons that share a name are the same weapon in different forms: they share its materials and its one signature detail, but every one of them has a clearly DIFFERENT shape and color of glow. Serious fantasy, nothing cartoony. No hands, no people, no bodies. No text, no readable letters, no numbers, no labels, no grid lines, no frames, no borders, no scenery. No magenta or hot pink inside any icon (use deep violet-blue where purple is asked for). Row by row, left to right:

Row 1:
1. VOLTHARION, THE EYE OF IT: a ship's-mast wood staff with a spinning gray ring of cloud for a head and a perfectly calm clear eye in the middle, a small cat's bell tied below
2. VOLTHARION, THE WHITE FORK: a ship's-mast wood staff with a two-pronged brass lightning rod for a head, a thick white fork of lightning between the prongs, a small cat's bell tied below
3. VOLTHARION, A WEEK OF BAD WEATHER: a ship's-mast wood staff with a heavy dark rain cloud sitting on its head, rain and hail pouring from it, a small cat's bell tied below
4. SOLMIRATH, WARM HANDS: a one-handed sunmetal gold mace with a smooth, rounded, glowing head like a warm coal cupped in gold petals
5. SOLMIRATH, THE NOONDAY WORD: a one-handed sunmetal gold mace with a blazing round noon sun for a head, short straight rays all around it, fierce white center
6. SOLMIRATH, DAYBREAK: a one-handed sunmetal gold mace with a half-risen sun over a dark blue horizon-shaped guard, warm peach and gold light
7. SOLMIRATH, THE SUNLANCE: a one-handed sunmetal gold mace with a long spear-like ray of light bursting forward from its head, small gold wings at the neck

Row 2:
8. AUREMOND, THE KEPT WORD: a noble two-handed sword with a bright flexible steel blade and a plain worn guard with one notch in it, a faint gold light, a white ribbon tied on the grip
9. AUREMOND, THE BARE BLADE: a long, thin, very bright two-handed sword with a torn scabbard strap still hanging from the guard, golden speed-streaks along the edge
10. AUREMOND, THE GROUND HE STOOD ON: a one-handed sword with a wide steel blade and a hilt of white marble, a square of old bridge stone for its pommel, steady gold light
11. THAL'MARIS, THE TRENCH: a driftwood and coral weaving staff with a black spiral of deep water for a head, one small lantern-fish light glowing in the dark
12. THAL'MARIS, THE GREAT WAVE: a driftwood and coral weaving staff with a towering curling blue wave for a head, white foam breaking off its crest
13. THAL'MARIS, THE OLD LEVIATHAN: a long polearm of driftwood and whalebone with a broad blade shaped like a whale's tail, barnacles and an old anchor rope on it
14. THAL'MARIS, SLACK WATER: a one-handed mace of driftwood and coral with a big calm pearl of still clear water for a head

Row 3:
15. BRASSWYRM, THE BIGGEST BANG: a one-handed brass clockwork sword with a dragon-head guard and a big red push button on the hilt, sparks and steam from the vents
16. BRASSWYRM, THE SPARE HEART: a one-handed brass mace with a ticking clockwork heart behind glass for a head, tiny brass dragon wings on its sides, a warm glow
17. BRASSWYRM, THE LONG SPANNER: a long brass polearm that ends in a giant wrench shaped like a dragon's open jaws, little gears down the neck
18. VIPRAXIS, THE OLD THICK SKIN: a two-handed mace, a very old green and gold snake wound thickly around a silver rod with her heavy coils making the head, shed skin hanging off
19. VIPRAXIS, IN THE LONG GRASS: a two-handed mace, the same snake stretched along a silver rod, striking forward out of a tuft of long green grass, mouth open
20. VIPRAXIS, THE SINGLE FANG: a dagger whose blade is one long curved ivory fang dripping green venom, the same green and gold snake making the hilt
21. VIPRAXIS, THE TUESDAY DOSE: a one-handed mace, the same snake curled neatly around a silver rod and a small stoppered medicine bottle of glowing green antidote

Row 4:
22. JIN'THALA, WHO MADE THE SOUP: a one-handed carved peach-stone and dark wood rattle-mace with a tiny smiling carved mask, a little clay soup pot steaming with warm light at its head
23. JIN'THALA, WHO WENT AHEAD: a one-handed carved peach-stone and dark wood rattle-mace with the same tiny mask, a black shadow of the mace leaping off in front of it
24. JIN'THALA, WHO KEPT THE PINS: a one-handed carved peach-stone and dark wood rattle-mace with the same tiny mask, a small plain cloth doll tied to it stuck with long silver pins
25. HEXENBANE, THE BLACK VOW: a one-handed sword of blackened steel, a frost-cold blue edge, a pressed dried flower sealed under glass in the guard
26. HEXENBANE, THE QUIET WORD: a slim one-handed sword of blackened steel with a tiny folded crossbow built along the back of the blade, the same pressed flower in the guard
27. HEXENBANE, AND THE DOG: a big two-handed sword of blackened steel, a loyal hound's head for a pommel, a leather dog collar with a brass tag around the grip, a faint ghostly blue glow
28. HEXENBANE, THE RIGHT QUESTION: a one-handed sword of blackened steel with a curved hook like a question worked into the guard, candle-orange fire along the blade, the same pressed flower
```
