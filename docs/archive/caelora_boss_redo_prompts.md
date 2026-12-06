> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# Caelora boss and rare redos (CS21)

Kyle, 29 Nov 2026: "Write another prompt, max 16 enemies, that look too generic for bosses or you don't like." I went
through every Caelora boss and rare on disk (31 of them) side by side. Eight don't hold up; the rest stay.

| # | Creature | Where | Why it's redone |
|---|---|---|---|
| 1 | The Rim-Eater | Coffer Ring, the Underhang (boss, 20) | a copy of the Rim's Mouth and Brood-Mother Skarn: three grub-maws in a row |
| 2 | Brood-Mother Skarn | Shattered Reaches, the Hanging Deep (boss, 12) | the same grub-maw; nothing says brood-mother |
| 3 | The Underjaw | the Hanging Deep's last boss (12) | a floating mouth and nothing else; too thin for a final boss |
| 4 | Foreman Corvin Ash | the Hanging Deep's first boss (10) | reads as a plain labourer, not the salvagers' boss |
| 5 | Overseer Valen | Gilded Canopy, the Felling Camp (rare, 15) | another gold knight, beside the Gilded Commander and Hadria Vence |
| 6 | The Sundered Warden | Shattered Reaches, the Pylon Fields (rare, 10) | drawn as a golem, but it's a humanoid warden; and it's the third warden golem on the route |
| 7 | The Squallmother | Coffer Ring, the Wrack Shore (rare, 19) | the Nesting Thunderbeak drawn bigger |
| 8 | Old Goldenhorn | White Expanse, Sunfold Isle (rare, 4) | a plain golden deer, small and quiet for a rare |

The three Gnawer bosses (1, 2, 3) are drawn to be told apart at a glance, and apart from the Rim's Mouth (the grub-maw,
which stays): the Rim-Eater digs, Skarn breeds, the Underjaw hangs.

**References to attach (at most three):** `assets/creatures/cs_rare_rims_mouth.png` (the Gnawer family look, and what
the three Gnawers must NOT look like), `assets/creatures/cs_boss_hadria_vence.png` and
`assets/creatures/cs_boss_anchor_warden.png`.

Slicing: `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs21 --stage`, look at the
contact sheet, then run it without `--stage`. It overwrites the old art under the same ids, so nothing else changes.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS21 | 8 creatures: boss and rare redos | 2048x1024 | 4 x 2 (512) | magenta |

---------------------------------------------------------------------
## SHEET CS21: 8 CREATURES, CAELORA BOSS AND RARE REDOS (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1024, a 4 columns x 2 rows grid = 8 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are BOSSES and RARE ELITES seen from a slight 3/4 top-down angle in a ready, aggressive, imposing stance, never calm portraits, all drawn at the SAME cell height whatever their real size. Each one must have a strong, unmistakable silhouette and one signature feature you'd remember. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: golden meadows and white stone, broken storm-swept islands, a sacred golden forest, and the white-and-gold Ascendancy with its sunburst. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

THE GNAWERS (numbers 1, 2 and 3) share one family look: pale grey-violet chitin like old bone, NO eyes at all, round mouths ringed with rows of crystal-grinding teeth that glow faint blue, segmented bodies, hooked legs for clinging, blue crystal dust caked in the joints. But these three are bosses and must NOT look like fat grubs with one big mouth (that's the attached reference): each has its own body plan.

Creatures, row by row, left to right:
Row 1: 1 THE RIM-EATER, a Gnawer built to DIG: long and low and heavily armoured like a giant burrowing centipede, its head a blunt crown of three rotating grinding mouths, broken white rock and blue crystal chunks spraying from its jaws, dozens of short hooked legs. 2 BROOD-MOTHER SKARN, a Gnawer QUEEN: tall and upright on long hooked legs, a huge translucent egg-sac swelling behind her with pale young visible inside, a dozen small Gnawer young clinging to her legs and back, a crest of crystal-tipped plates. 3 THE UNDERJAW, a Gnawer that HANGS: drawn upside down, gripping a broken rock ceiling and a snapped heavy chain with long hooked forelegs, its body dangling, an enormous lower jaw unhinged and hanging open like a trap, crystal glowing in its throat. 4 FOREMAN CORVIN ASH, the burly leader of a salvage gang: an Aetherian man in a patched heavy work coat over scavenged mismatched armour plates, a brass welding mask pushed up on his head, a huge iron crowbar over one shoulder and a coil of salvage chain at his belt, a whistle on a cord to call his crew, scarred and grinning.
Row 2: 5 OVERSEER VALEN, an Ascendancy logging overseer, NOT a shining knight: an Aetherian man in a long dark-green-and-gold work coat with a sunburst armband, heavy leather gloves, a two-handed crystal-bladed felling axe, a ledger of trees tucked in his belt, sawdust on his boots. 6 THE SUNDERED WARDEN, the ghost of an Aetherian warden knight split down the middle by a crack of blue light: half of him armoured and solid, half translucent and broken apart into floating plates, a broken halberd, the crack flaring. 7 THE SQUALLMOTHER, a colossal storm roc unlike any small bird: four wings, a long tail of trailing storm cloud, lightning crackling between her wingtips, a crown of storm-blue feathers, rain streaming off her. 8 OLD GOLDENHORN, an ANCIENT, huge golden stag, heavy and shaggy, moss and tiny golden flowers growing on his back, enormous branching antlers grown through with blue crystal and hung with old ribbons, one eye milky with age, stamping and lowering his head to charge.
```

Slices (creature ids, `caelora_cs21`): `cs_boss_rim_eater`, `cs_boss_brood_mother_skarn`, `cs_boss_underjaw`,
`cs_boss_corvin_ash`; `cs_rare_overseer_valen`, `cs_rare_sundered_warden`, `cs_rare_squallmother`, `cs_rare_goldenhorn`.
