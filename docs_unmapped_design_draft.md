# The Unmapped and the Frontier Town (design v11, 11 Dec 2026)

Status: built so far: stage 1 (deed, waystones, founding, first clearing), stage 2a (build mode) and stage 2b (costs, plans and the queue, building over market days, clearing land). The rest is design. Items marked **[Kyle]** are your calls from the question rounds. Items marked **[Kyle, confirmed]** were my proposals that you approved. Open questions are at the bottom.

---

## 1. Unlock

- **[Kyle]** Unlocks at level 25. A letter arrives in the mail from a **mysterious sender**, carrying a deed and coordinates.
- **[Kyle]** After you've read it, any main city can teleport you to the town.
- **[Kyle]** A longer intro of 5 to 6 quests:
  1. Read the signed deed.
  2. Take the teleport from a capital.
  3. Pick the biome and raise your first tent.
  4. Your first settler arrives: a non-recruit odd character who stays.
  5. Clear your first chunk of land and build your first workshop over market days.
  6. Open the Unmapped gate at the outpost, ending on depth 1.

## 2. Founding the town

- **[Kyle]** On arrival you choose the biome, and it sets the base of the zone. There are 15 options:
  - From the start (9): island, coast, desert, forest, **autumn** (red and gold, added 11 Dec), swamp, jungle, tundra, mountain.
  - **[Kyle]** Unlocks (4), by Unmapped depth or town rank: Glowcap Hollow (depth 25), Moonlit Grove (rank 3), Ashen Caldera (depth 50), Canopy Bough (rank 6).
  - Strange (2): Sky Shelf (depth 75) and Seam-Scarred Waste (depth 150).
- **[Kyle]** What you clear is the biome's own: each biome keeps its own **trees, rocks and debris** (a palm on the island, a snow pine in the tundra, a mossy log in the forest), and clearing pays by what stood on the land.
- **[Kyle]** The biome sets the ground tiles, weather, ambient sounds and which gathering plots fit (docks only on island and coast). It doesn't lock building styles: you pick those per building (see 3.2).
- **[Kyle]** You can **re-found the town in another biome at any time** for a big Charted Fragments cost. Everything moves over as it is.
- **[Kyle, confirmed]** The two strange biomes unlock at level-60 depths 75 and 150.

## 3. Building the town (the heart of the feature)

**[Kyle]** This is a long game and the most detailed part of the feature. The town is **never "done"**: its land and its prop list keep growing alongside the Unmapped.

### 3.1 Land
- **[Kyle]** The town starts as a small clearing and expands a lot over time.
- **[Kyle]** New land opens through a mix of four routes:
  - clearing it by hand (trees, rocks, bog);
  - sending settlers to clear it as an errand;
  - town rank opening a new ring;
  - Unmapped depth milestones opening strange plots.
- **[Kyle]** **No size limit.** Land keeps opening for as long as you keep going.
- **[Kyle, confirmed]** Land is cut into chunks of about 12×12 tiles. The start clearing is 3×3 chunks. Each rank opens a ring, and the in-between chunks are cleared by hand or by errands. Strange plots (floating ground, seam-glass, deep-root) come from depth milestones, at the same rate as the gear ladder: one about every 15 depths.

### 3.2 Placement
- **[Kyle]** Free placement on a grid: buildings, roads and a full decor layer. Things are placed and mirrored, never rotated.
- **[Kyle]** Placement is **purely for looks**. There are no adjacency bonuses, road rules or appeal scores.
- **[Kyle]** There are **no biome-only buildings**. Every building comes in several styles and **the player picks the style per building**.
- **[Kyle]** Eight styles at launch: timber, stone, adobe, stilted, frost-hewn, orcish/troll, elven, and Unmapped (the last unlocked deep).
- **[Kyle]** **No recolouring.** A prop looks the way it comes.
- **[Kyle]** **Blueprints:** save a layout or a room, and export or import it as a file to share.

### 3.2b Build mode
- **[Kyle]** A **hotkey anywhere in town** switches to build mode, shown as an **overhead plan view** of the whole town.
- **[Kyle]** The catalog has tabs (buildings, street, nature, furniture, trophies), a search box, a style filter, a recently-used and favourites bar, and an owned/placed count.
- **[Kyle]** Tools: move, **mirror** and pick up; multi-select and copy; off-grid nudge for natural clutter; undo and redo.
- **[Kyle]** No true rotation: the art is painted from one fixed 3/4 angle, so a building turned 90° looks broken. **Mirroring** (a left-right flip) replaces it. Any piece with lettering or a symbol on it is marked no-mirror.
- **[Kyle]** **Ghost plans and a queue:** lay out buildings you can't afford yet as ghosts, and they're built in order as materials arrive.
- **[Kyle]** Prop stock:
  - **common props** cost something up front once, then place for free;
  - **rare props** are either bought (expensive) or found on Unmapped runs, at **one placement per copy**; picking one up returns it.

### 3.3 Building
- **[Kyle]** Buildings go up **over market days**: scaffolding first, then finished after 1 to 3 days of game time.
- **[Kyle]** Costs are gold plus materials, with Charted Fragments for big buildings and spoils for special ones.
- **[Kyle, 11 Dec]** Materials are four plain TOWN GOODS, not biome-specific: Timber, Stone, Cloth, Iron Fittings. Clearing costs gold and a market day and pays goods by what stood there (trees timber, rocks stone, debris iron and cloth). A cabin takes 2.5 market days, a manor 14. Props are unlocked once with Charted Fragments by size (5, 10, 20, 30), then free. Unaffordable buildings become plans; the queue pays them in order.
- **[Kyle]** Building plans and props come from three places:
  - vendors, for gold or Fragments;
  - professions (woodworking, blacksmithing, tailoring and others craft furniture and decor);
  - drops anywhere in the world (bosses, rares, chests, quests).
- **[Kyle]** Buildings have three looks (levels 1 to 3), then **endless upgrades** paid with spoils. Upgrades keep improving building output, the crafting hall bonus (with diminishing returns), the inn and house rest buff, and settler capacity.

### 3.4 Props
- **[Kyle]** A **myriad of props**, in four families:
  - outdoor and street;
  - nature;
  - furniture;
  - trophies and collectibles.
- **[Kyle]** Most of these already exist in the game's art. Checked: 1,238 building sprites and 5,705 tile and prop images across the zone sets. Interior furniture is the main gap.
- **[Kyle, confirmed]** Props are catalogued by tagging existing sprites into the four families and the eight styles. New art only fills the gaps (interiors first). Every prop gets a catalog icon.

### 3.5 Interiors
- **[Kyle]** Your house: full freedom inside.
- **[Kyle]** Settlers furnish their own homes, filled in by personality over time.
- **[Kyle]** Public interiors (inn, hall, outpost and the rest) are decoratable too.

### 3.6 Your house
- **[Kyle]** It grows both ways: **tiers** (tent, cabin, house, manor) raise the size cap, and inside the cap **you choose which rooms** to add.
- **[Kyle]** It holds:
  - **trophy displays** (boss trophies, rare drops, Unmapped relics, achievements);
  - **storage and wardrobe** (extra storage, transmog wardrobe, mount and pet stable);
  - **rest and buffs** (sleeping gives rested exp or a small buff; a kitchen for cooking);
  - **guest rooms**, where recruits can stay over and private talks happen.
- **[Kyle, confirmed]** Room list: bedroom, kitchen, study, trophy hall, cellar (storage), wardrobe, stable yard, guest rooms (one per guest), library, workshop.
- **[Kyle]** Bigger tier caps: cabin 4 rooms, house 8, manor 14.

### 3.7 Town life
- **[Kyle]** Settlers:
  - follow **daily schedules** (morning work, midday market, evening inn, night at home);
  - have **favourite spots**;
  - **react to what you build**;
  - **talk to each other**, so friendships and rivalries show.
- **[Kyle]** Visitors as the town grows:
  - travelling merchants with rotating rare stock;
  - would-be settlers (non-recruit NPCs such as bakers, guards and children);
  - faction envoys from factions you're honoured with;
  - strangers out of the Unmapped.
- **[Kyle]** Visitors come on a **weekly rotation**, with some rare ones only now and then.
- **[Kyle]** Faction envoys bring:
  - a **small shop** of supplies and decor only (no rep gear, since rep items stay on the quartermaster's shelf);
  - short town quests for their faction;
  - faction decor;
  - a small **rep trickle** while they stay, **capped at Revered** like non-heroic dungeons.
- **[Kyle]** Festivals:
  - rank-up celebrations;
  - seasonal festivals on an **in-game season cycle** (a season every N market days);
  - settler-led parties for something in their life;
  - **mini-games** such as races, cooking and archery.
- **[Kyle]** The wall of runs shows your deepest runs, your last 10 runs, each settler's deepest run with you, and the strangest finds (notable originals beaten, rare props found).
- **[Kyle]** Town raids are **real fights**: 2 to 3 waves, then a named leader, as normal turn-based fights.
  - **[Kyle]** Raiders can be biome locals, things that followed you out of the Unmapped, bandits, or enemies of the factions whose envoys you host.
  - **[Kyle]** A raid **only happens while you're in town**, rolled every few market days. You never have to rush back for one.
  - **[Kyle]** If you ignore it or leave, settlers drive it off. There's no reward and happiness dips slightly, but no rent is lost.
  - **[Kyle]** Winning gives spoils (materials and plans). Losing a fight you accepted costs that period's rent and yields, and shakes your settlers' happiness.
  - Nothing you built is ever destroyed.
- **[Kyle]** Town rank comes from **finished buildings plus settlers**. Start with **about 10 ranks**, with no name treated as final so the list has room to grow. Rank opens land rings, visitors, events and decor sets.
- **[Kyle]** Ongoing production:
  - farms, mines and docks yield materials each market day;
  - taxes or rent give a small gold trickle that grows with the town;
  - crafting in your own halls gives bonuses.
- **[Kyle, confirmed]** Rent and yields are capped so they never beat the open world: rent tops out around what one level-60 callboard daily pays. Crafting bonus: +5% proc chance in your own halls, rising with the hall's level.

## 4. Settlers (recruits who move in)

- **[Kyle]** A recruit can move in once they reach **Friend**. Some ask you themselves, and shy ones wait to be invited. **Everyone** who qualifies can live there, as long as there are enough homes.
- **[Kyle]** A settled recruit:
  - has a home you can visit;
  - can still join your party;
  - can be sent on errands while you're away. Errands bring back building materials, gathering materials, and gold plus odds and ends.
- **[Kyle]** The town lives:
  - settlers walk, sit at the inn and work the farms;
  - visitors and traders arrive as the town grows;
  - town events happen (festivals, raids on the town, a stranger at the gate).
- **[Kyle]** Settlers **pick their own job** in town, fitting their personality and kit. You don't manage them.
- **[Kyle, confirmed]** Each home's look follows the recruit's personality and kit. A short move-in talk fires the first time, and new home talks unlock at Sworn.
- **[Kyle]** Errands are chosen by length, with more settlers out at once as the town grows. Results come by mail. The types are:
  - short gather (a few hours): small haul of nearby wood, stone and herbs;
  - supply run (1 day): gold and goods from a capital;
  - expedition (2 to 3 days): a big haul with rare finds, maybe a plan or a prop;
  - land clearing: clears a chunk of town land;
  - week-long ventures: the biggest hauls and the rarest finds.
- **[Kyle]** Settlers have **real happiness**.
  - It rises with their home and favourite spots, the town growing, and who lives near them (neighbours they like versus rivals).
  - Low happiness means worse errand hauls, complaints with a hint at why, and lower rent.
- **[Kyle]** Non-recruit townsfolk move in too: shopkeepers, families and kids, guards (who help in raids and patrol), and odd characters.

### Writing for settlers
- **[Kyle]** Every settler gets:
  - a move-in talk;
  - home talks (more at Sworn);
  - ambient town lines (routines, the town, neighbours, new buildings);
  - settler-to-settler scenes where friendships and rivalries play out.
- **[Kyle]** Every recruit is written in full before the town ships, in their own voice (the Wave 4 rule against 137 people sounding like one writer).
- **[Kyle]** **The five in town:**
  - Kourosh, Kesten, Faris and Tarek each get their own house and move in at Friend, like any other recruit.
  - They're only special **when all five are together** (the player plus the four).
  - Group home scenes happen then, in the existing warm, flirty, fade-to-black tone.
  - **Critical:** the romance writing **never fires unless all five are together**. Apart, each is a normal settler.
- **[Kyle]** **Writing order:** first the five (Kourosh, Kesten, Faris, Tarek and Rafa) with their own special town writing, then the rest of the male recruits, then the 31 female recruits.

### Recruits in the Unmapped
- **[Kyle]** Clearing depths together **raises bond**, like a dungeon does.
- **[Kyle]** Recruits **remember deep runs** (a near-wipe, a strange boss) and bring them up later.
- **[Kyle]** People react to the deep strangeness differently, and some hate it and say so. But going deeper **never affects happiness**.
- **[Kyle]** Walkouts are **gentler** in the Unmapped: wipes there don't count toward walkouts, since runs are expected to end in death.

## 5. The Unmapped (endless roguelite)

### Structure
- **[Kyle]** Each depth is a **clip of a current zone**, changed and given set spawns. A depth is short: **3 to 4 pulls and an end encounter**.
- **[Kyle]** The biome changes as you go, and things get **stranger deeper**.
- **[Kyle]** A depth ends in a **boss**, a **rare or elite**, or a **choice**.
- **[Kyle]** Bosses, rares and elites come from three sources:
  - reused world bosses and rares, pulled out of place and scaled;
  - **echoes** of them (warped versions with a twist);
  - **Unmapped originals**. **[Kyle]** About 20 at launch, with more as depths go deeper. They're a mix: some tied to the main lore (seams, trench, Integration), some tied to the letter's sender, and some pure strangeness with no explanation.
- **[Kyle]** Choices between depths:
  - pick the next path (doors showing the next biome or end type);
  - temporary blessings found during the run;
  - curses for better loot (a harder modifier for more Fragments and drops);
  - shrines and events (one-off risk or reward rooms).
- **[Kyle]** There are hundreds of real maps to draw from. Checked: 374 maps, enough for roughly 5,900 non-overlapping 40×30 clips. A single big zone like the central Barrens alone gives many.
- **[Kyle]** Clips are **auto-cut** by a tool. It checks each clip is walkable, places 3 to 4 pull spots and an end arena, and takes the biome from the source zone.
- **[Kyle]** Clip sources are open-world zones, caves and dungeons. Hidden zones are only used **after that character has found them**, so no secret leaks.

### Scaling and difficulty
- **[Kyle]** Always scaled to party level. It gets harder with depth.
- **[Kyle]** Beyond enemy numbers, difficulty comes from three things:
  - **affixes** that stack in;
  - **elite density** rising;
  - **stranger enemies** (corrupted, mixed-up mobs from other zones) deeper down.
  - Bosses don't gain extra mechanics with depth.
- **[Kyle]** 4% per depth was too steep. The climb should be stretched out.
- **[Kyle]** Gentler ramp: enemies get **1% stronger per depth**, flat rather than compounding, so depth 100 is 2× and depth 180 is 2.8×.
- **[Kyle]** Affixes **roll fresh every run** and stay for that run. Slots grow with depth up to 5. When a slot opens at a checkpoint, each path door offers a different affix for it. They come in four tiers, and the 5th slot draws from a special Seam-touched pool. Full lists are in claude/unmapped_affixes_curses_blessings_DRAFT.md.
- **[Kyle]** Elites come in slower: 1 pull in 4 at the start, capped at 3 pulls in 4 and never all-elite.

- **[Kyle]** **Two separate pools**: affixes (rolled per run, see above) and 20 curses, which you take for a single run in exchange for more loot and are their own stranger set.

### Blessing loadout
- **[Kyle]** Blessings are a **loadout** of up to **5 Unmapped-only items** that affect the whole party, like party-wide flasks. You pick them before a run.
- **[Kyle]** They're **bought and upgraded with rewards from diving**.
- **[Kyle]** Temporary blessings can also be found during a run.
- *Assumption (Kyle skipped these):*
  - loadout blessings are permanent: bought once, kept, and swapped in and out of the 5 slots;
  - they upgrade from rank 1 to 5 with Fragments plus spoils.

### During a run
- **[Kyle]** No restrictions: swap gear, eat, drink, rest and heal between pulls and depths.
- **[Kyle]** All cooldowns, recruit traits included, **reset each depth**.
- **[Kyle]** You can **leave at any time**, but only banked loot comes with you.
- *Assumption (Kyle skipped this):* the one-piece insurance item also covers leaving early. There's no separate escape item.

### Death, checkpoints and banking
- **[Kyle]** A wipe ends the run and loses any unbanked loot.
- **[Kyle]** There's a checkpoint every 5 depths, and reaching one **banks** everything found so far.
- **[Kyle]** Insurance: a rare, pricey Charted Fragments item saves **one** piece of unbanked loot on a wipe, then it's used up.
- **[Kyle]** You start a new run at any checkpoint you've reached, in steps of 5 (1, 5, 10, 15 and so on).
- **[Kyle]** There are no run limits of any kind.

### Two separate tracks
- **[Kyle]** There's one **levelling track** for levels 25 to 59. At 60 a **fresh level-60 track** starts at depth 1.
- **[Kyle]** The levelling track drops **blues, with a rare purple**.
- **[Kyle, confirmed]** Levelling loot is at the party's level, like a normal dungeon. Charted Fragments drop at half rate while levelling.

## 6. Rewards

- **[Kyle]** Rewards are:
  - gear, with ilvl rising with depth;
  - Charted Fragments (the currency);
  - town spoils;
  - unique cosmetics and titles.
- **[Kyle]** Level-60 gear reaches the **current raid tier, slowly, not as free loot**. It's held back by **ilvl tied to depth** and **low drop rates**.
- **[Kyle]** T1 raid level (75) doesn't appear until about depth 175 to 200 at minimum. This is a long game.
- **[Kyle, confirmed]** The level-60 ilvl ladder: +1 ilvl every 15 depths, from 63 at depth 1 up to 75 at depth 180.

  | Depth | Gear ilvl | Compares to |
  |---|---|---|
  | 1 to 14 | 63 | heroic trash |
  | 15 to 29 | 64 | |
  | 30 to 44 | 65 | |
  | 45 to 59 | 66 | heroic bosses |
  | 60 to 74 | 67 | |
  | 75 to 89 | 68 | skull heroics |
  | 90 to 104 | 69 | frontier heroics |
  | 105 to 119 | 70 | |
  | 120 to 134 | 71 | |
  | 135 to 149 | 72 | |
  | 150 to 164 | 73 | |
  | 165 to 179 | 74 | |
  | 180 and deeper | 75 | T1 raid (the cap). Nothing beats Cairne's 78. |

- **[Kyle]** Drop rates when farming depths you've already cleared: an end-encounter boss has about a 15% chance of gear and a rare or elite about 8%. Trash drops no gear.
- **[Kyle]** **Triple chance on new depths:** 45% from the boss and 25% from a rare or elite, past **your character's** previous best. Most of a run's value is in Fragments and spoils.
- **[Kyle, confirmed]** The **Charted Fragments** shelf at the outpost sells:
  - gear one rung below your best depth's ilvl, priced so a piece takes several deep runs;
  - building costs;
  - cosmetics.
- **[Kyle]** Bragging rights: the **wall of runs** in town (see 3.7) and **milestone titles**.
- **[Kyle]** Fewer, bigger titles: at 50, 100, 200 and 300. "the Unmapped" sits at 100 on the level-60 track.

## 7. Party

- **[Kyle]** Any recruit in your party can come, up to the usual 5. Settled recruits can be picked up straight from town.

## 8. Systems this reuses

- `world/mail.py`: the letter.
- Capital teleports: the same pattern as the existing portals.
- `world/bond_manager`: the Friend gate.
- `world/heroic.py` and `world/timewalking.py`: the party-level scaling pattern.
- Boss loot builders: item creation.
- Callboard market-day clock: errands.
- The Dungeon Atlas: could log Unmapped echoes and originals as you meet them.

## 9. The letter's sender

- **[Kyle]** The sender is **Theodoric**, the Grand Archivist.
- **[Kyle]** **Signature only:** the letter carries a bare signature (e.g. "T." or an archivist's seal). It has to mean nothing on a first read and only become obvious after the prestige reveal. Nothing else in the letter, the town or the Unmapped may name him or hint at him, the Primordials or the wish.
- **[Kyle]** **Archive traces in the deep Unmapped appear only after prestige.** Before the reveal, the originals "tied to the sender" must read as plain strangeness. Once the reveal has happened, catalogue marks, shelves and index tags can show up in the depths.

## 10. New art for the first build

- **[Kyle]** Four things need new art:
  - interior furniture;
  - building tiers 1 to 3 in each of the six styles;
  - the four house tiers (tent, cabin, house, manor);
  - the 20 Unmapped originals (sprites and icons).
- Everything else reuses existing art.

## 11. Open questions

None. The design is ready for the build plan.
