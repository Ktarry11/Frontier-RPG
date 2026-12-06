# Winterspring: the art we already have, and the gaps

Kyle, 4 Dec 2026: "Use what we have before adding more art". This is what existing art covers for
`docs/winterspring_brief.md`, and the short list of what nothing in the game can stand in for. If a sheet is needed:
48 tiles at most, 30 props at most, 9 set pieces at most.

## Covered by existing art

| Need | Existing art |
|---|---|
| Snow and ice ground | `cold_lands/ground` (snow steppe, wind snow, trampled snow, ochre snow, snowy scree, lichen rock in snow, glacier ice and wall, river ice, ice-hole water, frost stone, moraine, sphagnum, peat water, fen), `aspen/materials` (packed snow, snow patch, pond ice, frost stone), `underdark/materials` (snow pack, frost rock, cracked ice), `azshara/ground/az_snow_rock`, `caelora/ground` (frost moss, ice heather) |
| Boreal forest floor, rock, creeks | `aspen/materials`: needle mats, duff, mossy roots, log litter, creek bed and gravel, granite, talus, scree, ponds, reed shallows |
| Boreal trees and plants (bare) | `aspen/props`: tall, young, bent and krummholz pines, willow thicket, deadfall, snags, stumps, fireweed, huckleberry, grass tussock, ferns, beaver dam and lodge. `moonglade/props`: pine, silver birch, willow |
| Snow and ice props | `plaguelands_secrets/props`: snow pines, snow boulder, ice boulder, frozen waterfall, glacier seracs, ice hole, frozen dead tree. `underdark` and `ashenvale_corruption`: ice stalagmites, black ice |
| Hot springs | `stonetalon/props`: steam vents, fumarole. `dungeon_props/rf_steam_vent` |
| Everlook | The goblin building set: town gate, zeppelin tower, bank, auction house, warehouse, counting house, shacks, plus `goblin_shared` (boilers, crates, ore carts, oil drums, cannons, docks) |
| The three caves | `caves/seamless/cave_ice_floor_a`, `underdark` ice floor, ice wall, frost wall, frozen water, ice stalagmites. Entrances: `cave_entrances` ice steps, ice tunnel, snow-log gate, snow-pine gate |
| Lake Kel'Theril ruins | `felwood/props`: highborne arch, highborne column, fallen statue. Moonglade's elven pillar and moonstones |
| Starfall Village (night elves) | Moonglade and Ashenvale night elf props, moonwell rim and water |
| Winterfall furbolgs | Sprites `furbolg`, `az_rot_furbolg` (corrupted), `npcs/furbolg`. Props `fw_deadwood_totem` (corrupted totem), `fw_timbermaw_totem`, `fw_corrupted_log`, `fw_fel_mushrooms` |
| Timbermaw Post | Timbermaw totems and the tunnel's own art |
| Darkwhisper Gorge (demons) | Creatures: satyrs (seven kinds), felguard, doomguard, imps, infernal, felhounds, the doom lord. Props: demon portal, summoning dais, fel braziers, fel obelisks, fel crystals, fel pools, infernal craters, demon bones |
| Mazthoril (blue dragonflight) | Creatures: `az_blue_dragonspawn`, `az_blue_drake`, `az_blue_whelp`, mana wyrms, arcane and crystal elementals. Ice cave ground and walls from `underdark` |
| Wildlife | Yetis (three), bears (ten), wolves (eight), elk (Roosevelt and giant), owls, chimaera and matriarch, mountain giants, stags, wisps |
| Hyjal border (sealed) | Moonglade's thorn ward and Dreaming Arch, the highborne arch |
| Weather | Snow, blizzard and the aurora event already exist (`docs/archive/environment_effects_art_prompts.md`) |
| Recruits | Wade and Ximena both have a portrait and a sprite |

## Already proven in the game

The frozen zones that exist already dress snow country entirely from this art, so Winterspring can too:

- **The Long Winter** (Western Plaguelands North, `tools/handbuilt_skull_zones.py`): a snow steppe, a frozen river and
  a glacier wall, all `cold_lands` ground with `ps_snow_pines`, `ps_glacier_seracs`, `ps_snow_boulder`,
  `ps_frozen_waterfall`, `ps_frozen_dead_tree`, `ps_ice_boulder_frozen` and the aspen krummholz and bent pines.
- **The Weeping Ice and the Frostward Descent** (the way down to the Underdark): ice floors, ice walls, frozen water,
  snow pack and ice stalagmites from `underdark`. That's the three caves and Mazthoril's halls.
- **The alpine high country** (Aspen Wilderness and Rocky Pass): the conifers, krummholz, talus, creeks, packed snow
  and pond ice.

## Gaps

**None for the land, the caves, the town or the two dungeons.** Winterspring gets built from what's above, the way the
Long Winter was. (Kyle, 4 Dec 2026: "we have a lot of winter tiles ... look at Alpine, look at the decent to the
underdark, hell - there are entire frozen frontier zones in plaguelands".)

The one open point is the **owlkin** of Owl Wing Thicket. None are drawn. Either the thicket becomes a roost of the
giant owls already drawn (`st_canopy_owl`, `ps_fen_owl`), or owlkin get drawn later. That's Kyle's call.

Not needed: frostsabers (not picked, so Frostsaber Rock keeps only its name), snow roofs for Everlook, and anything for
the dungeon interiors beyond the ice cave set.
