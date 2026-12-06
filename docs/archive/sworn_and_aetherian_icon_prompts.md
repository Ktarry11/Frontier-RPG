> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The last Sworn skill icons and the Aetherian racials: one sheet (SA1)

Kyle, 29 Nov 2026: "What about sworn skills for each character? Is that done? Also we need Aetherian race skills since
they're new." Every recruit has a Sworn skill (`data/npcs/sworn_skills.json`, 125 of them; Asher is never touched), but
the twelve written after the 21 Nov icon sheets (`docs/archive/trait_and_sworn_icon_prompts.md`) still show a plain square. The
Aetherians became playable the same day with a racial kit (`data/races/racials.json`): Gravity Well and Lattice Focus
need icons like every other race's.

Attach two or three existing Sworn icons as the style reference (any `assets/icons/abilities/personal_sworn_*.png`).

| Sheet | What | Image | Grid (cell) |
|---|---|---|---|
| SA1 | 12 Sworn skill icons (gold ring) and 2 Aetherian racial icons (no ring) | 1344x384 | 7 x 2 (192) |

## SHEET SA1: 14 icons (paste this whole block)

```
Generate ONE image, 1344x384, a grid of 7 columns x 2 rows = 14 separate square game ability icons, each about 185x185, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, and no real or recognisable person's face; people are shown from behind, in silhouette, or by their hands. Icons 1 to 12 are Sworn skills: give each of those a thin glowing gold ring just inside its frame and a little more radiance. Icons 13 and 14 are racial abilities: the same style with NO gold ring.

Icons, row by row, left to right:
Row 1: 1 a gauntleted fist holding a heavy chain leash taut, a snarling demon of green and red fel fire straining at the other end; 2 a glowing slit of violet rift cut through the air like a door, a silhouette stepping out of it with a rune blade raised, the rift sealing at the edges; 3 a battered round shield taking a huge blow, sparks and a shockwave bursting off it, a diving goalkeeper's silhouette behind it; 4 a ring of flowering young trees springing up out of the ground in green-gold light, a falling figure caught in the glow at the centre; 5 a lone figure standing with arms spread under a huge full moon, a shimmering silver shield of moonlight around him, night mountains behind; 6 a giant war hammer smashing into the ground, broken slabs of stone rising up into a wall behind the crack; 7 an open hand extended palm up over dark soil, skeletal hands gently rising from the earth to meet it, soft purple light, not menacing.
Row 2: 8 a sweep of orange healing flame flowing over open hands, green healing sparks inside the fire; 9 a curl of warm steam rising from an old clay pot and taking the soft shape of a small old woman with a shawl, gentle green spirit light; 10 a small racing drone diving at full throttle with blurred props and motion streaks, sparks trailing, aimed straight at the viewer; 11 a roaring desert windstorm battering down from a dark sky, sand and lightning, the silhouette of a control tower in the gale; 12 purple whispering mist pouring out of an old radio microphone and spiralling outward, faint confused shadow shapes caught in it; 13 a crushing sphere of violet and blue gravity pressing rubble and dust flat into the ground, rippling distortion rings around it; 14 a clear faceted crystal lattice focusing a beam of bright arcane light into one brilliant point, small crystal growths on the hand holding it.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=7 --rows=2 --ids=personal_sworn_andres_the_leash,personal_sworn_florian_doors_left_shut,personal_sworn_hugo_the_save,personal_sworn_ines_the_grove,personal_sworn_lukas_stands_in_the_way,personal_sworn_marcelo_build_one_thing,personal_sworn_matthias_asked,personal_sworn_nadim_mends_with_fire,personal_sworn_pedro_dona_benedita,personal_sworn_rafael_good_enough,personal_sworn_samir_the_order,personal_sworn_valeria_who_she_listens_to,racial_aetherian_gravity_well,racial_aetherian_lattice_focus`

| # | Icon | Skill |
|---|---|---|
| 1 | `personal_sworn_andres_the_leash` | Andres: He Holds the Leash |
| 2 | `personal_sworn_florian_doors_left_shut` | Florian: Knows Which Doors to Leave Shut |
| 3 | `personal_sworn_hugo_the_save` | Hugo: The Save He Never Saw |
| 4 | `personal_sworn_ines_the_grove` | Ines: Care Is Worth the Risk |
| 5 | `personal_sworn_lukas_stands_in_the_way` | Lukas: Stands in the Way |
| 6 | `personal_sworn_marcelo_build_one_thing` | Marcelo: Build One Thing |
| 7 | `personal_sworn_matthias_asked` | Matthias: Asked, Not Told |
| 8 | `personal_sworn_nadim_mends_with_fire` | Nadim: The One Who Mends With Fire |
| 9 | `personal_sworn_pedro_dona_benedita` | Pedro: Dona Benedita's Steam |
| 10 | `personal_sworn_rafael_good_enough` | Rafael: Good Enough |
| 11 | `personal_sworn_samir_the_order` | Samir: He Still Gives the Order |
| 12 | `personal_sworn_valeria_who_she_listens_to` | Valeria: She Decides Who She Listens To |
| 13 | `racial_aetherian_gravity_well` | Aetherian racial: Gravity Well |
| 14 | `racial_aetherian_lattice_focus` | Aetherian racial passive: Lattice Focus |
