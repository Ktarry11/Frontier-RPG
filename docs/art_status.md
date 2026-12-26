# Art status: every sheet, and what's still to make

Kyle, 21 Nov 2026: "touch up some old outdated files and remove dead files... it's just to prevent you from trying to
get me to make the same art prompt 3 different times". **Read this before asking for art, and check the
slicer and the asset folder too, not an old note.** If a sheet is listed as delivered, it's in the game; don't write it
again. (RC1 was asked for a second time on 21 Nov off a stale 17 Nov note, though it had landed on the 19th.) This replaces the 20 Nov art backlog (everything on it landed).

## Still to make

| Sheet | What | Where | Notes |
|---|---|---|---|
| *one figure* | Lord Serpentis, a male night elf druid, for the next creature sheet that has a cell free | Wailing Caverns | DB1's cell 7 and cell 10 were both women |
| *optional* | Two keepsake re-rolls: Esteban's radiation badge (came back a sheriff's star), Emre's first lock pick (came back a pickaxe) | `keepsake` docs | Only if wanted |

## Delivered and in the game

Every doc in this table now lives in `docs/archive/` (5 Dec 2026 cleanup, Kyle: "clean up old notes"), stamped ARCHIVED,
except the ones a slicing tool reads by name, which stay in `docs/`: dawnhaven, worldtree, sky, enchanting recipes,
faction art, caelora start and canopy, and mulgore art.

| Doc | Sheets | Landed |
|---|---|---|
| `t1_finish_art_prompts.md` | AT1, AT2 (Atlas and Helada), CN1 to CN4 (the Prestige sky), DB1 to DB4 (96 dungeon bosses), BG1 to BG3 (24 combat backdrops). All thirteen landed; `tools/slice_t1_finish.py`. One spare: `db_serpent_priestess` (Lord Serpentis came back as a woman, so he still wears the old picture) | 26 Dec |
| `mulgore_cutscene_prompts.md` | ML1 to ML4: Mulgore's lookout cutscene (the ledge, the chasm, Bloodhoof's fires, the bluffs) | 5 Dec |
| `mulgore_warcamp_art_prompts.md` | MW1 (the war camp's 24 buildings), MW2 (the Act 1 allies and the gate sergeant), MW3 (Torvah and the Act 2 allies) | 30 Nov to 5 Dec |
| `t1_set_icon_prompts.md` | the 180 T1 set icons, ten sheets | 5 Dec |
| `crafting_nov29_icon_prompts.md` | CX1: the 29 Nov crafting expansion's 18 families (portrait cards cropped square), on all 50 tiered items | 29 Nov |
| `tank_taunt_icon_prompts.md` | TT1: the 8 new tank taunts (portrait cards cropped to a centred square, frame trimmed) | 29 Nov |
| `caelora_lenswold_art_prompts.md` | CS19 (the Lenswold's and the Athenaeum's 36 creatures, cut by row and column gaps since the blob finder merged thin pieces) and CB3 (8 backgrounds) | 29 Nov |
| `caelora_crownlands_art_prompts.md` | CS25 + CS26: the Crownlands' 24 creatures and the Salar's four, one 7 x 4 sheet | 29 Nov |
| `sworn_and_aetherian_icon_prompts.md` | SA1: the last 12 Sworn skill icons and the Aetherian racials (portrait cards cropped square, gold ring redrawn on the Sworn ones) | 29 Nov |
| `caelora_crownlands_art_prompts.md`, `caelora_hidden_art_prompts.md` | CB6 (the Crownlands' 8 backgrounds) and CB7 (the hidden maps' 3) | 29 Nov |
| `caelora_shardcut_art_prompts.md` | CS22 (30 props), CS23 (36 tiles), CS24 (36 creatures), CB5 (8 backgrounds) | 29 Nov |
| `caelora_boss_redo_prompts.md` | CS21: eight Caelora bosses and rares redrawn | 29 Nov |
| `caelora_coffer_ring_art_prompts.md` | CS20 (24 creatures), CB4 (8 backgrounds) | 29 Nov |
| `caelora_canopy_art_prompts.md` | CS13 to CS18 (96 creatures, 30 props, 36 top-down crowns, 36 tiles) and CB1, CB2 (16 combat backgrounds). Spares parked: CS14's hedgehog, gecko, mantis, bramble, seedpods, mossback, sporecap; CS18's Expanse and Lenswold rows | 28 Nov |
| `caelora_start_art_prompts.md` | CS1 to CS12: the Caelora route's tiles, props, buildings and 72 creatures | 28 Nov |
| `map_icon_art_prompts.md` | MI1 (24 map icons, `assets/icons/map/`), MI2 (the town medallion) | Nov; MI2 29 Nov |
| `aetherian_walk_prompts.md` | 8-frame walks for Aetherian looks p1 to p5 | 28-29 Nov |
| `recruit_art_prompts_sheet8.md` | Sheet 8: recruit sprites and portraits (Pedro Alves, Marcelo Ibanez and the rest) | 28 Nov |
| `coa_batch_icon_prompts.md` | C1 to C3: the CoA talent icons; every talent has one | 28 Nov |
| `walk_cycle_8frame_prompts.md` | 8-frame walk cycles for all 25 playable male looks | 26 Nov |
| `townsfolk_npc_art_prompts.md` | the twelve townsfolk sheets (Earthborn, human, orc, Forsaken, troll, tauren, men and women) | Nov |
| `caelora_gate_art_prompts.md` | CG1: Caelora's 36 gates, town gates, landings and cave doors | Nov |
| `trait_and_sworn_icon_prompts.md` | TS1-TS7 (T1-T4, S1-S3): 138 character trait icons and 109 Sworn skill icons with the gold ring, sliced by `tools/asset_pipeline/slice_ability_icons.py` to `assets/icons/abilities/`. All 247 in | 21 Nov |
| `trait_icons_t5_prompts.md` | T5: 36 character trait icons for the twelve newest recruits (Pedro, Marcelo, Hugo, Matthias, Andres, Nadim, Florian, Valeria, Ines, Lukas, Rafael, Samir), sliced to `assets/icons/abilities/`. `tools/qa_trait_icons.py` lists any trait still without art. Delivered 30 Nov, sliced with the longest-run cut (no slivers) | 30 Nov |
| `sky_and_dawnhaven_figures_art_prompts.md` | FG1: fourteen figures, Corvo and Lysse, Ilaren Vey and Leandro Arrieta, and Dawnhaven's six cave bosses and four rares | 21 Nov |
| `start_zone_art_prompts.md` | SZ1: the four start zone paintings for character creation's picker, sliced by `tools/slice_start_zone_art.py` | 21 Nov |
| `keepsake_icons_k4_art_prompts.md` | K4: the last 16 keepsake icons (Dawnhaven's three bears, Sheet 6's twelve and the Mural Shard). Every keepsake now has its own icon | 21 Nov |
| `dawnhaven_art_prompts.md` | DH1 to DH5: Dawnhaven's 24 ground tiles, 24 props, 12 buildings and 24 town props, and the Sunreach Conclave's card redrawn at Firstlight Spire | 21 Nov |
| `blood_elf_npc_art_prompts.md` | BE-M and BE-W: 48 blood elf townsfolk, front-only NPC looks | 21 Nov |
| `environment_effects_art_prompts.md` | EFX1 to EFX10: 150 environment effects (light and shade overlays, weather and fog layers, particles, ambient life and flyover shadows, water and ground effects, sky events), sliced by `tools/slice_effects_sheets.py` to `assets/effects/` | 21 Nov |
| `caelora_link_art_prompts.md` | LK1: Caelora's 24 link pieces (skip-stones, currents, lifts, light-bridges, chain lines) | 21 Nov |
| `bastions_art_prompts.md` | AB1 citadel and gates, AB2 18 bosses, AB3 36 props, AB4 24 floors and walls, AB5 16 angled walls | 21 Nov |
| `heroic_art_prompts.md` | HB1: the Frontier Mark, the heroic emblem, 8 shop tabs, 26 heroic-only items | 21 Nov |
| `recruit_art_prompts_sheet7.md` | Sheet 7: 16 bear recruits, sprites and portraits | 21 Nov (saved; slicing and writing them is Claude's job) |
| `recruit_art_prompts_sheet6.md` | Sheet 6 (16 recruits), AE-M and AE-W (48 Aetherian looks) | 20-21 Nov |
| `player_sprite_prompts.md` | P1 to P7: five male looks a race, four facings | 20 Nov |
| `exalted_mount_art_prompts.md` | H11 to H13, and H14 (the five new factions' mounts) | 20 Nov |
| `rare_mount_art_prompts.md` | H9, H10 | 20 Nov |
| `form_art_prompts.md` | F6 to F10, I1 | 20 Nov |
| `collection_art_prompts.md`, `ah_mount_art_prompts.md` | the Collection's mounts and pets, I2 and I3 reins and tabards | 20 Nov |
| `feralas_art_prompts.md` | all nine Feralas sheets | 20 Nov |
| `sky_art_prompts.md` | SK1 to SK19, SK17B, BK1 to BK12 | 19-20 Nov |
| `worldtree_art_prompts.md` | W1 to W6 | 19 Nov |
| `master_crafting_icon_prompts.md` | M1 to M3 | 18-20 Nov |
| `tabard_art_prompts.md` | the faction tabards | 18 Nov |
| `deadwind_art_prompts.md` | all eight Deadwind sheets | 18 Nov |
| `azshara_art_prompts.md`, `azshara_recruit_art_prompt.md` | Azshara and Mohammed Saleh | 17 Nov |
| `enchanting_recipe_art_prompts.md` | EN1 to EN4, RC1 to RC3 | 17-19 Nov; RC1 drawn again 21 Nov (asked for twice by mistake; the sharper one is in) |
| `bank_auction_art_prompts.md` | the twelve banks and auction houses | 17 Nov |
| `plaguelands_art_prompts.md`, `plaguelands_secrets_art_prompts.md` | the Plaguelands' eight sheets and its secrets | 16 Nov |
| `recruit_art_prompts_sheet4.md`, `recruit_art_prompts_sheet5.md` | recruit sheets 4 and 5 | 16-17 Nov |
| `auction_house_art_prompts.md`, `market_town_art_prompts.md` | the auction house screens, the market towns | 15-16 Nov |
| `stonetalon_art_prompts.md`, `stonetalon_background_prompts.md` | Stonetalon, and its fight backgrounds | 15 Nov |
| `mulgore_raid_boss_prompt.md`, `harvest_fishing_art_prompts.md`, `mob_material_icon_prompts.md` | the Mulgore raid boss, harvest and fishing finds, mob materials | Nov |
| `moonglade_art_prompts.md`, `faction_art_prompts.md`, `background_prompts.md` | Moonglade, the faction pages, the fight backgrounds | Nov |
| `epic_icon_prompts.md`, `icon_prompts.md` | the epic gear icons; the ability and passive icons | early Nov |

Where the sources live: Kyle's full sheets go to the `art-sources` branch (`tools/*_sheets/`, `assets/**/_src/`, and since 14 Dec 2026 `assets/source_art/` and `assets/sheets/`);
everything sliced from them is on `main`, which is what the game loads.

## Mulgore Act 3 (prompts written 5 Dec 2026, `docs/mulgore_act3_art_prompts.md`)
| Sheet | What | Status |
|---|---|---|
| MN1 | 12 ground tiles: the mesa, camp, pits, ledge | **delivered and sliced 5 Dec 2026** |
| MN2 | 20 props: Camp Narache's ruins and the Old Well | **delivered and sliced 5 Dec 2026** |
| MN3 | 20 props: the Spawning Pits and the Hook Orchard | **delivered and sliced 5 Dec 2026** |
| MN4 | 20 props: Ottavin's engine and the survivors' cave | **delivered and sliced 5 Dec 2026** |
| MN5 | 6 landmarks | **delivered and sliced 5 Dec 2026** |
| MN6, MN7 | 24 demons (20 regulars, 4 rares) | **delivered and sliced 5 Dec 2026** |
| MN8 | the Midwife of Hooks | **delivered and sliced 5 Dec 2026** |
| MW4 | the five survivors, Joel in the coat, Rizzik | **delivered and sliced 5 Dec 2026** |
| MC1-4 | the cutscene *Across* | **delivered 5 Dec 2026**, in `assets/ui/cutscenes/mulgore_across/`, registered as `mulgore_across` |
| MK1 | the *Across* keepsake icon | **delivered and sliced 5 Dec 2026** |

