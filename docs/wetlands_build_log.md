# The Wetlands: the build log

The plan is `claude/wetlands_plan.md` (project doc), the region brief `claude/badlands_gorge_steppes_brief.md`. This log
records what's in the game, step by step, so nothing is lost between sessions.

Kyle, 8 Dec 2026: "wetlands be 30-37 is great", "start building one zone at a time, recruits we can do last", "use old
tiles / props that you can obviously... We have 1000s of art props", and on the level range: a level 30 mustn't get
stomped by a level 37, so the zone is split (North 30-33, South 33-37, through Menethil) and every subzone table keeps
to its own band.

## 1. Wetlands North (8 Dec 2026)

- `tools/handbuilt_wetlands_north.py`, 200x170, levels 30-33. Baked by `tools/bake_ashenvale.py wetlands_north` into
  `assets/tiles/wetlands/baked_north` from WETLANDS_SHEET: Hillsbrad's marsh grass, Feralas's moss and sawgrass,
  Tirisfal's marsh moss and dark ponds, Silverpine's peat, moss rock and cliffs, and Stranglethorn's duckweed swamp and
  bog for the bayou creeping up the south edge.
- The Thandol Span in the north-east (from Arathi Central's new south road), Dun Modr (the Dark Irons' squat, the
  di_* set) north-east, Thelgen Rock's crag and cave door north, the Bluegill huts on Baradin Shore north-west, the
  Mosshide fen and the gnolls' camp in the middle, Ironbeard's Tomb on its rise, Sundown Marsh (raptors) south-west,
  the Dragonmaw Watch south-east, the creep along the south edge, the road west to Menethil and south to the bayou.
- Trees are existing art: Feralas's moss-curtain trees and giant trees, the Eastern Kingdoms and Moonglade willows,
  dead oaks, snags and sinking trees. Stranglethorn's tinted mangroves were tried and dropped (wrong colour here).
- Arathi Central: a road south off the Refuge Road through the ridge to (128,168), with the rope bridge at its end.
  Only the seven chunks it touches were re-baked.
- Wired: zone_generator, portal_manager (Arathi Central both ways), zone_levels (30-33), zone_effects (WETLANDS:
  cloud shadow, swamp mist, grey light), tile_textures, combat_backgrounds (mossy_forest).

## Menethil Harbor (8 Dec 2026)

- `tools/handbuilt_menethil_harbor.py`, 150x110, the town kit, baked by `tools/bake_ashenvale_towns.py
  menethil_harbor` (MENETHIL_SHEET: the Wetlands' ground with cobbles and flagstones). The sea west, three piers and a
  harbour boardwalk, Keep Hill north, Deepwater Square in the middle, the Drowned Row's flooded streets and boardwalks
  south-west, the Horde Post and the wind riders' roost east. Gates east to Wetlands North, south to Wetlands South.
- Buildings and props are existing art: the Eastern Kingdoms village set, the brigand port's dock houses, the goblin
  dock office, Stranglethorn's dock kit, the orc roost and guard post.
- People: `tools/build_menethil.py`, 24 people and a mailbox (inn, flight path, class trainer, six trade trainers,
  MerchantTusk, a smith, a general store, the keep's stores, the families' fishmonger), and 19 townsfolk across all
  seven districts (`tools/townsfolk/menethil_harbor.py`). No faction of its own: the Wetlands pay Orgrimmar.
- Flight node `menethil_harbor`.

## Art asked for

- One creature sheet for the whole region (8 Dec 2026): Dragonmaw orcs, the red dragonflight, bayou beasts, Blackrock
  orcs, the black dragonflight, a titan stone keeper and a petrified wanderer. Stand-ins until it lands.
