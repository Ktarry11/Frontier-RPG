> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The tank taunts: one icon sheet (TT1)

29 Nov 2026, from the endgame balance pass (`docs/endgame_balance.md`). Nine of the sixteen tank specs had no taunt, so
`tools/add_tank_taunts.py` gave each one. Guardian's Shield Challenge already has its icon; the other eight show a plain
square until this sheet lands.

Attach two or three existing ability icons as the style reference (any `assets/icons/abilities/warrior_*.png`).

| Sheet | What | Image | Grid (cell) |
|---|---|---|---|
| TT1 | 8 taunt icons (no ring) | 768x384 | 4 x 2 (192) |

## SHEET TT1: 8 icons (paste this whole block)

```
Generate ONE image, 768x384, a grid of 4 columns x 2 rows = 8 separate square game ability icons, each about 185x185, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, and no real or recognisable person's face; people are shown from behind, in silhouette, or by their hands. Every icon is a TAUNT: one defender drawing an enemy's attention onto themselves, so each should read as a challenge, a call or a mark, not an attack.

Icons, row by row, left to right:
Row 1: 1 a warrior's armoured silhouette roaring a challenge with a sword raised high, a red shockwave of sound rolling out from him toward a looming shadow; 2 a gauntleted hand pointing straight forward, a beam of golden holy light shooting from it like a summons, a shining open palm shape in the light; 3 a huge brown bear rearing on its hind legs and bellowing, jaws wide, breath steaming, deep forest behind; 4 crimson threads of blood drawn out of the air and pulled taut toward an open clawed hand, a dark figure at the far end of the threads jerked forward.
Row 2: 5 a black and fiery-red armoured knight slamming a spiked mace against a shield, hellfire flaring off the impact, sinister horns on the helm; 6 a broad stone-skinned warrior planting both feet on a mountain ledge and beckoning with one hand, rock and dust rising around him, snowy peaks behind; 7 a glowing violet sigil of a scythe branded in the air over a shadowy target, wisps of soul light drifting toward a hooded silhouette; 8 a templar's hand raised in an oath before a tall white shield etched with a radiant sunburst, a ring of white fire around them.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=4 --rows=2 --ids=warrior_taunt,paladin_hand_of_reckoning,druid_growl,bloodmage_blood_summons,knight_of_xoroth_dread_challenge,primalist_mountains_challenge,reaper_marked_for_the_harvest,templar_oath_of_challenge`

| # | Icon | Ability |
|---|---|---|
| 1 | `warrior_taunt` | Warrior: Taunt |
| 2 | `paladin_hand_of_reckoning` | Paladin: Hand of Reckoning |
| 3 | `druid_growl` | Druid: Growl (Bear Form) |
| 4 | `bloodmage_blood_summons` | Bloodmage (Eternal): Blood Summons |
| 5 | `knight_of_xoroth_dread_challenge` | Knight of Xoroth (Defiance): Dread Challenge |
| 6 | `primalist_mountains_challenge` | Primalist (Mountain King): Mountain's Challenge |
| 7 | `reaper_marked_for_the_harvest` | Reaper (Domination): Marked for the Harvest |
| 8 | `templar_oath_of_challenge` | Templar (Oathkeeper): Oath of Challenge |
