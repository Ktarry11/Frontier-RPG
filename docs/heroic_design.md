# Heroic dungeons (18 Nov 2026)

Kyle, 18 Nov 2026, in order:
- "drop rep gain from Dungeons that are not heroic beyond revered. This will force players to do heroics to get to
  exalted!"
- "for heroic we will use same gear. Just improve stats. But some gear we can add."
- "Every dungeon yes."
- "Ensure vendor trash Is also appropriately improved in heroics as are chests drops."
- "Only TWO of the top tier crafting materials each bro. We want to keep a backup for higher tiers" and "heroics can
  get the same 2 crafting materials that We would put in the first few pure 60 zones. Do note which ones they are."

His answers on the shape: pick Normal or Heroic at the door; once per market day; level-60 elites with one
heroic-only trick per boss and "sometimes a heroic only boss for spice"; extra loot is a heroic-only item per
dungeon and badges for a vendor.

## The level-60 gear ladder (item levels)

| Source | Item level |
|---|---|
| Normal level-60 dungeons | 60-63 |
| Honored rep | 62 |
| Revered rep | 66 |
| **Heroic dungeons** (bosses, boss chests) | **66** |
| Frontier Quartermasters: the Pathfinder line | 66 |
| Frontier Quartermasters: the Horizon line | 68 (blue) |
| Heroic trash and side chests | 63 |
| **Heroics of the skull zones and hidden levels** | **68** (built 4 Dec 2026) |
| **Heroics of the frontier zones** | **69** (built 4 Dec 2026) |
| Exalted rep (a few slots per armour type; 250-350g) | 68 |
| Exalted with the sea (the Deepcallers, the Oaren) and the Long Hunt, 260-350g | 76 |
| T1, the Fallen Bluff | 68 (full sets) |
| Cairne Unmade | 71 |

Kyle: "Heroics are 66 (skull zones and frontier zones can be 68 and 69 heroics...so different)". The numbers live in
`world/heroic.py` (`ITEM_LEVEL`, `TRASH_ITEM_LEVEL`, `SPECIAL_ITEM_LEVEL`). The hidden places' heroics are at the
end of this doc.

## Stage 1: the core (built 18 Nov 2026)

- **The door.** Walking into any dungeon from outside at level 60 asks Normal or Heroic (N / H, Esc to stay out).
  Every dungeon in `world/zone_classification.DUNGEONS` has a heroic. The Return Voyage's two Bloodsail ships and the
  Eldest Sequoia joined the list on 21 Nov 2026 (Kyle: "ensure all Dungeons are counting as Dungeons"). Floors and wings reached from inside are the
  same run. Walking back out of the dungeons ends the run.
- **Lockout.** Each heroic can be run once per market day (the market's clock, 24 market hours). It locks when you
  walk in, and a save keeps the run and the day's locks (`TravelManager.heroic_run`, `heroic_locks`).
- **Monsters.** Everything in a heroic run is level 60, and elite on top of its own difficulty row. Tuned 29 Nov 2026
  (`docs/endgame_balance.md`): trash health x3 / damage x5, bosses their own row (x5.75 / x4.2) and a per-boss normaliser.
- **Boss loot.** A boss drops the same item as on normal, rebuilt at item level 66, worn at 60. It keeps its name
  and stat mix, its stats are put on the item curve, and its weapon damage and armour grow as the loot generator's
  would. Pythas's Thunderstaff goes from 9 Intellect / 23 spell power at 24 to 32 / 82 at 66. A boss with no fixed
  table rolls a 66 blue.
- **Trash, coin and chests.** Heroic trash gear rolls at 63. Coin and vendor trash pay 1.5x a normal level-60 kill.
  Boss chests roll at 66 and side chests at 63, all worn at 60.
- **Materials: the first top tiers.** Kyle: "So only take 2 from the ore/cloth/leather/wood and these will be in
  heroics and lvl 60 zones to craft gear", then gems too. Level 60 gets only the two lowest rungs of each endgame
  ladder, and everything above stays for higher content (`entities/material_tiers.LEVEL60_TOP`):

  | Kind | The two | From |
  |---|---|---|
  | cloth | **Dreamsilk** (310), **Chronoweave** (320) | humanoids in heroics |
  | leather | **Manticore** (310), **Chimera** (320) | skinning beasts in heroics |
  | ore | **Frostforged Silver** (310), **Sylvanite** (310) | heroic bosses (2-4), heroic side chests |
  | wood | **Voidwood** (310), **Dreamwillow** (320) | heroic bosses (2-4), heroic side chests |
  | gem | **Glacier Sapphire** (310), **Sylvan Emerald** (310) | heroic bosses (1), heroic side chests |

  These are the same ten the level-60 zones will use when they're built ("Heroic bosses, chests and eventually the
  lvl 60 zones"). A heroic monster's cloth and leather come from the level-59 pool plus these two. Every heroic boss
  also drops one find of ore, wood or a gem. A side chest holds one instead of gear 40% of the time. A heroic
  doesn't count as "pure 60", so its recipes stay pre-60.
- **Rep.** A heroic pays past Revered, and a faction's tabard takes its kill rep (`docs/tabards_design.md`).
  Combat passes its zone as a key (`wailing_caverns`), and the Revered cap now reads that key too. Before this fix,
  the cap never fired in a real fight.

QA: `tools/qa_heroic.py`, `tools/qa_tabards_and_dungeon_cap.py`.

## Stage 2: the Frontier Mark, the Frontier Quartermasters and heroic-only items (built 21 Nov 2026)

Kyle, 21 Nov 2026: "Yeah build stage 2", "the badge vendor can have multiple tabs. We can organize it by armor slot and
type and weapon slot. We will have heroic sales and maybe some more expensive buy only blues", "Ensure the vendor is
well organized and sleek and sexy. Make the more expensive blues higher ilvl", "Don't call them badge of honor. We are
Frontier RPG", "quartermaster to sell will be in capital cities only. Org, UC, and Auerlion", "we should have an icon for
them on the map, maybe use the frontier mark to indicate where they are". Built by `tools/build_heroic_rewards.py`;
art is sheet HB1 (`docs/archive/heroic_art_prompts.md`, `tools/slice_heroic_icons.py`).

- **The Frontier Mark.** Every boss killed on a heroic run drops one (both bosses of a pair fight each drop one). It's a
  material that stacks to 500, and it's what the quartermasters trade for.
- **The Frontier Quartermasters**, one in each capital: Gruka Ashmane in Orgrimmar, Lorran Wicke in the Undercity and
  Ysane Corvell in Aurelion, each beside the city's banker. The map marks them with the mark itself.
- **The shelf**, tabbed by armour type and weapon slot (Cloth, Leather, Mail, Plate, Jewelry, Main Hand, Off Hand,
  Ranged, and All), each tab sorted head to toe. Every row shows the piece's icon, its slot, its item level and its
  line, and the price in marks beside the mark's picture; the marks you're carrying show under the shelf.
  - **The Pathfinder line, item level 66** (a heroic boss's level), 46 pieces: every armour slot in all four types,
    cloaks, necks, rings, and a weapon for every hand. 15 to 45 marks.
  - **The Horizon line, item level 68**, 25 pieces, sold nowhere else and dearer: head, shoulders, chest and legs in
    all four types (each in the stat mix the Pathfinder piece in that slot doesn't have), jewellery and five weapons.
    30 to 75 marks. It sits beside the Exalted rep epics and T1 on item level, under them on budget.
- **Heroic-only items.** Every dungeon's last boss (the highest-level boss on the last floor of each dungeon chain, 39 dungeons) has a one-in-five
  chance on a heroic run at an item nothing else drops, item level 66, worn at 60. The 26 highest dungeons' items have
  their own icons from HB1; the rest wear stock icons.
- **Bound.** Neither the quartermasters' gear nor a heroic-only item can go on the auction house or in the mail.

QA: `tools/qa_heroic_rewards.py`.

## Stage 3: tricks and spice

**One trick per boss is in (29 Nov 2026, `combat/boss_tricks.py`, `docs/endgame_balance.md`):** casters wind up (interrupt it), bruisers raise a crush over their target (brace for it), and bosses that already lay curses, poisons, diseases or hexes spread an affliction (dispel it); a run's last boss carries two. Heroic bosses have their own row and a per-boss normaliser, so every dungeon's heroic is on one footing. Still to do: heroic-only spice bosses.

- One heroic-only ability per boss, from the boss mechanics already in the game.
- A heroic-only boss in every dungeon (Kyle, 31 Dec 2026: "All Dungeons need heroic boss and extra 2 + wing for mythic"). A map that doesn't carry its own gets it from `tools/build_old_heroic_bosses.py` and `tools/heroic_bosses_data_2.py`; `tools/qa_heroic_only_spots.py` fails a dungeon without one, or without a mythic wing of two.

## Crafting stays competitive (Kyle, 18 Nov 2026: "I'll ALWAYS want crafting to be competitive to raiding/Dungeons")

Measured on 18 Nov: almost nothing crafts from the first top tiers yet. The only crafted gear at the heroic or raid
level is the 32 Exalted rep patterns (68). Woodworking's level 50-56 tier turned out to be built on three level-60
woods that grew nowhere. Those woods were moved below the line the same day (Kyle: "Nothing sub 60 should use lvl 60
materials"; `tools/fix_pre60_woods.py`, guarded by `tools/qa_no_level60_materials_below_60.py`). The ten
materials above then got a crafting tier of their own, the Master tier (`tools/build_master_crafting.py`,
`docs/master_crafting.md`): blues at 66 from the first rung, and epics at 68 from the second rung, whose patterns drop
from heroic bosses.

## Later

- Tuning the elite multipliers once heroics have been played.


## The hidden places' heroics (built 4 Dec 2026)

Kyle, 4 Dec 2026, picking from the options: every hidden place gets one ("All 39"), "Ask at the secret door", "Level
60, elite, on top", and for loot "Normal drops rebuilt at 68/69, Frontier Marks per boss, A heroic-only epic per place,
Top-tier materials". Counts only here: the places are secrets.

- **Which:** all 39: 24 skull zones and 7 hidden levels at item level 68, 8 frontier zones at 69
  (`world/heroic.SPECIAL_ITEM_LEVEL`, `item_level_for`, `trash_item_level_for`: trash and side chests three under).
- **The door:** a level 60 walking through a hidden place's secret door is asked Normal or Heroic, once per market day
  per place. A hidden place is its own run: it counts only inside that place and ends walking out of it. A dungeon's
  heroic run that you found a hidden level from waits (`TravelManager.heroic_outer`) and picks up again when you step
  back into that dungeon; answering Normal at the hidden door doesn't end it.
- **Monsters:** level 60 and elite, on top of the place's own hidden row, then one factor per kind of place
  (`data/balance/monster_difficulty.json` "heroic_hidden"). Tuned against every place's last boss with the standard
  party (two fights each): heroic gear fully stocked (h66_full) wins about 65-70% in a skull zone or hidden level and
  about 50% in a frontier; T1 gear about 90% and about 80%.
- **Loot:** the place's normal drops rebuilt at 68 or 69 (worn at 60), Frontier Marks from every boss, the top-tier
  materials and Master patterns like any heroic boss, and one heroic-only epic per place from its last boss, one in
  five (`tools/hidden_heroic_only.py`, built into `data/items/heroic_rewards.json` by `tools/build_heroic_rewards.py`).
  The 39 epics each have their own picture, are never on a shelf or the auction house, and none is a trinket or relic.
- **QA:** `tools/qa_hidden_heroics.py`, in the gate.

## No two pieces read the same (4 Dec 2026)

Kyle: "then make sure things are different bro. Do we have agi 2H? Do we support all 30 classes and 90+ specs?"

- Every dungeon heroic-only item and every hidden-place epic now names its own stat lean (crit, hit, haste, a spell
  school, mp5, a tank, bear or block profile) instead of one of the six plain templates, so two pieces for the same
  slot never share a stat line. Five new leans were added for this: healer crit, healer haste, healer stamina,
  crusader crit and agility haste, plus healer mp5, healer spirit crit, tank block and a hybrid agility crit for the
  jewellery.
- The Frontier jewellery sets' second ring leans a different way from the first (SECOND_RING in
  tools/build_heroic_rewards.py), and the plain cloaks, necks and rings no longer copy a proc'd or set piece.
- `tools/qa_heroic_rewards.py` check 7 fails any two un-proc'd pieces for the same slot and type with identical stats.
  Trinkets that differ only by their proc are allowed.
- Niche gaps filled by retargeting: mail agility now has its own pieces in the hidden pool (hunters, witch hunters,
  reapers), and leather strength (barbarians) has one piece in each of the hidden pool and the dungeon heroic pool.
- Agility two-handers: the hidden pool has an agility spear (damage) and an agility staff built for a bear or beetle
  tank. All 97 specs can use at least 6 items in each heroic pool and at least 30 on the Frontier shelf.
- Primalist is plate strength/intellect, ret paladin gear (Kyle: "primalist is plate bro", "primalist is basically ret
  pally gear"). world/spec_gear_needs had all four Primalist specs in mail, now fixed. Nobody wears mail
  strength/intellect, so the two pieces sent there went back: the Coal-Forest Carapace is plate, the Caldera-Cracked
  Gauntlets are mail agility/intellect.
- The Tuskbreaker line (4 Dec 2026, Kyle: "Sure, go for it"): eight leather strength pieces for the Barbarians, the
  one armour niche the shelf didn't sell. Strength, attack power and hit, priced like every other Frontier armour
  line. It sits in LATE_SETS and is authored after everything else, so no older piece's picture moved; its pictures
  are hand-picked pack icons no epic wears (LATE_ART). Every armour niche on the shelf now has a full line.
